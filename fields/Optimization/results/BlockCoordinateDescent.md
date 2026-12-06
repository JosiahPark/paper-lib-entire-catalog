# Block Coordinate Descent

Area `PaperLib.Optimization.BlockCoordinateDescent` of DeepMind's PaperLib: 3 modules, 93 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 52 | Sublevel Sets, Properness, Block Lifting, and Block-Slice Attainment |
| `Convergence` | 39 | Cyclic Block Coordinate Descent Convergence and Mordukhovich Limiting Stationarity |
| `Witnesses` | 2 | Finite-Block Witnesses and Powell-Type Sharpness Counterexample for Cyclic BCD |

### Sublevel Sets, Properness, Block Lifting, and Block-Slice Attainment

`PaperLib.Optimization.BlockCoordinateDescent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BlockCoordinateDescent/Basic.lean) · 52 public theorems · 6 definitions · 681 lines

Foundational extended-real optimization infrastructure for cyclic block coordinate descent on products of finite-dimensional real normed spaces:

1. **Sublevel sets, effective domains, properness, and bounded sublevels**: `Optimization.erealSublevelSet`, `Optimization.effectiveDomain`, `Optimization.IsProperEReal`, and `Optimization.HasBoundedSublevels`, together with monotonicity, additive preservation, closedness under lower semicontinuity, and compactness in proper and finite-dimensional normed spaces.
2. **Global Weierstrass attainment and constrained indicators**: `Optimization.exists_isMinOn_of_lowerSemicontinuous_of_hasBoundedSublevels` (via `LowerSemicontinuous.exists_isMinOn_of_isCompact_sublevel`) and constrained attainment via `VariationalAnalysis.charIndicator`.
3. **Block lifting and block-slice attainment**: `Optimization.blockLift` (`LinearMap.single ℝ E i`), its continuous linear lift `Optimization.blockLiftCLM`, the `Function.update` bridge `Optimization.add_blockLift_sub_eq_update`, and unconditional and constrained block-slice attainment (`Optimization.exists_isMinOn_blockSlice`, `Optimization.exists_isMinOn_blockSlice_constrained`).
4. **Sharpness witnesses on `ℝ`**: non-attainment without bounded sublevels (`Real.exp`), non-attainment without lower semicontinuity (step jump at `0`), and a positive coercive witness.

**Main declarations**

- `Optimization.erealSublevelSet`, `Optimization.effectiveDomain`, `Optimization.IsProperEReal`, `Optimization.HasBoundedSublevels`.
- `Optimization.isClosed_erealSublevelSet`, `Optimization.isCompact_erealSublevelSet_of_properSpace`, `Optimization.isCompact_erealSublevelSet`, `Optimization.exists_isMinOn_of_lowerSemicontinuous_of_hasBoundedSublevels`, `Optimization.exists_isMinOn_add_charIndicator_of_isClosed`.
- `Optimization.blockLift`, `Optimization.add_blockLift_sub_eq_update`, `Optimization.blockLiftCLM`, `Optimization.exists_isMinOn_blockSlice`, `Optimization.exists_isMinOn_blockSlice_update`, `Optimization.exists_isMinOn_blockSlice_constrained`, `Optimization.exists_isMinOn_blockSlice_update_constrained`.
- `Optimization.exists_proper_lsc_not_boundedSublevels_not_isMinOn`, `Optimization.exists_proper_boundedSublevels_not_lsc_not_isMinOn`, `Optimization.exists_proper_lsc_boundedSublevels_isMinOn`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*; [Xu & Yin 2013](https://doi.org/10.1137/120887795), *A Block Coordinate Descent Method for Regularized Multiconvex Optimization with Applications to Nonnegative Tensor Factorization and Completion*


### Cyclic Block Coordinate Descent Convergence and Mordukhovich Limiting Stationarity

`PaperLib.Optimization.BlockCoordinateDescent.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BlockCoordinateDescent/Convergence.lean) · 39 public theorems · 5 definitions · 1,386 lines

Global subsequence convergence and Mordukhovich limiting stationarity for cyclic block coordinate descent (`BCD`) on composite objectives $\Phi(z) = f(z) + \sum_{i=0}^m g_i(z_i)$ over closed product constraints $\prod_{i=0}^m X_i$ in finite-dimensional real normed spaces:

1. **Cyclic Gauss–Seidel prefix and predicates**: `Optimization.bcdPrefix`, `Optimization.IsCyclicBCDSeq`, `Optimization.HasUniqueBlockMinimizerAt`, `Optimization.HasUniqueBlockMinimizerOn`, and `Optimization.IsBlockwiseMinOn`.
2. **Cluster-point blockwise optimality**: `Optimization.isBlockwiseMinOn_of_clusterPt_isCyclicBCDSeq_of_uniqueAt` and `Optimization.isBlockwiseMinOn_of_clusterPt_isCyclicBCDSeq` (and their subsequence forms), proving that every accumulation point of a bounded cyclic BCD sequence with unique block minimizers at the limit (in particular, globally on the feasible product) is feasible, finite-valued, and blockwise optimal, together with the two-block (`m = 1`) unconditional variant `Optimization.isBlockwiseMinOn_of_clusterPt_isCyclicBCDSeq_twoBlock`.
3. **Mordukhovich limiting stationarity**: `Optimization.zero_mem_limitingSubdiff_of_isBlockwiseMinOn`, `Optimization.zero_mem_limitingSubdiff_of_clusterPt_isCyclicBCDSeq_of_uniqueAt`, `Optimization.zero_mem_limitingSubdiff_of_clusterPt_isCyclicBCDSeq`, and the smooth normal-cone corollaries `Optimization.neg_partialFDeriv_mem_limitingNormalCone_of_clusterPt` and `Optimization.neg_partialFDeriv_add_fderiv_mem_limitingNormalCone_of_clusterPt` (with their `*_of_uniqueAt` forms).

**Main declarations**

- `Optimization.bcdPrefix`, `Optimization.IsCyclicBCDSeq`, `Optimization.HasUniqueBlockMinimizerAt`, `Optimization.HasUniqueBlockMinimizerOn`, `Optimization.IsBlockwiseMinOn`.
- `Optimization.isBlockwiseMinOn_of_tendsto_subseq_isCyclicBCDSeq_of_uniqueAt`, `Optimization.isBlockwiseMinOn_of_clusterPt_isCyclicBCDSeq_of_uniqueAt`, `Optimization.isBlockwiseMinOn_of_tendsto_subseq_isCyclicBCDSeq`, `Optimization.isBlockwiseMinOn_of_clusterPt_isCyclicBCDSeq`, `Optimization.isBlockwiseMinOn_of_clusterPt_isCyclicBCDSeq_twoBlock`.
- `Optimization.zero_mem_limitingSubdiff_of_isBlockwiseMinOn`, `Optimization.zero_mem_limitingSubdiff_of_tendsto_subseq_isCyclicBCDSeq_of_uniqueAt`, `Optimization.zero_mem_limitingSubdiff_of_clusterPt_isCyclicBCDSeq_of_uniqueAt`, `Optimization.zero_mem_limitingSubdiff_of_clusterPt_isCyclicBCDSeq`, `Optimization.neg_partialFDeriv_mem_frechetNormalCone_of_isBlockwiseMinOn`, `Optimization.neg_partialFDeriv_mem_limitingNormalCone_of_clusterPt_of_uniqueAt`, `Optimization.neg_partialFDeriv_add_fderiv_mem_limitingNormalCone_of_clusterPt_of_uniqueAt`, `Optimization.neg_partialFDeriv_mem_limitingNormalCone_of_clusterPt`, `Optimization.neg_partialFDeriv_add_fderiv_mem_limitingNormalCone_of_clusterPt`.

**Sources**: [Wright 2015](https://doi.org/10.1007/s10107-015-0892-3), *Coordinate descent algorithms*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*; [Xu & Yin 2013](https://doi.org/10.1137/120887795), *A Block Coordinate Descent Method for Regularized Multiconvex Optimization with Applications to Nonnegative Tensor Factorization and Completion*


### Finite-Block Witnesses and Powell-Type Sharpness Counterexample for Cyclic BCD

`PaperLib.Optimization.BlockCoordinateDescent.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BlockCoordinateDescent/Witnesses.lean) · 2 public theorems · 0 definitions · 303 lines

Concrete finite-block witnesses illustrating cyclic Gauss–Seidel block coordinate descent (`BCD`) convergence and sharpness of the unique-block-minimizer hypothesis:

1. `Optimization.exists_fin2_coupled_quadratic_isCyclicBCDSeq_witness`: a non-stationary coupled strictly convex quadratic orbit on `Fin 2 → ℝ` converging to `(0, 0)` with blockwise optimality and Mordukhovich limiting stationarity.
2. `Optimization.exists_fin3_nonunique_isCyclicBCDSeq_not_isBlockwiseMinOn`: a three-block box-constrained (`[-1, 1]³`) Powell-type periodic counterexample demonstrating that unique block minimizers cannot be omitted with three or more blocks.

**Main declarations**

- `Optimization.exists_fin2_coupled_quadratic_isCyclicBCDSeq_witness`.
- `Optimization.exists_fin3_nonunique_isCyclicBCDSeq_not_isBlockwiseMinOn`.

**Sources**: [Wright 2015](https://doi.org/10.1007/s10107-015-0892-3), *Coordinate descent algorithms*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*; [Powell 1973](https://doi.org/10.1007/bf01584660), *On search directions for minimization algorithms*


