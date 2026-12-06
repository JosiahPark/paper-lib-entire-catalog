# Quasi Fejer

Area `PaperLib.Optimization.QuasiFejer` of DeepMind's PaperLib: 5 modules, 182 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Averaged` | 93 | Averaged, Firmly Nonexpansive, Strictly Quasi-Nonexpansive, and Quasi-Nonexpansive Operators |
| `MetricSubregularity` | 30 | Metric Subregularity, Closed Affine Sets, and Geometric Rate Transfer |
| `ProperDescent` | 10 | Proper-Space Quasi-Fejér Descent Convergence |
| `QuasiFejer` | 19 | Quasi-Fejér Monotonicity, Weak Sequential Cluster Sets, and Opial Convergence |
| `VariableMetric` | 30 | Variable-Metric Quasi-Fejér Monotonicity and Operator Monotone Convergence |

### Averaged, Firmly Nonexpansive, Strictly Quasi-Nonexpansive, and Quasi-Nonexpansive Operators

`PaperLib.Optimization.QuasiFejer.Averaged` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuasiFejer/Averaged.lean) · 93 public theorems · 6 definitions · 1,422 lines

This module develops subset averaged, firmly nonexpansive, strictly quasi-nonexpansive, set-strictly quasi-nonexpansive, and quasi-nonexpansive operators extending `PaperLib.Analysis.FixedPoint.KrasnoselskiiAveraging` and `PaperLib.Analysis.FormalizedPaper.FirmlyNonexpansive` to arbitrary subsets `D : Set E` and the closed endpoint `α ∈ Set.Ioc 0 1`:

- `Optimization.IsQuasiNonexpansiveOn`: subset quasi-nonexpansiveness without assuming `(fixedPointsOn D T).Nonempty`, together with closedness (without continuity of `T`), convexity, and intersection stability of fixed-point loci.
- `Optimization.IsStrictlyQuasiNonexpansiveOn` and `Optimization.IsSetStrictlyQuasiNonexpansiveOn`: strict and set-strict quasi-nonexpansiveness on subsets `D`, together with iterated list composition `Optimization.opCompose`.
- `Optimization.IsFirmlyNonexpansiveOn`: subset firm nonexpansiveness on normed groups, its inner-product, cocoercive, and reflected-nonexpansive characterizations, strict quasi-nonexpansiveness, and equivalence with `(1 / 2)`-averagedness.
- `Optimization.IsAveragedOn`: subset `α`-averagedness for `α ∈ Set.Ioc 0 1`, bridge to `IsAveraged` on `Set.univ` for `α < 1`, affine relaxation invariance under `krasnoselskiiAvg`, full-space decomposition into a `1`-Lipschitz operator, one-step descent inequalities, and weak convergence of Krasnosel'ski\v{\i}--Mann iterations via Groetsch, Browder, and Opial.
- Metric projection firm nonexpansiveness via `Metric.nearestPointProj`, stability under binary and iterated list compositions, finite and summable convex combinations, and concrete separation witnesses.

**Main definitions**

- `Optimization.IsQuasiNonexpansiveOn`, `Optimization.isQuasiNonexpansiveOn_def`, `Optimization.isQuasiNonexpansiveOn_iff`, `Optimization.isQuasiNonexpansiveOn_iff_withoutNonempty`
- `Optimization.IsStrictlyQuasiNonexpansiveOn`, `Optimization.isStrictlyQuasiNonexpansiveOn_def`, `Optimization.isStrictlyQuasiNonexpansiveOn_iff`
- `Optimization.IsSetStrictlyQuasiNonexpansiveOn`, `Optimization.isSetStrictlyQuasiNonexpansiveOn_def`, `Optimization.isSetStrictlyQuasiNonexpansiveOn_iff`
- `Optimization.opCompose`, `Optimization.opCompose_def`, `Optimization.opCompose_nil`, `Optimization.opCompose_cons`, `Optimization.opCompose_singleton`, `Optimization.opCompose_append`
- `Optimization.IsFirmlyNonexpansiveOn`, `Optimization.isFirmlyNonexpansiveOn_def`, `Optimization.isFirmlyNonexpansiveOn_iff`, `Optimization.isFirmlyNonexpansiveOn_iff_norm_sq_add_le`
- `Optimization.IsAveragedOn`, `Optimization.isAveragedOn_def`, `Optimization.isAveragedOn_iff`

**Main results**

- **Quasi-nonexpansive hierarchy and fixed-point loci**: `Optimization.IsQuasiNonexpansiveOn.of_isNonexpansiveOn`, `Optimization.IsQuasiNonexpansiveOn.of_isFirmlyNonexpansiveOn`, `Optimization.IsQuasiNonexpansiveOn.of_isStrictlyQuasiNonexpansiveOn`, `Optimization.IsQuasiNonexpansiveOn.isClosed_fixedPointsOn`, `Optimization.IsQuasiNonexpansiveOn.convex_fixedPointsOn`, `Optimization.IsQuasiNonexpansiveOn.isClosed_iInter_fixedPointsOn`, `Optimization.IsQuasiNonexpansiveOn.convex_iInter_fixedPointsOn`, `Optimization.IsFirmlyNonexpansiveOn.isNonexpansiveOn`, `Optimization.IsFirmlyNonexpansiveOn.isQuasiNonexpansiveOn`, `Optimization.IsFirmlyNonexpansiveOn.isStrictlyQuasiNonexpansiveOn`, `Optimization.IsStrictlyQuasiNonexpansiveOn.isQuasiNonexpansiveOn`, `Optimization.IsStrictlyQuasiNonexpansiveOn.isSetStrictlyQuasiNonexpansiveOn`, `Optimization.IsSetStrictlyQuasiNonexpansiveOn.mono`, `Optimization.isSetStrictlyQuasiNonexpansiveOn_fixedPointsOn_iff`.
- **Firm nonexpansiveness and averaged calculus**: `Optimization.isFirmlyNonexpansiveOn_univ_iff`, `Optimization.isFirmlyNonexpansiveOn_sub_id_iff`, `Optimization.isFirmlyNonexpansiveOn_iff_inner`, `Optimization.isFirmlyNonexpansiveOn_iff_two_smul_sub_id`, `Optimization.isFirmlyNonexpansiveOn_iff_isAveragedOn_half`, `Optimization.isAveragedOn_one_iff`, `Optimization.isAveragedOn_univ_iff_isAveraged`, `Optimization.isAveragedOn_krasnoselskiiAvg_iff`, `Optimization.IsAveragedOn.exists_lipschitzWith_one`, `Optimization.IsAveragedOn.norm_krasnoselskiiAvg_sub_sq_le`, `Optimization.IsAveragedOn.norm_krasnoselskiiAvg_sub_le`, `Optimization.IsAveragedOn.norm_sub_krasnoselskiiAvg_le`, `Optimization.IsAveragedOn.existsUnique_mem_and_tendsto_toWeakSpace_krasnoselskiiMann`.
- **Metric projections, compositions, and convex combinations**: `Optimization.isFirmlyNonexpansiveOn_nearestPointProj`, `Optimization.isFirmlyNonexpansiveOn_univ_nearestPointProj`, `Optimization.mapsTo_nearestPointProj`, `Optimization.fixedPointsOn_nearestPointProj`, `Optimization.isClosed_iInter_fixedPointsOn`, `Optimization.convex_iInter_fixedPointsOn`, `Optimization.convex_iInter_fixedPointsOn_of_isQuasiNonexpansiveOn`, `Optimization.IsNonexpansiveOn.comp`, `Optimization.IsStrictlyQuasiNonexpansiveOn.comp`, `Optimization.fixedPointsOn_opCompose_of_isStrictlyQuasiNonexpansiveOn`, `Optimization.isStrictlyQuasiNonexpansiveOn_opCompose`, `Optimization.fixedPointsOn_sum_smul_eq_biInter_of_isQuasiNonexpansiveOn`, `Optimization.isQuasiNonexpansiveOn_sum_smul`, `Optimization.isSetStrictlyQuasiNonexpansiveOn_sum_smul`, `Optimization.summable_smul_of_isQuasiNonexpansiveOn`, `Optimization.fixedPointsOn_tsum_smul_eq_iInter_of_isQuasiNonexpansiveOn`, `Optimization.isNonexpansiveOn_tsum_smul`, `Optimization.isQuasiNonexpansiveOn_tsum_smul`, `Optimization.isSetStrictlyQuasiNonexpansiveOn_tsum_smul`.
- **Separation witnesses**: `Optimization.not_isQuasiNonexpansiveOn_two_smul`, `Optimization.exists_isAveragedOn_one_not_isFirmlyNonexpansiveOn`, and witnesses on `[-1, 1] ⊆ ℝ`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Opial 1967](https://doi.org/10.1090/s0002-9904-1967-11761-0), *Weak convergence of the sequence of successive approximations for nonexpansive mappings*; [Combettes & Pesquet 2015](https://doi.org/10.1137/140971233), *Stochastic Quasi-Fejér Block-Coordinate Fixed Point Iterations with Random Sweeping*; [Kohsaka & Takahashi 2008](https://doi.org/10.1137/070688717), *Existence and Approximation of Fixed Points of Firmly Nonexpansive-Type Mappings in Banach Spaces*; [Bauschke 1996](https://doi.org/10.1006/jmaa.1996.0308), *The Approximation of Fixed Points of Compositions of Nonexpansive Mappings in Hilbert Space*


### Metric Subregularity, Closed Affine Sets, and Geometric Rate Transfer

`PaperLib.Optimization.QuasiFejer.MetricSubregularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuasiFejer/MetricSubregularity.lean) · 30 public theorems · 5 definitions · 605 lines

This module develops foundational metric-subregularity and Fejér-monotonicity tools for fixed-point and proximal algorithms:

- `VariationalAnalysis.IsMetricallySubregularWithAt`, `VariationalAnalysis.IsMetricallySubregularAt`, and `VariationalAnalysis.subregModulus`: neighborhood and closed-ball characterizations guarding Mathlib's totalized `Metric.infDist · ∅ = 0` convention via explicit nonemptiness `(F x).Nonempty` or `Metric.infEDist`.
- `Optimization.IsAffineSet`: nonempty subsets closed under affine combinations `t • x + (1 - t) • y`, direction submodules, convexity, closedness of the direction when `C` is closed, affine projection additivity `nearestPointProj C (x + v) = nearestPointProj C x + direction.starProjection v`, and invariance of `nearestPointProj C` under Fejér steps (`[BC2017, Proposition 5.9(ii)]`).
- Geometric / R-linear convergence (`Metric.IsFejerMonotone.exists_mem_and_dist_le_two_mul_pow`): tail geometric contraction of `Metric.infDist (x k) C` for a Fejér monotone sequence wrt a nonempty closed set `C` in a complete metric space implies `x k → xHat ∈ C` with quantitative bound `dist (x k) xHat ≤ 2 * μ ^ (k - K) * Metric.infDist (x K) C` (`[BC2017, Theorem 5.12]`).
- Positive and negative witnesses on `ℝ` for metric subregularity.

**Main declarations**

- `VariationalAnalysis.IsMetricallySubregularWithAt`, `VariationalAnalysis.isMetricallySubregularWithAt_def`, `VariationalAnalysis.isMetricallySubregularWithAt_iff`, `VariationalAnalysis.isMetricallySubregularWithAt_iff_closedBall`, `VariationalAnalysis.IsMetricallySubregularWithAt.mono_const`, `VariationalAnalysis.IsMetricallySubregularWithAt.infEDist_le_mul`, `VariationalAnalysis.IsMetricallySubregularAt`, `VariationalAnalysis.isMetricallySubregularAt_def`, `VariationalAnalysis.isMetricallySubregularAt_iff`, `VariationalAnalysis.isMetricallySubregularAt_iff_exists_pos_closedBall`, `VariationalAnalysis.subregModulus`, `VariationalAnalysis.subregModulus_def`, `VariationalAnalysis.subregModulus_le_ofReal`, `VariationalAnalysis.subregModulus_eq_top_iff`, `VariationalAnalysis.subregModulus_lt_top_iff`.
- `Optimization.IsAffineSet`, `Optimization.isAffineSet_def`, `Optimization.isAffineSet_iff`, `Optimization.IsAffineSet.nonempty`, `Optimization.IsAffineSet.convex`, `Optimization.IsAffineSet.direction`, `Optimization.IsAffineSet.mem_direction_iff`, `Optimization.IsAffineSet.isClosed_direction`, `Optimization.IsAffineSet.hasOrthogonalProjection_direction`, `Optimization.IsAffineSet.sub_nearestPointProj_mem_orthogonal`, `Optimization.IsAffineSet.nearestPointProj_add`, `Optimization.IsAffineSet.nearestPointProj_eq_of_dist_le`, `Optimization.IsAffineSet.nearestPointProj_const_of_isFejerMonotone`, `Optimization.IsAffineSet.eq_nearestPointProj_of_isFejerMonotone_of_tendsto_toWeakSpace`.
- `Metric.IsFejerMonotone.exists_mem_and_dist_le_two_mul_pow`, `Metric.IsFejerMonotone.limsup_dist_rpow_inv_le_of_tail_infDist`.
- Separation witnesses: `VariationalAnalysis.isMetricallySubregularAt_zero_fun`, `VariationalAnalysis.not_isMetricallySubregularAt_sq`.

**Sources**: [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Gfrerer 2011](https://doi.org/10.1137/100813415), *First Order and Second Order Characterizations of Metric Subregularity and Calmness of Constraint Set Mappings*; [Zheng & Ng 2010](https://doi.org/10.1137/090772174), *Metric Subregularity and Calmness for Nonconvex Generalized Equations in Banach Spaces*; [Li & Mordukhovich 2012](https://doi.org/10.1137/120864660), *Hölder Metric Subregularity with Applications to Proximal Point Method*


### Proper-Space Quasi-Fejér Descent Convergence

`PaperLib.Optimization.QuasiFejer.ProperDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuasiFejer/ProperDescent.lean) · 10 public theorems · 0 definitions · 631 lines

Reusable convergence theory for deterministic quasi-Fejér descent recurrences on proper metric spaces and proper normed additive commutative groups, building on the deterministic Robbins–Siegmund recurrence theorems re-exported by `PaperLib.Optimization.QuasiFejer.QuasiFejer`:

1. **Subsequence extraction and cluster-point convergence**: extraction of a strictly increasing vanishing subsequence from `¬ Summable a` and `Summable (fun t ↦ a t * g t)` (`Optimization.exists_strictMono_tendsto_zero_of_summable_mul`), and full-sequence convergence from any quasi-Fejér cluster point (`Optimization.tendsto_of_subseq_tendsto_of_quasiFejer`).
2. **Global descent convergence on proper spaces**: global convergence of continuous-objective quasi-Fejér descent iterates to a global minimizer on any proper metric space (`Optimization.tendsto_of_quasiFejer_descent`), together with its squared-norm specialization on proper normed additive commutative groups (`Optimization.tendsto_of_quasiFejer_norm_sq_descent`).
3. **Concrete `[Nontrivial]` witnesses and sharpness counterexamples**: explicit positive witnesses for `f(z) = z ^ 2` on `ℝ` (`Optimization.quasiFejer_descent_real_sq_witness`) and on arbitrary nontrivial proper normed additive commutative groups (`Optimization.exists_quasiFejer_norm_sq_descent_witness`), together with sharpness counterexamples showing failure of convergence when `¬ Summable a` is dropped (`Optimization.quasiFejer_sharpness_summable_step_weights`), when `Summable c` is dropped via bounded oscillation with `c t → 0` (`Optimization.quasiFejer_sharpness_oscillating_nonsummable_error`) or unbounded divergence (`Optimization.quasiFejer_sharpness_divergent_nonsummable_error`), and when `Summable b` is dropped (`Optimization.quasiFejer_sharpness_nonsummable_mult_error`).

**Main declarations**

- `Optimization.exists_strictMono_tendsto_zero_of_summable_mul`
- `Optimization.tendsto_of_subseq_tendsto_of_quasiFejer`
- `Optimization.tendsto_of_quasiFejer_descent`
- `Optimization.tendsto_of_quasiFejer_norm_sq_descent`
- `Optimization.quasiFejer_descent_real_sq_witness`
- `Optimization.exists_quasiFejer_norm_sq_descent_witness`
- `Optimization.quasiFejer_sharpness_summable_step_weights`
- `Optimization.quasiFejer_sharpness_oscillating_nonsummable_error`
- `Optimization.quasiFejer_sharpness_divergent_nonsummable_error`
- `Optimization.quasiFejer_sharpness_nonsummable_mult_error`

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Combettes & Pesquet 2015](https://doi.org/10.1137/140971233), *Stochastic Quasi-Fejér Block-Coordinate Fixed Point Iterations with Random Sweeping*; [Opial 1967](https://doi.org/10.1090/s0002-9904-1967-11761-0), *Weak convergence of the sequence of successive approximations for nonexpansive mappings*


### Quasi-Fejér Monotonicity, Weak Sequential Cluster Sets, and Opial Convergence

`PaperLib.Optimization.QuasiFejer.QuasiFejer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuasiFejer/QuasiFejer.lean) · 19 public theorems · 2 definitions · 387 lines

This module develops weak sequential cluster sets (`Optimization.weakSeqClusterSet`), quasi-Fejér monotone sequences (`Optimization.IsQuasiFejerMonotone`), Opial weak convergence criteria from anchor-distance convergence (`[BC2017, Lemma 2.47]` and `[BC2017, Theorem 5.33]`), and uniform additive quasi-Fejér `Metric.infDist` convergence:

- `Optimization.weakSeqClusterSet`: the set `Ω((x_k))` of all weak sequential cluster points of a sequence `x : ℕ → E`, with shift invariance, boundedness-to-nonemptiness via Eberlein–Šmulian in real Hilbert spaces, and singleton collapse for weakly convergent sequences.
- `Optimization.IsQuasiFejerMonotone`: predicate asserting `∀ z ∈ C, ∃ ε ≥ 0, Summable ε ∧ ∀ k, ‖x (k + 1) - z‖ ^ 2 ≤ ‖x k - z‖ ^ 2 + ε k`, with bridges from `Metric.IsFejerMonotone`, anchor-distance convergence, boundedness, and Opial weak convergence (`weakSeqClusterSet x ⊆ C`).
- `Optimization.existsUnique_mem_and_tendsto_toWeakSpace_of_forall_tendsto_norm_sub`: general Opial criterion establishing boundedness, uniqueness of cluster points in `C`, and weak convergence whenever `‖x_k - z‖` converges for every `z ∈ C` and `weakSeqClusterSet x ⊆ C`.
- `Optimization.exists_tendsto_infDist_of_dist_le_add`: convergence of `Metric.infDist (x k) C` under `z`-uniform additive quasi-Fejér perturbations `dist (x (k + 1)) z ≤ dist (x k) z + η k`.
- Nontrivial separation witnesses separating `Optimization.IsQuasiFejerMonotone` from `Metric.IsFejerMonotone`.

**Main declarations**

- `Optimization.weakSeqClusterSet`, `Optimization.weakSeqClusterSet_def`, `Optimization.mem_weakSeqClusterSet_iff`, `Optimization.weakSeqClusterSet_shift`, `Optimization.weakSeqClusterSet_nonempty_of_isBounded`, `Optimization.weakSeqClusterSet_eq_singleton_of_tendsto_toWeakSpace`.
- `Optimization.IsQuasiFejerMonotone`, `Optimization.isQuasiFejerMonotone_def`, `Optimization.isQuasiFejerMonotone_iff`, `Optimization.isQuasiFejerMonotone_of_isFejerMonotone`, `Optimization.IsQuasiFejerMonotone.mono`, `Optimization.IsQuasiFejerMonotone.exists_tendsto_norm_sub`, `Optimization.IsQuasiFejerMonotone.isBounded_range`.
- `Optimization.isBounded_of_forall_tendsto_norm_sub`, `Optimization.eq_of_mem_weakSeqClusterSet_of_forall_tendsto_norm_sub`, `Optimization.existsUnique_mem_and_tendsto_toWeakSpace_of_forall_tendsto_norm_sub`, `Optimization.exists_mem_and_tendsto_toWeakSpace_iff_weakSeqClusterSet_subset`, `Optimization.IsQuasiFejerMonotone.exists_mem_and_tendsto_toWeakSpace_iff_clusterSet_subset`, `Optimization.exists_tendsto_infDist_of_dist_le_add`.
- Nontrivial witnesses: `Optimization.exists_isQuasiFejerMonotone_not_isFejerMonotone`, `Optimization.not_isQuasiFejerMonotone_natCast_smul`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Combettes & Pesquet 2015](https://doi.org/10.1137/140971233), *Stochastic Quasi-Fejér Block-Coordinate Fixed Point Iterations with Random Sweeping*; [Opial 1967](https://doi.org/10.1090/s0002-9904-1967-11761-0), *Weak convergence of the sequence of successive approximations for nonexpansive mappings*


### Variable-Metric Quasi-Fejér Monotonicity and Operator Monotone Convergence

`PaperLib.Optimization.QuasiFejer.VariableMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuasiFejer/VariableMetric.lean) · 30 public theorems · 3 definitions · 1,405 lines

This module develops Hilbert-space variable-metric quasi-Fejér monotonicity and strong operator convergence tools (Combettes–Vũ 2013):

- **Vigier antitone and quasi-decreasing operator convergence**: exact antitone Loewner convergence for sequences of symmetric bounded linear operators bounded below by `σ • 1`, norm and `MonotoneOperator.IsMetricOperator` preservation under strong operator topology (SOT) limits, and Combettes–Vũ's quasi-decreasing operator convergence theorem when `0 ≤ σ` and `⟪x, M (k + 1) x⟫_ℝ ≤ (1 + η k) * ⟪x, M k x⟫_ℝ` with `0 ≤ η k` and `Summable η`.
- **Variable-metric Opial weak convergence criterion**: boundedness of iterates under coercive metric-norm convergence, cancellation of the quadratic term in difference expansions yielding uniqueness of weak sequential cluster points in `C`, and the full equivalence `(∃ xStar ∈ C, x_k ⇀ xStar) ↔ Optimization.weakSeqClusterSet x ⊆ C`.
- **General-gauge variable-metric quasi-Fejér convergence**: a continuity-free real-analysis lemma extracting convergence of nonnegative sequences from convergence under any strictly increasing coercive gauge `φ : [0, ∞) → ℝ`, the general-gauge quasi-Fejér convergence theorem for arbitrary `φ`, `Optimization.IsVariableMetricQuasiFejer` with full `_def`/`_iff` API, and uniform `MonotoneOperator.metricInfDist` convergence.
- **Domain-authentic witnesses**: a non-antitone quasi-decreasing diagonal sequence on `EuclideanSpace ℝ (Fin 2)` with a variable-metric Fejér sequence that is not Euclidean Fejér monotone, an alternating `EuclideanSpace ℝ (Fin 2)` metric sequence failing SOT convergence and metric-norm convergence, and an `ℓ²(ℕ)` variable-metric Fejér sequence with non-convergent metrics admitting two distinct weak sequential cluster points in `C`.

**Main declarations**

- Loewner and Vigier limits: `Optimization.opNorm_le_of_isMetricOperator`, `Optimization.isMetricOperator_of_opNorm_le`, `Optimization.existsUnique_sotLimit_of_antitone_inner`, `Optimization.opNorm_sotLimit_le_of_forall_opNorm_le`, `Optimization.isMetricOperator_sotLimit_of_forall_isMetricOperator`, `Optimization.existsUnique_sotLimit_of_quasiAntitone_inner`, `Optimization.opNorm_le_exp_tsum_mul_opNorm_zero_of_quasiAntitone`, `Optimization.existsUnique_sotLimit_isMetricOperator_of_quasiAntitone`.
- Variable-metric Opial criterion: `Optimization.tendsto_inner_of_tendsto_toWeakSpace_of_tendsto`, `Optimization.isBounded_of_forall_tendsto_metricNorm_sub`, `Optimization.eq_of_mem_weakSeqClusterSet_of_forall_tendsto_metricNorm_sub`, `Optimization.existsUnique_mem_and_tendsto_toWeakSpace_of_forall_tendsto_metricNorm_sub`, `Optimization.exists_mem_and_tendsto_toWeakSpace_iff_weakSeqClusterSet_subset_of_variableMetric`.
- General-gauge and squared variable-metric quasi-Fejér theory: `Optimization.exists_tendsto_of_tendsto_strictMonoOn`, `Optimization.IsVariableMetricQuasiFejer`, `Optimization.isVariableMetricQuasiFejer_def`, `Optimization.isVariableMetricQuasiFejer_iff`, `Optimization.IsVariableMetricQuasiFejer.mono`, `Optimization.isVariableMetricQuasiFejer_id_of_isQuasiFejerMonotone`, `Optimization.isVariableMetricQuasiFejer_of_step_le`, `Optimization.exists_tendsto_metricNorm_sub_of_gauge_quasiFejer`, `Optimization.isBounded_of_gauge_quasiFejer`, `Optimization.existsUnique_mem_and_tendsto_toWeakSpace_of_gauge_quasiFejer`, `Optimization.exists_mem_and_tendsto_toWeakSpace_iff_clusterSet_subset_of_gauge_quasiFejer`, `Optimization.IsVariableMetricQuasiFejer.exists_tendsto_metricNorm_sub`, `Optimization.IsVariableMetricQuasiFejer.isBounded_range`, `Optimization.IsVariableMetricQuasiFejer.exists_mem_and_tendsto_toWeakSpace_iff_clusterSet_subset` (and `Optimization.exists_tendsto_metricInfDist_of_sq_le`).
- Domain-authentic witnesses: `Optimization.exists_quasiAntitone_isMetricOperator_not_antitone_witness`, `Optimization.exists_alternating_isMetricOperator_not_sot_convergent_witness`, `Optimization.exists_isVariableMetricQuasiFejer_nonunique_weakCluster_without_sotLimit`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Combettes & Vũ 2012](https://doi.org/10.1016/j.na.2012.09.008), *Variable metric quasi-Fejér monotonicity*


