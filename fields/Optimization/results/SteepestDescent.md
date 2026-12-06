# Steepest Descent

Area `PaperLib.Optimization.SteepestDescent` of DeepMind's PaperLib: 7 modules, 431 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Benchmarks` | 46 | One-Dimensional Termination and Two-Dimensional Nonterminating CSD Benchmarks |
| `BlockNorm` | 34 | Block-Product Seminorms and Dual Block Norms |
| `BlockSubproblem` | 25 | Block-Product Quadratic Subproblems and Linear Maximization Oracles |
| `DualNorm` | 49 | Dual Seminorms, Linear Minimization Oracles, and Regularized Linear Subproblems |
| `Kantorovich` | 57 | Kantorovich Inequality, Steepest-Descent Convergence Rate, and Least-Squares Conditioning |
| `Quadratic` | 128 | Steepest Descent and Cyclic Steepest Descent on Strictly Convex Quadratics |
| `RootConvergence` | 92 | Ortega–Rheinboldt Root-Convergence Factors and R-Superlinear / R-Linear Rates |

### One-Dimensional Termination and Two-Dimensional Nonterminating CSD Benchmarks

`PaperLib.Optimization.SteepestDescent.Benchmarks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SteepestDescent/Benchmarks.lean) · 46 public theorems · 5 definitions · 560 lines

Concrete positive-definite quadratic benchmarks on genuine Euclidean $\ell_2$ spaces `EuclideanSpace ℝ (Fin 1)` and `EuclideanSpace ℝ (Fin 2)` illustrating both finite-step termination and nonterminating strictly $R$-linear convergence for cyclic steepest descent (CSD) at arbitrary positive integer cycle lengths `1 ≤ m`:

1. **One-dimensional nontrivial one-step termination (`csdBenchFin1*`, `fin1_csd_termination_witness`)**: On `EuclideanSpace ℝ (Fin 1)` with $A = \mathrm{diag}(2)$, $c = (6)$, and $x_0 = 0$, $A \succ 0$ with unique minimizer $x_* = (3)$ and $q(x_*) = -9$; the initial point satisfies $x_0 \ne x_*$, $g_0 = (-6) \ne 0$, and $\alpha_0^{\mathrm{SD}} = 1 / 2$; and for every cycle length $m \ge 1$ and step $k \ge 1$, $x_k = x_*$, $g_k = 0$, $e_k = 0$, and the Ortega–Rheinboldt root-convergence factor satisfies $R_1(\{x_k\}, x_*) = 0$ ($R$-superlinear convergence).
2. **Two-dimensional nonterminating balanced zigzag trajectory (`csdBenchFin2*`, `fin2_csd_nonterminating_witness`)**: On `EuclideanSpace ℝ (Fin 2)` with $A = \mathrm{diag}(1, 3)$, $c = 0$, and $x_0 = (1, 1 / 3)^\top$, for **every** integer cycle length $m \ge 1$, CSD maintains constant cycle and step sizes $\alpha_{m\ell}^{\mathrm{SD}} = \alpha_k = 1 / 2$, closed-form nonzero orbits $g_k = 2^{-k}(1, (-1)^k)^\top$ and $x_k = e_k = 2^{-k}(1, (-1)^k / 3)^\top$, exact Euclidean error norm $\|e_k\|_2 = (\sqrt{10} / 3) 2^{-k} > 0$ with ratio $\|e_{k+1}\|_2 / \|e_k\|_2 = 1 / 2$, and strict $R$-linear convergence with exact root factor $R_1(\{x_k\}, x_*) = 1 / 2 \in (0, 1)$ (hence failing $R$-superlinear convergence).

**Main declarations**

- **One-dimensional termination benchmark**: `Optimization.csdBenchFin1Matrix`, `Optimization.csdBenchFin1Matrix_def`, `Optimization.csdBenchFin1Matrix_zero_zero`, `Optimization.csdBenchFin1Rhs`, `Optimization.csdBenchFin1Rhs_def`, `Optimization.csdBenchFin1Rhs_ofLp_zero`, `Optimization.csdBenchFin1Init`, `Optimization.csdBenchFin1Init_def`, `Optimization.csdBenchFin1Init_ofLp_zero`, `Optimization.csdBenchFin1Matrix_posDef`, `Optimization.csdBenchFin1_quadSteepestObj`, `Optimization.csdBenchFin1_minimizer`, `Optimization.csdBenchFin1_obj_minimizer`, `Optimization.csdBenchFin1_init_ne_minimizer`, `Optimization.csdBenchFin1_grad_zero`, `Optimization.csdBenchFin1_grad_zero_ne_zero`, `Optimization.csdBenchFin1_stepsize_zero`, `Optimization.csdBenchFin1_iterate_eq_minimizer`, `Optimization.csdBenchFin1_csdGrad_eq_zero`, `Optimization.csdBenchFin1_csdError_eq_zero`, `Optimization.csdBenchFin1_rootConvergenceFactor`, `Optimization.csdBenchFin1_convergesRSuperlinearlyTo`, `Optimization.fin1_csd_termination_witness`.
- **Two-dimensional nonterminating balanced zigzag benchmark**: `Optimization.csdBenchFin2Matrix`, `Optimization.csdBenchFin2Matrix_def`, `Optimization.csdBenchFin2Matrix_zero_zero`, `Optimization.csdBenchFin2Matrix_zero_one`, `Optimization.csdBenchFin2Matrix_one_zero`, `Optimization.csdBenchFin2Matrix_one_one`, `Optimization.csdBenchFin2Init`, `Optimization.csdBenchFin2Init_def`, `Optimization.csdBenchFin2Init_ofLp_zero`, `Optimization.csdBenchFin2Init_ofLp_one`, `Optimization.csdBenchFin2Matrix_posDef`, `Optimization.csdBenchFin2_minimizer`, `Optimization.csdBenchFin2_grad_zero`, `Optimization.csdBenchFin2_csdGrad`, `Optimization.csdBenchFin2_cycle_stepsize`, `Optimization.csdBenchFin2_csdStepsize`, `Optimization.csdBenchFin2_csdGrad_ne_zero`, `Optimization.csdBenchFin2_iterate_eq_csdError`, `Optimization.csdBenchFin2_csdError`, `Optimization.csdBenchFin2_csdError_ne_zero`, `Optimization.csdBenchFin2_norm_csdError`, `Optimization.csdBenchFin2_norm_csdError_pos`, `Optimization.csdBenchFin2_error_ratio`, `Optimization.csdBenchFin2_convergesRLinearlyWithFactor`, `Optimization.csdBenchFin2_rootConvergenceFactor`, `Optimization.csdBenchFin2_convergesStrictlyRLinearlyTo`, `Optimization.csdBenchFin2_not_convergesRSuperlinearlyTo`, `Optimization.fin2_csd_nonterminating_witness`.

**Literature-linked results**

- *theorem, close match* — One-step exact termination and R-superlinear rate on R^1 versus nonterminating balanced zigzag trajectories with exact R-linear convergence factor on R^2. (46 declarations; Akaike 1959; Forsythe 1968; Barzilai & Borwein 1988; Dai & Yuan 2005)

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Luenberger & Ye 2008](https://doi.org/10.1007/978-0-387-74503-9), *Linear and Nonlinear Programming*; [Akaike 1959](https://doi.org/10.1007/bf01831719), *On a successive transformation of probability distribution and its application to the analysis of the optimum gradient method*; [Forsythe 1968](https://doi.org/10.1007/bf02165472), *On the asymptotic directions of the s-dimensional optimum gradient method*; [Dai & Yuan 2005](https://doi.org/10.3934/jimo.2005.1.181), *Analysis of monotone gradient methods*; [Barzilai & Borwein 1988](https://doi.org/10.1093/imanum/8.1.141), *Two-Point Step Size Gradient Methods*


### Block-Product Seminorms and Dual Block Norms

`PaperLib.Optimization.SteepestDescent.BlockNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SteepestDescent/BlockNorm.lean) · 34 public theorems · 7 definitions · 560 lines

Block-product seminorm constructions on finite $L^2$-product inner product spaces `PiLp 2 E` together with dual block norm aggregates, active maximizing block sets, and exact dual-seminorm identities:

1. **Block-Product Seminorms (`Optimization`)**:
- `Optimization.blockSumSeminorm` ($\|x\|_{\mathrm{sum}} = \sum_i p_i(x_i)$), `Optimization.blockMaxSeminorm` ($\|x\|_{\max} = \bigsqcup_i p_i(x_i)$), and `Optimization.blockL2Seminorm` ($\|x\|_{2,\mathrm{block}} = (\sum_i p_i(x_i)^2)^{1/2}$), with evaluation lemmas and preservation of `Seminorm.IsDefinite`.
2. **Dual Block Aggregates & Dual Norm Identities (`Optimization`)**:
- `Optimization.blockMaxDualNorm`, `Optimization.blockSumDualNorm`, `Optimization.blockL2DualNorm`, and the active maximizing block set `Optimization.activeBlockSet` ($J(g) = \{i : p_{i,*}(g_i) = \|g\|_{\max,*}\}$).
- Exact dual seminorm formulas `Optimization.dualNorm_blockSumSeminorm`, `Optimization.dualNorm_blockMaxSeminorm`, and `Optimization.dualNorm_blockL2Seminorm`.

**Main declarations**

- **Block-product seminorms**: `Optimization.blockSumSeminorm`, `Optimization.blockSumSeminorm_def`, `Optimization.blockSumSeminorm_apply`, `Optimization.isDefinite_blockSumSeminorm`, `Optimization.blockMaxSeminorm`, `Optimization.blockMaxSeminorm_def`, `Optimization.blockMaxSeminorm_apply`, `Optimization.blockMaxSeminorm_eq_sup'`, `Optimization.le_blockMaxSeminorm`, `Optimization.blockMaxSeminorm_le`, `Optimization.blockMaxSeminorm_le_of_nonempty`, `Optimization.isDefinite_blockMaxSeminorm`, `Optimization.blockL2Seminorm`, `Optimization.blockL2Seminorm_def`, `Optimization.blockL2Seminorm_apply`, `Optimization.blockL2Seminorm_sq`, `Optimization.isDefinite_blockL2Seminorm`.
- **Dual block aggregates & dual norm formulas**: `Optimization.blockMaxDualNorm`, `Optimization.blockMaxDualNorm_def`, `Optimization.blockMaxDualNorm_eq_sup'`, `Optimization.le_blockMaxDualNorm`, `Optimization.blockMaxDualNorm_nonneg`, `Optimization.blockMaxDualNorm_le`, `Optimization.blockMaxDualNorm_zero`, `Optimization.blockSumDualNorm`, `Optimization.blockSumDualNorm_def`, `Optimization.blockSumDualNorm_nonneg`, `Optimization.blockSumDualNorm_zero`, `Optimization.blockL2DualNorm`, `Optimization.blockL2DualNorm_def`, `Optimization.blockL2DualNorm_sq`, `Optimization.blockL2DualNorm_nonneg`, `Optimization.blockL2DualNorm_zero`, `Optimization.activeBlockSet`, `Optimization.activeBlockSet_def`, `Optimization.mem_activeBlockSet_iff`, `Optimization.activeBlockSet_nonempty`, `Optimization.blockMaxDualNorm_pos_of_ne_zero`, `Optimization.dualNorm_blockSumSeminorm`, `Optimization.dualNorm_blockMaxSeminorm`, `Optimization.dualNorm_blockL2Seminorm`.

**Literature-linked results**

- *theorem, close match* — Definiteness preservation of block-product seminorms and exact l1/l-infinity and l2 self-dual block norm duality identities. (34 declarations; Nesterov 2012; Juditsky & Nemirovski 2015)

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Nesterov 2012](https://doi.org/10.1137/100802001), *Efficiency of Coordinate Descent Methods on Huge-Scale Optimization Problems*; [Juditsky & Nemirovski 2015](https://doi.org/10.1007/s10107-015-0876-3), *Solving variational inequalities with monotone operators on domains given by Linear Minimization Oracles*


### Block-Product Quadratic Subproblems and Linear Maximization Oracles

`PaperLib.Optimization.SteepestDescent.BlockSubproblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SteepestDescent/BlockSubproblem.lean) · 25 public theorems · 2 definitions · 910 lines

Closed-form global minimizers and optimality characterizations for separable block-$\ell_2$, coupled block-maximum, and active-set block-sum regularized linear subproblems on finite $L^2$-product inner product spaces `PiLp 2 E`, linear maximization oracles (LMOs) over the block-sum unit ball, and concrete two-block tie sharpness witnesses:

1. **Separable $\ell_2$-Sum & $\ell_\infty$-Maximum Quadratic Subproblems (`Optimization`)**:
- Coordinatewise separable optimality equivalence `Optimization.isMinOn_sum_regLinearObj_iff`.
- Closed-form minimizer `Optimization.isMinOn_blockL2_regLinearObj` and characterization `Optimization.isMinOn_blockL2_regLinearObj_iff` for `blockL2Seminorm`.
- Coupled-step minimizer `Optimization.isMinOn_blockMax_regLinearObj` and characterization `Optimization.isMinOn_blockMax_regLinearObj_iff` for `blockMaxSeminorm`.
2. **Block-Sum Quadratic Subproblem & Linear Maximization Oracle (`Optimization`)**:
- Complete characterization `Optimization.isMinOn_blockSum_regLinearObj_iff`, weighted active-set minimizers `Optimization.isMinOn_blockSum_regLinearObj_weighted`, equal-weight $1/|J(g)|$ minimizer `Optimization.isMinOn_blockSum_regLinearObj`, and singleton-active-set uniqueness `Optimization.unique_isMinOn_blockSum_regLinearObj_of_subsingleton`.
- Block-sum unit-ball linear maximization oracle `Optimization.isGreatest_inner_blockSum_unitBall` and single-block vertex witness `Optimization.isGreatest_inner_blockSum_unitBall_single`.
3. **Two-Block Tie Sharpness Witnesses (`Optimization`)**:
- Concrete witnesses `Optimization.blockSumTieWitness_suboptimality_gap`, `Optimization.blockSumTieWitness_lmo_nonunique`, and `Optimization.blockMaxWitness_suboptimality_gap` on `PiLp 2 (fun _ : Fin 2 ↦ EuclideanSpace ℝ (Fin 1))`.

**Main declarations**

- **Separable $\ell_2$-sum & $\ell_\infty$-max quadratic subproblems**: `Optimization.regLinearObj_blockL2Seminorm_eq_sum`, `Optimization.isMinOn_sum_regLinearObj_iff`, `Optimization.isMinOn_blockL2_regLinearObj_iff`, `Optimization.isMinOn_blockL2_regLinearObj`, `Optimization.isMinOn_blockMax_regLinearObj_iff`, `Optimization.isMinOn_blockMax_regLinearObj`.
- **Block-sum quadratic subproblem & LMO**: `Optimization.isMinOn_blockSum_regLinearObj_iff`, `Optimization.isMinOn_blockSum_regLinearObj_weighted`, `Optimization.isMinOn_blockSum_regLinearObj`, `Optimization.unique_isMinOn_blockSum_regLinearObj_of_subsingleton`, `Optimization.unique_isMinOn_blockSum_normSeminorm_of_subsingleton`, `Optimization.eq_of_isMinOn_blockSum_regLinearObj_of_subsingleton`, `Optimization.blockSumSeminorm_single`, `Optimization.inner_single_right`, `Optimization.isGreatest_inner_blockSum_unitBall`, `Optimization.isGreatest_inner_blockSum_unitBall_single`, `Optimization.isLeast_inner_blockSum_unitBall`.
- **Two-block tie sharpness witnesses**: `Optimization.twoBlockVec`, `Optimization.twoBlockVec_def`, `Optimization.twoBlockSeminorm`, `Optimization.twoBlockSeminorm_def`, `Optimization.blockSumTieWitness_eq`, `Optimization.blockSumTieWitness_isMinOn_segment`, `Optimization.blockSumTieWitness_suboptimality_gap`, `Optimization.blockSumTieWitness_lmo_segment`, `Optimization.blockSumTieWitness_lmo_nonunique`, `Optimization.blockMaxWitness_suboptimality_gap`.

**Literature-linked results**

- *theorem, close match* — Closed-form global minimizers for block-l2, block-maximum, and active-set block-sum regularized linear subproblems, block-sum unit-ball LMOs, and tie non-uniqueness witnesses. (25 declarations; Nesterov 2012; Juditsky & Nemirovski 2015)

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Nesterov 2012](https://doi.org/10.1137/100802001), *Efficiency of Coordinate Descent Methods on Huge-Scale Optimization Problems*; [Juditsky & Nemirovski 2015](https://doi.org/10.1007/s10107-015-0876-3), *Solving variational inequalities with monotone operators on domains given by Linear Minimization Oracles*


### Dual Seminorms, Linear Minimization Oracles, and Regularized Linear Subproblems

`PaperLib.Optimization.SteepestDescent.DualNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SteepestDescent/DualNorm.lean) · 49 public theorems · 6 definitions · 834 lines

Flags: 2 formalization caveats

Finite-dimensional seminorm equivalence and unit-sphere compactness, dual seminorms on real inner product spaces, dual-norm pair duality (`TauCeti.IsDualNormPair`), dual-gradient / linear minimization oracle (LMO) sets (`Optimization.IsDualGrad`, `Optimization.IsBallDualGrad`), exact closed-form solutions and optimality characterizations of the regularized linear subproblem $\min_y \langle g, y - x \rangle + \frac{1}{2\eta} p(y - x)^2$, and concrete $\ell_\infty$/$\ell_1$ non-uniqueness witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- **Finite-dimensional compactness & norm equivalence (`Seminorm`)**: `Seminorm.IsDefinite.exists_norm_le_mul`, `Seminorm.IsDefinite.isCompact_sphere_one`, `Seminorm.IsDefinite.isCompact_closedBall_one`, `Seminorm.IsDefinite.sphere_one_nonempty` (re-exporting `Seminorm.exists_le_mul_norm` from `PaperLib.MeasureTheory.Geometric.Kirchheim` and `Seminorm.continuous_of_finiteDimensional` from `TauCeti.Topology.Algebra.Module.FiniteDimension`).
- **Dual seminorm & `TauCeti.IsDualNormPair` bridge (`Optimization`)**: `Optimization.dualNorm`, `Optimization.dualNorm_def`, `Optimization.bddAbove_inner_sphere_one`, `Optimization.image_inner_sphere_one_nonempty`, `Optimization.dualNorm_nonneg`, `Optimization.dualNorm_zero`, `Optimization.inner_le_dualNorm_mul`, `Optimization.dualNorm_le_of_forall_sphere_le`, `Optimization.dualNorm_smul`, `Optimization.dualNorm_neg`, `Optimization.dualNorm_add_le`, `Optimization.dualNorm_eq_sSup_closedBall`, `Optimization.dualSeminorm`, `Optimization.dualSeminorm_def`, `Optimization.dualSeminorm_apply`, `Optimization.isDefinite_dualSeminorm`, `Optimization.exists_dualNorm_le_one_inner_eq`, `Optimization.isDualNormPair_dualSeminorm`, `Optimization.dualNorm_normSeminorm`.
- **Dual gradient / LMO sets (`Optimization`)**: `Optimization.IsDualGrad`, `Optimization.isDualGrad_def`, `Optimization.isDualGrad_iff`, `Optimization.IsDualGrad.norm_eq_one`, `Optimization.IsDualGrad.inner_eq`, `Optimization.exists_isDualGrad`, `Optimization.IsDualGrad.smul_pos`, `Optimization.isDualGrad_smul_pos_iff`, `Optimization.IsDualGrad.neg`, `Optimization.isDualGrad_neg_iff`, `Optimization.IsDualGrad.smul_neg`, `Optimization.IsBallDualGrad`, `Optimization.isBallDualGrad_def`, `Optimization.isBallDualGrad_iff`, `Optimization.IsDualGrad.isBallDualGrad`, `Optimization.exists_isBallDualGrad`, `Optimization.isBallDualGrad_iff_isDualGrad_of_ne_zero`.
- **Regularized linear subproblem (`Optimization`)**: `Optimization.regLinearObj`, `Optimization.regLinearObj_def`, `Optimization.neg_half_mul_dualNorm_sq_le_regLinearObj`, `Optimization.regLinearObj_sub_smul_dualGrad`, `Optimization.isMinOn_regLinearObj_sub_smul_dualGrad`, `Optimization.isMinOn_regLinearObj_iff`, `Optimization.eq_sub_smul_of_isMinOn_regLinearObj`, `Optimization.eq_of_isMinOn_regLinearObj_zero`.
- **Concrete $\ell_\infty$ witness on `EuclideanSpace ℝ (Fin 2)` (`Optimization`)**: `Optimization.lInfSeminormFinTwo`, `Optimization.lInfSeminormFinTwo_def`, `Optimization.lInfSeminormFinTwo_apply`, `Optimization.isDefinite_lInfSeminormFinTwo`, `Optimization.dualNorm_lInfSeminormFinTwo`, `Optimization.exists_two_isDualGrad_lInfSeminormFinTwo`, `Optimization.exists_two_isMinOn_regLinearObj_lInfSeminormFinTwo`.

**Literature-linked results**

- *theorem, close match* — Finite-dimensional seminorm equivalence and unit-sphere compactness, dual-norm Fenchel–Cauchy–Schwarz duality, LMO attainment, closed-form regularized steepest-descent minimizers, and l-infinity/l1 tie witnesses. (49 declarations; Juditsky & Nemirovski 2015; Nesterov 2012)

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Juditsky & Nemirovski 2015](https://doi.org/10.1007/s10107-015-0876-3), *Solving variational inequalities with monotone operators on domains given by Linear Minimization Oracles*; [Nesterov 2012](https://doi.org/10.1137/100802001), *Efficiency of Coordinate Descent Methods on Huge-Scale Optimization Problems*


### Kantorovich Inequality, Steepest-Descent Convergence Rate, and Least-Squares Conditioning

`PaperLib.Optimization.SteepestDescent.Kantorovich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SteepestDescent/Kantorovich.lean) · 57 public theorems · 3 definitions · 1,166 lines

Flags: 2 formalization caveats

Quantitative spectral-conditioning convergence theory for exact steepest descent (`m = 1` cyclic steepest descent) on strictly convex Euclidean quadratics and nonsingular linear least-squares problems:

1. **Kantorovich factor and inequality**: defines `Optimization.kantorovichFactor` (`(lamMin + lamMax) ^ 2 / (4 * lamMin * lamMax)`) and `Optimization.kantorovichQuotient` (`⟪x, A x⟫ * ⟪x, A⁻¹ x⟫ / ‖x‖ ^ 4`), proves `1 ≤ kantorovichFactor lamMin lamMax`, condition-number rewrites, `kantorovich_rate_lt_one`, and bridges `Optimization.euclideanLin` Rayleigh bounds and `Matrix.IsHermitian.{min,max}Eigenvalue` / `Matrix.l2CondNumber` to `Matrix.re_inner_mul_re_inner_inv_le_kantorovich`.
2. **One-step steepest-descent contraction**: relates `quadSteepestObj A c x - q(x_*)` to `(1 / 2) * ⟪g, A⁻¹ g⟫`, deriving the exact Kantorovich contraction `q(xNext) - q(x_*) ≤ (1 - 2 / (κ + 1)) ^ 2 * (q(x) - q(x_*))` both under explicit Rayleigh bounds and intrinsically with `A.l2CondNumber`.
3. **Multi-step `m = 1` CSD rate and R-linear convergence**: proves the `k`-step objective decay `quadSteepestObj_csd_le_pow`, the Euclidean error bound `norm_csdError_le_sqrt_cond_mul_pow`, root-factor upper bounds, `Optimization.convergesRLinearlyTo_csd_of_posDef`, and `Optimization.tendsto_csd_of_posDef`.
4. **Least-squares conditioning and rate**: imports `Matrix.l2CondNumber_transpose_mul_self` (`(Jᵀ * J).l2CondNumber = J.l2CondNumber ^ 2`) and `Optimization.leastSquaresObj`, provides `Optimization.hasGradientAt_leastSquaresObj`, the matrix-affine wrapper `Optimization.quadLeastSquaresObj` with `quadLeastSquaresObj_eq_quadSteepestObj`, and proves the squared-condition steepest-descent rate `(1 - 2 / (J.l2CondNumber ^ 2 + 1)) ^ 2`.
5. **Sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`**: exact attainment of the Kantorovich bound at `A = diag(1, 3)` and `g = (1, 1)ᵀ`, exact step-by-step objective contraction and root factor `1 / 2` along `m = 1` CSD, and exact least-squares rate attainment `(3 / 5) ^ 2 = 9 / 25` at `J = diag(1, 2)`.

**Main declarations**

- `Optimization.kantorovichFactor`, `Optimization.kantorovichFactor_def`, `Optimization.one_le_kantorovichFactor`, `Optimization.kantorovichFactor_eq_cond_div`, `Optimization.kantorovich_factor_eq_cond_div`, `Optimization.kantorovich_rate_lt_one`, `Optimization.kantorovichQuotient`, `Optimization.kantorovichQuotient_def`, `Optimization.one_le_kantorovichQuotient`, `Optimization.kantorovich_ineq`, `Optimization.inner_mul_inner_inv_le_kantorovich`, `Optimization.kantorovich_ineq_spectral`, `Optimization.inner_mul_inner_inv_le_kantorovich_l2Cond`.
- `Optimization.quadSteepestObj_sub_quadMinimizer_eq_half_inner_grad_inv`, `Optimization.quadSteepestObj_steepestDescentStep_quadExactStepsize_le_kantorovich`, `Optimization.quadSteepestObj_steepestDescentStep_quadExactStepsize_le_l2CondNumber`.
- `Optimization.quadSteepestObj_csd_le_pow`, `Optimization.quadSteepestObj_csd_le_pow_l2CondNumber`, `Optimization.norm_csdError_le_sqrt_cond_mul_pow`, `Optimization.norm_csdError_le_sqrt_l2CondNumber_mul_pow`, `Optimization.rootConvergenceFactor_csd_le`, `Optimization.rootConvergenceFactor_csd_le_l2CondNumber`, `Optimization.convergesRLinearlyTo_csd_of_posDef`, `Optimization.tendsto_csd_of_posDef`.
- `Optimization.hasGradientAt_leastSquaresObj`, `Optimization.quadLeastSquaresObj`, `Optimization.quadLeastSquaresObj_def`, `Optimization.quadLeastSquaresObj_eq_leastSquaresObj`, `Optimization.quadLeastSquaresObj_eq_quadSteepestObj`, `Optimization.hasGradientAt_quadLeastSquaresObj`, `Optimization.quadLeastSquaresObj_minimizer_eq_zero`, `Optimization.quadLeastSquaresObj_steepestDescentStep_le`, `Optimization.leastSquaresObj_steepestDescentStep_le`.
- `Optimization.fin2_kantorovich_sharp_witness`, `Optimization.fin2_kantorovich_rate_witness`, `Optimization.fin2_leastSquares_rate_witness`.

**Literature-linked results**

- *theorem, exact match* — Kantorovich inequality via extreme eigenvalues and condition numbers, exact one-step quadratic energy contraction ((kappa - 1)/(kappa + 1))^2, global R-linear steepest-descent rate, and squared conditioning on normal equations. (57 declarations; Akaike 1959; Forsythe 1968; Barzilai & Borwein 1988)

**Sources**: [Luenberger & Ye 2008](https://doi.org/10.1007/978-0-387-74503-9), *Linear and Nonlinear Programming*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Akaike 1959](https://doi.org/10.1007/bf01831719), *On a successive transformation of probability distribution and its application to the analysis of the optimum gradient method*; [Forsythe 1968](https://doi.org/10.1007/bf02165472), *On the asymptotic directions of the s-dimensional optimum gradient method*; [Barzilai & Borwein 1988](https://doi.org/10.1093/imanum/8.1.141), *Two-Point Step Size Gradient Methods*


### Steepest Descent and Cyclic Steepest Descent on Strictly Convex Quadratics

`PaperLib.Optimization.SteepestDescent.Quadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SteepestDescent/Quadratic.lean) · 128 public theorems · 10 definitions · 1,275 lines

Flags: 2 formalization caveats

Reusable finite-dimensional optimization infrastructure for exact steepest descent and cyclic steepest descent (CSD) on strictly convex quadratic objectives over genuine Euclidean $\ell_2$ spaces `EuclideanSpace ℝ ι`:

- Coordinate-free Euclidean matrix action `Optimization.euclideanLin` (requiring no `[DecidableEq ι]`), diagonal evaluation, `Matrix.toEuclideanLin` agreement, inner-product symmetry, and positive-definite invertibility bridges (`Matrix.PosDef.isSymm_real`, `Optimization.isUnit_det_of_posDef`).
- Quadratic objective `Optimization.quadSteepestObj` ($q(x) = \frac{1}{2}\langle x, Ax\rangle - \langle c, x\rangle$), algebraic gradient `Optimization.quadGrad` ($g = Ax - c$), global minimizer `Optimization.quadMinimizer` ($x_* = A^{-1}c$), error vector `Optimization.quadError` ($e = x - x_*$), and Rayleigh exact stepsize `Optimization.quadExactStepsize` ($\alpha^{\mathrm{SD}} = \langle g, g\rangle / \langle g, Ag\rangle$).
- Hilbert-space calculus gradient `HasGradientAt`, strict convexity `StrictConvexOn`, second-order Taylor and quadratic growth identities around `Optimization.quadMinimizer`, optimal objective value formulas, Rayleigh sandwich bounds, global minimizer uniqueness, and exact line-search decrease, optimality, and strict uniqueness via `Optimization.descentLineObj` and `Optimization.IsExactLineSearchStep`.
- Cyclic steepest descent `Optimization.cyclicSteepestDescent` with cycle length `m`, auxiliary trajectories `Optimization.csdGrad`, `Optimization.csdError`, and `Optimization.csdStepsize`, single-step and polynomial cycle-block operator-power recurrences, stationary absorption, and single-eigenspace and one-dimensional exact one-step termination.

**Main declarations**

- **Euclidean matrix action & SPD bridges**: `Matrix.PosDef.isSymm_real`, `Optimization.euclideanLin`, `Optimization.euclideanLin_def`, `Optimization.euclideanLin_ofLp`, `Optimization.euclideanLin_apply_coord`, `Optimization.euclideanLin_zero`, `Optimization.euclideanLin_one`, `Optimization.euclideanLin_add`, `Optimization.euclideanLin_sub`, `Optimization.euclideanLin_smul`, `Optimization.euclideanLin_mul`, `Optimization.euclideanLin_mul_apply`, `Optimization.euclideanLin_diagonal`, `Optimization.euclideanLin_eq_toEuclideanLin`, `Optimization.inner_eq_dotProduct_ofLp`, `Optimization.inner_euclideanLin_right`, `Optimization.inner_euclideanLin_left`, `Optimization.inner_euclideanLin_symm`, `Optimization.inner_euclideanLin_symm_of_isHermitian`, `Optimization.inner_euclideanLin_symm_of_posDef`, `Optimization.inner_euclideanLin_diagonal`, `Optimization.inner_euclideanLin_nonneg_of_posSemidef`, `Optimization.inner_euclideanLin_pos_of_posDef`, `Optimization.inner_euclideanLin_nonneg_of_posDef`, `Optimization.inner_euclideanLin_eq_zero_iff_of_posDef`, `Optimization.euclideanLin_injective_of_posDef`, `Optimization.euclideanLin_eq_zero_iff_of_posDef`, `Optimization.isUnit_det_of_posDef`, `Optimization.euclideanLin_inv_euclideanLin_of_posDef`, `Optimization.euclideanLin_euclideanLin_inv_of_posDef`, `Optimization.euclideanLin_inv_of_eigenvector`.
- **Quadratic objective, gradient, minimizer, error & exact stepsize**: `Optimization.quadSteepestObj`, `Optimization.quadGrad`, `Optimization.quadGrad_sub_smul`, `Optimization.quadGrad_steepestDescentStep`, `Optimization.quadMinimizer`, `Optimization.quadGrad_quadMinimizer_of_posDef`, `Optimization.quadGrad_eq_zero_iff_of_posDef`, `Optimization.quadError`, `Optimization.quadGrad_eq_euclideanLin_quadError_of_posDef`, `Optimization.quadError_eq_euclideanLin_inv_quadGrad_of_posDef`, `Optimization.quadExactStepsize`, `Optimization.quadExactStepsize_of_ne_zero`, `Optimization.quadExactStepsize_eq_div`, `Optimization.quadExactStepsize_smul`, `Optimization.quadExactStepsize_of_eigenvector`.
- **Calculus gradient, strict convexity, global minimizer & exact line search**: `Optimization.hasGradientAt_quadSteepestObj`, `Optimization.hasGradientAt_quadSteepestObj_of_posDef`, `Optimization.gradient_quadSteepestObj`, `Optimization.quadSteepestObj_sub_eq_of_isSymm`, `Optimization.quadSteepestObj_add_eq_of_isSymm`, `Optimization.strictConvexOn_quadSteepestObj_of_posDef`, `Optimization.quadSteepestObj_quadMinimizer_of_posDef`, `Optimization.quadSteepestObj_quadMinimizer_eq_neg_half_inner`, `Optimization.quadSteepestObj_sub_quadMinimizer_of_posDef`, `Optimization.isMinOn_quadSteepestObj_quadMinimizer`, `Optimization.quadSteepestObj_le_quadMinimizer_iff`, `Optimization.quadSteepestObj_quadMinimizer_lt_of_ne`, `Optimization.isMinOn_univ_quadSteepestObj_iff`, `Optimization.quadExactStepsize_pos`, `Optimization.quadExactStepsize_nonneg`, `Optimization.quadExactStepsize_pos_iff`, `Optimization.quadExactStepsize_eq_zero_iff`, `Optimization.quadExactStepsize_mem_Icc_of_rayleigh_bounds`, `Optimization.descentLineObj_quadSteepestObj_eq_of_isSymm`, `Optimization.descentLineObj_quadSteepestObj_sub_quadExactStepsize`, `Optimization.quadSteepestObj_steepestDescentStep_quadExactStepsize`, `Optimization.quadSteepestObj_steepestDescentStep_quadExactStepsize_of_ne_zero`, `Optimization.quadSteepestObj_steepestDescentStep_quadExactStepsize_lt`, `Optimization.descentLineObj_quadSteepestObj_gt_of_ne`, `Optimization.isExactLineSearchStep_quadExactStepsize`, `Optimization.isPositiveExactLineSearchStep_quadExactStepsize`, `Optimization.isExactLineSearchStep_quadSteepestObj_iff`, `Optimization.existsUnique_isExactLineSearchStep_quadSteepestObj`, `Optimization.isPositiveExactLineSearchStep_quadSteepestObj_iff`, `Optimization.inner_quadGrad_steepestDescentStep_quadExactStepsize`.
- **Cyclic steepest descent, operator-power cycle blocks & termination**: `Optimization.cyclicSteepestDescent`, `Optimization.csdGrad`, `Optimization.csdError`, `Optimization.csdStepsize`, `Optimization.cyclicSteepestDescent_succ`, `Optimization.cyclicSteepestDescent_succ_sub`, `Optimization.csdStepsize_mul_left`, `Optimization.csdStepsize_cycle_offset`, `Optimization.cyclicSteepestDescent_cycle_step`, `Optimization.csdGrad_succ`, `Optimization.csdGrad_cycle_step`, `Optimization.csdGrad_diagonal_succ_ofLp`, `Optimization.csdGrad_eq_euclideanLin_csdError`, `Optimization.csdError_eq_euclideanLin_inv_csdGrad`, `Optimization.csdError_succ`, `Optimization.csdGrad_cycle_pow`, `Optimization.csdError_cycle_pow`, `Optimization.cyclicSteepestDescent_cycle_eq_add_pow_error`, `Optimization.cyclicSteepestDescent_cycle_eq_sub_sum_pow_grad`, `Optimization.csdGrad_mul_succ`, `Optimization.csdError_mul_succ`, `Optimization.cyclicSteepestDescent_eq_of_csdGrad_eq_zero`, `Optimization.csdGrad_eq_zero_of_le`, `Optimization.quadExactStepsize_csdGrad_eq_zero_of_le`, `Optimization.cyclicSteepestDescent_eq_quadMinimizer_of_csdGrad_eq_zero`, `Optimization.csdError_eq_zero_of_csdGrad_eq_zero`, `Optimization.csdGrad_cycle_succ_eq_zero_of_eigenvector`, `Optimization.csdGrad_one_eq_zero_of_eigenvector`, `Optimization.csdGrad_eq_zero_of_eigenvector`, `Optimization.cyclicSteepestDescent_eq_quadMinimizer_of_eigenvector`, `Optimization.csdError_eq_zero_of_eigenvector`, `Optimization.euclideanLin_apply_of_unique`, `Optimization.csdGrad_eq_zero_of_unique`, `Optimization.cyclicSteepestDescent_eq_quadMinimizer_of_unique`, `Optimization.csdError_eq_zero_of_unique`, `Optimization.csdGrad_eq_zero_of_subsingleton`.

**Literature-linked results**

- *theorem, close match* — Positive-definite quadratic optimality, exact Cauchy step energy identity, gradient orthogonality, invariant-eigenspace polynomial residual dynamics, and finite termination on low-dimensional eigenspaces. (128 declarations; Barzilai & Borwein 1988; Dai & Yuan 2005; Akaike 1959; Forsythe 1968)

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Luenberger & Ye 2008](https://doi.org/10.1007/978-0-387-74503-9), *Linear and Nonlinear Programming*; [Barzilai & Borwein 1988](https://doi.org/10.1093/imanum/8.1.141), *Two-Point Step Size Gradient Methods*; [Dai & Yuan 2005](https://doi.org/10.3934/jimo.2005.1.181), *Analysis of monotone gradient methods*; [Akaike 1959](https://doi.org/10.1007/bf01831719), *On a successive transformation of probability distribution and its application to the analysis of the optimum gradient method*; [Forsythe 1968](https://doi.org/10.1007/bf02165472), *On the asymptotic directions of the s-dimensional optimum gradient method*


### Ortega–Rheinboldt Root-Convergence Factors and R-Superlinear / R-Linear Rates

`PaperLib.Optimization.SteepestDescent.RootConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SteepestDescent/RootConvergence.lean) · 92 public theorems · 5 definitions · 1,422 lines

Reusable Layer 3 infrastructure for Ortega–Rheinboldt root-convergence rate theory on pseudometric, metric, and seminormed/normed spaces, avoiding Mathlib's `sInf ∅ = 0` real `limsup` totalization pitfall on unbounded sequences by valuing the root-convergence factor in `ℝ≥0∞`:

1. **Root-convergence factor and rate predicates**:
- `Optimization.rootConvergenceFactor`: `limsup_{k → ∞} ofReal (dist (x k) xStar ^ (1 / k))` in `ℝ≥0∞`, with constant-sequence evaluation, eventual-equality congruence, distance-comparison monotonicity, and guarded real `Filter.limsup` / `Tendsto` bridges.
- `Optimization.ConvergesRSuperlinearlyTo` (`rootConvergenceFactor = 0`), `Optimization.ConvergesRLinearlyWithFactor` (`0 < ρ < 1` with factor `ofReal ρ`), and `Optimization.ConvergesStrictlyRLinearlyTo` (`rootConvergenceFactor ∈ (0, 1)`), bridged to the geometric-envelope predicate `Optimization.ConvergesRLinearlyTo` (`rootConvergenceFactor < 1`).
2. **Equivalences and Ortega–Rheinboldt Q-superlinear majorant theorem**:
- Convergence (`Tendsto x atTop (𝓝 xStar)`), summability, and metric limit uniqueness whenever `rootConvergenceFactor x xStar < 1`.
- Equivalence of `ConvergesRSuperlinearlyTo x xStar` with `dist (x k) xStar ^ (1 / k) → 0`, with `Tendsto x atTop (𝓝 xStar) ∧ limsup_ℝ = 0`, with eventual `r ^ k` bounds for all `r > 0`, and with existence of a positive (or nonnegative) Q-superlinear majorant sequence `v → 0`.
3. **Q-to-R bridges and mutual exclusion**:
- `ConvergesQLinearlyTo.rootConvergenceFactor_le`, `ConvergesQSuperlinearlyTo` implies `ConvergesRSuperlinearlyTo`, decomposition of `ConvergesRLinearlyTo` into strict R-linear or R-superlinear convergence, and mutual exclusion between positive root factor and R-superlinear convergence.
4. **Fixed-stride subsequence geometric lower bounds and periodic contraction factors**:
- Subsequence geometric lower bound `c * q ^ ℓ ≤ dist (x (m * ℓ)) xStar` forces `ofReal (q ^ (1 / m)) ≤ rootConvergenceFactor x xStar` and refutes R-superlinear convergence.
- Exact root limit and `ConvergesRLinearlyWithFactor` for `m`-step scaled sequences `dist (x (k + m)) xStar = q * dist (x k) xStar` with positive initial cycle errors, plus seminormed/normed specializations at `0` (including `m = 1` and scalar-multiple periodicity).
5. **Concrete sharpness witnesses on `ℝ`**:
- Geometric decay `(1 / 2) ^ k` (`ConvergesRLinearlyWithFactor` with factor `1 / 2`).
- Stalled superlinear sequence `stalledSuperlinearSeq` converging R-superlinearly to `0` while failing `ConvergesQLinearlyTo` for every factor `r`.
- Unbounded sequence `2 ^ (k ^ 2)` with `rootConvergenceFactor = ⊤` despite unguarded real `Filter.limsup` evaluating to `sInf ∅ = 0`.

**Main declarations**

- `rootConvergenceFactor`, `rootConvergenceFactor_def`, `rootConvergenceFactor_const`, `rootConvergenceFactor_congr`, `rootConvergenceFactor_le_of_eventually_dist_le`, `rootConvergenceFactor_eq_ofReal_limsup`, `isBoundedUnder_root_of_tendsto`, `rootConvergenceFactor_eq_ofReal_limsup_of_tendsto`, `rootConvergenceFactor_eq_of_tendsto_root`.
- `ConvergesRSuperlinearlyTo`, `convergesRSuperlinearlyTo_def`, `convergesRSuperlinearlyTo_iff`, `convergesRSuperlinearlyTo_congr`, `convergesRSuperlinearlyTo_const`.
- `ConvergesRLinearlyWithFactor`, `convergesRLinearlyWithFactor_def`, `convergesRLinearlyWithFactor_iff`, `convergesRLinearlyWithFactor_congr`, `ConvergesRLinearlyWithFactor.factor_unique`.
- `ConvergesStrictlyRLinearlyTo`, `convergesStrictlyRLinearlyTo_def`, `convergesStrictlyRLinearlyTo_iff`, `convergesStrictlyRLinearlyTo_congr`, `ConvergesRLinearlyWithFactor.convergesStrictlyRLinearlyTo`, `convergesStrictlyRLinearlyTo_iff_exists_factor`.
- `rootConvergenceFactor_le_of_eventually_le_mul_pow`, `rootConvergenceFactor_le_of_eventually_le_pow`, `eventually_dist_le_pow_of_rootConvergenceFactor_lt`, `convergesRLinearlyTo_iff_rootConvergenceFactor_lt_one`, `rootConvergenceFactor_lt_one_iff_exists_forall_le_mul_pow`, `tendsto_of_rootConvergenceFactor_lt_one`, `summable_dist_of_rootConvergenceFactor_lt_one`, `ConvergesRSuperlinearlyTo.tendsto`, `ConvergesRLinearlyWithFactor.tendsto`, `ConvergesStrictlyRLinearlyTo.tendsto`, `eq_of_rootConvergenceFactor_lt_one`, `ConvergesRSuperlinearlyTo.unique_limit`, `ConvergesRLinearlyWithFactor.unique_limit`, `ConvergesStrictlyRLinearlyTo.unique_limit`, `convergesRSuperlinearlyTo_iff_tendsto_root_zero`, `convergesRSuperlinearlyTo_iff_tendsto_and_limsup_zero`, `convergesRSuperlinearlyTo_iff_forall_eventually_le_pow`, `convergesRSuperlinearlyTo_iff_exists_qSuperlinear_majorant`, `convergesRSuperlinearlyTo_iff_exists_nonneg_qSuperlinear_majorant`.
- `ConvergesQLinearlyTo.rootConvergenceFactor_le`, `ConvergesQLinearlyTo.rootConvergenceFactor_lt_one`, `rootConvergenceFactor_le_of_limsup_ennreal_dist_div_le`, `rootConvergenceFactor_lt_one_of_limsup_ennreal_dist_div_le`, `rootConvergenceFactor_le_of_limsup_dist_div_le`, `rootConvergenceFactor_lt_one_of_limsup_dist_div_le`, `ConvergesQSuperlinearlyTo.convergesRSuperlinearlyTo`, `ConvergesRSuperlinearlyTo.convergesRLinearlyTo`, `ConvergesStrictlyRLinearlyTo.convergesRLinearlyTo`, `ConvergesRLinearlyWithFactor.convergesRLinearlyTo`, `convergesRLinearlyTo_iff_strictly_or_superlinear`, `ConvergesStrictlyRLinearlyTo.not_convergesRSuperlinearlyTo`, `ConvergesRLinearlyWithFactor.not_convergesRSuperlinearlyTo`, `ConvergesStrictlyRLinearlyTo.not_convergesQSuperlinearlyTo`, `ConvergesRLinearlyWithFactor.not_convergesQSuperlinearlyTo`.
- `le_rootConvergenceFactor_of_subseq_geom_lower`, `not_convergesRSuperlinearlyTo_of_subseq_geom_lower`, `tendsto_root_of_periodic_dist_mul`, `rootConvergenceFactor_eq_of_periodic_dist_mul`, `convergesRLinearlyWithFactor_of_periodic_dist_mul`, `rootConvergenceFactor_sub_zero`, `convergesRSuperlinearlyTo_sub_zero_iff`, `convergesRLinearlyWithFactor_sub_zero_iff`, `convergesStrictlyRLinearlyTo_sub_zero_iff`, `le_rootConvergenceFactor_zero_of_subseq_norm_geom_lower`, `not_convergesRSuperlinearlyTo_zero_of_subseq_norm_geom_lower`, `tendsto_root_zero_of_periodic_norm_mul`, `rootConvergenceFactor_zero_of_periodic_norm_mul`, `convergesRLinearlyWithFactor_zero_of_periodic_norm_mul`, `convergesRLinearlyWithFactor_zero_of_periodic_smul`, `convergesRLinearlyWithFactor_zero_of_norm_succ_eq_mul`, `not_convergesRSuperlinearlyTo_zero_of_norm_succ_eq_mul`.
- `rootConvergenceFactor_pow`, `convergesRLinearlyWithFactor_pow`, `abs_half_pow_rpow_inv`, `convergesRLinearlyWithFactor_half_pow`, `convergesStrictlyRLinearlyTo_half_pow`, `not_convergesRSuperlinearlyTo_half_pow`, `stalledSuperlinearSeq`, `stalledSuperlinearSeq_def`, `stalledSuperlinearSeq_two_mul`, `stalledSuperlinearSeq_two_mul_add_one`, `convergesRSuperlinearlyTo_stalledSuperlinearSeq`, `not_convergesQLinearlyTo_stalledSuperlinearSeq`, `isBoundedUnder_ratio_stalledSuperlinearSeq`, `limsup_ennreal_ratio_stalledSuperlinearSeq`, `limsup_ratio_stalledSuperlinearSeq`, `exists_convergesRSuperlinearlyTo_and_not_convergesQLinearlyTo`, `abs_two_pow_sq_rpow_inv`, `tendsto_root_two_pow_sq_atTop`, `rootConvergenceFactor_two_pow_sq`, `not_convergesRSuperlinearlyTo_two_pow_sq`, `real_limsup_root_two_pow_sq_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Root-factor monotonicity, eventual-equality invariance, equivalence with geometric error envelopes, norm-equivalence stability, Q-rate implications, and separation from Q-linear monotonicity. (92 declarations; Dai & Yuan 2005; Barzilai & Borwein 1988; Forsythe 1968)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Dai & Yuan 2005](https://doi.org/10.3934/jimo.2005.1.181), *Analysis of monotone gradient methods*; [Barzilai & Borwein 1988](https://doi.org/10.1093/imanum/8.1.141), *Two-Point Step Size Gradient Methods*; [Forsythe 1968](https://doi.org/10.1007/bf02165472), *On the asymptotic directions of the s-dimensional optimum gradient method*


