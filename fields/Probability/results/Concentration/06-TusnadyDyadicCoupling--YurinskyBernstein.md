# Concentration — TusnadyDyadicCoupling – YurinskyBernstein

Area `PaperLib.Probability.Concentration` of DeepMind's PaperLib: 414 modules, 8,710 public theorems, 1,222 definitions. This file is part 6 of 6 (26 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TusnadyDyadicCoupling` | 3 | Tusnády Dyadic Coupling and Global Empirical-Bridge Assembly |
| `TusnadyDyadicTree` | 32 | Dyadic Tree Coupling, Multinomial Law, and Uniform Order Statistics |
| `TusnadyPathTail` | 12 | Root-to-Leaf Path Tail Inequalities and Haar Gaussian Array for Tusnády's Coupling |
| `TusnadyQuantile` | 22 | Tusnády's Binomial–Normal Quantile Coupling and Hellinger-Scale MGF Bound |
| `TwoPointDistance` | 44 | Talagrand's Two-Point Distance Inequality and Bernoulli Cube Couplings |
| `TypicalBoundedDifferences` | 21 | Typical Bounded Differences (Warnke's Inequality) |
| `UStatisticHoeffding` | 17 | Hoeffding's Exponential Concentration Inequality for Complete Ordered $U$-Statistics |
| `UniformPermutation` | 17 | Swap-Lipschitz Azuma–Hoeffding Concentration on Uniform Permutations |
| `UniformSmoothChernoff` | 24 | Naor's 2-Smooth Banach Space Chernoff Inequality and Gaussian Sum Bounds |
| `UniformSphere` | 7 | Spherical Lipschitz Concentration and Quadratic-Form Quantile Bounds |
| `UniformSphereExt` | 19 | Sub-Gaussian Concentration on the Unit Sphere |
| `UniformStability` | 6 | Feldman–Vondrák Uniform-Stability Generalization Bounds |
| `UniformSubset` | 30 | Swap-Lipschitz Azuma–Hoeffding Concentration on Uniform Subsets |
| `UniformSubsetHilbert` | 32 | Empirical Mean Concentration on Uniform Subsets in Hilbert Spaces |
| `UnitaryHaarConcentration` | 15 | Concentration of Measure and Haar Expectation on the Unitary Group |
| `VarianceSensitiveBernoulli` | 24 | Variance-Sensitive Bernoulli Bounded-Differences Concentration and Entropy Tail Bounds |
| `VectorBernstein` | 30 | Pinelis–Gross Vector Bernstein Concentration Inequality in Hilbert Spaces |
| `WeaklyCorrelatedSums` | 6 | Bousquet–Klochkov–Zhivotovskiy $L^q$ Concentration for Weakly Correlated Sums |
| `WeightedEmpiricalSupremum` | 17 | Weighted Empirical CDF Supremum Concentration and Maximal Inequalities |
| `Wellner` | 30 | Wellner and van Zuijlen Empirical-Process Inequalities |
| `WithoutReplacement` | 8 | Concentration Inequalities for Sampling Without Replacement |
| `WithoutReplacementMoments` | 11 | Fourth-Moment Anti-Concentration and Without-Replacement Exceeds-Mean Inequalities |
| `WittmannLil/Basic` | 20 | Wittmann's Iterated-Logarithm Scale, Variance Subsequences, and Truncation Bounds |
| `WittmannLil/Lower` | 5 | Esscher Exponential Tilting and Wittmann's Exact Law of the Iterated Logarithm |
| `WittmannLil/Upper` | 4 | Truncated Fuk–Nagaev Concentration and Wittmann's Upper Law of the Iterated Logarithm |
| `YurinskyBernstein` | 34 | Yurinsky's Bernstein Concentration Inequality in Separable Real Hilbert Spaces |

### Tusnády Dyadic Coupling and Global Empirical-Bridge Assembly

`PaperLib.Probability.Concentration.TusnadyDyadicCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/TusnadyDyadicCoupling.lean) · 3 public theorems · 3 definitions · 1,315 lines

Establishes the fixed-`n` KMT exponential tail coupling via Tusnády's dyadic tree and conditional randomization, and assembles a single global probability space carrying an i.i.d. uniform `[0, 1]` sequence `U` and standard real Brownian motions `W n` satisfying the universal `O(log n / √n)` empirical-bridge tail bound over rationals in `[0, 1]`.

**Main declarations**

- `natCons`, `natCons_zero`, `natCons_succ`: sequence cons helper for gluing independent Wiener increments on `[1, ∞)`.
- `tusnady_empirical_bridge_coupling`: global KMT empirical-bridge coupling over rationals in `[0, 1]` with universal constants `C = 2301`, `K = 4 + exp 3 + 6 * exp (1 / 2)`, and `lam = 1 / 1152`.

**Sources**: [Csörgő & Révész 1981](https://doi.org/10.1016/c2013-0-10553-3), *Strong Approximations in Probability and Statistics*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Komlós, Major & Tusnády 1975](https://doi.org/10.1007/bf00533093), *An approximation of partial sums of independent RV'-s, and the sample DF. I*; [Bretagnolle & Massart 1989](https://doi.org/10.1214/aop/1176991506), *Hungarian Constructions from the Nonasymptotic Viewpoint*


### Dyadic Tree Coupling, Multinomial Law, and Uniform Order Statistics

`PaperLib.Probability.Concentration.TusnadyDyadicTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/TusnadyDyadicTree.lean) · 32 public theorems · 15 definitions · 1,254 lines

Flags: 1 formalization caveat

Builds the finite dyadic Schauder expansion, the recursive binomial-quantile dyadic tree on `DyadicIdx L → ℝ`, and the exact i.i.d. uniform `[0, 1]` sample coupled to its leaf counts.

**Main declarations**

- `dyadicMidResidual`, `dyadicLinInterp`, `schauderWeight`, `dyadicBit`, `dyadic_schauder_expansion`: deterministic finite Schauder expansion on `{0, ..., 2^L}`.
- `DyadicIdx`, `dyadicTreeMeasure`, `dyadicTreeCount`, `dyadicLeaves`, `dyadicTreeMeasure_leaves_eq_multinomial`: exact multinomial law of the dyadic tree leaves.
- `uniformFin`, `sortedBin`, `permOfFin`, `dyadicBins`, `hasLaw_dyadicBins`, `dyadicTreeMeasure_leaf_ge_le`, `dyadicUniforms`, `hasLaw_dyadicUniforms`, `dyadicUniforms_empirical_count`: exact i.i.d. uniform `[0, 1]` sample coupled to the tree.

**Sources**: [Csörgő & Révész 1981](https://doi.org/10.1016/c2013-0-10553-3), *Strong Approximations in Probability and Statistics*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Komlós, Major & Tusnády 1975](https://doi.org/10.1007/bf00533093), *An approximation of partial sums of independent RV'-s, and the sample DF. I*; [Bretagnolle & Massart 1989](https://doi.org/10.1214/aop/1176991506), *Hungarian Constructions from the Nonasymptotic Viewpoint*


### Root-to-Leaf Path Tail Inequalities and Haar Gaussian Array for Tusnády's Coupling

`PaperLib.Probability.Concentration.TusnadyPathTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/TusnadyPathTail.lean) · 12 public theorems · 6 definitions · 1,204 lines

Proves the exponential tail bound `4 * exp (-2 * L - y / 288)` for the finite Schauder coupling error along any root-to-leaf path in the depth-`L` dyadic tree, and constructs the i.i.d. standard Gaussian Haar array `haarZ L` on `stdWienerMeasure`.

**Main declarations**

- `pathGaussMeasure`, `pathCount`, `pathProj`, `measurePreserving_pathProj`, `dyadicTreeCount_eq_pathCount`: projection from the full dyadic tree to a single path.
- `dyadic_path_tail`: combined Piece 1 (Tusnády `301 + 36 z^2` error) + Piece 2 (martingale exponential + Hellinger path MGF) tail bound on `pathGaussMeasure L`.
- `dyadic_grid_point_tail`: direct pull-back of `dyadic_path_tail` to `dyadicTreeMeasure L` for any grid point `m < 2^L`.
- `dyadicUnitPt`, `haarZ`, `hasLaw_haarZ`: Haar midpoint residuals on `stdWienerMeasure` form an i.i.d. standard Gaussian array indexed by `DyadicIdx L`.

**Sources**: [Csörgő & Révész 1981](https://doi.org/10.1016/c2013-0-10553-3), *Strong Approximations in Probability and Statistics*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Komlós, Major & Tusnády 1975](https://doi.org/10.1007/bf00533093), *An approximation of partial sums of independent RV'-s, and the sample DF. I*; [Bretagnolle & Massart 1989](https://doi.org/10.1214/aop/1176991506), *Hungarian Constructions from the Nonasymptotic Viewpoint*


### Tusnády's Binomial–Normal Quantile Coupling and Hellinger-Scale MGF Bound

`PaperLib.Probability.Concentration.TusnadyQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/TusnadyQuantile.lean) · 22 public theorems · 3 definitions · 1,485 lines

This module establishes the two one-dimensional binomial–normal estimates needed for the dyadic Komlós–Major–Tusnády (KMT) empirical-bridge coupling:

1. **Deterministic binomial–normal quantile map (`ProbabilityTheory.dyadicSplit`)**: maps a standard normal `z` to the exact `Bin(m, 1/2)` quantile of `Φ(z)` by counting strictly smaller binomial cumulative probabilities, with exact law `Bin(m, 1/2)` under `gaussianReal 0 1` and complement symmetry `m - dyadicSplit m z ~ Bin(m, 1/2)`.
2. **Tusnády's quadratic quantile inequality (`ProbabilityTheory.tusnady_binomial_normal_bound`)**: proves via Robbins' sharp Stirling bounds, an elementary fourth-order binary-entropy comparison, and Riemann–integral matching against the standard Gaussian density that `|dyadicSplit m z - (m / 2 + √m / 2 * z)| ≤ 301 + 36 * z ^ 2` for every `m : ℕ` and `z : ℝ`.
3. **Uniform exponential moment of `(√X - √(m / 2)) ^ 2`** (`ProbabilityTheory.lintegral_exp_sqrt_binomial_sub_le`): combines the exact Hellinger–Bennett comparison `(√(1 + u) - 1) ^ 2 ≤ bennettRate u` with multiplicative Chernoff bounds and layer-cake integration to establish `∫⁻ k, ofReal (exp ((√k - √(m / 2)) ^ 2 / 4)) ∂Bin(m, 1/2) ≤ ofReal (exp 1)` uniformly in `m`.

**Main declarations**

- `ProbabilityTheory.halfUnit`, `ProbabilityTheory.dyadicSplit`, `ProbabilityTheory.dyadicSplit_zero`, `ProbabilityTheory.dyadicSplit_le`, `ProbabilityTheory.measurable_dyadicSplit`
- `ProbabilityTheory.hasLaw_dyadicSplit`, `ProbabilityTheory.hasLaw_sub_dyadicSplit`
- `ProbabilityTheory.tusnady_binomial_normal_bound`
- `ProbabilityTheory.lintegral_exp_sqrt_binomial_sub_le`

**Sources**: [Csörgő & Révész 1981](https://doi.org/10.1016/c2013-0-10553-3), *Strong Approximations in Probability and Statistics*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Komlós, Major & Tusnády 1975](https://doi.org/10.1007/bf00533093), *An approximation of partial sums of independent RV'-s, and the sample DF. I*; [Bretagnolle & Massart 1989](https://doi.org/10.1214/aop/1176991506), *Hungarian Constructions from the Nonasymptotic Viewpoint*


### Talagrand's Two-Point Distance Inequality and Bernoulli Cube Couplings

`PaperLib.Probability.Concentration.TwoPointDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/TwoPointDistance.lean) · 44 public theorems · 5 definitions · 914 lines

Talagrand's two-point disagreement distance on finite product spaces `∀ i : ι, α i`, Talagrand's exponential moment and self-distance tail inequalities on finite products of finite probability spaces, and couplings, monotonicity, and uniform coloring marginals for `p`-biased Bernoulli cubes `ι → Bool`, all proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.twoPointDisagreement`: coordinates on which `x` disagrees with both `y` and `z`.
- `PaperLib.ProbabilityTheory.twoPointDist`: Talagrand's two-point distance from `x` to `(A, B)` in `ℕ∞`.
- `PaperLib.ProbabilityTheory.twoPointSelfDist`: Talagrand's two-point self-distance `twoPointDist x A A`.
- `PaperLib.ProbabilityTheory.bernoulliCubeBitMeasure`: single-bit `p`-biased Bernoulli measure on `Bool`.
- `PaperLib.ProbabilityTheory.bernoulliCubeMeasure`: `p`-biased product measure on `ι → Bool`.

**Main results**

- `PaperLib.ProbabilityTheory.talagrand_twoPoint_exp_moment`, `PaperLib.ProbabilityTheory.talagrand_twoPointSelfDist_tail_prod`, `PaperLib.ProbabilityTheory.talagrand_twoPointSelfDist_tail`: Talagrand's two-point exponential moment and self-distance tail bounds on finite products of finite probability spaces.
- `PaperLib.ProbabilityTheory.isProbabilityMeasure_bernoulliCubeBitMeasure`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_bernoulliCubeMeasure`, `PaperLib.ProbabilityTheory.bernoulliCubeMeasure_real_eq_pBiasedMeasure`, `PaperLib.ProbabilityTheory.bernoulliCubeMeasure_or_prod`, `PaperLib.ProbabilityTheory.bernoulliCubeMeasure_and_prod`, `PaperLib.ProbabilityTheory.bernoulliCubeMeasure_real_mono_of_isUpper`, `PaperLib.ProbabilityTheory.bernoulliCubeMeasure_mono_of_isUpper`, `PaperLib.ProbabilityTheory.uniformColoring_indicator_map_eq_bernoulliCube`: Bernoulli cube probability instances, `p`-biased set-family bridge, union/intersection couplings, stochastic monotonicity on upper sets, and uniform coloring indicator marginals.
- `PaperLib.ProbabilityTheory.twoPointSelfDist_finTwo_zero`: two-point self-distance `0` for an out-of-set point on `Fin 2 → Bool`.
- `PaperLib.ProbabilityTheory.not_talagrand_twoPoint_div_empty`: sharpness counterexample showing that the positivity hypothesis `0 < P.real A` cannot be dropped from the ratio form.

**Sources**: [Talagrand 1995](https://doi.org/10.1007/bf02699376), *Concentration of measure and isoperimetric inequalities in product spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Typical Bounded Differences (Warnke's Inequality)

`PaperLib.Probability.Concentration.TypicalBoundedDifferences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/TypicalBoundedDifferences.lean) · 21 public theorems · 1 definitions · 911 lines

This module develops coordinatewise typical bounded differences relative to a typical event `Γ` on finite dependent products `∀ i : ι, α i` and proves Warnke's typical bounded differences inequality for heterogeneous product probability measures `Measure.pi μ` and mutually independent random variables `iIndepFun W P`.

**Main declarations**

- `ProbabilityTheory.HasTypicalBoundedDifferences`, `ProbabilityTheory.hasTypicalBoundedDifferences_def`, `ProbabilityTheory.hasTypicalBoundedDifferences_iff`, `ProbabilityTheory.hasTypicalBoundedDifferences_iff_update`
- `ProbabilityTheory.HasTypicalBoundedDifferences.comp_piCongrLeft`, `ProbabilityTheory.HasTypicalBoundedDifferences.comp_measurableEquiv_piCongrLeft`, `ProbabilityTheory.HasTypicalBoundedDifferences.mono`, `ProbabilityTheory.HasTypicalBoundedDifferences.add_const`, `ProbabilityTheory.HasTypicalBoundedDifferences.const_add`, `ProbabilityTheory.HasTypicalBoundedDifferences.sub_const`, `ProbabilityTheory.HasTypicalBoundedDifferences.neg`, `ProbabilityTheory.HasTypicalBoundedDifferences.const_mul`, `ProbabilityTheory.HasTypicalBoundedDifferences.of_hasBoundedDifferences`, `ProbabilityTheory.HasTypicalBoundedDifferences.hasBoundedDifferences_max`, `ProbabilityTheory.HasTypicalBoundedDifferences.hasBoundedDifferences_of_le`
- `ProbabilityTheory.HasTypicalBoundedDifferences.measureReal_sub_integral_ge_le`, `ProbabilityTheory.HasTypicalBoundedDifferences.measureReal_sub_integral_le_neg_le`, `ProbabilityTheory.HasTypicalBoundedDifferences.measureReal_abs_sub_integral_ge_le`
- `ProbabilityTheory.iIndepFun.measureReal_ge_add_le_of_typical_bounded_differences`, `ProbabilityTheory.iIndepFun.measureReal_abs_sub_integral_ge_le_of_typical_bounded_differences`
- `ProbabilityTheory.exists_counterexample_typical_bounded_differences_neg_shift`, `ProbabilityTheory.exists_counterexample_typical_bounded_differences_bad_lt_good`

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Warnke 2015](https://doi.org/10.1017/s0963548315000103), *On the Method of Typical Bounded Differences*


### Hoeffding's Exponential Concentration Inequality for Complete Ordered $U$-Statistics

`PaperLib.Probability.Concentration.UStatisticHoeffding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UStatisticHoeffding.lean) · 17 public theorems · 4 definitions · 849 lines

This module establishes Hoeffding's exponential sub-Gaussian moment-generating function bound and finite-sample tail concentration inequalities (Hoeffding 1963, *J. Amer. Statist. Assoc.* 58, Section 5a) for complete ordered $U$-statistics `ProbabilityTheory.orderedUStatistic` of bounded measurable kernels on finite product probability spaces and independent identically distributed random variables.

**Main declarations**

- `ProbabilityTheory.hasSubgaussianMGF_orderedUStatistic_sub_pi`, `ProbabilityTheory.mgf_orderedUStatistic_sub_pi_le`
- `ProbabilityTheory.measureReal_orderedUStatistic_sub_ge_le`, `ProbabilityTheory.measureReal_orderedUStatistic_sub_le_neg_le`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_ge_le`
- `ProbabilityTheory.measureReal_orderedUStatistic_sub_ge_le_guarded`, `ProbabilityTheory.measureReal_orderedUStatistic_sub_le_neg_le_guarded`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_ge_le_guarded`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_ge_le_of_nonneg`
- `ProbabilityTheory.hasSubgaussianMGF_orderedUStatistic_sub_of_iIndepFun`, `ProbabilityTheory.measureReal_orderedUStatistic_sub_ge_le_of_iIndepFun`, `ProbabilityTheory.measureReal_orderedUStatistic_sub_le_neg_le_of_iIndepFun`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_ge_le_of_iIndepFun`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_ge_le_guarded_of_iIndepFun`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_ge_le_of_nonneg_of_iIndepFun`
- `ProbabilityTheory.exists_orderedUStatistic_tail_bound_witness_fin_three`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_const_sub_ge_eq_zero`

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Swap-Lipschitz Azuma–Hoeffding Concentration on Uniform Permutations

`PaperLib.Probability.Concentration.UniformPermutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UniformPermutation.lean) · 17 public theorems · 2 definitions · 604 lines

This module proves finite-sample sub-Gaussian moment-generating bounds and exponential Azuma–Hoeffding tail inequalities for swap-Lipschitz real observables on finite symmetric groups `Equiv.Perm α` under `Equiv.Perm.uniformMeasure α`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Permutation swap-Lipschitz observables (`ProbabilityTheory.IsPermSwapLipschitz`)**: a function `h : Equiv.Perm α → ℝ` is `c`-swap-Lipschitz if `|h (π * Equiv.swap i j) - h π| ≤ c` for all `π : Equiv.Perm α` and `i j : α`, with algebraic closure lemmas, left-swap equivalence (`isPermSwapLipschitz_iff_swap_mul`), and bijection transport (`IsPermSwapLipschitz.permCongr`, `isPermSwapLipschitz_permCongr_iff`).
2. **Coordinate-peeling sub-Gaussian MGF bound (`IsPermSwapLipschitz.perm_mgf_le`)**: via `Equiv.Perm.decomposeFin` and transposition coupling between fibers `{π | π 0 = p}`, `(∑ π : Equiv.Perm α, exp (t * (h π - μ))) / (|α|! : ℝ) ≤ exp (t ^ 2 * |α| * c ^ 2 / 8)`.
3. **One-sided and two-sided Azuma–Hoeffding inequalities on `Equiv.Perm.uniformMeasure α`**: `ProbabilityTheory.perm_azuma_hoeffding_upper`, `ProbabilityTheory.perm_azuma_hoeffding`, and the finite-set ratio forms `perm_finset_azuma_hoeffding_upper` and `perm_finset_azuma_hoeffding`.
4. **Nontrivial witnesses**: fixed-point count on `Equiv.Perm (Fin 3)` giving a positive `2`-swap-Lipschitz witness with explicit mean/tail evaluation and a `1`-swap-Lipschitz refutation.

**Main definitions**

- `ProbabilityTheory.IsPermSwapLipschitz`: the `c`-swap-Lipschitz predicate for real observables on `Equiv.Perm α`.

**Main results**

- `ProbabilityTheory.isPermSwapLipschitz_iff_swap_mul`, `ProbabilityTheory.IsPermSwapLipschitz.permCongr`, `ProbabilityTheory.isPermSwapLipschitz_permCongr_iff`: left-swap equivalence and relabelling invariance.
- `ProbabilityTheory.IsPermSwapLipschitz.perm_mgf_le`: sub-Gaussian moment-generating function bound on `Equiv.Perm α`.
- `ProbabilityTheory.perm_finset_azuma_hoeffding_upper`, `ProbabilityTheory.perm_finset_azuma_hoeffding`, `ProbabilityTheory.perm_azuma_hoeffding_upper`, `ProbabilityTheory.perm_azuma_hoeffding`: one-sided and two-sided Azuma–Hoeffding tail inequalities on uniform permutations.
- `ProbabilityTheory.exists_isPermSwapLipschitz_nontrivial`, `ProbabilityTheory.exists_not_isPermSwapLipschitz_nontrivial`: positive and negative separation witnesses on `Equiv.Perm (Fin 3)`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*


### Naor's 2-Smooth Banach Space Chernoff Inequality and Gaussian Sum Bounds

`PaperLib.Probability.Concentration.UniformSmoothChernoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UniformSmoothChernoff.lean) · 24 public theorems · 1 definitions · 1,442 lines

This module establishes Naor's exponential concentration inequality for sums of independent zero-mean bounded random vectors in a `2`-uniformly smooth real Banach space, together with the associated Rademacher, expectation, and Gaussian sum bounds, reusing `NormedSpace.modulusOfSmoothness` from `PaperLib.Analysis.NormedSpace.UniformSmoothness`.

**Main declarations**

- `ProbabilityTheory.one_fourth_le_of_modulusOfSmoothness_le_sq`: lower bound $1 / 4 \le s$ on nontrivial `2`-smooth real normed spaces.
- `ProbabilityTheory.two_smooth_norm_sq_avg_le`: quadratic norm averaging inequality $(\|x + y\|^2 + \|x - y\|^2) / 2 \le \|x\|^2 + 12 s \|y\|^2$.
- `ProbabilityTheory.smoothExpPot`, `ProbabilityTheory.smoothExpPot_def`, `ProbabilityTheory.convexOn_smoothExpPot`, `ProbabilityTheory.smoothExpPot_avg_le`: the smooth exponential potential $\exp(\sqrt{s^2 + t^2 \|x\|^2})$, its convexity, and its averaging bound.
- `ProbabilityTheory.rademacher_avg_smoothExpPot_le`, `ProbabilityTheory.rademacher_avg_smoothExpPot_le_of_norm_le_one`, `ProbabilityTheory.iIndepFun.integral_smoothExpPot_sum_le`, `ProbabilityTheory.iIndepFun.integral_exp_mul_norm_sum_le`: Rademacher and independent-sum exponential moment bounds.
- `ProbabilityTheory.iIndepFun.measureReal_norm_sum_ge_le_of_modulusOfSmoothness_le_sq`, `ProbabilityTheory.iIndepFun.measureReal_norm_sum_gt_le_of_modulusOfSmoothness_le_sq`, `ProbabilityTheory.iIndepFun.integral_norm_sum_le_of_modulusOfSmoothness_le_sq`: Naor's tail and expectation bounds.
- `ProbabilityTheory.integral_smoothExpPot_add_gaussianReal_le`, `ProbabilityTheory.integral_smoothExpPot_gaussian_sum_le`, `ProbabilityTheory.integral_norm_gaussian_sum_le`, `ProbabilityTheory.integral_norm_gaussian_weighted_sum_le`: Gaussian MGF and expectation bounds.
- `ProbabilityTheory.modulusOfSmoothness_real_le_quarter_sq`, `ProbabilityTheory.sqrt_quarter_lt_integral_norm_gaussian_sum_real`: sharpness on $\mathbb{R}$ and counterexample to the unscaled Gaussian sum expectation bound.

**Sources**: [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Naor 2012](https://doi.org/10.1017/s0963548311000757), *On the Banach-Space-Valued Azuma Inequality and Small-Set Isoperimetry of Alon-Roichman Graphs*; [Pinelis 1994](https://doi.org/10.1214/aop/1176988477), *Optimum Bounds for the Distributions of Martingales in Banach Spaces*


### Spherical Lipschitz Concentration and Quadratic-Form Quantile Bounds

`PaperLib.Probability.Concentration.UniformSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UniformSphere.lean) · 7 public theorems · 0 definitions · 644 lines

On a nontrivial finite-dimensional real inner product space `E` of dimension `d = finrank ℝ E ≥ 1` equipped with the uniform probability measure `TauCeti.Probability.uniformSphereMeasure E`, every `K`-Lipschitz function `f : sphere (0 : E) 1 → ℝ` satisfies sub-Gaussian-type two-sided and upper concentration inequalities around its spherical mean `𝔼 f` with rate `d t² / (128 K²)`.

**Main declarations**

- `ProbabilityTheory.integrable_of_lipschitzWith_uniformSphereMeasure`: compact-sphere integrability of every real-valued Lipschitz function on `sphere (0 : E) 1`.
- `ProbabilityTheory.measureReal_uniformSphereMeasure_abs_sub_integral_ge_le_of_lipschitzWith`, `ProbabilityTheory.measureReal_uniformSphereMeasure_sub_integral_ge_le_of_lipschitzWith`: two-sided and upper-tail Lipschitz concentration inequalities for `uniformSphereMeasure E`.
- `ProbabilityTheory.lipschitzWith_rayleighQuad_uniformSphereMeasure`, `ProbabilityTheory.integral_rayleighQuad_uniformSphereMeasure`, `ProbabilityTheory.measureReal_rayleighQuad_uniformSphereMeasure_ge_le`, `ProbabilityTheory.quantile_rayleighQuad_uniformSphereMeasure_le`: Lipschitz constant, mean, tail bound, and quantile upper bound for `s ↦ ⟪s, G.toEuclideanLin s⟫` on the Euclidean unit sphere.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*


### Sub-Gaussian Concentration on the Unit Sphere

`PaperLib.Probability.Concentration.UniformSphereExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UniformSphereExt.lean) · 19 public theorems · 0 definitions · 641 lines

On a finite-dimensional real inner product space `E` of dimension `d = Module.finrank ℝ E ≥ 2`, this module establishes sharp sub-Gaussian moment-generating function bounds and exponential deviation tails under `TauCeti.Probability.uniformSphereMeasure E` with optimal variance proxy `K ^ 2 / (d - 1)` for `K`-Lipschitz positively `1`-homogeneous observables `f : E → ℝ`:

1. **Gautschi lower bound for the chi radius mean**: for every real degree parameter `k > 1`, the first moment of `chiMeasure k 1` satisfies `√(k - 1) ≤ ∫ r, r ∂chiMeasure k 1`, hence `k - 1 ≤ (∫ r, r ∂chiMeasure k 1) ^ 2`.
2. **Polar Jensen MGF comparison**: on any nontrivial finite-dimensional real inner product space `E`, polar factorization `(sphereDirection e x, ‖x‖) ∼ uniformSphereMeasure E × chiMeasure d 1` under `stdGaussian E` and conditional Jensen's inequality in the radial coordinate bound the centered spherical MGF of `f` at tilt `s` by the centered Gaussian MGF of `f` at tilt `s / c`, where `c = ∫ r, r ∂chiMeasure d 1`.
3. **Sharp `(d - 1)` sub-Gaussian concentration on the unit sphere**: combining polar Jensen comparison with Gross's dimension-free Gaussian logarithmic Sobolev concentration yields `HasSubgaussianMGF (fun u ↦ f u - ∫ v, f v ∂uniformSphereMeasure E) (K ^ 2 / (d - 1))` for every `d ≥ 2`, together with sharp one-sided, two-sided, and mean-threshold tail bounds (handling `K = 0` cleanly without nonzero hypotheses).
4. **Seminorm and linear inner-product specializations**: direct sub-Gaussian MGF and tail bounds for real seminorms `p : Seminorm ℝ E` satisfying `p x ≤ K * ‖x‖` and for centered linear observables `u ↦ ⟪v, (u : E)⟫` (including unit-vector projections `‖v‖ = 1`).
5. **Non-vacuity and dimension-sharpness witnesses**: active two-sided cap probability bounds `0 < P(u₀ ≥ 1 / 2) ≤ exp (-1 / 4) < 1` on `EuclideanSpace ℝ (Fin 3)` and refutation of the `0`-sub-Gaussian collapse at `d = 1` on `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- `ProbabilityTheory.sqrt_sub_one_le_integral_id_chiMeasure`, `ProbabilityTheory.sub_one_le_sq_integral_id_chiMeasure`: sharp Gautschi lower bounds for the first moment of `chiMeasure k 1` (`1 < k`).
- `ProbabilityTheory.integral_exp_mul_sub_integral_uniformSphereMeasure_le_stdGaussian`: polar Jensen MGF comparison between `uniformSphereMeasure E` and `stdGaussian E`.
- `ProbabilityTheory.hasSubgaussianMGF_uniformSphereMeasure_of_posHomog`, `ProbabilityTheory.measureReal_uniformSphereMeasure_sub_integral_ge_le_of_posHomog`, `ProbabilityTheory.measureReal_uniformSphereMeasure_abs_sub_integral_ge_le_of_posHomog`, `ProbabilityTheory.measureReal_uniformSphereMeasure_ge_le_of_integral_le_of_posHomog`, `ProbabilityTheory.measureReal_uniformSphereMeasure_le_le_of_le_integral_of_posHomog`: sharp `(d - 1)` sub-Gaussian MGF and tail inequalities for positively `1`-homogeneous Lipschitz maps.
- `ProbabilityTheory.hasSubgaussianMGF_seminorm_uniformSphereMeasure`, `ProbabilityTheory.measureReal_uniformSphereMeasure_seminorm_sub_integral_ge_le`, `ProbabilityTheory.measureReal_uniformSphereMeasure_abs_seminorm_sub_integral_ge_le`: concentration of bounded seminorms on the unit sphere.
- `ProbabilityTheory.integral_inner_uniformSphereMeasure`, `ProbabilityTheory.hasSubgaussianMGF_inner_uniformSphereMeasure`, `ProbabilityTheory.measureReal_uniformSphereMeasure_inner_ge_le`, `ProbabilityTheory.measureReal_uniformSphereMeasure_abs_inner_ge_le`, `ProbabilityTheory.hasSubgaussianMGF_inner_uniformSphereMeasure_of_norm_eq_one`, `ProbabilityTheory.measureReal_uniformSphereMeasure_inner_ge_le_of_norm_eq_one`, `ProbabilityTheory.measureReal_uniformSphereMeasure_abs_inner_ge_le_of_norm_eq_one`: concentration of linear inner-product observables on the unit sphere.
- `ProbabilityTheory.measureReal_uniformSphereMeasure_eval_fin_three_witness`, `ProbabilityTheory.not_hasSubgaussianMGF_eval_uniformSphereMeasure_fin_one`, `ProbabilityTheory.not_hasSubgaussianMGF_sub_integral_eval_fin_one`: three-dimensional non-vacuity witness and one-dimensional sharpness counterexample.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Milman & Schechtman 1986](https://doi.org/10.1007/bfb0075912), *Asymptotic Theory of Finite Dimensional Normed Spaces*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*


### Feldman–Vondrák Uniform-Stability Generalization Bounds

`PaperLib.Probability.Concentration.UniformStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UniformStability.lean) · 6 public theorems · 2 definitions · 757 lines

This module builds on `PaperLib.Probability.Concentration.WeaklyCorrelatedSums` (the Bousquet–Klochkov–Zhivotovskiy $L^q$ inequality) to formalize the Feldman–Vondrák (2019) high-probability generalization bounds for uniformly stable learning algorithms and observables on finite i.i.d. product probability spaces `Measure.pi (fun _ : Fin N ↦ μ)`:

1. **`fvConst`**: universal constant `2 * (Real.exp 1 * bkzConst * 96 + 2)`.
2. **`feldman_vondrak_uniform_stability`**: for every `N ≥ 1`, jointly measurable `A` with `0 ≤ A x z ≤ U` (`0 < U`) and uniform stability `|A x z - A (Function.update x j y) z| ≤ γ`, and every confidence level `β ∈ Set.Ioo 0 1`, `(Measure.pi fun _ : Fin N ↦ μ).real {x | fvConst * (γ * Real.log N * Real.log (2 * N / β) + U * Real.sqrt (Real.log (2 / β) / N)) ≤ |∫ z, A x z ∂μ - N⁻¹ * ∑ j, A x (x j)|} ≤ β`.
3. **`feldman_vondrak_uniform_stability_half`**: specialization to `β ∈ Set.Ioc 0 (1 / 2]` with `Real.log (N / β)` and `Real.log (1 / β)`.
4. **Non-vacuity and sharpness witnesses**: a nontrivial `Fin 2 → Bool` witness (`U = 1, γ = 1/4`) and a `Fin 3 → Bool` counterexample at `γ = 0` showing that `Real.log (2 / β)` cannot be replaced by `Real.log (1 / β)` near `β = 1` for any universal constant `c > 0`.

**Main declarations**

- `ProbabilityTheory.fvConst`, `ProbabilityTheory.fvConst_def`, `ProbabilityTheory.fvConst_pos`
- `ProbabilityTheory.feldman_vondrak_uniform_stability`
- `ProbabilityTheory.feldman_vondrak_uniform_stability_half`
- `ProbabilityTheory.exists_nontrivial_feldman_vondrak_witness`
- `ProbabilityTheory.exists_uniform_stability_log_one_div_beta_counterexample_near_one`

**Sources**: [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*; [Feldman & Vondrák 2019](https://doi.org/10.48550/arxiv.1902.10710), *High probability generalization bounds for uniformly stable algorithms with nearly optimal rate*; [Bousquet, Klochkov & Zhivotovskiy 2020](https://doi.org/10.17863/cam.60156), *Sharper bounds for uniformly stable algorithms*


### Swap-Lipschitz Azuma–Hoeffding Concentration on Uniform Subsets

`PaperLib.Probability.Concentration.UniformSubset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UniformSubset.lean) · 30 public theorems · 3 definitions · 979 lines

Finite-sample exponential concentration for real-valued observables on uniform fixed-size subsets `A.powersetCard q` and heterogeneous finite products `Fintype.piFinset (fun i : ι ↦ (A i).powersetCard (s i))`, with applications to hypergeometric subset intersections and random induced uniform hypergraphs:

1. **Swap-Lipschitz predicates**: `ProbabilityTheory.IsSwapLipschitz` and `ProbabilityTheory.IsProdSwapLipschitz`, with API lemmas and nontrivial witnesses.
2. **Finite-space Hoeffding lemma**: `ProbabilityTheory.finset_exp_mul_sub_mean_le`, via `Real.exp_mul_le_add_mul` and `TauCeti.Probability.chord_le_exp`.
3. **Uniform-subset & product Azuma–Hoeffding**: `powersetCard_mgf_le`, `powersetCard_azuma_hoeffding_upper`, `powersetCard_azuma_hoeffding`, `piFinset_powersetCard_mgf_le`, `piFinset_powersetCard_azuma_hoeffding_upper`, and `piFinset_powersetCard_azuma_hoeffding`.
4. **Combinatorial applications**: `ProbabilityTheory.powersetCard_card_inter_tail`, `TauCeti.UniformHypergraph.powersetCard_card_edges_induce_tail`, and `TauCeti.UniformHypergraph.pow_div_sub_choose_div_choose_bounds`.

**Main declarations**

- `ProbabilityTheory.IsSwapLipschitz`, `ProbabilityTheory.IsProdSwapLipschitz`
- `ProbabilityTheory.finset_exp_mul_sub_mean_le`
- `ProbabilityTheory.IsSwapLipschitz.powersetCard_mgf_le`, `ProbabilityTheory.powersetCard_azuma_hoeffding_upper`, `ProbabilityTheory.powersetCard_azuma_hoeffding`
- `ProbabilityTheory.IsProdSwapLipschitz.piFinset_powersetCard_mgf_le`, `ProbabilityTheory.piFinset_powersetCard_azuma_hoeffding_upper`, `ProbabilityTheory.piFinset_powersetCard_azuma_hoeffding`
- `ProbabilityTheory.isSwapLipschitz_card_inter`, `ProbabilityTheory.sum_card_inter_powersetCard`, `ProbabilityTheory.powersetCard_card_inter_tail`
- `TauCeti.UniformHypergraph.isSwapLipschitz_card_edges_induce`, `TauCeti.UniformHypergraph.mean_card_edges_induce_powersetCard`, `TauCeti.UniformHypergraph.powersetCard_card_edges_induce_tail`, `TauCeti.UniformHypergraph.pow_div_sub_choose_div_choose_bounds`

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Serfling 1974](https://doi.org/10.1214/aos/1176342611), *Probability Inequalities for the Sum in Sampling without Replacement*


### Empirical Mean Concentration on Uniform Subsets in Hilbert Spaces

`PaperLib.Probability.Concentration.UniformSubsetHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UniformSubsetHilbert.lean) · 32 public theorems · 4 definitions · 959 lines

Flags: 2 formalization caveats

Finite-sample L² expectation bounds, swap-Lipschitz Azuma–Hoeffding exponential concentration, and logarithmic confidence bounds for empirical averages of bounded vectors over uniform fixed-size subsets `A.powersetCard m` in an arbitrary real inner product space (with no separability or completeness assumptions):

1. **Empirical means & sample averages**: `ProbabilityTheory.uniformSubsetMean` and `ProbabilityTheory.uniformSubsetSampleAvg`, with basic linearity, norm, and centering identities.
2. **Expectation & L²/L¹ deviation bounds**: `ProbabilityTheory.sum_powersetCard_sum`, `ProbabilityTheory.sum_powersetCard_sum_smul`, `ProbabilityTheory.sum_powersetCard_norm_sq_sub_mean_le` (variance `≤ C ^ 2 / m` via off-diagonal cancellation), and `ProbabilityTheory.sum_powersetCard_norm_sub_mean_le` (mean deviation `≤ C / √m` via Cauchy–Schwarz).
3. **Swap-Lipschitz & exponential tail bounds**: `ProbabilityTheory.isSwapLipschitz_norm_avg_sub_mean` and `ProbabilityTheory.powersetCard_norm_avg_sub_mean_tail_exp`.
4. **Logarithmic confidence & two-sample product bounds**: `ProbabilityTheory.powersetCard_norm_avg_sub_mean_tail_log_half`, `ProbabilityTheory.powersetCard_norm_avg_sub_mean_tail_log`, and `ProbabilityTheory.prod_powersetCard_norm_avg_sub_mean_tail_log`.
5. **Positive & negative witnesses on `EuclideanSpace ℝ (Fin 2)`**: nontrivial strictly positive and strictly sub-unit tail witnesses (`Fin 4`, `m = 2`), exact L²/L¹ equality tightness (`Fin 2`, `m = 1`), unbounded-vector violation, and zero-draw (`m = 0`) minimax indistinguishability.

**Main declarations**

- `ProbabilityTheory.uniformSubsetMean`, `ProbabilityTheory.uniformSubsetSampleAvg`
- `ProbabilityTheory.sum_powersetCard_sum`, `ProbabilityTheory.sum_powersetCard_sum_smul`, `ProbabilityTheory.sum_powersetCard_sampleAvg`
- `ProbabilityTheory.sum_powersetCard_norm_sq_sub_mean_le`, `ProbabilityTheory.sum_powersetCard_norm_sub_mean_le`
- `ProbabilityTheory.isSwapLipschitz_norm_avg_sub_mean`, `ProbabilityTheory.powersetCard_norm_avg_sub_mean_tail_exp`
- `ProbabilityTheory.powersetCard_norm_avg_sub_mean_tail_log_half`, `ProbabilityTheory.powersetCard_norm_avg_sub_mean_tail_log`, `ProbabilityTheory.prod_powersetCard_norm_avg_sub_mean_tail_log`
- `ProbabilityTheory.exists_powersetCard_norm_avg_sub_mean_tail_nontrivial`, `ProbabilityTheory.exists_prod_powersetCard_norm_avg_sub_mean_tail_log_nontrivial`, `ProbabilityTheory.exists_powersetCard_norm_avg_sub_mean_tail_exp_fails_unbounded`, `ProbabilityTheory.exists_powersetCard_norm_sq_and_l1_eq_tight`, `ProbabilityTheory.exists_zero_draw_indistinguishable`

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*; [Serfling 1974](https://doi.org/10.1214/aos/1176342611), *Probability Inequalities for the Sum in Sampling without Replacement*


### Concentration of Measure and Haar Expectation on the Unitary Group

`PaperLib.Probability.Concentration.UnitaryHaarConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/UnitaryHaarConcentration.lean) · 15 public theorems · 1 definitions · 1,339 lines

This module provides the Frobenius (Hilbert–Schmidt) norm on complex matrices, the exact Haar-measure conjugation expectation $\mathbb{E}[(U A U^*)_{ab}] = \frac{\mathrm{Tr}(A)}{|\iota|} \delta_{ab}$, and unconditional proofs under standard Lean axioms of sub-Gaussian MGF and concentration-of-measure inequalities for Frobenius-Lipschitz functions on the unitary group $\mathsf{U}(\iota)$ (including Meckes 2019, Theorem 5.17), together with base cases and hypothesis-sharpness witnesses.

**Main definitions**

- `PaperLib.Probability.frobeniusNorm`: the Frobenius (Hilbert–Schmidt) norm $\|A\|_{\mathrm{F}} = \sqrt{\sum_{i,j} \|A_{ij}\|^2} = \sqrt{\mathrm{Tr}(A^* A)}$.

**Main results**

- `PaperLib.Probability.haar_expectation_conj_apply`: for any finite nonempty index type `ι`, probability Haar measure `η` on `Matrix.unitaryGroup ι ℂ`, matrix `A`, and indices `a b : ι`, `∫ U, ((U : Matrix ι ι ℂ) * A * (U : Matrix ι ι ℂ)ᴴ) a b ∂η = (A.trace / Fintype.card ι) * (1 : Matrix ι ι ℂ) a b`.
- `PaperLib.Probability.unitaryHaar_mgf_le`: unconditional sub-Gaussian MGF bound $\int \exp(\lambda (f(U) - \int f \, \mathrm{d}\eta)) \, \mathrm{d}\eta(U) \le \exp\bigl((1 + \pi^2 / 8) \lambda^2 \kappa^2 / |\iota|\bigr)$ for Frobenius-$\kappa$-Lipschitz functions on $\mathsf{U}(\iota)$ ($|\iota| \ge 1$).
- `PaperLib.Probability.unitaryHaar_concentration_sharp`: unconditional concentration bound $\eta \{U \mid f(U) - \int f \, \mathrm{d}\eta \ge t\} \le \exp(-|\iota| t^2 / ((4 + \pi^2 / 2) \kappa^2))$.
- `PaperLib.Probability.unitaryHaar_concentration`: unconditional proof under standard Lean axioms of Meckes (2019), Theorem 5.17, p. 159: $\eta \{U \mid f(U) - \int f \, \mathrm{d}\eta \ge t\} \le \exp(-((|\iota| - 2) t^2) / (24 \kappa^2))$.
- `PaperLib.Probability.unitaryHaar_concentration_of_card_le_two`: base case for `Fintype.card ι ≤ 2`.
- `PaperLib.Probability.unitaryHaar_concentration_const`: base case for constant functions.

**Sources**: [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Meckes 2019](https://doi.org/10.1017/9781108303453), *The Random Matrix Theory of the Classical Compact Groups*


### Variance-Sensitive Bernoulli Bounded-Differences Concentration and Entropy Tail Bounds

`PaperLib.Probability.Concentration.VarianceSensitiveBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/VarianceSensitiveBernoulli.lean) · 24 public theorems · 4 definitions · 929 lines

This module develops two foundational probabilistic and information-theoretic estimates under standard Lean axioms:

1. **Variance-sensitive bounded-differences concentration for independent Bernoulli variables** (Alon–Kim–Spencer 1997; Dellamonica–Rödl 2019): if `f : (ι → Bool) → ℝ` changes by at most `c` under any single-coordinate bit flip, and `X : ι → Ω → Bool` are independent `Bernoulli(p)` random variables on a probability space `(Ω, μ)`, then for `σ = √(|ι| c² p (1 - p))` and every `0 < α < 2 σ / c`, $$\mu_{\mathbb{R}}\bigl(|f(X) - \mathbb{E}[f(X)]| \ge \alpha \sigma\bigr) \le 2 e^{-\alpha^2 / 4}.$$ Unlike worst-case McDiarmid/Hoeffding bounds (which scale with `|ι| c²`), the variance proxy `σ² = |ι| c² p (1 - p)` captures the `p (1 - p)` factor for biased coins while remaining valid up to `α < 2 σ / c`.
2. **Quadratic binary-entropy and Hamming-ball volume bounds**: for all `y ∈ [-1/2, 1/2]`, `Real.binEntropy (1 / 2 - y) ≤ Real.log 2 - 2 * y ^ 2` (so in base-`2` bits, `h₂(1 / 2 - y) ≤ 1 - (2 / log 2) y² ≤ 1 - 2 y²`), and for `2 * s ≤ m` with `0 < m`, $$\sum_{j=0}^{s} \binom{m}{j} \le \exp\bigl(m \cdot H_e(s / m)\bigr) = 2^{m \cdot h_2(s / m)}.$$

**Main definitions**

- `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.HasFlipBoundedDiff`: single-coordinate bit-flip bounded differences on `(ι → Bool) → ℝ`.
- `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.bernoulliProdWeight`, `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.bernoulliProdExpect`: product `Bernoulli(p)` mass and expectation on `ι → Bool`.
- `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.binEntropyBits`: binary Shannon entropy in base-`2` bits `Real.binEntropy p / Real.log 2`.

**Main results**

- `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.bernoulliProdExpect_exp_le`: centered MGF bound `𝔼[exp(t (f - 𝔼 f))] ≤ exp(|ι| t² c² p (1 - p))` for `|t| c ≤ 1`.
- `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.bernoulliProd_abs_sub_ge_le`: product-measure two-sided tail bound `2 exp(-α² / 4)` for `0 < α < 2 σ / c`.
- `measureReal_abs_sub_integral_ge_le_of_bernoulli`: general probability-space two-sided tail bound for independent `Bernoulli(p)` coordinates (in `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli`).
- `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.binEntropy_half_sub_le`, `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.binEntropyBits_half_sub_le`: quadratic upper bounds on natural and base-`2` binary entropy around `1 / 2`.
- `PaperLib.ProbabilityTheory.VarianceSensitiveBernoulli.sum_choose_le_two_pow_one_sub_two_sq`: quadratic base-`2` exponential upper bound on truncated binomial sums around `1 / 2`.

**Sources**: [Alon, Kim & Spencer 1997](https://doi.org/10.1007/bf02773639), *Nearly perfect matchings in regular simple hypergraphs*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Pinelis–Gross Vector Bernstein Concentration Inequality in Hilbert Spaces

`PaperLib.Probability.Concentration.VectorBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/VectorBernstein.lean) · 30 public theorems · 0 definitions · 1,067 lines

This module develops, under standard Lean axioms, the Pinelis–Gross vector Bernstein concentration inequality for sums and empirical averages of mutually independent zero-mean bounded random vectors in a separable real Hilbert space, together with single-sample and two-sample empirical average concentration bounds for random vectors bounded in norm by an arbitrary radius `R > 0`:

1. **Convex `1`-Lipschitz single-step MGF bound**: variance contraction, pointwise Jensen upper bound `F (X ω) - E[F(X)] ≤ ‖X ω‖`, and the sharp Bernstein single-step MGF bound `E[exp (l * (F(X) - E[F(X)]))] ≤ exp (l ^ 2 * σ ^ 2 / (2 * (1 - l * μ / 3)))` for `0 ≤ l` with `l * μ < 3`.
2. **Inductive MGF recursion & Hilbert-space `L²` orthogonality**: convexity and `1`-Lipschitzness under partial expectation, general Cauchy–Schwarz inequality `E[‖∑ i ∈ s, X i‖] ≤ √(E[‖∑ i ∈ s, X i‖ ^ 2])` without independence or separability assumptions, Fubini-based inductive MGF recursion for `F (∑ i ∈ s, X i)`, specialization to `F = norm`, exact orthogonality `E[‖∑ i ∈ s, X i‖ ^ 2] = ∑ i ∈ s, E[‖X i‖ ^ 2]`, and `E[‖∑ i ∈ s, X i‖] ≤ √(#s * σ ^ 2)`.
3. **Pinelis–Gross vector Bernstein inequalities**: full-range Bernstein tail bound for all `u ≥ 0`, the quadratic Pinelis–Gross bound for `u * μ ≤ 2 * (#s * σ ^ 2)`, and empirical average bounds for finite sets and `Fin B` batches.
4. **Single-sample & two-sample Hilbert-space empirical average concentration**: single-sample concentration around the Bochner mean and two-sample empirical average difference bounds for arbitrary radius `R > 0` under independent differences, paired independent batches, and separate internal batch independence, together with explicit sample-complexity thresholds at arbitrary failure probability `δ > 0`.

**Main declarations**

- Single-step convex `1`-Lipschitz bounds: `PaperLib.ProbabilityTheory.integral_sub_integral_sq_le_sub_map_zero_sq`, `PaperLib.ProbabilityTheory.integral_sub_integral_sq_le_norm_sq`, `PaperLib.ProbabilityTheory.sub_integral_le_norm_of_convexOn`, `PaperLib.ProbabilityTheory.integral_exp_mul_sub_integral_le`, `PaperLib.ProbabilityTheory.integral_exp_mul_le_exp_add`.
- Inductive MGF & orthogonality: `PaperLib.ProbabilityTheory.convexOn_integral_add`, `PaperLib.ProbabilityTheory.abs_integral_add_sub_le`, `PaperLib.ProbabilityTheory.integral_norm_sum_le_sqrt_integral_norm_sum_sq`, `PaperLib.ProbabilityTheory.IndepFun.integral_exp_mul_add_le`, `PaperLib.ProbabilityTheory.iIndepFun.integral_exp_mul_comp_sum_le`, `PaperLib.ProbabilityTheory.iIndepFun.mgf_norm_sum_sub_integral_le`, `PaperLib.ProbabilityTheory.IndepFun.integral_norm_add_sq_eq`, `PaperLib.ProbabilityTheory.iIndepFun.integral_norm_sum_sq_eq`, `PaperLib.ProbabilityTheory.iIndepFun.integral_norm_sum_sq_le`, `PaperLib.ProbabilityTheory.iIndepFun.integral_norm_sum_le_sqrt`.
- Pinelis–Gross vector Bernstein tail bounds: `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_sum_ge_sqrt_add_le_bernstein`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_sum_ge_sqrt_add_le`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_finset_average_ge_le`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_ge_le`, `PaperLib.ProbabilityTheory.iIndepFun.measure_norm_average_ge_le`.
- Single-sample & two-sample Hilbert concentration: `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_integral_ge_le`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_mean_ge_le`, `PaperLib.ProbabilityTheory.iIndepFun.measure_norm_average_sub_mean_ge_le`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_average_ge_le_exp`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_average_ge_le_exp_of_prod`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_average_ge_le_two_mul_exp`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_mean_ge_le_of_log`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_average_ge_le_of_log`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_average_ge_le_of_prod_of_log`, `PaperLib.ProbabilityTheory.iIndepFun.measureReal_norm_average_sub_average_ge_le_of_indep_of_log`.

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Pinelis 1994](https://doi.org/10.1214/aop/1176988477), *Optimum Bounds for the Distributions of Martingales in Banach Spaces*; [Gross 2011](https://doi.org/10.1109/tit.2011.2104999), *Recovering Low-Rank Matrices From Few Coefficients in Any Basis*


### Bousquet–Klochkov–Zhivotovskiy $L^q$ Concentration for Weakly Correlated Sums

`PaperLib.Probability.Concentration.WeaklyCorrelatedSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/WeaklyCorrelatedSums.lean) · 6 public theorems · 4 definitions · 1,340 lines

This module formalizes the Bousquet–Klochkov–Zhivotovskiy (2020) dyadic block decoupling $L^q$ ($q \ge 2$) concentration inequality for weakly correlated mean-zero sums on finite product probability spaces `Measure.pi (fun _ : Fin N ↦ μ)`:

**Main declarations**

- `ProbabilityTheory.bkzConst`, `ProbabilityTheory.bkzConst_def`, `ProbabilityTheory.bkzConst_pos`
- `ProbabilityTheory.rpow_integral_abs_sum_le_of_coord_mean_zero_bounded_diff`
- `ProbabilityTheory.eLpNorm_sum_le_of_coord_mean_zero_bounded_diff`
- `ProbabilityTheory.measureReal_abs_sum_ge_le_of_coord_mean_zero_bounded_diff`
- `ProbabilityTheory.exists_nontrivial_bkz_witness`: non-vacuity witness on `Fin 2 → Bool`

**Sources**: [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bousquet, Klochkov & Zhivotovskiy 2020](https://doi.org/10.17863/cam.60156), *Sharper bounds for uniformly stable algorithms*


### Weighted Empirical CDF Supremum Concentration and Maximal Inequalities

`PaperLib.Probability.Concentration.WeightedEmpiricalSupremum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/WeightedEmpiricalSupremum.lean) · 17 public theorems · 5 definitions · 913 lines

Reusable, distribution-free concentration and maximal inequalities for suprema of weighted centered empirical indicator processes over `ℝ`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Weighted empirical supremum `PaperLib.ProbabilityTheory.weightedEmpiricalSup`**: `⨆ u : ℝ, |∑ i : κ, w i * ((if X i ω ≤ u then 1 else 0) - cdf (P.map (X i)) u)|`, together with the unweighted prefix version `PaperLib.ProbabilityTheory.empiricalSumSup`.
2. **Right-continuity reduction & measurability**: `weightedEmpiricalSup_eq_iSup_rat` reduces the uncountable supremum over `ℝ` to `ℚ`, yielding Borel measurability `measurable_weightedEmpiricalSup`.
3. **Second-moment, first-moment, and McDiarmid exponential tail bounds**: Combining `integral_sq_iSup_nestedIndicator_le` (via the strictly monotone map `u ↦ ENNReal.ofReal (Real.exp u)`) with `HasBoundedDifferences` yields `∫ Z ^ 2 ≤ 16 * ∑ w_i ^ 2`, `∫ Z ≤ 4 * √(∑ w_i ^ 2)`, and `P.real {4 * √(∑ w_i ^ 2) + ε ≤ Z} ≤ exp (-2 * ε ^ 2 / ∑ w_i ^ 2)` for all `0 ≤ ε`.
4. **Ottaviani maximal inequality and dyadic peeling**: Applying `measureReal_exists_le_norm_sum_ge_two_mul_le` on finite rational exhaustions gives the Ottaviani maximal bound `measureReal_exists_le_weightedEmpiricalSup_ge_ottaviani` and the all-horizon dyadic peeling tail bound `measureReal_exists_ge_div_weightedEmpiricalSup_le`.

**Main definitions**

- `PaperLib.ProbabilityTheory.weightedEmpiricalSup`
- `PaperLib.ProbabilityTheory.empiricalSumSup`

**Main results**

- `PaperLib.ProbabilityTheory.weightedEmpiricalSup_nonneg`, `PaperLib.ProbabilityTheory.weightedEmpiricalSup_le_sum_abs`, `PaperLib.ProbabilityTheory.weightedEmpiricalSup_zero_weights`
- `PaperLib.ProbabilityTheory.weightedEmpiricalSup_eq_iSup_rat`, `PaperLib.ProbabilityTheory.measurable_weightedEmpiricalSup`
- `PaperLib.ProbabilityTheory.integral_sq_weightedEmpiricalSup_le`, `PaperLib.ProbabilityTheory.integral_weightedEmpiricalSup_le`
- `PaperLib.ProbabilityTheory.measureReal_weightedEmpiricalSup_ge_le`
- `PaperLib.ProbabilityTheory.empiricalSumSup_zero`, `PaperLib.ProbabilityTheory.empiricalSumSup_nonneg`, `PaperLib.ProbabilityTheory.empiricalSumSup_le`, `PaperLib.ProbabilityTheory.empiricalSumSup_eq_iSup_rat`, `PaperLib.ProbabilityTheory.measurable_empiricalSumSup`
- `PaperLib.ProbabilityTheory.measureReal_exists_le_weightedEmpiricalSup_ge_ottaviani`, `PaperLib.ProbabilityTheory.measureReal_exists_ge_div_weightedEmpiricalSup_le`

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*


### Wellner and van Zuijlen Empirical-Process Inequalities

`PaperLib.Probability.Concentration.Wellner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/Wellner.lean) · 30 public theorems · 7 definitions · 1,406 lines

Flags: 1 formalization caveat

This module develops the Wellner--Bennett rate function `wellnerH`, its explicit Lambert-$W_0$ inverse `wellnerHInv`, the ratio monotonicity needed for uniform empirical-process envelopes, and three classical maximal inequalities for empirical distribution functions:

1. **Wellner's (1978) maximal inequality** (`wellner_maximal_ineq_superUniform`, `wellner_maximal_ineq`, `wellner_maximal_ineq_le`) via a backward exponential submartingale on finite decreasing grids, Doob's maximal inequality, rational exhaustion, and quantile coupling.
2. **Uniform Wellner inequality** (`uniform_wellner_ineq_superUniform`, `uniform_wellner_ineq`) via dyadic peeling on $[2^{-k}, 2^{-(k-1)}]$ with Basel-normalized failure budgets.
3. **van Zuijlen's (1978) heterogeneous linear-bound inequality** (`van_zuijlen_ineq`, `van_zuijlen_lambertW`) via a Chernoff union bound over count levels $k = 1, \dots, N$ and exact Lambert-$W_0$ calibration.

**Main declarations**

- `ProbabilityTheory.wellnerH`, `ProbabilityTheory.wellnerH_def`, `ProbabilityTheory.wellnerHInv`, `ProbabilityTheory.wellnerHInv_def`: Wellner--Bennett rate function $h(x) = x(\ln x - 1) + 1$ and inverse $h^{-1}(y) = \exp(1 + W_0((y - 1) / e))$.
- `ProbabilityTheory.wellnerH_wellnerHInv`, `ProbabilityTheory.wellnerHInv_wellnerH`, `ProbabilityTheory.strictMonoOn_wellnerH`, `ProbabilityTheory.strictMonoOn_wellnerHInv`, `ProbabilityTheory.monotoneOn_wellnerHInv`, `ProbabilityTheory.measurable_wellnerHInv`: inversion, monotonicity, and measurability API.
- `ProbabilityTheory.strictMonoOn_wellnerH_div`, `ProbabilityTheory.strictAntiOn_wellnerHInv_div`, `ProbabilityTheory.antitoneOn_wellnerHInv_div`, `ProbabilityTheory.mul_wellnerHInv_div_mono`: monotonicity of $x \mapsto h(x)/x$, $z \mapsto h^{-1}(z)/z$, and $u \mapsto u\,h^{-1}(c/u)$.
- `ProbabilityTheory.wellner_maximal_ineq_superUniform`, `ProbabilityTheory.wellner_maximal_ineq`, `ProbabilityTheory.wellner_maximal_ineq_le`: Wellner's maximal inequality.
- `ProbabilityTheory.uniform_wellner_ineq_superUniform`, `ProbabilityTheory.uniform_wellner_ineq`: uniform Wellner upper envelope on $(0, 1]$.
- `ProbabilityTheory.van_zuijlen_ineq`, `ProbabilityTheory.van_zuijlen_lambertW`: van Zuijlen's heterogeneous linear bound and its Lambert-$W_0$ calibration.

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Wellner 1978](https://doi.org/10.1007/bf00635964), *Limit theorems for the ratio of the empirical distribution function to the true distribution function*; [van Zuijlen 1978](https://doi.org/10.1214/aop/1176995571), *Properties of the Empirical Distribution Function for Independent Nonidentically Distributed Random Variables*


### Concentration Inequalities for Sampling Without Replacement

`PaperLib.Probability.Concentration.WithoutReplacement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/WithoutReplacement.lean) · 8 public theorems · 2 definitions · 1,441 lines

This module proves three classical concentration inequalities for finite-population sampling without replacement under standard Lean axioms:

- **Serfling's deviation inequality (1974)** for the average of a sample of size `s` drawn without replacement from a bounded population `x : Fin m → ℝ`;
- **Hoeffding's hypergeometric MGF dominance (1963)** and **Hypergeometric Hoeffding bound**;
- **Chvátal's relative-entropy hypergeometric Chernoff bounds (1979)** on `TauCeti.Probability.hypergeometricMeasure` using `Cslib.Probability.binaryKL`.

**Main definitions**

- `PaperLib.Probability.Concentration.injFin`: the finset of injective maps `Fin s → Fin m` representing ordered samples of size `s` drawn without replacement from `Fin m`.
- `PaperLib.Probability.Concentration.hypergeometricMGF`: the moment generating function of `TauCeti.Probability.hypergeometricMeasure`.

**Main results**

- `PaperLib.Probability.Concentration.serfling_upper_tail_le` and `PaperLib.Probability.Concentration.serfling_two_sided_tail_le`: Serfling's (1974) upper-tail and two-sided deviation bounds for sampling without replacement.
- `PaperLib.Probability.Concentration.hypergeometricMGF_le_binomial`: Hoeffding's (1963) exponential moment bound comparing `hypergeometricMeasure` to the binomial MGF.
- `PaperLib.Probability.Concentration.hypergeometric_upper_tail_le_exp_binaryKL` and `PaperLib.Probability.Concentration.hypergeometric_lower_tail_le_exp_binaryKL`: Chvátal's (1979) relative-entropy hypergeometric tail bounds.
- `PaperLib.Probability.Concentration.hypergeometric_two_sided_tail_le`: the two-sided hypergeometric Hoeffding inequality.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Concentration Inequalities for Sampling Without Replacement. (8 declarations; Hoeffding 1963; Serfling 1974; Chvátal 1979)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Serfling 1974](https://doi.org/10.1214/aos/1176342611), *Probability Inequalities for the Sum in Sampling without Replacement*; [Chvátal 1979](https://doi.org/10.1016/0012-365x(79)90084-0), *The tail of the hypergeometric distribution*


### Fourth-Moment Anti-Concentration and Without-Replacement Exceeds-Mean Inequalities

`PaperLib.Probability.Concentration.WithoutReplacementMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/WithoutReplacementMoments.lean) · 11 public theorems · 0 definitions · 1,142 lines

This module develops fourth-moment anti-concentration bounds for centered random variables, kurtosis bounds for sums of independent bounded centered random variables, finite-population subset-sum moments on `Finset.powersetCard`, Hoeffding's convex comparison of fourth-moment ratios between sampling without replacement and sampling with replacement, and uniform lower bounds on the probability that a without-replacement subset sum of `[0, 1]`-valued numbers exceeds its expectation (or expectation minus one):

1. **Scale-invariant fourth-moment anti-concentration and independent-sum kurtosis**:
- `ProbabilityTheory.measureReal_gt_zero_ge_fourth_moment_ratio`: for centered `X ∈ L^4(μ)` with `0 < ∫ ω, X ω ^ 2 ∂μ`, `(2 * √3 - 3) / (E[X^4] / E[X^2]^2) ≤ μ.real {ω | 0 < X ω}`.
- `ProbabilityTheory.integral_sum_pow_four_le_of_iIndepFun_Icc` and `ProbabilityTheory.fourth_moment_ratio_iid_sum_le`: for mutually independent centered `[-1, 1]`-bounded variables, `E[S^4] ≤ 3 * E[S^2]^2 + E[S^2]` and `E[S^4] / E[S^2]^2 ≤ 3 + 1 / E[S^2]`.
2. **Without-replacement finite-population moments and exceeds-mean bounds**:
- `ProbabilityTheory.powersetCard_sum_mean` and `ProbabilityTheory.powersetCard_sum_variance`: exact mean and variance of `A ↦ ∑ i ∈ A, S i` under `uniformOn (Finset.univ.powersetCard n)`.
- `ProbabilityTheory.withoutReplacement_fourth_moment_ratio_le`: `E[X^4] / E[X^2]^2 ≤ ((N - 1) / (N - n))^2 * (E[Y^4] / E[Y^2]^2)`.
- `ProbabilityTheory.withoutReplacement_sum_gt_mean_prob_ge`: `(2 * √3 - 3) / (12 + 4 / Var[X]) ≤ P(X > E[X])` for `[0, 1]`-valued `S`, `1 ≤ n < N`, and `0 < Var[X]`.
- `ProbabilityTheory.withoutReplacement_sum_gt_mean_sub_one_prob_ge` and `ProbabilityTheory.withoutReplacement_sum_gt_mean_sub_one_prob_gt`: unconditional uniform lower bound `(2 * √3 - 3) / 13 > 357 / 10000` on `P(X > E[X] - 1)` for all `n ≤ N` and `S : Fin N → [0, 1]`.
3. **Concrete `[Nontrivial]` non-vacuity witnesses**: explicit witnesses on `Bool` and `Fin 2`.

**Main declarations**

- `ProbabilityTheory.measureReal_gt_zero_ge_fourth_moment_ratio`
- `ProbabilityTheory.integral_sum_pow_four_le_of_iIndepFun_Icc`
- `ProbabilityTheory.fourth_moment_ratio_iid_sum_le`
- `ProbabilityTheory.powersetCard_sum_mean`
- `ProbabilityTheory.powersetCard_sum_variance`
- `ProbabilityTheory.withoutReplacement_fourth_moment_ratio_le`
- `ProbabilityTheory.withoutReplacement_sum_gt_mean_prob_ge`
- `ProbabilityTheory.withoutReplacement_sum_gt_mean_sub_one_prob_ge`
- `ProbabilityTheory.withoutReplacement_sum_gt_mean_sub_one_prob_gt`
- `ProbabilityTheory.exists_fourth_moment_ratio_witness`
- `ProbabilityTheory.exists_withoutReplacement_exceeds_mean_witness`

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Serfling 1974](https://doi.org/10.1214/aos/1176342611), *Probability Inequalities for the Sum in Sampling without Replacement*


### Wittmann's Iterated-Logarithm Scale, Variance Subsequences, and Truncation Bounds

`PaperLib.Probability.Concentration.WittmannLil.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/WittmannLil/Basic.lean) · 20 public theorems · 2 definitions · 632 lines

Flags: 1 formalization caveat

Foundational definitions and analytic-probabilistic estimates for Wittmann's general law of the iterated logarithm:

1. **Wittmann iterated-logarithm scale**: `ProbabilityTheory.wittmannScale` defining `√(2 * sSq n * log (log (sSq n)))`, together with iterated-logarithm positivity and monotonicity above `exp (exp 1)`.
2. **Cumulative-variance ratio limit and geometric subsequences**: convergence `sSq (n + 1) / sSq n → 1` from `limsup (√(sSq (n + 1)) / √(sSq n)) ≤ 1`, and construction of geometric index subsequences `nSeq k` satisfying `ρ ^ (2 * k) ≤ sSq (nSeq k)` and eventually `sSq (nSeq k) ≤ ρ ^ (2 * k + 1)` and `nSeq k < nSeq (k + 1)`.
3. **Centered closed-ball truncation and block-prefix summability**: `ProbabilityTheory.truncClosedBallCentered` centering `MeasureTheory.truncClosedBall` by its expectation, tail/shift/second-moment/`(2 + α)` moment bounds, summability of block-prefix `(2 + α)` ratios via finite double-sum swapping, and pointwise subsequence scale-ratio comparison.

**Main declarations**

- `ProbabilityTheory.one_lt_log_log_of_exp_exp_one_lt`, `ProbabilityTheory.log_log_mono_of_exp_exp_one_lt`, `ProbabilityTheory.wittmannScale`, `ProbabilityTheory.wittmannScale_def`, `ProbabilityTheory.wittmannScale_zero`, `ProbabilityTheory.wittmannScale_nonneg`, `ProbabilityTheory.wittmannScale_pos_of_exp_exp_one_lt`, `ProbabilityTheory.sq_wittmannScale_of_exp_exp_one_lt`, `ProbabilityTheory.wittmannScale_mono_of_exp_exp_one_lt`, `ProbabilityTheory.monotone_wittmannScale_of_exp_exp_one_lt`.
- `ProbabilityTheory.tendsto_div_succ_of_limsup_sqrt_div_le_one`, `ProbabilityTheory.exists_geometric_subseq_of_tendsto_div_succ`, `ProbabilityTheory.exists_geometric_subseq_of_limsup_sqrt_div_le_one`.
- `ProbabilityTheory.integrable_of_ae_abs_le`, `ProbabilityTheory.truncClosedBallCentered`, `ProbabilityTheory.truncClosedBallCentered_def`, `ProbabilityTheory.truncClosedBallCentered_apply`, `ProbabilityTheory.measurable_truncClosedBallCentered`, `ProbabilityTheory.iIndepFun.truncClosedBallCentered_comp`, `ProbabilityTheory.truncClosedBallCentered_bounds`, `ProbabilityTheory.summable_wittmann_block_prefix_rpow`, `ProbabilityTheory.wittmannScale_subseq_ratio_le`.

**Sources**: [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wittmann 1985](https://doi.org/10.1007/bf00535343), *A general law of iterated logarithm*; [Fuk & Nagaev 1971](https://doi.org/10.1137/1116071), *Probability Inequalities for Sums of Independent Random Variables*; [Hartman & Wintner 1941](https://doi.org/10.2307/2371287), *On the Law of the Iterated Logarithm*


### Esscher Exponential Tilting and Wittmann's Exact Law of the Iterated Logarithm

`PaperLib.Probability.Concentration.WittmannLil.Lower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/WittmannLil/Lower.lean) · 5 public theorems · 0 definitions · 1,283 lines

Esscher exponential tilting, Katz–Petrov lower-tail Gaussian comparison, and Wittmann's exact law of the iterated logarithm:

1. **Esscher exponential tilting and Katz–Petrov lower tail**: tilted coordinate moment bounds `ProbabilityTheory.tilted_coord_moments` for bounded centered real laws under `ν.tilted (t * ·)` (`t * b ≤ 1 / 6`), and the finite-block Esscher–Katz–Petrov lower-tail inequality `ProbabilityTheory.esscher_katz_petrov_finset_lower_bound`.
2. **Wittmann's lower and exact LIL**: combining polynomially decaying truncation levels `u_m = θ(n_{m + 1}) * m ^ (-δ₀)`, Esscher–Katz–Petrov block lower bounds, the pairwise independent second Borel–Cantelli lemma, and the upper Wittmann LIL yields almost surely `limsup ((∑ i < n, X i ω) / wittmannScale sSq n) = 1` and `liminf = -1`.

**Main declarations**

- `ProbabilityTheory.tilted_coord_moments`, `ProbabilityTheory.esscher_katz_petrov_finset_lower_bound`.
- `ProbabilityTheory.iIndepFun.ae_one_le_limsup_sum_div_wittmannScale`, `ProbabilityTheory.iIndepFun.ae_limsup_sum_div_wittmannScale_eq_one`, `ProbabilityTheory.iIndepFun.ae_liminf_sum_div_wittmannScale_eq_neg_one`.

**Sources**: [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wittmann 1985](https://doi.org/10.1007/bf00535343), *A general law of iterated logarithm*; [Katz 1963](https://doi.org/10.1214/aoms/1177704037), *Note on the Berry-Esseen Theorem*; [Petrov 1965](https://doi.org/10.1137/1110033), *On the Probabilities of Large Deviations for Sums of Independent Random Variables*


### Truncated Fuk–Nagaev Concentration and Wittmann's Upper Law of the Iterated Logarithm

`PaperLib.Probability.Concentration.WittmannLil.Upper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/WittmannLil/Upper.lean) · 4 public theorems · 0 definitions · 670 lines

Truncated `(2 + α)` Fuk–Nagaev tail inequalities and Wittmann's general upper law of the iterated logarithm:

1. **Truncated `(2 + α)` Fuk–Nagaev concentration**: one-sided and two-sided exponential-polynomial tail bounds `ProbabilityTheory.measureReal_sum_ge_le_fukNagaev` and `ProbabilityTheory.measureReal_abs_sum_ge_le_fukNagaev` for finite sums of mutually independent, centered real random variables uniformly bounded by `b > 0`.
2. **Wittmann's upper law of the iterated logarithm**: combining closed-ball truncation at level `(1 / 8) * wittmannScale sSq (nSeq k)`, Ottaviani's maximal inequality, the two-sided Fuk–Nagaev bound, geometric subsequence scale-ratio control, and the first Borel–Cantelli lemma yields almost-sure eventual prefix bounds `|∑ i < n, X i ω| ≤ (1 + ε) * wittmannScale sSq n` and `limsup (|∑ i < n, X i ω| / wittmannScale sSq n) ≤ 1`.

**Main declarations**

- `ProbabilityTheory.measureReal_sum_ge_le_fukNagaev`, `ProbabilityTheory.measureReal_abs_sum_ge_le_fukNagaev`.
- `ProbabilityTheory.iIndepFun.ae_eventually_abs_sum_range_le_wittmannScale`, `ProbabilityTheory.iIndepFun.ae_limsup_abs_sum_div_wittmannScale_le_one`.

**Sources**: [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Gut 2013](https://doi.org/10.1007/978-1-4614-4708-5), *Probability: A Graduate Course*; [Wittmann 1985](https://doi.org/10.1007/bf00535343), *A general law of iterated logarithm*; [Fuk & Nagaev 1971](https://doi.org/10.1137/1116071), *Probability Inequalities for Sums of Independent Random Variables*; [Rio 2017](https://doi.org/10.1214/17-ecp57), *About the constants in the Fuk-Nagaev inequalities*


### Yurinsky's Bernstein Concentration Inequality in Separable Real Hilbert Spaces

`PaperLib.Probability.Concentration.YurinskyBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Concentration/YurinskyBernstein.lean) · 34 public theorems · 1 definitions · 1,392 lines

Yurinsky's Bernstein concentration inequality for sums and empirical averages of independent zero-mean random vectors in a separable real Hilbert space under factorial moment growth:

1. **Yurinsky moment condition (`HasYurinskyMoments`)**: factorial moment predicate, stability, scaling, bounded-vector and exponential-tail product bridges, and single-summand MGF remainder bound `∫ (exp (t * ‖X‖) - t * ‖X‖) ≤ 1 + σ ^ 2 * t ^ 2 / (2 * (1 - t * L))`.
2. **Smooth regularized hyperbolic cosine inequality (`cosh_sqrt_norm_add_sq_le`)**: second-order Taylor integral bound for `s ↦ cosh (t * √(‖x + s • y‖ ^ 2 + ε ^ 2))`.
3. **Inductive MGF bounds for independent Hilbert sums**: Fubini induction on `ε > 0` and `ε → 0⁺` for `cosh (t * ‖∑ X_i‖)` and `exp (t * ‖∑ X_i‖)`.
4. **Yurinsky's Bernstein tail and quantile inequalities**: sum tail, `2 L log (2/δ) + √(2 V log (2/δ))` quantile and `1 - δ` bounds, and empirical average forms.
5. **Non-vacuity and sharpness witnesses**: unbounded Laplace-scaled orthonormal vectors on `EuclideanSpace ℝ (Fin 2)` and a nonzero-mean sharpness counterexample.

**Main declarations**

- `ProbabilityTheory.HasYurinskyMoments`, `ProbabilityTheory.hasYurinskyMoments_def`, `ProbabilityTheory.hasYurinskyMoments_iff`, `ProbabilityTheory.HasYurinskyMoments.integral_exp_sub_one_sub_le`, `ProbabilityTheory.HasYurinskyMoments.integral_exp_sub_le_exp`, `ProbabilityTheory.hasYurinskyMoments_of_ae_norm_le`, `ProbabilityTheory.hasYurinskyMoments_of_exp_bound`.
- `ProbabilityTheory.cosh_sqrt_norm_add_sq_le`.
- `ProbabilityTheory.iIndepFun.integral_cosh_mul_norm_sum_le_yurinsky`, `ProbabilityTheory.iIndepFun.integral_exp_mul_norm_sum_le_yurinsky`.
- `ProbabilityTheory.iIndepFun.measureReal_norm_sum_ge_le_yurinsky`, `ProbabilityTheory.iIndepFun.measureReal_norm_sum_ge_quantile_le_yurinsky`, `ProbabilityTheory.iIndepFun.measureReal_norm_sum_gt_quantile_le_yurinsky`, `ProbabilityTheory.iIndepFun.one_sub_le_measureReal_norm_sum_lt_quantile_yurinsky`, `ProbabilityTheory.iIndepFun.one_sub_le_measureReal_norm_sum_le_quantile_yurinsky`, `ProbabilityTheory.iIndepFun.measureReal_norm_finset_average_ge_le_yurinsky`, `ProbabilityTheory.iIndepFun.measureReal_norm_average_ge_le_yurinsky`, `ProbabilityTheory.iIndepFun.measureReal_norm_average_ge_quantile_le_yurinsky`, `ProbabilityTheory.iIndepFun.one_sub_le_measureReal_norm_average_lt_quantile_yurinsky`.
- `ProbabilityTheory.exists_nontrivial_yurinskyBernstein_witness`, `ProbabilityTheory.exists_nontrivial_yurinskyBernstein_nonzero_mean_witness`.

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Yurinskii 1976](https://doi.org/10.1016/0047-259x(76)90001-4), *Exponential inequalities for sums of random vectors*


