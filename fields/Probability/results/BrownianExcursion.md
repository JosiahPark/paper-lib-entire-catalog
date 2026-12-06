# Brownian Excursion

Area `PaperLib.Probability.BrownianExcursion` of DeepMind's PaperLib: 3 modules, 131 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CatalanLimit` | 16 | Aldous–Marckert–Mokkadem Catalan Inorder Excursion Limit and Moment Transfers |
| `ContinuumRandomTree` | 61 | Continuum Random Tree and Snake Planar Map Metric Quotients |
| `Defs` | 54 | Standard Unit-Duration Brownian Excursion and Discrete Catalan Tree Excursions |

### Aldous–Marckert–Mokkadem Catalan Inorder Excursion Limit and Moment Transfers

`PaperLib.Probability.BrownianExcursion.CatalanLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianExcursion/CatalanLimit.lean) · 16 public theorems · 0 definitions · 661 lines

This module proves the canonical Aldous–Marckert–Mokkadem Brownian excursion invariance principle and Flajolet–Odlyzko uniform supremum-moment bounds for uniformly chosen Catalan binary trees (`ProbabilityTheory.aldous_catalan_inorderExcursion_limit`) under standard Lean axioms, develops its continuous-mapping and polynomial-growth moment-convergence corollaries, and establishes base-case and hypothesis-sharpness witnesses:

1. **Base cases and sharpness counterexamples (under standard Lean axioms)**:
- *Discrete origin base case* (`uniformCatalanTreeMeasure_zero_eq_diracProba`): at `n = 0`, `uniformCatalanTreeMeasure 0 = diracProba 0`.
- *Unconditional first-moment area base case* (`tendsto_integral_doubledArea_uniformCatalanTreeMeasure_eq`): the expected doubled discrete excursion area under `uniformCatalanTreeMeasure n` converges as `n → ∞` to the exact expected doubled area under `stdBrownianExcursionMeasure` (both equal to `√(π / 2)`).
- *Sharpness of uniform sampling* (`not_exists_norm_leftComb_normalizedInorderExcursion_le`, `not_tendsto_diracProba_leftComb_stdBrownianExcursionMeasure`): deterministic extremal trees `BinaryTree.leftComb n ∈ BinaryTree.treesOfNumNodesEq n` violate both uniform moment boundedness (`‖e_n‖ → +∞`) and weak convergence (`diracProba e_n ↛ stdBrownianExcursionMeasure`).
- *Sharpness of three-dimensional Bessel conditioning* (`stdBrownianBridgeMeasure_ne_stdBrownianExcursionMeasure`, `map_abs_stdBrownianBridgeMeasure_ne_stdBrownianExcursionMeasure`): neither the 1D Brownian bridge nor the reflected 1D Brownian bridge `|B|` equals `stdBrownianExcursionMeasure` (midpoint second moment `1 / 4` versus `3 / 4`).
2. **Main theorem (`ProbabilityTheory.aldous_catalan_inorderExcursion_limit`)**: weak convergence `uniformCatalanTreeMeasure n → stdBrownianExcursionMeasure` in `ProbabilityMeasure C(unitInterval, ℝ)` together with uniform bounds on `∫ e, ‖e‖ ^ p ∂uniformCatalanTreeMeasure n` across all `n : ℕ` for each `p : ℕ`, proved from the Łukasiewicz/Vervaat bijection, Gaussian tail bounds, Dyck excursion local limit theorem, tightness, and left–right depth balance in `PaperLib.Probability.BrownianMotion.BrownianExcursion.CatalanCoupling`.
3. **Continuous-mapping and polynomial-growth moment transfers**:
- `tendsto_integral_of_tendsto_and_uniform_norm_pow`: bounded-clamping transfer showing that weak convergence of probability measures plus uniform bounds on `(2 * p)`-th norm moments implies convergence of `∫ F ∂μ_n → ∫ F ∂μ` for every continuous `F` of polynomial growth `|F x| ≤ C₀ * (1 + ‖x‖ ^ p)`.
- Direct consequences: `tendsto_uniformCatalanTreeMeasure`, `exists_integral_norm_pow_uniformCatalanTreeMeasure_le`, `tendsto_map_continuous_uniformCatalanTreeMeasure`, `tendsto_integral_of_continuous_polynomialGrowth`, `tendsto_integral_norm_pow_uniformCatalanTreeMeasure`, and `tendsto_integral_doubledArea_pow_uniformCatalanTreeMeasure`.

**Main declarations**

- `ProbabilityTheory.uniformCatalanTreeMeasure_zero_eq_diracProba`, `ProbabilityTheory.tendsto_integral_doubledArea_uniformCatalanTreeMeasure_eq`, `BinaryTree.norm_leftComb_normalizedInorderExcursion`, `BinaryTree.tendsto_norm_leftComb_normalizedInorderExcursion_atTop`, `ProbabilityTheory.not_exists_norm_leftComb_normalizedInorderExcursion_le`, `ProbabilityTheory.not_tendsto_diracProba_leftComb_stdBrownianExcursionMeasure`, `ProbabilityTheory.stdBrownianBridgeMeasure_ne_stdBrownianExcursionMeasure`, `ProbabilityTheory.map_abs_stdBrownianBridgeMeasure_ne_stdBrownianExcursionMeasure`.
- `ProbabilityTheory.aldous_catalan_inorderExcursion_limit`.
- `ProbabilityTheory.tendsto_integral_of_tendsto_and_uniform_norm_pow`.
- `ProbabilityTheory.tendsto_uniformCatalanTreeMeasure`, `ProbabilityTheory.exists_integral_norm_pow_uniformCatalanTreeMeasure_le`, `ProbabilityTheory.tendsto_map_continuous_uniformCatalanTreeMeasure`, `ProbabilityTheory.tendsto_integral_of_continuous_polynomialGrowth`, `ProbabilityTheory.tendsto_integral_norm_pow_uniformCatalanTreeMeasure`, `ProbabilityTheory.tendsto_integral_doubledArea_pow_uniformCatalanTreeMeasure`.

**Literature-linked results**

- *theorem, exact match* — Formal proof under standard Lean axioms of the Aldous-Marckert-Mokkadem weak convergence of normalized Catalan inorder excursions to the standard Brownian excursion together with Flajolet-Odlyzko uniform supremum-moment bounds. (1 declaration; Aldous 1991; Aldous 1993; Marckert & Mokkadem 2003; Flajolet & Odlyzko 1982)
- *theorem, close match* — Weak invariance principle, uniform moment bounds, polynomial-growth moment convergence for excursion norms and areas, and left-comb counterexample. (6 declarations; Aldous 1993; Marckert & Mokkadem 2003; Takács 1991; Billingsley 1999)

**Sources**: [Aldous 1991](https://doi.org/10.1214/aop/1176990534), *The Continuum Random Tree. I*; [Aldous 1993](https://doi.org/10.1214/aop/1176989404), *The Continuum Random Tree III*; [Marckert & Mokkadem 2003](https://doi.org/10.1214/aop/1055425793), *The depth first processes of Galton-Watson trees converge to the same Brownian excursion*; [Flajolet & Odlyzko 1982](https://doi.org/10.1016/0022-0000(82)90004-6), *The average height of binary trees and other simple trees*; [Takács 1991](https://doi.org/10.1017/s0001867800023739), *A Bernoulli excursion and its various applications*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Continuum Random Tree and Snake Planar Map Metric Quotients

`PaperLib.Probability.BrownianExcursion.ContinuumRandomTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianExcursion/ContinuumRandomTree.lean) · 61 public theorems · 17 definitions · 900 lines

This module constructs (under standard Lean axioms) the compact metric measure spaces encoded by continuous excursion contours and tree-compatible snake labels on `[0, a]`:

1. **Contour tree pseudometric and continuum tree quotient (`ProbabilityTheory.contourTreeDist`, `ProbabilityTheory.ContourPoint`, `ProbabilityTheory.ContinuumTree`)**: given `e : C(Icc (0 : ℝ) a, ℝ)`, the contour pseudometric `d_e(x, y) = e(x) + e(y) - 2 inf_{r ∈ uIcc x y} e(r)` satisfies reflexivity, symmetry, non-negativity, scaling homogeneity, and the triangle inequality unconditionally, endowing `ContinuumTree a e := SeparationQuotient (ContourPoint a e)` with `MetricSpace` and `CompactSpace` instances together with the Borel pushforward continuum measure `ProbabilityTheory.continuumTreeMeasure` of total mass `ENNReal.ofReal a`.
2. **Cyclic chordal pre-distance and Brownian-snake planar map quotient (`ProbabilityTheory.snakeCyclicDist`, `ProbabilityTheory.snakeTreePreDist`, `ProbabilityTheory.snakeChainDist`, `ProbabilityTheory.SnakeMapPoint`, `ProbabilityTheory.SnakePlanarMap`)**: the cyclic interval pre-distance `d°_Y(x, y) = Y(x) + Y(y) - 2 max(inf_{uIcc x y} Y, inf_{cyclicOuterSubArc x y} Y)`, its tree-quotient infimum `d°_T`, and its finite-chain quotient pseudometric `d`, endowing `SnakePlanarMap a e Y := SeparationQuotient (SnakeMapPoint a e Y)` with `MetricSpace` and `CompactSpace` instances and Borel pushforward area measure `ProbabilityTheory.snakePlanarMeasure` of total mass `ENNReal.ofReal a`.
3. **Cactus lower bound, geodesic root distance identity, and diameter bounds (`ProbabilityTheory.IsTreeCompatibleLabel`, `ProbabilityTheory.abs_sub_le_dist_snakePlanarQuot`, `ProbabilityTheory.dist_snakePlanarQuot_of_isMinOn`, `ProbabilityTheory.diam_snakePlanarMap_le_four_mul_norm`)**: for any tree-compatible label `Y`, `|Y(x) - Y(y)| ≤ d(ρ(x), ρ(y))` (Cactus bound), exact geodesic distance `d(ρ(x), ρ(x*)) = Y(x) - Y(x*)` to any global minimum `x*` of `Y`, diameter bounds `diam ≤ 2 (sup Y - inf Y) ≤ 4 ‖Y‖`, and a non-degenerate positive-diameter witness on `unitInterval` paired with an incompatibility sharpness counterexample.

**Main declarations**

- `ProbabilityTheory.contourTreeDist`, `ProbabilityTheory.ContourPoint`, `ProbabilityTheory.ContinuumTree`, `ProbabilityTheory.contourTreeQuot`, `ProbabilityTheory.continuumTreeMeasure`, `ProbabilityTheory.continuumTreeMeasure_univ`.
- `ProbabilityTheory.cyclicOuterSubArc`, `ProbabilityTheory.snakeCyclicDist`, `ProbabilityTheory.snakeTreePreDist`, `ProbabilityTheory.snakeChainSum`, `ProbabilityTheory.snakeChainDist`, `ProbabilityTheory.SnakeMapPoint`, `ProbabilityTheory.SnakePlanarMap`, `ProbabilityTheory.snakePlanarQuot`, `ProbabilityTheory.snakePlanarMeasure`, `ProbabilityTheory.snakePlanarMeasure_univ`.
- `ProbabilityTheory.IsTreeCompatibleLabel`, `ProbabilityTheory.isTreeCompatibleLabel_self`, `ProbabilityTheory.abs_sub_le_dist_snakePlanarQuot`, `ProbabilityTheory.dist_snakePlanarQuot_of_isMinOn`, `ProbabilityTheory.diam_snakePlanarMap_le_two_mul_osc`, `ProbabilityTheory.diam_snakePlanarMap_le_four_mul_norm`, `ProbabilityTheory.parabolicContour`, `ProbabilityTheory.quarter_le_diam_snakePlanarMap_parabolic`, `ProbabilityTheory.not_isTreeCompatibleLabel_constZero_id`.

**Literature-linked results**

- *theorem, close match* — Compact metric-measure tree quotient properties, Cactus-style lower diameter bound, and planar map metric quotient identities. (7 declarations; Aldous 1991; Aldous 1993; Le Gall 2007; Le Gall 2013)

**Sources**: [Aldous 1991](https://doi.org/10.1214/aop/1176990534), *The Continuum Random Tree. I*; [Aldous 1991](https://doi.org/10.1017/cbo9780511662980.003), *The Continuum random tree II: an overview*; [Aldous 1993](https://doi.org/10.1214/aop/1176989404), *The Continuum Random Tree III*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Le Gall 2007](https://doi.org/10.1007/s00222-007-0059-9), *The topological structure of scaling limits of large planar maps*; [Le Gall 2013](https://doi.org/10.1214/12-aop792), *Uniqueness and universality of the Brownian map*


### Standard Unit-Duration Brownian Excursion and Discrete Catalan Tree Excursions

`PaperLib.Probability.BrownianExcursion.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianExcursion/Defs.lean) · 54 public theorems · 7 definitions · 1,306 lines

This module constructs the canonical unit-duration Brownian excursion probability measure on `C(unitInterval, ℝ)` via Lévy–Williams–McKean's three-dimensional Bessel bridge representation, establishes its pathwise, marginal, moment, and expected-area properties under standard Lean axioms, and develops the discrete inorder height excursion and uniform Catalan tree laws on `BinaryTree Unit`:

1. **Three-dimensional Bessel norm map and standard Brownian excursion measure (`ProbabilityTheory.bessel3NormMap`, `ProbabilityTheory.stdBrownianExcursionMeasure`)**: the continuous radial norm map `b ↦ (t ↦ √((b 0 t)^2 + (b 1 t)^2 + (b 2 t)^2))` from `Fin 3 → C(unitInterval, ℝ)` to `C(unitInterval, ℝ)` and the pushforward `stdBrownianExcursionMeasure` of the three-fold independent product of `stdBrownianBridgeMeasure`.
2. **Exact standard Lean axioms regularity, marginal laws, supremum moments, and expected area**: almost-sure boundary pinning `e 0 = 0 ∧ e 1 = 0`, global nonnegativity, scaled Maxwell–Boltzmann (`chiMeasure 3 √(t * (1 - t))`) interior marginals, strict interior positivity for `0 < t < 1`, all-rate exponential moments `Integrable (fun e ↦ exp (lam * ‖e‖))` and polynomial supremum moments `Integrable (fun e ↦ ‖e‖ ^ p)` on both `stdBrownianBridgeMeasure` and `stdBrownianExcursionMeasure`, exact pointwise mean `2 * √(2 / π) * √(t * (1 - t))` and second moment `3 * t * (1 - t)`, and the exact expected area `√(π / 8)` (doubled expected area `√(π / 2)`).
3. **Discrete Catalan binary tree inorder height excursions (`BinaryTree.inorderHeights`, `BinaryTree.normalizedInorderExcursion`, `ProbabilityTheory.uniformCatalanTreeMeasure`)**: inorder vertex heights of `BinaryTree α`, piecewise-affine excursion interpolation over the `2 * t.numNodes + 3` grid nodes on `unitInterval`, exact trapezoidal integral identity, and the uniform probability law on `BinaryTree.treesOfNumNodesEq n`.
4. **Exact standard Lean axioms Catalan total height identity and asymptotic expected area**: `∑ t ∈ BinaryTree.treesOfNumNodesEq n, t.inorderHeights.sum = 2 * 4 ^ n - (n + 2) * catalan (n + 1)` (`= 2 * 4 ^ n - (n + 1).centralBinom`), yielding convergence of the expected doubled discrete area under `uniformCatalanTreeMeasure n` to `√(π / 2)` via sharp Wallis bounds.

**Main declarations**

- `ProbabilityTheory.bessel3NormMap`, `ProbabilityTheory.continuous_bessel3NormMap`, `ProbabilityTheory.norm_bessel3NormMap_le`, `ProbabilityTheory.stdBrownianExcursionMeasure`.
- `ProbabilityTheory.ae_eval_zero_one_stdBrownianExcursionMeasure`, `ProbabilityTheory.ae_nonneg_stdBrownianExcursionMeasure`, `ProbabilityTheory.map_eval_stdBrownianExcursionMeasure`, `ProbabilityTheory.hasLaw_eval_stdBrownianExcursionMeasure`, `ProbabilityTheory.ae_eval_pos_stdBrownianExcursionMeasure`.
- `ProbabilityTheory.integrable_exp_mul_norm_stdBrownianBridgeMeasure`, `ProbabilityTheory.integrable_norm_pow_stdBrownianBridgeMeasure`, `ProbabilityTheory.integrable_exp_mul_norm_stdBrownianExcursionMeasure`, `ProbabilityTheory.integrable_norm_pow_stdBrownianExcursionMeasure`.
- `ProbabilityTheory.integral_eval_stdBrownianExcursionMeasure`, `ProbabilityTheory.integral_sq_eval_stdBrownianExcursionMeasure`, `ProbabilityTheory.integral_area_stdBrownianExcursionMeasure`, `ProbabilityTheory.integral_doubledArea_stdBrownianExcursionMeasure`.
- `BinaryTree.inorderHeights`, `BinaryTree.length_inorderHeights`, `BinaryTree.sum_inorderHeights_node`, `BinaryTree.inorderExcursionNode`, `BinaryTree.normalizedInorderExcursion`, `BinaryTree.integral_normalizedInorderExcursion`, `BinaryTree.two_mul_integral_normalizedInorderExcursion`.
- `ProbabilityTheory.uniformCatalanTreeMeasure`, `ProbabilityTheory.integral_uniformCatalanTreeMeasure`, `BinaryTree.sum_treesOfNumNodesEq_sum_inorderHeights`, `BinaryTree.sum_treesOfNumNodesEq_sum_inorderHeights_eq_sub_centralBinom`, `ProbabilityTheory.integral_doubledArea_uniformCatalanTreeMeasure`, `ProbabilityTheory.tendsto_integral_doubledArea_uniformCatalanTreeMeasure`.

**Literature-linked results**

- *theorem, close match* — Endpoint vanishing, interior positivity, exponential norm integrability, exact marginal mean, central-binomial area summation, and Airy/Takacs expected area asymptotics. (7 declarations; Pitman 1975; Williams 1974; Revuz & Yor 1999; Takács 1991)

**Sources**: [Pitman 1975](https://doi.org/10.2307/1426125), *One-dimensional Brownian motion and the three-dimensional Bessel process*; [Williams 1974](https://doi.org/10.1112/plms/s3-28.4.738), *Path Decomposition and Continuity of Local Time for One-Dimensional Diffusions, I*; [Vervaat 1979](https://doi.org/10.1214/aop/1176995155), *A Relation between Brownian Bridge and Brownian Excursion*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Takács 1991](https://doi.org/10.1017/s0001867800023739), *A Bernoulli excursion and its various applications*; [Marckert & Mokkadem 2003](https://doi.org/10.1214/aop/1055425793), *The depth first processes of Galton-Watson trees converge to the same Brownian excursion*


