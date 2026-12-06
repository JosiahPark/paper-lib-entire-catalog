# Random Assignment

Area `PaperLib.Probability.RandomAssignment` of DeepMind's PaperLib: 14 modules, 406 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 58 | Finite Bipartite Assignment Matchings and Independent Power-Law Ensembles |
| `Cavity` | 60 | Truncated and Full-Line Mézard–Parisi Cavity Operators and Entropy |
| `Logistic` | 32 | Exact Logistic Cavity Theory and the Zeta-Two Integral in Dimension One |
| `Wastlund/BirkhoffPatch` | 10 | Birkhoff Polytope Patching, Greedy Picking, and Submatrix Extraction |
| `Wastlund/BirkhoffUpperBound` | 1 | Small-Edge Upper Bound for Unit-Scale Weibull Random Assignments |
| `Wastlund/CavityConvergence` | 27 | Convergence, Monotonicity, and Concentration of the Relaxed Matching Functional |
| `Wastlund/CavityFixedPoint` | 57 | Existence, Uniqueness, and Monotone Iteration for the Truncated Cavity Equation |
| `Wastlund/CavityTailBounds` | 9 | Uniform Tail and Entropy Bounds for Truncated Cavity Solutions |
| `Wastlund/EdgeMomentLimit` | 3 | Cavity Endpoint and Edge-Pair Moment Limits |
| `Wastlund/ExplorationLimit` | 23 | Finite-Depth Exploration Game Limits for Weibull Assignment Arrays |
| `Wastlund/PartialMatching` | 60 | Deterministic Combinatorics of $\lambda$-Relaxed Partial Matchings and Cavity Games |
| `Wastlund/WalkupMatching` | 29 | Walkup-Style Sparse-Graph Perfect Matching Bound for Weibull Matrices |
| `Wastlund/WeibullMatrix` | 26 | Row-Factored Weibull Matrix Measure and Alternating-Path Reachability |
| `Wastlund/WeibullSplit` | 11 | Weibull Distribution Identities and Matrix Splitting Laws |

### Finite Bipartite Assignment Matchings and Independent Power-Law Ensembles

`PaperLib.Probability.RandomAssignment.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Basic.lean) · 58 public theorems · 6 definitions · 715 lines

Flags: 1 formalization caveat

This module develops the combinatorial, linear-programming relaxation, and probabilistic foundations of the random assignment problem on finite complete bipartite graphs:

1. **Finite bipartite matchings and minimum assignment cost**: the total matching weight `ProbabilityTheory.matchingCost` of a permutation $\sigma \in \mathfrak{S}_\iota$ on a finite index type $\iota$ and the minimum perfect-matching cost `ProbabilityTheory.minAssignmentCost`, together with finite-infimum representations, optimality characterizations, monotonicity, positive homogeneity, global $L^1$-Lipschitz and product-topology continuity, measurability of random minimum matchings, and closed-form evaluations on empty, singleton, and two-element index types.
2. **Birkhoff–von Neumann polytope relaxation and weak LP duality**: equality between `ProbabilityTheory.minAssignmentCost` and the linear-programming infimum of $\sum_{i,j} w(i,j) M_{i,j}$ over the Birkhoff polytope `doublyStochastic ℝ ι` of doubly stochastic matrices, together with dual vertex-potential lower bounds $\sum_i u(i) + \sum_j v(j) \le M(w)$ whenever $u(i) + v(j) \le w(i,j)$.
3. **Independent nonnegative assignment ensembles and power-law lower tails**: the i.i.d. nonnegative array predicate `ProbabilityTheory.IsIIDNonnegAssignment` on arbitrary index types, its canonical product-measure realization `ProbabilityTheory.canonicalIIDMeasure` and coordinate projections `ProbabilityTheory.canonicalIIDEntry`, distributional invariance of rescaled minimum assignment costs across sample spaces, and the small-edge power-law lower-tail condition `ProbabilityTheory.HasPowerLawLowerTail` ($\mu((-\infty, x]) / x^d \to 1$ as $x \to 0^+$), verified for `TauCeti.Probability.weibullMeasure d 1`, `ProbabilityTheory.expMeasure 1`, and `TauCeti.Probability.uniformMeasure 0 1`.

**Main declarations**

- `ProbabilityTheory.matchingCost`, `ProbabilityTheory.minAssignmentCost`: permutation matching cost and minimum perfect-matching cost over `[Fintype ι]`.
- `ProbabilityTheory.minAssignmentCost_le_sum_of_mem_doublyStochastic`, `ProbabilityTheory.exists_mem_doublyStochastic_sum_eq_minAssignmentCost`, `ProbabilityTheory.minAssignmentCost_eq_sInf_doublyStochastic`, `ProbabilityTheory.sum_add_sum_le_minAssignmentCost`: Birkhoff polytope relaxation and weak linear-programming duality.
- `ProbabilityTheory.IsIIDNonnegAssignment`, `ProbabilityTheory.canonicalIIDMeasure`, `ProbabilityTheory.canonicalIIDEntry`, `ProbabilityTheory.map_canonicalIID_eq`, `ProbabilityTheory.measure_rescaledMinAssignmentCost_eq_canonical`: i.i.d. nonnegative assignment ensembles and canonical product-space transfer.
- `ProbabilityTheory.HasPowerLawLowerTail`, `ProbabilityTheory.hasPowerLawLowerTail_weibullMeasure`, `ProbabilityTheory.hasPowerLawLowerTail_expMeasure_one`, `ProbabilityTheory.hasPowerLawLowerTail_uniformMeasure_zero_one`: small-edge power-law lower tails and standard Weibull, exponential, and uniform realizations.

**Literature-linked results**

- *theorem, close match* — Proves L1-Lipschitz continuity and measurability of minAssignmentCost, exact Birkhoff-von Neumann linear-programming relaxation and weak dual lower bounds, and verification of power-law lower tails for exponential, uniform, and Weibull laws. (58 declarations; Aldous 1992; Aldous 2001; Nair, Prabhakar & Sharma 2004)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Aldous 1992](https://doi.org/10.1007/bf01192719), *Asymptotics in the random assignment problem*; [Aldous 2001](https://doi.org/10.1002/rsa.1015), *The zeta(2) limit in the random assignment problem*; [Linusson & Wästlund 2003](https://doi.org/10.1007/s00440-003-0308-9), *A proof of Parisi's conjecture on the random assignment problem*; [Nair, Prabhakar & Sharma 2004](https://doi.org/10.1109/sfcs.2003.1238191), *Proofs of the Parisi and Coppersmith-Sorkin conjectures for the finite random assignment problem*


### Truncated and Full-Line Mézard–Parisi Cavity Operators and Entropy

`PaperLib.Probability.RandomAssignment.Cavity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Cavity.lean) · 60 public theorems · 8 definitions · 962 lines

Flags: 2 formalization caveats

This module develops the truncated and full-line Mézard–Parisi cavity integral operators, their fixed-point solution predicates, automatic regularity and super-exponential tail decay for all pseudo-dimensions $d \ge 1$, and the associated cavity entropy functionals via `Real.negMulLog`.

**Main declarations**

- `ProbabilityTheory.truncatedCavityLIntegral`, `ProbabilityTheory.truncatedCavityOp`: extended Lebesgue integral and junk-free truncated cavity operator on $[-\lambda, \lambda]$.
- `ProbabilityTheory.IsTruncatedCavitySolution`, `ProbabilityTheory.isTruncatedCavitySolution_one_two_thirds_mul_log_two`: fixed-point predicate on $[-\lambda, \lambda]$, explicit smooth positive-measure witness, and automatic regularity.
- `ProbabilityTheory.cavityLIntegral`, `ProbabilityTheory.cavityOp`: extended Lebesgue integral and junk-free full-line Mézard–Parisi cavity operator on $\mathbb{R}$.
- `ProbabilityTheory.IsCavitySolution`, `ProbabilityTheory.isCavitySolution_iff_integrableOn`, `ProbabilityTheory.isCavitySolution_one_inv_one_add_exp`: full-line cavity fixed-point predicate, unconditional Bochner-integrability equivalence, and $d = 1$ logistic solution.
- `ProbabilityTheory.IsCavitySolution.le_exp_neg_mul_rpow`, `ProbabilityTheory.IsCavitySolution.tendsto_atTop`, `ProbabilityTheory.IsCavitySolution.tendsto_atBot`: super-exponential right- and left-tail bounds and boundary limits $\lim_{x \to +\infty} f(x) = 0$, $\lim_{x \to -\infty} f(x) = 1$ for $d \ge 1$.
- `ProbabilityTheory.truncatedCavityEntropy`, `ProbabilityTheory.cavityEntropy`, `ProbabilityTheory.IsTruncatedCavitySolution.integrableOn_negMulLog`, `ProbabilityTheory.IsCavitySolution.integrable_negMulLog`: truncated and full-line cavity entropy functionals and automatic Bochner integrability for cavity solutions.

**Literature-linked results**

- *theorem, close match* — Proves automatic continuity, antitonicity, and Bochner integrability of cavity fixed points, super-exponential tail bounds and boundary limits on R, and well-definedness of the Mezard-Parisi cavity entropy. (60 declarations; Mézard & Parisi 1987; Aldous 2001; Wästlund 2012)

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Mézard & Parisi 1987](https://doi.org/10.1051/jphys:019870048090145100), *On the solution of the random link matching problems*; [Aldous 2001](https://doi.org/10.1002/rsa.1015), *The zeta(2) limit in the random assignment problem*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*


### Exact Logistic Cavity Theory and the Zeta-Two Integral in Dimension One

`PaperLib.Probability.RandomAssignment.Logistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Logistic.lean) · 32 public theorems · 3 definitions · 852 lines

Flags: 1 formalization caveat

At pseudo-dimension $d = 1$, the Mézard–Parisi cavity kernel $d (x + y)^{d - 1}$ collapses to $1$. Differentiating any fixed point yields the reflection differential equation $f'(x) = -f(x) f(-x)$, so $f(x) + f(-x) = c$ is constant and $f$ satisfies Verhulst's logistic ODE $f'(x) = -f(x) (c - f(x))$. This module develops the closed-form truncated and full-line logistic cavity profiles, proves existence and uniqueness of both truncated and full-line $d = 1$ cavity solutions, evaluates the full-line logistic cavity entropy as $\zeta(2) = \pi^2 / 6$, and proves unconditional dominated convergence of the truncated cavity entropy as $\lambda \to +\infty$.

**Main declarations**

- `ProbabilityTheory.truncatedLogisticRate`, `ProbabilityTheory.truncatedLogistic`: unique rate $c_\lambda \in [1, 2]$ solving $c_\lambda = 1 + e^{-c_\lambda \lambda}$ for $\lambda \ge 0$ (with $c_\lambda = 1$ for $\lambda < 0$) and the truncated logistic profile $f_{1, \lambda}(x) = c_\lambda / (1 + e^{c_\lambda x})$.
- `ProbabilityTheory.isTruncatedCavitySolution_one_truncatedLogistic`, `ProbabilityTheory.eqOn_truncatedLogistic_of_isTruncatedCavitySolution_one`: unconditional existence and `Set.EqOn` uniqueness on $[-\lambda, \lambda]$ of $d = 1$ truncated cavity solutions for every $\lambda \in \mathbb{R}$.
- `ProbabilityTheory.aldousLogistic`, `ProbabilityTheory.isCavitySolution_one_aldousLogistic`, `ProbabilityTheory.eq_aldousLogistic_of_isCavitySolution_one`, `ProbabilityTheory.isCavitySolution_one_iff`: Aldous's full-line logistic profile $f_1(x) = 1 / (1 + e^x)$ and its global uniqueness among $d = 1$ cavity solutions.
- `ProbabilityTheory.cavityEntropy_one_aldousLogistic`, `ProbabilityTheory.negMulLog_truncatedLogistic_le`, `ProbabilityTheory.tendsto_truncatedCavityEntropy_one_truncatedLogistic`, `ProbabilityTheory.tendsto_truncatedCavityEntropy_one_of_isTruncatedCavitySolution`: Basel evaluation $\mathrm{Ent}_1(f_1) = \pi^2 / 6$, uniform exponential domination, and convergence of $\mathrm{Ent}_{1, \lambda}(g_\lambda) \to \pi^2 / 6$ along every $d = 1$ truncated solution family.

**Literature-linked results**

- *theorem, exact match* — Proves existence and uniqueness of both truncated and full-line d = 1 cavity solutions, evaluates the full-line logistic cavity entropy as pi^2 / 6, and establishes dominated convergence of the truncated cavity entropy as lambda -> infty. (32 declarations; Aldous 2001; Mézard & Parisi 1987; Wästlund 2009)

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Aldous 2001](https://doi.org/10.1002/rsa.1015), *The zeta(2) limit in the random assignment problem*; [Mézard & Parisi 1987](https://doi.org/10.1051/jphys:019870048090145100), *On the solution of the random link matching problems*; [Wästlund 2009](https://doi.org/10.1214/ecp.v14-1475), *An easy proof of the ζ(2) limit in the random assignment problem*


### Birkhoff Polytope Patching, Greedy Picking, and Submatrix Extraction

`PaperLib.Probability.RandomAssignment.Wastlund.BirkhoffPatch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/BirkhoffPatch.lean) · 10 public theorems · 4 definitions · 1,122 lines

This module provides the deterministic and row-peeling building blocks used to patch a $\lambda$-relaxed optimal partial matching into a full perfect matching with small edges:

- `ProbabilityTheory.ae_nonneg_weibullMatrixMeasure`: entries of `weibullMatrixMeasure d n` are almost surely nonnegative.
- `ProbabilityTheory.measurePreserving_submatrix_weibull`: injective row/column submatrix extraction preserves `weibullMatrixMeasure`.
- `ProbabilityTheory.exists_perm_of_partialMatching_and_gadgets`: deterministic Birkhoff polytope patching producing a perfect matching $\sigma$ with bounded max edge and total cost.
- `ProbabilityTheory.greedyPick` and `ProbabilityTheory.greedyPick_weight_bounds`: sequential greedy vertex picking inside a block and its row-peeling expectation and upper-tail bounds.
- `ProbabilityTheory.optMatching` and `ProbabilityTheory.optMatching_spec`: canonical optimal partial matching selector.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_perm_of_partialMatching_and_gadgets`, `greedyPick`, `optMatching`

**Literature-linked results**

- *theorem, close match* — Proves measure-preserving Weibull submatrix extraction, deterministic Birkhoff-polytope convex-combination patching of partial matchings into perfect matchings with bounded maximum edge weight, and row-peeling tail bounds for greedyPick. (10 declarations; Wästlund 2012; Walkup 1980)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Walkup 1980](https://doi.org/10.1016/0012-365x(80)90172-7), *Matchings in random regular bipartite digraphs*


### Small-Edge Upper Bound for Unit-Scale Weibull Random Assignments

`PaperLib.Probability.RandomAssignment.Wastlund.BirkhoffUpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/BirkhoffUpperBound.lean) · 1 public theorems · 0 definitions · 1,188 lines

This module combines the $\lambda$-relaxed partial matching (`CavityConvergence`), three-way independent Weibull splitting (`WeibullSplit`), sequential greedy vertex attachment (`BirkhoffPatch`), and Walkup's high-probability sparse perfect matching (`WalkupMatching`) via Birkhoff's theorem to prove that for every $d \ge 1$, $\varepsilon > 0$, and $\delta_0 > 0$, with probability tending to $1$ under `weibullMatrixMeasure d n` there exists a perfect matching $\sigma$ whose every edge has weight $\le \delta_0$ and whose rescaled cost is $< \mathrm{wastlundLimitVal}\,d + \varepsilon$.

**Main declaration**

- `ProbabilityTheory.tendsto_prob_weibull_small_edge_upper_bound`: high-probability small-edge upper bound for `weibullMatrixMeasure d n`.

**Literature-linked results**

- *theorem, exact match* — Proves that with probability tending to 1 under unit-scale Weibull(d, 1) weights (d >= 1) there exists a perfect matching with every edge weight at most delta_0 and rescaled cost below wastlundLimitVal d + eps. (1 declaration; Wästlund 2012; Walkup 1980)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Walkup 1980](https://doi.org/10.1016/0012-365x(80)90172-7), *Matchings in random regular bipartite digraphs*


### Convergence, Monotonicity, and Concentration of the Relaxed Matching Functional

`PaperLib.Probability.RandomAssignment.Wastlund.CavityConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/CavityConvergence.lean) · 27 public theorems · 2 definitions · 1,167 lines

Flags: 1 formalization caveat

This module connects the cavity-endpoint and edge-pair moment limits of `EdgeMomentLimit` to the $\lambda$-relaxed partial-matching cost `minPartialCost lam univ univ (rescaledW d n X) / n`:

1. One-entry truncated Weibull first-moment asymptotics (`weibullMeasure_integral_rescaled_mul_lt`) and single-entry integral peeling (`integral_weibullMatrixMeasure_peel_entry`).
2. Almost-sure absence of edge-threshold ties (`ae_ne_edge_threshold_rescaledW`) and exact deterministic decomposition of `minPartialCost` (`minPartialCost_eq_sum_lt_add_unmatched`).
3. Limit of the expected relaxed matching cost per vertex (`tendsto_expectation_minPartialCost_div`).
4. Concavity in `lam`, monotonicity of `truncatedCavityEntropy` on `(0, ∞)`, existence and nonnegativity of `wastlundLimitVal d`, and convergence of `truncatedCavityEntropy` and the relaxed limit to `wastlundLimitVal d`.
5. Exponential McDiarmid concentration of `minPartialCost lam univ univ W_n / n` (`prob_abs_minPartialCost_div_sub_ge_le`, `tendsto_prob_abs_minPartialCost_div_sub_ge_zero`) and w.h.p. control of cost and unmatched fraction (`exists_lam_prob_relaxed_good_tendsto_zero`).

**Public declarations** (extracted from source; the module docstring lists none)

`minPartialCost_eq_sum_lt_add_unmatched`, `tendsto_expectation_minPartialCost_div`, `relaxedLimit_le_add_supergrad`, `endpoint_anti_and_entropy_mono`, `wastlundLimitVal`, `truncatedCavityEntropy_monoOn_and_tendsto`, `tendsto_relaxedLimit_wastlundLimitVal`, `clampedRescaledW`, `prob_abs_minPartialCost_div_sub_ge_le`, `tendsto_prob_abs_minPartialCost_div_sub_ge_zero`, `exists_lam_prob_relaxed_good_tendsto_zero`

**Literature-linked results**

- *theorem, exact match* — Proves convergence of the expected per-vertex lambda-relaxed matching cost to the truncated cavity functional, monotonicity of truncatedCavityEntropy in lambda, and exponential McDiarmid concentration of minPartialCost / n. (27 declarations; Wästlund 2012; Wästlund 2009)

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Wästlund 2009](https://doi.org/10.1214/ecp.v14-1475), *An easy proof of the ζ(2) limit in the random assignment problem*


### Existence, Uniqueness, and Monotone Iteration for the Truncated Cavity Equation

`PaperLib.Probability.RandomAssignment.Wastlund.CavityFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/CavityFixedPoint.lean) · 57 public theorems · 7 definitions · 1,333 lines

Flags: 1 formalization caveat

This module establishes the analytic fixed-point core of Wästlund's replica-symmetry theorem for all pseudo-dimensions $d \ge 1$ and truncation levels $\lambda > 0$:

1. Antitonicity, continuity, and strict antitonicity of the truncated cavity operator `truncatedCavityOp d lam` on $[-\lambda, \lambda]$.
2. Monotone lower/upper iterates `cavityLowerIter` and `cavityUpperIter` converging pointwise to a coupled pair $(a, b)$ satisfying $a = T_{d,\lambda} b$ and $b = T_{d,\lambda} a$.
3. Pointwise uniqueness $a = b$ on $[-\lambda, \lambda]$ via a symmetric Tonelli quantile identity on $(0, 1)^2$, yielding existence and uniqueness of `IsTruncatedCavitySolution d lam` uniformly across all $d \ge 1$.
4. Exact double-integral representation of `truncatedCavityEntropy` and convergence of the monotone iterates' double integrals.

**Public declarations** (extracted from source; the module docstring lists none)

`cavityKernel`, `rpow_max_eq_integral`, `rpow_max_eq_integral_Icc`, `rpow_add_one_max_eq_double_integral`, `truncatedCavityOp_anti_profile`, `exp_neg_two_mul_rpow_le_truncatedCavityOp`, `truncatedCavityOp_antitoneOn`, `truncatedCavityOp_continuousOn`, `truncatedCavityOp_strictAntiOn`, `cavityIterPair`, `cavityLowerIter`, `cavityUpperIter`, `cavityLowerIter_mono`, `cavityUpperIter_anti`, `cavityLowerIter_le_cavityUpperIter`, `cavityIter_sandwich_of_isTruncatedCavitySolution`, `cavityLowerLim`, `cavityUpperLim`, `invProfile`, `cavityLowerLim_eq_cavityUpperLim`, `isTruncatedCavitySolution_cavityLowerLim`, `exists_isTruncatedCavitySolution_of_one_le`, `eqOn_of_isTruncatedCavitySolution_of_one_le`, `tendsto_cavityLowerIter_of_isTruncatedCavitySolution`, `tendsto_cavityUpperIter_of_isTruncatedCavitySolution`, `IsTruncatedCavitySolution.continuousOn`, `IsTruncatedCavitySolution.strictAntiOn`, `truncatedCavityEntropy_eq_double_integral`, `tendsto_double_integral_cavityLowerIter`, `tendsto_double_integral_cavityUpperIter`

**Literature-linked results**

- *theorem, exact match* — Proves monotone convergence of alternating cavity iterates and establishes pointwise uniqueness a = b via Wastlund symmetric Tonelli quantile integral identity on (0, 1)^2, yielding a unique truncated cavity solution for all d >= 1. (57 declarations; Wästlund 2012; Mézard & Parisi 1987)

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Mézard & Parisi 1987](https://doi.org/10.1051/jphys:019870048090145100), *On the solution of the random link matching problems*


### Uniform Tail and Entropy Bounds for Truncated Cavity Solutions

`PaperLib.Probability.RandomAssignment.Wastlund.CavityTailBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/CavityTailBounds.lean) · 9 public theorems · 0 definitions · 612 lines

This module establishes sharp, dimension-uniform bounds for solutions of the truncated cavity equation `IsTruncatedCavitySolution d lam f` for all `d ≥ 1` and `lam > 0`:

1. `half_add_endpoint_le_eval_zero`: the exact symmetry bound `(1 + f lam) / 2 ≤ f 0` (so `1 / 2 < f 0` for every `d ≥ 1` and `lam > 0`), proved by decomposing the symmetric quantile double integral at the zero level `p = f 0` and using `(a + b)^d ≥ a^d + b^d`.
2. `isTruncatedCavitySolution_right_tail_bound`: `f x ≤ exp (-(1 / 2) * x ^ d)` for all `x ∈ [0, lam]`.
3. `isTruncatedCavitySolution_left_tail_bound`: `- log (f x) ≤ 2 * exp (-(1 / 2) * (-x) ^ d)` and `1 - f x ≤ 2 * exp (-(1 / 2) * (-x) ^ d)` for all `x ∈ [-lam, 0]`.
4. `isTruncatedCavitySolution_tendsto_endpoint_zero` and `isTruncatedCavitySolution_tendsto_two_mul_endpoint_zero`: exponential decay of `f lam` and `2 * lam * f lam` as `lam → ∞`.
5. `truncatedCavityEntropy_le_uniform`: `truncatedCavityEntropy d lam f ≤ 16 * d` for all `lam > 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`half_add_endpoint_le_eval_zero`, `half_lt_eval_zero`, `isTruncatedCavitySolution_right_tail_bound`, `isTruncatedCavitySolution_neg_log_left_bound`, `isTruncatedCavitySolution_left_tail_bound`, `isTruncatedCavitySolution_tendsto_endpoint_zero`, `isTruncatedCavitySolution_tendsto_two_mul_endpoint_zero`, `truncatedCavityEntropy_le_uniform`

**Literature-linked results**

- *theorem, close match* — Proves the zero-level symmetry lower bound 1/2 &lt; f(0), super-exponential right- and left-tail bounds exp(-(1/2)|x|^d) on [-lam, lam], endpoint vanishing as lam -> infty, and the uniform bound truncatedCavityEntropy &lt;= 16 d. (9 declarations; Wästlund 2012; Mézard & Parisi 1987)

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Mézard & Parisi 1987](https://doi.org/10.1051/jphys:019870048090145100), *On the solution of the random link matching problems*


### Cavity Endpoint and Edge-Pair Moment Limits

`PaperLib.Probability.RandomAssignment.Wastlund.EdgeMomentLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/EdgeMomentLimit.lean) · 3 public theorems · 0 definitions · 702 lines

This module derives from `tendsto_gameL_survival` the joint survival limit for the decoupled left/right bounding games around an edge (`tendsto_edge_pair_game_survival`), the cavity endpoint limit (`tendsto_cavityL_endpoint`), and the edge-pair `(d + 1)`-th moment convergence to the truncated cavity entropy (`tendsto_edge_pair_rpow_add_one`).

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_edge_pair_game_survival`, `tendsto_cavityL_endpoint`, `tendsto_edge_pair_rpow_add_one`

**Literature-linked results**

- *theorem, exact match* — Proves asymptotic joint survival factorization of decoupled left and right exploration games around an edge, convergence of the cavity endpoint probability, and convergence of the (d + 1)-th edge-inclusion moment to truncatedCavityEntropy. (3 declarations; Wästlund 2012; Aldous 2001)

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Aldous 2001](https://doi.org/10.1002/rsa.1015), *The zeta(2) limit in the random assignment problem*


### Finite-Depth Exploration Game Limits for Weibull Assignment Arrays

`PaperLib.Probability.RandomAssignment.Wastlund.ExplorationLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/ExplorationLimit.lean) · 23 public theorems · 2 definitions · 1,194 lines

This module proves the depth-induction theorem `tendsto_gameL_survival`: for every `d ≥ 1`, `lam > 0`, depth `k : ℕ`, and vertex-deletion budget `c : ℕ`, the 1-vertex and 2-vertex survival probabilities of `lowerGameL` and `upperGameL` on rescaled Weibull weight matrices converge uniformly to `cavityLowerIter` / `cavityUpperIter` and their products.

**Public declarations** (extracted from source; the module docstring lists none)

`gameL`, `cavityIter`, `tendsto_gameL_survival`

**Literature-linked results**

- *theorem, exact match* — Proves by induction on depth k that one-vertex and two-vertex survival probabilities of the lower and upper exploration games on rescaled Weibull matrices converge uniformly to cavityLowerIter and cavityUpperIter and their products. (23 declarations; Wästlund 2012)

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*


### Deterministic Combinatorics of $\lambda$-Relaxed Partial Matchings and Cavity Games

`PaperLib.Probability.RandomAssignment.Wastlund.PartialMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/PartialMatching.lean) · 60 public theorems · 14 definitions · 1,023 lines

This module develops the deterministic combinatorial framework for Wästlund's $\lambda$-relaxed matching functional on finite bipartite graphs:

1. `IsPartialMatching`, `partialMatchings`, `partialCost`, and `minPartialCost`: finite partial matchings on vertex subsets $(A, B)$ with unmatched-vertex penalty $\lambda$ per unmatched vertex.
2. Cutoff invariance: replacing weights $W_{ij}$ by $\min(W_{ij}, 2\lambda)$ leaves `minPartialCost` unchanged, and no optimal matching uses an edge of weight $> 2\lambda$.
3. Exact cavity marginals `cavityL` / `cavityR`, universal bounds $[-\lambda, \lambda]$, and the exact min-plus cavity recursion.
4. Depth-$k$ bounding games `lowerGameL` / `upperGameL` sandwiching `cavityL` for every $k \in \mathbb{N}$.
5. Alternating-path reachability `CanReach` in the threshold graph $\{W_{ij} \le 2\lambda\}$ and deletion stability of the depth-$k$ bounding games.
6. Edge-inclusion and vertex-unmatched criteria for optimal partial matchings, row bounded differences ($\le 2\lambda$), and exact concavity/supergradient inequalities in $\lambda$.

**Public declarations** (extracted from source; the module docstring lists none)

`finsetMinWith`, `IsPartialMatching`, `partialMatchings`, `partialCost`, `minPartialCost`, `weight_le_two_mul_of_mem_optimal`, `minPartialCost_min_two_mul`, `minPartialCost_le_minAssignmentCost`, `continuous_minPartialCost`, `cavityL`, `cavityR`, `cavityL_eq_finsetMinWith`, `cavityL_mem_Icc`, `cavityR_mem_Icc`, `cavityGamePair`, `lowerGameL`, `upperGameL`, `lowerGameR`, `upperGameR`, `gameL_mem_Icc`, `gameL_sandwich_cavityL`, `gameR_sandwich_cavityR`, `gameL_congr_weights`, `continuous_gameL`, `CanReach`, `gameL_erase_eq_of_not_canReach`, `omitEdge`, `edge_inclusion_criterion`, `gameL_omitEdge_eq_erase`, `vertex_matched_criterion`, `abs_minPartialCost_sub_le_of_row_eq`, `minPartialCost_le_add_supergrad`, `unmatched_le_of_minPartialCost_diff`

**Literature-linked results**

- *theorem, exact match* — Proves 2-lambda edge-cutoff invariance, exact min-plus cavity recursion, depth-k game sandwiching and deletion stability outside CanReach, optimal edge-inclusion criteria, 2-lambda row Lipschitz bounds, and concavity in lambda. (60 declarations; Wästlund 2012; Wästlund 2009)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Wästlund 2009](https://doi.org/10.1214/ecp.v14-1475), *An easy proof of the ζ(2) limit in the random assignment problem*


### Walkup-Style Sparse-Graph Perfect Matching Bound for Weibull Matrices

`PaperLib.Probability.RandomAssignment.Wastlund.WalkupMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/WalkupMatching.lean) · 29 public theorems · 9 definitions · 1,225 lines

This module proves an explicit high-probability perfect-matching upper bound for an `N × N` i.i.d. unit-scale `Weibull(d, 1)` matrix (`d ≥ 1`), with both a `O(N ^ (1 - 1 / d))` total-cost bound and a `((48 * log N) / N) ^ (1 / d)` maximum-edge bound (`walkup_matching_exists_prob_lt`).

**Public declarations** (extracted from source; the module docstring lists none)

`exp2RowMeasure`, `exp2MatrixMeasure`, `combineExp2`, `rankOf`, `topSet`, `walkupAdj`, `sixBlock`, `blockMin`, `sixBlockBound`, `walkup_matching_exists_prob_lt`

**Literature-linked results**

- *theorem, close match* — Proves via Hall marriage theorem on Walkup 6-out-regular random subgraphs and a 6-block partition that an N x N unit-scale Weibull(d, 1) matrix admits w.h.p. a perfect matching of cost O(N^(1 - 1/d)) and max edge ((48 log N)/N)^(1/d). (29 declarations; Walkup 1980; Wästlund 2012)

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Walkup 1980](https://doi.org/10.1016/0012-365x(80)90172-7), *Matchings in random regular bipartite digraphs*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*


### Row-Factored Weibull Matrix Measure and Alternating-Path Reachability

`PaperLib.Probability.RandomAssignment.Wastlund.WeibullMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/WeibullMatrix.lean) · 26 public theorems · 6 definitions · 853 lines

This module sets up the row-factored i.i.d. unit-scale Weibull matrix probability measure `weibullMatrixMeasure d n` on `Fin n → Fin n → ℝ`, exact rescaled-entry survival probabilities, transpose invariance, single-row / two-row / single-entry / row-column peeling identities, and the `O(1 / n)` simple alternating-path reachability bound (`prob_canReach_le`, `prob_canReach_omitEdge_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`weibullRowMeasure`, `weibullMatrixMeasure`, `rescaledW`, `updateEntry`, `updateRowCol`, `reachConst`, `prob_canReach_le`

**Literature-linked results**

- *theorem, close match* — Proves exact survival probabilities and transpose invariance of rescaled Weibull matrices, row and entry Fubini peeling identities, and O(1/n) upper bounds on simple alternating-path reachability in the 2-lambda threshold graph. (26 declarations; Wästlund 2012; Wästlund 2009)

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Wästlund 2009](https://doi.org/10.1214/ecp.v14-1475), *An easy proof of the ζ(2) limit in the random assignment problem*


### Weibull Distribution Identities and Matrix Splitting Laws

`PaperLib.Probability.RandomAssignment.Wastlund.WeibullSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomAssignment/Wastlund/WeibullSplit.lean) · 11 public theorems · 1 definitions · 430 lines

This module collects reusable distribution identities for `TauCeti.Probability.weibullMeasure` and product measures on finite arrays:

1. `continuous_finset_sup'`: continuity of finite nonempty suprema.
2. `eq_weibullMeasure_of_Ioi`: uniqueness of `weibullMeasure k s` from survival probabilities.
3. `map_const_mul_weibullMeasure`, `map_rpow_inv_weibullMeasure_one`, `map_min_weibullMeasure`, `map_inf_weibullMeasure`, and `integral_weibullMeasure_le_two_mul`.
4. `map_pi_prod_pointwise` and `measurePreserving_transpose_pi`: generic product-measure lifting and transpose invariance.
5. `split3` and `measurePreserving_split3`: three-way independent Weibull matrix splitting for the Birkhoff upper bound.

**Public declarations** (extracted from source; the module docstring lists none)

`split3`

**Literature-linked results**

- *theorem, close match* — Proves survival-function characterization, scalar rescaling, reciprocal-power exponential representation, and min-stability of weibullMeasure, together with measure-preservation of the three-way independent Weibull matrix split split3. (11 declarations; Wästlund 2012; Walkup 1980)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Wästlund 2012](https://doi.org/10.4007/annals.2012.175.3.2), *Replica symmetry of the minimum matching*; [Walkup 1980](https://doi.org/10.1016/0012-365x(80)90172-7), *Matchings in random regular bipartite digraphs*


