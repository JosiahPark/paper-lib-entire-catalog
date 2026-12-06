# Optimal Recovery

Area `PaperLib.NumericalAnalysis.OptimalRecovery` of DeepMind's PaperLib: 9 modules, 401 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChebyshevCenter` | 69 | Chebyshev Eccentricity, Chebyshev Radius, and Minimum Enclosing Balls |
| `ChebyshevRecovery` | 61 | Chebyshev Centers, Chebyshev Radii, and Optimal Recovery in Hilbert Spaces |
| `ChebyshevSymmetric` | 10 | Real Chebyshev Eccentricity Bridges, `RCLike` Uniqueness, and Symmetric Witnesses |
| `CollectiveOMP` | 31 | Collective and Worst-Case Orthogonal Matching Pursuit for Subspaces |
| `DictionaryGeometry` | 45 | Dictionary $\ell^1$ Geometry and Orthogonal Matching Pursuit for Subspaces |
| `GreedyWidth` | 29 | Weak Greedy Reduced-Basis Approximation and Kolmogorov $n$-Width Rates |
| `InformationRadius` | 83 | Information Radius, Golomb–Weinberger Duality, and Optimal Recovery |
| `PBDW` | 7 | Parametrized-Background Data-Weak Recovery, Cylinder Optimality, and Optimal Affine Recovery |
| `SubspaceAngle` | 66 | Subspace Inf–Sup Angles, Restricted Orthogonal Projections, and Gram–Rayleigh Identities |

### Chebyshev Eccentricity, Chebyshev Radius, and Minimum Enclosing Balls

`PaperLib.NumericalAnalysis.OptimalRecovery.ChebyshevCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/ChebyshevCenter.lean) · 69 public theorems · 5 definitions · 934 lines

Flags: 1 formalization caveat

Metric, normed-space, one-dimensional, compact, and Hilbert-space theory of Chebyshev eccentricity, extended and real Chebyshev radii, and Chebyshev centers (minimum enclosing closed-ball centers), providing the geometric foundation for Golomb--Weinberger and Micchelli--Rivlin optimal recovery.

**Main declarations**

- **Core metric definitions and API**: `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius`, `NumericalAnalysis.OptimalRecovery.IsChebyshevCenter`, `NumericalAnalysis.OptimalRecovery.chebyshevCenters`, `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_empty`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius_empty`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_empty`, `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_singleton`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius_singleton`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_singleton`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_singleton`, `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_mono`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius_mono`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_nonneg`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_mono`.
- **Diameter bounds and real boundedness bridges**: `NumericalAnalysis.OptimalRecovery.ediam_le_two_mul_chebyshevERadius`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius_le_ediam`, `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_lt_top_of_isBounded`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius_lt_top_of_isBounded`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius_lt_top_of_nonempty_of_isBounded`, `NumericalAnalysis.OptimalRecovery.ofReal_chebyshevRadius`, `NumericalAnalysis.OptimalRecovery.diam_le_two_mul_chebyshevRadius`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_le_diam`, `NumericalAnalysis.OptimalRecovery.dist_le_chebyshevRadius_of_isChebyshevCenter`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_iff_real`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_le_of_forall_dist_le`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_pos_of_nontrivial`.
- **Normed-space invariance, homogeneity, and closed balls**: `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_image_add_left`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius_image_add_left`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_image_add_left`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_image_add_left`, `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_image_smul`, `NumericalAnalysis.OptimalRecovery.chebyshevERadius_image_smul`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_image_smul`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_image_smul`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_closedBall`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_closedBall`.
- **Exact one-dimensional (`ℝ`) midpoint theorems**: `NumericalAnalysis.OptimalRecovery.chebyshevRadius_real_eq`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_real_eq_half_diam`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_midpoint_real`, `NumericalAnalysis.OptimalRecovery.eq_midpoint_of_isChebyshevCenter_real`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_real_iff`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_Icc`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_midpoint_Icc`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_uIcc`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_midpoint_uIcc`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_segment`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_convexHull_pair`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_midpoint_convexHull_pair`.
- **Compact and finite existence and boundary attainment**: `NumericalAnalysis.OptimalRecovery.lipschitzWith_toReal_chebyshevEccentricity`, `NumericalAnalysis.OptimalRecovery.exists_isChebyshevCenter_of_isCompact`, `NumericalAnalysis.OptimalRecovery.exists_dist_eq_chebyshevRadius_of_isCompact`, `NumericalAnalysis.OptimalRecovery.exists_isChebyshevCenter_finset`, `NumericalAnalysis.OptimalRecovery.exists_mem_finset_dist_eq_chebyshevRadius`.
- **Hilbert-space uniqueness, convex membership, and concrete witnesses**: `NumericalAnalysis.OptimalRecovery.IsChebyshevCenter.eq_of_isBounded`, `NumericalAnalysis.OptimalRecovery.IsChebyshevCenter.mem_of_isClosed_convex`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius_Ioo_zero_two`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_Ioo_zero_two`, `NumericalAnalysis.OptimalRecovery.chebyshevCenter_pair_neg_one_one`, `NumericalAnalysis.OptimalRecovery.chebyshevCenter_euclideanFin2_rightTriangle`.

**Sources**: Rudin 1991, *Functional Analysis*; [Amir 1978](https://doi.org/10.2140/pjm.1978.77.1), *Chebyshev centers and uniform convexity*; [Micchelli & Rivlin 1977](https://doi.org/10.1007/978-1-4684-2388-4_1), *A Survey of Optimal Recovery*


### Chebyshev Centers, Chebyshev Radii, and Optimal Recovery in Hilbert Spaces

`PaperLib.NumericalAnalysis.OptimalRecovery.ChebyshevRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/ChebyshevRecovery.lean) · 61 public theorems · 11 definitions · 1,037 lines

Flags: 5 formalization caveats

Pointwise Chebyshev radii, Chebyshev radii, and unique Chebyshev centers of nonempty bounded subsets of real Hilbert spaces (without finite-dimensionality restrictions), together with the worst-case and mean-square optimal recovery framework over orthogonal observation subspaces, observation slices, Chebyshev recovery maps, and null-space diameter benchmarks.

**Main declarations**

- `InnerProductSpace.chebyshevPointRadius`, `InnerProductSpace.chebyshevRadius`, `InnerProductSpace.existsUnique_chebyshevCenter`, `InnerProductSpace.chebyshevCenter`, `InnerProductSpace.lipschitzWith_one_chebyshevPointRadius`, `InnerProductSpace.chebyshevPointRadius_midpoint_sq_add_quarter_norm_sub_sq_le`, `InnerProductSpace.half_diam_le_chebyshevRadius`, `InnerProductSpace.chebyshevRadius_le_diam`, `InnerProductSpace.chebyshevCenter_eq_of_symmetric`, `InnerProductSpace.chebyshevCenter_closedBall`, `InnerProductSpace.chebyshevRadius_closedBall`.
- `OptimalRecovery.worstCaseError`, `OptimalRecovery.meanSquareError`, `OptimalRecovery.meanSquareError_le_worstCaseError_sq`, `OptimalRecovery.optimalWorstCaseError`, `OptimalRecovery.bddAbove_worstCaseError_of_isBounded_image`, `OptimalRecovery.bddAbove_worstCaseError_of_continuousLinearMap`.
- `OptimalRecovery.observationSlice`, `OptimalRecovery.mem_observationSlice_iff`, `OptimalRecovery.chebyshevRecovery`, `OptimalRecovery.worstCaseError_chebyshevRecovery_observationSlice_eq`, `OptimalRecovery.optimalWorstCaseError_observationSlice_eq`, `OptimalRecovery.worstCaseError_chebyshevRecovery_eq_optimalWorstCaseError`, `OptimalRecovery.optimalWorstCaseError_eq_sSup_chebyshevRadius`.
- `OptimalRecovery.nullDiameter`, `OptimalRecovery.nullDiameter_eq_sSup_orthogonal_sub`, `OptimalRecovery.half_nullDiameter_le_optimalWorstCaseError`, `OptimalRecovery.optimalWorstCaseError_le_nullDiameter`, `OptimalRecovery.injOn_starProjection_iff_nullDiameter_eq_zero`.
- `OptimalRecovery.twoPointSlice`, `OptimalRecovery.horizontalLine`, `OptimalRecovery.chebyshevCenter_twoPointSlice_notMem`, `OptimalRecovery.twoPointSlice_benchmark`.

**Sources**: Rudin 1991, *Functional Analysis*; [Micchelli & Rivlin 1977](https://doi.org/10.1007/978-1-4684-2388-4_1), *A Survey of Optimal Recovery*; [Binev, Cohen, Dahmen et al. 2017](https://doi.org/10.1137/15m1025384), *Data Assimilation in Reduced Modeling*


### Real Chebyshev Eccentricity Bridges, `RCLike` Uniqueness, and Symmetric Witnesses

`PaperLib.NumericalAnalysis.OptimalRecovery.ChebyshevSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/ChebyshevSymmetric.lean) · 10 public theorems · 0 definitions · 261 lines

Complementary optimal-recovery API on the canonical Chebyshev-center carriers (`NumericalAnalysis.OptimalRecovery.chebyshevEccentricity`, `NumericalAnalysis.OptimalRecovery.chebyshevRadius`, `NumericalAnalysis.OptimalRecovery.IsChebyshevCenter`):

- **Real eccentricity and `sSup` bridges**: `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_toReal_eq_sSup_dist`, `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_toReal_eq_sSup_norm_sub`, `NumericalAnalysis.OptimalRecovery.dist_le_chebyshevEccentricity_toReal`, `NumericalAnalysis.OptimalRecovery.chebyshevEccentricity_toReal_le_iff`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_iff_forall_toReal_le`.
- **Complex and real (`RCLike 𝕜`) inner-product uniqueness**: `NumericalAnalysis.OptimalRecovery.IsChebyshevCenter.eq_of_isBounded_of_rclike`.
- **Symmetric-witness Chebyshev center criteria**: `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_of_exists_symmetric_witness_of_rclike`, `NumericalAnalysis.OptimalRecovery.isChebyshevCenter_of_exists_symmetric_witness`.
- **Concrete witnesses and sharpness**: `NumericalAnalysis.OptimalRecovery.chebyshevCenter_complexFin2_symmetric`, `NumericalAnalysis.OptimalRecovery.chebyshevCenter_piFin2_supNorm_nonunique`.

**Public declarations** (extracted from source; the module docstring lists none)

`chebyshevEccentricity_toReal_eq_sSup_dist`, `dist_le_chebyshevEccentricity_toReal`, `chebyshevEccentricity_toReal_le_iff`, `isChebyshevCenter_iff_forall_toReal_le`, `chebyshevEccentricity_toReal_eq_sSup_norm_sub`, `IsChebyshevCenter.eq_of_isBounded_of_rclike`, `isChebyshevCenter_of_exists_symmetric_witness_of_rclike`, `isChebyshevCenter_of_exists_symmetric_witness`, `chebyshevCenter_complexFin2_symmetric`, `chebyshevCenter_piFin2_supNorm_nonunique`

**Sources**: Rudin 1991, *Functional Analysis*; [Micchelli & Rivlin 1977](https://doi.org/10.1007/978-1-4684-2388-4_1), *A Survey of Optimal Recovery*; [Donoho 1994](https://doi.org/10.1214/aos/1176325367), *Statistical Estimation and Optimal Recovery*


### Collective and Worst-Case Orthogonal Matching Pursuit for Subspaces

`PaperLib.NumericalAnalysis.OptimalRecovery.CollectiveOMP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/CollectiveOMP.lean) · 31 public theorems · 5 definitions · 1,356 lines

Convergence rates, perturbation stability, unconditional convergence, warm-started finite-step threshold attainment, and concrete witnesses for weak Collective OMP and weak Worst-Case OMP in arbitrary real Hilbert spaces (without finite-dimensionality on `V`).

**Main declarations**

- `OptimalRecovery.IsCollectiveOMPSeqFrom`, `OptimalRecovery.isCollectiveOMPSeqFrom_def`, `OptimalRecovery.IsCollectiveOMPSeq`, `OptimalRecovery.isCollectiveOMPSeq_def`, `OptimalRecovery.exists_isCollectiveOMPSeqFrom`, `OptimalRecovery.exists_isCollectiveOMPSeq`, `OptimalRecovery.exists_isCollectiveOMPSeqFrom_of_isCompact`, `OptimalRecovery.exists_isCollectiveOMPSeq_of_isCompact`, `OptimalRecovery.ompResidual_collectiveOMPFrom_step_le`, `OptimalRecovery.ompResidual_collectiveOMPFrom_le`, `OptimalRecovery.ompResidual_collectiveOMP_le`, `OptimalRecovery.ompResidual_collectiveOMPFrom_perturbation_le`, `OptimalRecovery.ompResidual_collectiveOMP_perturbation_le`, `OptimalRecovery.tendsto_ompResidual_collectiveOMPFrom_zero`, `OptimalRecovery.tendsto_ompResidual_collectiveOMP_zero`, `OptimalRecovery.tendsto_infSupCos_collectiveOMP_one`, `OptimalRecovery.exists_ompSubspace_infSupCos_ge`.
- `OptimalRecovery.IsWorstCaseOMPSeqFrom`, `OptimalRecovery.isWorstCaseOMPSeqFrom_def`, `OptimalRecovery.IsWorstCaseOMPSeq`, `OptimalRecovery.isWorstCaseOMPSeq_def`, `OptimalRecovery.exists_isWorstCaseOMPSeqFrom`, `OptimalRecovery.exists_isWorstCaseOMPSeq`, `OptimalRecovery.exists_isWorstCaseOMPSeqFrom_of_isCompact`, `OptimalRecovery.exists_isWorstCaseOMPSeq_of_isCompact`, `OptimalRecovery.ompResidual_worstCaseOMPFrom_le`, `OptimalRecovery.ompResidual_worstCaseOMP_le`, `OptimalRecovery.ompResidual_worstCaseOMPFrom_perturbation_le`, `OptimalRecovery.ompResidual_worstCaseOMP_perturbation_le`, `OptimalRecovery.tendsto_ompResidual_worstCaseOMPFrom_zero`, `OptimalRecovery.tendsto_ompResidual_worstCaseOMP_zero`, `OptimalRecovery.tendsto_infSupCos_worstCaseOMP_one`, `OptimalRecovery.collectiveOMP_finTwo_witness`.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Tropp, Gilbert & Strauss 2005](https://doi.org/10.1016/j.sigpro.2005.05.030), *Algorithms for simultaneous sparse approximation. Part I: Greedy pursuit*; [Binev, Cohen, Mula & Nichols 2018](https://doi.org/10.1137/17m1157635), *Greedy Algorithms for Optimal Measurements Selection in State Estimation Using Reduced Models*; [Tropp 2004](https://doi.org/10.1109/tit.2004.834793), *Greed is Good: Algorithmic Results for Sparse Approximation*


### Dictionary $\ell^1$ Geometry and Orthogonal Matching Pursuit for Subspaces

`PaperLib.NumericalAnalysis.OptimalRecovery.DictionaryGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/DictionaryGeometry.lean) · 45 public theorems · 8 definitions · 1,142 lines

Flags: 1 formalization caveat

Reusable Hilbert-space infrastructure for complete unit-norm dictionaries, minimal sensor counts, collective $\ell^1(\mathcal{D})$ norms, Hilbert–Schmidt projection residuals, and weak Collective and Worst-Case Orthogonal Matching Pursuit (OMP), without finite-dimensionality on `V`.

**Main declarations**

- `OptimalRecovery.IsUnitCompleteDict`, `OptimalRecovery.isUnitCompleteDict_def`, `OptimalRecovery.isUnitCompleteDict_iff`, `OptimalRecovery.isUnitCompleteDict_iff_forall_inner_eq_zero`, `OptimalRecovery.minSensorCount`, `OptimalRecovery.minSensorCount_def`, `OptimalRecovery.exists_fin_infSupCos_ge_of_isUnitCompleteDict`, `OptimalRecovery.exists_pos_minSensorCount_eq_finrank`, `OptimalRecovery.minSensorCount_le_finrank_top`, `OptimalRecovery.exists_isUnitCompleteDict_minSensorCount_gt`.
- `OptimalRecovery.dictL1Norm`, `OptimalRecovery.dictL1Norm_def`, `OptimalRecovery.dictL1Norm_zero`, `OptimalRecovery.dictL1Norm_lt_top_of_mem_span`, `OptimalRecovery.dictL1Norm_orthogonal_comp`, `OptimalRecovery.subspaceDictNorm`, `OptimalRecovery.subspaceDictNorm_def`, `OptimalRecovery.dictL1Norm_orthonormalBasis_eq`, `OptimalRecovery.sqrt_sum_norm_sq_le_dictL1Norm`, `OptimalRecovery.sqrt_finrank_le_subspaceDictNorm`.
- `OptimalRecovery.ompSpan`, `OptimalRecovery.ompSubspace`, `OptimalRecovery.ompSubspace_def`, `OptimalRecovery.ompResidual`, `OptimalRecovery.ompResidual_def`, `OptimalRecovery.ompResidual_orthonormalBasis_eq`, `OptimalRecovery.subspaceAngleSin_le_sqrt_ompResidual`, `OptimalRecovery.ompResidual_le_mul_subspaceAngleSin_sq`, `OptimalRecovery.ompResidual_le_iff_infSupCos`, `OptimalRecovery.exists_norm_eq_one_norm_sub_starProjection_eq_subspaceAngleSin`, `OptimalRecovery.sum_inner_sub_starProjection_sq`.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Binev, Cohen, Mula & Nichols 2018](https://doi.org/10.1137/17m1157635), *Greedy Algorithms for Optimal Measurements Selection in State Estimation Using Reduced Models*; [DeVore, Petrova & Wojtaszczyk 2013](https://doi.org/10.1007/s00365-013-9186-2), *Greedy Algorithms for Reduced Bases in Banach Spaces*


### Weak Greedy Reduced-Basis Approximation and Kolmogorov $n$-Width Rates

`PaperLib.NumericalAnalysis.OptimalRecovery.GreedyWidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/GreedyWidth.lean) · 29 public theorems · 4 definitions · 1,026 lines

This module develops Hadamard's determinant inequality for real square matrices, weak greedy reduced-basis sequences in normed and inner product spaces, the DeVore–Petrova–Wojtaszczyk (2013) Hilbert-space Gram–Schmidt volume bound and dyadic recurrence inequalities, polynomial, exponential, and stretched-exponential Kolmogorov $n$-width rate preservation theorems, and an explicit infinite-dimensional witness in $\ell^2(\mathbb{N}, \mathbb{R})$.

**Main declarations**

- `Matrix.det_sq_le_prod_col_norm_sq`: Hadamard's determinant inequality $(\det B)^2 \le \prod_j \sum_i B_{ij}^2$ for $B \in M_{m \times m}(\mathbb{R})$.
- `OptimalRecovery.greedySpan`, `OptimalRecovery.greedySpan_def`, `OptimalRecovery.greedySpan_zero`, `OptimalRecovery.greedySpan_succ`, `OptimalRecovery.greedySpan_mono`, `OptimalRecovery.mem_greedySpan_of_lt`, `OptimalRecovery.instFiniteDimensionalGreedySpan`, `OptimalRecovery.finrank_greedySpan_le`, `OptimalRecovery.rank_greedySpan_le`, `OptimalRecovery.instHasOrthogonalProjectionGreedySpan`: finite-dimensional spans of greedy prefixes and their orthogonal projections.
- `OptimalRecovery.IsWeakGreedySeq`, `OptimalRecovery.isWeakGreedySeq_def`, `OptimalRecovery.isWeakGreedySeq_iff`, `OptimalRecovery.IsWeakGreedySeq.mem`, `OptimalRecovery.IsWeakGreedySeq.mul_worstApproxError_le_infDist`, `OptimalRecovery.exists_isWeakGreedySeq_of_isCompact`, `OptimalRecovery.exists_isWeakGreedySeq_of_isBounded`: $\gamma$-weak greedy sequences and existence on nonempty compact ($\gamma = 1$) and bounded ($\gamma < 1$) subsets.
- `OptimalRecovery.dpw_hilbert_volume_bound`, `OptimalRecovery.worstApproxError_greedySpan_two_mul_sq_le`, `OptimalRecovery.worstApproxError_greedySpan_four_mul_sq_le`: DeVore–Petrova–Wojtaszczyk (2013) Hilbert volume bound and dyadic recurrence inequalities.
- `OptimalRecovery.worstApproxError_le_rpow_of_kolmogorovWidth_le`, `OptimalRecovery.worstApproxError_le_exp_of_kolmogorovWidth_le`, `OptimalRecovery.worstApproxError_le_stretchedExp_of_kolmogorovWidth_le`: polynomial, exponential, and stretched-exponential Kolmogorov $n$-width rate preservation for weak greedy algorithms.
- `OptimalRecovery.expSpikeSeq`, `OptimalRecovery.expSpikeSet`, `OptimalRecovery.not_finiteDimensional_lp_nat_two`, `OptimalRecovery.isBounded_expSpikeSet`, `OptimalRecovery.isWeakGreedySeq_expSpikeSeq`, `OptimalRecovery.worstApproxError_expSpikeSet_greedySpan`, `OptimalRecovery.kolmogorovWidth_expSpikeSet_le`, `OptimalRecovery.kolmogorovWidth_expSpikeSet_pos`: non-degenerate infinite-dimensional witness in $\ell^2(\mathbb{N}, \mathbb{R})$.

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [DeVore, Petrova & Wojtaszczyk 2013](https://doi.org/10.1007/s00365-013-9186-2), *Greedy Algorithms for Reduced Bases in Banach Spaces*; [Binev, Cohen, Dahmen et al. 2017](https://doi.org/10.1137/15m1025384), *Data Assimilation in Reduced Modeling*


### Information Radius, Golomb–Weinberger Duality, and Optimal Recovery

`PaperLib.NumericalAnalysis.OptimalRecovery.InformationRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/InformationRadius.lean) · 83 public theorems · 18 definitions · 1,193 lines

Flags: 1 formalization caveat

This module develops the Golomb–Weinberger and Micchelli–Rivlin theory of optimal recovery on general sets, real vector spaces, seminormed spaces, and the concrete Banach space `C(Set.Icc a b, ℝ)`:

1. **Admissible sets and restriction sublevel sets**: `IsAdmissibleSet`, equivalence with convexity + symmetry + positive ray absorption (`isAdmissibleSet_iff_convex_symmetric`), and unit-sublevel sets `sublevelSet R` generated by linear restriction operators.
2. **Worst-case error, intrinsic error, fibers, and information radius**: `recoveryError`, `intrinsicRecoveryError`, `IsOptimalRecovery`, `infoFiber`, `targetValueSet`, `infoEDiam`, `infoERadius`, and real projections `realRecoveryError`, `realIntrinsicRecoveryError`, `infoDiam`, `infoRadius`.
3. **Intrinsic Error–Information Radius Duality**: exact duality `intrinsicRecoveryError S I W = infoERadius S I W`, two-sided diameter bounds, Chebyshev-center optimality (`isOptimalRecovery_of_forall_isChebyshevCenter`), and the unconditional fiberwise midpoint optimal recovery operator `midpointRecovery` for real-valued targets.
4. **Micchelli–Rivlin Kernel-Radius Theorem**: for linear `I : V →ₗ[ℝ] Y`, `S : V →ₗ[ℝ] Z`, and nonempty convex symmetric `W`, exact reduction of `infoEDiam` (and `infoERadius` when `Z = ℝ`) to constrained norm maximization over `W ∩ LinearMap.ker I`.
5. **Concrete Banach-space realizations on `C(Set.Icc a b, ℝ)`**: continuous cell-average operator `cellAverageCLM`, quadratic $L^2$-entropy admissible sets `l2EntropySublevel`, and exact finite strictly positive information radius `L * (b - a) / 2` for right-endpoint evaluation on `lipschitzClass a b L` attained by the zero-mean ramp `lipschitzRamp`.

**Main declarations**

- `NumericalAnalysis.OptimalRecovery.IsAdmissibleSet`, `NumericalAnalysis.OptimalRecovery.isAdmissibleSet_iff`, `NumericalAnalysis.OptimalRecovery.absorbent_of_balanced_of_forall_pos_smul_mem`, `NumericalAnalysis.OptimalRecovery.isAdmissibleSet_iff_convex_symmetric`, `NumericalAnalysis.OptimalRecovery.sublevelSet`, `NumericalAnalysis.OptimalRecovery.isAdmissibleSet_sublevelSet`, `NumericalAnalysis.OptimalRecovery.recoveryError`, `NumericalAnalysis.OptimalRecovery.realRecoveryError`, `NumericalAnalysis.OptimalRecovery.intrinsicRecoveryError`, `NumericalAnalysis.OptimalRecovery.realIntrinsicRecoveryError`, `NumericalAnalysis.OptimalRecovery.IsOptimalRecovery`, `NumericalAnalysis.OptimalRecovery.infoFiber`, `NumericalAnalysis.OptimalRecovery.targetValueSet`, `NumericalAnalysis.OptimalRecovery.infoEDiam`, `NumericalAnalysis.OptimalRecovery.infoERadius`, `NumericalAnalysis.OptimalRecovery.infoDiam`, `NumericalAnalysis.OptimalRecovery.infoRadius`, `NumericalAnalysis.OptimalRecovery.recoveryError_eq_iSup_chebyshevEccentricity`, `NumericalAnalysis.OptimalRecovery.intrinsicRecoveryError_eq_infoERadius`, `NumericalAnalysis.OptimalRecovery.isOptimalRecovery_of_forall_isChebyshevCenter`, `NumericalAnalysis.OptimalRecovery.midpointRecovery`, `NumericalAnalysis.OptimalRecovery.isOptimalRecovery_midpointRecovery`, `NumericalAnalysis.OptimalRecovery.infoEDiam_eq_two_mul_iSup_ker`, `NumericalAnalysis.OptimalRecovery.infoERadius_real_eq_iSup_ker`, `NumericalAnalysis.OptimalRecovery.infoRadius_real_eq_sSup_ker`, `NumericalAnalysis.OptimalRecovery.cellAverageCLM`, `NumericalAnalysis.OptimalRecovery.l2EntropySublevel`, `NumericalAnalysis.OptimalRecovery.isAdmissibleSet_l2EntropySublevel`, `NumericalAnalysis.OptimalRecovery.lipschitzClass`, `NumericalAnalysis.OptimalRecovery.lipschitzRamp`, `NumericalAnalysis.OptimalRecovery.infoRadius_eval_right_cellAverageCLM_lipschitzClass`.

**Sources**: Rudin 1991, *Functional Analysis*; [Micchelli & Rivlin 1977](https://doi.org/10.1007/978-1-4684-2388-4_1), *A Survey of Optimal Recovery*; [Donoho 1994](https://doi.org/10.1214/aos/1176325367), *Statistical Estimation and Optimal Recovery*


### Parametrized-Background Data-Weak Recovery, Cylinder Optimality, and Optimal Affine Recovery

`PaperLib.NumericalAnalysis.OptimalRecovery.PBDW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/PBDW.lean) · 7 public theorems · 5 definitions · 1,297 lines

Basis-free linear and affine Parametrized-Background Data-Weak (PBDW) recovery operators in arbitrary real inner product and Hilbert spaces (without any finite-dimensionality assumption on the ambient space `V`), cylinder Chebyshev-center and minimax optimality, the observation-lifting characterization of affine PBDW maps, and unconditional existence of optimal affine recovery maps over bounded model classes:

1. **Basis-free linear PBDW (`OptimalRecovery.pbdwReducedState`, `OptimalRecovery.linearPBDW`)**: the reduced-space least-squares estimator $v_{U, W}^*(w) = N_{U, W}^{-1} P_{U \mid W} w$ and linear PBDW operator $A_{U, W}(w) = w + v_{U, W}^*(w) - P_W v_{U, W}^*(w)$, with bridge to `Submodule.pbdwState`, observation consistency $P_W(A_{U, W}(w)) = w$, unique slice-distance variational characterization over $w + W^\perp$, exact reproduction and range identification on $U \sqcup (U^\perp \sqcap W)$, operator-norm bound and equality $\|A_{U, W}\| = \mu(U, W)$, and sharp BCDDPW reconstruction error bounds.
2. **Approximation cylinders and minimax optimality (`OptimalRecovery.cylinderSet`)**: boundedness and central symmetry of every cylinder slice $\mathcal{K}_w(U, \varepsilon)$ around $A_{U, W}(w)$, identification $\mathrm{cen}(\mathcal{K}_w(U, \varepsilon)) = A_{U, W}(w)$, and global minimax optimality $E_{\mathrm{wc}}(A_{U, W}, \mathcal{K}(U, \varepsilon)) = E_{\mathrm{wc}}^*(\mathcal{K}(U, \varepsilon), W)$ (equal to $\mu(U, W)\varepsilon$ when $W \neq \top$).
3. **Affine PBDW, observation-lifting bijection, and optimal affine recovery (`OptimalRecovery.affinePBDW`, `OptimalRecovery.optimalAffineError`)**: affine PBDW maps $A_{\bar{u}, U, W}$, unique slice-distance minimization to $\bar{u} + U$, equivalence between observation-consistent affine maps on finite-dimensional $W$ and affine PBDW maps with $\dim U \le \dim W$, comparison with `OptimalRecovery.optimalWorstCaseError` and `Metric.kolmogorovWidth`, and unconditional existence of an observation-consistent optimal affine recovery map via weak compactness in a Hilbert parameter space.

**Main declarations**

- `OptimalRecovery.pbdwReducedState`, `OptimalRecovery.linearPBDW`, `OptimalRecovery.linearPBDW_bot`, `OptimalRecovery.coe_pbdwReducedState_eq_pbdwPredictor`, `OptimalRecovery.linearPBDW_eq_pbdwState`, `OptimalRecovery.starProjection_linearPBDW_apply`, `OptimalRecovery.orthogonalProjectionOnto_linearPBDW_apply`, `OptimalRecovery.mem_vadd_orthogonal_and_forall_infDist_le_iff_eq_linearPBDW`, `OptimalRecovery.linearPBDW_orthogonalProjectionOnto_of_mem_sup`, `OptimalRecovery.range_linearPBDW`, `OptimalRecovery.norm_linearPBDW_le`, `OptimalRecovery.norm_linearPBDW_eq`, `OptimalRecovery.norm_sub_linearPBDW_orthogonalProjectionOnto_le_infDist_sup`, `OptimalRecovery.norm_sub_linearPBDW_orthogonalProjectionOnto_le_infDist`.
- `OptimalRecovery.cylinderSet`, `OptimalRecovery.observationSlice_cylinderSet_nonempty_iff`, `OptimalRecovery.isBounded_observationSlice_cylinderSet`, `OptimalRecovery.two_smul_linearPBDW_sub_mem_observationSlice_cylinderSet`, `OptimalRecovery.chebyshevCenter_observationSlice_cylinderSet`, `OptimalRecovery.worstCaseError_linearPBDW_cylinderSet_eq`, `OptimalRecovery.worstCaseError_linearPBDW_cylinderSet_eq_invInfSup_mul`.
- `OptimalRecovery.affinePBDW`, `OptimalRecovery.orthogonalProjectionOnto_affinePBDW_apply`, `OptimalRecovery.mem_vadd_orthogonal_and_forall_infDist_vadd_le_iff_eq_affinePBDW`, `OptimalRecovery.norm_sub_affinePBDW_orthogonalProjectionOnto_le_infDist_sup`, `OptimalRecovery.norm_sub_affinePBDW_orthogonalProjectionOnto_le_infDist`, `OptimalRecovery.forall_orthogonalProjectionOnto_eq_iff_exists_affineMap_orthogonal`, `OptimalRecovery.forall_orthogonalProjectionOnto_eq_iff_exists_affinePBDW`.
- `OptimalRecovery.optimalAffineError`, `OptimalRecovery.bddAbove_worstCaseError_of_affineMap`, `OptimalRecovery.optimalWorstCaseError_le_optimalAffineError`, `OptimalRecovery.kolmogorovWidth_le_worstCaseError_affineMap`, `OptimalRecovery.kolmogorovWidth_le_optimalAffineError`, `OptimalRecovery.exists_optimalAffineRecovery`.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Binev, Cohen, Dahmen et al. 2017](https://doi.org/10.1137/15m1025384), *Data Assimilation in Reduced Modeling*


### Subspace Inf–Sup Angles, Restricted Orthogonal Projections, and Gram–Rayleigh Identities

`PaperLib.NumericalAnalysis.OptimalRecovery.SubspaceAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/OptimalRecovery/SubspaceAngle.lean) · 66 public theorems · 7 definitions · 962 lines

Flags: 3 formalization caveats

Reusable numerical analysis and functional analysis infrastructure for subspace angles, inf–sup observability constants, restricted orthogonal projections, normal projection operators, and cross-Gram / Rayleigh-quotient algebraic representations in arbitrary real inner product spaces (without any finite-dimensionality assumption on the ambient space `V`):

1. **Subspace inf–sup cosine (`Submodule.infSupCos`)**: $\beta(U, W)$ equal to $1$ on `⊥` and $\inf_{u \in U \setminus \{0\}} \|P_W u\| / \|u\|$ on nontrivial $U$, with coercivity $\beta(U, W) \|u\| \le \|P_W u\|$, greatest-lower-bound characterization, inner-product variational formulas, monotonicity in $W$, antitonicity in $U$, finite-dimensional unit-sphere attainment, positivity criterion $0 < \beta(U, W) \iff U \sqcap W^{\perp} = \perp$, and dimension inequality $\dim U \le \dim W$.
2. **Inverse inf–sup constant (`Submodule.invInfSup`) and complementary sine (`Submodule.subspaceAngleSin`)**: $\mu(U, W) = \beta(U, W)^{-1}$ and $\sin \theta(U, W) = \sup_{\|u\| = 1, u \in U} \|u - P_W u\|$, with reconstruction bound $\|u - P_W u\| \le \sin \theta(U, W) \|u\|$, operator-norm identification $\|(I - P_W)|_U\|$, bridge to `Submodule.directedProjectionGap`, and exact Pythagorean identities $\beta(U, W)^2 + \sin^2 \theta(U, W) = 1$, $\sin \theta(U, W) = \sqrt{1 - \beta(U, W)^2}$, and $\beta(U, W) = \sqrt{1 - \sin^2 \theta(U, W)}$.
3. **Restricted orthogonal projections and normal operator**: `Submodule.restrictProj` ($P_{X \mid Y} : Y \to X$), unique Galerkin orthogonality characterization, Hilbert-adjoint duality $(P_{W \mid U})^* = P_{U \mid W}$, `Submodule.normalProjOp` ($P_{U \mid W} \circ P_{W \mid U} : U \to U$) with quadratic form $\|P_W u\|^2$, symmetry, injectivity equivalence, and finite-dimensional `ContinuousLinearEquiv` `Submodule.normalProjEquiv`.
4. **Cross-Gram matrices and Rayleigh quotient identity**: `Submodule.crossGramMatrix`, positive definiteness and invertibility under linear independence, coordinate representation of `Submodule.restrictProj` in finite bases, matrix factorization $M(v, W) = G(w, v)^{\mathsf{T}} G(w, w)^{-1} G(w, v)$ of `Submodule.projectedGramMatrix`, the sharp Rayleigh-quotient identity $\inf_{c \neq 0} (c^{\mathsf{T}} M c) / (c^{\mathsf{T}} G c) = \beta(U, W)^2$, and a concrete $(3/5, 4/5)$ witness on `EuclideanSpace ℝ (Fin 2)` separating $\beta(U, W) = 3/5$ from $\beta(U, W)^2 = 9/25$.

**Main declarations**

- `Submodule.infSupCos`, `Submodule.infSupCos_def`, `Submodule.infSupCos_of_ne_bot`, `Submodule.infSupCos_eq_subspaceInfSup`, `Submodule.infSupCos_bot`, `Submodule.infSupCos_bot_right`, `Submodule.infSupCos_nonneg`, `Submodule.infSupCos_le_one`, `Submodule.infSupCos_self`, `Submodule.infSupCos_mul_norm_le_norm_starProjection`, `Submodule.le_infSupCos_iff`, `Submodule.sSup_inner_div_norm_eq_norm_starProjection`, `Submodule.infSupCos_eq_sInf_sSup_inner`, `Submodule.infSupCos_mono_right`, `Submodule.infSupCos_anti_left`.
- `Submodule.exists_norm_eq_one_norm_starProjection_eq_infSupCos`, `Submodule.infSupCos_pos_iff_inf_orthogonal_eq_bot`, `Submodule.infSupCos_eq_zero_iff_inf_orthogonal_ne_bot`, `Submodule.finrank_le_of_inf_orthogonal_eq_bot`.
- `Submodule.invInfSup`, `Submodule.invInfSup_def`, `Submodule.invInfSup_bot`, `Submodule.invInfSup_self`, `Submodule.one_le_invInfSup`, `Submodule.norm_le_invInfSup_mul_norm_starProjection_of_pos`, `Submodule.norm_le_invInfSup_mul_norm_starProjection`.
- `Submodule.subspaceAngleSin`, `Submodule.subspaceAngleSin_def`, `Submodule.subspaceAngleSin_bot`, `Submodule.subspaceAngleSin_self`, `Submodule.subspaceAngleSin_nonneg`, `Submodule.subspaceAngleSin_le_one`, `Submodule.norm_sub_starProjection_le_subspaceAngleSin_mul_norm`, `Submodule.subspaceAngleSin_le_iff`, `Submodule.subspaceAngleSin_eq_opNorm`, `Submodule.subspaceAngleSin_eq_directedProjectionGap`, `Submodule.infSupCos_sq_add_subspaceAngleSin_sq`, `Submodule.subspaceAngleSin_eq_sqrt_one_sub_infSupCos_sq`, `Submodule.infSupCos_eq_sqrt_one_sub_subspaceAngleSin_sq`.
- `Submodule.restrictProj`, `Submodule.restrictProj_def`, `Submodule.coe_restrictProj_apply`, `Submodule.eq_restrictProj_iff_forall_inner_eq_zero`, `Submodule.inner_restrictProj_left`, `Submodule.inner_restrictProj_right`, `Submodule.adjoint_restrictProj`.
- `Submodule.normalProjOp`, `Submodule.normalProjOp_def`, `Submodule.coe_normalProjOp_apply`, `Submodule.inner_normalProjOp_self`, `Submodule.inner_normalProjOp_left`, `Submodule.injective_normalProjOp_iff`, `Submodule.normalProjEquiv`, `Submodule.toContinuousLinearMap_normalProjEquiv`, `Submodule.normalProjEquiv_apply`, `Submodule.normalProjOp_normalProjEquiv_symm_apply`, `Submodule.normalProjEquiv_symm_normalProjOp_apply`, `Submodule.normalProjEquiv_symm_apply_eq_iff`.
- `Submodule.crossGramMatrix`, `Submodule.crossGramMatrix_def`, `Submodule.crossGramMatrix_apply`, `Submodule.crossGramMatrix_self_eq_gram`, `Submodule.transpose_crossGramMatrix`, `Submodule.dotProduct_crossGramMatrix_mulVec`, `Submodule.dotProduct_crossGramMatrix_self_mulVec`, `Submodule.posDef_crossGramMatrix_of_linearIndependent`, `Submodule.isUnit_crossGramMatrix_of_linearIndependent`, `Submodule.equivFun_restrictProj_apply`, `Submodule.projectedGramMatrix_eq_crossGramMatrix`, `Submodule.projectedGramMatrix_eq_transpose_crossGramMatrix_mul_inv_mul`, `Submodule.dotProduct_projectedGramMatrix_mulVec`, `Submodule.sInf_rayleigh_projectedGramMatrix_eq_infSupCos_sq`, `Submodule.infSupCos_finTwo_three_fifths_witness`.

**Sources**: [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Björck & Golub 1973](https://doi.org/10.1090/s0025-5718-1973-0348991-3), *Numerical Methods for Computing Angles Between Linear Subspaces*; [Binev, Cohen, Dahmen et al. 2017](https://doi.org/10.1137/15m1025384), *Data Assimilation in Reduced Modeling*


