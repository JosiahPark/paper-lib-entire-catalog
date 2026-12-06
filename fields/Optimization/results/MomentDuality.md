# Moment Duality

Area `PaperLib.Optimization.MomentDuality` of DeepMind's PaperLib: 7 modules, 152 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 26 | Moment Ambiguity Sets, Slater Interiority, and Strong Moment Duality |
| `Compactness` | 23 | Weak Compactness of Moment Ambiguity Sets and Primal Attainment |
| `ExtremePoints` | 21 | Equality-Constrained Moment Sets: Bauer, Douglas, and Karr Extreme-Point Theorems |
| `GelbrichBall` | 8 | Exact Semidefinite Strong Duality for the Gelbrich Covariance Ball |
| `MeanMadBounds` | 44 | Ben–Tal–Hochman Mean–MAD Extremal Bounds on Bounded Intervals |
| `RichterRogosinski` | 12 | Richter–Rogosinski Theorem and Finite-Support Reduction for Moment Ambiguity Sets |
| `SemiInfinite` | 18 | Compact-Domain Semi-Infinite Moment Conic Duality |

### Moment Ambiguity Sets, Slater Interiority, and Strong Moment Duality

`PaperLib.Optimization.MomentDuality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MomentDuality/Basic.lean) · 26 public theorems · 4 definitions · 752 lines

This module develops finite-moment ambiguity sets, moment cones, Slater strict feasibility, weak and strong moment duality with dual attainment, uniform dual multiplier bounds, and non-vacuity / boundary-Slater sharpness witnesses over general measurable spaces:

1. **Moment ambiguity sets**: `Optimization.momentAmbiguitySet`, right-hand-side and support monotonicity, Dirac membership characterization, and bounded-on-support integrability.
2. **Moment Slater condition and moment cones**: `Optimization.IsMomentSlaterPoint`, `Optimization.momentCone`, cone closure under zero, addition, and nonnegative scaling, convexity, and the topological interiority theorem `Optimization.one_prod_mem_interior_momentCone_of_slater` requiring no interiority on the support `S`.
3. **Moment dual objective, weak duality, and strong moment duality**: `Optimization.momentDualObj`, pointwise and minimax weak duality, finite-dimensional convex separation via `Convex.exists_ne_zero_forall_inner_nonneg` yielding dual attainment and zero duality gap (`Optimization.exists_momentDualObj_eq_sSup_integral_of_slater` and `Optimization.sInf_momentDualObj_eq_sSup_integral_of_slater`), uniform dual multiplier bounds under Slater (`Optimization.dual_multiplier_le_of_slater`), and the support-only specialization for empty index types (`Optimization.sSup_integral_isEmpty_eq_sSup_on_support`).
4. **Non-vacuity and sharpness witnesses on `[0, 1]`**: explicit Slater strong duality witness and boundary-Slater failure witness showing `((1 : ℝ), c) ∉ interior (momentCone S g)` when `c = 0`.

**Main declarations**

- `Optimization.momentAmbiguitySet`, `Optimization.momentAmbiguitySet_mono_rhs`, `Optimization.momentAmbiguitySet_mono_support`, `Optimization.dirac_mem_momentAmbiguitySet_iff`, `Optimization.integrable_of_boundedOn_support`.
- `Optimization.IsMomentSlaterPoint`, `Optimization.IsMomentSlaterPoint.mem_momentAmbiguitySet`, `Optimization.momentCone`, `Optimization.zero_mem_momentCone`, `Optimization.add_mem_momentCone`, `Optimization.smul_mem_momentCone`, `Optimization.convex_momentCone`, `Optimization.one_prod_mem_interior_momentCone_of_slater`.
- `Optimization.momentDualObj`, `Optimization.integral_le_momentDualObj`, `Optimization.sSup_integral_le_sInf_momentDualObj`, `Optimization.exists_momentDualObj_eq_sSup_integral_of_slater`, `Optimization.sInf_momentDualObj_eq_sSup_integral_of_slater`, `Optimization.dual_multiplier_le_of_slater`, `Optimization.sSup_integral_isEmpty_eq_sSup_on_support`.
- `Optimization.slater_strong_duality_witness_unitInterval`, `Optimization.boundary_slater_failure_witness_unitInterval`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bertsimas & Popescu 2005](https://doi.org/10.1137/s1052623401399903), *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*; [Nie, Yang, Zhong & Zhou 2022](https://doi.org/10.1007/s10915-022-02063-8), *Distributionally Robust Optimization with Moment Ambiguity Sets*


### Weak Compactness of Moment Ambiguity Sets and Primal Attainment

`PaperLib.Optimization.MomentDuality.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MomentDuality/Compactness.lean) · 23 public theorems · 0 definitions · 979 lines

This module establishes coercivity-based tightness, weak compactness of moment ambiguity sets over closed supports, weak lower and upper semicontinuity of integral functionals under tail domination, and primal attainment of upper semicontinuous expectations:

1. **Coercivity and tightness (`Optimization.isCompact_sublevel_of_tendsto_cocompact`, `Optimization.isTightMeasureSet_of_integral_le`, `Optimization.isClosed_and_isCompact_setOf_integral_le_of_nonneg`)**: cocompact coercivity of a lower semicontinuous Lyapunov function yields compact sublevels, uniform integral bounds yield tightness, and sublevel sets of nonnegative lower semicontinuous moment functionals are weakly closed and weakly compact in `MeasureTheory.ProbabilityMeasure`.
2. **Tail domination and weak semicontinuity (`Optimization.integrable_of_tail_domination`, `Optimization.forall_setIntegral_gt_le_of_tail_domination`, `Optimization.lowerSemicontinuousOn_integral_of_tail`, `Optimization.upperSemicontinuousOn_integral_of_tail`)**: tail domination by a coercive moment function gives uniform tail integrability and weak lower/upper semicontinuity of Bochner integral functionals on weakly bounded sets of probability measures.
3. **Moment ambiguity compactness and primal attainment (`Optimization.isCompact_momentAmbiguitySet_probabilityMeasure`, `Optimization.exists_isMaxOn_integral_momentAmbiguitySet`, `Optimization.exists_isMaxOn_integral_momentAmbiguitySet_of_bound`)**: transferring measures supported on a closed set `S` to `ProbabilityMeasure ↥S` yields weak compactness of `Optimization.momentAmbiguitySet S g c` and attainment of the worst-case expectation.
4. **Unbounded-support witnesses (`Optimization.attainment_witness_sqrt_nonneg`, `Optimization.non_attainment_sharpness_witness_nonneg`)**: positive attainment for `Real.sqrt` on `[0, ∞)` and sharpness failure when strict tail domination `f(a)/a → 0` fails.

**Main declarations**

- `Optimization.isCompact_sublevel_of_tendsto_cocompact`, `Optimization.isCompact_sublevel_on_of_tendsto_cocompact`, `Optimization.isCompact_sublevel_on_of_isClosed`, `Optimization.isTightMeasureSet_of_integral_le`, `Optimization.isClosed_and_isCompact_setOf_integral_le_of_nonneg`.
- `Optimization.integrable_of_tail_domination`, `Optimization.forall_setIntegral_gt_le_of_tail_domination`, `Optimization.lowerSemicontinuousOn_integral_of_tail_subset`, `Optimization.lowerSemicontinuousOn_integral_of_tail`, `Optimization.upperSemicontinuousOn_integral_of_tail_subset`, `Optimization.upperSemicontinuousOn_integral_of_tail`.
- `Optimization.map_subtypeVal_compl_eq_zero`, `Optimization.exists_map_subtypeVal_eq_of_compl_eq_zero`, `Optimization.mem_momentAmbiguitySet_map_subtypeVal_iff`, `Optimization.forall_lt_imp_abs_le_mul_of_tendsto_div`, `Optimization.forall_lt_imp_le_mul_of_tendsto_div`, `Optimization.isCompact_momentAmbiguitySet_probabilityMeasure`, `Optimization.exists_isMaxOn_integral_momentAmbiguitySet`, `Optimization.bddAbove_and_exists_integral_eq_sSup_momentAmbiguitySet`, `Optimization.integrable_of_abs_le_add_sum`, `Optimization.exists_isMaxOn_integral_momentAmbiguitySet_of_bound`.
- `Optimization.attainment_witness_sqrt_nonneg`, `Optimization.non_attainment_sharpness_witness_nonneg`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Equality-Constrained Moment Sets: Bauer, Douglas, and Karr Extreme-Point Theorems

`PaperLib.Optimization.MomentDuality.ExtremePoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MomentDuality/ExtremePoints.lean) · 21 public theorems · 5 definitions · 1,219 lines

This module develops equality-constrained moment sets of finite and probability Borel measures on compact metric spaces and proves the classical extreme-point theorems of Bauer, Douglas, and Karr:

1. **Equality-constrained moment sets and Bauer attainment**: `MeasureTheory.momentMeasureSet` and `MeasureTheory.probMomentSet`, unconditional `ℝ≥0`-convexity, automatic probability normalization under a unit constant constraint, weak closedness and Prokhorov compactness of `probMomentSet`, extreme-point correspondence under `MeasureTheory.ProbabilityMeasure.toWeakDualBCF`, and Bauer attainment of weakly continuous `ℝ≥0`-convex functionals at extreme points (`MeasureTheory.exists_mem_extremePoints_momentMeasureSet_isMaxOn` and `MeasureTheory.exists_mem_extremePoints_momentMeasureSet`).
2. **Douglas's extreme-point theorem**: for a feasible measure `μ ∈ momentMeasureSet f c` on a compact metric Borel space with finitely many continuous moment functions `f : ι → C(Ω, ℝ)`, `μ` is an `ℝ≥0`-extreme point of `momentMeasureSet f c` if and only if `Submodule.span ℝ {ContinuousMap.toLp 1 μ ℝ (f i)}` equals `⊤` in `Lp ℝ 1 μ` (`MeasureTheory.mem_extremePoints_momentMeasureSet_iff_span_toLp_eq_top`), equivalently is dense in `Lp ℝ 1 μ` (`MeasureTheory.mem_extremePoints_momentMeasureSet_iff_dense_span_toLp`).
3. **Karr's extreme-point theorem and `(n + 1)`-point probability realization**: `μ ∈ momentMeasureSet f c` is an `ℝ≥0`-extreme point if and only if `μ.support` is finite with `μ.support.ncard ≤ Fintype.card ι` and the point-evaluation vectors `fun (x : μ.support) (i : ι) ↦ f i x` are `ℝ`-linearly independent (`MeasureTheory.mem_extremePoints_momentMeasureSet_iff`), yielding sparse `(n + 1)`-point probability realizations (`MeasureTheory.exists_isProbabilityMeasure_support_ncard_le_succ_moment_eq` and `MeasureTheory.exists_mem_extremePoints_momentMeasureSet_fin_succ`).
4. **Concrete witnesses on `[0, 1]`**: explicit two-point extreme witness `(1 / 2) • δ_0 + (1 / 2) • δ_1` and three-point non-extreme witness `(1 / 4) • δ_0 + (1 / 2) • δ_{1/2} + (1 / 4) • δ_1` on `Set.Icc (0 : ℝ) 1`.

**Main declarations**

- `MeasureTheory.momentMeasureSet`, `MeasureTheory.probMomentSet`, `MeasureTheory.convex_momentMeasureSet`, `MeasureTheory.isProbabilityMeasure_of_mem_momentMeasureSet`, `MeasureTheory.image_coe_probMomentSet_eq_momentMeasureSet`, `MeasureTheory.isClosed_probMomentSet`, `MeasureTheory.isCompact_probMomentSet`.
- `MeasureTheory.toWeakDualBCF_mem_extremePoints_image_probMomentSet_iff`, `MeasureTheory.exists_mem_extremePoints_momentMeasureSet_isMaxOn`, `MeasureTheory.exists_mem_extremePoints_momentMeasureSet_integral_ge`, `MeasureTheory.exists_mem_extremePoints_momentMeasureSet`.
- `MeasureTheory.mem_extremePoints_momentMeasureSet_iff_span_toLp_eq_top`, `MeasureTheory.mem_extremePoints_momentMeasureSet_iff_dense_span_toLp`.
- `MeasureTheory.mem_extremePoints_momentMeasureSet_iff`, `MeasureTheory.exists_isProbabilityMeasure_support_ncard_le_succ_moment_eq`, `MeasureTheory.exists_mem_extremePoints_momentMeasureSet_fin_succ`.
- `MeasureTheory.twoPoint_mem_extremePoints_momentMeasureSet_unitInterval`, `MeasureTheory.threePoint_notMem_extremePoints_momentMeasureSet_unitInterval`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Karr 1983](https://doi.org/10.1287/moor.8.1.74), *Extreme Points of Certain Sets of Probability Measures, with Applications*; [Krein & Milman 1940](https://doi.org/10.4064/sm-9-1-133-138), *On extreme points of regular convex sets*; [Rogosinski 1958](https://doi.org/10.1098/rspa.1958.0062), *Moments of non-negative mass*


### Exact Semidefinite Strong Duality for the Gelbrich Covariance Ball

`PaperLib.Optimization.MomentDuality.GelbrichBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MomentDuality/GelbrichBall.lean) · 8 public theorems · 1 definitions · 859 lines

Building directly on the canonical covariance Gelbrich ball `MeasureTheory.gelbrichCovBall` (`PaperLib.MeasureTheory.OptimalTransport.GelbrichBall`), this module develops:

1. **Zero-radius singleton collapse, trace attainment, and explicit trace inequality**: `Optimization.mem_gelbrichCovBall_iff_trace`, `Optimization.gelbrichCovBall_zero_eq_singleton`, and `Optimization.exists_mem_gelbrichCovBall_trace_ge` (used for boundedness of compatible ambiguity parameter sets).
2. **Gelbrich LMI dual feasibility and weak duality**: `Optimization.IsGelbrichDualFeasible`, `Optimization.isGelbrichDualFeasible_def`, `Optimization.isGelbrichDualFeasible_iff`, `Optimization.isGelbrichDualFeasible_iff_of_nonempty`, and `Optimization.trace_mul_le_gelbrichCovBallDual`.
3. **Exact Gelbrich semidefinite strong duality for arbitrary PSD centers**: `Optimization.sSup_trace_mul_gelbrichCovBall_eq_sInf_lmi` for every `0 < ε` and arbitrary positive semidefinite `S_hat, Z : Matrix q q ℝ` (including singular `S_hat` and degenerate rank-deficient eigenspaces, where the dual infimum may be attained on the spectral boundary `γ = λ_max(Z)`), proved under standard Lean axioms.

**Main declarations**

- `Optimization.mem_gelbrichCovBall_iff_trace`, `Optimization.gelbrichCovBall_zero_eq_singleton`, `Optimization.exists_mem_gelbrichCovBall_trace_ge`.
- `Optimization.IsGelbrichDualFeasible`, `Optimization.isGelbrichDualFeasible_def`, `Optimization.isGelbrichDualFeasible_iff`, `Optimization.isGelbrichDualFeasible_iff_of_nonempty`.
- `Optimization.trace_mul_le_gelbrichCovBallDual`, `Optimization.sSup_trace_mul_gelbrichCovBall_eq_sInf_lmi`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gelbrich 1990](https://doi.org/10.1002/mana.19901470121), *On a Formula for the L2 Wasserstein Metric between Measures on Euclidean and Hilbert Spaces*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bertsimas & Popescu 2005](https://doi.org/10.1137/s1052623401399903), *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*


### Ben–Tal–Hochman Mean–MAD Extremal Bounds on Bounded Intervals

`PaperLib.Optimization.MomentDuality.MeanMadBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MomentDuality/MeanMadBounds.lean) · 44 public theorems · 3 definitions · 805 lines

This module formalizes the exact moment-ambiguity feasibility characterization and extremal expectation theorem of Ben–Tal and Hochman (1972, Theorem 3) for probability distributions supported on a bounded closed interval `[a, b]` with prescribed mean `μ` and mean absolute deviation (MAD) `σ = ∫ y, |y - μ| ∂Q`:

1. **Mean–MAD ambiguity set and moment integrability**: `Optimization.meanMADAmbiguity`, membership characterization, and automatic `Q`-integrability of the identity, absolute deviation, and positive/negative deviation functions.
2. **Canonical three-point extremal measure**: `Optimization.meanMADWeights` and `Optimization.meanMADThreePointMeasure` supported on `{a, μ, b}` via `MeasureTheory.finiteProbMeasure`, with weight-vector and integration APIs.
3. **Half-deviation identities and feasibility characterization**: every `Q ∈ meanMADAmbiguity` satisfies `∫ y, max (y - μ) 0 ∂Q = σ / 2 = ∫ y, max (μ - y) 0 ∂Q`; for `a < μ < b`, `meanMADAmbiguity a b μ σ` is nonempty if and only if `0 ≤ σ` and `σ / (2 * (μ - a)) + σ / (2 * (b - μ)) ≤ 1`.
4. **Automatic integrability and extremal bounds for concave and convex objectives**: every `ConcaveOn ℝ (Set.Icc a b) g` (without any auxiliary continuity or measurability assumption) is bounded between `min (g a) (g b)` and `2 * g ((a + b) / 2) - min (g a) (g b)` on `Set.Icc a b`, is continuous on `Set.Ioo a b`, and is `Q`-integrable for every finite measure supported on `Set.Icc a b`. Combining its piecewise-affine minorant at `{a, μ, b}` with the half-deviation identities proves that `meanMADThreePointMeasure a b μ σ` minimizes `∫ g ∂Q` over `meanMADAmbiguity a b μ σ` for concave `g` and maximizes `∫ g ∂Q` for convex `g`.
5. **Non-vacuity and sharpness witnesses**: an asymmetric strictly curved witness on `[0, 3]` with `μ = 1`, `σ = 1` separating an interior feasible measure from the extremal three-point optimum, and a sharpness witness at `σ = 3 / 2` where individual side-weight bounds hold yet the combined Ben–Tal–Hochman bound fails and `meanMADAmbiguity 0 3 1 (3 / 2) = ∅`.

**Main declarations**

- `Optimization.meanMADAmbiguity`, `Optimization.meanMADAmbiguity_def`, `Optimization.mem_meanMADAmbiguity_iff`, `Optimization.isProbabilityMeasure_of_mem_meanMADAmbiguity`, `Optimization.compl_Icc_eq_zero_of_mem_meanMADAmbiguity`, `Optimization.integral_id_of_mem_meanMADAmbiguity`, `Optimization.integral_abs_sub_of_mem_meanMADAmbiguity`, `Optimization.integrable_id_of_mem_meanMADAmbiguity`, `Optimization.integrable_abs_sub_of_mem_meanMADAmbiguity`, `Optimization.integrable_max_sub_zero_of_mem_meanMADAmbiguity`, `Optimization.integrable_max_zero_sub_of_mem_meanMADAmbiguity`.
- `Optimization.meanMADWeights`, `Optimization.meanMADWeights_def`, `Optimization.meanMADWeights_apply`, `Optimization.meanMADWeights_zero`, `Optimization.meanMADWeights_one`, `Optimization.meanMADWeights_two`, `Optimization.sum_meanMADWeights`, `Optimization.isWeightVec_meanMADWeights`, `Optimization.meanMADThreePointMeasure`, `Optimization.meanMADThreePointMeasure_def`, `Optimization.meanMADThreePointMeasure_apply`, `Optimization.instIsFiniteMeasureMeanMADThreePointMeasure`, `Optimization.isProbabilityMeasure_meanMADThreePointMeasure`, `Optimization.integral_meanMADThreePointMeasure`.
- `Optimization.integral_max_sub_zero_of_mem_meanMADAmbiguity`, `Optimization.integral_max_zero_sub_of_mem_meanMADAmbiguity`, `Optimization.mad_nonneg_of_mem_meanMADAmbiguity`, `Optimization.mad_weight_sum_le_one_of_mem_meanMADAmbiguity`, `Optimization.mad_feasible_of_mem_meanMADAmbiguity`, `Optimization.meanMADThreePointMeasure_mem_meanMADAmbiguity`, `Optimization.nonempty_meanMADAmbiguity_iff`.
- `Optimization.mem_Icc_of_concaveOn_Icc`, `Optimization.aestronglyMeasurable_of_concaveOn_Icc`, `Optimization.integrable_of_concaveOn_Icc`, `Optimization.integrable_of_convexOn_Icc`, `Optimization.piecewise_affine_le_of_concaveOn_Icc`, `Optimization.le_piecewise_affine_of_convexOn_Icc`, `Optimization.integral_meanMADThreePointMeasure_le_of_concaveOn`, `Optimization.isLeast_integral_meanMADAmbiguity_of_concaveOn`, `Optimization.sInf_integral_meanMADAmbiguity_of_concaveOn`, `Optimization.sInf_integral_meanMADAmbiguity_eq_of_concaveOn`, `Optimization.integral_le_meanMADThreePointMeasure_of_convexOn`, `Optimization.isGreatest_integral_meanMADAmbiguity_of_convexOn`, `Optimization.sSup_integral_meanMADAmbiguity_of_convexOn`, `Optimization.sSup_integral_meanMADAmbiguity_eq_of_convexOn`.
- `Optimization.meanMAD_concave_extremal_witness`, `Optimization.meanMAD_infeasible_excess_mad_witness`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ben-Tal & Hochman 1972](https://doi.org/10.1017/s0021900200036160), *More bounds on the expectation of a convex function of a random variable*; [Bertsimas & Popescu 2005](https://doi.org/10.1137/s1052623401399903), *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*


### Richter–Rogosinski Theorem and Finite-Support Reduction for Moment Ambiguity Sets

`PaperLib.Optimization.MomentDuality.RichterRogosinski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MomentDuality/RichterRogosinski.lean) · 12 public theorems · 0 definitions · 741 lines

Finite-dimensional convex-hull barycenter theory, the Richter–Rogosinski finite-support representation for finitely many generalized moments, simplex equality-LP support reduction, and worst-case expectation reduction over `Optimization.momentAmbiguitySet`:

1. **Convex-hull barycenter and Richter–Rogosinski representation (`MeasureTheory`)**: `MeasureTheory.integral_mem_convexHull_image`, `MeasureTheory.exists_finiteSupport_eq_integral`, `MeasureTheory.exists_weightVec_eq_integral`, and `MeasureTheory.exists_finiteProbMeasure_eq_integral`.
2. **Simplex equality-LP reduction and moment ambiguity reduction (`Optimization`)**: `Optimization.exists_sparse_eq_constraint_simplex`, `Optimization.exists_finiteSupport_momentAmbiguitySet_le`, `Optimization.finiteSupport_iSup_eq_momentAmbiguitySet`, and `Optimization.sSup_integral_momentAmbiguitySet_eq_finiteSupport`.
3. **Non-vacuity and sharpness witnesses**: `Optimization.richterRogosinski_unitInterval_witness` on `[0, 1]` and `Optimization.richterRogosinski_finThree_sharpness_witness` on `Fin 3` (`ι = Fin 2`).

**Main declarations**

- `MeasureTheory.integral_mem_convexHull_image`, `MeasureTheory.exists_finiteSupport_eq_integral`, `MeasureTheory.exists_weightVec_eq_integral`, `MeasureTheory.finiteProbMeasure_compl_eq_zero`, `MeasureTheory.exists_finiteProbMeasure_eq_integral`.
- `Optimization.exists_sparse_eq_constraint_simplex`, `Optimization.finiteProbMeasure_mem_momentAmbiguitySet_iff`, `Optimization.exists_finiteSupport_momentAmbiguitySet_le`, `Optimization.finiteSupport_iSup_eq_momentAmbiguitySet`, `Optimization.sSup_integral_momentAmbiguitySet_eq_finiteSupport`.
- `Optimization.richterRogosinski_unitInterval_witness`, `Optimization.richterRogosinski_finThree_sharpness_witness`.

**Sources**: [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rogosinski 1958](https://doi.org/10.1098/rspa.1958.0062), *Moments of non-negative mass*; [Bertsimas & Popescu 2005](https://doi.org/10.1137/s1052623401399903), *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*; [Karr 1983](https://doi.org/10.1287/moor.8.1.74), *Extreme Points of Certain Sets of Probability Measures, with Applications*


### Compact-Domain Semi-Infinite Moment Conic Duality

`PaperLib.Optimization.MomentDuality.SemiInfinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MomentDuality/SemiInfinite.lean) · 18 public theorems · 5 definitions · 904 lines

This module develops compact-domain semi-infinite moment conic linear programming over finite nonnegative Borel measures on a compact Hausdorff space `T` with finitely many continuous moment functions `g : ι → C(T, ℝ)`:

1. **Primal feasible set and mass normalization**: `Optimization.semiInfiniteMomentPrimal` of finite nonnegative Borel measures `μ : FiniteMeasure T` satisfying `c i ≤ ∫ t, g i t ∂(μ : Measure T)` for all `i`, together with `Optimization.isProbabilityMeasure_of_mem_semiInfiniteMomentPrimal` showing that opposite unit-constant moment pairs force `μ.mass = 1` and `IsProbabilityMeasure (μ : Measure T)`.
2. **Semi-infinite dual feasible set, dual objective, and adjoint operator**: `Optimization.semiInfiniteMomentDual` of nonnegative multipliers `y : ι → ℝ` satisfying `0 ≤ f t - ∑ i, y i * g i t` uniformly on `T`, `Optimization.semiInfiniteMomentDualObj`, and `Optimization.semiInfiniteMomentAdjoint` with `Optimization.integral_semiInfiniteMomentAdjoint`.
3. **Weak duality, weak-star closedness, Prokhorov compactness, and primal attainment**: `Optimization.semiInfiniteMoment_weak_duality`, `Optimization.sSup_semiInfiniteMomentDualObj_le_sInf_integral`, `Optimization.isClosed_semiInfiniteMomentPrimal`, `Optimization.exists_strictNeg_of_neg_const`, `Optimization.exists_mass_le_of_strictNeg`, `Optimization.isCompact_semiInfiniteMomentPrimal`, `Optimization.exists_isLeast_integral_semiInfiniteMomentPrimal`, and `Optimization.semiInfiniteMomentDual_nonempty`.
4. **Strong semi-infinite conic duality without Slater interiority (Shapiro 2000, Corollary 3.1 / Barvinok 2002, §III.3.2)**: `Optimization.sSup_semiInfiniteMomentDualObj_eq_sInf_integral` and its corollary `Optimization.sSup_semiInfiniteMomentDualObj_eq_sInf_integral_of_neg_one`, proved by embedding bounded finite measures into `WeakDual ℝ C(T, ℝ)` and applying Sion's minimax theorem (`Optimization.iSup_iInf_eq_iInf_iSup_of_convexOn_concaveOn`).

**Main declarations**

- `Optimization.semiInfiniteMomentPrimal`, `Optimization.semiInfiniteMomentPrimal_def`, `Optimization.mem_semiInfiniteMomentPrimal_iff`, `Optimization.isProbabilityMeasure_of_mem_semiInfiniteMomentPrimal`.
- `Optimization.semiInfiniteMomentDualObj`, `Optimization.semiInfiniteMomentDualObj_def`, `Optimization.semiInfiniteMomentDualObj_apply`, `Optimization.semiInfiniteMomentDual`, `Optimization.semiInfiniteMomentDual_def`, `Optimization.mem_semiInfiniteMomentDual_iff`, `Optimization.semiInfiniteMomentAdjoint`, `Optimization.semiInfiniteMomentAdjoint_def`, `Optimization.semiInfiniteMomentAdjoint_apply`, `Optimization.integral_semiInfiniteMomentAdjoint`.
- `Optimization.semiInfiniteMoment_weak_duality`, `Optimization.sSup_semiInfiniteMomentDualObj_le_sInf_integral`, `Optimization.isClosed_semiInfiniteMomentPrimal`, `Optimization.exists_strictNeg_of_neg_const`, `Optimization.exists_mass_le_of_strictNeg`, `Optimization.isCompact_semiInfiniteMomentPrimal`, `Optimization.exists_isLeast_integral_semiInfiniteMomentPrimal`, `Optimization.semiInfiniteMomentDual_nonempty`.
- `Optimization.sSup_semiInfiniteMomentDualObj_eq_sInf_integral`, `Optimization.sSup_semiInfiniteMomentDualObj_eq_sInf_integral_of_neg_one`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Hettich & Kortanek 1993](https://doi.org/10.1137/1035089), *Semi-Infinite Programming: Theory, Methods, and Applications*; [Bertsimas & Popescu 2005](https://doi.org/10.1137/s1052623401399903), *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*


