# Variational Analysis — ExtendedTangentCone – GlobalSlope

Area `PaperLib.Optimization.VariationalAnalysis` of DeepMind's PaperLib: 265 modules, 8,716 public theorems, 884 definitions. This file is part 2 of 5 (16 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ExtendedTangentCone/Calculus` | 44 | High-Order Extended Tangent Cones: Painlevé–Kuratowski Calculus |
| `ExtendedTangentCone/Defs` | 69 | High-Order Proper and Extended Tangent Cones: Definitions and Basic Structure |
| `ExtendedTangentCone/Horizon` | 25 | Asymptotic Slices, Order Expansion, and Concrete Witnesses |
| `ExtendedTangentCone/Optimality` | 9 | High-Order Necessary Optimality Conditions via Extended Tangent Cones |
| `ExtendedTwiceDiff` | 41 | Extended Twice Differentiability in Variational Analysis |
| `FabianSeparableReduction` | 7 | Fabian Separable Reduction and Horizontal Epigraph Normal Approximation |
| `FenchelYoung` | 72 | The Fenchel–Young Gap, Polarization $\Gamma_0$ Calculus, and Quadratic–Polyhedral Conjugates |
| `FiniteMinSubdiff` | 25 | Clarke Subdifferentials of Finite Minima, Weighted Sums, and Smooth Perturbations |
| `ForwardBackwardEnvelope` | 26 | Forward-Backward Envelope Subdifferential Calculus and Smoothness Decompositions |
| `FrechetChainRule` | 7 | Fréchet Subdifferential Chain Rule Under Calmness |
| `FrechetFuzzyCalculus` | 8 | Fabian's Fuzzy Sum Rule and Fréchet Subgradient Density in Banach Asplund Spaces |
| `FrechetNormalExtension` | 3 | Exact Fréchet Normal Separable Extension in Banach Asplund Spaces |
| `FrechetSmoothSpace` | 24 | Fréchet-Smooth Renormable Spaces, Reflexive Asplund Permanence, and $L^p(\mu)$ Smoothness |
| `GeneralizedHessian` | 30 | Generalized Hessians, Inner-$C^1$ Chain Rules, and Constant-Rank Kernels |
| `GlobalSlope/Basic` | 23 | Global Descending Slope: Basic Calculus, Truncation Monotonicity, and Critical Sets |
| `GlobalSlope/Variational` | 14 | Global-Slope Ekeland Principle, Graphical Density, and Convex Subdifferential Duality |

### High-Order Extended Tangent Cones: Painlevé–Kuratowski Calculus

`PaperLib.Optimization.VariationalAnalysis.ExtendedTangentCone.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ExtendedTangentCone/Calculus.lean) · 44 public theorems · 1 definitions · 1,359 lines

This module develops the structural variational calculus for `properTangentSet`, `extendedTangentCone`, and `extendedTangentSlice` on top of `PaperLib.Optimization.VariationalAnalysis.ExtendedTangentCone.Defs`:

1. **Sequential Painlevé–Kuratowski outer limits (`PaperLib.VariationalAnalysis.seqLimsup`)**: closedness of `seqLimsup` along any countably generated filter, and outer-limit characterizations of `posTangentConeAt`, `properTangentSet`, `extendedTangentCone`, and `extendedTangentSlice` (including the `0`- and `⊤`-slices).
2. **Distance `liminf` characterizations, closedness, and cone structure**: `ENNReal`-valued `Filter.liminf` distance formulas over `𝓝[>] (0 : ℝ)` and `𝓝[>] (0 : ℝ) ×ˢ 𝓝[>] (0 : ℝ)` guarded by `x ∈ closure S`, unconditional closedness of proper tangent sets, slices, and extended tangent cones, and `IsPosCone` structure for `extendedTangentCone`, `extendedTangentSlice k 0`, and `extendedTangentSlice k ⊤`.
3. **Nonemptiness conditions and emptiness propagation**: forward necessity of `IsAdmissibleDirections`, polynomial admissibility implying `0 ∈ properTangentSet` in arbitrary spaces, finite-dimensional non-polynomial existence of nonzero extended tangent directions via sphere compactness, finite-dimensional equivalence with `IsAdmissibleDirections`, and emptiness propagation across higher orders.
4. **Reduction lemmas and slice scaling laws**: collapse along zero directions to `posTangentConeAt`, reduction of `(0, ..., 0, v)` to order `2`, inclusion of trailing-zero extensions into `extendedTangentSlice m 0`, nonemptiness of `T^k_0` yielding `0 ∈ T^k_α` for `0 < α`, and exact `β ^ k` dilation laws for `0 < β`.

**Main declarations**

- `PaperLib.VariationalAnalysis.seqLimsup`, `PaperLib.VariationalAnalysis.seqLimsup_def`, `PaperLib.VariationalAnalysis.mem_seqLimsup_iff`, `PaperLib.VariationalAnalysis.isClosed_seqLimsup`, `PaperLib.VariationalAnalysis.posTangentConeAt_eq_seqLimsup`, `PaperLib.VariationalAnalysis.properTangentSet_eq_seqLimsup`, `PaperLib.VariationalAnalysis.extendedTangentCone_eq_seqLimsup`, `PaperLib.VariationalAnalysis.extendedTangentSlice_eq_seqLimsup`, `PaperLib.VariationalAnalysis.extendedTangentSlice_zero_eq_seqLimsup`, `PaperLib.VariationalAnalysis.extendedTangentSlice_top_eq_seqLimsup`.
- `PaperLib.VariationalAnalysis.mem_posTangentConeAt_iff_liminf`, `PaperLib.VariationalAnalysis.mem_extendedTangentCone_iff_liminf`, `PaperLib.VariationalAnalysis.isClosed_properTangentSet`, `PaperLib.VariationalAnalysis.isClosed_extendedTangentSlice`, `PaperLib.VariationalAnalysis.isClosed_extendedTangentCone`, `PaperLib.VariationalAnalysis.isPosCone_extendedTangentCone`, `PaperLib.VariationalAnalysis.isPosCone_extendedTangentSlice_zero`, `PaperLib.VariationalAnalysis.isPosCone_extendedTangentSlice_top`.
- `PaperLib.VariationalAnalysis.isAdmissibleDirections_of_nonempty_extendedTangentCone`, `PaperLib.VariationalAnalysis.zero_mem_properTangentSet_of_isPolyAdmissibleDirections`, `PaperLib.VariationalAnalysis` `.exists_ne_zero_mem_extendedTangentCone_of_not_isPolyAdmissibleDirections`, `PaperLib.VariationalAnalysis.nonempty_extendedTangentCone_of_mem_properTangentSet`, `PaperLib.VariationalAnalysis.nonempty_extendedTangentCone_iff_isAdmissibleDirections`, `PaperLib.VariationalAnalysis.extendedTangentCone_eq_empty_of_properTangentSet_eq_empty`.
- `PaperLib.VariationalAnalysis.properTangentSet_zero_dirs`, `PaperLib.VariationalAnalysis.extendedTangentCone_zero_dirs`, `PaperLib.VariationalAnalysis.extendedTangentCone_init_zero_snoc`, `PaperLib.VariationalAnalysis.extendedTangentCone_append_zero_subset_slice_zero`, `PaperLib.VariationalAnalysis.zero_mem_extendedTangentSlice_of_nonempty_zero`, `PaperLib.VariationalAnalysis.extendedTangentSlice_smul_dirs`, `PaperLib.VariationalAnalysis.extendedTangentSlice_smul_index`, `PaperLib.VariationalAnalysis.extendedTangentSlice_zero_smul_dirs`, `PaperLib.VariationalAnalysis.extendedTangentSlice_top_smul_dirs`, `PaperLib.VariationalAnalysis.extendedTangentCone_smul_dirs`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Calculus (High-Order Extended Tangent Cones: Painlevé–Kuratowski Calculus). (15 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Calculus (High-Order Extended Tangent Cones: Painlevé–Kuratowski Calculus). (15 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Calculus (High-Order Extended Tangent Cones: Painlevé–Kuratowski Calculus). (14 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*; [Kawasaki 1988](https://doi.org/10.1007/bf01580754), *An envelope-like effect of infinitely many inequality constraints on second-order necessary conditions for minimization problems*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### High-Order Proper and Extended Tangent Cones: Definitions and Basic Structure

`PaperLib.Optimization.VariationalAnalysis.ExtendedTangentCone.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ExtendedTangentCone/Defs.lean) · 69 public theorems · 11 definitions · 1,048 lines

This module defines high-order proper tangent sets, extended tangent cones, and extended tangent slices in real vector and seminormed spaces, together with positive cones, positive conic hulls, admissible and polynomially admissible direction tuples, and horizon direction rays:

1. **Positive cones and positive conic hulls (`PaperLib.VariationalAnalysis.IsPosCone`, `PaperLib.VariationalAnalysis.posConicHull`)**: closedness under strictly positive scaling, lattice and closure stability, and minimal positive-cone characterization of `Set.Ioi (0 : ℝ) • M`.
2. **High-order tangent sets and slices (`PaperLib.VariationalAnalysis.properTangentSet`, `PaperLib.VariationalAnalysis.extendedTangentCone`, `PaperLib.VariationalAnalysis.extendedTangentSlice`)**: sequential definitions of order `k ≥ 1` (empty for `k = 0`) along direction tuples `h : Fin (k - 1) → E`, with `α`-slices indexed by `α : ℝ≥0∞` via `ENNReal.ofReal (τ n / t n)`.
3. **Admissibility and horizon rays (`PaperLib.VariationalAnalysis.IsAdmissibleDirections`, `PaperLib.VariationalAnalysis.IsPolyAdmissibleDirections`, `PaperLib.VariationalAnalysis.HorizonRay`, `PaperLib.VariationalAnalysis.horizonDir`, `PaperLib.VariationalAnalysis.TendstoHorizon`)**: recursive admissibility and equivalence with last-direction proper tangency, polynomial admissibility, and positive-scaling ray equivalence classes on `E \ {0}` with horizon convergence.
4. **Basic structure and slice decomposition**: emptiness at `k = 0` and outside `closure S`, collapse to `posTangentConeAt S x` at `k = 1`, monotonicity, translation invariance, proper-set inclusions, finite-slice scaling `T^k_α = α⁻¹ • T^k_{pr}`, and union decompositions over `α : ℝ≥0∞` and `posConicHull (properTangentSet k S x h) ∪ T^k_0 ∪ T^k_⊤`.

**Main declarations**

- `PaperLib.VariationalAnalysis.IsPosCone`, `PaperLib.VariationalAnalysis.isPosCone_def`, `PaperLib.VariationalAnalysis.isPosCone_iff`, `PaperLib.VariationalAnalysis.posConicHull`, `PaperLib.VariationalAnalysis.posConicHull_def`, `PaperLib.VariationalAnalysis.mem_posConicHull_iff`.
- `PaperLib.VariationalAnalysis.properTangentSet`, `PaperLib.VariationalAnalysis.properTangentSet_def`, `PaperLib.VariationalAnalysis.mem_properTangentSet_iff`, `PaperLib.VariationalAnalysis.extendedTangentCone`, `PaperLib.VariationalAnalysis.extendedTangentCone_def`, `PaperLib.VariationalAnalysis.mem_extendedTangentCone_iff`, `PaperLib.VariationalAnalysis.extendedTangentSlice`, `PaperLib.VariationalAnalysis.extendedTangentSlice_def`, `PaperLib.VariationalAnalysis.mem_extendedTangentSlice_iff`.
- `PaperLib.VariationalAnalysis.IsAdmissibleDirections`, `PaperLib.VariationalAnalysis.isAdmissibleDirections_def`, `PaperLib.VariationalAnalysis.isAdmissibleDirections_iff`, `PaperLib.VariationalAnalysis.isAdmissibleDirections_iff_last`, `PaperLib.VariationalAnalysis.IsPolyAdmissibleDirections`, `PaperLib.VariationalAnalysis.isPolyAdmissibleDirections_def`, `PaperLib.VariationalAnalysis.isPolyAdmissibleDirections_iff`.
- `PaperLib.VariationalAnalysis.HorizonRay`, `PaperLib.VariationalAnalysis.horizonDir`, `PaperLib.VariationalAnalysis.horizonDir_eq_iff`, `PaperLib.VariationalAnalysis.TendstoHorizon`, `PaperLib.VariationalAnalysis.tendstoHorizon_def`, `PaperLib.VariationalAnalysis.tendstoHorizon_iff`, `PaperLib.VariationalAnalysis.tendstoHorizon_horizonDir_iff`.
- `PaperLib.VariationalAnalysis.properTangentSet_one`, `PaperLib.VariationalAnalysis.extendedTangentCone_one`, `PaperLib.VariationalAnalysis.extendedTangentSlice_one`, `PaperLib.VariationalAnalysis.properTangentSet_subset_extendedTangentCone`, `PaperLib.VariationalAnalysis.extendedTangentSlice_subset_extendedTangentCone`, `PaperLib.VariationalAnalysis.extendedTangentSlice_one_eq_properTangentSet`, `PaperLib.VariationalAnalysis.extendedTangentSlice_ofReal_eq_inv_smul`, `PaperLib.VariationalAnalysis.extendedTangentSlice_ofReal_mul_eq`, `PaperLib.VariationalAnalysis.extendedTangentCone_eq_iUnion_slice`, `PaperLib.VariationalAnalysis.extendedTangentCone_eq_posConicHull_union`, `PaperLib.VariationalAnalysis.tendsto_ennreal_ofReal_iff_of_nonneg`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Defs (High-Order Proper and Extended Tangent Cones: Definitions and Basic Structure). (15 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Defs (High-Order Proper and Extended Tangent Cones: Definitions and Basic Structure). (15 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Defs (High-Order Proper and Extended Tangent Cones: Definitions and Basic Structure). (15 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Defs (High-Order Proper and Extended Tangent Cones: Definitions and Basic Structure). (15 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Defs (High-Order Proper and Extended Tangent Cones: Definitions and Basic Structure). (9 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*; [Kawasaki 1988](https://doi.org/10.1007/bf01580754), *An envelope-like effect of infinitely many inequality constraints on second-order necessary conditions for minimization problems*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Asymptotic Slices, Order Expansion, and Concrete Witnesses

`PaperLib.Optimization.VariationalAnalysis.ExtendedTangentCone.Horizon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ExtendedTangentCone/Horizon.lean) · 25 public theorems · 3 definitions · 794 lines

This module develops horizon-ray characterizations of the asymptotic slice `T^k_⊤`, order-expansion embeddings into order `(k - 1) * m + 1`, and concrete sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`:

1. **Horizon ray characterization of `extendedTangentSlice k ⊤`**: forward and converse sequential characterizations of the asymptotic slice via vanishing positive scales `γ n > 0` with `γ n • wseq n → w`, `TendstoHorizon wseq (horizonDir w hw)`, and the normed equivalence `Tendsto (fun n ↦ t n * ‖wseq n‖) atTop (𝓝 0)` for `w ≠ 0`.
2. **Order-expansion embedding (`PaperLib.VariationalAnalysis.dilateDirs`)**: embedding directions `h : Fin (k - 1) → E` into `Fin ((k - 1) * m) → E` by padding `m - 1` zeros before each component, yielding `T^k_α ⊆ T^{(k-1)m+1}_0` (`α ≠ ⊤`) and `T^{(k-1)m+1}_α ⊆ T^k_⊤` (`α ≠ 0`), together with `m = 2` specializations.
3. **Concrete witnesses on `EuclideanSpace ℝ (Fin 2)`**: the semicubic cusp `cuspSet` where `properTangentSet 2 = ∅` while `extendedTangentSlice 2 ⊤ = {w | 0 ≤ w 0}` is nonempty (positive `(1, 0)` and negative `(-1, 0)` witnesses), and the unit parabola `unitParabolaSet` witnessing exact `β ^ k` slice scaling under `h ↦ 2 • h`.

**Main declarations**

- `PaperLib.VariationalAnalysis.exists_tendsto_smul_of_mem_extendedTangentSlice_top`, `PaperLib.VariationalAnalysis.exists_tendstoHorizon_of_mem_extendedTangentSlice_top`, `PaperLib.VariationalAnalysis.mem_extendedTangentSlice_top_of_tendsto_smul`, `PaperLib.VariationalAnalysis.mem_extendedTangentSlice_top_of_tendstoHorizon`, `PaperLib.VariationalAnalysis.mem_extendedTangentSlice_top_iff_exists_tendstoHorizon`.
- `PaperLib.VariationalAnalysis.dilateDirs`, `PaperLib.VariationalAnalysis.dilateDirs_def`, `PaperLib.VariationalAnalysis.dilateDirs_apply`, `PaperLib.VariationalAnalysis.extendedTangentSlice_subset_mul_slice_zero`, `PaperLib.VariationalAnalysis.extendedTangentSlice_mul_subset_top`, `PaperLib.VariationalAnalysis.extendedTangentSlice_subset_two_mul_slice_zero`, `PaperLib.VariationalAnalysis.extendedTangentSlice_two_mul_subset_top`.
- `PaperLib.VariationalAnalysis.cuspSet`, `PaperLib.VariationalAnalysis.cuspSet_def`, `PaperLib.VariationalAnalysis.mem_cuspSet_iff`, `PaperLib.VariationalAnalysis.euclideanSingle_one_mem_posTangentConeAt_cuspSet`, `PaperLib.VariationalAnalysis.properTangentSet_two_cuspSet_empty`, `PaperLib.VariationalAnalysis.mem_extendedTangentSlice_two_top_cuspSet_iff`, `PaperLib.VariationalAnalysis.euclideanSingle_zero_mem_extendedTangentSlice_two_top_cuspSet`, `PaperLib.VariationalAnalysis` `.neg_euclideanSingle_zero_notMem_extendedTangentSlice_two_top_cuspSet`.
- `PaperLib.VariationalAnalysis.unitParabolaSet`, `PaperLib.VariationalAnalysis.unitParabolaSet_def`, `PaperLib.VariationalAnalysis.mem_unitParabolaSet_iff`, `PaperLib.VariationalAnalysis.euclideanSingle_one_mem_properTangentSet_two_unitParabolaSet`, `PaperLib.VariationalAnalysis.four_smul_mem_extendedTangentSlice_two_one_unitParabolaSet`, `PaperLib.VariationalAnalysis` `.euclideanSingle_one_notMem_extendedTangentSlice_two_one_unitParabolaSet`, `PaperLib.VariationalAnalysis` `.euclideanSingle_one_mem_extendedTangentSlice_two_four_unitParabolaSet`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Horizon (Asymptotic Slices, Order Expansion, and Concrete Witnesses). (15 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Horizon (Asymptotic Slices, Order Expansion, and Concrete Witnesses). (10 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*; [Kawasaki 1988](https://doi.org/10.1007/bf01580754), *An envelope-like effect of infinitely many inequality constraints on second-order necessary conditions for minimization problems*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### High-Order Necessary Optimality Conditions via Extended Tangent Cones

`PaperLib.Optimization.VariationalAnalysis.ExtendedTangentCone.Optimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ExtendedTangentCone/Optimality.lean) · 9 public theorems · 0 definitions · 675 lines

This module establishes first-, arbitrary-, and low-order necessary optimality conditions for local minimizers `IsLocalMinOn f S x` on real normed spaces using `posTangentConeAt`, `properTangentSet`, and `extendedTangentSlice` together with `IteratedDifferentiableAt` and `polynomialTaylorCoeff`, alongside private concrete Euclidean witnesses on `cuspSet` and `unitParabolaSet`:

1. **First-order necessary optimality**: for a differentiable objective at `x`, `IsLocalMinOn f S x` forces `0 ≤ fderiv ℝ f x h` for every `h ∈ posTangentConeAt S x`.
2. **Arbitrary-order necessary optimality (`2 ≤ k`)**: assuming `IteratedDifferentiableAt k f x`, `IsLocalMinOn f S x`, and vanishing lower-order curve Taylor coefficients `∀ s ∈ Finset.Icc 1 (k - 1), polynomialTaylorCoeff f x h s = 0`:
- `0 ≤ fderiv ℝ f x w + polynomialTaylorCoeff f x h k` for every `w ∈ properTangentSet k S x h`;
- `0 ≤ fderiv ℝ f x w` for every `w ∈ extendedTangentSlice k ⊤ S x h`;
- `0 ≤ α * fderiv ℝ f x w + polynomialTaylorCoeff f x h k` for `0 < α` and `w ∈ extendedTangentSlice k (ENNReal.ofReal α) S x h`;
- `0 ≤ polynomialTaylorCoeff f x h k` whenever `(extendedTangentSlice k 0 S x h).Nonempty`.
3. **Low-order specializations (`k = 2` and `k = 3`)**: explicit derivative/Hessian/cubic optimality conditions along `properTangentSet` and `extendedTangentSlice ... ⊤`.
4. **Concrete Euclidean witnesses**: private non-vacuity and sharpness checks on `EuclideanSpace ℝ (Fin 2)` via `cuspSet` and `unitParabolaSet`.

**Main declarations**

- `PaperLib.VariationalAnalysis.fderiv_nonneg_of_isLocalMinOn`.
- `PaperLib.VariationalAnalysis.fderiv_add_polynomialTaylorCoeff_nonneg_of_isLocalMinOn`, `PaperLib.VariationalAnalysis.fderiv_nonneg_of_mem_extendedTangentSlice_top_of_isLocalMinOn`, `PaperLib.VariationalAnalysis.mul_fderiv_add_polynomialTaylorCoeff_nonneg_of_isLocalMinOn`, `PaperLib.VariationalAnalysis` `.polynomialTaylorCoeff_nonneg_of_nonempty_extendedTangentSlice_zero_of_isLocalMinOn`.
- `PaperLib.VariationalAnalysis.fderiv_add_half_fderiv2_nonneg_of_isLocalMinOn`, `PaperLib.VariationalAnalysis.fderiv_nonneg_of_mem_extendedTangentSlice_two_top_of_isLocalMinOn`, `PaperLib.VariationalAnalysis.fderiv_add_fderiv2_add_sixth_fderiv3_nonneg_of_isLocalMinOn`, `PaperLib.VariationalAnalysis` `.fderiv_nonneg_of_mem_extendedTangentSlice_three_top_of_isLocalMinOn`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in VariationalAnalysis.ExtendedTangentCone.Optimality (High-Order Necessary Optimality Conditions via Extended Tangent Cones). (9 declarations; Cominetti 1990; Kawasaki 1988; Clarke 1990)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*; [Kawasaki 1988](https://doi.org/10.1007/bf01580754), *An envelope-like effect of infinitely many inequality constraints on second-order necessary conditions for minimization problems*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Extended Twice Differentiability in Variational Analysis

`PaperLib.Optimization.VariationalAnalysis.ExtendedTwiceDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ExtendedTwiceDiff.lean) · 41 public theorems · 3 definitions · 1,395 lines

This module develops extended twice differentiability (in the sense of Rockafellar and Wets, Chapter 13) for extended-real-valued functions `f : H → EReal` and vector-valued mappings `F : H₁ → H₂` on real inner product spaces.

**Main Results**

- `VariationalAnalysis.IsExtendedTwiceDiffAt`: definition and basic API (uniqueness of gradient and extended Hessian, local congruence, negation, scalar multiplication, addition, and implication from classical twice differentiability and `C²`).
- `VariationalAnalysis.IsExtendedTwiceDiffAt.hasStrictFDerivAt`: strict differentiability at `xBar`.
- `VariationalAnalysis.IsExtendedTwiceDiffAt.isLittleO_quadraticExpansion` and `VariationalAnalysis.IsExtendedTwiceDiffAt.quadraticExpansion`: second-order Taylor expansion at `xBar`.
- `VariationalAnalysis.IsExtendedTwiceDiffAt.inner_hessian_comm` and `VariationalAnalysis.IsExtendedTwiceDiffAt.adjoint_eq`: symmetry (self-adjointness) of the extended Hessian `A`.
- `VariationalAnalysis.IsExtendedTwiceDiffAt.innerLimitingSubdiff_expansion` and `VariationalAnalysis.IsExtendedTwiceDiffAt.innerLimitingSubdiff_eq_singleton`: first-order subdifferential expansion and singleton limiting subdifferential at `xBar`.
- `VariationalAnalysis.IsExtendedTwiceDiffAtVec`: coordinate-free vector-valued extended twice differentiability, equivalence with basis/coordinate conditions, local Lipschitz continuity, strict differentiability, quadratic expansion, and `C²` sufficiency.
- All theorems are proved under standard Lean axioms.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Poliquin & Rockafellar 1996](https://doi.org/10.1137/s1052623494279316), *Generalized Hessian Properties of Regularized Nonsmooth Functions*


### Fabian Separable Reduction and Horizontal Epigraph Normal Approximation

`PaperLib.Optimization.VariationalAnalysis.FabianSeparableReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/FabianSeparableReduction.lean) · 7 public theorems · 10 definitions · 1,464 lines

Reusable infinite-dimensional Asplund-space infrastructure under standard Lean axioms: Asplund permanence for `X × ℝ`, Fabian's two-set separable extension theorem (both operator-invariant and standard forms), the epigraph-to-analytic subgradient bridge, and exponential horizontal normal approximation on Fréchet-smooth Banach spaces.

**Main declarations**

- `VariationalAnalysis.isAsplundSpace_prod_real`
- `VariationalAnalysis.exists_separable_two_set_extension_invariant`
- `VariationalAnalysis.exists_separable_two_set_extension`
- `VariationalAnalysis.smul_mem_analyticEpsSubdiff_of_mem_epsNormalSet_epigraph_ereal`
- `VariationalAnalysis.smul_mem_analyticEpsSubdiff_of_mem_epsNormalSet_epigraph`
- `VariationalAnalysis.exists_pos_lambda_approx_of_horizontal_epigraph_normal_ereal`
- `VariationalAnalysis.exists_pos_lambda_approx_of_horizontal_epigraph_normal`

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Borwein & Zhu 2005](https://doi.org/10.1007/0-387-28271-8), *Techniques of Variational Analysis*; [Phelps 1989](https://doi.org/10.1007/bfb0089089), *Convex Functions, Monotone Operators and Differentiability*; [Fabian 1989](https://openalex.org/W2653106040), *Subdifferentiability and trustworthiness in the light of a new variational principle of Borwein and Preiss*; [Mordukhovich & Shao 1996](https://doi.org/10.1090/s0002-9947-96-01543-7), *Nonsmooth sequential analysis in Asplund spaces*


### The Fenchel–Young Gap, Polarization $\Gamma_0$ Calculus, and Quadratic–Polyhedral Conjugates

`PaperLib.Optimization.VariationalAnalysis.FenchelYoung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/FenchelYoung.lean) · 72 public theorems · 12 definitions · 1,320 lines

Flags: 1 formalization caveat

Variational analysis of the Fenchel–Young gap, extended-real indicator-sum cost objectives, polarization identities and $\Gamma_0$ calculus on Hilbert product spaces `WithLp 2 (H₁ × H₂)`, and explicit Legendre–Fenchel conjugate and affine-hull KKT duality for convex quadratic programs subject to mixed linear inequality and equality constraints:

1. **Fenchel–Young gap & optimality equivalence**: `fenchelYoungGap`, nonnegativity and finiteness (`fenchelYoungGap_ne_bot`, `fenchelYoungGap_nonneg`, `fenchelYoungGap_eq_top_of_eq_top`), subdifferential and conjugate equality characterizations (`fenchelYoungGap_eq_zero_iff_add_fenchelConjugate_eq`, `fenchelYoungGap_eq_zero_iff_mem_subdifferential`), variational optimality equivalences (`fenchelYoungConjugate_neg_eq_neg_iInf`, `isMinOn_add_pairing_iff_neg_mem_subdifferential`, `isMinOn_add_pairing_iff_fenchelYoungGap_eq_zero`, `tfae_isMinOn_add_pairing`), and the indicator-sum bridge (`extendedIndicatorCost`, `isMinOn_extendedIndicatorCost_add_pairing_iff`, `inGamma0_coe_of_convexOn`, `inGamma0_coe_of_convexOn_finiteDimensional`, `inGamma0_extendedIndicatorCost`).
2. **Polarization, product & affine pullback $\Gamma_0$ calculus**: `inner_eq_quarter_norm_sq_sub`, `fenchelYoungGap_innerₗ_neg_eq_sub`, `InGamma0.comp_neg`, `InGamma0.comp_affine`, `inGamma0_fst_add_snd_prodL2`, `inGamma0_quarter_norm_sq_add_prodL2`, and the exact product gradient `hasGradientAt_quarter_norm_sq_sub_prodL2`.
3. **Quadratic–polyhedral conjugate & affine-hull KKT theory**: `IsQPAffineFeasible`, `qpAffineFeasibleSet`, `qpAffineInequalityMatrix`, `qpAffineInequalityRhs`, `isQPAffineFeasible_iff_isQPFeasible`, `isConvexPolyhedron_qpAffineFeasibleSet`, `isClosed_qpAffineFeasibleSet`, `convex_qpAffineFeasibleSet`, `qpExtendedObj`, `inGamma0_qpExtendedObj`, `eq_of_isMinOn_qpObj_of_posDef_direction`, `posDef_add_smul_one_of_posSemidef`, `IsQPAffineKKT`, `isQPPrimalOpt_iff_exists_isQPAffineKKT`, `qpConjugateDualObj`, `le_qpConjugateDualObj`, `fenchelConjugate_qpExtendedObj_eq_attained`, and `convexOn_qpConjugateDualObj`.
4. **Concrete `Fin 2` witnesses**: coupled strictly convex mixed-constraint positive witness (`exists_qpExtendedObj_fenchelYoungGap_zero_witness_fin2`) and feasible non-optimal / infeasible negative witness (`exists_qpExtendedObj_fenchelYoungGap_pos_and_top_witness_fin2`).

**Main declarations**

- `VariationalAnalysis.fenchelYoungGap`, `VariationalAnalysis.fenchelYoungGap_nonneg`, `VariationalAnalysis.fenchelYoungGap_eq_zero_iff_mem_subdifferential`, `VariationalAnalysis.tfae_isMinOn_add_pairing`, `VariationalAnalysis.extendedIndicatorCost`, `VariationalAnalysis.inGamma0_extendedIndicatorCost`.
- `VariationalAnalysis.inner_eq_quarter_norm_sq_sub`, `VariationalAnalysis.fenchelYoungGap_innerₗ_neg_eq_sub`, `VariationalAnalysis.InGamma0.comp_neg`, `VariationalAnalysis.InGamma0.comp_affine`, `VariationalAnalysis.inGamma0_fst_add_snd_prodL2`, `VariationalAnalysis.inGamma0_quarter_norm_sq_add_prodL2`, `VariationalAnalysis.hasGradientAt_quarter_norm_sq_sub_prodL2`.
- `VariationalAnalysis.IsQPAffineFeasible`, `VariationalAnalysis.qpAffineFeasibleSet`, `VariationalAnalysis.qpExtendedObj`, `VariationalAnalysis.inGamma0_qpExtendedObj`, `VariationalAnalysis.eq_of_isMinOn_qpObj_of_posDef_direction`, `VariationalAnalysis.posDef_add_smul_one_of_posSemidef`, `VariationalAnalysis.IsQPAffineKKT`, `VariationalAnalysis.isQPPrimalOpt_iff_exists_isQPAffineKKT`, `VariationalAnalysis.qpConjugateDualObj`, `VariationalAnalysis.le_qpConjugateDualObj`, `VariationalAnalysis.fenchelConjugate_qpExtendedObj_eq_attained`, `VariationalAnalysis.convexOn_qpConjugateDualObj`.
- `VariationalAnalysis.exists_qpExtendedObj_fenchelYoungGap_zero_witness_fin2`, `VariationalAnalysis.exists_qpExtendedObj_fenchelYoungGap_pos_and_top_witness_fin2`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boţ 2009](https://doi.org/10.1007/978-3-642-04900-2), *Conjugate Duality in Convex Optimization*


### Clarke Subdifferentials of Finite Minima, Weighted Sums, and Smooth Perturbations

`PaperLib.Optimization.VariationalAnalysis.FiniteMinSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/FiniteMinSubdiff.lean) · 25 public theorems · 0 definitions · 886 lines

Clarke generalized gradient and directional derivative rules extending `PaperLib.Optimization.VariationalAnalysis.ClarkeRegularity` and `HilbertClarke`:

1. **Finite and weighted sums of Clarke-regular functions**: `IsClarkeRegularAt.finset_sum`, `IsClarkeRegularAt.weightedSum_of_nonneg`, exact real normed-space dual formulas `clarkeSubdiff_finset_sum_eq_of_isClarkeRegularAt`, `clarkeSubdiff_weightedSum_eq_of_isClarkeRegularAt`, and complete Hilbert-space primal formulas `clarkeGradSubdiff_finset_sum_eq_of_isClarkeRegularAt`, `clarkeGradSubdiff_weightedSum_eq_of_isClarkeRegularAt`.
2. **Smooth-plus-nonsmooth sum rule**: `clarkeDirDeriv_add_hasStrictFDerivAt`, `clarkeSubdiff_add_hasStrictFDerivAt`, `clarkeSubdiff_hasStrictFDerivAt_add`, `clarkeSubdiff_sub_hasStrictFDerivAt`, and `isClarkeRegularAt_add_hasStrictFDerivAt_iff`.
3. **Finite pointwise minima (`Finset.inf'`)**: `isLocallyLipschitzAt_inf'`, `clarkeSubdiff_inf'_subset`, active-member inclusion `mem_clarkeSubdiff_inf'_of_active` and `mem_clarkeGradSubdiff_inf'_of_active`, and exact convex-hull formulas `clarkeSubdiff_inf'_eq_convexHull_of_hasStrictFDerivAt`, `clarkeGradSubdiff_inf'_eq_convexHull_of_hasStrictFDerivAt` (and the general Clarke-regular negation counterparts).
4. **Concrete finite-dimensional witnesses**: `clarkeGradSubdiff_min_fin2_witness` at the diagonal kink `0` and `clarkeGradSubdiff_min_fin2_offDiag_witness` at an off-diagonal point.

**Public declarations** (extracted from source; the module docstring lists none)

`clarkeDirDeriv_smul_of_nonneg`, `IsClarkeRegularAt.finset_sum`, `IsClarkeRegularAt.weightedSum_of_nonneg`, `clarkeSubdiff_finset_sum_eq_of_isClarkeRegularAt`, `clarkeSubdiff_weightedSum_eq_of_isClarkeRegularAt`, `clarkeGradSubdiff_finset_sum_eq_of_isClarkeRegularAt`, `clarkeGradSubdiff_weightedSum_eq_of_isClarkeRegularAt`, `clarkeDirDeriv_add_hasStrictFDerivAt`, `clarkeSubdiff_add_hasStrictFDerivAt`, `clarkeSubdiff_hasStrictFDerivAt_add`, `clarkeSubdiff_sub_hasStrictFDerivAt`, `isClarkeRegularAt_add_hasStrictFDerivAt_iff`, `isLocallyLipschitzAt_inf'`, `clarkeSubdiff_inf'_subset`, `mem_clarkeSubdiff_inf'_of_hasFDerivAt_of_active`, `mem_clarkeSubdiff_inf'_of_active`, `mem_clarkeGradSubdiff_inf'_of_hasFDerivAt_of_active`, `mem_clarkeGradSubdiff_inf'_of_active`, `clarkeSubdiff_inf'_eq_convexHull_of_isClarkeRegularAt_neg`, `clarkeGradSubdiff_inf'_eq_convexHull_of_isClarkeRegularAt_neg`, `clarkeSubdiff_inf'_eq_convexHull_of_hasStrictFDerivAt`, `clarkeGradSubdiff_inf'_eq_convexHull_of_hasStrictFDerivAt`, `clarkeGradSubdiff_min_fin2_witness`, `clarkeGradSubdiff_min_fin2_offDiag_witness`, `clarkeSubdiff_abs_add_id_witness`

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*


### Forward-Backward Envelope Subdifferential Calculus and Smoothness Decompositions

`PaperLib.Optimization.VariationalAnalysis.ForwardBackwardEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ForwardBackwardEnvelope.lean) · 26 public theorems · 0 definitions · 1,400 lines

Variational analysis of the forward-backward envelope $\varphi_\lambda$ of a structured sum $f + \psi$ on real Hilbert and finite-dimensional Euclidean spaces:

1. **General limiting subdifferential inclusion and stationary points**: the basic FBE subdifferential inclusion $\partial \varphi_\lambda(x) \subseteq \lambda^{-1}(I - \lambda \nabla^2 f(x))(x - \mathrm{prox}_{\lambda \psi}(x - \lambda \nabla f(x)))$ (`innerLimitingSubdiff_forwardBackwardEnvelope_subset`) and the stationary-point implication yielding $x \in \mathrm{prox}_{\lambda \psi}(x - \lambda \nabla f(x))$, $-\nabla f(x) \in \widehat{\partial}\psi(x)$, and $0 \in \widehat{\partial}(f + \psi)(x)$ under nonsingularity of $I - \lambda \nabla^2 f(x)$ (`mem_highOrderProxOp_of_zero_mem_innerLimitingSubdiff_forwardBackwardEnvelope`).
2. **Smooth-minus-prox-regular decomposition**: $\varphi_\lambda = g - h$ where $g(x) = f(x) + \frac{1}{2\lambda}\|x\|^2$ is $C^{2,1}$ with Hessian lower-bounded by $\lambda^{-1} - L_f$ (`hessian_coercive_add_norm_sq_div`) and $h(x) = \langle \nabla f(x), x \rangle + A_\lambda \psi(x - \lambda \nabla f(x))$ is locally Lipschitz and prox-regular everywhere (`isProxRegularAt_inner_grad_add_asplundFun`).
3. **Closed-set indicator equality**: when $\psi = \delta_C$ for nonempty closed $C$ and $I - \lambda \nabla^2 f(x)$ is bijective, the basic FBE subdifferential inclusion holds as an exact equality with the Euclidean projection set $P_C(x - \lambda \nabla f(x))$ (`innerLimitingSubdiff_forwardBackwardEnvelope_charIndicator`).
4. **Convex Moreau bridge and $C^{1,1}$ decomposition**: equivalence of `highOrderMoreauEnv` of order $2$ with `TauCeti.moreauYosida`, $C^{1,1}$ decomposition $\varphi_\lambda = g_c - h_c$ for convex proper l.s.c. $\psi$, exact gradient formula `hasGradientAt_toReal_forwardBackwardEnvelope_of_convex`, and stationary-set / minimizer-set equalities (`setOf_gradient_toReal_forwardBackwardEnvelope_eq_zero`, `setOf_gradient_toReal_forwardBackwardEnvelope_eq_setOf_isMinOn_of_convex`).
5. **`[Nontrivial]` witnesses**: positive exact-equality and stationarity witness on `ℝ`, and sharpness counterexample on `EuclideanSpace ℝ (Fin 2)` showing failure of equality when $I - \lambda \nabla^2 f(x)$ is singular.

**Main declarations**

- `VariationalAnalysis.forwardBackwardEnvelope_ne_bot`, `VariationalAnalysis.forwardBackwardEnvelope_ne_top`, `VariationalAnalysis.innerLimitingSubdiff_forwardBackwardEnvelope_subset`, `VariationalAnalysis.mem_highOrderProxOp_of_zero_mem_innerLimitingSubdiff_forwardBackwardEnvelope` (stationarity).
- `VariationalAnalysis.toReal_forwardBackwardEnvelope_eq_sub`, `VariationalAnalysis.contDiff_add_norm_sq_div`, `VariationalAnalysis.locallyLipschitz_fderiv_gradient_add_norm_sq_div`, `VariationalAnalysis.locallyLipschitz_inner_grad_add_asplundFun`, `VariationalAnalysis.isProxRegularAt_inner_grad_add_asplundFun`, `VariationalAnalysis.hessian_coercive_add_norm_sq_div`.
- `VariationalAnalysis.innerLimitingSubdiff_forwardBackwardEnvelope_charIndicator`.
- `VariationalAnalysis.highOrderMoreauEnv_two_eq_moreauYosida`, `VariationalAnalysis.highOrderProxThreshold_two_eq_top_of_convex`, `VariationalAnalysis.highOrderProxOp_two_eq_singleton_proximalOp`, `VariationalAnalysis.toReal_forwardBackwardEnvelope_eq_sub_half_norm_sq_grad`, `VariationalAnalysis.hasGradientAt_add_toReal_highOrderMoreauEnv_comp`, `VariationalAnalysis.locallyLipschitz_gradient_add_toReal_highOrderMoreauEnv_comp`, `VariationalAnalysis.isProxRegularAt_add_toReal_highOrderMoreauEnv_comp`, `VariationalAnalysis.hasGradientAt_half_mul_norm_sq_gradient`, `VariationalAnalysis.locallyLipschitz_gradient_half_mul_norm_sq_gradient`, `VariationalAnalysis.isProxRegularAt_half_mul_norm_sq_gradient`, `VariationalAnalysis.hasGradientAt_toReal_forwardBackwardEnvelope_of_convex`, `VariationalAnalysis.setOf_gradient_toReal_forwardBackwardEnvelope_eq_zero`, `VariationalAnalysis.setOf_gradient_toReal_forwardBackwardEnvelope_eq_setOf_isMinOn_of_convex`.
- `VariationalAnalysis.exists_nontrivial_forwardBackwardEnvelope_charIndicator_real`, `VariationalAnalysis.not_mem_innerLimitingSubdiff_forwardBackwardEnvelope_charIndicator_singular`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Themelis, Stella & Patrinos 2018](https://doi.org/10.1137/16m1080240), *Forward-backward envelope for the sum of two nonconvex functions: Further properties and nonmonotone linesearch algorithms*; [Stella, Themelis & Patrinos 2017](https://doi.org/10.1007/s10589-017-9912-y), *Forward–backward quasi-Newton methods for nonsmooth optimization problems*; [Patrinos & Bemporad 2013](https://doi.org/10.1109/cdc.2013.6760233), *Proximal Newton methods for convex composite optimization*


### Fréchet Subdifferential Chain Rule Under Calmness

`PaperLib.Optimization.VariationalAnalysis.FrechetChainRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/FrechetChainRule.lean) · 7 public theorems · 0 definitions · 243 lines

This module establishes the Fréchet subdifferential chain rule for compositions `I = J ∘ F` between real normed spaces `X` and `Y` when `J : Y → ℝ` has Fréchet derivative `J'` at `F q` and `F : X → Y` satisfies metric calmness at `q` (`VariationalAnalysis.IsMapCalmAt`), together with specializations to locally Lipschitz and Fréchet differentiable maps `F` and a sharp continuous non-calm radical counterexample on `ℝ`.

**Main definitions**

- This module introduces no new definitions; it builds on `VariationalAnalysis.LocallyLipschitzAt`, `VariationalAnalysis.IsMapCalmAt`, and `VariationalAnalysis.frechetSubdiff`.

**Main results**

- `PaperLib.VariationalAnalysis.LocallyLipschitzAt.isMapCalmAt`: local Lipschitz continuity implies pointwise mapping calmness.
- `PaperLib.VariationalAnalysis.IsMapCalmAt.continuousAt`: pointwise mapping calmness at `q` implies continuity at `q`.
- `PaperLib.VariationalAnalysis.mem_frechetSubdiff_comp_iff_scalarized_of_isMapCalmAt`, `PaperLib.VariationalAnalysis.frechetSubdiff_comp_eq_scalarized_of_isMapCalmAt`: Fréchet subdifferential chain rule under pointwise mapping calmness.
- `PaperLib.VariationalAnalysis.frechetSubdiff_comp_eq_scalarized_of_locallyLipschitzAt`, `PaperLib.VariationalAnalysis.frechetSubdiff_comp_eq_scalarized_of_hasFDerivAt`: specializations to locally Lipschitz and Fréchet differentiable inner maps.
- `PaperLib.VariationalAnalysis.exists_counterexample_frechetSubdiff_chain_without_calm`: sharp continuous non-calm radical counterexample on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Pointwise calmness from local Lipschitz continuity, continuity at calm points, Fréchet subdifferential chain equality for scalarized compositions under calmness, and failure without calmness. (7 declarations; Kruger 2003; Ioffe & Outrata 2008; Mordukhovich & Shao 1996)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Kruger 2003](https://doi.org/10.1023/a:1023673105317), *On Fréchet Subdifferentials*; [Ioffe & Outrata 2008](https://doi.org/10.1007/s11228-008-0076-x), *On Metric and Calmness Qualification Conditions in Subdifferential Calculus*; [Mordukhovich & Shao 1996](https://doi.org/10.1090/s0002-9947-96-01543-7), *Nonsmooth sequential analysis in Asplund spaces*


### Fabian's Fuzzy Sum Rule and Fréchet Subgradient Density in Banach Asplund Spaces

`PaperLib.Optimization.VariationalAnalysis.FrechetFuzzyCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/FrechetFuzzyCalculus.lean) · 8 public theorems · 3 definitions · 1,108 lines

Infinite-dimensional Fréchet subdifferential calculus in Banach Asplund spaces:

1. **Fabian's fuzzy sum rule for Fréchet subdifferentials**: `exists_mem_frechetSubdiff_add_of_isAsplundSpace_nhds`, `exists_mem_frechetSubdiff_add_of_isAsplundSpace`, `exists_mem_frechetSubdiff_add_of_isAsplundSpace_left`, and `exists_mem_frechetSubdiff_add_coe_of_isAsplundSpace` decompose any Fréchet subgradient of `f₁ + f₂` (with one summand locally Lipschitz around the reference point) into nearby Fréchet subgradients of `f₁` and `f₂` via Kadec–Asplund smooth renorming, Borwein–Preiss penalization, and exact separable Fréchet normal extension (`FrechetNormalExtension`).
2. **Fréchet subgradient variational principle and graph density**: `exists_mem_frechetSubdiff_of_isAsplundSpace`, `exists_mem_frechetSubdiff_close_of_isAsplundSpace_nhds`, `exists_mem_frechetSubdiff_close_of_isAsplundSpace`, and the non-vacuity witness `exists_nontrivial_frechet_fuzzy_sum`.

**Main declarations**

- `VariationalAnalysis.exists_mem_frechetSubdiff_add_of_isAsplundSpace_nhds`
- `VariationalAnalysis.exists_mem_frechetSubdiff_add_of_isAsplundSpace`
- `VariationalAnalysis.exists_mem_frechetSubdiff_add_of_isAsplundSpace_left`
- `VariationalAnalysis.exists_mem_frechetSubdiff_add_coe_of_isAsplundSpace`
- `VariationalAnalysis.exists_mem_frechetSubdiff_of_isAsplundSpace`
- `VariationalAnalysis.exists_mem_frechetSubdiff_close_of_isAsplundSpace_nhds`
- `VariationalAnalysis.exists_mem_frechetSubdiff_close_of_isAsplundSpace`
- `VariationalAnalysis.exists_nontrivial_frechet_fuzzy_sum`

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Borwein & Zhu 2005](https://doi.org/10.1007/0-387-28271-8), *Techniques of Variational Analysis*; [Fabian 1989](https://openalex.org/W2653106040), *Subdifferentiability and trustworthiness in the light of a new variational principle of Borwein and Preiss*; [Mordukhovich & Shao 1996](https://doi.org/10.1090/s0002-9947-96-01543-7), *Nonsmooth sequential analysis in Asplund spaces*; [Borwein & Preiss 1987](https://doi.org/10.1090/s0002-9947-1987-0902782-7), *A Smooth Variational Principle With Applications to Subdifferentiability and to Differentiability of Convex Functions*


### Exact Fréchet Normal Separable Extension in Banach Asplund Spaces

`PaperLib.Optimization.VariationalAnalysis.FrechetNormalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/FrechetNormalExtension.lean) · 3 public theorems · 12 definitions · 884 lines

Infinite-dimensional exact ($\varepsilon = 0$) Fabian two-set separable extension for Fréchet normal cones under standard Lean axioms:

- `VariationalAnalysis.exists_separable_frechetNormalCone_two_set_extension_invariant`: for any separable subspace `W₀` of an Asplund space `Z`, nonempty sets `S₁, S₂`, and bounded linear operator `P : Z →L[ℝ] Z`, constructs a closed separable `P`-invariant subspace `W ≥ W₀` such that exact Fréchet normals `w₁Star`, `w₂Star` on `W` lift simultaneously to exact Fréchet normals `z₁Star`, `z₂Star` on `Z` while preserving `‖z₁Star‖`, `‖z₂Star‖`, and `‖z₁Star + z₂Star‖` within arbitrary tolerance `η > 0`.
- `VariationalAnalysis.exists_separable_frechetNormalCone_two_set_extension`: standard (operator-free) two-set exact Fréchet normal separable extension.
- `VariationalAnalysis.exists_separable_frechetNormalCone_extension`: single-set exact Fréchet normal separable extension.

**Main declarations**

- `VariationalAnalysis.exists_separable_frechetNormalCone_two_set_extension_invariant`
- `VariationalAnalysis.exists_separable_frechetNormalCone_two_set_extension`
- `VariationalAnalysis.exists_separable_frechetNormalCone_extension`

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Borwein & Zhu 2005](https://doi.org/10.1007/0-387-28271-8), *Techniques of Variational Analysis*; [Fabian 1989](https://openalex.org/W2653106040), *Subdifferentiability and trustworthiness in the light of a new variational principle of Borwein and Preiss*; [Mordukhovich & Shao 1996](https://doi.org/10.1090/s0002-9947-96-01543-7), *Nonsmooth sequential analysis in Asplund spaces*


### Fréchet-Smooth Renormable Spaces, Reflexive Asplund Permanence, and $L^p(\mu)$ Smoothness

`PaperLib.Optimization.VariationalAnalysis.FrechetSmoothSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/FrechetSmoothSpace.lean) · 24 public theorems · 2 definitions · 1,122 lines

This module establishes the Banach-space Fréchet-smoothness and reflexivity infrastructure for infinite-dimensional variational analysis:

1. **Fréchet-smooth renormable spaces (`IsFrechetSmoothSpace`)**: definition, subspace and continuous-linear-equivalence/universe-lift invariance, separable-dual Kadec–Asplund, finite-dimensional (`RCLike` and `ℝ`) and inner-product instances, Šmulian derivative continuity, and the Borwein–Preiss converse (`separableSpace_strongDual_of_isFrechetSmoothSpace` and `isAsplundSpace_of_isFrechetSmoothSpace`).
2. **Reflexive Asplund permanence and Mazur's $L^p(\mu)$ smoothness (`1 < p < ∞`)**: `isAsplundSpace_of_surjective_inclusionInDoubleDual`, `isAsplundSpace_lp_of_uniformConvexSpace`, `isAsplundSpace_lp`, and `isFrechetSmoothSpace_lp` (Fréchet differentiability of `‖·‖_p` away from `0` and of `‖·‖_p^2` everywhere).
3. **Gauge subgradient and continuity helpers**: `continuous_of_gauge_equiv`, `gauge_fderiv_subgradient`, and `norm_fderiv_sq_le_gauge`.

**Main declarations**

- `VariationalAnalysis.IsFrechetSmoothSpace`, `VariationalAnalysis.isFrechetSmoothSpace_def`, `VariationalAnalysis.isFrechetSmoothSpace_iff`, `VariationalAnalysis.IsFrechetSmoothSpace.submodule`, `VariationalAnalysis.IsFrechetSmoothSpace.of_continuousLinearEquiv`, `VariationalAnalysis.isFrechetSmoothSpace_iff_of_continuousLinearEquiv`, `VariationalAnalysis.isFrechetSmoothSpace_ulift_iff`, `VariationalAnalysis.isFrechetSmoothSpace_of_separableSpace_strongDual`, `VariationalAnalysis.isFrechetSmoothSpace_of_finiteDimensional`, `VariationalAnalysis.isFrechetSmoothSpace_of_rclike`, `VariationalAnalysis.isFrechetSmoothSpace_of_hilbert`.
- `VariationalAnalysis.separableSpace_strongDual_of_isFrechetSmoothSpace`, `VariationalAnalysis.isFrechetSmoothSpace_iff_separableSpace_strongDual`, `VariationalAnalysis.isAsplundSpace_of_isFrechetSmoothSpace`.
- `VariationalAnalysis.isAsplundSpace_of_surjective_inclusionInDoubleDual`, `VariationalAnalysis.isAsplundSpace_lp_of_uniformConvexSpace`, `VariationalAnalysis.isAsplundSpace_lp`, `VariationalAnalysis.isFrechetSmoothSpace_lp`.
- `VariationalAnalysis.isFrechetSmoothSpace_real`, `VariationalAnalysis.exists_nontrivial_isFrechetSmoothSpace`, `VariationalAnalysis.not_isFrechetSmoothSpace_l1`, `VariationalAnalysis.exists_nontrivial_not_isFrechetSmoothSpace`.

**Sources**: [Phelps 1989](https://doi.org/10.1007/bfb0089089), *Convex Functions, Monotone Operators and Differentiability*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Borwein & Zhu 2005](https://doi.org/10.1007/0-387-28271-8), *Techniques of Variational Analysis*; [Asplund 1968](https://doi.org/10.1007/bf02391908), *Fréchet differentiability of convex functions*; [Borwein & Preiss 1987](https://doi.org/10.1090/s0002-9947-1987-0902782-7), *A Smooth Variational Principle With Applications to Subdifferentiability and to Differentiability of Convex Functions*


### Generalized Hessians, Inner-$C^1$ Chain Rules, and Constant-Rank Kernels

`PaperLib.Optimization.VariationalAnalysis.GeneralizedHessian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/GeneralizedHessian.lean) · 30 public theorems · 2 definitions · 1,266 lines

Second-order nonsmooth analysis on Hilbert and finite-dimensional Euclidean spaces:

1. **Clarke Generalized Hessian**: `clarkeHessian W x = clarkeJacobian (gradient W) x`, nonemptiness, compactness, convexity, $C^2$/strict singleton collapse, self-adjointness via `second_derivative_symmetric_of_eventually`, and Euclidean Hessian matrix correspondence with `Optimization.hessianMatrix`.
2. **Inner-$C^1$ Clarke Jacobian Chain Rule** (Páles–Zeidan / Clarke): when `Y` is strictly differentiable ($C^1$) at `x` and `H` is locally Lipschitz at `Y x`, `clarkeJacobian (H ∘ Y) x ⊆ {V.comp (fderiv ℝ Y x) | V ∈ clarkeJacobian H (Y x)}`, together with its Euclidean coordinate matrix form.
3. **Second-Order Necessary Condition for $C^{1,1}$ Minimizers** (Hiriart-Urruty–Strodiot–Nguyen Theorem 3.1): at any local minimizer `x` of `W` with locally Lipschitz gradient, `gradient W x = 0` and every direction `d` admits `M ∈ clarkeHessian W x` with `0 ≤ ⟪d, M d⟫_ℝ`.
4. **Squared Distance to Self-Dual Proper Cones**: exact gradient formulas `HasGradientAt (fun z ↦ (1 / 2) * ‖K.proj (-z)‖ ^ 2) (-(K.proj (-z))) z`, `HasGradientAt (fun z ↦ (1 / 2) * ‖K.proj z‖ ^ 2) (K.proj z) z`, and `1`-Lipschitz continuity for any self-dual proper cone `K`.
5. **Inner Semicontinuity and Kernel–Constant-Rank Equivalence**: `IsInnerSemicontinuousAt`, metric/infimum-distance characterizations, direct sequential approximation without passing to subsequences, and the equivalence between inner semicontinuity of `y ↦ ker (A y)` and local rank constancy of `y ↦ A y`.
6. **Concrete `Fin` / Euclidean witnesses**: a non-singleton piecewise-quadratic $C^{1,1}$ minimizer exhibiting Hiriart-Urruty–Strodiot–Nguyen positivity and a `Fin 1 × Fin 1` rank-drop failure of kernel inner semicontinuity.

**Main declarations**

- `VariationalAnalysis.clarkeHessian`, `VariationalAnalysis.adjoint_eq_self_of_mem_clarkeHessian`, `VariationalAnalysis.euclideanCLMToMatrix_fderiv_gradient_eq_transpose_hessianMatrix`, `VariationalAnalysis.euclideanCLMToMatrix_fderiv_gradient_eq_hessianMatrix`, `VariationalAnalysis.euclideanCLMToMatrix_image_clarkeHessian_eq_singleton`.
- `HasStrictFDerivAt.clarkeJacobian_comp_left`, `ContDiffAt.clarkeJacobian_comp_left`, `VariationalAnalysis.euclideanCLMToMatrix_clarkeJacobian_comp_left`.
- `VariationalAnalysis.exists_mem_clarkeHessian_inner_nonneg_of_isLocalMin`, `VariationalAnalysis.exists_mem_matrix_clarkeHessian_dotProduct_mulVec_nonneg_of_isLocalMin`.
- `VariationalAnalysis.hasGradientAt_halfNormProjSq_neg`, `VariationalAnalysis.hasGradientAt_halfNormProjSq`, `VariationalAnalysis.lipschitzWith_one_grad_halfNormProjSq_neg`.
- `VariationalAnalysis.IsInnerSemicontinuousAt`, `VariationalAnalysis.isInnerSemicontinuousAt_iff_tendsto_infEDist`, `VariationalAnalysis.isInnerSemicontinuousAt_iff_tendsto_infDist`, `VariationalAnalysis.IsInnerSemicontinuousAt.exists_tendsto_mem`, `VariationalAnalysis.isInnerSemicontinuousAt_ker_iff_constantRank`.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Janin 1984](https://doi.org/10.1007/bfb0121214), *Directional derivative of the marginal function in nonlinear programming*; [Hiriart-Urruty, Strodiot & Nguyen 1984](https://doi.org/10.1007/bf01442169), *Generalized Hessian matrix and second-order optimality conditions for problems with C1,1 data*; [Páles & Zeidan 2007](https://doi.org/10.1007/s11228-007-0043-y), *Generalized Jacobian for Functions with Infinite Dimensional Range and Domain*


### Global Descending Slope: Basic Calculus, Truncation Monotonicity, and Critical Sets

`PaperLib.Optimization.VariationalAnalysis.GlobalSlope.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/GlobalSlope/Basic.lean) · 23 public theorems · 2 definitions · 424 lines

For an extended-real energy `φ : X → EReal` on an extended metric space, the *global descending slope* of `φ` at `x` is

**Main declarations**

- `VariationalAnalysis.globalDescendingSlope`: the global descending slope `⨆ y ≠ x, (φ x - φ y)⁺ / edist x y`.
- `VariationalAnalysis.globalDescendingSlope_def`, `VariationalAnalysis.globalDescendingSlope_apply`, `VariationalAnalysis.globalDescendingSlope_const`, `VariationalAnalysis.globalDescendingSlope_coe`: definitional, constant, and real-valued representations.
- `VariationalAnalysis.descendingSlope_le_globalDescendingSlope`: comparison `descendingSlope ≤ globalDescendingSlope`.
- `VariationalAnalysis.globalDescendingSlope_le_of_forall_le`, `VariationalAnalysis.div_edist_le_globalDescendingSlope`, `VariationalAnalysis.le_globalDescendingSlope_of_lt`: upper and lower bounds for the global slope.
- `VariationalAnalysis.globalDescendingSlope_const_mul`, `VariationalAnalysis.globalDescendingSlope_coe_mul`, `VariationalAnalysis.globalDescendingSlope_add_le`, `VariationalAnalysis.globalDescendingSlope_add_coe_le`, `VariationalAnalysis.globalDescendingSlope_sub_ge`, `VariationalAnalysis.globalDescendingSlope_coe_sub_ge`: positive homogeneity and subadditivity calculus.
- `VariationalAnalysis.globalDescendingSlope_min_const_le`, `VariationalAnalysis.descendingSlope_min_const_le`: truncation monotonicity under `y ↦ min (g y) c`.
- `Isometry.globalDescendingSlope_comp_le`, `VariationalAnalysis.globalDescendingSlope_restrict_le`: isometry pullback and subset restriction inequalities.
- `VariationalAnalysis.globalDescendingSlope_le_ofReal_iff`: global slope upper bound characterization on metric spaces.
- `VariationalAnalysis.globalSlopeCrit`, `VariationalAnalysis.globalSlopeCrit_def`, `VariationalAnalysis.mem_globalSlopeCrit_iff`, `VariationalAnalysis.isClosed_globalSlopeCrit`, `VariationalAnalysis.lipschitzOnWith_toReal_globalSlopeCrit`: the `ε`-critical set, its closedness under lower semicontinuity, and the `ε`-Lipschitz property of `x ↦ (f x).toReal` on `globalSlopeCrit f ε`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Azé & Corvellec 2004](https://doi.org/10.1051/cocv:2004013), *Characterizations of error bounds for lower semicontinuous functions on metric spaces*


### Global-Slope Ekeland Principle, Graphical Density, and Convex Subdifferential Duality

`PaperLib.Optimization.VariationalAnalysis.GlobalSlope.Variational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/GlobalSlope/Variational.lean) · 14 public theorems · 0 definitions · 426 lines

On complete metric spaces and real normed spaces, the global descending slope `VariationalAnalysis.globalDescendingSlope` supports a global-slope formulation of Ekeland's variational principle, graphical approximation by points of finite global slope, and—for extended-real convex functions—exact equality with both the local metric descending slope `TauCeti.descendingSlope` and the minimal dual norm of subgradients `TauCeti.subdifferential (topDualPairing ℝ E).flip`.

**Main declarations**

- `VariationalAnalysis.exists_globalDescendingSlope_le_and_add_mul_dist_le`: global-slope Ekeland variational principle on complete metric spaces.
- `VariationalAnalysis.exists_tendsto_and_globalDescendingSlope_ne_top`: graphical density of points with finite global descending slope.
- `VariationalAnalysis.descendingSlope_eq_globalDescendingSlope_of_convex`: equality `descendingSlope f x = globalDescendingSlope f x` for extended-real convex functionals.
- `VariationalAnalysis.globalDescendingSlope_eq_szulkinSlope_zero`: equality with the zero-smooth-part Szulkin slope `szulkinSlope (fun _ ↦ 0) f x`.
- `VariationalAnalysis.globalDescendingSlope_eq_iInf_subdifferential`: subdifferential dual formula `globalDescendingSlope f x = ⨅ ξ ∈ ∂f(x), ENNReal.ofReal ‖ξ‖`.
- `VariationalAnalysis.globalDescendingSlope_le_of_mem_subdifferential` and `VariationalAnalysis.globalDescendingSlope_ne_top_iff_nonempty_subdifferential`: finite global slope characterization of subdifferentiability.
- `VariationalAnalysis.globalDescendingSlope_norm_zero`, `VariationalAnalysis.globalDescendingSlope_norm_of_ne_zero`, `VariationalAnalysis.globalDescendingSlope_abs_one`, `VariationalAnalysis.exists_norm_globalDescendingSlope_eq_one`, `VariationalAnalysis.descendingSlope_cos_zero`, `VariationalAnalysis.globalDescendingSlope_cos_zero_bounds`, `VariationalAnalysis.descendingSlope_cos_zero_lt_globalDescendingSlope`: norm examples and a non-convex example separating local and global descending slopes.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Azé & Corvellec 2004](https://doi.org/10.1051/cocv:2004013), *Characterizations of error bounds for lower semicontinuous functions on metric spaces*


