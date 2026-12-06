# Tensor Product

Area `PaperLib.LinearAlgebra.TensorProduct` of DeepMind's PaperLib: 49 modules, 2,923 public theorems, 563 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalancedQuotient` | 18 | Quotient Isomorphisms for Balanced Tensor Products |
| `BorderRank` | 48 | Metric Border Rank, Norm Equivalence, and Matrix Rank Stability |
| `Decomposable` | 36 | Decomposable Binary Tensors and Symplectic Alternating Lines |
| `DualContraction` | 58 | Dual-Tensor Contractions, Transposes, and Slice Submodules |
| `Einstein/Basic` | 192 | Einstein Product, Canonical Matricization, and Basic Tensor Algebra |
| `Einstein/Spectral` | 67 | Einstein Tensor Spectral Theory, E-SVD, Positivity, and Eigenproblem Reductions |
| `EinsteinProduct` | 63 | Einstein Tensors, Column-Tensor Embeddings, Spectral Properties, and Unitarity |
| `EinsteinProduct/Basic` | 150 | The Einstein Tensor Product, Matrix Flattening, Frobenius Geometry, and Stacked Mode Calculus |
| `EinsteinProduct/SVD` | 92 | Singular Value Decomposition under the Einstein Tensor Product |
| `EinsteinUnfolding` | 45 | Column-Major Unfolding Isomorphisms for Einstein Tensors |
| `GradedTensorMonoidal` | 30 | Symmetric Monoidal Structure on Koszul-Signed Graded Tensor Products |
| `HigherOrderSVD` | 54 | Multilinear Rank, Higher-Order SVD, and Sequentially Truncated HOSVD |
| `Hosvd` | 31 | Truncated HOSVD, Top Singular Projector Residuals, and Orthonormal Sandwich SVD |
| `Kronecker` | 74 | Multi-Mode Kronecker Products and Co-Lexicographic Tensor Vectorization |
| `KroneckerVec` | 34 | Multi-Mode Tensor Vectorization and Iterated Kronecker Products |
| `ModeProduct` | 81 | Matrix–Tensor Mode Products, Orthonormal Columns, and Mode Projectors |
| `NuclearNorm` | 66 | Tensor Spectral Norm, Nuclear Norm, Nuclear Rank, and Dual-Norm Duality |
| `OmegaGDecomp` | 114 | Equivariant Weighted Simplicial Complex Decompositions of Tensors and Matrices |
| `OmegaGStructure` | 24 | Structure Tensor Representation, Diagonal Matrix Correspondence, and Cyclic PSD Border Rank |
| `OuterProduct` | 99 | Multi-Mode Outer Products, Column-Major Vectorization, and Frobenius Geometry |
| `OverlappedTraceNorm` | 68 | Mode-$k$ Tensor Folding, Overlapped Tensor Trace Norm, and Thin SVD Leverage Scores |
| `PartialTrace` | 85 | Coordinate-Free and Bounded-Operator Partial Trace on Tensor Products |
| `PatternKronecker` | 102 | Frobenius-Orthonormal Matrix Patterns, Kronecker Synthesis, and Lateral-Slice Isometries |
| `RangeSeparated` | 40 | Canonical Tensor Arithmetic, Shift-and-Windowing, and Range-Separated Formats |
| `Rank` | 97 | Tensor Rank, Orthogonal Rank, Real QR Bridges, and Orthogonal Tucker Decompositions |
| `RealTensor` | 62 | Real Euclidean Tensors, Multilinear Contractions, and Sequential/Mode Matricizations |
| `StructureConstant` | 63 | External Tensor Products and Structure-Constant Multiplications on `Finsupp` |
| `SubspacePower` | 54 | Subspace Tensor Products and Submodule Tensor Powers |
| `TProduct` | 50 | Third-Order Real Tensors, Mode-3 DFT Diagonalization, and the T-SVD |
| `TProductProximal` | 31 | Tensor Norms, the t-Gamma Quasi-Norm, Rank Limits, and the t-Gamma Proximal Operator |
| `TensorHOOI` | 54 | Diagonal-Deletion Spectral Initialization and Higher-Order Orthogonal Iteration (HOOI) |
| `TensorRank/AnalyticRank` | 41 | Tensor Bias, Analytic Rank, and Lovett's Sub-Additivity Theorem |
| `TensorRank/Basic` | 63 | Finite-Support Tensors, Coordinate Restrictions, Slice Rank, Partition Rank, and CP Rank |
| `TensorRank/GeometricRank` | 29 | Geometric Rank of Tensors |
| `TensorRing/Basic` | 31 | Tensor Ring Decompositions, Cyclic Trace Representation, and Polyadic Embeddings |
| `TensorRing/RankOneExtremal` | 25 | Rank-One Tensor Extremization via Bilinear 4-Corner Dynamic Programming |
| `TensorSpikiness` | 55 | Tensor Support, Mode-Slice Sparsity, Spikiness, and Entrywise Trimming |
| `TensorTrain` | 63 | Tensor-Train Decompositions, Mode Contractions, and Unfolding Algebra |
| `TtSvd` | 29 | Sequential Heterogeneous Tensor-Train SVD and Quasi-Optimality |
| `TubalFourier` | 75 | Mode-3 Tubal Fourier Transform, Conjugate-Even Symmetry, and Block-Circulant Diagonalization |
| `TubalProduct` | 183 | Third-Order Tensor Tubal Product Algebra, Slice Separability, and Adjoint Bounds |
| `TuckerAlignment` | 13 | Tucker Procrustes Alignment and Core–Factor Error Bounds |
| `TuckerConditioning` | 52 | Tucker Conditioning and Mode Incoherence |
| `TuckerIncoherence` | 9 | Singular-Basis Row Bounds, Trimmed HOSVD Incoherence, and Entrywise Error |
| `TuckerOperator` | 68 | Tucker Arithmetic, Recompression, Kronecker-Separated Operators, and Mode Unfoldings |
| `TuckerPerturbation` | 5 | First-Order Left Singular Subspace Expansion and HOSVD Perturbation Bounds |
| `TuckerTangentProjection` | 3 | Quadratic Tangent-Space Normal Projection Bounds for Tucker Decompositions |
| `TuckerTangentSpace` | 46 | Tucker Manifold Tangent Space and Orthogonal Projection |
| `WStateRank` | 51 | Shifted $W$-State Tensors and Substitution-Method Rank Lower Bounds |

### Quotient Isomorphisms for Balanced Tensor Products

`PaperLib.LinearAlgebra.TensorProduct.BalancedQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/BalancedQuotient.lean) · 18 public theorems · 7 definitions · 502 lines

This module establishes the quotient isomorphisms for balanced tensor products over a possibly noncommutative `k`-algebra `A`, extending `TauCeti.BalancedTensorProduct` (Bourbaki, *Algebra I*, Chapter II, §3.6, Proposition 6):

1. **Quotient of both factors**: For a right `A`-submodule `E' : Submodule Aᵐᵒᵖ E` and a left `A`-submodule `F' : Submodule A F`, the balanced tensor product `BalancedTensorProduct k A (E ⧸ E') (F ⧸ F')` is `k`-linearly isomorphic to `(BalancedTensorProduct k A E F) ⧸ quotientTensorQuotientSubmodule k A E' F'`, where `quotientTensorQuotientSubmodule k A E' F'` is the join of the images of `E' ⊗_A F` and `E ⊗_A F'`.
2. **One-sided quotient specializations**: Setting `F' = ⊥` or `E' = ⊥` yields `quotientTensorEquiv` and `tensorQuotientEquiv`.
3. **Quotients of the regular bimodule**: For a right ideal `S_W : Submodule Aᵐᵒᵖ A` and a left ideal `S_V : Submodule A A`, composing with the right unit isomorphism `BalancedTensorProduct.rid` identifies `BalancedTensorProduct k A (A ⧸ S_W) (A ⧸ S_V)` with `A ⧸ (S_W.restrictScalars k ⊔ S_V.restrictScalars k)` via `a ⊗ b ↦ a * b`, and transports this identification to any cyclic presentations via `quotientTensorEquivOfPresentation`.

**Main declarations**

- `TauCeti.BalancedTensorProduct.quotientTensorQuotientSubmodule`: the `k`-submodule `range (E' ⊗_A F → E ⊗_A F) ⊔ range (E ⊗_A F' → E ⊗_A F)`.
- `TauCeti.BalancedTensorProduct.quotientTensorQuotientEquiv`: `BalancedTensorProduct k A (E ⧸ E') (F ⧸ F') ≃ₗ[k] BalancedTensorProduct k A E F ⧸ quotientTensorQuotientSubmodule k A E' F'`.
- `TauCeti.BalancedTensorProduct.quotientTensorEquiv`, `TauCeti.BalancedTensorProduct.tensorQuotientEquiv`: one-sided quotient isomorphisms.
- `TauCeti.BalancedTensorProduct.quotientSelfTensorQuotientEquiv`: `BalancedTensorProduct k A (A ⧸ S_W) (A ⧸ S_V) ≃ₗ[k] A ⧸ (S_W.restrictScalars k ⊔ S_V.restrictScalars k)`.
- `TauCeti.BalancedTensorProduct.quotientTensorEquivOfPresentation`: transport of `quotientSelfTensorQuotientEquiv` along equivariant cyclic presentations.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Metric Border Rank, Norm Equivalence, and Matrix Rank Stability

`PaperLib.LinearAlgebra.TensorProduct.BorderRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/BorderRank.lean) · 48 public theorems · 3 definitions · 890 lines

This module develops a distance-parameterized extended border rank `Matrix.eBorderRank` and neighborhood approximation rank `Matrix.eApproxRank` over arbitrary rank functions `eRank : E → ℕ∞`, proves their order-topological limit, norm-equivalence, and positive-scaling invariance properties, establishes finite-dimensional Bolzano–Weierstrass sequential compactness, proves lower semicontinuity of matrix rank via vanishing minor determinants, and derives exact rank stability for matrices and bipartite coordinate tensors inside `namespace Matrix`.

**Main declarations**

- `Matrix.eApproxRank`, `Matrix.eBorderRank`: `ε`-ball infimum rank and `ε ↓ 0` supremum border rank for an arbitrary distance `dist : E → E → ℝ` and extended rank function `eRank : E → ℕ∞`.
- `Matrix.tendsto_eApproxRank_nhdsWithin_zero`, `Matrix.exists_eApproxRank_eq_eBorderRank_of_lt_top`, `Matrix.eBorderRank_eq_eRank_iff_lsc`: monotone stabilization in the `ℕ∞` order topology, eventual exactness when `eBorderRank < ⊤`, and equivalence between `eBorderRank = eRank` and sublevel closedness / lower semicontinuity.
- `Matrix.eBorderRank_congr_equiv_norm`, `Matrix.eBorderRank_congr_equiv_seminorm`, `Matrix.eBorderRank_smul_of_pos`, `Matrix.eBorderRank_inv_norm_smul`: invariance of border rank under linear equivalences of finite-dimensional real normed spaces, definite seminorms, and positive scalar normalization.
- `Matrix.exists_subseq_tendsto_of_isClosed_bounded`: finite-dimensional Bolzano–Weierstrass extraction on closed bounded sets.
- `Matrix.isClosed_matrix_rank_le`, `Matrix.lowerSemicontinuous_matrix_rank`, `Matrix.matrix_eBorderRank_eq_rank`, `Matrix.twoModeMatrixEquiv`, `Matrix.eCPRank_bipartite_eq_matrixRank`, `Matrix.eBorderRank_bipartite_eq_rank`, `Matrix.rank_bipartitionUnfold_le_eBorderRank`: closedness of bounded-rank matrix loci, absence of a matrix border-rank gap, exact equality of bipartite CP rank, matrix rank, and border rank, and unfolding rank lower bounds on higher-order border rank.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Bini 1980](https://doi.org/10.1007/bf02575865), *Relations between exact and approximate bilinear algorithms. Applications*; [de Silva & Lim 2008](https://doi.org/10.1137/06066518x), *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem*


### Decomposable Binary Tensors and Symplectic Alternating Lines

`PaperLib.LinearAlgebra.TensorProduct.Decomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/Decomposable.lean) · 36 public theorems · 4 definitions · 528 lines

This module develops decomposable binary tensors, two-dimensional tensor-rank dichotomy criteria, symplectic dual equivalences on `Fin 2`-bases, and characteristic-free alternating submodules of tensor squares on top of `TauCeti.LinearAlgebra.TensorProduct.Basic` and `TauCeti.LinearAlgebra.TensorProduct.Symmetric`:

1. **Decomposable binary tensors over commutative semirings**: `TensorProduct.IsDecomposable` characterizing pure binary tensors `m ⊗ₜ n`, closure under zero, scalar multiplication, `TensorProduct.map`, `TensorProduct.congr`, and `TensorProduct.comm`, and indecomposability of the rank-two diagonal sum `b₀ 0 ⊗ₜ b₁ 0 + b₀ 1 ⊗ₜ b₁ 1` over any nontrivial commutative semiring.
2. **Two-dimensional rank dichotomy and induced dual-to-primal equivalence**: Over a field `K` with `finrank K V₀ = 2`, a nonzero tensor `χ : V₀ ⊗[K] V₁` is indecomposable if and only if `LinearMap.tensorComponent.flip (TensorProduct.comm K V₀ V₁ χ)` is injective (and bijective when `finrank K V₁ = 2`), packaged as `TensorProduct.indecomposableEquiv`.
3. **Symplectic dual equivalence and characteristic-free alternating submodules**: `Module.Basis.symplecticDualEquiv` associated to a `Fin 2`-basis, the characteristic-free `TensorProduct.alternatingSubmodule` spanned by `x ⊗ₜ y - y ⊗ₜ x` and bridged to `TauCeti.antisymmetricTensors` when `2` is invertible, determinant basis expansion, and `TensorProduct.map_symplecticDualEquiv_indecomposableEquiv_symm_span_eq` carrying `K ∙ χ` onto `TensorProduct.alternatingSubmodule K (Module.Dual K V₀)`, together with `[Nontrivial]` positive and negative witnesses on `(R × R) ⊗[R] (R × R)`.

**Main declarations**

- `TensorProduct.IsDecomposable`: predicate that `z : M ⊗[R] N` is a pure tensor `m ⊗ₜ n`.
- `TensorProduct.not_isDecomposable_iff_injective_tensorComponent_comm`, `TensorProduct.bijective_tensorComponent_comm_iff_not_isDecomposable`, `TensorProduct.indecomposableEquiv`: two-dimensional rank dichotomy and `Dual K V₀ ≃ₗ[K] V₁`.
- `Module.Basis.symplecticDualEquiv`: standard `Fin 2` symplectic equivalence `V₀ ≃ₗ[R] Dual R V₀`.
- `TensorProduct.alternatingSubmodule`, `TensorProduct.alternatingSubmodule_eq_antisymmetricTensors`: characteristic-free alternating submodule of `W ⊗[R] W` and its bridge to `TauCeti.antisymmetricTensors` when `2` is invertible.
- `TensorProduct.map_symplecticDualEquiv_indecomposableEquiv_symm_span_eq`: symplectic-contraction transport of `K ∙ χ` onto `TensorProduct.alternatingSubmodule K (Module.Dual K V₀)`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*


### Dual-Tensor Contractions, Transposes, and Slice Submodules

`PaperLib.LinearAlgebra.TensorProduct.DualContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/DualContraction.lean) · 58 public theorems · 10 definitions · 821 lines

This module develops bilinear pairing contractions, fiber contractions with quotient descent, dual-tensor transposes, four-way subspace-tensor membership criteria, and pure-tensor slice submodules on top of `Mathlib.LinearAlgebra.Contraction` and `TauCeti.LinearAlgebra.TensorProduct.Basic`:

1. **Reflexive transpose equivalence and right-factor contraction naturality**: `LinearMap.dualMapEquiv` giving `(M →ₗ[k] N) ≃ₗ[k] (Dual k N →ₗ[k] Dual k M)` for reflexive modules over a commutative semiring, together with `LinearMap.tensorComponent_lTensor` and `LinearMap.tensorComponent_flip_injective`.
2. **Pairing contractions and fiber contractions**: `TensorProduct.contractRightPairing` along an arbitrary bilinear pairing `ev`, and `TensorProduct.fiberContract` / `TensorProduct.fiberContractEquiv` with quotient descent along `Submodule.liftQ`.
3. **Dual-tensor transposes and global primal-to-dual equivalences**: `TensorProduct.dualTranspose`, `TensorProduct.dualTransposeEquiv`, `TensorProduct.inducedDualTensorEquiv`, and `TensorProduct.globalPrimalEquivDualMap` over finite projective modules, together with field surjectivity-injectivity duality and the four-way `List.TFAE` contraction-annihilator criterion `TensorProduct.tfae_mem_range_mapIncl`.
4. **Pure-tensor slice submodules and concrete examples**: `TensorProduct.sliceSubmodule` and `TensorProduct.sliceSubmoduleEquiv`, dimension identity `TensorProduct.finrank_sliceSubmodule_eq`, non-vanishing shear contraction examples over nontrivial commutative semirings, and a proper nontrivial slice-submodule example on `(k × k) ⊗[k] (k × k)` over a field.

**Main declarations**

- `LinearMap.dualMapEquiv`: reflexive transpose linear equivalence `(M →ₗ[k] N) ≃ₗ[k] (Dual k N →ₗ[k] Dual k M)`.
- `TensorProduct.contractRightPairing`: contraction `(N ⊗[R] Ω) →ₗ[R] T →ₗ[R] N` along `ev`.
- `TensorProduct.fiberContract`, `TensorProduct.fiberContractEquiv`: fiber contraction and its finite-projective linear equivalence, with `Submodule.liftQ` descent lemmas.
- `TensorProduct.dualTranspose`, `TensorProduct.dualTransposeEquiv`, `TensorProduct.inducedDualTensorEquiv`, `TensorProduct.globalPrimalEquivDualMap`: dual-tensor transposes and finite-projective linear equivalences.
- `TensorProduct.tfae_mem_range_mapIncl`: four-way `List.TFAE` criterion for membership in `LinearMap.range (TensorProduct.mapIncl U₀ V₀)` over a field.
- `TensorProduct.sliceSubmodule`, `TensorProduct.sliceSubmoduleEquiv`: pure-tensor slice submodule and its field intersection equivalence.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Einstein Product, Canonical Matricization, and Basic Tensor Algebra

`PaperLib.LinearAlgebra.TensorProduct.Einstein.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/Einstein/Basic.lean) · 192 public theorems · 40 definitions · 1,452 lines

Flags: 1 formalization caveat

This module develops the coordinate algebra of finite multiway tensors under the Einstein product inside `namespace EinsteinTensor` under standard Lean axioms, reusing `Matrix.colMajorEquiv`, `Matrix.colMajorVecEquiv`, `Matrix.frobeniusInner`, `Matrix.frobeniusNorm`, and `Matrix.modeEndo`.

**Main declarations**

- `EinsteinTensor.MultiIdx`, `EinsteinTensor.Tensor`, `EinsteinTensor.singleDim`, `EinsteinTensor.frontalSlice`, `EinsteinTensor.ofFrontalSlices`, `EinsteinTensor.frontalSliceEquiv`: multi-index splitting and frontal-slice equivalences.
- `EinsteinTensor.unfoldEquiv`, `EinsteinTensor.unfoldSliceMatrix`, `EinsteinTensor.unfoldMatrix`, `EinsteinTensor.unfoldAtEquiv`: canonical matricization isomorphisms `Ψ` and `Ψ_j`.
- `EinsteinTensor.mul`, `EinsteinTensor.mulVec`, `EinsteinTensor.transpose`, `EinsteinTensor.id`, `EinsteinTensor.trace`, `EinsteinTensor.diagonal`, `EinsteinTensor.inv`: Einstein product, tensor–vector action, transpose, identity, trace, diagonal tensors, and Einstein inverse.
- `EinsteinTensor.IsDiagonal`, `EinsteinTensor.IsSymmetric`, `EinsteinTensor.IsInvertible`, `EinsteinTensor.IsUnitary`, `EinsteinTensor.IsPosSemidef`, `EinsteinTensor.IsPosDef`, `EinsteinTensor.IsLeftPsiInvertible`, `EinsteinTensor.IsRightPsiInvertible`: structural predicates characterized via `EinsteinTensor.unfoldEquiv`.
- `EinsteinTensor.frobeniusInner_eq_trace_transpose_mul`, `EinsteinTensor.frobeniusNorm_mul_unitary_left`, `EinsteinTensor.lastModeProd`, `EinsteinTensor.unfoldSliceMatrix_lastModeProd`: Frobenius–trace duality, unitary invariance, and last-mode matrix–tensor product.
- `EinsteinTensor.dimTwoTwo`, `EinsteinTensor.posDefWitness`, `EinsteinTensor.givensWitness`: concrete order-4 (`2 × 2 × 2 × 2`) positive and negative witnesses.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brazell, Li, Navasca & Tamon 2013](https://doi.org/10.1137/100804577), *Solving Multilinear Systems via Tensor Inversion*; [Sun, Zheng, Bu & Wei 2015](https://doi.org/10.1080/03081087.2015.1083933), *Moore–Penrose inverse of tensors via Einstein product*; [Liang, Zheng & Zhao 2018](https://doi.org/10.1080/03081087.2018.1500993), *Tensor inversion and its application to the tensor equations with Einstein product*


### Einstein Tensor Spectral Theory, E-SVD, Positivity, and Eigenproblem Reductions

`PaperLib.LinearAlgebra.TensorProduct.Einstein.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/Einstein/Spectral.lean) · 67 public theorems · 14 definitions · 1,281 lines

Flags: 1 formalization caveat

This module develops spectral decompositions, rectangular Einstein singular value decompositions (E-SVD), eigenpair and generalized eigenpair predicates, tensor square roots, positivity characterizations, reality of symmetric eigenvalues, mode-weighted congruences, and generalized-to- standard eigenproblem reductions inside `namespace EinsteinTensor` under standard Lean axioms.

**Main declarations**

- `EinsteinTensor.colSlice`, `EinsteinTensor.IsEigenpair`, `EinsteinTensor.IsGenEigenpair`: column-block slices, standard and generalized tensor eigenpairs, and unfolding equivalences.
- `EinsteinTensor.spectral`: Einstein tensor spectral theorem `A = U *_M D *_M Uᵀ` for real symmetric square tensors with unitary `U`, diagonal `D = diagonal d`, and slice eigenpairs.
- `EinsteinTensor.rectDiagTensor`, `EinsteinTensor.exists_esvd`, `EinsteinTensor.colSlice_left_isEigenpair_of_eq_esvd`, `EinsteinTensor.colSlice_right_isEigenpair_of_eq_esvd`: general Einstein singular value decomposition (E-SVD) and spectral coupling of singular tensors to `X *_N Xᵀ` and `Xᵀ *_M X`.
- `EinsteinTensor.sqrt`, `EinsteinTensor.isPosSemidef_iff_exists_mul_transpose`, `EinsteinTensor.isPosDef_iff_exists_invertible_mul_transpose`, `EinsteinTensor.isPosSemidef_mul_transpose`, `EinsteinTensor.isPosDef_mul_transpose_iff`, `EinsteinTensor.eq_conj_of_isSymmetric_mulVec`, `EinsteinTensor.isPosDef_mul_lastModeProd_transpose_iff`: CFC tensor square roots, factorization and Gram positivity criteria, reality/sign of complex eigenvalues, and mode-weighted congruences.
- `EinsteinTensor.isGenEigenpair_iff_isEigenpair_mul_inv`, `EinsteinTensor.isGenEigenpair_iff_isEigenpair_sqrt`: asymmetric and symmetric-definite reductions from generalized to standard tensor eigenvalue problems.
- `EinsteinTensor.twoOneDim`, `EinsteinTensor.twoOneSymmWitness`, `EinsteinTensor.leftPsiOnlyWitness`: concrete `2 × 1` positive witnesses and negative left-only `Ψ`-invertibility sharpness witness.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Brazell, Li, Navasca & Tamon 2013](https://doi.org/10.1137/100804577), *Solving Multilinear Systems via Tensor Inversion*; [Sun, Zheng, Bu & Wei 2015](https://doi.org/10.1080/03081087.2015.1083933), *Moore–Penrose inverse of tensors via Einstein product*


### Einstein Tensors, Column-Tensor Embeddings, Spectral Properties, and Unitarity

`PaperLib.LinearAlgebra.TensorProduct.EinsteinProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/EinsteinProduct.lean) · 63 public theorems · 13 definitions · 688 lines

This module develops the algebraic, spectral, and rank theory of arbitrary order-`(M + N)` Einstein tensors `PaperLib.Matrix.EinsteinArray I K R` (`Matrix ((j : Fin M) → Fin (I j)) ((k : Fin N) → Fin (K k)) R`) and order-`N` tensor vectors `PaperLib.Matrix.EinsteinVec N I R := ((j : Fin N) → Fin (I j)) → R`:

- **Column-tensor embeddings**: canonical equivalence `PaperLib.Matrix.vecToColTensor` and inverse `PaperLib.Matrix.colTensorToVec`, together with their `R`-linear versions `PaperLib.Matrix.vecToColTensorLinearEquiv` and `PaperLib.Matrix.colTensorToVecLinearEquiv`, and compatibility with matrix-vector multiplication and sesquilinear inner products.
- **Einstein product and even-order diagonal tensors**: entrywise Einstein contraction (`*`), Hermitian tensor characterization (`PaperLib.Matrix.EinsteinArray.isHermitian_iff_entry`), and rectangular/square even-order diagonal tensors (`PaperLib.Matrix.EinsteinArray.IsDiagonal`) closed under arithmetic, transposition, conjugate transposition, and Einstein multiplication.
- **Eigenpairs, rank, nonsingularity, unitarity, and positivity**: `PaperLib.Matrix.EinsteinArray.IsEigenpair`, `PaperLib.Matrix.EinsteinArray.IsEigenvalue` (including similarity invariance and determinant characterization), `PaperLib.Matrix.EinsteinArray.IsNonsingular` (including `rank (Aᴴ * A) = rank A`, nonzero eigenvalue count over `[RCLike 𝕜]`, and square determinant/unit/zero-eigenvalue equivalences), `PaperLib.Matrix.EinsteinArray.IsUnitary` (`Uᴴ * U = 1`, group closure, inverse equals conjugate transpose, and `Matrix.unitaryGroup` membership), and `PaperLib.Matrix.EinsteinArray.posDef_iff_entry`.
- **Concrete `2 × 2 × 2 × 2` witnesses**: explicit non-identity, non-diagonal unitary tensor `PaperLib.Matrix.EinsteinArray.witnessUnitary2x2x2x2` and non-commutativity of the Einstein product `PaperLib.Matrix.EinsteinArray.exists_noncomm_2x2x2x2` over `PaperLib.Matrix.EinsteinArray.shape2x2`.

**Main declarations**

- `PaperLib.Matrix.EinsteinArray`, `PaperLib.Matrix.EinsteinVec`, `PaperLib.Matrix.vecToColTensor`, `PaperLib.Matrix.colTensorToVec`, `PaperLib.Matrix.vecToColTensorLinearEquiv`, `PaperLib.Matrix.colTensorToVecLinearEquiv`.
- `PaperLib.Matrix.EinsteinArray.einsteinMul_apply`, `PaperLib.Matrix.EinsteinArray.isHermitian_iff_entry`, `PaperLib.Matrix.EinsteinArray.IsDiagonal`, `PaperLib.Matrix.EinsteinArray.isDiagonal_sq_iff_isDiag`, `PaperLib.Matrix.EinsteinArray.IsDiagonal.mul`.
- `PaperLib.Matrix.EinsteinArray.IsEigenpair`, `PaperLib.Matrix.EinsteinArray.IsEigenvalue`, `PaperLib.Matrix.EinsteinArray.isEigenvalue_conj_inv_mul_self_of_isUnit`, `PaperLib.Matrix.EinsteinArray.isEigenvalue_iff_det_sub_smul_eq_zero`.
- `PaperLib.Matrix.EinsteinArray.IsNonsingular`, `PaperLib.Matrix.EinsteinArray.rank_conjTranspose_mul_self`, `PaperLib.Matrix.EinsteinArray.rank_self_mul_conjTranspose`, `PaperLib.Matrix.EinsteinArray.rank_eq_card_nonzero_eigenvalues_conjTranspose_mul_self`, `PaperLib.Matrix.EinsteinArray.isNonsingular_sq_iff_det_ne_zero`.
- `PaperLib.Matrix.EinsteinArray.IsUnitary`, `PaperLib.Matrix.EinsteinArray.isUnitary_iff_inv_eq_conjTranspose`, `PaperLib.Matrix.EinsteinArray.posDef_iff_entry`.
- `PaperLib.Matrix.EinsteinArray.shape2x2`, `PaperLib.Matrix.EinsteinArray.witnessUnitary2x2x2x2`, `PaperLib.Matrix.EinsteinArray.exists_noncomm_2x2x2x2`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Brazell, Li, Navasca & Tamon 2013](https://doi.org/10.1137/100804577), *Solving Multilinear Systems via Tensor Inversion*; [Sun, Zheng, Bu & Wei 2015](https://doi.org/10.1080/03081087.2015.1083933), *Moore–Penrose inverse of tensors via Einstein product*


### The Einstein Tensor Product, Matrix Flattening, Frobenius Geometry, and Stacked Mode Calculus

`PaperLib.LinearAlgebra.TensorProduct.EinsteinProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/EinsteinProduct/Basic.lean) · 150 public theorems · 30 definitions · 1,282 lines

Flags: 1 formalization caveat

This module develops the canonical algebraic, Frobenius-geometric, and stacked-mode calculus of the **Einstein tensor product** inside `namespace PaperLib.Matrix`, built directly on `Mathlib` and `PaperLib.LinearAlgebra.TensorProduct.{OuterProduct,ModeProduct,Rank}`.

**Main declarations**

- `PaperLib.Matrix.MultiIdx`, `PaperLib.Matrix.EinsteinTensor`, `PaperLib.Matrix.concatDim`, `PaperLib.Matrix.splitMultiIdxEquiv`, `PaperLib.Matrix.unfoldEinsteinEquiv`, `PaperLib.Matrix.einsteinMatrixEquiv`, `PaperLib.Matrix.einsteinRingEquiv`: canonical multi-index carriers, dimension concatenation, multi-index splitting, and linear/ring flattening equivalences.
- `PaperLib.Matrix.einsteinMul`, `PaperLib.Matrix.einsteinMulVec`, `PaperLib.Matrix.einsteinTranspose`, `PaperLib.Matrix.IsEinsteinDiag`, `PaperLib.Matrix.einsteinOne`, `PaperLib.Matrix.IsEinsteinInvertible`, `PaperLib.Matrix.einsteinInv`, `PaperLib.Matrix.einsteinTrace`, `PaperLib.Matrix.einsteinInner`, `PaperLib.Matrix.einsteinFrobNorm`: the Einstein product, tensor–tensor contraction, transpose, diagonal predicate, identity tensor, invertibility and inverse, trace, Frobenius inner product, and Frobenius norm with full flattening and adjointness laws.
- `PaperLib.Matrix.modeRestUpdateEquiv`, `PaperLib.Matrix.modeUnfold_modeProd`, `PaperLib.Matrix.eq_modeProd_iff_modeUnfold`: the $n$-mode matricization identity $\mathcal{C} = \mathcal{A} \times_n B \iff \mathcal{C}_{(n)} = B \mathcal{A}_{(n)}$.
- `PaperLib.Matrix.snocDim`, `PaperLib.Matrix.snocMultiIdxEquiv`, `PaperLib.Matrix.tensorStack`, `PaperLib.Matrix.tensorStackEquiv`, `PaperLib.Matrix.tensorStackSlice`, `PaperLib.Matrix.modeProdLast`, `PaperLib.Matrix.einsteinMulStack`, `PaperLib.Matrix.tensorVecOuter`, `PaperLib.Matrix.isOrthonormalCols_iff_frobeniusInner`, `PaperLib.Matrix.frobeniusInner_mulVec_of_isOrthonormalCols`, `PaperLib.Matrix.frobeniusNorm_mulVec_of_isOrthonormalCols`, `PaperLib.Matrix.einsteinMul_transpose_tensorStack_eq_one_iff`: stacked tensors, last-mode products, Einstein-product / mode-product associativity, tensor–vector outer products, and orthonormal tensor-stack isometries.
- `PaperLib.Matrix.exists_isEinsteinDiag_and_not_fin_two`, `PaperLib.Matrix.exists_isEinsteinInvertible_and_not_fin_two`, `PaperLib.Matrix.exists_einsteinMul_noncomm_fin_two`: concrete order-$(2, 1)$ and $(2, 2)$ non-vacuity and sharpness witnesses.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Brazell, Li, Navasca & Tamon 2013](https://doi.org/10.1137/100804577), *Solving Multilinear Systems via Tensor Inversion*; [Sun, Zheng, Bu & Wei 2015](https://doi.org/10.1080/03081087.2015.1083933), *Moore–Penrose inverse of tensors via Einstein product*; [Liang, Zheng & Zhao 2018](https://doi.org/10.1080/03081087.2018.1500993), *Tensor inversion and its application to the tensor equations with Einstein product*


### Singular Value Decomposition under the Einstein Tensor Product

`PaperLib.LinearAlgebra.TensorProduct.EinsteinProduct.SVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/EinsteinProduct/SVD.lean) · 92 public theorems · 18 definitions · 1,468 lines

Flags: 2 formalization caveats

This module develops the spectral theory of the Einstein singular value decomposition (Einstein SVD) inside `namespace PaperLib.Matrix`, complementing `PaperLib.LinearAlgebra.TensorProduct.EinsteinProduct.Basic`:

1. **Einstein outer products, orthogonal tensors, and Einstein rank** (`PaperLib.Matrix.einsteinOuter`, `PaperLib.Matrix.IsEinsteinOrthogonal`, `PaperLib.Matrix.einsteinRank`): rank-one tensor outer products, orthogonal Einstein tensors characterized via `Matrix.orthogonalGroup`, Frobenius isometry laws, and column-major flattening rank.
2. **Einstein SVD structure, existence, and multi-index diagonal cores** (`PaperLib.Matrix.EinsteinSVD`, `PaperLib.Matrix.exists_einsteinSVD`, `PaperLib.Matrix.canonicalEinsteinSVD`): full orthogonal Einstein SVD $\mathcal{A} = \mathcal{U} *_N \mathcal{S} *_M \mathcal{V}^T$, uniqueness of the nonincreasing singular values, and exact multi-index diagonal structure when $M = N$ with matching modes or $M < N$ with matching leading modes and positive trailing modes.
3. **Dyadic expansion, triplet equations, Parseval, and Eckart–Young–Mirsky** (`EinsteinSVD.trunc`, `EinsteinSVD.IsEinsteinSVD.eq_sum_smul_einsteinOuter`, `EinsteinSVD.IsEinsteinSVD.einsteinMulVec_rightVec`, `EinsteinSVD.IsEinsteinSVD.sq_einsteinFrobNorm_eq_sum_sq`, `EinsteinSVD.IsEinsteinSVD.einsteinFrobNorm_sub_trunc_le_of_einsteinRank_le`): dyadic sum $\sum_{k=1}^r s_k (\mathcal{U}_k \otimes \mathcal{V}_k)$, coupled singular triplet and normal equations, Parseval identity, and Frobenius-norm best rank-$k$ optimality.
4. **Inverse singular triplets** (`PaperLib.Matrix.einsteinRevPerm`, `EinsteinSVD.coreInv`, `EinsteinSVD.invSVD`): positive singular values, explicit factorization of $\mathcal{A}^{-1}$, and reversal of singular triplets for invertible square Einstein tensors.
5. **Non-vacuity and dimension-mismatch sharpness witnesses**: order-`(2, 2)` rank-2 SVD, matched order-`(2, 1)` SVD, and counterexamples separating $\min(\prod I_p, \prod J_q)$ from $\prod \min(I_k, J_k)$ under dimension mismatches.

**Main declarations**

- `PaperLib.Matrix.einsteinOuter`, `PaperLib.Matrix.IsEinsteinOrthogonal`, `PaperLib.Matrix.einsteinRank`.
- `PaperLib.Matrix.EinsteinSVD`, `PaperLib.Matrix.EinsteinSVD.core`, `PaperLib.Matrix.EinsteinSVD.eval`, `PaperLib.Matrix.EinsteinSVD.leftVec`, `PaperLib.Matrix.EinsteinSVD.rightVec`, `PaperLib.Matrix.EinsteinSVD.trunc`, `PaperLib.Matrix.EinsteinSVD.IsEinsteinSVD`, `PaperLib.Matrix.exists_einsteinSVD`, `PaperLib.Matrix.canonicalEinsteinSVD`, `PaperLib.Matrix.isEinsteinSVD_canonicalEinsteinSVD`.
- `PaperLib.Matrix.EinsteinSVD.isEinsteinDiag_core_of_eq`, `PaperLib.Matrix.EinsteinSVD.isEinsteinDiag_core_of_matched_lt`, `PaperLib.Matrix.EinsteinSVD.IsEinsteinSVD.eq_sum_smul_einsteinOuter`, `PaperLib.Matrix.EinsteinSVD.IsEinsteinSVD.einsteinMulVec_rightVec`, `PaperLib.Matrix.EinsteinSVD.IsEinsteinSVD.einsteinMulVec_transpose_leftVec`, `PaperLib.Matrix.EinsteinSVD.IsEinsteinSVD.sq_einsteinFrobNorm_eq_sum_sq`, `PaperLib.Matrix.EinsteinSVD.IsEinsteinSVD.einsteinFrobNorm_sub_trunc_le_of_einsteinRank_le`.
- `PaperLib.Matrix.einsteinRevPerm`, `PaperLib.Matrix.EinsteinSVD.coreInv`, `PaperLib.Matrix.EinsteinSVD.invSVD`, `PaperLib.Matrix.EinsteinSVD.IsEinsteinSVD.invSVD_isEinsteinSVD`.
- `PaperLib.Matrix.exists_einsteinSVD_rank_two_fin_two`, `PaperLib.Matrix.exists_einsteinSVD_matched_order_two_one`, `PaperLib.Matrix.exists_einsteinRank_gt_prod_min_fin_two_three`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Brazell, Li, Navasca & Tamon 2013](https://doi.org/10.1137/100804577), *Solving Multilinear Systems via Tensor Inversion*; [Sun, Zheng, Bu & Wei 2015](https://doi.org/10.1080/03081087.2015.1083933), *Moore–Penrose inverse of tensors via Einstein product*


### Column-Major Unfolding Isomorphisms for Einstein Tensors

`PaperLib.LinearAlgebra.TensorProduct.EinsteinUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/EinsteinUnfolding.lean) · 45 public theorems · 4 definitions · 530 lines

This module connects order-`(M + N)` Einstein tensors (`PaperLib.Matrix.EinsteinArray`) to standard matrices and vectors via the canonical column-major multi-index bijection `Matrix.colMajorEquiv` and vectorization `Matrix.colMajorVecEquiv` from `PaperLib.LinearAlgebra.TensorProduct.OuterProduct`:

- **Column-major multi-index recurrences and 1-based indexing**: base and Horner recurrence lemmas `PaperLib.Matrix.val_colMajorEquiv_zero` and `PaperLib.Matrix.val_colMajorEquiv_castSucc`, together with the 1-based column-major formula `PaperLib.Matrix.EinsteinArray.ivecOneBased` and its sum expansions.
- **Linear and algebra unfolding isomorphisms**: `PaperLib.Matrix.EinsteinArray.unfoldLinearEquiv` and `PaperLib.Matrix.EinsteinArray.unfoldAlgEquiv`, a column-tensor bridge to `Matrix.colMajorVecEquiv`, and full preservation of Einstein multiplication (`*`), conjugate transposition (`ᴴ`), scalar action (`•`), identity (`1`), nonsingular inverse (`⁻¹`), diagonality, Hermitian symmetry, unitarity, determinant, rank, nonsingularity, eigenpairs, eigenvalues, and positive definiteness.
- **Concrete `2 × 2 × 2 × 2` witness**: explicit non-diagonal real Hermitian positive-definite tensor `PaperLib.Matrix.EinsteinArray.witnessTensor2x2x2x2` over `PaperLib.Matrix.EinsteinArray.shape2x2` with eigenpair `(7, 1)`, determinant `189`, nonsingularity, and `rank (Aᴴ * A) = 4`.

**Main declarations**

- `PaperLib.Matrix.val_colMajorEquiv_zero`, `PaperLib.Matrix.val_colMajorEquiv_castSucc`.
- `PaperLib.Matrix.EinsteinArray.ivecOneBased`, `PaperLib.Matrix.EinsteinArray.ivecOneBased_eq_sum`, `PaperLib.Matrix.EinsteinArray.ivecOneBased_eq_sum_Ioi`.
- `PaperLib.Matrix.EinsteinArray.unfoldLinearEquiv`, `PaperLib.Matrix.EinsteinArray.unfoldAlgEquiv`, `PaperLib.Matrix.EinsteinArray.unfoldLinearEquiv_vecToColTensor_apply`, `PaperLib.Matrix.EinsteinArray.colMajorVecEquiv_colTensorToVec`.
- `PaperLib.Matrix.EinsteinArray.unfoldLinearEquiv_mul`, `PaperLib.Matrix.EinsteinArray.unfoldAlgEquiv_mul`, `PaperLib.Matrix.EinsteinArray.unfoldLinearEquiv_conjTranspose`, `PaperLib.Matrix.EinsteinArray.unfoldLinearEquiv_inv`, `PaperLib.Matrix.EinsteinArray.unfold_isDiagonal`, `PaperLib.Matrix.EinsteinArray.unfold_isHermitian`, `PaperLib.Matrix.EinsteinArray.unfold_isUnitary`, `PaperLib.Matrix.EinsteinArray.unfold_det`, `PaperLib.Matrix.EinsteinArray.unfold_rank`, `PaperLib.Matrix.EinsteinArray.unfold_isNonsingular`, `PaperLib.Matrix.EinsteinArray.unfold_isEigenpair_iff`, `PaperLib.Matrix.EinsteinArray.unfold_isEigenvalue_iff`, `PaperLib.Matrix.EinsteinArray.unfold_posDef`.
- `PaperLib.Matrix.EinsteinArray.witnessTensor2x2x2x2`, `PaperLib.Matrix.EinsteinArray.witnessTensor2x2x2x2_not_isDiagonal`, `PaperLib.Matrix.EinsteinArray.witnessTensor2x2x2x2_posDef`, `PaperLib.Matrix.EinsteinArray.witnessTensor2x2x2x2_det`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Brazell, Li, Navasca & Tamon 2013](https://doi.org/10.1137/100804577), *Solving Multilinear Systems via Tensor Inversion*; [Sun, Zheng, Bu & Wei 2015](https://doi.org/10.1080/03081087.2015.1083933), *Moore–Penrose inverse of tensors via Einstein product*


### Symmetric Monoidal Structure on Koszul-Signed Graded Tensor Products

`PaperLib.LinearAlgebra.TensorProduct.GradedTensorMonoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/GradedTensorMonoidal.lean) · 30 public theorems · 11 definitions · 704 lines

This module constructs the symmetric monoidal operations on Koszul-signed graded tensor products (`TauCeti.gradedTensorGrading`) of internally `ℤ`-graded algebras over a commutative ring `R`, including functoriality, Koszul symmetric braiding, left and right unitors against `TauCeti.trivialGrading R R`, and Koszul-signed associators. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.gradedTensorMap`: functorial action of `gradedTensorGrading` on pairs of graded `R`-algebra homomorphisms.
- `PaperLib.gradedTensorBraiding`: Koszul-signed symmetric braiding upgrading `GradedTensorProduct.comm`.
- `PaperLib.gradedOfId`, `PaperLib.gradedTensorLid`, `PaperLib.gradedTensorLidSymm`, `PaperLib.gradedTensorRid`, `PaperLib.gradedTensorRidSymm`: graded unit inclusion and inverse left/right graded unitors against `trivialGrading R R`.
- `PaperLib.gradedTensorAssoc`, `PaperLib.gradedTensorAssocSymm`: inverse Koszul-signed graded associators for triple graded tensor products.

**Main results**

- `PaperLib.gradedTensorMap_def`, `PaperLib.gradedTensorMap_tmul`, `PaperLib.gradedTensorMap_id`, `PaperLib.gradedTensorMap_comp`: unfolding, pure-tensor evaluation, identity, and composition laws for `PaperLib.gradedTensorMap`.
- `PaperLib.gradedTensorBraiding_def`, `PaperLib.gradedTensorBraiding_coe_tmul_coe`, `PaperLib.gradedTensorBraiding_tmul_one`, `PaperLib.gradedTensorBraiding_one_tmul`, `PaperLib.gradedTensorBraiding_comp_self`, `PaperLib.gradedTensorBraiding_apply_apply`: characterization, pure-tensor Koszul sign rule, unit evaluations, and involution identities for `PaperLib.gradedTensorBraiding`.
- `PaperLib.gradedOfId_def`, `PaperLib.gradedOfId_apply`, `PaperLib.gradedTensorLid_def`, `PaperLib.gradedTensorLid_tmul`, `PaperLib.gradedTensorLidSymm_apply`, `PaperLib.gradedTensorLid_comp_symm`, `PaperLib.gradedTensorLidSymm_comp`, `PaperLib.gradedTensorRid_def`, `PaperLib.gradedTensorRid_tmul`, `PaperLib.gradedTensorRidSymm_apply`, `PaperLib.gradedTensorRid_comp_symm`, `PaperLib.gradedTensorRidSymm_comp`: unfolding, evaluation, and two-sided inverse laws for the left and right graded unitors.
- `PaperLib.gradedTensorAssoc_def`, `PaperLib.gradedTensorAssoc_tmul`, `PaperLib.gradedTensorAssocSymm_def`, `PaperLib.gradedTensorAssocSymm_tmul`, `PaperLib.gradedTensorAssocSymm_comp_gradedTensorAssoc`, `PaperLib.gradedTensorAssoc_comp_gradedTensorAssocSymm`, `PaperLib.gradedTensorAssocSymm_gradedTensorAssoc`, `PaperLib.gradedTensorAssoc_gradedTensorAssocSymm`: unfolding, pure-tensor evaluation, and two-sided inverse identities for the Koszul-signed graded associators.

**Literature-linked results**

- *theorem, close match* — Verifies invertibility and coherence identities for the associator and unitors of Koszul-signed graded tensor products. (2 declarations; Bourbaki 1998; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Multilinear Rank, Higher-Order SVD, and Sequentially Truncated HOSVD

`PaperLib.LinearAlgebra.TensorProduct.HigherOrderSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/HigherOrderSVD.lean) · 54 public theorems · 10 definitions · 1,115 lines

This module develops mode-`k` unfolding injectivity, algebraic laws, and Frobenius norm isometry, the multilinear rank tuple `Matrix.multilinearRank` and its exact orthogonal Tucker characterization, leading left singular factor extraction from `Matrix.FullSVD` and general column-indexed matrices, and both the truncated HOSVD (`Matrix.truncatedHOSVD`) and Sequentially Truncated HOSVD (`Matrix.seqTruncatedHOSVD`) with unconditional `√d` quasi-optimality in the Frobenius norm.

**Public declarations** (extracted from source; the module docstring lists none)

`modeUnfold_injective`, `modeUnfold_zero`, `modeUnfold_eq_zero_iff`, `modeUnfold_add`, `modeUnfold_sub`, `modeUnfold_smul`, `modeUnfold_modeEndo`, `frobeniusNorm_modeUnfold_sq`, `frobeniusNorm_modeUnfold`, `multilinearRank`, `multilinearRank_def`, `multilinearRank_apply`, `multilinearRank_zero`, `multilinearRank_eq_zero_iff`, `multilinearRank_le_dim`, `multilinearRank_le_cpRank`, `multilinearRank_smul_eq`, `multilinearRank_multilinearContract_le_left`, `multilinearRank_multilinearContract_le_right`, `multilinearRank_multilinearContract_le`, `multilinearRank_tuckerDecomp_eval_le`, `exists_orthonormalCols_extension`, `exists_orthogonal_tuckerDecomp_multilinearRank`, `multilinearRank_le_iff_exists_orthogonal_tuckerDecomp`, `FullSVD.leadingLeftCols`, `FullSVD.leadingLeftCols_def`, `FullSVD.leadingLeftCols_apply`, `FullSVD.IsFullSVD.isOrthonormalCols_leadingLeftCols`, `FullSVD.IsFullSVD.rank_leadingLeftCols_proj`, `FullSVD.IsFullSVD.frobenius_sub_leadingLeftCols_proj_sq`, `FullSVD.IsFullSVD.frobenius_sub_leadingLeftCols_proj_le_of_rank_le`, `FullSVD.IsFullSVD.leadingLeftCols_transpose_mul`, `leadingLeftSingularMatrix`, `leadingLeftSingularMatrix_def`, `isOrthonormalCols_leadingLeftSingularMatrix`, `rank_leadingLeftSingularMatrix_proj`, `frobenius_sub_leadingLeftSingularMatrix_proj_le_of_rank_le`, `frobenius_sub_leadingLeftSingularMatrix_proj_sq`, `truncatedHOSVD`, `truncatedHOSVD_def` …

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*; [Vannieuwenhoven, Vandebril & Meerbergen 2012](https://doi.org/10.1137/110836067), *A New Truncation Strategy for the Higher-Order Singular Value Decomposition*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Truncated HOSVD, Top Singular Projector Residuals, and Orthonormal Sandwich SVD

`PaperLib.LinearAlgebra.TensorProduct.Hosvd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/Hosvd.lean) · 31 public theorems · 4 definitions · 1,036 lines

Exact Frobenius projector residual formulas and Eckart–Young projector optimality for top-`r` left singular bases (`Matrix.IsTopLeftSingularBasis`), orthonormal sandwich lifting of compact and ordered thin SVDs (`Matrix.CompactSVD.liftOrthonormal`), and the truncated Higher-Order Singular Value Decomposition (`Matrix.hosvd`) with De Lathauwer–De Moor–Vandewalle modewise tail bounds, `√d`-quasi-optimality, and Stiefel compactness existence of global best Tucker approximations.

**Main declarations**

- `Matrix.singularValue_eq_zero_of_min_card_le`, `Matrix.IsTopLeftSingularBasis.frobenius_norm_one_sub_mul_transpose_mul_sq`, `Matrix.IsTopLeftSingularBasis.frobenius_norm_one_sub_mul_transpose_mul_sq_card_right`, `Matrix.IsTopLeftSingularBasis.le_frobenius_norm_one_sub_proj_mul_sq`, `Matrix.CompactSVD.IsOrderedThinSVD.isTopLeftSingularBasis_submatrix`: zero-tail property of singular values beyond `min |m| |n|`, exact Frobenius residual of top-`r` left singular projectors, Eckart–Young projector optimality, and thin-SVD extraction.
- `Matrix.CompactSVD.liftOrthonormal`, `Matrix.CompactSVD.IsCompactSVD.liftOrthonormal`, `Matrix.CompactSVD.IsOrderedThinSVD.liftOrthonormal`, `Matrix.singularValue_orthonormal_mul_mul_transpose`, `Matrix.IsTopLeftSingularBasis.orthonormal_mul`: orthonormal sandwich SVD lifting.
- `Matrix.hosvdFactor`, `Matrix.hosvd`, `Matrix.hosvdModeTailSq`, `Matrix.sq_frobeniusNorm_sub_hosvd_eval_le_sum`, `Matrix.frobeniusNorm_sub_hosvd_eval_le_sqrt_sum`, `Matrix.sq_frobeniusNorm_sub_hosvd_eval_le_mul_of_rank_le`, `Matrix.frobeniusNorm_sub_hosvd_eval_le_sqrt_mul_of_rank_le`, `Matrix.TuckerDecomp.rank_modeUnfold_eval_le`, `Matrix.frobeniusNorm_sub_hosvd_eval_le_sqrt_mul_of_tucker`, `Matrix.exists_best_tuckerDecomp`: truncated HOSVD, modewise tail bounds, `√d`-quasi-optimality, and existence of a global best Tucker approximation.
- `Matrix.exists_three_mode_hosvd_last_mode_pos`: concrete `d = 3` sharpness witness for the final mode tail term.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Multi-Mode Kronecker Products and Co-Lexicographic Tensor Vectorization

`PaperLib.LinearAlgebra.TensorProduct.Kronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/Kronecker.lean) · 74 public theorems · 18 definitions · 1,028 lines

Co-lexicographic multi-index linearization, Euclidean and Lebesgue-measure-preserving tensor vectorization, order-2 matrix-to-tensor bridges, and co-lexicographically linearized multi-mode Kronecker products `PaperLib.Matrix.piKroneckerMat` over `ℝ` (extending `Matrix.piKronecker`).

**Main declarations**

- `PaperLib.RealTensor.piFinEquivColex`: co-lexicographic equivalence `((i : Fin d) → Fin (n i)) ≃ Fin (∏ i : Fin d, n i)` where mode `0` varies fastest.
- `PaperLib.RealTensor.vec`, `PaperLib.RealTensor.vecLinearEquiv`, `PaperLib.RealTensor.vecMeasurableEquiv`, `PaperLib.RealTensor.volume_preserving_vecMeasurableEquiv`: co-lexicographic tensor vectorization as a linear equivalence and volume-preserving measurable equivalence onto `EuclideanSpace ℝ (Fin (∏ i, n i))`.
- `PaperLib.RealTensor.matrixEquivTensorTwo`, `PaperLib.RealTensor.matrixMeasurableEquivTensorTwo`, `PaperLib.RealTensor.volume_preserving_matrixMeasurableEquivTensorTwo`, `PaperLib.RealTensor.vec_matrixEquivTensorTwo`: isometric, volume-preserving, and vectorization bridges between `Matrix (Fin k) (Fin m) ℝ` and `PaperLib.RealTensor 2 ![k, m]`.
- `PaperLib.Matrix.piKroneckerMat`: co-lexicographically linearized multi-mode Kronecker product on `Fin (∏ i, n i)`, together with transposition, scaling, determinant (`PaperLib.Matrix.det_piKronecker`, `PaperLib.Matrix.det_piKronecker_of_pos`), unconditional nonsingular inverse (`PaperLib.Matrix.inv_piKronecker`, `PaperLib.Matrix.inv_piKroneckerMat`), symmetry/Hermitian, positive-semidefinite, and positive-definite preservation laws.
- `PaperLib.Matrix.piKronecker_two_eq`, `PaperLib.Matrix.piKroneckerMat_two_eq`, `PaperLib.RealTensor.inner_piKronecker_two_eq_trace`: order-2 Kronecker product and trace-pairing bridges.
- `PaperLib.Matrix.orderThreeKronWitness`, `PaperLib.RealTensor.orderThreeKronTensor`: concrete `2 × 3 × 2` positive-definite multi-mode Kronecker and vectorization witnesses.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Multi-Mode Tensor Vectorization and Iterated Kronecker Products

`PaperLib.LinearAlgebra.TensorProduct.KroneckerVec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/KroneckerVec.lean) · 34 public theorems · 5 definitions · 527 lines

This module develops column-major tensor vectorization (`Matrix.tensorVec`), arbitrary-order iterated Kronecker matrix products (`Matrix.iterKron`), the multi-mode Kolda–Bader vectorization identity linking `(iterKron J) *ᵥ tensorVec X` to `Matrix.multilinearContract` and `Matrix.seqModeProd`, and Kronecker-sum matrix families (`Matrix.kronSummand`, `Matrix.kronSum`) with Galerkin congruence identities inside `namespace Matrix`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.tensorVec`: reverse-colexicographic (column-major, mode `0` fastest) vectorization of a `d`-mode tensor `X : ((k : Fin d) → Fin (n k)) → R` along `Matrix.colMajorEquiv n`.
- `Matrix.iterKron`: recursive reverse-order iterated Kronecker product `J (d - 1) ⊗ₖ ⋯ ⊗ₖ J 0`.
- `Matrix.kronSummand`: single-mode Kronecker summand `iterKron (Function.update M l (K l))`.
- `Matrix.kronSum`: multi-mode Kronecker sum `∑ l : Fin d, kronSummand K M l`.

**Main results**

- `Matrix.tensorVec_eq_colMajorVecEquiv`, `Matrix.tensorVec_inj`, `Matrix.tensorVec_two`: equivalence with `Matrix.colMajorVecEquiv`, injectivity, and two-mode identification with `Matrix.vec`.
- `Matrix.iterKron_one`, `Matrix.iterKron_mul_iterKron`, `Matrix.iterKron_transpose`, `Matrix.iterKron_conjTranspose`: identity, mixed-product multiplicativity, and transpose / conjugate-transpose laws.
- `Matrix.iterKron_mulVec_tensorVec`, `Matrix.iterKron_mulVec_tensorVec_seqModeProd`, `Matrix.iterKron_mulVec_iteratedKroneckerVec`: multi-mode Kolda–Bader vectorization identity, sequential-folding form via `Matrix.seqModeProd`, and rank-one action on `Matrix.iteratedKroneckerVec`.
- `Matrix.iterKron_transpose_mul_kronSummand_mul_iterKron`, `Matrix.iterKron_transpose_mul_kronSum_mul_iterKron`, `Matrix.iterKron_conjTranspose_mul_kronSummand_mul_iterKron`, `Matrix.iterKron_conjTranspose_mul_kronSum_mul_iterKron`: Galerkin projection congruence identities for Kronecker summands and Kronecker sums.
- `Matrix.exists_iterKron_mulVec_tensorVec_witness`, `Matrix.exists_kronSum_galerkin_witness`, `Matrix.exists_iterKron_not_injective_witness`: concrete `2 × 2` non-vacuity and sharpness witnesses.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Matrix–Tensor Mode Products, Orthonormal Columns, and Mode Projectors

`PaperLib.LinearAlgebra.TensorProduct.ModeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/ModeProduct.lean) · 81 public theorems · 16 definitions · 934 lines

This module develops matrices with orthonormal columns (`Matrix.IsOrthonormalCols`), heterogeneous all-mode multilinear contractions, rectangular single-mode products with sequential folding, and grid-preserving square mode endomorphisms and prefix projectors with Pythagorean Frobenius error decompositions inside `namespace Matrix`.

**Main declarations**

- `Matrix.IsOrthonormalCols`, `Matrix.givensFinTwo`: rectangular matrices satisfying `Qᵀ * Q = 1`, injectivity, rank, Gram and recovery laws, and nontrivial `Fin 2` witnesses.
- `Matrix.multilinearContract`, `Matrix.multilinearContractLinearMap`, `Matrix.frobeniusInner_multilinearContract_left`, `Matrix.frobeniusNorm_multilinearContract_of_isOrthonormalCols`: all-mode multilinear contraction, rank-one and composition calculus, transpose adjointness, and Frobenius isometry.
- `Matrix.modeProd`, `Matrix.modeProdLinearMap`, `Matrix.seqModeProd`, `Matrix.seqModeProd_eq_multilinearContract`: rectangular single-mode matrix–tensor products, same-mode composition, distinct-mode commutativity, and sequential folding across `Fin d`.
- `Matrix.singleModeEndo`, `Matrix.modeEndo`, `Matrix.modeEndoLinearMap`, `Matrix.prefixProjMatrix`, `Matrix.sq_frobeniusNorm_sub_multilinearContract_proj_eq_sum`: square mode endomorphisms and sequential Pythagorean error decomposition for mode projectors.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*


### Tensor Spectral Norm, Nuclear Norm, Nuclear Rank, and Dual-Norm Duality

`PaperLib.LinearAlgebra.TensorProduct.NuclearNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/NuclearNorm.lean) · 66 public theorems · 8 definitions · 1,353 lines

Canonical unit rank-one atom set, tensor spectral norm, unit-factor rank-one decompositions, tensor nuclear norm, Friedland–Lim nuclear decomposition attainment, nuclear rank, and dual-norm duality on `PaperLib.RealTensor d n := EuclideanSpace ℝ ((j : Fin d) → Fin (n j))` for all tensor orders `d : ℕ` and mode dimensions `n : Fin d → ℕ`:

- **Unit rank-one atom set (`PaperLib.RealTensor.unitOuterProdSet`)**: compactness, negation symmetry for `0 < d`, unit Euclidean norm, nonemptiness iff `∀ j, 0 < n j`, subsingleton degeneracy when `∃ j, n j = 0`, and connectedness when `∀ j, 0 < n j` and `2 ≤ ∏ j, n j` (`PaperLib.RealTensor.isPreconnected_unitOuterProdSet`, `PaperLib.RealTensor.isConnected_unitOuterProdSet`).
- **Tensor spectral norm (`PaperLib.RealTensor.spectralNorm`)**: variational supremum over unit rank-one tuples, attainment (`PaperLib.RealTensor.isGreatest_abs_eval_spectralNorm`, `PaperLib.RealTensor.isGreatest_eval_spectralNorm`), norm laws for all `(d, n)`, Frobenius bounds, continuity, and compact sublevel sets (`PaperLib.RealTensor.isCompact_setOf_spectralNorm_le`).
- **Tensor nuclear norm and nuclear rank (`PaperLib.RealTensor.IsUnitRankOneDecomp`, `PaperLib.RealTensor.nuclearNorm`, `PaperLib.RealTensor.IsNuclearDecomp`, `PaperLib.RealTensor.nuclearRank`)**: unit-factor decompositions for all `(d, n)`, norm laws, exact rank-one formula `PaperLib.RealTensor.nuclearNorm_outerProd`, continuity, Friedland–Lim convex-hull characterization and attainment (`PaperLib.RealTensor.inv_nuclearNorm_smul_mem_convexHull`, `PaperLib.RealTensor.exists_isNuclearDecomp`, `PaperLib.RealTensor.isLeast_nuclearNorm`), and minimal nuclear rank (`PaperLib.RealTensor.exists_isNuclearDecomp_nuclearRank`, `PaperLib.RealTensor.nuclearRank_pos_iff`).
- **Dual-norm duality and concrete witness**: duality bound `PaperLib.RealTensor.abs_inner_le_nuclearNorm_mul_spectralNorm`, bidirectional dual attainment (`PaperLib.RealTensor.isGreatest_inner_spectralUnitBall_nuclearNorm`, `PaperLib.RealTensor.isGreatest_inner_nuclearUnitBall_spectralNorm`), and the `2 × 2 × 2` witness `PaperLib.RealTensor.diagOrderThreeWitness` (`e₀ ⊗ e₀ ⊗ e₀ + e₁ ⊗ e₁ ⊗ e₁`) having `spectralNorm = 1`, `nuclearNorm = 2`, and `nuclearRank = 2`.

**Main declarations**

- `PaperLib.RealTensor.unitOuterProdSet`, `PaperLib.RealTensor.isCompact_unitOuterProdSet`, `PaperLib.RealTensor.neg_mem_unitOuterProdSet`, `PaperLib.RealTensor.unitOuterProdSet_nonempty_iff`, `PaperLib.RealTensor.subsingleton_of_not_forall_pos`, `PaperLib.RealTensor.isPreconnected_unitOuterProdSet`, `PaperLib.RealTensor.isConnected_unitOuterProdSet`.
- `PaperLib.RealTensor.spectralNorm`, `PaperLib.RealTensor.spectralNorm_eq_sSup_eval`, `PaperLib.RealTensor.isGreatest_abs_eval_spectralNorm`, `PaperLib.RealTensor.isGreatest_eval_spectralNorm`, `PaperLib.RealTensor.spectralNorm_le_norm`, `PaperLib.RealTensor.norm_le_sqrt_prod_mul_spectralNorm`, `PaperLib.RealTensor.continuous_spectralNorm`, `PaperLib.RealTensor.isCompact_setOf_spectralNorm_le`.
- `PaperLib.RealTensor.IsUnitRankOneDecomp`, `PaperLib.RealTensor.nuclearNorm`, `PaperLib.RealTensor.IsNuclearDecomp`, `PaperLib.RealTensor.nuclearRank`, `PaperLib.RealTensor.exists_isUnitRankOneDecomp`, `PaperLib.RealTensor.norm_le_nuclearNorm`, `PaperLib.RealTensor.nuclearNorm_outerProd`, `PaperLib.RealTensor.continuous_nuclearNorm`, `PaperLib.RealTensor.inv_nuclearNorm_smul_mem_convexHull`, `PaperLib.RealTensor.exists_isNuclearDecomp`, `PaperLib.RealTensor.isLeast_nuclearNorm`, `PaperLib.RealTensor.exists_isNuclearDecomp_nuclearRank`.
- `PaperLib.RealTensor.abs_inner_le_nuclearNorm_mul_spectralNorm`, `PaperLib.RealTensor.isGreatest_inner_spectralUnitBall_nuclearNorm`, `PaperLib.RealTensor.nuclearNorm_eq_sSup_inner_spectralNorm_le_one`, `PaperLib.RealTensor.isGreatest_inner_nuclearUnitBall_spectralNorm`, `PaperLib.RealTensor.spectralNorm_eq_sSup_inner_nuclearNorm_le_one`, `PaperLib.RealTensor.diagOrderThreeWitness`.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Friedland & Lim 2016](https://doi.org/10.1090/mcom/3239), *Nuclear norm of higher-order tensors*; [Hillar & Lim 2013](https://doi.org/10.1145/2512329), *Most Tensor Problems Are NP-Hard*


### Equivariant Weighted Simplicial Complex Decompositions of Tensors and Matrices

`PaperLib.LinearAlgebra.TensorProduct.OmegaGDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/OmegaGDecomp.lean) · 114 public theorems · 17 definitions · 1,420 lines

This module develops generalized `(Ω, G)` decompositions of multiway tensors and multipartite matrices indexed by a weighted simplicial complex `Ω` and a compatible group action `A : WSCAction G Ω`, together with their `ℕ∞`-valued ranks inside `namespace Matrix`.

**Main declarations**

- `Matrix.HasOmegaTensorDecomp`, `Matrix.eOmegaTensorRank`: heterogeneous `Ω`-tensor decomposition and extended rank for multiway coordinate arrays `(∀ i, α i) → R`.
- `Matrix.HasOmegaGDecomp`, `Matrix.HasNonnegOmegaGDecomp`, `Matrix.HasPSDOmegaGDecomp`, `Matrix.HasMatOmegaGDecomp`, `Matrix.HasSepOmegaGDecomp`, `Matrix.HasPuriOmegaGDecomp`: the six `(Ω, G)` decomposition predicates.
- `Matrix.eOmegaGRank`, `Matrix.eNonnegOmegaGRank`, `Matrix.ePSDOmegaGRank`, `Matrix.eMatOmegaGRank`, `Matrix.eSepOmegaGRank`, `Matrix.ePuriOmegaGRank`: corresponding `ℕ∞`-valued ranks.
- Structural API: trivial-action bridge, rank monotonicity, `ℕ∞` rank thresholds, zero-element characterizations, order/positivity implications, positive scalar invariance, CP-rank bridges on `fullSimplexWSC`, and non-vacuity/sharpness witnesses.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Fawzi, Gouveia, Parrilo et al. 2015](https://doi.org/10.1007/s10107-015-0922-1), *Positive semidefinite rank*; [De las Cuevas, Klingler & Netzer 2021](https://doi.org/10.1063/5.0033876), *Approximate tensor decompositions: Disappearance of many separations*; [De las Cuevas, Schuch, Pérez-García & Cirac 2013](https://doi.org/10.1088/1367-2630/15/12/123021), *Purifications of multipartite states: limitations and constructive methods*


### Structure Tensor Representation, Diagonal Matrix Correspondence, and Cyclic PSD Border Rank

`PaperLib.LinearAlgebra.TensorProduct.OmegaGStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/OmegaGStructure.lean) · 24 public theorems · 7 definitions · 1,289 lines

This module develops the structure tensor `Matrix.structureTensor` of a finite weighted simplicial complex `Ω`, establishes structure-tensor representations for unconstrained and PSD `(Ω, G)` tensor decompositions, proves the diagonal matrix correspondence `Matrix.diagTensorMatrix` identifying unconstrained, nonnegative, and PSD `(Ω, G)` tensor decompositions (and ranks) with matrix, separable, and purification `(Ω, G)` decompositions (and ranks), states the open conjecture `Matrix.CyclicPSDBorderRankGapConjecture`, and provides concrete sanity and sharpness witnesses inside `namespace Matrix`.

**Main declarations**

- `Matrix.structureTensor`: the `0`/`1`-valued structure tensor `(∀ i : V, Ω.IncidentCopy i → Fin r) → R` of `Ω` at bond dimension `r`.
- `Matrix.restrict_injective`, `Matrix.structureTensor_eq_ite`, `Matrix.hasOmegaTensorDecomp_structureTensor`: injectivity of global-to-local restriction when `Nonempty V`, the indicator characterization of `structureTensor`, and the canonical `HasOmegaTensorDecomp` witness for `structureTensor`.
- `Matrix.hasOmegaGDecomp_iff_exists_piMulVec`, `Matrix.hasPSDOmegaGDecomp_iff_exists_structureTensor`: structure-tensor representations for `HasOmegaGDecomp` and `HasPSDOmegaGDecomp`.
- `Matrix.diagTensorMatrix`, `Matrix.posSemidef_diagTensorMatrix_iff`: embedding of tensors as diagonal matrices and its PSD characterization over `[RCLike 𝕜]`.
- `Matrix.hasOmegaGDecomp_iff_hasMatOmegaGDecomp_diag`, `Matrix.eOmegaGRank_diagTensorMatrix`, `Matrix.hasNonnegOmegaGDecomp_iff_hasSepOmegaGDecomp_diag`, `Matrix.eNonnegOmegaGRank_diagTensorMatrix`, `Matrix.hasPuriOmegaGDecomp_diag_imp_hasPSDOmegaGDecomp`, `Matrix.hasPSDOmegaGDecomp_iff_hasPuriOmegaGDecomp_diag`, `Matrix.ePSDOmegaGRank_diagTensorMatrix`: diagonal matrix equivalences and rank identities.
- `Matrix.CyclicPSDBorderRankGapConjecture`: open border-rank gap conjecture for PSD `(cycleWSC n, PUnit)` decompositions.
- Concrete evaluation, cyclic rank, border-rank, negativity, and non-external sharpness witnesses.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Fawzi, Gouveia, Parrilo et al. 2015](https://doi.org/10.1007/s10107-015-0922-1), *Positive semidefinite rank*; [De las Cuevas, Klingler & Netzer 2021](https://doi.org/10.1063/5.0033876), *Approximate tensor decompositions: Disappearance of many separations*; [De las Cuevas, Schuch, Pérez-García & Cirac 2013](https://doi.org/10.1088/1367-2630/15/12/123021), *Purifications of multipartite states: limitations and constructive methods*


### Multi-Mode Outer Products, Column-Major Vectorization, and Frobenius Geometry

`PaperLib.LinearAlgebra.TensorProduct.OuterProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/OuterProduct.lean) · 99 public theorems · 13 definitions · 862 lines

This module develops the multilinear and Euclidean coordinate calculus of finite multiway arrays `(d : ι) → Θ d → R` inside `namespace Matrix`: rank-one outer products, mode permutations, sesquilinear pairings and Petrov–Galerkin mode contractions, reverse-colexicographic (column-major) vectorization and iterated Kronecker vector products, and real Frobenius inner products and norms with their `EuclideanSpace` isometry bridge.

**Main declarations**

- `Matrix.outerProd`, `Matrix.outerProdLinearMap`, `Matrix.sum_outerProd`, `Matrix.permuteModes`, `Matrix.dotProduct_star_outerProd`, `Matrix.forall_dotProduct_star_eq_iff`: rank-one outer products, mode-permutation linear equivalences, discrete Fubini factorization, and sesquilinear coordinate pairing extensionality.
- `Matrix.modeContract`, `Matrix.modeContractLinearMap`, `Matrix.dotProduct_star_outerProd_update_eq_modeContract`, `Matrix.forall_dotProduct_star_outerProd_update_eq_iff`, `Matrix.integral_sum_mul_eq_dotProduct_mulVec`: Petrov–Galerkin mode-$k$ contraction, rank-one adjointness, variational residual equivalence, and Bochner integral representation of matrix bilinear forms.
- `Matrix.castDimTensor`, `Matrix.colMajorEquiv`, `Matrix.colMajorVecEquiv`, `Matrix.vecKronecker`, `Matrix.iteratedKroneckerVec`, `Matrix.colMajorVecEquiv_two_eq_vecLinearEquiv`, `Matrix.colMajorVecEquiv_outerProd_eq_iteratedKroneckerVec`: column-major vectorization, bridge to `Matrix.vecLinearEquiv` in two modes, and recursive Kronecker factorization of outer products.
- `Matrix.tensorEuclideanEquiv`, `Matrix.frobeniusInner`, `Matrix.frobeniusNorm`, `Matrix.frobeniusInner_eq_inner`, `Matrix.frobeniusNorm_eq_norm`, `Matrix.sq_frobeniusNorm_sum_of_pairwise_orthogonal`: real Frobenius Hilbert geometry, Euclidean space isometry bridge, Cauchy–Schwarz and triangle inequalities, and Pythagorean orthogonality.
- `Matrix.exists_frobeniusNorm_outerProd_eq_one_fin_two`, `Matrix.exists_orthogonal_outerProd_fin_two`: concrete nontrivial rank-one norm and orthogonal outer-product witnesses on `(Fin 2 → Fin 2) → ℝ`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Mode-$k$ Tensor Folding, Overlapped Tensor Trace Norm, and Thin SVD Leverage Scores

`PaperLib.LinearAlgebra.TensorProduct.OverlappedTraceNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/OverlappedTraceNorm.lean) · 68 public theorems · 9 definitions · 1,080 lines

This module develops three reusable primitives in multilinear and numerical linear algebra inside `namespace Matrix`:

1. **Mode-$k$ tensor folding and fiber partitions** (`Matrix.modeSplitEquiv`, `Matrix.modeFold`, `Matrix.modeUnfoldLinearEquiv`, `Matrix.modeFiber`): exact two-sided inverse to `Matrix.modeUnfold`, linear equivalence and real Frobenius inner-product/norm preservation, and disjoint mode-$k$ fiber partitions of multi-index arrays.
2. **Overlapped tensor trace (nuclear) norm** (`Matrix.tensorTraceNorm`): weighted sum `∑ k, α k * (modeUnfold k X).traceNorm` of mode-$k$ matrix trace norms, proved to be a continuous, convex, coercive norm for `0 < d` and `∀ k, 0 < α k` (`frobeniusNorm_le_traceNorm`, `frobeniusNorm_le_tensorTraceNorm`), guaranteeing global minimizer existence on nonempty closed affine subspaces (`exists_min_tensorTraceNorm_on_affine`).
3. **Rectangular thin SVD and normalized leverage scores** (`Matrix.exists_thinSVD`, `Matrix.leftLeverageScore`, `Matrix.rightLeverageScore`, `Matrix.matrixElemLeverageScore`, `Matrix.tensorLeverageScore`): existence of rectangular thin singular value decompositions `A = U * diagonal σ * Vᴴ` with positive singular values, SVD-basis invariance of normalized row and column leverage scores `(card ι / rank A) * ‖P_{range A} e_i‖²` and `(card κ / rank A) * ‖P_{range Aᴴ} e_j‖²`, marginal sum identities, and mode-averaged tensor leverage scores summing to `∏ k, n k`.

**Main declarations**

- `Matrix.modeSplitEquiv`, `Matrix.modeFold`, `Matrix.modeFold_def`, `Matrix.modeFold_apply`, `Matrix.modeFold_modeUnfold`, `Matrix.modeUnfold_modeFold`, `Matrix.modeUnfoldLinearEquiv`, `Matrix.frobeniusInner_modeFold`, `Matrix.frobeniusInner_modeUnfold`, `Matrix.sq_frobeniusNorm_modeFold`, `Matrix.sq_frobeniusNorm_modeUnfold`, `Matrix.frobeniusNorm_modeFold_eq`, `Matrix.modeFiber`, `Matrix.mem_modeFiber_iff`, `Matrix.card_modeFiber`, `Matrix.pairwiseDisjoint_modeFiber`, `Matrix.biUnion_modeFiber`, `Matrix.sum_modeFiber`, `Matrix.sum_modeFiber_eq_colSum`.
- `Matrix.frobeniusNorm_le_traceNorm`, `Matrix.frobeniusNorm_modeFold_le_traceNorm`, `Matrix.tensorTraceNorm`, `Matrix.tensorTraceNorm_def`, `Matrix.tensorTraceNorm_nonneg`, `Matrix.tensorTraceNorm_zero`, `Matrix.tensorTraceNorm_neg`, `Matrix.tensorTraceNorm_smul`, `Matrix.tensorTraceNorm_add_le`, `Matrix.tensorTraceNorm_eq_zero_iff`, `Matrix.convexOn_tensorTraceNorm`, `Matrix.frobeniusNorm_le_tensorTraceNorm`, `Matrix.tensorTraceNorm_le_sum_sqrt_mul_frobeniusNorm`, `Matrix.continuous_tensorTraceNorm`, `Matrix.exists_min_tensorTraceNorm_on_affine`.
- `Matrix.exists_thinSVD`, `Matrix.leftLeverageScore`, `Matrix.rightLeverageScore`, `Matrix.leftLeverageScore_eq_of_thinSVD`, `Matrix.rightLeverageScore_eq_of_thinSVD`, `Matrix.leftLeverageScore_nonneg`, `Matrix.rightLeverageScore_nonneg`, `Matrix.leftLeverageScore_le_card_div_rank`, `Matrix.rightLeverageScore_le_card_div_rank`, `Matrix.sum_leftLeverageScore`, `Matrix.sum_rightLeverageScore`, `Matrix.matrixElemLeverageScore`, `Matrix.sum_matrixElemLeverageScore`, `Matrix.tensorLeverageScore`, `Matrix.tensorLeverageScore_nonneg`, `Matrix.sum_tensorLeverageScore`.
- `Matrix.witnessOverlappedTraceNorm222`, `Matrix.not_tensorTraceNorm_eq_zero_iff_dim_zero`, `Matrix.exists_ne_zero_mode_unweighted_of_weight_zero`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Liu, Musialski, Wonka & Ye 2012](https://doi.org/10.1109/tpami.2012.39), *Tensor Completion for Estimating Missing Values in Visual Data*; [Tomioka, Hayashi & Kashima 2010](https://doi.org/10.48550/arxiv.1010.0789), *Estimation of low-rank tensors via convex optimization*; [Drineas, Magdon-Ismail, Mahoney & Woodruff 2011](https://doi.org/10.48550/arxiv.1109.3843), *Fast approximation of matrix coherence and statistical leverage*; [Mahoney 2011](https://doi.org/10.1561/2200000035), *Randomized Algorithms for Matrices and Data*


### Coordinate-Free and Bounded-Operator Partial Trace on Tensor Products

`PaperLib.LinearAlgebra.TensorProduct.PartialTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/PartialTrace.lean) · 85 public theorems · 12 definitions · 1,378 lines

This module unifies the coordinate-free algebraic partial trace on tensor products of modules with the bounded-operator partial trace calculus on tensor products of inner product spaces, together with partial ket–bra operators, finite overcomplete systems, Uhlmann–Schrödinger purification equivalence, and the two-qubit Bell state. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.LinearMap.partialTraceRight`, `PaperLib.LinearMap.partialTraceLeft`: coordinate-free right and left partial trace `R`-linear maps on endomorphisms of `M ⊗[R] N` over a finite projective factor.
- `PaperLib.ContinuousLinearMap.partialKetRight`, `PaperLib.ContinuousLinearMap.partialBraRight`, `PaperLib.ContinuousLinearMap.partialKetLeft`, `PaperLib.ContinuousLinearMap.partialBraLeft`: right and left partial ket and partial bra continuous linear maps on `H₁ ⊗[ℂ] H₂`.
- `PaperLib.ContinuousLinearMap.IsOvercompleteSystem`: finite frame condition $\sum_j |\xi_j\rangle\langle\xi_j| = \mathrm{id}_H$.
- `PaperLib.ContinuousLinearMap.partialTraceRight`, `PaperLib.ContinuousLinearMap.partialTraceLeft`: bounded-operator partial traces $\mathrm{Tr}_{H_2}$ and $\mathrm{Tr}_{H_1}$ tracing out a finite-dimensional tensor factor.
- `PaperLib.ContinuousLinearMap.bellState`: the canonical maximally entangled two-qubit Bell state $\frac{1}{\sqrt{2}}(|0\rangle \otimes |0\rangle + |1\rangle \otimes |1\rangle)$.

**Main results**

- `PaperLib.LinearMap.partialTraceRight_map`, `PaperLib.LinearMap.partialTraceLeft_map`, `PaperLib.LinearMap.partialTraceRight_id`, `PaperLib.LinearMap.partialTraceLeft_id`: action of algebraic partial traces on factorized endomorphisms and identities.
- `PaperLib.LinearMap.trace_comp_partialTraceRight`, `PaperLib.LinearMap.trace_comp_partialTraceLeft`, `PaperLib.LinearMap.trace_partialTraceRight`, `PaperLib.LinearMap.trace_partialTraceLeft`: universal trace-duality identities and full trace preservation.
- `PaperLib.LinearMap.inner_partialTraceRight_eq_sum`, `PaperLib.LinearMap.inner_partialTraceLeft_eq_sum`, `PaperLib.LinearMap.IsSymmetric.partialTraceRight`, `PaperLib.LinearMap.IsSymmetric.partialTraceLeft`, `PaperLib.LinearMap.IsPositive.partialTraceRight`, `PaperLib.LinearMap.IsPositive.partialTraceLeft`, `PaperLib.LinearMap.inner_partialTraceRight_rankOne_comp_map_id_rankOne`, `PaperLib.LinearMap.inner_partialTraceLeft_rankOne_comp_map_rankOne_id`: orthonormal Kraus expansions, symmetry and positivity preservation, and pure-state rank-one contractions over any `RCLike 𝕜`.
- `PaperLib.ContinuousLinearMap.inner_partialKetRight_eq`, `PaperLib.ContinuousLinearMap.adjoint_partialKetRight`, `PaperLib.ContinuousLinearMap.partialBraRight_comp_partialKetRight`, `PaperLib.ContinuousLinearMap.isStarProjection_partialKetRight_comp_partialBraRight`, `PaperLib.ContinuousLinearMap.range_partialKetRight_comp_partialBraRight` (and left counterparts): adjunction, contraction, projection, range, and tensor-intertwining identities.
- `PaperLib.ContinuousLinearMap.toLinearMap_partialTraceRight`, `PaperLib.ContinuousLinearMap.toLinearMap_partialTraceLeft`: exact agreement between the bounded-operator partial traces and the coordinate-free algebraic partial traces.
- `PaperLib.ContinuousLinearMap.partialTraceRight_eq_sum_of_isOvercompleteSystem`, `PaperLib.ContinuousLinearMap.partialTraceLeft_eq_sum_of_isOvercompleteSystem`, `PaperLib.ContinuousLinearMap.eq_partialTraceRight_iff_forall_trace`, `PaperLib.ContinuousLinearMap.partialTraceRight_rTensor_comp_rTensor`, `PaperLib.ContinuousLinearMap.partialTraceRight_lTensor_conj`, `PaperLib.ContinuousLinearMap.isPositive_partialTraceRight`, `PaperLib.ContinuousLinearMap.isDensityOperator_partialTraceRight` (and left counterparts): overcomplete-system independence, uniqueness from trace duality, bimodule compatibility, unitary conjugation invariance, and preservation of positivity and density operators.
- `PaperLib.ContinuousLinearMap.exists_linearIsometry_of_partialTraceRight_rankOne_eq`, `PaperLib.ContinuousLinearMap.purification_unitary_equiv`: isometric and unitary equivalence of purifications (Uhlmann–Schrödinger theorem).
- `PaperLib.ContinuousLinearMap.partialTraceRight_bellState`, `PaperLib.ContinuousLinearMap.partialTraceLeft_bellState`, `PaperLib.ContinuousLinearMap.not_isIdempotentElem_partialTraceRight_bellState`: maximally mixed reduced states and entanglement witness for the two-qubit Bell state.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Filipiak, Klein & Vojtková 2018](https://doi.org/10.13001/1081-3810.3688), *The properties of partial trace and block trace operators of partitioned matrices*; [Rastegin 2012](https://doi.org/10.1007/s10955-012-0569-8), *Relations for Certain Symmetric Norms and Anti-norms Before and After Partial Trace*; [Horodecki, Horodecki, Horodecki & Horodecki 2009](https://doi.org/10.1103/revmodphys.81.865), *Quantum entanglement*


### Frobenius-Orthonormal Matrix Patterns, Kronecker Synthesis, and Lateral-Slice Isometries

`PaperLib.LinearAlgebra.TensorProduct.PatternKronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/PatternKronecker.lean) · 102 public theorems · 11 definitions · 953 lines

This module develops the Frobenius Hilbert geometry of multi-mode Kronecker operators `Matrix.modeKronOp`, Frobenius-orthonormal matrix pattern families `Matrix.IsFrobOrthonormal` and normalized disjoint-support indicator patterns `Matrix.normIndicator`, pattern-indexed Kronecker synthesis `Matrix.patternKronSum` and scalar combinations `Matrix.patternScalarSum`, orthogonal least-squares contraction recovery via `Matrix.kroneckerRightContract`, and coordinate-tensor lateral-slice isometry bridges at order `3` and general multilevel order `L + 2`.

**Main declarations**

- `Matrix.frobenius_inner_modeKronOp`, `Matrix.frobenius_norm_sq_modeKronOp`, `Matrix.frobenius_norm_modeKronOp`: Frobenius inner product and norm multiplicativity of `Matrix.modeKronOp` across arbitrary finite mode index sets.
- `Matrix.IsFrobOrthonormal`, `Matrix.IsFrobOrthonormal.modeKronOp`, `Matrix.normIndicator`, `Matrix.frobenius_norm_normIndicator`, `Matrix.frobenius_inner_normIndicator_of_disjoint`, `Matrix.isFrobOrthonormal_normIndicator`, `Matrix.kroneckerRightContract_normIndicator_of_const`: Frobenius-orthonormal matrix families, multilevel Kronecker lifting, normalized support-indicator matrices, and block-average right Kronecker contraction.
- `Matrix.patternKronSum`, `Matrix.patternScalarSum`, `Matrix.one_kronecker_mul_patternKronSum_mul_one_kronecker`, `Matrix.patternKronSum_sum_smul`, `Matrix.frobenius_inner_patternKronSum_left`, `Matrix.IsFrobOrthonormal.frobenius_inner_patternKronSum`, `Matrix.IsFrobOrthonormal.frobenius_norm_patternKronSum`, `Matrix.IsFrobOrthonormal.kroneckerRightContract_patternKronSum`, `Matrix.IsFrobOrthonormal.frobenius_norm_sq_sub_patternKronSum`, `Matrix.IsFrobOrthonormal.frobenius_norm_sub_eq_of_eq_patternKronSum`: algebraic calculus, Frobenius inner-product and norm isometries, exact coefficient extraction, and Pythagorean least-squares residual decomposition for pattern-indexed Kronecker sums.
- `Matrix.sliceTensor3`, `Matrix.lateralSlice3`, `Matrix.sum_frobenius_norm_sq_lateralSlice3`, `Matrix.IsFrobOrthonormal.frobenius_norm_patternKronSum_lateralSlice3`, `Matrix.multiSliceDims`, `Matrix.multiSliceTensor`, `Matrix.multiLateralSlice`, `Matrix.sum_frobenius_norm_sq_multiLateralSlice`, `Matrix.IsFrobOrthonormal.frobenius_norm_patternKronSum_multiLateralSlice`: order-`3` and multilevel order-`(L + 2)` lateral-slice bijections and Frobenius norm bridges between `Matrix.patternKronSum` and `Matrix.frobeniusNorm`.
- `Matrix.exists_isFrobOrthonormal_normIndicator_fin_two`, `Matrix.exists_not_isFrobOrthonormal_fin_two`, `Matrix.exists_unit_norm_not_isFrobOrthonormal_fin_two`: concrete `2 × 2` positive and negative witnesses.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Canonical Tensor Arithmetic, Shift-and-Windowing, and Range-Separated Formats

`PaperLib.LinearAlgebra.TensorProduct.RangeSeparated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/RangeSeparated.lean) · 40 public theorems · 7 definitions · 542 lines

This module develops entrywise (Hadamard) canonical polyadic (CP) tensor arithmetic, 1D-complexity Frobenius inner-product formulas, canonical and Tucker storage bounds, the shift-and-windowing coordinate operator `Matrix.shiftWindow`, and the range-separated canonical tensor format `Matrix.IsRSCanonical` inside `namespace Matrix`.

**Main declarations**

- `Matrix.outerProd_mul`, `Matrix.sum_smul_outerProd_mul`, `Matrix.IsCPDecomp.mul`, `Matrix.cpRank_mul_le`: Hadamard (entrywise) product preservation of `Matrix.outerProd` and CP decompositions, with multiplicative CP rank bound `cpRank (A * B) ≤ cpRank A * cpRank B`.
- `Matrix.frobeniusInner_sum_smul_outerProd`: 1D-complexity Frobenius inner product of two weighted sums of outer products over `ℝ`.
- `Matrix.canonicalStorage`, `Matrix.tuckerStorage`, `Matrix.canonicalStorage_le_uniform`, `Matrix.tuckerStorage_le_uniform`: exact and uniform-shape storage counts for CP and Tucker tensor formats.
- `Matrix.shiftWindow`, `Matrix.shiftWindowLinearMap`, `Matrix.shiftWindow_outerProd`, `Matrix.IsCPDecomp.shiftWindow`, `Matrix.cpRank_shiftWindow_le`, `Matrix.sum_smul_shiftWindow_add`, `Matrix.sum_outerProd_disjUnion`: mode-wise partial map shift-and-windowing operator, rank-1 and CP rank preservation, and additive range-splitting laws.
- `Matrix.IsRSCanonical`, `Matrix.rsCanonicalStorage`, `Matrix.canonicalStorage_rs_le`, `Matrix.gridShiftWindowMap`, `Matrix.gridShiftWindowMap_injOn`: range-separated canonical tensor decompositions combining a long-range CP tensor with shifted-windowed short-range replicas, total storage bound, and explicit 1D integer-grid shift-and-windowing map.
- `Matrix.exists_isRSCanonical_idTensorFinTwo`, `Matrix.not_isRSCanonical_idTensorFinTwo`: concrete nontrivial positive and negative witnesses on `(Fin 2 → Fin 2) → ℝ`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Benner, Khoromskaia & Khoromskij 2018](https://doi.org/10.1137/16m1098930), *Range-Separated Tensor Format for Many-Particle Modeling*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Tensor Rank, Orthogonal Rank, Real QR Bridges, and Orthogonal Tucker Decompositions

`PaperLib.LinearAlgebra.TensorProduct.Rank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/Rank.lean) · 97 public theorems · 14 definitions · 1,003 lines

This module develops coordinate-tensor canonical polyadic (CP) rank, real orthogonal CP rank, real QR and column-space orthonormal factorizations bridging `Householder` to `Matrix.IsOrthonormalCols`, and orthogonal Tucker decompositions inside `namespace Matrix`.

**Main declarations**

- `Matrix.IsCPDecomp`, `Matrix.eCPRank`, `Matrix.cpRank`, `Matrix.modeUnfold`, `Matrix.bipartitionUnfold`, `Matrix.rank_sum_smul_vecMulVec_le`, `Matrix.rank_modeUnfold_le_cpRank`, `Matrix.rank_bipartitionUnfold_le_cpRank`: weighted canonical polyadic decompositions (working uniformly including `d = 0`), extended and finite CP rank with full algebraic and invariance API, and mode/bipartition unfolding rank lower bounds.
- `Matrix.IsOrthogonalCPDecomp`, `Matrix.IsNormalizedOrthogonalCPD`, `Matrix.eOrthogonalRank`, `Matrix.orthogonalRank`, `Matrix.cpRank_le_orthogonalRank`, `Matrix.sq_frobeniusNorm_of_isNormalizedOrthogonalCPD`: real Frobenius-orthogonal CP decompositions, normalized orthogonal decompositions, orthogonal tensor rank, and Pythagorean squared Frobenius norm identities.
- `Matrix.isUnitaryCols_real_iff_isOrthonormalCols`, `Matrix.exists_real_qr`, `Matrix.exists_real_thin_qr`, `Matrix.exists_real_rank_qr`, `Matrix.exists_real_colSpace_factor`: real QR bridges from unitary Householder factorizations to `Matrix.orthogonalGroup`, `Matrix.IsOrthonormalCols`, upper-trapezoidal `min m n` factors, and exact-rank column-space orthonormal factorizations.
- `Matrix.TuckerDecomp`, `Matrix.TuckerDecomp.eval`, `Matrix.TuckerDecomp.IsOrthogonal`, `Matrix.stackedModeMatrix`, `Matrix.sum_smul_outerProd_eq_multilinearContract`, `Matrix.exists_orthogonalTucker_of_sum_outerProd`, `Matrix.exists_rankOrthogonalTucker_of_sum_outerProd`: bundled Tucker decompositions, orthogonal Frobenius isometry, and conversion of weighted sums of outer products into orthogonal Tucker decompositions (with upper-trapezoidal core sparsity or exact column-space mode ranks).
- `Matrix.cpRank_outerProd_one_fin_two`, `Matrix.orthogonalRank_outerProd_one_fin_two`, `Matrix.not_isCPDecomp_idTensorFinTwo_one`, `Matrix.cpRank_idTensorFinTwo`, `Matrix.orthogonalRank_idTensorFinTwo`, `Matrix.exists_isOrthogonal_tuckerDecomp_fin_two`, `Matrix.exists_not_isOrthogonal_tuckerDecomp_fin_two`: concrete `2 × 2` rank and orthogonal Tucker non-vacuity and sharpness witnesses.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Tucker 1966](https://doi.org/10.1007/bf02289464), *Some Mathematical Notes on Three-Mode Factor Analysis*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*; [de Silva & Lim 2008](https://doi.org/10.1137/06066518x), *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem*; [Comon, Golub, Lim & Mourrain 2008](https://doi.org/10.1137/060661569), *Symmetric Tensors and Symmetric Tensor Rank*


### Real Euclidean Tensors, Multilinear Contractions, and Sequential/Mode Matricizations

`PaperLib.LinearAlgebra.TensorProduct.RealTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/RealTensor.lean) · 62 public theorems · 20 definitions · 769 lines

Canonical real-tensor API on `PaperLib.RealTensor d n := EuclideanSpace ℝ ((j : Fin d) → Fin (n j))` for arbitrary order `d : ℕ` and mode dimensions `n : Fin d → ℕ`: rank-1 outer products, multilinear contraction, sequential suffix unfoldings and recursive prefix contractions, penultimate contractions, mode-`r` matricizations, spectral-norm upper bounds, and `2 × 2 × 2` witnesses.

**Main declarations**

- `PaperLib.RealTensor`: `abbrev` for `EuclideanSpace ℝ ((j : Fin d) → Fin (n j))`.
- `PaperLib.RealTensor.outerProd`, `PaperLib.RealTensor.eval`: rank-1 outer product and multilinear contraction, with norm, inner-product, multilinearity, continuity, residual-expansion, and scaling laws.
- `PaperLib.RealTensor.SuffixIdx`, `PaperLib.RealTensor.suffixEquivSplit`, `PaperLib.RealTensor.fullEquivSuffixZero`, `PaperLib.RealTensor.suffixLastEquiv`, `PaperLib.RealTensor.suffixPenultimateColEquiv`: suffix multi-indices and canonical reindexing equivalences.
- `PaperLib.RealTensor.unfoldSuffixVec`, `PaperLib.RealTensor.unfoldFirst`, `PaperLib.RealTensor.suffixKron`, `PaperLib.RealTensor.contractPrefixVec`, `PaperLib.RealTensor.contractPrefixMat`, `PaperLib.RealTensor.unfoldPenultimate`, `PaperLib.RealTensor.lastContractVec`: sequential matricizations, recursive prefix contractions, and first-mode spectral bound `PaperLib.RealTensor.abs_eval_le_singularValues_unfoldFirst`.
- `PaperLib.RealTensor.ModeRestIdx`, `PaperLib.RealTensor.modeEquivSplit`, `PaperLib.RealTensor.modeUnfold`, `PaperLib.RealTensor.modeRestKron`: mode-`r` matricization and spectral bound `PaperLib.RealTensor.abs_eval_le_singularValues_modeUnfold`.
- `PaperLib.RealTensor.orderThreeWitness`: explicit `2 × 2 × 2` non-vacuity witness.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*


### External Tensor Products and Structure-Constant Multiplications on `Finsupp`

`PaperLib.LinearAlgebra.TensorProduct.StructureConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/StructureConstant.lean) · 63 public theorems · 9 definitions · 787 lines

This module develops the bundled $R$-bilinear external tensor product `Finsupp.externalTensor : (I →₀ R) →ₗ[R] (J →₀ R) →ₗ[R] (I × J →₀ R)` wrapping Mathlib's canonical linear isomorphism `finsuppTensorFinsupp'`, together with arbitrary-index basis-table bilinear multiplications `Finsupp.basisTableMul` and finite-index scalar structure-constant multiplications `Finsupp.structureConstMul` over any commutative semiring $R$.

**Main declarations**

- `Finsupp.externalTensor`, `Finsupp.externalTensor_apply`, `Finsupp.externalTensor_single`, `Finsupp.finsuppTensorFinsupp'_symm_externalTensor`: bundled $R$-bilinear external tensor product on `(I →₀ R) × (J →₀ R) → (I × J →₀ R)` and its coordinate, singleton, and inverse-tensor laws.
- `Finsupp.basisTableMul`, `Finsupp.prodBasisTable`, `Finsupp.structureConstMul`, `Finsupp.prodStructureConst`: $R$-bilinear multiplications on `I →₀ R` from arbitrary-index basis tables and finite-index three-point structure-constant tensors, together with their Cartesian product operations.
- `Finsupp.finsuppTensorFinsupp'_map₂_basisTableMul`, `Finsupp.finsuppTensorFinsupp'_map_basisTableMul`, `Finsupp.prodBasisTable_basisTableMul_externalTensor`, `Finsupp.finsuppTensorFinsupp'_map₂_structureConstMul`, `Finsupp.finsuppTensorFinsupp'_map_structureConstMul`, `Finsupp.prodStructureConst_structureConstMul_externalTensor`, `Finsupp.prodBasisTable_basisTableMul_comm`, `Finsupp.prodBasisTable_basisTableMul_assoc`, `Finsupp.prodStructureConst_structureConstMul_comm`, `Finsupp.prodStructureConst_structureConstMul_assoc`: bilinear and one-sided `TensorProduct.map` intertwining and Cartesian transfer of commutativity and associativity.
- `Finsupp.IsTwoSidedUnit`, `Finsupp.isTwoSidedUnit_iff`, `Finsupp.isTwoSidedUnit_map_iff`, `Finsupp.IsTwoSidedUnit.externalTensor_prodBasisTable`, `Finsupp.IsTwoSidedUnit.externalTensor_prodStructureConst`, `Finsupp.not_exists_isTwoSidedUnit_zero`: two-sided multiplicative unit predicate, uniqueness, linear-equivalence transfer, Cartesian preservation, and non-existence on `0` over `[Nontrivial R] [Nonempty I]`.
- `Finsupp.basisStructureConst`, `Finsupp.repr_mul_eq_basisTableMul`, `Finsupp.repr_mul_eq_structureConstMul`, `Finsupp.quadraticStructureConst`, `Finsupp.quadraticQuotBasis`, `Finsupp.basisStructureConst_quadraticQuotBasis`, `Finsupp.repr_quadraticQuotBasis_mul`: coordinate realization of `Module.Basis` algebra multiplications and explicit $2$-dimensional realization on `AdjoinRoot (X ^ 2 - C q)`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Subspace Tensor Products and Submodule Tensor Powers

`PaperLib.LinearAlgebra.TensorProduct.SubspacePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/SubspacePower.lean) · 54 public theorems · 5 definitions · 911 lines

This module develops two-factor subspace tensor products `LinearMap.range (TensorProduct.mapIncl X Y)` and canonical `n`-fold submodule tensor powers `Submodule.tensorPower W n` inside Mathlib's homogeneous tensor power `⨂[R]^n V` (`TensorPower R n V`).

**Main declarations**

- `Submodule.rangeMapInclEquiv`, `Submodule.rank_range_mapIncl_lift`, `Submodule.rank_range_mapIncl`, `Submodule.finrank_range_mapIncl`, `Submodule.exists_linearMap_id_on_of_inf_eq_bot`, `Submodule.range_mapIncl_inf_sup_range_mapIncl_eq_bot`, `Submodule.range_mapIncl_inf`: two-factor subspace tensor-product equivalence, cardinal and finite dimension formulas, disjoint endomorphism projections, two-factor sum-disjointness, and binary intersection commutation.
- `Submodule.tensorPower`, `Submodule.tprod_mem_tensorPower`, `Submodule.tensorPower_mono`, `Submodule.tensorPower_zero`, `Submodule.tensorPower_top`, `Submodule.tensorPower_bot_of_pos`, `Submodule.finite_tensorPower`, `Submodule.map_tensorPower`, `Submodule.map_mulEquiv_range_mapIncl_tensorPower`: canonical submodule tensor powers in `⨂[R]^n V`, finite-generation preservation, and concatenation along `TensorPower.mulEquiv`.
- `PiTensorProduct.map_injective_of_injective`, `Submodule.tensorPowerEquiv`, `TensorPower.rank_eq_lift`, `TensorPower.rank_eq`, `TensorPower.finrank_eq`, `Submodule.rank_tensorPower_lift`, `Submodule.rank_tensorPower`, `Submodule.finrank_tensorPower`: injectivity of multilinear tensor maps over fields, subspace tensor-power linear equivalence, and cardinal and finite dimension formulas.
- `Submodule.tensorPower_iInf`, `Submodule.tensorPower_inf`, `Submodule.tensorPower_biInf`, `Submodule.tensorPower_inf_biSup_tensorPower_eq_bot`, `Submodule.eq_bot_or_exists_le_of_tensorPower_le_biSup`, `Submodule.forall_iSup_tensorPower_eq_iff`, `Submodule.tensorPower_prod_fst_inf_snd_eq_bot`, `Submodule.finrank_tensorPower_prod_fst`, `Submodule.tensorPower_prod_fst_sup_snd_ne_top`: arbitrary and finite intersection commutation, finite-sum disjointness, sum-inclusion dichotomy, family equality characterization, and coordinate-line witnesses on $K \times K$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Third-Order Real Tensors, Mode-3 DFT Diagonalization, and the T-SVD

`PaperLib.LinearAlgebra.TensorProduct.TProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TProduct.lean) · 50 public theorems · 14 definitions · 1,146 lines

Foundational algebraic and spectral theory of third-order real tensors `Tensor3 N₁ N₂ N₃ ℝ := Fin N₁ → Fin N₂ → Fin N₃ → ℝ` under the Kilmer–Martin circular t-product (`tMul`), mode-3 discrete Fourier transform (`fft3` / `ifft3`), tensor transpose (`tTranspose`), identity tensor (`tId`), orthogonal and f-diagonal tensors, Frobenius Parseval identity, and the Tensor Singular Value Decomposition (`exists_tsvd`).

**Main declarations**

- **Slices & entrywise maps**: `Tensor3`, `frontalSlice`, `lateralSlice`, `ofFrontalSlices`, `Tensor3.map`.
- **Mode-3 Fourier transforms**: `fft3`, `ifft3`, `fft3_apply`, `ifft3_apply`, `ifft3_fft3`, `fft3_injective`, `ifft3_im_eq_zero_of_conjSymm`, `fft3_ifft3`.
- **Time-domain t-product operations**: `tTranspose`, `tId`, `tMul`, `fft3_tMul`, `fft3_tTranspose`, `fft3_tId`, `tMul_assoc`, `tId_tMul`, `tMul_tId`, `tTranspose_tTranspose`, `tTranspose_tMul`.
- **Orthogonal & f-diagonal tensors**: `IsOrthogonalTensor`, `isOrthogonalTensor_iff_unitary`, `IsFDiagonal`, `isFDiagonal_iff_fft3`.
- **Frobenius norm & Parseval's identity**: `tFrobNormSq`, `tFrobNorm`, `tFrobNormSq_eq_div_sum_fft3`, `frobenius_norm_sq_unitary_mul`, `frobenius_norm_sq_mul_unitary`, `tFrobNormSq_tMul_orthogonal_left`, `tFrobNormSq_tMul_orthogonal_right`.
- **Rectangular SVD & T-SVD**: `exists_unitary_mul_rectDiagonal_mul_unitary`, `singularValues_toEuclideanLin_of_unitary_mul_rectDiag_mul_unitary`, `singularValues_toEuclideanLin_map_star`, `exists_tsvd`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kilmer & Martin 2010](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*


### Tensor Norms, the t-Gamma Quasi-Norm, Rank Limits, and the t-Gamma Proximal Operator

`PaperLib.LinearAlgebra.TensorProduct.TProductProximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TProductProximal.lean) · 31 public theorems · 9 definitions · 960 lines

Spectral quasi-norms, asymptotic rank/nuclear limits, and proximal optimization for third-order real tensors under the Kilmer–Martin t-product, proved unconditionally under standard Lean axioms inside `namespace Matrix.TProduct`:

- **Matrix & tensor norms**: `Matrix.TProduct.matGammaNorm`, `Matrix.TProduct.tNuclearNorm`, `Matrix.TProduct.weightedTNuclearNorm`, `Matrix.TProduct.tGammaNorm`, `Matrix.TProduct.tAvgRank`, and `Matrix.TProduct.tTubalRank`.
- **Algebraic & asymptotic properties (`0 < γ`, `[NeZero N₃]`)**: nonnegativity and positive definiteness, two-sided orthogonal invariance, convergence as `γ → 0⁺` to the average rank and to the tubal rank under constant Fourier slice rank, a `1 × 1 × 2` separation witness, and convergence as `γ → ∞` to the normalized tensor nuclear norm.
- **Scalar & tensor t-Gamma proximal operator**: `Matrix.TProduct.scalarGammaProxObj`, `Matrix.TProduct.gammaProxStep`, global attainment, interval localization, first-order fixed-point characterization, Topkis crossing monotonicity, monotone Picard convergence from zero, and global tensor t-Gamma proximal optimality via T-SVD and rectangular singular-value Hoffman–Wielandt.

**Main definitions**

- `Matrix.TProduct.matGammaNorm`, `Matrix.TProduct.tNuclearNorm`, `Matrix.TProduct.weightedTNuclearNorm`, `Matrix.TProduct.tGammaNorm`, `Matrix.TProduct.tAvgRank`, `Matrix.TProduct.tTubalRank`.
- `Matrix.TProduct.witnessAvgNeTubal`, `Matrix.TProduct.scalarGammaProxObj`, `Matrix.TProduct.gammaProxStep`.

**Main results**

- `Matrix.TProduct.tGammaNorm_nonneg`, `Matrix.TProduct.tGammaNorm_eq_zero_iff`, `Matrix.TProduct.tGammaNorm_orthogonal_mul`, `Matrix.TProduct.tendsto_tGammaNorm_nhdsWithin_zero`, `Matrix.TProduct.tAvgRank_eq_tTubalRank_of_const_rank`, `Matrix.TProduct.tGammaNorm_limit_zero_eq_tTubalRank`, `Matrix.TProduct.witnessAvgNeTubal_tAvgRank_ne_tTubalRank`, `Matrix.TProduct.tendsto_tGammaNorm_atTop`.
- `Matrix.TProduct.mem_Icc_of_isMinOn_scalarGammaProxObj`, `Matrix.TProduct.exists_isMinOn_scalarGammaProxObj`, `Matrix.TProduct.gammaProxStep_eq_self_of_isMinOn`, `Matrix.TProduct.topkis_crossing_scalarGammaProxObj`, `Matrix.TProduct.mono_scalarGammaProxObj_minimizer`, `Matrix.TProduct.tendsto_iterate_gammaProxStep_zero`, `Matrix.TProduct.exists_isMin_tGammaProxObj`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Lu, Feng, Chen et al. 2019](https://doi.org/10.1109/tpami.2019.2891760), *Tensor Robust Principal Component Analysis with a New Tensor Nuclear Norm*; [Zhang 2018](https://doi.org/10.1109/tnnls.2018.2872583), *A Nonconvex Relaxation Approach to Low-Rank Tensor Completion*; [Zhang, Ely, Aeron et al. 2014](https://doi.org/10.1109/cvpr.2014.485), *Novel Methods for Multilinear Data Completion and De-noising Based on Tensor-SVD*


### Diagonal-Deletion Spectral Initialization and Higher-Order Orthogonal Iteration (HOOI)

`PaperLib.LinearAlgebra.TensorProduct.TensorHOOI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TensorHOOI.lean) · 54 public theorems · 9 definitions · 1,027 lines

Diagonal-deletion spectral initialization (`Matrix.diagDeletionGram`, `Matrix.diagDeletionFactor`, `Matrix.diagDeletionFactors`), sequential Gauss--Seidel Higher-Order Orthogonal Iteration updates (`Matrix.hooiStepMatrix`, `Matrix.hooiStepFactor`, `Matrix.hooiPrefixStep`, `Matrix.hooiSweep`, `Matrix.hooiIter`, `Matrix.hooiFactors`), dual Eckart--Young projection maximality, and monotone Frobenius core-norm ascent inside `namespace Matrix`.

**Main declarations**

- `Matrix.diagDeletionGram`, `Matrix.diagDeletionFactor`, `Matrix.diagDeletionFactors`: diagonal-deleted Gram matrices and top-`min (r k) (n k)` eigenvector initializations.
- `Matrix.hooiStepMatrix`, `Matrix.hooiStepFactor`, `Matrix.hooiPrefixStep`, `Matrix.hooiSweep`, `Matrix.hooiIter`, `Matrix.hooiFactors`, `Matrix.hooiIter_succ_apply`: matricized HOOI contraction, top left singular basis update factor, sequential Gauss--Seidel sweep, and iterated HOOI sequence.
- `Matrix.IsTopLeftSingularBasis.le_frobenius_norm_transpose_mul`, `Matrix.frobenius_norm_transpose_hooiStepFactor_mul_ge`, `Matrix.hooiPrefixStep_succ_core_frobeniusNorm_mono`, `Matrix.hooiPrefixStep_core_frobeniusNorm_mono`, `Matrix.hooiSweep_core_frobeniusNorm_mono`, `Matrix.hooi_core_frobeniusNorm_mono`, `Matrix.hooiFactors_core_frobeniusNorm_mono`: dual Eckart--Young projection maximality and monotone Frobenius core-norm ascent.
- `Matrix.hooiFactors_one_step_exact_fin_three_witness`: `Fin 3` rank-1 witness demonstrating exact one-step HOOI core recovery (`‖core(0)‖_F < ‖core(1)‖_F = ‖T‖_F`).

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479898346995), *On the Best Rank-1 and Rank-(R₁, R₂, ..., R_N) Approximation of Higher-Order Tensors*; [Zhang & Xia 2018](https://doi.org/10.1109/tit.2018.2841377), *Tensor SVD: Statistical and Computational Limits*; [Cai, Li, Poor & Chen 2021](https://doi.org/10.1287/opre.2021.2106), *Nonconvex Low-Rank Tensor Completion from Noisy Data*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Tensor Bias, Analytic Rank, and Lovett's Sub-Additivity Theorem

`PaperLib.LinearAlgebra.TensorProduct.TensorRank.AnalyticRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TensorRank/AnalyticRank.lean) · 41 public theorems · 12 definitions · 1,341 lines

Flags: 1 formalization caveat

Theory of tensor bias and analytic rank (Gowers--Wolf, Lovett) for finitely supported $d$-tensors $T : (\mathrm{Fin}\ d \to \mathbb{N}) \to_0 F$ over a finite field $F$. We construct nontrivial complex-valued additive characters on arbitrary finite fields, define the box character average `PaperLib.TensorRank.biasBox` and mode-kernel probability `PaperLib.TensorRank.modeKernelProb`, prove character invariance across all nontrivial characters and box-size invariance across all bounding boxes, and establish all natural-rank axioms for `PaperLib.TensorRank.analyticRank` when $d \ge 2$: vanishing on the zero tensor, nonnegativity, monotonicity under coordinate restrictions, Lovett's sub-additivity theorem, the single-slice bound, and the restriction Lipschitz inequality, together with the exact diagonal $2$-tensor formula and concrete benchmarks over $\mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- `PaperLib.TensorRank.exists_ne_one_addChar_complex`, `PaperLib.TensorRank.norm_addChar_apply`
- `PaperLib.TensorRank.biasBox`, `PaperLib.TensorRank.biasBox_def`, `PaperLib.TensorRank.biasBox_zero`, `PaperLib.TensorRank.modeKernelProb`, `PaperLib.TensorRank.modeKernelProb_def`, `PaperLib.TensorRank.biasBox_eq_modeKernelProb`, `PaperLib.TensorRank.biasBox_eq_of_ne_one`, `PaperLib.TensorRank.biasBox_eq_of_le`, `PaperLib.TensorRank.biasBox_eq_of_support_lt`, `PaperLib.TensorRank.biasBox_re_nonneg`, `PaperLib.TensorRank.biasBox_re_le_one`, `PaperLib.TensorRank.biasBox_re_pos`
- `PaperLib.TensorRank.tensorBias`, `PaperLib.TensorRank.tensorBias_def`, `PaperLib.TensorRank.tensorBias_eq_biasBox_re`, `PaperLib.TensorRank.coe_tensorBias_eq_biasBox`, `PaperLib.TensorRank.tensorBias_eq_modeKernelProb`, `PaperLib.TensorRank.tensorBias_zero`, `PaperLib.TensorRank.tensorBias_nonneg`, `PaperLib.TensorRank.tensorBias_pos`, `PaperLib.TensorRank.tensorBias_le_one`
- `PaperLib.TensorRank.analyticRank`, `PaperLib.TensorRank.analyticRank_def`, `PaperLib.TensorRank.analyticRank_zero`, `PaperLib.TensorRank.analyticRank_nonneg`
- `PaperLib.TensorRank.tensorBias_le_restrict`, `PaperLib.TensorRank.analyticRank_restrict_le`, `PaperLib.TensorRank.tensorBias_mul_le_add`, `PaperLib.TensorRank.analyticRank_add_le`, `PaperLib.TensorRank.inv_card_le_tensorBias_slice`, `PaperLib.TensorRank.analyticRank_slice_le_one`, `PaperLib.TensorRank.analyticRank_restrict_lipschitz`
- `PaperLib.TensorRank.tensorBias_diagFinTensor_two`, `PaperLib.TensorRank.analyticRank_diagFinTensor_two`, `PaperLib.TensorRank.tensorBias_diagFinTensor_two_zmod2`, `PaperLib.TensorRank.analyticRank_diagFinTensor_two_zmod2`, `PaperLib.TensorRank.tensorBias_slice_diagFinTensor_two_zmod2`, `PaperLib.TensorRank.analyticRank_slice_diagFinTensor_two_zmod2`

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Gowers & Wolf 2011](https://doi.org/10.1007/s00039-010-0106-3), *Linear Forms and Higher-Degree Uniformity for Functions on F_p^n*; [Naslund 2020](https://doi.org/10.1016/j.jcta.2019.105190), *The partition rank of a tensor and k-right corners in F_q^n*


### Finite-Support Tensors, Coordinate Restrictions, Slice Rank, Partition Rank, and CP Rank

`PaperLib.LinearAlgebra.TensorProduct.TensorRank.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TensorRank/Basic.lean) · 63 public theorems · 18 definitions · 1,437 lines

Flags: 2 formalization caveats

Foundational library for finitely supported $d$-tensors $T : (\mathrm{Fin}\ d \to \mathbb{N}) \to_0 F$ over a field $F$ (modeling $(F^\infty)^{\otimes d}$), coordinate restrictions $T|_{I_1 \times \cdots \times I_d}$, mode slices, multilinear evaluation, slice rank (Tao), partition rank (Naslund), Tao's diagonal tensor slice-rank theorem, and canonical polyadic (CP) tensor rank with its identity-plus-all-ones Lipschitz non-example.

**Main declarations**

- `PaperLib.TensorRank.FinTensor`, `PaperLib.TensorRank.restrict`, `PaperLib.TensorRank.restrict_def`, `PaperLib.TensorRank.restrict_apply`, `PaperLib.TensorRank.restrict_zero`, `PaperLib.TensorRank.restrict_add`, `PaperLib.TensorRank.restrict_neg`, `PaperLib.TensorRank.restrict_smul`, `PaperLib.TensorRank.restrict_restrict`, `PaperLib.TensorRank.restrict_univ`, `PaperLib.TensorRank.slice`, `PaperLib.TensorRank.slice_def`, `PaperLib.TensorRank.restrict_lipschitz_of_subadd_of_slice_le_one`
- `PaperLib.TensorRank.ofBox`, `PaperLib.TensorRank.ofBox_def`, `PaperLib.TensorRank.toBox`, `PaperLib.TensorRank.toBox_def`, `PaperLib.TensorRank.boxBound`, `PaperLib.TensorRank.eval`, `PaperLib.TensorRank.eval_def`
- `PaperLib.TensorRank.IsSliceRankOne`, `PaperLib.TensorRank.sliceRank`, `PaperLib.TensorRank.sliceRank_zero`, `PaperLib.TensorRank.sliceRank_add_le`, `PaperLib.TensorRank.sliceRank_restrict_le`, `PaperLib.TensorRank.sliceRank_slice_le_one`, `PaperLib.TensorRank.sliceRank_restrict_lipschitz`
- `PaperLib.TensorRank.IsPartitionRankOne`, `PaperLib.TensorRank.partitionRank`, `PaperLib.TensorRank.partitionRank_zero`, `PaperLib.TensorRank.partitionRank_add_le`, `PaperLib.TensorRank.partitionRank_restrict_le`, `PaperLib.TensorRank.partitionRank_slice_le_one`, `PaperLib.TensorRank.partitionRank_le_sliceRank`, `PaperLib.TensorRank.partitionRank_restrict_lipschitz`
- `PaperLib.TensorRank.diagFinTensor`, `PaperLib.TensorRank.card_le_sliceRank_of_diag`, `PaperLib.TensorRank.sliceRank_diagFinTensor`
- `PaperLib.TensorRank.IsCPRankOne`, `PaperLib.TensorRank.cpTensorRank`, `PaperLib.TensorRank.cpTensorRank_zero`, `PaperLib.TensorRank.cpTensorRank_add_le`, `PaperLib.TensorRank.cpTensorRank_restrict_le`, `PaperLib.TensorRank.sliceRank_le_cpTensorRank`, `PaperLib.TensorRank.idAllOnesTensor`, `PaperLib.TensorRank.cpTensorRank_idAllOnesTensor_ge`, `PaperLib.TensorRank.cpTensorRank_idAllOnesTensor_drop_first_le_one`

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Naslund & Sawin 2017](https://doi.org/10.1017/fms.2017.12), *Upper bounds for sunflower-free sets*; [Naslund 2020](https://doi.org/10.1016/j.jcta.2019.105190), *The partition rank of a tensor and k-right corners in F_q^n*; [Hitchcock 1927](https://doi.org/10.1002/sapm192761164), *The Expression of a Tensor or a Polyadic as a Sum of Products*


### Geometric Rank of Tensors

`PaperLib.LinearAlgebra.TensorProduct.TensorRank.GeometricRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TensorRank/GeometricRank.lean) · 29 public theorems · 8 definitions · 1,481 lines

Flags: 1 formalization caveat

Geometric rank $\mathrm{GR}(T)$ of finite-support $d$-tensors $T \in (F^\infty)^{\otimes d}$ ($d \ge 2$) over a field $F$, defined over the algebraic closure $\overline{F}$ as the codimension of the multilinear slice variety cut out by the polynomials $T(x_1, \dots, x_{d-1}, e_u) = 0$.

**Main declarations**

- `PaperLib.TensorRank.GeometricRankVar`, `PaperLib.TensorRank.geometricRankPoly`, `PaperLib.TensorRank.geometricRankIdeal`, `PaperLib.TensorRank.geometricRankBox`, `PaperLib.TensorRank.geometricRank`
- `PaperLib.TensorRank.geometricRankBox_eq_height`, `PaperLib.TensorRank.geometricRankBox_eq_of_support_lt`
- `PaperLib.TensorRank.geometricRank_zero`, `PaperLib.TensorRank.geometricRank_eq_zero_iff`, `PaperLib.TensorRank.geometricRank_add_le`, `PaperLib.TensorRank.geometricRank_restrict_le`, `PaperLib.TensorRank.geometricRank_slice_le_one`, `PaperLib.TensorRank.geometricRank_restrict_lipschitz`
- `PaperLib.TensorRank.geometricRank_diagFinTensor_two`

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Kopparty, Moshkovitz & Zuiddam 2020](https://doi.org/10.4230/lipics.ccc.2020.35), *Geometric Rank of Tensors and Subrank of Matrix Multiplication*


### Tensor Ring Decompositions, Cyclic Trace Representation, and Polyadic Embeddings

`PaperLib.LinearAlgebra.TensorProduct.TensorRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TensorRing/Basic.lean) · 31 public theorems · 11 definitions · 803 lines

This module develops general order-`d` Tensor Ring (TR) decompositions, cyclic matrix-product trace representations, constructive rank-`R_terms` canonical polyadic (CPD) embeddings into TR, Tensor-Train (TT), and diagonal Tucker / MLSVD formats, polyadic outer-product expansions, and explicit nontrivial `2 × 2 × 2` TR witnesses inside `namespace PaperLib.Matrix`.

**Main declarations**

- `PaperLib.Matrix.TRCore`, `PaperLib.Matrix.TRCore.nextIdx`, `PaperLib.Matrix.trReconstruct`, `PaperLib.Matrix.trCoreSlice`: order-`d` Tensor Ring core families `TRCore R n r` with cyclic bond dimensions `r : Fin d → ℕ`, cyclic neighbor index `nextIdx`, trace-sum reconstruction `trReconstruct`, and mode slices `trCoreSlice`.
- `PaperLib.Matrix.trChainPrefix`, `PaperLib.Matrix.trReconstruct_eq_trace`: sequential matrix-product prefix along the ring and cyclic matrix-product trace representation of `trReconstruct` for `0 < d`.
- `PaperLib.Matrix.trCoreOfCPD`, `PaperLib.Matrix.trReconstruct_trCoreOfCPD`, `PaperLib.Matrix.trCoreOfCPD_nonneg`, `PaperLib.Matrix.ttCoreOfCPD`, `PaperLib.Matrix.ttReconstruct_ttCoreOfCPD`, `PaperLib.Matrix.ttCoreOfCPD_nonneg`, `PaperLib.Matrix.tuckerDiagOfCPD`, `PaperLib.Matrix.tuckerDiagOfCPD_eval`, `PaperLib.Matrix.tuckerDiagOfCPD_core_nonneg`, `PaperLib.Matrix.tuckerDiagOfCPD_factors_nonneg`: constructive embeddings of rank-`R_terms` CPD factor matrices into TR cores of bond ranks `R_terms`, TT cores of boundary-1 interior-`R_terms` ranks, and diagonal Tucker decompositions of multilinear ranks `R_terms`, preserving nonnegativity.
- `PaperLib.Matrix.exists_mlsvd_of_cpd`, `PaperLib.Matrix.exists_minRank_mlsvd_of_cpd`: constructive orthogonal Tucker (MLSVD) decompositions of multilinear ranks `(A k).rank` and `min (n k) R_terms` matching a rank-`R_terms` CPD.
- `PaperLib.Matrix.tuckerDecomp_eval_eq_sum_outerProd`, `PaperLib.Matrix.ttReconstruct_eq_sum_outerProd`, `PaperLib.Matrix.trReconstruct_eq_sum_outerProd`: polyadic outer-product sum expansions for Tucker, TT, and TR decompositions.
- `PaperLib.Matrix.trWitness222`, `PaperLib.Matrix.exists_trReconstruct_ne_zero`: explicit nontrivial `2 × 2 × 2` TR core witness with rank-2 cyclic bonds and nonzero reconstructed tensor.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Zhao, Zhou, Xie et al. 2016](https://doi.org/10.48550/arxiv.1606.05535), *Tensor Ring Decomposition*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*


### Rank-One Tensor Extremization via Bilinear 4-Corner Dynamic Programming

`PaperLib.LinearAlgebra.TensorProduct.TensorRing.RankOneExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TensorRing/RankOneExtremal.lean) · 25 public theorems · 14 definitions · 844 lines

This module develops exact global minimum and maximum characterization for order-`d` rank-one tensors `outerProd u` over finite product grids `(k : Fin d) → Fin (n k)` inside `namespace PaperLib.Matrix`: mode-wise separable extremality for nonnegative factors, exact 4-corner bilinear min/max identities on `ℝ` for factors of arbitrary sign and zero entries, linear-time prefix dynamic programming `rankOnePrefixExtrema` and witness-tracking `rankOneExtremaWithWitness` with full optimality proofs, and a concrete 3-mode mixed-sign and zero witness on `![3, 2, 2]`.

**Main declarations**

- `PaperLib.Matrix.rankOne_nonneg_isLeast`, `PaperLib.Matrix.rankOne_nonneg_isGreatest`: global minimum and maximum of a nonnegative rank-one tensor `outerProd u` equal the product of the mode-wise minima and maxima.
- `PaperLib.Matrix.inf_four_le_mul`, `PaperLib.Matrix.mul_le_sup_four`, `PaperLib.Matrix.min_mul_eq_inf_four`, `PaperLib.Matrix.max_mul_eq_sup_four`, `PaperLib.Matrix.isLeast_mul_Icc_inf_four`, `PaperLib.Matrix.isGreatest_mul_Icc_sup_four`: exact 4-corner bilinear min/max bounds and identities on `ℝ` for arbitrary signs and zeros.
- `PaperLib.Matrix.rankOnePrefixProd`, `PaperLib.Matrix.rankOnePrefixExtrema`, `PaperLib.Matrix.rankOnePrefixExtrema_spec`, `PaperLib.Matrix.rankOneExtremaWithWitness`, `PaperLib.Matrix.rankOneExtremaWithWitness_spec`: linear-time prefix dynamic programming and witness-tracking extremization for general mixed-sign rank-one tensors.
- `PaperLib.Matrix.mixedSignFactors3Witness`, `PaperLib.Matrix.mixedSignTensor3Witness`, `PaperLib.Matrix.isLeast_mixedSignTensor3Witness`, `PaperLib.Matrix.isGreatest_mixedSignTensor3Witness`: concrete `3 × 2 × 2` mixed-sign + zero rank-one witness with exact global minimum `-12` and maximum `18` (strictly sharper than mode-wise naive extrema `-6` and `6`).

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Tensor Support, Mode-Slice Sparsity, Spikiness, and Entrywise Trimming

`PaperLib.LinearAlgebra.TensorProduct.TensorSpikiness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TensorSpikiness.lean) · 55 public theorems · 10 definitions · 887 lines

Flags: 1 formalization caveat

Foundational theory for sparse and low-rank tensor estimation inside `namespace Matrix`:

1. **Tensor support and coordinate restriction** (`Matrix.tensorSupport`, `PaperLib.Matrix.coordRestrict`).
2. **Mode-slice `α`-fraction sparsity** (`Matrix.IsSliceSparseFinset`, `Matrix.sliceSparseSet`).
3. **Tensor spikiness and Tucker mode incoherence** (`Matrix.tensorSpikiness`, `Matrix.HasTuckerIncoherence`, `Matrix.hasTuckerIncoherence_of_tensorSpikiness_le`).
4. **Entrywise truncation and trimmed HOSVD** (`Matrix.tensorTrunc`, `Matrix.tensorTrim`, `Matrix.frobeniusNorm_sub_tensorTrim_le`).
5. **Concrete `Fin 2 × Fin 2` witnesses**.

**Main declarations**

- Support & restriction: `Matrix.tensorSupport`, `Matrix.card_tensorSupport_eq_l0Card`, `Matrix.sq_frobeniusNorm_coordRestrict_add_compl`, `Matrix.frobeniusNorm_coordRestrict_le`.
- Slice sparsity: `Matrix.IsSliceSparseFinset`, `Matrix.sum_comp_le_of_isSliceSparseFinset`, `Matrix.card_le_of_isSliceSparseFinset`, `Matrix.sliceSparseSet`, `Matrix.l0Card_le_of_mem_sliceSparseSet`.
- Spikiness & incoherence: `Matrix.tensorSpikiness`, `Matrix.one_le_tensorSpikiness`, `Matrix.HasTuckerIncoherence`, `Matrix.HasTuckerIncoherence.abs_eval_le`, `Matrix.hasTuckerIncoherence_of_tensorSpikiness_le`.
- Truncation & trimming: `Matrix.tensorTrunc`, `Matrix.coordSupNorm_tensorTrunc_le`, `Matrix.frobeniusNorm_tensorTrunc_sub_le`, `Matrix.tensorTrim`, `Matrix.rank_modeUnfold_tensorTrim_le`, `Matrix.frobeniusNorm_sub_tensorTrim_le`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Negahban & Wainwright 2010](https://doi.org/10.48550/arxiv.1009.2118), *Restricted strong convexity and weighted matrix completion: Optimal bounds with noise*; [Yuan & Zhang 2015](https://doi.org/10.1007/s10208-015-9269-5), *On Tensor Completion via Nuclear Norm Minimization*; [Xia & Yuan 2019](https://doi.org/10.1007/s10208-018-09408-6), *On Polynomial Time Methods for Exact Low-Rank Tensor Completion*; [Xia, Yuan & Zhang 2021](https://doi.org/10.1214/20-aos1942), *Statistically optimal and computationally efficient low rank tensor completion from noisy entries*


### Tensor-Train Decompositions, Mode Contractions, and Unfolding Algebra

`PaperLib.LinearAlgebra.TensorProduct.TensorTrain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TensorTrain.lean) · 63 public theorems · 32 definitions · 1,162 lines

This module develops general order-`d` Tensor-Train (TT) decompositions, `k`-mode TT-unfoldings, general `m/n`-mode tensor contractions, left-orthogonal TT-chain isometries, concrete 3D/4D TT-dictionary unfolding identities, and column-slice Kronecker reductions inside `namespace Matrix`.

**Main declarations**

- `Matrix.TTPrefixIdx`, `Matrix.TTSuffixIdx`, `Matrix.ttSplitEquiv`, `Matrix.ttUnfold`, `Matrix.ttUnfoldLinearEquiv`, `Matrix.frobeniusInner_ttUnfold`, `Matrix.frobeniusNorm_ttUnfold`: general `k`-th unfolding of order-`d` tensors as an `R`-linear equivalence and Frobenius isometry.
- `Matrix.tensorContract`, `Matrix.contractLastFirst`, `Matrix.ttUnfold_contractLastFirst_eq_mul`, `Matrix.tensorContract_modeProd_eq`: general `a/b`-mode tensor contraction, last-first mode contraction unfolding to matrix multiplication, and bridge to `Matrix.modeProd`.
- `Matrix.TTCore`, `Matrix.ttReconstruct`, `Matrix.ttSeqContract`, `Matrix.ttSeqContract_eq_ttReconstruct`, `Matrix.ttLeftChain`, `Matrix.isOrthonormalCols_ttLeftChain`: order-`d` TT-core families, rank-sum reconstruction, equivalence with sequential `contractLastFirst` contractions, and left-orthogonal TT-chain isometry.
- `Matrix.IsOrthonormalCols.kronecker`, `Matrix.IsOrthonormalCols.one_kronecker`, `Matrix.IsOrthonormalCols.frobenius_norm_mul_left`, `Matrix.IsOrthonormalCols.frobenius_norm_sq_sub_mul`, `Matrix.colMat`, `Matrix.colMat_one_kronecker_mul`, `Matrix.frobenius_norm_sq_sub_one_kronecker_mul`: orthonormal-column Kronecker calculus, orthogonal-projection Pythagoras, and column-slice Kronecker reduction.
- `Matrix.unfold3Mode1`, `Matrix.unfold3Mode2`, `Matrix.unfold4Mode2`, `Matrix.unfold4Mode3`, `Matrix.unfold5Mode3`, `Matrix.ttDict3`, `Matrix.ttDict4`, `Matrix.contract3x3LastFirst`, `Matrix.contract4x3LastFirst`, `Matrix.frobeniusNorm_sub_ttDict3_contract`, `Matrix.frobeniusNorm_sub_ttDict4_contract`: 3D and 4D TT-dictionary unfolding identities, Tucker/`modeProd` equivalence, and unit-norm column preservation.
- `Matrix.ttCoreWitness222`: explicit nontrivial `2 × 2 × 2` left-orthogonal TT-core witness.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Sequential Heterogeneous Tensor-Train SVD and Quasi-Optimality

`PaperLib.LinearAlgebra.TensorProduct.TtSvd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TtSvd.lean) · 29 public theorems · 16 definitions · 823 lines

Sequential heterogeneous Tensor-Train singular value decomposition (TT-SVD) of Oseledets (2011) on real multiway coordinate tensors `A : ((k : Fin (d + 1)) → Fin (n k)) → ℝ` with arbitrary mode dimensions `n : Fin (d + 1) → ℕ` and bond-rank profile `r : Fin d → ℕ` inside `namespace Matrix`.

**Main declarations**

- `Matrix.HasTTRankAtMost`, `Matrix.hasTTRankAtMost_iff`: prefix bipartition unfolding rank bound.
- `Matrix.ttSvdApprox`, `Matrix.ttSvdStepTailSq`: sequential left-to-right TT-SVD approximation and per-step squared Frobenius SVD truncation residuals.
- `Matrix.hasTTRankAtMost_ttSvdApprox`, `Matrix.ttSvdStepTailSq_nonneg`, `Matrix.sq_frobeniusNorm_sub_ttSvdApprox_eq_sum`, `Matrix.frobeniusNorm_sub_ttSvdApprox_le_sqrt_sum`, `Matrix.ttSvdStepTailSq_le_sq_frobeniusNorm_sub`, `Matrix.sq_frobeniusNorm_sub_ttSvdApprox_le_mul`, `Matrix.frobeniusNorm_sub_ttSvdApprox_le_sqrt_mul`, `Matrix.exists_best_hasTTRankAtMost`: feasibility, Pythagorean step-wise error sum, step-wise Mirsky–Eckart–Young lower bounds, `√d` quasi-optimality, and best-approximant existence.
- `Matrix.ttSvdApprox_eq_self_of_hasTTRankAtMost`, `Matrix.ghzTensor222`, `Matrix.frobeniusNorm_sub_ttSvdApprox_ghzTensor222_pos`: exactness and `2 × 2 × 2` strict-error witness.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Mode-3 Tubal Fourier Transform, Conjugate-Even Symmetry, and Block-Circulant Diagonalization

`PaperLib.LinearAlgebra.TensorProduct.TubalFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TubalFourier.lean) · 75 public theorems · 5 definitions · 942 lines

Real-to-complex embedding (`toComplex`), real-part projection (`rePart`), unnormalized mode-3 discrete Fourier transform (`tubeDFT`) and inverse transform (`tubeIDFT`), conjugate-even Fourier-domain symmetry (`IsConjEven`), Kronecker DFT block-diagonalization of `bcirc`, and the slicewise Fourier multiplication theorem for the Kilmer–Martin tubal product `tProd`, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Matrix.ThirdOrderTensor.toComplex`: entrywise embedding of a real third-order tensor into `ThirdOrderTensor ℂ N₁ N₂ N₃`.
- `PaperLib.Matrix.ThirdOrderTensor.rePart`: entrywise real-part projection of a complex third-order tensor.
- `PaperLib.Matrix.ThirdOrderTensor.tubeDFT`: unnormalized mode-3 discrete Fourier transform.
- `PaperLib.Matrix.ThirdOrderTensor.tubeIDFT`: inverse mode-3 discrete Fourier transform.
- `PaperLib.Matrix.ThirdOrderTensor.IsConjEven`: conjugate-even symmetry along mode 3.

**Main results**

- `PaperLib.Matrix.ThirdOrderTensor.inner_toComplex`, `PaperLib.Matrix.ThirdOrderTensor.norm_toComplex`, `PaperLib.Matrix.ThirdOrderTensor.toComplex_tTranspose`, `PaperLib.Matrix.ThirdOrderTensor.toComplex_tProd`: isometric and algebraic preservation under `toComplex`.
- `PaperLib.Matrix.ThirdOrderTensor.unfold_tubeDFT`, `PaperLib.Matrix.ThirdOrderTensor.unfold_tubeIDFT`, `PaperLib.Matrix.ThirdOrderTensor.tubeIDFT_tubeDFT`, `PaperLib.Matrix.ThirdOrderTensor.tubeDFT_tubeIDFT`: Kronecker DFT unfolding formulas and Fourier inversion.
- `PaperLib.Matrix.ThirdOrderTensor.inner_tubeDFT`, `PaperLib.Matrix.ThirdOrderTensor.norm_sq_tubeDFT`, `PaperLib.Matrix.ThirdOrderTensor.norm_sq_tubeIDFT`, `PaperLib.Matrix.ThirdOrderTensor.sum_norm_sq_frontalSlice_tubeDFT`: Parseval–Plancherel identities for `tubeDFT` and `tubeIDFT`.
- `PaperLib.Matrix.ThirdOrderTensor.isConjEven_tubeDFT_toComplex`, `PaperLib.Matrix.ThirdOrderTensor.exists_toComplex_tubeDFT_eq_iff_isConjEven`: realizability characterization of Fourier images of real third-order tensors via conjugate-even symmetry.
- `PaperLib.Matrix.ThirdOrderTensor.dft_kronecker_mul_bcirc_mul_conjTranspose`, `PaperLib.Matrix.ThirdOrderTensor.frontalSlice_tubeDFT_tProd`, `PaperLib.Matrix.ThirdOrderTensor.tProd_eq_iff_frontalSlice_tubeDFT_mul_eq`, `PaperLib.Matrix.ThirdOrderTensor.rePart_tubeIDFT_ofFrontalSlices_mul_of_isConjEven`: Kronecker DFT block-diagonalization of `bcirc` and slicewise Fourier multiplication theorems.
- `PaperLib.Matrix.ThirdOrderTensor.frontalSlice_tubeDFT_toComplex_eq_fft3`, `PaperLib.Matrix.ThirdOrderTensor.toTProductEquiv_tubeIDFT_eq_ifft3`, `PaperLib.Matrix.ThirdOrderTensor.toTubalTensorEquiv_tubeDFT_toComplex`, `PaperLib.Matrix.ThirdOrderTensor.toTubalTensorEquiv_tubeIDFT`: canonical Fourier bridges to `Matrix.TProduct` and `TubalTensor`, and `PaperLib.Matrix.ThirdOrderTensor.exists_not_isConjEven` for non-surjectivity onto complex tensors.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kilmer & Martin 2010](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*


### Third-Order Tensor Tubal Product Algebra, Slice Separability, and Adjoint Bounds

`PaperLib.LinearAlgebra.TensorProduct.TubalProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TubalProduct.lean) · 183 public theorems · 24 definitions · 1,259 lines

Algebraic, metric, and dimension-reduction theory of third-order Euclidean tensors `Matrix.ThirdOrderTensor 𝕜 N₁ N₂ N₃ := EuclideanSpace 𝕜 (Fin N₁ × Fin N₂ × Fin N₃)` equipped with the Kilmer–Martin tubal product (`tProd`) induced by rectangular block-circulant matricization along the third mode, proved under standard Lean axioms.

**Main declarations**

- **Coordinates, slices, and fibers**: `Matrix.ThirdOrderTensor`, `Matrix.ThirdOrderTensor.entry`, `Matrix.ThirdOrderTensor.ofFn`, `Matrix.ThirdOrderTensor.frontalSlice`, `Matrix.ThirdOrderTensor.ofFrontalSlices`, `Matrix.ThirdOrderTensor.horizSlice`, `Matrix.ThirdOrderTensor.ofHorizSlices`, `Matrix.ThirdOrderTensor.lateralSlice`, `Matrix.ThirdOrderTensor.tubeFiber`.
- **Matricization, unfolding, adjoint, tubal product, and identity**: `Matrix.ThirdOrderTensor.bcirc`, `Matrix.ThirdOrderTensor.unfold`, `Matrix.ThirdOrderTensor.fold`, `Matrix.ThirdOrderTensor.unfoldLinearIsometryEquiv`, `Matrix.ThirdOrderTensor.tConjTranspose`, `Matrix.ThirdOrderTensor.tTranspose`, `Matrix.ThirdOrderTensor.tProd`, `Matrix.ThirdOrderTensor.tIdentity`, `Matrix.ThirdOrderTensor.bcirc_tProd`, `Matrix.ThirdOrderTensor.unfold_tProd`, `Matrix.ThirdOrderTensor.bcirc_tConjTranspose`, `Matrix.ThirdOrderTensor.tProd_assoc`, `Matrix.ThirdOrderTensor.tConjTranspose_tProd`, `Matrix.ThirdOrderTensor.tIdentity_tProd`, `Matrix.ThirdOrderTensor.tProd_tIdentity`.
- **Mode separability, squeeze isometries, adjointness, and sharpness**: `Matrix.ThirdOrderTensor.horizSlice_tProd`, `Matrix.ThirdOrderTensor.sum_norm_sq_horizSlice_tProd`, `Matrix.ThirdOrderTensor.tProd_ofHorizSlices_single`, `Matrix.ThirdOrderTensor.tProd_eq_sum_lateralSlice_horizSlice`, `Matrix.ThirdOrderTensor.squeezeMode3`, `Matrix.ThirdOrderTensor.squeezeVec`, `Matrix.ThirdOrderTensor.squeezeTube`, `Matrix.ThirdOrderTensor.squeezeMode1`, `Matrix.ThirdOrderTensor.squeezeMode2`, `Matrix.ThirdOrderTensor.inner_tProd_left`, `Matrix.ThirdOrderTensor.real_inner_tProd_left`, `Matrix.ThirdOrderTensor.norm_sq_bcirc`, `Matrix.ThirdOrderTensor.norm_tProd_le`, `Matrix.ThirdOrderTensor.norm_tProd_sharpness_fin2`.
- **Canonical bridges**: `Matrix.ThirdOrderTensor.toTProductEquiv`, `Matrix.ThirdOrderTensor.toTubalTensorEquiv`, `Matrix.ThirdOrderTensor.toTProductEquiv_tProd`, `Matrix.ThirdOrderTensor.toTProductEquiv_tTranspose`, `Matrix.ThirdOrderTensor.toTProductEquiv_tIdentity`, `Matrix.ThirdOrderTensor.toTubalTensorEquiv_tProd`, `Matrix.ThirdOrderTensor.toTubalTensorEquiv_tConjTranspose`, `Matrix.ThirdOrderTensor.toTubalTensorEquiv_tTranspose`, `Matrix.ThirdOrderTensor.toTubalTensorEquiv_tIdentity`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kilmer & Martin 2010](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*


### Tucker Procrustes Alignment and Core–Factor Error Bounds

`PaperLib.LinearAlgebra.TensorProduct.TuckerAlignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TuckerAlignment.lean) · 13 public theorems · 2 definitions · 1,003 lines

General perturbation theory for orthogonal Tucker tensor decompositions in `namespace Matrix`:

1. **Matrix Procrustes alignment bounds**: `Matrix.frobenius_norm_transpose_mul_sub_le_of_posSemidef`, `Matrix.frobenius_norm_sub_sq_le_two_mul_proj_of_posSemidef`, `Matrix.frobenius_norm_one_sub_proj_mul_le`, and `Matrix.exists_orthogonal_procrustes_alignment`.
2. **Tucker gauge rotation and core–factor error lower bound**: `Matrix.tuckerRotate`, `Matrix.tuckerRotate_def`, `Matrix.tuckerRotate_core`, `Matrix.tuckerRotate_factors`, `Matrix.eval_tuckerRotate`, `Matrix.isOrthogonal_tuckerRotate`, `Matrix.tuckerRotate_core_factor_sq_le_of_posSemidef`, and `Matrix.exists_tuckerRotate_core_factor_sq_le`.
3. **Concrete `Fin 2 × Fin 2` alignment and rotation witnesses**: `Matrix.tuckerRotate_neg_one_fin_two_witness` and `Matrix.exists_tuckerAlignment_witness_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`frobenius_norm_transpose_mul_sub_le_of_posSemidef`, `frobenius_norm_sub_sq_le_two_mul_proj_of_posSemidef`, `frobenius_norm_one_sub_proj_mul_le`, `exists_orthogonal_procrustes_alignment`, `tuckerRotate`, `tuckerRotate_def`, `tuckerRotate_core`, `tuckerRotate_factors`, `eval_tuckerRotate`, `isOrthogonal_tuckerRotate`, `tuckerRotate_core_factor_sq_le_of_posSemidef`, `exists_tuckerRotate_core_factor_sq_le`, `tuckerRotate_neg_one_fin_two_witness`, `exists_tuckerAlignment_witness_fin_two`

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Schönemann 1966](https://doi.org/10.1007/bf02289451), *A Generalized Solution of the Orthogonal Procrustes Problem*; [Cai, Li, Poor & Chen 2021](https://doi.org/10.1287/opre.2021.2106), *Nonconvex Low-Rank Tensor Completion from Noisy Data*; [Xia, Yuan & Zhang 2021](https://doi.org/10.1214/20-aos1942), *Statistically optimal and computationally efficient low rank tensor completion from noisy entries*


### Tucker Conditioning and Mode Incoherence

`PaperLib.LinearAlgebra.TensorProduct.TuckerConditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TuckerConditioning.lean) · 52 public theorems · 9 definitions · 673 lines

Flags: 3 formalization caveats

Cyclic 3-mode index equivalences (`Matrix.modeCyclicNext`, `Matrix.modeCyclicPrev`, `Matrix.cyclicOtherModesEquiv`, `Matrix.orderedOtherModesEquiv`), Tucker modewise and global minimum singular values and condition numbers (`Matrix.modeMinSingularValue`, `Matrix.tuckerMinSingularValue`, `Matrix.tuckerCondNum`) with orthogonal invariance under multilinear contraction, and mode/Tucker incoherence parameters (`Matrix.modeIncoherence`, `Matrix.tuckerIncoherence`) inside `namespace Matrix`.

**Main declarations**

- `Matrix.modeCyclicNext`, `Matrix.modeCyclicPrev`, `Matrix.cyclicOtherModesEquiv`, `Matrix.orderedOtherModesEquiv`: cyclic and order-preserving equivalences between `Fin 2` and `{j : Fin 3 // j ≠ k}`.
- `Matrix.modeMinSingularValue`, `Matrix.tuckerMinSingularValue`, `Matrix.tuckerCondNum`: modewise and global minimum target singular values and Tucker condition numbers, with nonnegativity, `1 ≤ tuckerCondNum`, and invariance under orthonormal multilinear contraction.
- `Matrix.modeIncoherence`, `Matrix.tuckerIncoherence`: row-norm mode and Tucker incoherence parameters, right orthogonal invariance, and `1 ≤ modeIncoherence`, `1 ≤ tuckerIncoherence`.
- `Matrix.tucker_cond_incoherence_fin_three_witness`: explicit `Fin 3` witness with positive minimum singular value, condition number `2`, and Tucker incoherence `√2`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhang & Xia 2018](https://doi.org/10.1109/tit.2018.2841377), *Tensor SVD: Statistical and Computational Limits*; [Xia & Yuan 2019](https://doi.org/10.1007/s10208-018-09408-6), *On Polynomial Time Methods for Exact Low-Rank Tensor Completion*; [Cai, Li, Poor & Chen 2021](https://doi.org/10.1287/opre.2021.2106), *Nonconvex Low-Rank Tensor Completion from Noisy Data*


### Singular-Basis Row Bounds, Trimmed HOSVD Incoherence, and Entrywise Error

`PaperLib.LinearAlgebra.TensorProduct.TuckerIncoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TuckerIncoherence.lean) · 9 public theorems · 3 definitions · 1,459 lines

Incoherence and entrywise/slice-restricted perturbation theory for orthogonal Tucker tensor decompositions over `ℝ`:

1. **Singular-basis row-norm bound**: `Matrix.rowL2Norm_le_div_singularValue_of_isTopLeftSingularBasis` proves the multiplicative rowwise bound `A.singularValue (r - 1) * U.rowL2Norm i ≤ A.rowL2Norm i` for any top-`r` left singular basis `U` of `A` (`1 ≤ r`).
2. **Spikiness-to-Tucker-incoherence realization**: `Matrix.exists_tuckerDecomp_hasTuckerIncoherence_of_tensorSpikiness` constructs an orthogonal rank-`r` Tucker decomposition of any spikiness-bounded tensor via HOSVD with incoherence at most `(μ₁ * (σ_max / σ_min)) ^ 2`.
3. **Trimmed HOSVD incoherence and error**: `Matrix.exists_tuckerDecomp_tensorTrim_hasTuckerIncoherence` and `Matrix.frobeniusNorm_tensorTrim_sub_le` establish Tucker incoherence and second-order perturbation bounds for entrywise-trimmed HOSVD under spikiness and Frobenius closeness hypotheses.
4. **Entrywise and slice-sparse perturbation bounds**: `Matrix.sq_abs_sub_le_of_hasTuckerIncoherence` and `Matrix.sq_frobeniusNorm_coordRestrict_sub_le_of_hasTuckerIncoherence` establish entrywise and mode-slice-sparse perturbation bounds from Tucker incoherence, spikiness, and Frobenius closeness.
5. **Non-vacuity witnesses**: `Matrix.exists_tensorTrim_incoherence_bound_fin_two`, `Matrix.exists_sq_abs_sub_of_hasTuckerIncoherence_fin_two`, and `Matrix.exists_sq_frobeniusNorm_coordRestrict_fin_two` witness nontrivial `Fin 2 × Fin 2` instances of the main bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`rowL2Norm_le_div_singularValue_of_isTopLeftSingularBasis`, `exists_tuckerDecomp_hasTuckerIncoherence_of_tensorSpikiness`, `exists_tuckerDecomp_tensorTrim_hasTuckerIncoherence`, `frobeniusNorm_tensorTrim_sub_le`, `sq_abs_sub_le_of_hasTuckerIncoherence`, `sq_frobeniusNorm_coordRestrict_sub_le_of_hasTuckerIncoherence`, `exists_tensorTrim_incoherence_bound_fin_two`, `exists_sq_abs_sub_of_hasTuckerIncoherence_fin_two`, `exists_sq_frobeniusNorm_coordRestrict_fin_two`

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Xia & Yuan 2019](https://doi.org/10.1007/s10208-018-09408-6), *On Polynomial Time Methods for Exact Low-Rank Tensor Completion*; [Xia, Yuan & Zhang 2021](https://doi.org/10.1214/20-aos1942), *Statistically optimal and computationally efficient low rank tensor completion from noisy entries*; [Cai, Li, Poor & Chen 2021](https://doi.org/10.1287/opre.2021.2106), *Nonconvex Low-Rank Tensor Completion from Noisy Data*


### Tucker Arithmetic, Recompression, Kronecker-Separated Operators, and Mode Unfoldings

`PaperLib.LinearAlgebra.TensorProduct.TuckerOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TuckerOperator.lean) · 68 public theorems · 14 definitions · 895 lines

This module builds exact Tucker arithmetic and recompression, Kronecker-separated multilinear operators with positive-definiteness and Galerkin compression laws, and mode-$k$ unfolding factorizations on top of `PaperLib.LinearAlgebra.TensorProduct.Rank` and `PaperLib.LinearAlgebra.TensorProduct.ModeProduct` inside `namespace Matrix`.

**Main declarations**

- `Matrix.tenBlkDiag`, `Matrix.concatCols`, `Matrix.TuckerDecomp.add`, `Matrix.TuckerDecomp.smul`, `Matrix.TuckerDecomp.neg`, `Matrix.tenBlkDiagFamily`, `Matrix.concatColsFamily`, `Matrix.TuckerDecomp.sumFamily`: block-diagonal core concatenation, column concatenation, and exact Tucker arithmetic (addition, scalar multiplication, negation, and finite family summation) working uniformly for all orders `d : ℕ`.
- `Matrix.TuckerDecomp.recompress`, `Matrix.TuckerDecomp.exists_orthogonal_recompress`, `Matrix.TuckerDecomp.exists_orthogonal_add`, `Matrix.TuckerDecomp.frobeniusNorm_eval_sub_mk`, `Matrix.sq_frobeniusNorm_sub_multilinearContract_comp_proj_eq_sum`: exact factor-based recompression, column-space orthogonalization of single Tucker decompositions and sums, orthogonal core perturbation isometry, and composed-factor sequential ST-HOSVD Pythagorean error identities.
- `Matrix.modeKronOp`, `Matrix.modeKronOp_mulVec`, `Matrix.modeKronOp_mul`, `Matrix.IsOrthonormalCols.modeKronOp`, `Matrix.PosSemidef.modeKronOp`, `Matrix.PosDef.modeKronOp`, `Matrix.sepKronOp`, `Matrix.posSemidef_sepKronOp`, `Matrix.posDef_sepKronOp`, `Matrix.transpose_modeKronOp_mul_sepKronOp_mul`, `Matrix.TuckerDecomp.mapModeOp`, `Matrix.TuckerDecomp.mapSepOp`: Kronecker-separated multilinear operators and their finite sums, positive-semidefiniteness and positive-definiteness preservation over `ℝ`, Galerkin subspace compression, and exact action on `Matrix.TuckerDecomp`.
- `Matrix.modeUnfold_multilinearContract`, `Matrix.modeUnfold_sepKronOp_mulVec`: mode-$k$ unfolding factorizations of all-mode multilinear contractions and Kronecker-separated sums.
- `Matrix.posDef_modeKronOp_fin_two`, `Matrix.tuckerDecomp_add_fin_two`, `Matrix.modeUnfold_multilinearContract_fin_two`, `Matrix.exists_not_posDef_sepKronOp_fin_two`: concrete `2 × 2` positive and negative witnesses.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Kressner & Tobler 2010](https://doi.org/10.1137/090756843), *Krylov Subspace Methods for Linear Systems with Tensor Product Structure*; [Ballani & Grasedyck 2012](https://doi.org/10.1002/nla.1818), *A projection method to solve linear systems in tensor format*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*


### First-Order Left Singular Subspace Expansion and HOSVD Perturbation Bounds

`PaperLib.LinearAlgebra.TensorProduct.TuckerPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TuckerPerturbation.lean) · 5 public theorems · 2 definitions · 1,248 lines

First-order matrix left singular subspace projector expansion and second-order residual bounds for truncated Higher-Order Singular Value Decomposition (`Matrix.hosvd`) under additive tensor perturbations inside `namespace Matrix`:

- `Matrix.matrix_proj_sub_mul_approx`: first-order matrix left singular projector expansion `‖(Uhat * Uhatᵀ - U * Uᵀ) * A - (1 - U * Uᵀ) * E * rowProj A‖_F ≤ ((16 / 7) * √r + 48 / 7) * (‖E‖_2 * ‖E‖_F / σ_min)`.
- `Matrix.hosvdPerturbConst`, `Matrix.hosvdPerturbConst_def`, `Matrix.hosvdPerturbConst_apply`: dimension-dependent constant `10 * d + 9 * 2 ^ d` with definitional and `@[simp]` API lemmas.
- `Matrix.frobeniusNorm_hosvd_add_sub_le`: first-order HOSVD perturbation bound `‖hosvd(T_star + D) - T_star‖_F ≤ ‖D‖_F + (10 * d + 9 * 2 ^ d) * √(sup r) * ‖D‖_F ^ 2 / σ_min`.
- `Matrix.exists_hosvd_add_sub_bound_fin_two`: concrete `2 × 2` rank-`(1, 1)` non-vacuity witness.

**Public declarations** (extracted from source; the module docstring lists none)

`matrix_proj_sub_mul_approx`, `hosvdPerturbConst`, `hosvdPerturbConst_def`, `hosvdPerturbConst_apply`, `frobeniusNorm_hosvd_add_sub_le`, `exists_hosvd_add_sub_bound_fin_two`

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Xia 2021](https://doi.org/10.1214/21-ejs1876), *Normal approximation and confidence region of singular subspaces*; [Luo, Raskutti, Yuan & Zhang 2020](https://doi.org/10.48550/arxiv.2008.02437), *A Sharp Blockwise Tensor Perturbation Bound for Orthogonal Iteration*; [Wedin 1972](https://doi.org/10.1007/bf01932678), *Perturbation bounds in connection with singular value decomposition*; [Cai & Zhang 2018](https://doi.org/10.1214/17-aos1541), *Rate-optimal perturbation bounds for singular subspaces with applications to high-dimensional statistics*


### Quadratic Tangent-Space Normal Projection Bounds for Tucker Decompositions

`PaperLib.LinearAlgebra.TensorProduct.TuckerTangentProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TuckerTangentProjection.lean) · 3 public theorems · 1 definitions · 681 lines

Second-order tangent-space normal projection curvature bounds for orthogonal Tucker decompositions and truncated Higher-Order Singular Value Decomposition (`Matrix.hosvd`) approximations inside `namespace Matrix`:

- `Matrix.frobeniusNorm_sub_tuckerTangentProj_le_sq_div`: quadratic normal-projection curvature bound `‖T_star - P_{T_hat}(T_star)‖_F ≤ ((2 ^ d - 1) / σ_min) * ‖T_star - T_hat‖_F ^ 2` for an arbitrary orthogonal Tucker decomposition `T_hat`.
- `Matrix.frobeniusNorm_sub_tuckerTangentProj_hosvd_le`: specialized quadratic normal-projection curvature bound at the truncated HOSVD `hosvd T_hat r`.
- `Matrix.exists_tuckerTangentProj_quad_bound_fin_two`: concrete `2 × 2` rank-`(1, 1)` non-vacuity witness.

**Public declarations** (extracted from source; the module docstring lists none)

`frobeniusNorm_sub_tuckerTangentProj_le_sq_div`, `frobeniusNorm_sub_tuckerTangentProj_hosvd_le`, `exists_tuckerTangentProj_quad_bound_fin_two`

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Koch & Lubich 2010](https://doi.org/10.1137/09076578x), *Dynamical Tensor Approximation*; [Xia & Yuan 2019](https://doi.org/10.1007/s10208-018-09408-6), *On Polynomial Time Methods for Exact Low-Rank Tensor Completion*; [Xia, Yuan & Zhang 2021](https://doi.org/10.1214/20-aos1942), *Statistically optimal and computationally efficient low rank tensor completion from noisy entries*


### Tucker Manifold Tangent Space and Orthogonal Projection

`PaperLib.LinearAlgebra.TensorProduct.TuckerTangentSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/TuckerTangentSpace.lean) · 46 public theorems · 8 definitions · 850 lines

This module develops the tangent space geometry and orthogonal projection of fixed multilinear-rank Tucker tensor decompositions inside `namespace Matrix`: single-mode core-preserving factor replacement (`Matrix.singleModeCoreReplace`, `Matrix.singleModeTangentMap`), the horizontal gauge orthogonality submodule (`Matrix.orthoFactorSubmodule`), the core and modewise tangent subspaces (`Matrix.tuckerCoreSubspace`, `Matrix.tuckerModeTangentSubspace`, `Matrix.tuckerTangentSubspace`), the `2r` unfolding rank bound (`Matrix.rank_modeUnfold_mem_tuckerTangentSubspace_le`), pairwise Frobenius orthogonality and Pythagorean identities, the Euclidean orthogonal projection (`Matrix.tuckerTangentProj`) with variational optimality and the closed-form Koch–Lubich projection formula when mode unfoldings of the core have invertible Gram matrices, and concrete `Fin 2 × Fin 2` positive and negative witnesses.

**Main declarations**

- `Matrix.singleModeCoreReplace`, `Matrix.singleModeTangentMap`, `Matrix.modeUnfold_singleModeCoreReplace_self`, `Matrix.modeUnfold_singleModeCoreReplace_ne`: linear single-mode factor perturbation map with mode-$k$ unfolding factorizations.
- `Matrix.orthoFactorSubmodule`, `Matrix.tuckerCoreSubspace`, `Matrix.tuckerModeTangentSubspace`, `Matrix.tuckerTangentSubspace`, `Matrix.mem_tuckerTangentSubspace_iff`: horizontal gauge orthogonality submodule and canonical decomposition of the Tucker tangent space.
- `Matrix.rank_modeUnfold_mem_tuckerTangentSubspace_le`: universal `2 * r k` mode-unfolding rank bound for tangent vectors over commutative semirings satisfying `StrongRankCondition`.
- `Matrix.frobeniusInner_multilinearContract_singleModeCoreReplace_eq_zero`, `Matrix.frobeniusInner_singleModeCoreReplace_eq_zero_of_ne`, `Matrix.sq_frobeniusNorm_mem_tuckerTangentSubspace`: pairwise Frobenius orthogonality and Pythagorean norm identity across core and mode-tangent components.
- `Matrix.tuckerTangentProj`, `Matrix.frobeniusNorm_sub_tuckerTangentProj_le`, `Matrix.tuckerTangentProj_eq_sum_of_gram_invertible`: orthogonal projection onto the Tucker tangent space, best-approximation optimality, and closed-form projection under invertible core Gram matrices.
- `Matrix.exists_tuckerCoreSubspace_lt_tuckerTangentSubspace_fin_two`, `Matrix.exists_not_mem_tuckerTangentSubspace_fin_two`: concrete `2 × 2` strict containment and projection-residual improvement witnesses.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Koch & Lubich 2010](https://doi.org/10.1137/09076578x), *Dynamical Tensor Approximation*


### Shifted $W$-State Tensors and Substitution-Method Rank Lower Bounds

`PaperLib.LinearAlgebra.TensorProduct.WStateRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorProduct/WStateRank.lean) · 51 public theorems · 3 definitions · 460 lines

This module defines the shifted `d`-qubit `W`-state tensor `Matrix.wStateShift` and standard `W`-state `Matrix.wState` on `Fin d → Fin 2`, constructs explicit CP decompositions over commutative semirings, proves the sharp `d ≤ r` substitution-method lower bound over fields (uniformly including `d = 0`), proves CP rank monotonicity under `Matrix.multilinearContract` and `Matrix.modeLinearMapContract`, and gives concrete `ℚ` and `ℝ` witnesses in `namespace Matrix`.

**Main declarations**

- `Matrix.wStateShift`, `Matrix.wState`: shifted and standard `d`-qubit `W`-state tensors.
- `Matrix.wState_eq_sum_outerProd`, `Matrix.isCPDecomp_wState`, `Matrix.isCPDecomp_wStateShift`, `Matrix.isCPDecomp_wStateShift_of_pos`, `Matrix.cpRank_wStateShift_zero_of_ne_zero`: explicit CP decompositions and upper bounds over any `[CommSemiring R]`.
- `Matrix.le_of_sum_outerProd_eq_wStateShift`, `Matrix.le_of_isCPDecomp_wStateShift`, `Matrix.le_cpRank_wStateShift`, `Matrix.cpRank_wState`, `Matrix.eCPRank_wState`, `Matrix.cpRank_wStateShift_of_pos`: substitution lower bounds and exact ranks over `[Field K]`.
- `Matrix.IsCPDecomp.multilinearContract`, `Matrix.cpRank_multilinearContract_le`, `Matrix.modeLinearMapContract`, `Matrix.le_cpRank_of_multilinearContract_eq_wStateShift`, `Matrix.le_cpRank_of_modeLinearMap_eq_wStateShift`: contraction rank monotonicity and bridges.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Dür, Vidal & Cirac 2000](https://doi.org/10.1103/physreva.62.062314), *Three qubits can be entangled in two inequivalent ways*; [Strassen 1983](https://doi.org/10.1016/0024-3795(83)80041-x), *Rank and optimal computation of generic tensors*; [Alexeev, Forbes & Tsimerman 2011](https://doi.org/10.1109/ccc.2011.28), *Tensor Rank: Some Lower and Upper Bounds*; [de Silva & Lim 2008](https://doi.org/10.1137/06066518x), *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem*


