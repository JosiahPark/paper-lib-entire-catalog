# Tensor

Area `PaperLib.LinearAlgebra.Tensor` of DeepMind's PaperLib: 15 modules, 1,023 public theorems, 184 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BipartiteEinstein` | 121 | Bipartite Complex and Real Tensors with the Einstein Contraction Product |
| `BipartiteEinsteinNorms` | 36 | Unitarily Invariant Tensor Seminorms and Normalized Tensor Norms |
| `IntervalTensor/BPiInterval` | 19 | Interval $B_{\pi}^{R^I}$-Tensors and Their Structural Properties |
| `IntervalTensor/BPiTensor` | 62 | $B_{\pi}^{R}$-Tensors and Their Structural Properties |
| `IntervalTensor/Basic` | 72 | Interval Cubic Tensors, Power P-Tensors, and Rohn Corner Criteria |
| `MultilinearRank/CpRankBounds` | 26 | Multilinear Rank, CP Rank, and Exact Multilinear-Rank Tucker Core Bounds |
| `MultilinearRank/KruskalUniqueness` | 42 | Column Kruskal Rank and Kruskal's 3-Way CP Uniqueness Theorem |
| `StrassenPreorder` | 46 | Strassen Preordered Commutative Semirings and Asymptotic Spectral Duality |
| `TensorArray` | 68 | Order-`k` Tensor Arrays, Kronecker Operations, Local Maps, and Flattenings |
| `TensorDegeneration` | 18 | Tensor Degeneration, Weight Degeneration, Bini Extraction, and Rational Specialization |
| `TensorNorm/Basic` | 118 | `(1, m)`-Tensors, Symmetric Polarization, and Induced Diagonal Operator Norms |
| `TensorNorm/DEigenvalue` | 131 | Ellipsoidal Matrix Norms, Tensor `D`-Eigenvalues, and Induced `(2, D)`-Norms |
| `TensorNorm/MixedNorm` | 122 | Mixed Induced Norms and Matricization Bounds for `(1, m)`- and `(1, 2)`-Tensors |
| `TensorNorm/Spectral` | 83 | Spectral Theory of Induced Euclidean `2`-Norms and Symmetric Higher-Order Power Iteration |
| `TensorSemiring` | 59 | The Order-`k` Tensor Semiring, Rank, Subrank, and Spectral Duality |

### Bipartite Complex and Real Tensors with the Einstein Contraction Product

`PaperLib.LinearAlgebra.Tensor.BipartiteEinstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/BipartiteEinstein.lean) · 121 public theorems · 21 definitions · 1,136 lines

This module develops bipartite order-`(M + N)` real and complex Euclidean tensors `BipartiteTensor 𝕜 I J := EuclideanSpace 𝕜 (MultiIdx M I × MultiIdx N J)` (where `MultiIdx M I := (m : Fin M) → Fin (I m)` and `𝕜` is an `RCLike` field), equipped with:

1. **Order-`(M + N)` isometric reindexing** (`splitMultiIdxEquiv`, `toOrderAddTensor`) and canonical matrix and Euclidean linear map unfoldings (`toMatrix`, `ofMatrix`, `toEuclideanLin`).
2. **Einstein contraction algebra**: conjugate transpose (`conjTranspose`), bipartite contraction product `mul` (`\star_N`), identity tensor (`one`), and rank-one outer products (`rankOne`), together with associativity, bilinearity, inner-product contraction laws (`rankOne_mul_rankOne`), and completeness of orthonormal rank-one decompositions (`sum_rankOne_orthonormalBasis`).
3. **Operator-theoretic predicates**: Hermitian (`IsHermitian`), positive semidefinite (`IsPosSemidef`), positive definite (`IsPosDef`), unitary (`IsUnitary`, inducing a linear isometry equivalence `IsUnitary.toLinearIsometryEquiv`), and orthogonal projections (`IsProj`, inducing `IsStarProjection P.toEuclideanLin`).
4. **Spectral theory and continuous functional calculus**: decreasingly ordered eigenvalues `IsHermitian.eigenvalues₀`, Weyl operator-norm perturbation bounds (`IsHermitian.abs_eigenvalues₀_sub_le_opNorm`), continuity and Borel measurability (`continuous_eigenvalues₀`, `measurable_eigenvalues₀`), spectral eigen-decomposition (`IsHermitian.exists_eigenDecomp`), and the continuous functional calculus `cfcTensor` with spectral sum expansion (`cfcTensor_eq_sum_of_eigenDecomp`), continuity on Hermitian tensors (`continuousOn_cfcTensor`), and Borel measurability (`measurable_cfcTensor`).
5. **Order-4 witness**: `orderFourHermitianWitness` on `(Fin 2 → Fin 2) × (Fin 2 → Fin 2)`, witnessing a non-diagonal complex Hermitian positive-definite order-4 tensor.

**Main declarations**

- `BipartiteTensor.MultiIdx`, `BipartiteTensor`, `BipartiteTensor.splitMultiIdxEquiv`, `BipartiteTensor.toOrderAddTensor`: multi-index tuples, bipartite tensors, and isometric equivalence to order-`(M + N)` Euclidean tensors.
- `BipartiteTensor.toMatrix`, `BipartiteTensor.ofMatrix`, `BipartiteTensor.toEuclideanLin`: matrix and Euclidean operator unfoldings.
- `BipartiteTensor.conjTranspose`, `BipartiteTensor.mul`, `BipartiteTensor.one`, `BipartiteTensor.rankOne`, `BipartiteTensor.rankOne_mul_rankOne`, `BipartiteTensor.sum_rankOne_orthonormalBasis`: Einstein contraction product and rank-one outer products.
- `BipartiteTensor.IsHermitian`, `BipartiteTensor.IsPosSemidef`, `BipartiteTensor.IsPosDef`, `BipartiteTensor.IsUnitary`, `BipartiteTensor.IsUnitary.toLinearIsometryEquiv`, `BipartiteTensor.IsProj`, `BipartiteTensor.IsProj.isStarProjection_toEuclideanLin`: bipartite tensor predicates and operator bridges.
- `BipartiteTensor.IsHermitian.eigenvalues₀`, `BipartiteTensor.IsHermitian.eigenvalues₀_antitone`, `BipartiteTensor.IsHermitian.abs_eigenvalues₀_sub_le_opNorm`, `BipartiteTensor.continuous_eigenvalues₀`, `BipartiteTensor.measurable_eigenvalues₀`, `BipartiteTensor.eigenvalues₀_pos_of_isPosDef`, `BipartiteTensor.IsHermitian.exists_eigenDecomp`: ordered eigenvalues, perturbation stability, and spectral decomposition.
- `BipartiteTensor.cfcTensor`, `BipartiteTensor.cfcTensor_eq_sum_of_eigenDecomp`, `BipartiteTensor.cfcTensor_id`, `BipartiteTensor.cfcTensor_const`, `BipartiteTensor.measurable_cfcTensor`, `BipartiteTensor.continuousOn_cfcTensor`: continuous functional calculus on bipartite Hermitian tensors.
- `BipartiteTensor.orderFourHermitianWitness`: explicit non-diagonal complex Hermitian positive-definite order-4 tensor witness on `Fin 2 × Fin 2`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Brazell, Li, Navasca & Tamon 2013](https://doi.org/10.1137/100804577), *Solving Multilinear Systems via Tensor Inversion*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Unitarily Invariant Tensor Seminorms and Normalized Tensor Norms

`PaperLib.LinearAlgebra.Tensor.BipartiteEinsteinNorms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/BipartiteEinsteinNorms.lean) · 36 public theorems · 10 definitions · 756 lines

This module develops unitarily invariant seminorms and normalized tensor norms on bipartite order-`(M + N)` real and complex Euclidean tensors `BipartiteTensor 𝕜 I J`, building on `PaperLib.LinearAlgebra.Tensor.BipartiteEinstein` and `TauCeti.UnitarilyInvariantSeminorm`.

**Main declarations**

- `BipartiteTensor.TensorSeminorm`, `BipartiteTensor.tensorNorm`: unitarily invariant seminorms on `BipartiteTensor 𝕜 I J`.
- `BipartiteTensor.tensorNorm_conjTranspose`, `BipartiteTensor.tensorNorm_unitary_mul`, `BipartiteTensor.tensorNorm_mul_unitary`: conjugate-transpose and two-sided unitary invariance.
- `BipartiteTensor.tensorNorm_isProj_mul_le`, `BipartiteTensor.tensorNorm_mul_isProj_le`, `BipartiteTensor.tensorNorm_isProj_mul_isProj_le`: contraction under orthogonal projections.
- `BipartiteTensor.continuous_tensorNorm`, `BipartiteTensor.measurable_tensorNorm`: continuity and Borel measurability of `tensorNorm ρ`.
- `BipartiteTensor.IsNormalizedTensorNorm`, `BipartiteTensor.opNorm_le_tensorNorm`, `BipartiteTensor.tensorNorm_eq_zero_iff`, `BipartiteTensor.tensorNorm_pos_of_ne_zero`, `BipartiteTensor.tensorNorm_mul_le`: normalized unitarily invariant tensor norms and ideal / submultiplicativity inequalities.
- `BipartiteTensor.opTensorSeminorm`, `BipartiteTensor.frobeniusTensorSeminorm`, `BipartiteTensor.nuclearTensorSeminorm`, `BipartiteTensor.kyFanTensorSeminorm`, `BipartiteTensor.schattenTensorSeminorm`: canonical unitarily invariant tensor norms and their `IsNormalizedTensorNorm` instances.

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Mirsky 1960](https://doi.org/10.1093/qmath/11.1.50), *Symmetric Gauge Functions and Unitarily Invariant Norms*


### Interval $B_{\pi}^{R^I}$-Tensors and Their Structural Properties

`PaperLib.LinearAlgebra.Tensor.IntervalTensor.BPiInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/IntervalTensor/BPiInterval.lean) · 19 public theorems · 3 definitions · 337 lines

Reusable foundations for interval $B_{\pi}^{R^I}$-tensors on real interval cubic tensors `PaperLib.IntervalTensor m n ℝ`, extending deterministic `PaperLib.CubicTensor.IsBPiRTensor` to closed tensor intervals with a shared weight vector `π : Fin n → ℝ`.

**Main definitions**

- `PaperLib.IntervalTensor.IsIntervalBPiRTensor`: predicate for interval $B_{\pi}^{R^I}$-tensors (`_def`, `@[grind =]` `_iff`).
- `PaperLib.IntervalTensor.bPiIntervalNonZWitness`: symmetric order-2, dimension-2 interval $B_{\pi}^{R^I}$-tensor that is not an interval $Z$-tensor.

**Main results**

- **Basic properties**: `PaperLib.IntervalTensor.IsIntervalBPiRTensor.pos_order`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.bpiWeight`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.mono_weight`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.permModes`.
- **Interval $P$-tensor and positive definiteness consequences**: `PaperLib.IntervalTensor.IsIntervalBPiRTensor.isIntervalPowPTensor_of_odd`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.isIntervalPosDef_of_even_symmetric`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.isIntervalPTensor_of_even_symmetric`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.isIntervalPowPTensor_of_even_symmetric`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.isIntervalPowPTensor`.
- **Endpoint entry bounds**: `PaperLib.IntervalTensor.IsIntervalBPiRTensor.lower_diag_gt_max_rowSum`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.lower_diag_gt_upper_offDiag_of_piProd_le`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.lower_diag_gt_upper_offDiag_of_argmax`, `PaperLib.IntervalTensor.IsIntervalBPiRTensor.upper_offDiag_neg_of_piProd_eq_zero`.
- **Non-vacuity and separation witnesses**: `PaperLib.IntervalTensor.isSymmetric_bPiIntervalNonZWitness`, `PaperLib.IntervalTensor.not_isIntervalZTensor_bPiIntervalNonZWitness`, `PaperLib.IntervalTensor.isIntervalBPiRTensor_bPiIntervalNonZWitness`, `PaperLib.IntervalTensor.exists_isIntervalBPiRTensor_not_isIntervalZTensor`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Orera & Peña 2019](https://doi.org/10.1016/j.laa.2019.07.015), *BπR-tensors*; [Qi & Song 2014](https://doi.org/10.1016/j.laa.2014.05.026), *An even order symmetric B tensor is positive definite*; [Rohn 1994](https://doi.org/10.1137/s0895479891219216), *Positive Definiteness and Stability of Interval Matrices*


### $B_{\pi}^{R}$-Tensors and Their Structural Properties

`PaperLib.LinearAlgebra.Tensor.IntervalTensor.BPiTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/IntervalTensor/BPiTensor.lean) · 62 public theorems · 8 definitions · 1,471 lines

Reusable theory of Orera–Peña $B_{\pi}^{R}$-tensors on real cubic tensors `CubicTensor m n ℝ`.

**Main definitions**

- `PaperLib.CubicTensor.piProd`: multi-index product weight `∏ k : Fin (m - 1), π (J k)`.
- `PaperLib.CubicTensor.IsBPiWeight`: validity of nonnegative weight vector `π : Fin n → ℝ`.
- `PaperLib.CubicTensor.rowTailIdx`, `PaperLib.CubicTensor.rowTailProj`, and `PaperLib.CubicTensor.headTailIdxEquiv`: head/tail multi-index projections and equivalence.
- `PaperLib.CubicTensor.IsBPiRTensor`: Orera–Peña $B_{\pi}^{R}$-tensors on `CubicTensor m n ℝ`.
- `PaperLib.CubicTensor.weightedPartiallyAllOne`: $\pi$-weighted partially all-one tensor.

**Main results**

- **Weights and characterizations**: `PaperLib.CubicTensor.piProd_sum_eq_sum_pow`, `PaperLib.CubicTensor.isBPiWeight_iff_sum_pow`, `PaperLib.CubicTensor.isBPiWeight_iff_sum_of_two_le`, `PaperLib.CubicTensor.isBPiRTensor_iff_fullIdx`, `PaperLib.CubicTensor.isBPiRTensor_identity`.
- **Positivity, strict semi-positivity, and weighted Yuan–You decomposition**: `PaperLib.CubicTensor.IsBPiRTensor.isStrictlySemiPos`, `PaperLib.CubicTensor.IsBPiRTensor.isPowPTensor_of_odd`, `PaperLib.CubicTensor.IsBPiRTensor.decomp_of_isPosOffDiagSymmetric`, `PaperLib.CubicTensor.IsBPiRTensor.decomp_of_isSymmetric`, `PaperLib.CubicTensor.IsBPiRTensor.isPosDef_of_isSymmetric`, `PaperLib.CubicTensor.IsBPiRTensor.isPTensor_of_even_symmetric`, `PaperLib.CubicTensor.IsBPiRTensor.isPowPTensor_of_even_symmetric`.
- **$Z$-tensors, monotonicity, entry inequalities, closures, and $B$-tensor link**: `PaperLib.CubicTensor.IsZTensor.isBPiRTensor_iff_isStrictlyDiagDominant`, `PaperLib.CubicTensor.IsZTensor.isStrictlyDiagDominant_of_isBPiRTensor`, `PaperLib.CubicTensor.IsBPiRTensor.mono_weight`, `PaperLib.CubicTensor.IsBPiRTensor.diag_gt_piProd_mul_rowSum`, `PaperLib.CubicTensor.IsBPiRTensor.diag_gt_offDiag_of_piProd_ge`, `PaperLib.CubicTensor.IsBPiRTensor.diag_gt_offDiag_of_argmax`, `PaperLib.CubicTensor.IsBPiRTensor.offDiag_neg_of_piProd_eq_zero`, `PaperLib.CubicTensor.IsBPiRTensor.conic_add`, `PaperLib.CubicTensor.IsBPiRTensor.conic_add_self`, `PaperLib.CubicTensor.IsBPiRTensor.add_diagonal`, `PaperLib.CubicTensor.IsBPiRTensor.permModes`, `PaperLib.CubicTensor.isBTensor_iff_isBPiRTensor_uniform`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Orera & Peña 2019](https://doi.org/10.1016/j.laa.2019.07.015), *BπR-tensors*; [Qi & Song 2014](https://doi.org/10.1016/j.laa.2014.05.026), *An even order symmetric B tensor is positive definite*


### Interval Cubic Tensors, Power P-Tensors, and Rohn Corner Criteria

`PaperLib.LinearAlgebra.Tensor.IntervalTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/IntervalTensor/Basic.lean) · 72 public theorems · 21 definitions · 998 lines

Reusable foundations for interval cubic tensors `PaperLib.IntervalTensor m n R`, Ding–Luo–Qi power $P$-tensors `PaperLib.CubicTensor.IsPowPTensor`, mode permutations `PaperLib.CubicTensor.permModes`, Rohn corner tensors `PaperLib.IntervalTensor.corner`, and even-order corner equivalences.

**Main definitions**

- **Power $P$-tensors and mode permutations**: `PaperLib.CubicTensor.IsPowPTensor` and `PaperLib.CubicTensor.permModes`.
- **Interval cubic tensors**: `PaperLib.IntervalTensor`, `PaperLib.IntervalTensor.lower`, `PaperLib.IntervalTensor.upper`, `PaperLib.IntervalTensor.ofBounds`, `PaperLib.IntervalTensor.pure`, `PaperLib.IntervalTensor.permModes`, `PaperLib.IntervalTensor.center`, `PaperLib.IntervalTensor.radius`, `PaperLib.IntervalTensor.IsSymmetric`, `PaperLib.IntervalTensor.signDiagMatrix`, `PaperLib.IntervalTensor.corner`.
- **Interval positivity classes**: `PaperLib.IntervalTensor.IsIntervalZTensor`, `PaperLib.IntervalTensor.IsIntervalPTensor`, `PaperLib.IntervalTensor.IsIntervalPowPTensor`, `PaperLib.IntervalTensor.IsIntervalPosDef`.

**Main results**

- **Power $P$-tensor criteria**: `PaperLib.CubicTensor.isPowPTensor_iff_isPTensor_of_even`, `PaperLib.CubicTensor.IsPosDef.isPowPTensor`, `PaperLib.CubicTensor.IsPowPTensor.diag_pos`, `PaperLib.CubicTensor.IsSymmetric.isPowPTensor_iff_isPosDef_of_even`, `PaperLib.CubicTensor.isPowPTensor_identity`, `PaperLib.CubicTensor.rowSum_permModes`, `PaperLib.CubicTensor.IsSymmetric.permModes`.
- **Corner equivalences**: `PaperLib.IntervalTensor.corner_mem`, `PaperLib.IntervalTensor.isIntervalZTensor_iff_upper`, `PaperLib.IntervalTensor.isIntervalPosDef_iff_forall_corner`, `PaperLib.IntervalTensor.isIntervalPowPTensor_iff_forall_corner_of_even`, `PaperLib.IntervalTensor.isIntervalPTensor_iff_forall_corner_of_even`.
- **Non-vacuity and parity sharpness witnesses**: `PaperLib.IntervalTensor.nonDiagIntervalPosWitness`, `PaperLib.IntervalTensor.oddOrderCornerWitness`, and `PaperLib.IntervalTensor.exists_forall_corner_isPowPTensor_not_isIntervalPowPTensor_odd`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Ding, Luo & Qi 2018](https://doi.org/10.1016/j.laa.2018.06.028), *P-tensors, P0-tensors, and their applications*; [Song & Qi 2014](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*; [Rohn 1989](https://doi.org/10.1016/0024-3795(89)90004-9), *Systems of linear interval equations*; [Rohn 1994](https://doi.org/10.1137/s0895479891219216), *Positive Definiteness and Stability of Interval Matrices*


### Multilinear Rank, CP Rank, and Exact Multilinear-Rank Tucker Core Bounds

`PaperLib.LinearAlgebra.Tensor.MultilinearRank.CpRankBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/MultilinearRank/CpRankBounds.lean) · 26 public theorems · 2 definitions · 376 lines

Multilinear unfolding ranks, coordinate canonical polyadic (CP) tensor rank, equivalence with `PiTensorProduct.tensorRank`, mode-rank lower bounds, exact multilinear-rank Tucker core decomposition with left inverses, and the complementary multilinear-rank product upper bound over arbitrary fields.

**Main declarations**

- `LinearAlgebra.Tensor.MultilinearRank.multilinearRank`, `LinearAlgebra.Tensor.MultilinearRank.cpRank`, `LinearAlgebra.Tensor.MultilinearRank.cpRank_eq_piTensorProduct_tensorRank`: unfolding rank, CP rank, and equivalence with `PiTensorProduct.tensorRank`.
- `LinearAlgebra.Tensor.MultilinearRank.modeRank_le_cpRank`, `LinearAlgebra.Tensor.MultilinearRank.exists_exactMultilinearRank_tucker_leftInv`, `LinearAlgebra.Tensor.MultilinearRank.exists_exactMultilinearRank_tucker`, `LinearAlgebra.Tensor.MultilinearRank.cpRank_le_prod_multilinearRank_compl`: mode-rank lower bound, exact Tucker core of shape `fun j ↦ multilinearRank A j`, and complementary product upper bound.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*


### Column Kruskal Rank and Kruskal's 3-Way CP Uniqueness Theorem

`PaperLib.LinearAlgebra.Tensor.MultilinearRank.KruskalUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/MultilinearRank/KruskalUniqueness.lean) · 42 public theorems · 7 definitions · 1,441 lines

Column Kruskal rank of factor matrices, the 2-way rank-support bound and binary tensor linear independence criterion, Kruskal's Permutation Lemma, permutation alignment by backward induction, Kruskal's 1977 3-way CP uniqueness theorem over arbitrary fields (`2 * R + 2 ≤ k_A + k_B + k_C`), rank-one uniqueness, coordinate factor-matrix uniqueness, the bridge to `PiTensorProduct.IsUniqueTensorRankDecomp`, and concrete rational non-vacuity and sharpness witnesses.

**Main declarations**

- `LinearAlgebra.Tensor.MultilinearRank.colKruskalRank`: column Kruskal rank of factor matrices.
- `LinearAlgebra.Tensor.MultilinearRank.rank_support_bound_tmulDualEval`, `LinearAlgebra.Tensor.MultilinearRank.linearIndependent_tmul_of_kruskalRank`, `LinearAlgebra.Tensor.MultilinearRank.kruskal_permutation_lemma`, `LinearAlgebra.Tensor.MultilinearRank.perm_eq_refl_of_support_invariant`, `LinearAlgebra.Tensor.MultilinearRank.kruskalRank_svec_uniqueness`, `LinearAlgebra.Tensor.MultilinearRank.rankOne_svec_uniqueness`, `LinearAlgebra.Tensor.MultilinearRank.kruskalRank_svec_uniqueness_coord`, `LinearAlgebra.Tensor.MultilinearRank.isUniqueTensorRankDecomp_of_kruskal`: Kruskal's 1977 uniqueness theorem over arbitrary fields (`2 * R + 2 ≤ k_A + k_B + k_C`), `R = 1` uniqueness, coordinate factor-matrix uniqueness, and `PiTensorProduct.IsUniqueTensorRankDecomp` bridge.
- `LinearAlgebra.Tensor.MultilinearRank.exists_kruskal_uniqueness_fin_two_witness`, `LinearAlgebra.Tensor.MultilinearRank.exists_kruskal_nonunique_sharpness_witness`: rational non-vacuity (`R = 2, k_A = k_B = k_C = 2`) and sharpness (`k_A + k_B + k_C = 2 * R + 1`) witnesses.

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Sidiropoulos, De Lathauwer, Fu et al. 2017](https://doi.org/10.1109/tsp.2017.2690524), *Tensor Decomposition for Signal Processing and Machine Learning*


### Strassen Preordered Commutative Semirings and Asymptotic Spectral Duality

`PaperLib.LinearAlgebra.Tensor.StrassenPreorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/StrassenPreorder.lean) · 46 public theorems · 10 definitions · 1,489 lines

Given a commutative semiring `S` equipped with a preorder `≤`, a *Strassen preorder* (`PaperLib.IsStrassenPreorder`) is a preorder compatible with addition and multiplication whose natural-number embedding `(· : ℕ → S)` reflects and preserves order and makes every nonzero element an order unit up to positive natural multiples.

**Main definitions**

- `PaperLib.IsStrassenPreorder`: Strassen preorder typeclass on a preordered commutative semiring.
- `PaperLib.SpectralPoint`: monotone semiring homomorphisms `S → ℝ` with nonnegative values.
- `PaperLib.StrassenPreorder.abstractRank`: minimal `r : ℕ` with `a ≤ (r : S)`.
- `PaperLib.StrassenPreorder.asymptoticRank`: Fekete limit `lim_{n → ∞} abstractRank (a ^ n)^(1/n)`.
- `PaperLib.StrassenPreorder.AsymptoticLe`: subexponential asymptotic restriction `a ≲ b`.

**Main results**

- `PaperLib.StrassenPreorder.zero_le`: `0 ≤ x` holds automatically for every `x : S`.
- `PaperLib.StrassenPreorder.catalyst_cancel`: multiplicative catalyst cancellation `1 ≤ z → z * x ≤ z * y → x ^ L ≤ z * y ^ L`.
- `PaperLib.StrassenPreorder.tendsto_asymptoticRank`: Fekete convergence of `n`-th roots of `abstractRank (a ^ n)` to `asymptoticRank a`.
- `PaperLib.StrassenPreorder.compactSpace_spectralPoint`, `PaperLib.StrassenPreorder.nonempty_spectralPoint`: compactness and nonemptiness of the spectrum.
- `PaperLib.StrassenPreorder.asymptoticLe_iff_forall_le`: Strassen's asymptotic restriction duality.
- `PaperLib.StrassenPreorder.isGreatest_spectralPoint_eval`, `PaperLib.StrassenPreorder.asymptoticRank_eq_iSup`: Strassen's asymptotic rank duality.

**Sources**: [Strassen 1988](https://doi.org/10.1515/crll.1988.384.102), *The asymptotic spectrum of tensors*


### Order-`k` Tensor Arrays, Kronecker Operations, Local Maps, and Flattenings

`PaperLib.LinearAlgebra.Tensor.TensorArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/TensorArray.lean) · 68 public theorems · 26 definitions · 1,498 lines

Coordinate-level `k`-th order tensor arrays (`PaperLib.TensorArray k R`) over a commutative semiring `R`, equipped with Kronecker direct sum `kroneckerAdd`, Kronecker product `kroneckerMul`, leg concatenation `tensorConstruct`, diagonal arrays `diagArray`, aligned partial direct sums `partialDirectSum`, leg permutations `permuteLegs`, local matrix action `applyLocal`, restriction `RestrictsTo`, local isomorphism `Isomorphic`, within-leg coordinate-permutation equivalence `CoordPermEquiv`, and matrix flattenings (`flatteningMatrix`, `flatteningRank`).

**Main definitions**

- `PaperLib.TensorArray`, `kroneckerAdd`, `kroneckerMul`, `tensorConstruct`, `diagArray`, `partialDirectSum`, `permuteLegs`, `applyLocal`, `RestrictsTo`, `Isomorphic`, `MutuallyRestricts`, `CoordPermEquiv`, `flatteningMatrix`, `flatteningRank`.

**Main results**

- `PaperLib.TensorArray.kroneckerAdd_comm_coordPermEquiv`, `kroneckerAdd_assoc_coordPermEquiv`, `kroneckerMul_comm_coordPermEquiv`, `kroneckerMul_assoc_coordPermEquiv`, `kroneckerMul_kroneckerAdd_distrib`, `diagArray_one_kroneckerMul_coordPermEquiv`.
- `PaperLib.TensorArray.RestrictsTo.refl`, `trans`, `kroneckerAdd`, `kroneckerMul`.
- `PaperLib.TensorArray.flatteningRank_mono_of_restrictsTo`, `flatteningRank_kroneckerAdd`, `flatteningRank_kroneckerMul`, `flatteningRank_diagArray`.

**Sources**: [Bürgisser, Clausen & Shokrollahi 1997](https://doi.org/10.1007/978-3-662-03338-8), *Algebraic Complexity Theory*


### Tensor Degeneration, Weight Degeneration, Bini Extraction, and Rational Specialization

`PaperLib.LinearAlgebra.Tensor.TensorDegeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/TensorDegeneration.lean) · 18 public theorems · 3 definitions · 1,090 lines

Over any field `F` and tensor order `k ≥ 2`, a `k`-th order tensor `T` *degenerates* to `S` with leading degree `a` (`DegeneratesToWithOrder a S T`) if polynomial local matrices `L_d(ε)` over `Polynomial F` yield vanishing coefficients in all degrees `< a` and degree-`a` coefficient `S`.

**Main definitions**

- `PaperLib.TensorSemiring.ArrayDegeneratesWithOrder`: array-level polynomial degeneration of leading degree `a`.
- `PaperLib.TensorSemiring.DegeneratesToWithOrder`, `PaperLib.TensorSemiring.DegeneratesTo`: degeneration on `TensorSemiring k F`.

**Main results**

- `PaperLib.TensorSemiring.DegeneratesTo.trans`, `DegeneratesTo.add`, `DegeneratesTo.mul`: transitivity and semiring compatibility of degeneration.
- `PaperLib.TensorSemiring.degeneratesTo_of_weights`: monomial weight degeneration.
- `PaperLib.TensorSemiring.DegeneratesToWithOrder.pow_le_choose_mul`, `PaperLib.TensorSemiring.DegeneratesTo.asymptoticLe`: Bini coefficient extraction.
- `PaperLib.TensorSemiring.degeneratesTo_natCast_of_rank_ratFunc_le`: rational specialization over `RatFunc F`.

**Sources**: [Bürgisser, Clausen & Shokrollahi 1997](https://doi.org/10.1007/978-3-662-03338-8), *Algebraic Complexity Theory*; [Bini 1980](https://doi.org/10.1007/bf02575865), *Relations between exact and approximate bilinear algorithms. Applications*


### `(1, m)`-Tensors, Symmetric Polarization, and Induced Diagonal Operator Norms

`PaperLib.LinearAlgebra.Tensor.TensorNorm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/TensorNorm/Basic.lean) · 118 public theorems · 15 definitions · 1,196 lines

Foundations for order-`(1, m)` tensors `PaperLib.TensorNorm.Tensor1M d m n R := Fin d → CubicTensor m n R`, inclusion-exclusion polarization of symmetric multilinear maps, induced diagonal operator norms `PaperLib.ContinuousMultilinearMap.opDiagNorm`, and coordinate-bridge operator norms `PaperLib.TensorNorm.Tensor1M.inducedNorm` across arbitrary finite-dimensional real normed spaces without typeclass diamonds.

**Main declarations**

- `PaperLib.CubicTensor.toMultilinearMap`, `PaperLib.CubicTensor.IsSymmetric.eq_zero_of_forall_homogForm_eq_zero`: multilinear bundling of cubic tensors and polarization vanishing from `homogForm`.
- `PaperLib.MultilinearMap.sum_neg_one_pow_sub_card_map_sum`, `PaperLib.MultilinearMap.eq_zero_of_forall_diag_eq_zero`: subset-sum inclusion-exclusion polarization identity and diagonal vanishing for symmetric multilinear maps over characteristic-zero fields.
- `PaperLib.ContinuousMultilinearMap.opDiagNorm`, `PaperLib.ContinuousMultilinearMap.opDiagNorm_nonneg`, `PaperLib.ContinuousMultilinearMap.norm_diag_le_opDiagNorm_mul_pow`, `PaperLib.ContinuousMultilinearMap.opDiagNorm_le_of_bound`, `PaperLib.ContinuousMultilinearMap.opDiagNorm_zero`, `PaperLib.ContinuousMultilinearMap.opDiagNorm_add_le`, `PaperLib.ContinuousMultilinearMap.opDiagNorm_smul`, `PaperLib.ContinuousMultilinearMap.opDiagNorm_neg`, `PaperLib.ContinuousMultilinearMap.continuous_diag`, `PaperLib.ContinuousMultilinearMap.opDiagNorm_eq_sSup_sphere`, `PaperLib.ContinuousMultilinearMap.exists_norm_diag_eq_opDiagNorm`, `PaperLib.ContinuousMultilinearMap.opDiagNorm_eq_zero_iff_of_symmetric`: induced diagonal operator norm on continuous `m`-multilinear maps, scaling, seminorm properties, unit-sphere supremum and compactness attainment in finite dimensions, and definiteness under symmetry.
- `PaperLib.TensorNorm.Tensor1M`, `PaperLib.TensorNorm.Tensor1M.IsCovSymmetric`, `PaperLib.TensorNorm.Tensor1M.contractVec`, `PaperLib.TensorNorm.Tensor1M.contractMat`, `PaperLib.TensorNorm.Tensor1M.sliceMatrix`, `PaperLib.TensorNorm.Tensor1M.allModeCovProd`, `PaperLib.TensorNorm.Tensor1M.postMulMatrix`: `(1, m)`-tensors, covariant-mode symmetry, vector/matrix contractions (`B x^m`, `B x^{m-1}`), order-2 matrix slices, covariant-mode and contravariant-mode matrix products, and contraction compatibility laws.
- `PaperLib.TensorNorm.Tensor1M.toContinuousMultilinearMap`, `PaperLib.TensorNorm.Tensor1M.inducedNorm`, `PaperLib.TensorNorm.Tensor1M.norm_contractVec_le_inducedNorm`, `PaperLib.TensorNorm.Tensor1M.exists_coord_norm_eq_one_inducedNorm`, `PaperLib.TensorNorm.Tensor1M.inducedNorm_eq_zero_iff`: diamond-free coordinate bridge across linear equivalences `eA : (Fin d → ℝ) ≃ₗ[ℝ] EA` and `eB : (Fin n → ℝ) ≃ₗ[ℝ] EB`, induced diagonal norm, sphere attainment, and symmetry definiteness.
- `PaperLib.TensorNorm.Tensor1M.symmWitness`, `PaperLib.TensorNorm.Tensor1M.asymWitness`: concrete `Fin 2` non-vacuity and symmetry-sharpness witnesses.

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Kulik, Ruth, Orton-Urbina & Savransky 2025](https://doi.org/10.2514/1.g009054), *Applications of Induced Tensor Norms to Guidance Navigation and Control*; [Friedland & Lim 2016](https://doi.org/10.1090/mcom/3239), *Nuclear norm of higher-order tensors*


### Ellipsoidal Matrix Norms, Tensor `D`-Eigenvalues, and Induced `(2, D)`-Norms

`PaperLib.LinearAlgebra.Tensor.TensorNorm.DEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/TensorNorm/DEigenvalue.lean) · 131 public theorems · 14 definitions · 1,271 lines

Flags: 2 formalization caveats

Theory of symmetric positive definite matrix square roots, analytical properties of ellipsoidal vector norms `Matrix.ellipsoidNorm` (extending `Probability.Concentration.RidgeLeverage`), ellipsoidal unit spheres `PaperLib.CubicTensor.dUnitSphere`, generalized tensor `D`-eigenpairs `PaperLib.CubicTensor.IsDEigenpair`, congruent Z-eigenpair reductions via `PaperLib.CubicTensor.dTransform`, induced `(2, D)`-norms `PaperLib.TensorNorm.Tensor1M.l2DNorm`, and doubly-ellipsoidal operator norms `PaperLib.TensorNorm.Tensor1M.ellipsoidInducedNorm` under standard Lean axioms.

**Main declarations**

- `PaperLib.Matrix.PosSemidef.cfcSqrt_mul_self`, `PaperLib.Matrix.PosSemidef.eq_cfcSqrt_of_mul_self`, `PaperLib.Matrix.PosDef.cfcSqrt_posDef`, `PaperLib.Matrix.PosDef.isSymm_cfcSqrt`, `PaperLib.Matrix.PosDef.transpose_cfcSqrt`, `PaperLib.Matrix.PosDef.cfcSqrt_mul_self`, `PaperLib.Matrix.PosDef.eq_cfcSqrt_of_mul_self`, `PaperLib.Matrix.PosDef.posDef_inv_cfcSqrt`, `PaperLib.Matrix.PosDef.isSymm_inv_cfcSqrt`, `PaperLib.Matrix.PosDef.transpose_inv_cfcSqrt`, `PaperLib.Matrix.PosDef.cfcSqrt_mul_inv_cfcSqrt`, `PaperLib.Matrix.PosDef.inv_cfcSqrt_mul_cfcSqrt`, `PaperLib.Matrix.PosDef.inv_cfcSqrt_mul_self_mul_inv_cfcSqrt`: properties and uniqueness of `CFC.sqrt D` and `(CFC.sqrt D)⁻¹`.
- `PaperLib.Matrix.ellipsoidNorm_nonneg`, `PaperLib.Matrix.ellipsoidNorm_eq_zero_iff`, `PaperLib.Matrix.norm_toSeminormedAddCommGroup`, `PaperLib.Matrix.norm_toNormedAddCommGroup`, `PaperLib.Matrix.norm_e2_cfcSqrt_mulVec`, `PaperLib.Matrix.ellipsoidNorm_add_le`, `PaperLib.Matrix.ellipsoidNorm_parallelogram`, `PaperLib.Matrix.ellipsoidLinearEquiv`: norm axioms and isometric equivalence of `Matrix.ellipsoidNorm` with the Euclidean norm via `CFC.sqrt D`, triangle inequality, bridge to `Matrix.toNormedAddCommGroup`, and parallelogram law.
- `PaperLib.CubicTensor.dUnitSphere`, `PaperLib.CubicTensor.dUnitSphereEquiv`, `PaperLib.CubicTensor.IsDEigenpair`, `PaperLib.CubicTensor.IsDEigenvalue`, `PaperLib.CubicTensor.dEigenvalueSet`, `PaperLib.CubicTensor.maxDEigenvalue`, `PaperLib.CubicTensor.minDEigenvalue`, `PaperLib.CubicTensor.dTransform`: ellipsoidal unit sphere, tensor `D`-eigenpairs, `D`-spectrum, congruent tensor transformation, operator factorization, and bijective equivalence with Z-eigenpairs (`PaperLib.CubicTensor.isDEigenpair_iff_isZEigenpair_dTransform`, `PaperLib.CubicTensor.dEigenvalueSet_eq_zEigenvalueSet_dTransform`, `PaperLib.CubicTensor.exists_max_isDEigenpair`, `PaperLib.CubicTensor.maxDEigenvalue_eq_sSup_dUnitSphere`, `PaperLib.CubicTensor.homogForm_le_maxDEigenvalue_mul_dotProduct_mulVec_pow`).
- `PaperLib.TensorNorm.Tensor1M.dCovTransform`, `PaperLib.TensorNorm.Tensor1M.l2DNorm`, `PaperLib.TensorNorm.Tensor1M.dTransform_symmSquare`, `PaperLib.TensorNorm.Tensor1M.vecContract_dTransform_symmSquare`, `PaperLib.TensorNorm.Tensor1M.l2DNorm_sq_eq_maxDEigenvalue`, `PaperLib.TensorNorm.Tensor1M.l2DNorm_eq_sqrt_maxDEigenvalue`, `PaperLib.TensorNorm.Tensor1M.ellipsoidInducedNorm`: induced `(2, D)`-norm and doubly-ellipsoidal norm on `(1, m)`-tensors, supremum and `inducedNorm` characterizations, tensor-square congruence, partial-symmetry contraction, and variational `D`-eigenvalue formula.
- `PaperLib.Matrix.anisotropicDiagTwo`, `PaperLib.TensorNorm.Tensor1M.identitySliceTensor`: explicit `Fin 2` anisotropic positive definite witness (`D = diag(1, 4)`, `B⁰ = I₂`) with `D`-eigenpairs `(1, ![1, 0])` and `(1 / 16, ![0, 1 / 2])` and exact norm `B.l2DNorm D = 1`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Qi, Wang & Wu 2007](https://doi.org/10.1016/j.cam.2007.10.012), *D-eigenvalues of diffusion kurtosis tensors*; [Kulik, Ruth, Orton-Urbina & Savransky 2025](https://doi.org/10.2514/1.g009054), *Applications of Induced Tensor Norms to Guidance Navigation and Control*


### Mixed Induced Norms and Matricization Bounds for `(1, m)`- and `(1, 2)`-Tensors

`PaperLib.LinearAlgebra.Tensor.TensorNorm.MixedNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/TensorNorm/MixedNorm.lean) · 122 public theorems · 13 definitions · 1,282 lines

Mixed operator norms and matricization spectral bounds for real order-`(1, m)` and order-`(1, 2)` tensors `PaperLib.TensorNorm.Tensor1M d m n ℝ`: the `(∞, 2)`-induced norm `PaperLib.TensorNorm.Tensor1M.infL2Norm` and its exact slice spectral characterization under covariant symmetry, the general `(Frobenius, b)`-norm `PaperLib.TensorNorm.Tensor1M.frobContractNorm` and its Euclidean and supremum specializations `PaperLib.TensorNorm.Tensor1M.frobL2Norm` and `PaperLib.TensorNorm.Tensor1M.frobInfNorm`, mode-3 and mode-1 unfoldings and Gram matrices, the fiber-`ℓ₁` matrix bound for `(Frobenius, ∞)`-norms, and concrete `2 × 2` comparison witnesses.

**Main declarations**

- `PaperLib.TensorNorm.Tensor1M.infL2Norm`, `PaperLib.TensorNorm.Tensor1M.norm_contractVec_le_infL2Norm`, `PaperLib.TensorNorm.Tensor1M.abs_contractVec_apply_le_infL2Norm`, `PaperLib.TensorNorm.Tensor1M.exists_dot_eq_one_infL2Norm`, `PaperLib.TensorNorm.Tensor1M.infL2Norm_eq_zero_iff`, `PaperLib.TensorNorm.Tensor1M.infL2Norm_le_sup_maxSingularValue_sliceMatrix`, `PaperLib.TensorNorm.Tensor1M.IsCovSymmetric.infL2Norm_eq_sup_maxSingularValue_sliceMatrix`, `PaperLib.TensorNorm.Tensor1M.skewSliceWitness`: `(∞, 2)`-induced norm, sphere attainment, symmetry definiteness, general slice spectral upper bound, exact equality under covariant symmetry, and skew-symmetric sharpness witness.
- `PaperLib.TensorNorm.Tensor1M.frobContractNorm`, `PaperLib.TensorNorm.Tensor1M.frobL2Norm`, `PaperLib.TensorNorm.Tensor1M.frobInfNorm`, `PaperLib.TensorNorm.Tensor1M.frobNorm_contractMat_le_frobContractNorm`, `PaperLib.TensorNorm.Tensor1M.exists_coord_norm_eq_one_frobContractNorm`, `PaperLib.TensorNorm.Tensor1M.l2Norm_le_frobL2Norm`: `(Frobenius, b)`-norm of `B.contractMat x`, homogeneity, seminorm laws, sphere attainment, and dominance over `PaperLib.TensorNorm.Tensor1M.l2Norm`.
- `PaperLib.TensorNorm.Tensor1M.mode3Unfolding`, `PaperLib.TensorNorm.Tensor1M.mode3Gram`, `PaperLib.TensorNorm.Tensor1M.transpose_mul_mode3Unfolding`, `PaperLib.TensorNorm.Tensor1M.posSemidef_mode3Gram`, `PaperLib.TensorNorm.Tensor1M.frobNorm_contractMat_sq_eq_quadForm_mode3Gram`, `PaperLib.TensorNorm.Tensor1M.frobL2Norm_eq_maxSingularValue_mode3Unfolding`, `PaperLib.TensorNorm.Tensor1M.frobL2Norm_eq_sqrt_eigenvalues₀_mode3Gram`, `PaperLib.TensorNorm.Tensor1M.l2Norm_le_maxSingularValue_mode3Unfolding`: mode-3 unfolding, Gram matrix, quadratic form identity, exact spectral characterization of `frobL2Norm`, and mode-3 `2`-norm upper bound.
- `PaperLib.TensorNorm.Tensor1M.mode1Unfolding`, `PaperLib.TensorNorm.Tensor1M.outerVec`, `PaperLib.TensorNorm.Tensor1M.contractVec_eq_mode1Unfolding_mulVec`, `PaperLib.TensorNorm.Tensor1M.norm_toLp_outerVec`, `PaperLib.TensorNorm.Tensor1M.l2Norm_le_maxSingularValue_mode1Unfolding`, `PaperLib.TensorNorm.Tensor1M.l2Norm_le_min_maxSingularValue_unfoldings`: mode-1 unfolding, outer-product vectorization, and mode-1 and combined `2`-norm upper bounds.
- `PaperLib.TensorNorm.Tensor1M.fiberL1Matrix`, `PaperLib.TensorNorm.Tensor1M.frobInfNorm_le_frobNorm_fiberL1Matrix`, `PaperLib.TensorNorm.Tensor1M.frobInfNorm_eq_frobNorm_fiberL1Matrix_of_nonneg`: fiber-`ℓ₁` matrix upper bound for `frobInfNorm` and exact attainment under entrywise nonnegativity (or row-fiber sign coherence).
- `PaperLib.TensorNorm.Tensor1M.mode3TighterWitness`, `PaperLib.TensorNorm.Tensor1M.mode1TighterWitness`, `PaperLib.TensorNorm.Tensor1M.frobInfStrictWitness`: concrete comparison witnesses separating mode-3 and mode-1 unfolding bounds and witnessing strictness of the fiber-`ℓ₁` `(Frobenius, ∞)` bound.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kulik, Ruth, Orton-Urbina & Savransky 2025](https://doi.org/10.2514/1.g009054), *Applications of Induced Tensor Norms to Guidance Navigation and Control*


### Spectral Theory of Induced Euclidean `2`-Norms and Symmetric Higher-Order Power Iteration

`PaperLib.LinearAlgebra.Tensor.TensorNorm.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/TensorNorm/Spectral.lean) · 83 public theorems · 13 definitions · 1,259 lines

Spectral theory for induced Euclidean `2`-norms of `(1, m)`-tensors `PaperLib.TensorNorm.Tensor1M d m n ℝ`, tensor squaring and symmetrization, variational Z-eigenvalue characterization, orthogonal/unitary invariance, partial-symmetry power-iteration identities, and monotone ascent of symmetric higher-order power iteration on convex unit-ball forms.

**Main declarations**

- `PaperLib.TensorNorm.Tensor1M.e2`, `PaperLib.TensorNorm.Tensor1M.l2Norm`, `PaperLib.TensorNorm.Tensor1M.l2Norm_eq_sSup`, `PaperLib.TensorNorm.Tensor1M.l2Norm_eq_sSup_sphere`, `PaperLib.TensorNorm.Tensor1M.exists_dot_eq_one_l2Norm`, `PaperLib.TensorNorm.Tensor1M.l2Norm_eq_zero_iff`: Euclidean coordinate bridge `(Fin k → ℝ) ≃ₗ[ℝ] EuclideanSpace ℝ (Fin k)` and induced `2`-norm on `Tensor1M d m n ℝ`.
- `PaperLib.TensorNorm.Tensor1M.square`, `PaperLib.TensorNorm.Tensor1M.symmSquare`: tensor square `B.square : CubicTensor (2 * m) n R` and symmetrized square `B.symmSquare : CubicTensor (2 * m) n ℝ` (via `CubicTensor.symmetrize` from `PaperLib.LinearAlgebra.StructuredTensor.Gershgorin`) preserving `homogForm x = ‖e2 d (B.contractVec x)‖^2`.
- `PaperLib.CubicTensor.isZEigenpair_neg`, `PaperLib.CubicTensor.isZEigenvalue_neg`, `PaperLib.CubicTensor.maxZEigenvalue_nonneg_of_homogForm_nonneg`: negation symmetry and nonnegativity for `CubicTensor.maxZEigenvalue`.
- `PaperLib.TensorNorm.Tensor1M.vecContract_square`, `PaperLib.TensorNorm.Tensor1M.vecContract_symmSquare`, `PaperLib.TensorNorm.Tensor1M.vecContract_symmSquare_eq_square`: partial-symmetry contraction identities `(B.symmSquare).vecContract x = (B.square).vecContract x = (B.contractMat x)ᵀ *ᵥ B.contractVec x`.
- `PaperLib.TensorNorm.Tensor1M.l2Norm_sq_eq_maxZEigenvalue`, `PaperLib.TensorNorm.Tensor1M.l2Norm_eq_sqrt_maxZEigenvalue`, `PaperLib.TensorNorm.Tensor1M.isZEigenpair_symmSquare_norm_eq`, `PaperLib.TensorNorm.Tensor1M.l2Norm_eq_norm_contractVec_of_maxZEigenpair`, `PaperLib.TensorNorm.Tensor1M.l2Norm_postMulMatrix_unitary`, `PaperLib.TensorNorm.Tensor1M.l2Norm_allModeCovProd_unitary`, `PaperLib.TensorNorm.Tensor1M.l2Norm_unitary_invariant`: variational Z-eigenvalue formula for `B.l2Norm`, Z-eigenpair norm identities, and left/right unitary invariance.
- `PaperLib.CubicTensor.powerIterStep`, `PaperLib.CubicTensor.powerIterSeq`, `PaperLib.CubicTensor.homogForm_le_homogForm_powerIterStep`, `PaperLib.CubicTensor.homogForm_powerIterSeq_monotone`: symmetric higher-order power iteration and monotone ascent on convex unit-ball forms.
- `Fin 2` non-vacuity and sharpness witnesses on `PaperLib.TensorNorm.Tensor1M.symmWitness` (`l2Norm = √2`, convex unit-ball form) and `PaperLib.TensorNorm.Tensor1M.offDiagTensor` (`B⁰ = [[0, 1], [1, 0]]`, non-convex unit-ball form with period-2 power-iteration cycle).

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Kofidis & Regalia 2002](https://doi.org/10.1137/s0895479801387413), *On the Best Rank-1 Approximation of Higher-Order Supersymmetric Tensors*; [Kulik, Ruth, Orton-Urbina & Savransky 2025](https://doi.org/10.2514/1.g009054), *Applications of Induced Tensor Norms to Guidance Navigation and Control*; [Kolda & Mayo 2011](https://doi.org/10.1137/100801482), *Shifted Power Method for Computing Tensor Eigenpairs*


### The Order-`k` Tensor Semiring, Rank, Subrank, and Spectral Duality

`PaperLib.LinearAlgebra.Tensor.TensorSemiring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Tensor/TensorSemiring.lean) · 59 public theorems · 18 definitions · 1,457 lines

For `k ≥ 1` and a nonzero-divisor commutative semiring `R`, the *`k`-th order tensor semiring* `PaperLib.TensorSemiring k R` is the disjoint union of coordinate-permutation classes of nonzero `k`-th order tensor arrays with a formal zero element `0`. Equipped with Kronecker direct sum `+` (`⊕_K`), Kronecker product `*` (`⊗_K`), multiplicative unit `1 = [Id_k(1)]`, and restriction preorder `≤` (`≼`), `TensorSemiring k R` is a preordered commutative semiring.

**Main definitions**

- `PaperLib.TensorSemiring`: `k`-th order tensors modulo within-leg coordinate permutations, with formal `0`.
- `PaperLib.TensorSemiring.ofArray`, `diagTensor`, `flatteningRank`, `permuteLegs`, `mapRingHom`.
- `PaperLib.TensorSemiring.tensorRank`, `tensorSubrank`, `asymptoticRank`, `asymptoticSubrank`.

**Main results**

- `PaperLib.TensorSemiring.instCommSemiring`, `instPreorder`, `instIsStrassenPreorder`.
- `PaperLib.TensorSemiring.permuteLegs_add`, `permuteLegs_mul`, `permuteLegs_mono`: semiring and order compatibility of leg permutations.
- `PaperLib.TensorSemiring.tendsto_asymptoticRank`, `tendsto_asymptoticSubrank`: Fekete limit convergence of `R(T^N)^(1/N)` and `Q(T^N)^(1/N)`.
- `PaperLib.TensorSemiring.isGreatest_spectralPoint_eval`, `asymptoticLe_iff_forall_spectralPoint_le`: Strassen's spectral duality on `TensorSemiring k F`.

**Sources**: [Strassen 1988](https://doi.org/10.1515/crll.1988.384.102), *The asymptotic spectrum of tensors*


