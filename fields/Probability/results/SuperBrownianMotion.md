# Super Brownian Motion

Area `PaperLib.Probability.SuperBrownianMotion` of DeepMind's PaperLib: 13 modules, 280 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 8 | Super-Brownian Motion, Weighted Occupation Functionals, and Range Radius |
| `BranchingMechanism` | 53 | Continuous-State Branching Mechanisms and Secant Slopes |
| `BrownianSemigroup` | 24 | Brownian Heat Semigroup on Euclidean Space |
| `CumulantComparison` | 8 | Comparison, Semigroup Time-Shift, and Branching-Mechanism Bounds for Cumulant Equations |
| `CumulantEquation` | 28 | Nonlinear Cumulant Equations: Mild Well-Posedness, A Priori Bounds, and Comparison |
| `CumulantFeynmanKac` | 5 | Nonlinear Feynman–Kac Formula, Strong Markov Exit Bounds, and Iscoe's Quadratic Barrier |
| `EuclideanWiener` | 34 | Canonical Euclidean Wiener Path Law, Strong Markov Exit, and Quantitative Tails |
| `Historical` | 29 | Historical Critical Super-Brownian Motion, Perkins' Modulus, and Ancestral Extinction |
| `LogLaplaceMass` | 8 | Semigroup, Scaling, Lipschitz Propagation, and $L^1$ Mass Evolution for Log-Laplace Solutions |
| `LogLaplacePDE` | 26 | Mild Log-Laplace Semilinear Heat Equation for Critical Super-Brownian Motion |
| `LogLaplaceTail` | 15 | Minimal Blow-Up Solutions and Uniform Gaussian Tail Bounds for the Log-Laplace PDE |
| `Process` | 21 | Critical Binary-Branching Super-Brownian Motion: Laplace Functionals, Void Laws, and Moments |
| `QuadraticBarrier` | 21 | Linear Stopped Feynman–Kac Disintegration and Radial Quadratic Blow-Up Barrier |

### Super-Brownian Motion, Weighted Occupation Functionals, and Range Radius

`PaperLib.Probability.SuperBrownianMotion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/Basic.lean) · 8 public theorems · 2 definitions · 452 lines

Flags: 1 formalization caveat

This module defines the time-$0$ terminal and weighted-occupation Laplace functional predicate `ProbabilityTheory.IsSuperBrownianMotion` for finite-measure-valued processes associated with a continuous-path law family `P` and branching mechanism parameters `(β, α, n)`, together with the support range radius `ProbabilityTheory.superBrownianRangeRadius`:

1. **Laplace functional predicate (`IsSuperBrownianMotion`)**: a right-continuous finite-measure-valued process $\{X_t\}_{t \ge 0}$ with $X_0 = \mu$ a.s. whose joint Laplace functional of $X_t(g)$ and the weighted occupation time $\int_0^t X_s(\phi)\,\mathrm{d}s$ is $$\mathbb{E}\!\left[\exp\!\left(-X_t(g) - \int_0^t X_s(\phi)\,\mathrm{d}s\right)\right] = \exp\!\left(-\int_S \mathrm{cumulantSolution}\;P\;\beta\;\alpha\;n\;g\;\phi\;t\;x\, \mathrm{d}\mu(x)\right).$$ This predicate does not impose the Markov transition-semigroup property or Brownian path-law hypotheses on `P`.
2. **Single-time and Dirac initial-measure specializations (`IsSuperBrownianMotion.laplace_single`, `IsSuperBrownianMotion.laplace_single_dirac`, `IsSuperBrownianMotion.laplace_weighted_occupation_dirac`)**.
3. **Range radius and Laplace tail bridges (`superBrownianRangeRadius`, `measureReal_superBrownianRangeRadius_ge_of_pos_integral`, `IsSuperBrownianMotion.probReal_pos_integral_ge`, `IsSuperBrownianMotion.probReal_rangeRadius_ge_ge_of_pos_integral`, `IsSuperBrownianMotion.probReal_rangeRadius_ge_le_of_tendsto`, `IsSuperBrownianMotion.probReal_rangeRadius_ge_le_of_forall_nat`)**: relates upper range deviations $\{R_t \ge M\}$ to positive terminal integrals and weighted occupation integrals.
4. **Canonical realizations (`isSuperBrownianMotion_zero`, `isSuperBrownianMotion_const_zero_branching`)**.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSuperBrownianMotion`, `laplace_single`, `laplace_weighted_occupation_dirac`, `laplace_single_dirac`, `probReal_pos_integral_ge`, `superBrownianRangeRadius`, `probReal_rangeRadius_ge_ge_of_pos_integral`, `probReal_rangeRadius_ge_le_of_forall_nat`, `isSuperBrownianMotion_zero`, `isSuperBrownianMotion_const_zero_branching`

**Sources**: [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Li 2010](https://doi.org/10.1007/978-3-642-15004-3), *Measure-Valued Branching Markov Processes*; [Watanabe 1968](https://doi.org/10.1215/kjm/1250524180), *A limit theorem of branching processes and continuous state branching processes*; [Iscoe 1986](https://doi.org/10.1007/bf00366274), *A weighted occupation time for a class of measured-valued branching processes*; [Iscoe 1988](https://doi.org/10.1214/aop/1176991895), *On the Supports of Measure-Valued Critical Branching Brownian Motion*


### Continuous-State Branching Mechanisms and Secant Slopes

`PaperLib.Probability.SuperBrownianMotion.BranchingMechanism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/BranchingMechanism.lean) · 53 public theorems · 4 definitions · 880 lines

Flags: 2 formalization caveats

This module develops Lévy–Khintchine continuous-state branching mechanisms on $[0, \infty)$: $$\psi(u) = -\beta u + \alpha u^2 + \int_{(0, \infty)} (e^{-u y} - 1 + u y)\,n(\mathrm{d}y), \qquad u \ge 0,$$ extended by $0$ on $(-\infty, 0)$, together with their secant slope $k(u) = \psi(u)/u$ for $u > 0$ and $k(0) = -\beta$ (extended by $-\beta$ for $u \le 0$).

**Main declarations**

- `ProbabilityTheory.IsBranchingLevyMeasure`, `ProbabilityTheory.IsBranchingLevyMeasure.integrableOn_sq_Ioc`, `ProbabilityTheory.IsBranchingLevyMeasure.integrableOn_id_Ioi_one`, `ProbabilityTheory.integrableOn_min_sq_id_Ici_iff_Ioi`.
- `ProbabilityTheory.branchingJumpIntegrand`, `ProbabilityTheory.branchingMechanism`, `ProbabilityTheory.branchingMechanismSecant`, `ProbabilityTheory.mul_branchingMechanismSecant_of_nonneg`.
- `ProbabilityTheory.branchingJumpIntegrand_le_min`, `ProbabilityTheory.abs_branchingJumpIntegrand_sub_le`, `ProbabilityTheory.integrableOn_branchingJumpIntegrand`.
- `ProbabilityTheory.quadratic_le_branchingMechanism`, `ProbabilityTheory.neg_mul_le_branchingMechanism`, `ProbabilityTheory.neg_sq_div_four_mul_le_branchingMechanism`, `ProbabilityTheory.abs_branchingMechanism_sub_le_of_mem_Icc`, `ProbabilityTheory.continuous_branchingMechanism`, `ProbabilityTheory.convexOn_branchingMechanism_Ici`.
- `ProbabilityTheory.neg_le_branchingMechanismSecant`, `ProbabilityTheory.abs_branchingMechanismSecant_le_of_mem_Icc`, `ProbabilityTheory.measurable_branchingMechanismSecant`, `ProbabilityTheory.tendsto_branchingMechanismSecant_nhdsWithin_zero`.
- `ProbabilityTheory.integrableOn_mul_log_rpow_Ici_iff_Ioi`, `ProbabilityTheory.isBranchingLevyMeasure_restrict_Ioo`, `ProbabilityTheory.integrableOn_mul_log_rpow_restrict_Ioo`, `ProbabilityTheory.restrict_Ioo_zero_two_ne_zero`, `ProbabilityTheory.not_isBranchingLevyMeasure_volume`.

**Sources**: [Li 2010](https://doi.org/10.1007/978-3-642-15004-3), *Measure-Valued Branching Markov Processes*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Watanabe 1968](https://doi.org/10.1215/kjm/1250524180), *A limit theorem of branching processes and continuous state branching processes*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*


### Brownian Heat Semigroup on Euclidean Space

`PaperLib.Probability.SuperBrownianMotion.BrownianSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/BrownianSemigroup.lean) · 24 public theorems · 1 definitions · 403 lines

This module develops the Brownian heat semigroup $P_t f$ on $\mathbb{R}^d$ (for any $d \ge 0$, with generator $\frac{1}{2}\Delta$, realized via `TauCeti.heatCauchyPotential` at time $t / 2$) and establishes its positivity, monotonicity, $L^\infty$-contraction, linearity, Chapman-Kolmogorov semigroup law, joint continuity, $C^\infty$ smoothing, $L^1(\mathbb{R}^d)$ mass conservation, parabolic rescaling, spatial translation equivariance, and Fubini/measurability properties for time-dependent kernels.

**Main declarations**

- `ProbabilityTheory.sbmHeatSemigroup`, `ProbabilityTheory.sbmHeatSemigroup_def`, `ProbabilityTheory.sbmHeatSemigroup_apply`, `ProbabilityTheory.sbmHeatSemigroup_of_nonpos`, `ProbabilityTheory.sbmHeatSemigroup_zero`, `ProbabilityTheory.sbmHeatSemigroup_of_pos`.
- `ProbabilityTheory.sbmHeatSemigroup_nonneg`, `ProbabilityTheory.sbmHeatSemigroup_mono`, `ProbabilityTheory.abs_sbmHeatSemigroup_le`, `ProbabilityTheory.sbmHeatSemigroup_const`, `ProbabilityTheory.sbmHeatSemigroup_add_fun`, `ProbabilityTheory.sbmHeatSemigroup_smul`, `ProbabilityTheory.sbmHeatSemigroup_sub_fun`, `ProbabilityTheory.abs_sbmHeatSemigroup_sub_le`.
- `ProbabilityTheory.sbmHeatSemigroup_semigroup`, `ProbabilityTheory.continuous_sbmHeatSemigroup`, `ProbabilityTheory.tendsto_sbmHeatSemigroup_zero`, `ProbabilityTheory.contDiff_sbmHeatSemigroup`, `ProbabilityTheory.integrable_sbmHeatSemigroup`, `ProbabilityTheory.integral_sbmHeatSemigroup_eq`, `ProbabilityTheory.sbmHeatSemigroup_rescale`, `ProbabilityTheory.sbmHeatSemigroup_translate`.
- `ProbabilityTheory.stronglyMeasurable_sbmHeatSemigroup_comp`, `ProbabilityTheory.intervalIntegrable_sbmHeatSemigroup`, `ProbabilityTheory.sbmHeatSemigroup_integral_sbmHeatSemigroup`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Watanabe 1968](https://doi.org/10.1215/kjm/1250524180), *A limit theorem of branching processes and continuous state branching processes*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*


### Comparison, Semigroup Time-Shift, and Branching-Mechanism Bounds for Cumulant Equations

`PaperLib.Probability.SuperBrownianMotion.CumulantComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/CumulantComparison.lean) · 8 public theorems · 0 definitions · 520 lines

This module develops structural properties of `ProbabilityTheory.cumulantSolution` on a Borel space `S` equipped with a Markov continuous-path law family `P`:

1. **Semigroup / Markov time-shift identity (`cumulantSolution_add_time`)**: $$v_{g,\varphi}(t + s, x) = v_{v_{g,\varphi}(t, \cdot),\,\varphi}(s, x).$$
2. **Time monotonicity under zero initial data (`cumulantSolution_mono_time_of_zero_left`)**: $t_1 \le t_2 \implies v_{0,\varphi}(t_1, x) \le v_{0,\varphi}(t_2, x)$.
3. **Branching-mechanism comparison (`cumulantSolution_le_of_branchingMechanism_le`)** and **zero-jump-measure domination (`cumulantSolution_le_zero_measure`)**: $v_{\beta,\alpha,n}(t, x) \le v_{\beta,\alpha,0}(t, x)$.
4. **Exact linear specialization (`cumulantSolution_linear_zero_source`)** and **first-moment upper bound (`cumulantSolution_zero_source_le_exp_mul_integral`)**: $v_{\beta,\alpha,n; g, 0}(t, x) \le e^{\beta t}\,\mathbb{E}_x[g(X_t)]$.
5. **Quadratic upper domination of branching mechanisms (`exists_quadratic_bound_branchingMechanism`)**: for every $\eta > 0$, there exists $A > 0$ such that $\psi_{\beta,\alpha,n}(u) \le \psi_{\beta-\eta, A, 0}(u)$ for all $u \ge 0$, yielding the lower comparison bound $v_{\beta-\eta, A, 0; g, 0}(t, x) \le v_{\beta,\alpha,n; g, 0}(t, x)$.

**Public declarations** (extracted from source; the module docstring lists none)

`cumulantSolution_add_time`, `cumulantSolution_mono_time_of_zero_left`, `cumulantSolution_le_of_branchingMechanism_le`, `cumulantSolution_le_zero_measure`, `cumulantSolution_linear_zero_source`, `cumulantSolution_zero_source_le_exp_mul_integral`, `exists_quadratic_bound_branchingMechanism`, `exists_quadratic_lower_comparison`

**Sources**: [Li 2010](https://doi.org/10.1007/978-3-642-15004-3), *Measure-Valued Branching Markov Processes*; [Dynkin 2002](https://doi.org/10.1090/coll/050), *Diffusions, Superdiffusions and Partial Differential Equations*; [Watanabe 1968](https://doi.org/10.1215/kjm/1250524180), *A limit theorem of branching processes and continuous state branching processes*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*; [Iscoe 1986](https://doi.org/10.1007/bf00366274), *A weighted occupation time for a class of measured-valued branching processes*


### Nonlinear Cumulant Equations: Mild Well-Posedness, A Priori Bounds, and Comparison

`PaperLib.Probability.SuperBrownianMotion.CumulantEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/CumulantEquation.lean) · 28 public theorems · 6 definitions · 1,459 lines

Flags: 1 formalization caveat

This module develops the mild Duhamel theory of nonlinear log-Laplace cumulant evolution equations for a Markov continuous-path law family $P = (P_x)_{x \in S}$ on a Borel state space $S$ and a Lévy–Khintchine branching mechanism $\psi$: $$v(t, x) = \int g(\omega(t))\,\mathrm{d}P_x(\omega) + \int_0^t \left(\int \varphi(\omega(s))\,\mathrm{d}P_x(\omega)\right)\mathrm{d}s

**Main declarations**

- `ProbabilityTheory.cumulantDuhamelOp`, `ProbabilityTheory.cumulantDuhamelOp_zero`, `ProbabilityTheory.measurable_cumulantDuhamelOp`, `ProbabilityTheory.IsMildCumulantSolution`, `ProbabilityTheory.cumulantSolution`.
- `ProbabilityTheory.IsMildCumulantSolution.eq_of_isMildCumulantSolution`, `ProbabilityTheory.existsUnique_isMildCumulantSolution`, `ProbabilityTheory.isMildCumulantSolution_cumulantSolution`, `ProbabilityTheory.eq_cumulantSolution_of_isMildCumulantSolution`, `ProbabilityTheory.measurable_cumulantSolution`, `ProbabilityTheory.cumulantSolution_zero`, `ProbabilityTheory.cumulantSolution_zero_data`.
- `ProbabilityTheory.cumulantSolution_nonneg`, `ProbabilityTheory.cumulantSolution_le_exp_mul`, `ProbabilityTheory.cumulantSolution_le_of_forall_nonneg_le_branchingMechanism`, `ProbabilityTheory.cumulantSolution_le_add_sq_div_four_mul`, `ProbabilityTheory.cumulantSolution_le_of_branchingMechanism_and_data_le`, `ProbabilityTheory.cumulantSolution_mono_data`.

**Sources**: [Li 2010](https://doi.org/10.1007/978-3-642-15004-3), *Measure-Valued Branching Markov Processes*; [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Watanabe 1968](https://doi.org/10.1215/kjm/1250524180), *A limit theorem of branching processes and continuous state branching processes*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*; [Iscoe 1986](https://doi.org/10.1007/bf00366274), *A weighted occupation time for a class of measured-valued branching processes*


### Nonlinear Feynman–Kac Formula, Strong Markov Exit Bounds, and Iscoe's Quadratic Barrier

`PaperLib.Probability.SuperBrownianMotion.CumulantFeynmanKac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/CumulantFeynmanKac.lean) · 5 public theorems · 0 definitions · 654 lines

This module links `ProbabilityTheory.cumulantSolution` with linear stopped Feynman–Kac representations (`ProbabilityTheory.linearStoppedFeynmanKac`) and radial quadratic blow-up barriers:

1. **Unstopped nonlinear Feynman–Kac formula (`cumulantSolution_eq_linearStoppedFeynmanKac_const`)**: with secant potential $k(r, y) := \mathrm{branchingMechanismSecant}\;\beta\;\alpha\;n\;(v(r, y))$, $$v(t, x) = \mathbb{E}_x\!\left[g(\omega_t)\,e^{-\int_0^t k(t - r, \omega_r)\,\mathrm{d}r} + \int_0^t \varphi(\omega_s)\, e^{-\int_0^s k(t - r, \omega_r)\,\mathrm{d}r}\,\mathrm{d}s\right].$$
2. **Stopped nonlinear Feynman–Kac formula (`cumulantSolution_eq_linearStoppedFeynmanKac_clampedStopTime`)**: under strong Markov disintegration at `clampedStopTime t τ`, $v(t, x) = \mathrm{linearStoppedFeynmanKac}\;P\;k\;(\lambda \_ y \mapsto \varphi(y))\;v\;t\; (\mathrm{clampedStopTime}\;t\;\tau)\;x$.
3. **Exterior-source stopped exit bounds (`cumulantSolution_binary_zero_le_stopped_exit`, `cumulantSolution_binary_zero_le_exp_mul_stopped_exit`)**: for any branching Lévy measure $n$, $g = 0$, $\beta \in \mathbb{R}$, $\alpha \ge 0$, and $\varphi(\omega_s) = 0$ for all $s < \sigma(\omega) := \mathrm{clampedStopTime}\;t\;\tau(\omega)$ $P_x$-almost surely, $$v_{\beta,\alpha,n;0,\varphi}(t, x) \le \int_{\{\tau \le t\}} e^{\beta\,\sigma(\omega)}\, v_{\beta,\alpha,n;0,\varphi}(t, \omega(\sigma(\omega)))\,\mathrm{d}P_x(\omega),$$ and when $\beta \ge 0$ this is bounded by $e^{\beta t}\int_{\{\tau \le t\}} v_{\beta,\alpha,n;0,\varphi}(t, \omega(\sigma(\omega)))\,\mathrm{d}P_x(\omega)$.
4. **Iscoe's stationary quadratic barrier upper bound (`cumulantSolution_le_radial_quadratic_barrier`)**: on $\mathbb{R}^d$ under `euclideanWienerPathLaw d`, if $\beta \ge 0$, $\alpha > 0$, $R > 0$, and $\varphi$ vanishes on $B(x_0, R)$, then for all $t \ge 0$, $$v_{\beta,\alpha,0;0,\varphi}(t, x_0) \le \frac{2(d + 6)}{\alpha R^2} + \frac{\beta}{\alpha}.$$

**Public declarations** (extracted from source; the module docstring lists none)

`cumulantSolution_eq_linearStoppedFeynmanKac_const`, `cumulantSolution_eq_linearStoppedFeynmanKac_clampedStopTime`, `cumulantSolution_binary_zero_le_stopped_exit`, `cumulantSolution_binary_zero_le_exp_mul_stopped_exit`, `cumulantSolution_le_radial_quadratic_barrier`

**Sources**: [Dynkin 2002](https://doi.org/10.1090/coll/050), *Diffusions, Superdiffusions and Partial Differential Equations*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*; [Iscoe 1986](https://doi.org/10.1007/bf00366274), *A weighted occupation time for a class of measured-valued branching processes*; [Iscoe 1988](https://doi.org/10.1214/aop/1176991895), *On the Supports of Measure-Valued Critical Branching Brownian Motion*


### Canonical Euclidean Wiener Path Law, Strong Markov Exit, and Quantitative Tails

`PaperLib.Probability.SuperBrownianMotion.EuclideanWiener` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/EuclideanWiener.lean) · 34 public theorems · 7 definitions · 1,472 lines

This module constructs the canonical `d`-dimensional Euclidean Wiener path law family `ProbabilityTheory.euclideanWienerPathLaw` on `C(ℝ≥0, EuclideanSpace ℝ (Fin d))`, defines the `ℝ≥0∞`-valued path first-exit time `ProbabilityTheory.pathFirstExitTime`, establishes its Markov, strong Feller, clamped-exit strong Markov, and heat-kernel / Dynkin generator identities, and proves quantitative Gaussian norm, running-maximum reflection, and ballistic Brownian-bridge tube estimates.

**Main declarations**

- `ProbabilityTheory.euclideanPathOfCoords`, `ProbabilityTheory.canonicalEuclideanWienerMeasure`, `ProbabilityTheory.euclideanWienerPathLaw`, `ProbabilityTheory.map_add_const_euclideanWienerPathLaw`, `ProbabilityTheory.euclideanPathCoord`, `ProbabilityTheory.isIndepBrownian_euclideanPathCoord`.
- `ProbabilityTheory.pathFirstExitTime`, `ProbabilityTheory.measurable_pathFirstExitTime`, `ProbabilityTheory.pathFirstExitTime_le_coe_iff_of_isOpen`, `ProbabilityTheory.mem_of_lt_clampedStopTime_pathFirstExitTime`, `ProbabilityTheory.notMem_of_pathFirstExitTime_le_coe`, `ProbabilityTheory.mem_frontier_of_pathFirstExitTime_le_coe`.
- `ProbabilityTheory.hasStrongMarkovAt_clampedStopTime_pathFirstExitTime_euclideanWienerPathLaw`, `ProbabilityTheory.isMarkovPathLawFamily_euclideanWienerPathLaw`, `ProbabilityTheory.integral_eval_euclideanWienerPathLaw_eq_heatKernel_convolution`, `ProbabilityTheory.isStrongFellerPathFamily_euclideanWienerPathLaw`, `ProbabilityTheory.integral_eval_sub_eq_intervalIntegral_half_laplacian_euclideanWienerPathLaw`.
- `ProbabilityTheory.euclideanNormTailConst`, `ProbabilityTheory.euclideanNormTailConst_pos`, `ProbabilityTheory.probReal_norm_ge_eq_unit_time`, `ProbabilityTheory.norm_tail_bound_unit_time`, `ProbabilityTheory.norm_tail_bound_at_time`, `ProbabilityTheory.exists_norm_tail_bound_euclideanWienerPathLaw`, `ProbabilityTheory.measurableSet_exists_norm_ge`, `ProbabilityTheory.probReal_exists_norm_ge_le_two_pow_mul`, `ProbabilityTheory.exists_ballistic_tube_lower_bound_euclideanWienerPathLaw`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*; [Iscoe 1988](https://doi.org/10.1214/aop/1176991895), *On the Supports of Measure-Valued Critical Branching Brownian Motion*


### Historical Critical Super-Brownian Motion, Perkins' Modulus, and Ancestral Extinction

`PaperLib.Probability.SuperBrownianMotion.Historical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/Historical.lean) · 29 public theorems · 4 definitions · 1,212 lines

Formalizes:

1. **Perkins' Lévy modulus function and uniform modulus path set**: `PaperLib.ProbabilityTheory.perkinsModulus`, `historicalModulusSet`, and `historicalModulusSet_anti_delta`.
2. **Inhomogeneous historical critical binary-branching super-Brownian motion (`IsHistoricalSBM`)**: the canonical textbook Markov log-Laplace characterization on `SkorokhodSpace (EuclideanSpace ℝ (Fin d))` driven by the stopped Brownian path dynamics and historical mild log-Laplace equation `IsHistoricalMildLogLaplaceSolOn` (Dawson–Perkins 1991; Etheridge 2000; Le Gall 1999).
3. **Derived probabilistic theorems** (all proved from `IsHistoricalSBM` without smuggling):
- One-time historical log-Laplace functional (`IsHistoricalSBM.logLaplace`);
- $\tau$-ancestral log-Laplace functional (`IsHistoricalSBM.ancestral_laplace`);
- Almost-sure post-$\tau$ path continuity of all historical supports (`IsHistoricalSBM.ae_continuousOn_Ioi_null`);
- Ancestral absorption for open sets (`IsHistoricalSBM.ancestral_absorption_isOpen`) and general Borel sets (`IsHistoricalSBM.ancestral_absorption`);
- **Perkins' ancestral extinction law** for all dimensions $d \in \mathbb{N}$ and Borel sets $A$ (`IsHistoricalSBM.ancestral_extinction_prob`);
- Spatial terminal projection to `ProbabilityTheory.IsCriticalSBM` (`IsHistoricalSBM.isCriticalSBM_terminal`), Wiener first-moment formula (`IsHistoricalSBM.firstMoment_terminal`), and a.s. terminal singleton vanishing (`IsHistoricalSBM.ae_terminal_singleton_eq_zero`).
4. **Base-case existence and hypothesis-sharpness witnesses**: `exists_isHistoricalSBM_zero`, `historicalModulusSet_eq_empty_of_neg`, `exists_not_isStoppedFiniteMeasure_ancestral_ne`, `eq_add_one_of_uncapped_log_modulus`, and `apply_eq_zero_of_uncapped_log_modulus`.

**Public declarations** (extracted from source; the module docstring lists none)

`perkinsModulus`, `perkinsModulus_eq_sqrt_abs_mul_abs_log`, `perkinsModulus_eq_sqrt_abs_mul_log`, `monotoneOn_perkinsModulus_Ici`, `continuous_perkinsModulus`, `historicalModulusSet`, `const_mem_historicalModulusSet`, `historicalModulusSet_anti_delta`, `IsHistoricalSBM`, `terminalProjection`, `logLaplace`, `ancestral_laplace`, `ae_continuousOn_Ioi_null`, `ancestral_absorption_isOpen`, `ancestral_extinction_prob`, `ancestral_absorption`, `isCriticalSBM_terminal`, `firstMoment_terminal`, `ae_terminal_singleton_eq_zero`, `exists_isHistoricalSBM_zero`, `historicalModulusSet_eq_empty_of_neg`, `exists_not_isStoppedFiniteMeasure_ancestral_ne`, `eq_add_one_of_uncapped_log_modulus`, `apply_eq_zero_of_uncapped_log_modulus`

**Sources**: [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Dawson & Perkins 1991](https://doi.org/10.1090/memo/0454), *Historical processes*


### Semigroup, Scaling, Lipschitz Propagation, and $L^1$ Mass Evolution for Log-Laplace Solutions

`PaperLib.Probability.SuperBrownianMotion.LogLaplaceMass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/LogLaplaceMass.lean) · 8 public theorems · 0 definitions · 578 lines

This module establishes the Markovian semigroup law, spatial translation invariance, uniform Lipschitz propagation on compact time intervals, parabolic scaling invariance, $L^1(\mathbb{R}^d)$ mass-evolution identities, and monotonicity of the rescaled total mass $t \mapsto (1/\theta + t) \int_{\mathbb{R}^d} u_{\theta\psi}(t, x)\,\mathrm{d}x$ for the global mild solution `ProbabilityTheory.logLaplaceSol` of the critical binary-branching log-Laplace equation $\partial_t u = \frac{1}{2}\Delta u - u^2$.

**Main declarations**

- `ProbabilityTheory.logLaplaceSol_add`, `ProbabilityTheory.logLaplaceSol_translate`, `ProbabilityTheory.exists_lipschitz_logLaplaceSol_of_lipschitz`, `ProbabilityTheory.logLaplaceSol_rescale`.
- `ProbabilityTheory.integrable_logLaplaceSol`, `ProbabilityTheory.integral_logLaplaceSol_add_eq`, `ProbabilityTheory.antitone_integral_logLaplaceSol`, `ProbabilityTheory.monotone_scaledMass_logLaplaceSol`.

**Sources**: [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Watanabe 1968](https://doi.org/10.1215/kjm/1250524180), *A limit theorem of branching processes and continuous state branching processes*; [Iscoe 1986](https://doi.org/10.1007/bf00366274), *A weighted occupation time for a class of measured-valued branching processes*


### Mild Log-Laplace Semilinear Heat Equation for Critical Super-Brownian Motion

`PaperLib.Probability.SuperBrownianMotion.LogLaplacePDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/LogLaplacePDE.lean) · 26 public theorems · 5 definitions · 1,304 lines

Flags: 1 formalization caveat

This module develops global well-posedness, comparison, $L^\infty$-stability, exact constant solutions, and universal extinction-rate upper bounds for the critical binary-branching log-Laplace mild equation on $[0, \infty) \times \mathbb{R}^d$: $$u(t, x) + \int_0^t P_{t - s}\bigl(u(s, \cdot)^2\bigr)(x)\,\mathrm{d}s = (P_t \phi)(x),$$ where $(P_t)_{t \ge 0}$ is `ProbabilityTheory.sbmHeatSemigroup` with generator $\frac{1}{2}\Delta$.

**Main declarations**

- `ProbabilityTheory.IsMildLogLaplaceSolOn`, `ProbabilityTheory.isMildLogLaplaceSolOn_def`, `ProbabilityTheory.isMildLogLaplaceSolOn_iff`, `ProbabilityTheory.IsMildLogLaplaceSol`, `ProbabilityTheory.isMildLogLaplaceSol_def`, `ProbabilityTheory.isMildLogLaplaceSol_iff`, `ProbabilityTheory.IsMildLogLaplaceSol.on`.
- `ProbabilityTheory.logLaplaceShiftedDuhamel`, `ProbabilityTheory.logLaplaceShiftedDuhamel_def`, `ProbabilityTheory.logLaplaceShiftedDuhamel_apply`, `ProbabilityTheory.logLaplaceShiftedDuhamel_zero`, `ProbabilityTheory.isMildLogLaplaceSolOn_iff_shiftedDuhamel`.
- `ProbabilityTheory.eq_of_isMildLogLaplaceSolOn`, `ProbabilityTheory.le_of_isMildLogLaplaceSolOn_le`, `ProbabilityTheory.exists_mildLogLaplaceSol`, `ProbabilityTheory.logLaplaceSol`, `ProbabilityTheory.logLaplaceSol_def`, `ProbabilityTheory.isMildLogLaplaceSol_logLaplaceSol`, `ProbabilityTheory.logLaplaceSol_unique_on`, `ProbabilityTheory.logLaplaceSol_unique`.
- `ProbabilityTheory.logLaplaceSol_nonneg`, `ProbabilityTheory.logLaplaceSol_eq`, `ProbabilityTheory.logLaplaceSol_zero`, `ProbabilityTheory.logLaplaceSol_le`, `ProbabilityTheory.logLaplaceSol_le_of_le`, `ProbabilityTheory.abs_logLaplaceSol_sub_le_sbmHeatSemigroup`, `ProbabilityTheory.logLaplaceSol_const`, `ProbabilityTheory.logLaplaceSol_le_div`, `ProbabilityTheory.logLaplaceSol_lt_inv`.

**Sources**: [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Dynkin 2002](https://doi.org/10.1090/coll/050), *Diffusions, Superdiffusions and Partial Differential Equations*; [Watanabe 1968](https://doi.org/10.1215/kjm/1250524180), *A limit theorem of branching processes and continuous state branching processes*; [Iscoe 1986](https://doi.org/10.1007/bf00366274), *A weighted occupation time for a class of measured-valued branching processes*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*


### Minimal Blow-Up Solutions and Uniform Gaussian Tail Bounds for the Log-Laplace PDE

`PaperLib.Probability.SuperBrownianMotion.LogLaplaceTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/LogLaplaceTail.lean) · 15 public theorems · 1 definitions · 885 lines

This module defines the minimal blow-up solution `ProbabilityTheory.logLaplaceBlowup` $u_A(t, x) = \sup_{\theta > 0} u_{\theta \mathbf{1}_A}(t, x)$ ($t > 0$) of the critical binary-branching log-Laplace equation $\partial_t u = \frac{1}{2}\Delta u - u^2$ on $\mathbb{R}^d$, establishes its monotonicity, translation and parabolic rescaling symmetries, and proves a uniform-in-$\theta$ Gaussian spatial tail bound for `logLaplaceSol` and `logLaplaceBlowup` supported in a Euclidean ball $B(r)$: $$u_{B(r)}(1, x) \le C(d) \exp\!\Bigl(-\frac{(\|x\| - r)^2}{1024}\Bigr), \qquad \|x\| \ge r + 1.$$ Consequently, $u_{B(r)}(t, \cdot) \in L^1(\mathbb{R}^d)$ for every $t > 0$ and $r \ge 0$, and for the unit ball $B(1)$ and all $t > 1$, $$u_{B(1)}(t, x) \le C_1(d)\, p(t + 1023, x),$$ recovering the Dawson–Iscoe–Perkins (1989, Lemma 3.2) heat-kernel domination bound from the Markovian semigroup law and Chapman–Kolmogorov identity.

**Main declarations**

- `ProbabilityTheory.logLaplaceBlowup`, `ProbabilityTheory.logLaplaceBlowup_def`, `ProbabilityTheory.logLaplaceBlowup_nonneg`, `ProbabilityTheory.logLaplaceBlowup_le_inv`, `ProbabilityTheory.monotone_logLaplaceSol_indicator_nat`, `ProbabilityTheory.tendsto_logLaplaceSol_indicator_nat`, `ProbabilityTheory.tendsto_logLaplaceSol_indicator_atTop`, `ProbabilityTheory.logLaplaceBlowup_mono_set`, `ProbabilityTheory.logLaplaceBlowup_translate`, `ProbabilityTheory.logLaplaceBlowup_rescale`, `ProbabilityTheory.measurable_logLaplaceBlowup`.
- `ProbabilityTheory.sbmHeatSemigroup_shell_le`, `ProbabilityTheory.logLaplaceSol_ball_le_exp`, `ProbabilityTheory.logLaplaceBlowup_ball_le_exp`, `ProbabilityTheory.integrable_logLaplaceBlowup_ball`, `ProbabilityTheory.logLaplaceBlowup_unitBall_le_heatKernel`.

**Sources**: [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Dynkin 2002](https://doi.org/10.1090/coll/050), *Diffusions, Superdiffusions and Partial Differential Equations*; [Iscoe 1988](https://doi.org/10.1214/aop/1176991895), *On the Supports of Measure-Valued Critical Branching Brownian Motion*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*


### Critical Binary-Branching Super-Brownian Motion: Laplace Functionals, Void Laws, and Moments

`PaperLib.Probability.SuperBrownianMotion.Process` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/Process.lean) · 21 public theorems · 2 definitions · 1,139 lines

This module formalizes the characterization `ProbabilityTheory.IsCriticalSBM` of a $d$-dimensional critical binary-branching ($\psi(u) = u^2$) super-Brownian motion $\{X_t\}_{t \ge 0}$ on `EuclideanSpace ℝ (Fin d)` started from a deterministic initial Borel measure $\mu$, together with `ProbabilityTheory.IsCriticalSBMPoisson` for critical SBM started from a Poisson random measure $X_0 \sim \mathrm{PRM}(\Lambda)$.

**Main declarations**

- `ProbabilityTheory.IsCriticalSBM`, `ProbabilityTheory.isCriticalSBM_iff`.
- `ProbabilityTheory.IsCriticalSBM.void_prob_eq_toReal_expNeg`, `ProbabilityTheory.IsCriticalSBM.void_prob_eq_exp_neg_integral`, `ProbabilityTheory.IsCriticalSBM.void_prob_dirac`.
- `ProbabilityTheory.IsCriticalSBM.laplace_totalMass`, `ProbabilityTheory.IsCriticalSBM.laplace_totalMass_infinite`, `ProbabilityTheory.IsCriticalSBM.extinction_prob_totalMass`, `ProbabilityTheory.IsCriticalSBM.extinction_prob_totalMass_infinite`.
- `ProbabilityTheory.IsCriticalSBM.laplace_functional_add_measure`, `ProbabilityTheory.IsCriticalSBM.void_prob_add_measure`, `ProbabilityTheory.IsCriticalSBM.void_prob_add_measure_le`, `ProbabilityTheory.IsCriticalSBM.void_prob_ball_two_dim_scaling`.
- `ProbabilityTheory.IsCriticalSBM.lintegral_firstMoment`, `ProbabilityTheory.IsCriticalSBM.lintegral_measure_set_eq`, `ProbabilityTheory.paley_zygmund_ennreal`.
- `ProbabilityTheory.IsCriticalSBMPoisson`, `ProbabilityTheory.isCriticalSBMPoisson_iff`, `ProbabilityTheory.IsCriticalSBMPoisson.laplace_functional_poisson`, `ProbabilityTheory.IsCriticalSBMPoisson.void_prob_poisson_eq_toReal_expNeg`, `ProbabilityTheory.IsCriticalSBMPoisson.void_prob_poisson_eq_exp_neg_integral`.
- `ProbabilityTheory.exists_isCriticalSBM_zero`, `ProbabilityTheory.exists_isCriticalSBMPoisson_zero`.

**Sources**: [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Watanabe 1968](https://doi.org/10.1215/kjm/1250524180), *A limit theorem of branching processes and continuous state branching processes*; [Iscoe 1986](https://doi.org/10.1007/bf00366274), *A weighted occupation time for a class of measured-valued branching processes*; [Iscoe 1988](https://doi.org/10.1214/aop/1176991895), *On the Supports of Measure-Valued Critical Branching Brownian Motion*


### Linear Stopped Feynman–Kac Disintegration and Radial Quadratic Blow-Up Barrier

`PaperLib.Probability.SuperBrownianMotion.QuadraticBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SuperBrownianMotion/QuadraticBarrier.lean) · 21 public theorems · 5 definitions · 1,121 lines

Building on `PaperLib.Probability.SuperBrownianMotion.EuclideanWiener` and `PaperLib.Probability.MarkovProcess.PathStopping`, this module develops two analytical tools for mild parabolic equations, nonlinear cumulant evolutions, and exterior-source barrier estimates:

1. **Linear inhomogeneous stopped Feynman–Kac operator and mild equivalence**: on any Borel topological state space `S` equipped with a continuous-path Markov law family `P`, we define `ProbabilityTheory.linearStoppedFeynmanKac` and prove its almost-everywhere nonpositivity, joint measurability, Bochner integrability, unstopped Duhamel identity, mild-to-Feynman–Kac equivalence, and strong Markov disintegration at `clampedStopTime t τ`.
2. **Smooth compactly supported radial quadratic blow-up barrier on `ℝ^d`**: we construct the `C²` quintic cutoff `ProbabilityTheory.quinticCutoff` and truncate the radial Keller–Osserman / Iscoe blow-up profile into a nonnegative `C_c²(ℝ^d)` barrier satisfying `(1 / 2) Δ W + β W - α W² ≤ 0` on `B(x₀, r₁)`, `W ≥ M_target` on `∂B(x₀, r₁)`, `W x₀ = 2 (d + 6) / (α R²) + β / α`, and the mild Dynkin identity along `euclideanWienerPathLaw d`.

**Public declarations** (extracted from source; the module docstring lists none)

`linearStoppedFeynmanKac`, `linearStoppedFeynmanKac_def`, `linearStoppedFeynmanKac_apply`, `linearStoppedFeynmanKac_const_self`, `linearStoppedFeynmanKac_nonpos_of_ae`, `linearStoppedFeynmanKac_zero`, `measurable_linearStoppedFeynmanKac_const`, `integrable_linearStoppedFeynmanKac_payoff`, `linearStoppedFeynmanKac_const_eq_duhamel`, `eq_linearStoppedFeynmanKac_const_of_mild`, `eq_linearStoppedFeynmanKac_clampedStopTime_of_mild`, `eq_linearStoppedFeynmanKac_intermediate_of_mild`, `quinticCutoff`, `quinticCutoff_def`, `quinticCutoff_of_nonpos`, `quinticCutoff_of_one_le`, `quinticCutoff_of_mem_Icc`, `quinticCutoff_zero`, `quinticCutoff_one`, `quinticCutoff_nonneg`, `quinticCutoff_le_one`, `contDiff_quinticCutoff`, `exists_radial_quadratic_subsolution`

**Sources**: [Dynkin 2002](https://doi.org/10.1090/coll/050), *Diffusions, Superdiffusions and Partial Differential Equations*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Iscoe 1988](https://doi.org/10.1214/aop/1176991895), *On the Supports of Measure-Valued Critical Branching Brownian Motion*; [Dynkin 1991](https://doi.org/10.1214/aop/1176990339), *Branching Particle Systems and Superprocesses*


