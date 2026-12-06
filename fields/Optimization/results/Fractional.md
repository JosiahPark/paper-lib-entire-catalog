# Fractional

Area `PaperLib.Optimization.Fractional` of DeepMind's PaperLib: 24 modules, 1,071 public theorems, 138 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineRatioBisection` | 32 | Fractional Programming: Quasiconcavity, Dinkelbach Equivalence, and Derivative-Sign Bisection |
| `Basic` | 13 | Lagrangian Dual and Quadratic Transform for Fractional Programming |
| `BlendedProductivity` | 32 | Blended Fractional Productivity and Prefix Optimization |
| `ComplexQuadraticTransform` | 35 | Complex Quadratic Transform, Lagrangian Dual Transform, and Hermitian QCQP Optimality |
| `ConvexSurrogates` | 34 | Convex Surrogates, Penalty Reformulations, and Alternating Descent |
| `DiagRayleighBisection` | 45 | Diagonal Rank-One Generalized Rayleigh Quotients, Epigraph Reductions, and Bisection |
| `Dinkelbach` | 31 | Dinkelbach Value-Function Analysis and Geometric Convergence |
| `DinkelbachCharnesCooper/ParametricDinkelbachSuperlinear` | 127 | Parametric Fractional Programming: Dinkelbach–Schaible Superlinear Convergence & Homogenization |
| `DinkelbachFractional` | 34 | Nonlinear Fractional Programming, Dinkelbach Transform, and Surrogate Bounds |
| `DinkelbachMax` | 39 | Dinkelbach's Parametric Method for Nonlinear Fractional Programming |
| `DinkelbachMin` | 55 | Dinkelbach's Parametric Method for Fractional Minimization |
| `GeneralizedDinkelbach` | 76 | Generalized Fractional Programming and Parametric Dinkelbach Methods |
| `HyperbolicCut` | 80 | Hyperbolic Cutting Planes, Alternating Minimization, and Conic Epigraph Lifts |
| `LagrangianDualTransform` | 93 | Fractional Programming: Quadratic and Lagrangian Dual Transforms |
| `LinearFractional/Basic` | 66 | Linear Fractional Programming and the Charnes–Cooper Transformation |
| `NewtonDinkelbach/LookAhead` | 38 | Classical and Look-Ahead Newton–Dinkelbach Convergence |
| `NewtonDinkelbach/RadzikBound` | 7 | Radzik's Strongly Polynomial Bounds via Polyhedral Extreme Points |
| `NewtonDinkelbach/SuperdiffBregman` | 43 | Scalar Concave Superdifferentials, Finite Affine Envelopes, and Concave Bregman Divergences |
| `QuadBall` | 16 | Box-Constrained 1D Quadratic Maximization and Ball-Constrained Hermitian Quadratic Optimization |
| `QuadraticTransform` | 19 | Quadratic Transform for Fractional Programming and Block-Ascent Convergence |
| `QuadraticTransformExt` | 36 | Quadratic and Lagrangian Dual Transforms for Fractional Programming |
| `QuadraticTransformExtra` | 30 | Lagrangian Dual Transform, Complex Quadratic Transform, and Unit-Circle Phase Alignment |
| `RatioQuadTransform` | 44 | Shen–Yu Quadratic Transform for Fractional Programming |
| `Rayleigh` | 46 | Rank-One Operators, Generalized Rayleigh Quotients, and Sherman–Morrison Beamforming |

### Fractional Programming: Quasiconcavity, Dinkelbach Equivalence, and Derivative-Sign Bisection

`PaperLib.Optimization.Fractional.AffineRatioBisection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/AffineRatioBisection.lean) · 32 public theorems · 4 definitions · 562 lines

Nonlinear fractional programming for concave-over-convex and concave-over-affine ratios, Dinkelbach's parametric residual reformulation, univariate quotient calculus with strict unimodality on `[0, ∞)` and `[l, u]`, and derivative-sign bisection under standard Lean axioms.

**Main declarations**

- `ConcaveOn.quasiconcaveOn_div`, `ConvexOn.quasiconvexOn_div`, `ConcaveOn.quasiconcaveOn_div_affine`: quasiconcavity and quasiconvexity of fractional ratios.
- `Optimization.dinkelbachResidual`, `Optimization.dinkelbachResidual_self`, `Optimization.isMaxOn_div_iff_dinkelbach`, `Optimization.isMaxOn_div_iff_isMaxOn_dinkelbachResidual`, `Optimization.eq_of_isMaxOn_div_of_dinkelbach_lt`: Dinkelbach residual and optimality.
- `Optimization.fractionalDerivNum`, `Optimization.hasDerivWithinAt_div_affine`, `Optimization.hasDerivAt_div_affine`, `Optimization.strictAntiOn_fractionalDerivNum`, `Optimization.existsUnique_unconstrainedMax_div_affine`, `Optimization.strictMonoOn_div_affine_Icc`, `Optimization.strictAntiOn_div_affine_Ici`, `Optimization.isMaxOn_div_affine_Ici`, `Optimization.isMaxOn_div_affine_Icc_clamp`: univariate concave-over-positive-affine quotient calculus, strict unimodality, and box clamping.
- `Optimization.derivSignBisectStep`, `Optimization.derivSignBisectIter`, `Optimization.derivSignBisectIter_width`, `Optimization.derivSignBisectIter_le`, `Optimization.derivSignBisectIter_subset`, `Optimization.mem_Icc_derivSignBisectIter`, `Optimization.abs_midpoint_derivSignBisectIter_sub_le`, `Optimization.tendsto_midpoint_derivSignBisectIter`: derivative-sign bisection and convergence.
- `Optimization.not_quasiconcaveOn_div_of_neg_witness`, `Optimization.existsUnique_unconstrainedMax_log_div_add_one`, `Optimization.isMaxOn_log_div_add_one_exp_sub_one`: sharpness and closed-form `log` benchmark.

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Charnes & Cooper 1962](https://doi.org/10.1002/nav.3800090303), *Programming with linear fractional functionals*; [Schaible 1976](https://doi.org/10.1287/mnsc.22.8.868), *Fractional Programming. II, On Dinkelbach's Algorithm*


### Lagrangian Dual and Quadratic Transform for Fractional Programming

`PaperLib.Optimization.Fractional.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/Basic.lean) · 13 public theorems · 2 definitions · 342 lines

Flags: 1 formalization caveat

This module formalizes two fundamental convex-concave decoupling transforms in fractional programming (Shen–Yu 2018):

1. **Lagrangian dual transform for sum-of-logarithms** (`PaperLib.Optimization.FractionalProgramming.lagrangianDualObj`): for nonnegative weights `w`, nonnegative signal powers `a`, positive interference-plus-noise powers `b`, and auxiliary variables `γ > -1`, `lagrangianDualObj w a b γ ≤ ∑ n, w n * Real.log (1 + a n / b n)`, with equality at `γ n = a n / b n` and (for `0 ≤ w n`) if and only if `γ n = a n / b n` on every positive-weight coordinate (`0 < w n`).
2. **Multidimensional quadratic transform** (`PaperLib.Optimization.FractionalProgramming.quadTransformObj`): for complex numerators `c`, positive real denominators `d`, and auxiliary variables `y`, `quadTransformObj c d y ≤ ∑ n, ‖c n‖ ^ 2 / d n`, with equality at `y n = star (c n) / (d n : ℂ)` and (for `0 < d n`) if and only if `y n = star (c n) / (d n : ℂ)` for every index `n`.

**Main declarations**

- `PaperLib.Optimization.FractionalProgramming.lagrangianDualObj`, `PaperLib.Optimization.FractionalProgramming.lagrangianDualObj_def`, `PaperLib.Optimization.FractionalProgramming.lagrangianDualObj_zero_weight`, `PaperLib.Optimization.FractionalProgramming.lagrangianDualObj_le`, `PaperLib.Optimization.FractionalProgramming.lagrangianDualObj_eq_of_eq`, `PaperLib.Optimization.FractionalProgramming.lagrangianDualObj_eq_iff`.
- `PaperLib.Optimization.FractionalProgramming.quadTransformObj`, `PaperLib.Optimization.FractionalProgramming.quadTransformObj_def`, `PaperLib.Optimization.FractionalProgramming.quadTransformObj_zero_left`, `PaperLib.Optimization.FractionalProgramming.quadTransformObj_zero_right`, `PaperLib.Optimization.FractionalProgramming.quadTransformObj_le`, `PaperLib.Optimization.FractionalProgramming.quadTransformObj_eq_of_eq`, `PaperLib.Optimization.FractionalProgramming.quadTransformObj_eq_iff`.
- `PaperLib.Optimization.FractionalProgramming.exists_fin_two_lagrangianDualObj_strict_and_eq`, `PaperLib.Optimization.FractionalProgramming.exists_fin_two_quadTransformObj_strict_and_eq`.

**Literature-linked results**

- *theorem, exact match* — Global lower-bound inequalities and exact auxiliary-variable attainment characterizations for the Shen–Yu Lagrangian dual and quadratic transforms. (13 declarations; Shen & Yu 2018; Shen & Yu 2018)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812748), *Fractional Programming for Communication Systems—Part II: Uplink Scheduling via Matching*


### Blended Fractional Productivity and Prefix Optimization

`PaperLib.Optimization.Fractional.BlendedProductivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/BlendedProductivity.lean) · 32 public theorems · 3 definitions · 817 lines

Flags: 3 formalization caveats

This module develops discrete and continuous single-ratio fractional optimization for blended productivity objectives combining a variable-length prefix of ordered marginal contributions with a fixed baseline block of size `m > 0` and total output `W : ℝ`.

**Main declarations**

- **Discrete prefix averages**: `Optimization.prefixAverage`, `Optimization.prefixAverage_def`, `Optimization.prefixAverage_zero`, `Optimization.prefixAverage_one`, `Optimization.prefixAverage_succ`, `Optimization.le_prefixAverage_of_antitone`, `Optimization.prefixAverage_succ_le_of_antitone`, `Optimization.prefixAverage_antitoneOn`.
- **Discrete blended objective & identities**: `Optimization.blendedAverage`, `Optimization.blendedAverage_def`, `Optimization.blendedAverage_zero`, `Optimization.blendedAverage_eq_weighted_prefixAverage`, `Optimization.blendedAverage_eq_prefixAverage_append_left`, `Optimization.blendedAverage_full_eq_prefixAverage_append`, `Optimization.blendedAverage_succ_sub_left`, `Optimization.blendedAverage_succ_sub_right`.
- **Discrete optimality**: `Optimization.isMaxOn_blendedAverage_iff_crossing`, `Optimization.isMaxOn_blendedAverage_of_eq`, `Optimization.exists_isMaxOn_blendedAverage`, `Optimization.discrete_blendedAverage_max_witness`.
- **Continuous blended objective & calculus**: `Optimization.continuousBlendedAverage`, `Optimization.continuousBlendedAverage_def`, `Optimization.continuousBlendedAverage_zero`, `Optimization.continuousOn_continuousBlendedAverage`, `Optimization.hasDerivAt_continuousBlendedAverage`, `Optimization.hasDerivAt_continuousBlendedAverage_of_continuousOn`, `Optimization.deriv_continuousBlendedAverage`, `Optimization.deriv_continuousBlendedAverage_of_continuousOn`, `Optimization.deriv_continuousBlendedAverage_eq_zero_iff`.
- **Continuous global optimality, IVT existence & witnesses**: `Optimization.isMaxOn_continuousBlendedAverage_of_stationary`, `Optimization.strict_lt_continuousBlendedAverage_of_stationary`, `Optimization.eq_of_isMaxOn_continuousBlendedAverage`, `Optimization.exists_stationary_max_continuousBlendedAverage`, `Optimization.linear_blendedAverage_stationary_closed_form`, `Optimization.linear_blendedAverage_max_witness`.

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*


### Complex Quadratic Transform, Lagrangian Dual Transform, and Hermitian QCQP Optimality

`PaperLib.Optimization.Fractional.ComplexQuadraticTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/ComplexQuadraticTransform.lean) · 35 public theorems · 5 definitions · 557 lines

Convex-analytic and algebraic foundations for fractional programming of ratio-sums and sum-of-logarithms objectives (Shen–Yu 2018, Part I):

1. **Complex quadratic transform**: `Optimization.complexQuadraticTransformTerm`, upper bound `complexQuadraticTransformTerm a b y ≤ ‖a‖ ^ 2 / b`, and unique attainment at `y = a / (b : ℂ)`.
2. **Lagrangian dual transform for log-ratios**: `Optimization.lagrangianDualRatioTerm`, upper bound `lagrangianDualRatioTerm γ ρ ≤ Real.log (1 + γ)`, unique attainment at `ρ = γ`, and closed-form constrained maximizer `Optimization.lagrangianDualRhoOpt` over `Set.Ici (0 : ℝ)`.
3. **Combined sum-rate fractional programming transform**: `Optimization.fpSumRateTerm` and equivalence with `Real.log (1 + ‖a‖ ^ 2 / b)`.
4. **Complex Hermitian quadratic optimality (KKT sufficiency)**: `Optimization.hermitianQuadraticObj`, positive-definiteness preservation under conic shifts, and KKT global optimality for quadratically constrained complex Hermitian quadratic maximization.

**Public declarations** (extracted from source; the module docstring lists none)

`complexQuadraticTransformTerm`, `complexQuadraticTransformTerm_eq_sub`, `complexQuadraticTransformTerm_le`, `complexQuadraticTransformTerm_opt`, `complexQuadraticTransformTerm_eq_iff`, `isGreatest_range_complexQuadraticTransformTerm`, `lagrangianDualRatioTerm`, `lagrangianDualRatioTerm_self`, `lagrangianDualRatioTerm_le`, `lagrangianDualRatioTerm_eq_iff`, `isGreatest_image_Ici_lagrangianDualRatioTerm`, `lagrangianDualRhoOpt`, `lagrangianDualRhoOpt_nonneg`, `lagrangianDualRhoOpt_of_nonneg`, `lagrangianDualRhoOpt_of_nonpos`, `isMaxOn_Ici_lagrangianDualAux`, `fpSumRateTerm`, `fpSumRateTerm_eq_complexQuadraticTransformTerm`, `fpSumRateTerm_le_log_sinr`, `fpSumRateTerm_opt_eq`, `fpSumRateTerm_eq_log_sinr_iff`, `isGreatest_fpSumRateTerm`, `hermitianQuadraticObj`, `hermitianQuadraticObj_sub_of_isHermitian`, `hermitianQuadraticObj_le_of_mulVec_eq`, `posDef_add_pos_smul_of_posDef`, `posDef_add_pos_smul_one`, `hermitianQuadraticObj_le_of_kkt`, `isMaxOn_hermitianQuadraticObj_of_kkt`, `exists_finTwo_complexQuadraticTransform_witness`

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*


### Convex Surrogates, Penalty Reformulations, and Alternating Descent

`PaperLib.Optimization.Fractional.ConvexSurrogates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/ConvexSurrogates.lean) · 34 public theorems · 2 definitions · 480 lines

Reusable optimization infrastructure for fractional programming, successive convex approximation (SCA), quadratic binary penalties, smooth inequality Augmented Lagrangians, and monotone block/majorization-minimization (MM) descent:

1. **Concavity and convexity compositions on real vector spaces**:
- Concavity of `x ↦ Real.sqrt (c * x)` on `Set.Ici 0` (`Optimization.concaveOn_Ici_sqrt_mul`) and compositions `x ↦ Real.sqrt (c * g x)` (`Optimization.concaveOn_sqrt_mul_comp`).
- Concavity of `Real.log ∘ g` (`Optimization.concaveOn_log_comp`) and `x ↦ Real.logb b (g x)` for `1 < b` (`Optimization.concaveOn_logb_comp`) on the strictly positive locus `{x ∈ C | 0 < g x}` of a concave function `g` on a convex set `C`.
- Convexity and antitonicity of `r ↦ 1 / r` (`Optimization.convexOn_Ioi_inv`, `Optimization.antitoneOn_Ioi_inv`) and `r ↦ 1 / r ^ 2` (`Optimization.convexOn_Ioi_inv_sq`, `Optimization.antitoneOn_Ioi_inv_sq`) on `Set.Ioi (0 : ℝ)`, composition `x ↦ 1 / (R x) ^ 2` for concave `R` (`Optimization.convexOn_inv_sq_comp`), and convexity of `f ↦ c / f` for `0 ≤ c` (`Optimization.convexOn_Ioi_const_div`, `Optimization.convexOn_const_div_comp`).
2. **Continuous quadratic characterization of binary scalars** (building on `Optimization.sub_sq_nonneg_of_mem_Icc` from `PaperLib.Optimization.NonlinearProgramming.QuadraticRatio` and `Optimization.IsBinary` from `PaperLib.Optimization.BigM.IntervalIndicator`):
- Strict positivity on `Set.Ioo 0 1` (`Optimization.sub_sq_pos_of_mem_Ioo`), global concavity (`Optimization.concaveOn_sub_sq`), and exact equivalence between `Optimization.IsBinary x` and `0 ≤ x ∧ x ≤ 1 ∧ x - x ^ 2 ≤ 0` (`Optimization.isBinary_iff_mem_Icc_and_sub_sq_nonpos`, `Optimization.sub_sq_eq_zero_iff_isBinary`).
3. **Smooth inequality Augmented Lagrangian term and dual update**:
- `Optimization.ineqAugLagTerm`, `Optimization.ineqAugLagUpdate`, lower bound `- (μ ^ 2 / (2 * ψ)) ≤ ineqAugLagTerm ψ μ g` (`Optimization.ineqAugLagTerm_ge`), nonpositivity for feasible `g ≤ 0` and `0 ≤ μ` (`Optimization.ineqAugLagTerm_nonpos_of_nonpos`), active/inactive piecewise formulas (`Optimization.ineqAugLagTerm_eq_of_add_mul_nonneg`, `Optimization.ineqAugLagTerm_eq_of_add_mul_nonpos`, `Optimization.ineqAugLagUpdate_eq_zero_of_add_mul_nonpos`, `Optimization.ineqAugLagTerm_eq_zero_of_add_mul_nonpos`), monotonicity (`Optimization.monotone_ineqAugLagTerm`), and global/composite convexity (`Optimization.convexOn_ineqAugLagTerm`, `Optimization.convexOn_ineqAugLagTerm_comp`).
4. **Block alternating minimization and MM descent**:
- Single-cycle and sequence antitonicity for constrained two-block alternating minimization (`Optimization.alternatingMin_step_le`, `Optimization.alternatingMin_antitone`) and majorization-minimization descent (`Optimization.mmSurrogate_step_le`, `Optimization.mmSurrogate_step_le_of_isMinOn`, `Optimization.mmSurrogate_antitone`).

**Main declarations**

- `Optimization.concaveOn_Ici_sqrt_mul`, `Optimization.concaveOn_sqrt_mul_comp`, `Optimization.concaveOn_log_comp`, `Optimization.concaveOn_logb_comp`, `Optimization.convexOn_Ioi_inv`, `Optimization.antitoneOn_Ioi_inv`, `Optimization.convexOn_Ioi_inv_sq`, `Optimization.antitoneOn_Ioi_inv_sq`, `Optimization.convexOn_inv_sq_comp`, `Optimization.convexOn_Ioi_const_div`, `Optimization.convexOn_const_div_comp`.
- `Optimization.sub_sq_pos_of_mem_Ioo`, `Optimization.concaveOn_sub_sq`, `Optimization.isBinary_iff_mem_Icc_and_sub_sq_nonpos`, `Optimization.sub_sq_eq_zero_iff_isBinary`.
- `Optimization.ineqAugLagTerm`, `Optimization.ineqAugLagUpdate`, `Optimization.ineqAugLagTerm_def`, `Optimization.ineqAugLagUpdate_def`, `Optimization.ineqAugLagUpdate_nonneg`, `Optimization.ineqAugLagTerm_ge`, `Optimization.ineqAugLagTerm_nonpos_of_nonpos`, `Optimization.ineqAugLagUpdate_eq_zero_of_add_mul_nonpos`, `Optimization.ineqAugLagTerm_eq_of_add_mul_nonpos`, `Optimization.ineqAugLagTerm_eq_zero_of_add_mul_nonpos`, `Optimization.ineqAugLagTerm_zero_eq_zero_of_nonpos`, `Optimization.ineqAugLagTerm_eq_of_add_mul_nonneg`, `Optimization.exists_ineqAugLagTerm_add_mul_nonpos_ne_zero`, `Optimization.monotone_ineqAugLagTerm`, `Optimization.convexOn_ineqAugLagTerm`, `Optimization.convexOn_ineqAugLagTerm_comp`.
- `Optimization.alternatingMin_step_le`, `Optimization.alternatingMin_antitone`, `Optimization.mmSurrogate_step_le`, `Optimization.mmSurrogate_step_le_of_isMinOn`, `Optimization.mmSurrogate_antitone`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Bolte, Sabach & Teboulle 2013](https://doi.org/10.1007/s10107-013-0701-9), *Proximal alternating linearized minimization for nonconvex and nonsmooth problems*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*


### Diagonal Rank-One Generalized Rayleigh Quotients, Epigraph Reductions, and Bisection

`PaperLib.Optimization.Fractional.DiagRayleighBisection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/DiagRayleighBisection.lean) · 45 public theorems · 6 definitions · 881 lines

Flags: 3 formalization caveats

This module develops closed-form optimality theory for diagonal rank-one generalized Rayleigh quotients together with sum-of-squares tightening, monotone max--min equivalence, fractional epigraph reformulations, and antitone interval bisection:

1. **Diagonal Rank-One Generalized Rayleigh Quotients**:
- `PaperLib.Optimization.diagRayleighQuotient`: the quotient `(∑ i, c i * x i) ^ 2 / (∑ i, b i * x i ^ 2)` together with its matrix quadratic-form identity `PaperLib.Optimization.diagRayleighQuotient_eq_matrix_div`, nonnegativity (`PaperLib.Optimization.diagRayleighQuotient_nonneg`), and nonzero scaling invariance (`PaperLib.Optimization.diagRayleighQuotient_smul`).
- `PaperLib.Optimization.diagRayleighOptVal`, `PaperLib.Optimization.diagRayleighOptimizer`, `PaperLib.Optimization.diagRayleighUnitOptimizer`: closed-form optimal value `∑ i, c i ^ 2 / b i`, unconstrained maximizer `i ↦ c i / b i`, and Euclidean unit-normalized maximizer.
- `PaperLib.Optimization.diagRayleighQuotient_le`, `PaperLib.Optimization.diagRayleighQuotient_optimizer`, `PaperLib.Optimization.isMaxOn_diagRayleighOptimizer`: Cauchy--Schwarz upper bound and global optimality over `Set.univ` whenever `∀ i, 0 ≤ b i` and `∀ i, b i = 0 → c i = 0`.
- `PaperLib.Optimization.diagRayleighUnitOptimizer_mem_unitBox`, `PaperLib.Optimization.sum_diagRayleighUnitOptimizer_sq`, `PaperLib.Optimization.diagRayleighQuotient_unitOptimizer`, `PaperLib.Optimization.isMaxOn_diagRayleighUnitOptimizer_unitBox`: unit-box `[0, 1] ^ ι` containment when `∀ i, 0 ≤ c i` and `∀ i, 0 ≤ b i`, unit Euclidean norm, attainment, and global optimality on `{x | ∀ i, x i ∈ Set.Icc (0 : ℝ) 1}` when `0 < diagRayleighOptVal c b`.
- `PaperLib.Optimization.diagRayleighQuotient_active_le`, `PaperLib.Optimization.diagRayleighQuotient_active_optimizer`, `PaperLib.Optimization.isMaxOn_diagRayleighOptimizer_active`: specialization to an active index subset `A : Finset ι` outside which `c i = 0` and `b i = 0` and on which `0 < b i`.
2. **Sum-of-Squares Tightening and Monotone Max--Min Equivalence**:
- `PaperLib.Optimization.sq_sum_ge_sum_sq_of_nonneg`: for `y i ≥ 0` on `s : Finset ι`, `∑ i ∈ s, y i ^ 2 ≤ (∑ i ∈ s, y i) ^ 2`.
- `PaperLib.Optimization.min'_comp_strictMono`, `PaperLib.Optimization.isMaxOn_comp_min'_iff`: interchange of finite nonempty `Finset.min'` with a strictly increasing map `φ : ℝ → ℝ` and preservation of `IsMaxOn`.
3. **Fractional Epigraph Reformulation and Antitone Bisection**:
- `PaperLib.Optimization.epigraph_div_le_iff`, `PaperLib.Optimization.epigraph_feasible_antitone`: equivalence `ζ ≤ min_k (N k / D k) ↔ ∀ k, D k - ζ⁻¹ * N k ≤ 0` for `0 < D k` and `0 < ζ`, and antitonicity in `ζ > 0` when `0 ≤ N k`.
- `PaperLib.Optimization.bisectStep`, `PaperLib.Optimization.bisectRun`, `PaperLib.Optimization.bisectStep_width`, `PaperLib.Optimization.bisectRun_width`, `PaperLib.Optimization.bisectStep_invariant`, `PaperLib.Optimization.bisectRun_invariant`, `PaperLib.Optimization.bisectStep_antitone_invariant`, `PaperLib.Optimization.bisectRun_antitone_invariant`, `PaperLib.Optimization.bisectRun_mem_Icc_of_threshold`, `PaperLib.Optimization.bisectRun_abs_sub_le`, `PaperLib.Optimization.tendsto_bisectRun_width`, `PaperLib.Optimization.bisectRun_exists_width_lt`: exact `(hi - lo) / 2 ^ n` width halving, bracket invariant preservation, monotonicity, and quantitative threshold convergence.
4. **Concrete `Fin 2` Witnesses and Sharpness**:
- Private two-coordinate witness and sharpness checks covering unconstrained/unit-box Rayleigh attainment, active-subset degeneration, epigraph bisection localization, and sharpness of numerator nonnegativity.

**Main declarations**

- `PaperLib.Optimization.diagRayleighQuotient`, `PaperLib.Optimization.diagRayleighQuotient_def`, `PaperLib.Optimization.diagRayleighOptVal`, `PaperLib.Optimization.diagRayleighOptVal_def`, `PaperLib.Optimization.diagRayleighOptimizer`, `PaperLib.Optimization.diagRayleighOptimizer_def`, `PaperLib.Optimization.diagRayleighOptimizer_apply`, `PaperLib.Optimization.diagRayleighUnitOptimizer`, `PaperLib.Optimization.diagRayleighUnitOptimizer_def`, `PaperLib.Optimization.diagRayleighUnitOptimizer_apply`, `PaperLib.Optimization.diagRayleighQuotient_nonneg`, `PaperLib.Optimization.diagRayleighOptVal_nonneg`, `PaperLib.Optimization.diagRayleighQuotient_smul`, `PaperLib.Optimization.diagRayleighQuotient_neg`, `PaperLib.Optimization.diagRayleighQuotient_eq_matrix_div`.
- `PaperLib.Optimization.diagRayleighQuotient_le`, `PaperLib.Optimization.diagRayleighQuotient_optimizer`, `PaperLib.Optimization.isMaxOn_diagRayleighOptimizer`, `PaperLib.Optimization.diagRayleighUnitOptimizer_mem_unitBox`, `PaperLib.Optimization.sum_diagRayleighUnitOptimizer_sq`, `PaperLib.Optimization.diagRayleighQuotient_unitOptimizer`, `PaperLib.Optimization.isMaxOn_diagRayleighUnitOptimizer_unitBox`, `PaperLib.Optimization.diagRayleighQuotient_active_le`, `PaperLib.Optimization.diagRayleighQuotient_active_optimizer`, `PaperLib.Optimization.isMaxOn_diagRayleighOptimizer_active`.
- `PaperLib.Optimization.sq_sum_ge_sum_sq_of_nonneg`, `PaperLib.Optimization.min'_comp_strictMono`, `PaperLib.Optimization.isMaxOn_comp_min'_iff`.
- `PaperLib.Optimization.epigraph_div_le_iff`, `PaperLib.Optimization.epigraph_feasible_antitone`, `PaperLib.Optimization.epigraph_feasible_antitoneOn`, `PaperLib.Optimization.bisectStep`, `PaperLib.Optimization.bisectStep_def`, `PaperLib.Optimization.bisectRun`, `PaperLib.Optimization.bisectRun_def`, `PaperLib.Optimization.bisectRun_zero`, `PaperLib.Optimization.bisectRun_succ`, `PaperLib.Optimization.bisectRun_succ'`, `PaperLib.Optimization.bisectStep_width`, `PaperLib.Optimization.bisectRun_width`, `PaperLib.Optimization.bisectStep_invariant`, `PaperLib.Optimization.bisectRun_invariant`, `PaperLib.Optimization.bisectStep_antitone_invariant`, `PaperLib.Optimization.bisectRun_antitone_invariant`, `PaperLib.Optimization.bisectRun_left_mono`, `PaperLib.Optimization.bisectRun_right_anti`, `PaperLib.Optimization.bisectRun_Icc_subset`, `PaperLib.Optimization.bisectRun_mem_Icc_of_threshold`, `PaperLib.Optimization.bisectRun_abs_sub_le`, `PaperLib.Optimization.tendsto_bisectRun_width`, `PaperLib.Optimization.bisectRun_exists_width_lt`.

**Literature-linked results**

- *theorem, narrower than source* — Establishes epigraph reformulations, closed-form rank-one diagonal maximizers, and bisection convergence for generalized Rayleigh quotients. (7 declarations; Knyazev 2001; Parlett 1974)

**Sources**: [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Knyazev 2001](https://doi.org/10.1137/s1064827500366124), *Toward the Optimal Preconditioned Eigensolver: Locally Optimal Block Preconditioned Conjugate Gradient Method*; [Parlett 1974](https://doi.org/10.1090/s0025-5718-1974-0405823-3), *The Rayleigh Quotient Iteration and Some Generalizations for Nonnormal Matrices*


### Dinkelbach Value-Function Analysis and Geometric Convergence

`PaperLib.Optimization.Fractional.Dinkelbach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/Dinkelbach.lean) · 31 public theorems · 0 definitions · 513 lines

Extension of `PaperLib.Optimization.Dinkelbach` (`PaperLib.Optimization.Fractional.DinkelbachFractional`) with supremum attainment, parametric optimality-root characterizations, quantitative value-function convexity, Lipschitz continuity, and strict-antitonicity theory, concave-convex subproblem preservation, and geometric convergence of the exact Dinkelbach ratio iteration (`λ_{n+1} = f(x_n) / g(x_n)`).

**Main declarations**

- **Supremum bounds and factorization**: `PaperLib.Optimization.Dinkelbach.le_dinkelbachValue`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_le`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_eq_of_isMaxOn`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap_eq_sub_mul`.
- **Parametric root equivalence and strict trichotomy**: `PaperLib.Optimization.Dinkelbach.isMaxOn_fractionalRatio_iff_dinkelbachGap_eq`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_eq_zero_iff`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_pos_iff`.
- **Analytic properties of `PaperLib.Optimization.Dinkelbach.dinkelbachValue`**: `PaperLib.Optimization.Dinkelbach.dinkelbachGap_antitone`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap_strictAnti`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_antitoneOn`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_antitone_univ`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_le_sub_mul`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_strictAntiOn`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_strictAnti`, `PaperLib.Optimization.Dinkelbach.bddAbove_image_dinkelbachGap_of_bdd`, `PaperLib.Optimization.Dinkelbach.bddAbove_image_dinkelbachGap_of_isCompact`, `PaperLib.Optimization.Dinkelbach.convexOn_dinkelbachValue`, `PaperLib.Optimization.Dinkelbach.abs_dinkelbachValue_sub_le`, `PaperLib.Optimization.Dinkelbach.dinkelbachRoot_unique`.
- **Concave-convex subproblem and exact iterative convergence**: `PaperLib.Optimization.Dinkelbach.concaveOn_dinkelbachGap`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_residual_nonneg_zero`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_residual_nonneg_succ`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_residual_nonneg`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_monotone_succ`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_monotone`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_succ_le_optimal`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_le_optimal`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_sub_mul_le`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_sub_le_contraction`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_sub_le_pow`, `PaperLib.Optimization.Dinkelbach.dinkelbachIter_tendsto`.

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Jagannathan 1966](https://doi.org/10.1287/mnsc.12.7.609), *On Some Properties of Programming Problems in Parametric form Pertaining to Fractional Programming*; [Schaible 1976](https://doi.org/10.1287/mnsc.22.8.868), *Fractional Programming. II, On Dinkelbach's Algorithm*


### Parametric Fractional Programming: Dinkelbach–Schaible Superlinear Convergence & Homogenization

`PaperLib.Optimization.Fractional.DinkelbachCharnesCooper.ParametricDinkelbachSuperlinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/DinkelbachCharnesCooper/ParametricDinkelbachSuperlinear.lean) · 127 public theorems · 19 definitions · 1,495 lines

Flags: 2 formalization caveats

Universe-polymorphic theory of parametric scalar and generalized minimax fractional programming, Schaible Q-superlinear convergence, and Charnes–Cooper homogenization under standard Lean axioms: 1–2. `FractionalProgram`, `dinkelbachAux`/`dinkelbachMaxAux`, concavity, slope/Lipschitz, root. 3–4. `dinkelbach_optimal_iff_root_zero`, `dinkelbach_convexConcave_monotone`, `QuasiconvexOn`. 5–6. `dinkelbachIter_qSuperlinear`, compact convergence, `GeneralizedFractionalProgram` (Q-linear). 7–8. `charnesCooper_linearFractional_equiv`, `matrixInequalityLFP`, positive/negative witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`FractionalProgram`, `ratio`, `ratio_def`, `ratio_apply`, `den_ne`, `den_nonneg`, `IsMinimizer`, `isMinimizer_def`, `isMinimizer_iff`, `IsMinimizer.mem`, `IsMinimizer.isMinOn`, `IsMinimizer.ratio_le`, `IsMinimizer.isLeast`, `IsMinimizer.csInf_eq`, `IsMaximizer`, `isMaximizer_def`, `isMaximizer_iff`, `IsMaximizer.mem`, `IsMaximizer.isMaxOn`, `IsMaximizer.le_ratio`, `IsMaximizer.isGreatest`, `IsMaximizer.csSup_eq`, `IsAuxMinimizer`, `isAuxMinimizer_def`, `isAuxMinimizer_iff`, `isAuxMinimizer_iff_sub`, `IsAuxMinimizer.mem`, `IsAuxMinimizer.isMinOn`, `IsAuxMinimizer.le`, `IsAuxMaximizer`, `isAuxMaximizer_def`, `isAuxMaximizer_iff`, `dinkelbachAux`, `dinkelbachAux_def`, `dinkelbachAux_apply`, `dinkelbachAux_eq_sInf`, `dinkelbachMaxAux`, `dinkelbachMaxAux_def`, `dinkelbachMaxAux_apply`, `dinkelbachAux_le_of_mem` …

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Charnes & Cooper 1962](https://doi.org/10.1002/nav.3800090303), *Programming with linear fractional functionals*; [Schaible 1976](https://doi.org/10.1287/mnsc.22.8.868), *Fractional Programming. II, On Dinkelbach's Algorithm*; [Crouzeix, Ferland & Schaible 1985](https://doi.org/10.1007/bf00941314), *An algorithm for generalized fractional programs*; [Crouzeix, Ferland & Schaible 1986](https://doi.org/10.1007/bf00938484), *A note on an algorithm for generalized fractional programs*


### Nonlinear Fractional Programming, Dinkelbach Transform, and Surrogate Bounds

`PaperLib.Optimization.Fractional.DinkelbachFractional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/DinkelbachFractional.lean) · 34 public theorems · 4 definitions · 776 lines

Flags: 2 formalization caveats

Reusable optimization infrastructure for single-ratio nonlinear fractional programming, Dinkelbach's parametric subtractive transform, majorization-minimization (inner-surrogate) Dinkelbach iteration, and elementary convex, exponential, and trigonometric quadratic surrogate inequalities:

1. **Nonlinear fractional programming and Dinkelbach's subtractive transform**: `PaperLib.Optimization.Dinkelbach.fractionalRatio`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap`, and `PaperLib.Optimization.Dinkelbach.dinkelbachValue`, together with sign-equivalence characterizations under positive denominators (`dinkelbachGap_nonneg_iff_ratio_ge`, `dinkelbachGap_pos_iff_ratio_gt`, `dinkelbachGap_le_zero_iff_ratio_le`), Dinkelbach's global maximizer equivalence (`isMaxOn_fractionalRatio_iff_dinkelbachGap`), zero optimal gap at a maximizer (`dinkelbachValue_eq_zero_of_isMaxOn`), sublevel equivalence (`dinkelbachValue_nonpos_iff_ratio_le`), and antitonicity in the parameter `α` under nonnegative denominators (`dinkelbachValue_antitone`).
2. **Inner-surrogate / majorization-minimization Dinkelbach iteration**: for any feasible sequence `x : ℕ → X` and minorizing surrogate sequence `g : ℕ → X → ℝ` satisfying tangency at `x k` and one-step surrogate ascent `g k (x k) ≤ g k (x (k + 1))`, nonnegativity of the Dinkelbach step (`dinkelbach_surrogate_step_nonneg`), monotonicity of the ratio sequence (`dinkelbach_surrogate_monotone`), strict ratio improvement under strict surrogate ascent (`dinkelbach_surrogate_strict_of_lt`), convergence to a limit `L ≤ U` (`dinkelbach_surrogate_tendsto`), and `ε`-termination (`dinkelbach_surrogate_finite_termination`).
3. **Reusable convexity and Taylor surrogate inequalities**: arithmetic-geometric quadratic decouplings (`bilinear_le_half_weighted_sq`, `bilinear_eq_half_weighted_sq_self`), joint convexity of nonnegative weighted sum-of-squares (`convexOn_weighted_sq_sum`), tangent minorization of `γ ↦ (2 : ℝ) ^ γ` (`two_rpow_tangent_le`), and two-sided quadratic Taylor bounds for `Real.cos` (`cos_quadratic_lower_bound`, `cos_quadratic_upper_bound`).
4. **Sharpness counterexamples and private concrete domain witnesses**: sharpness counterexamples demonstrating failure of the ratio-gap equivalence when denominator positivity is violated (`dinkelbachGap_nonneg_iff_sharpness_neg_den`, `dinkelbachGap_nonneg_iff_sharpness_zero_den`), alongside private exact fractional maximization and Dinkelbach surrogate iteration witnesses for `(x + 1) / (x ^ 2 + 1)` on `Set.Icc (0 : ℝ) 2` attaining `(√2 + 1) / 2` at `√2 - 1`.

**Main declarations**

- `PaperLib.Optimization.Dinkelbach.fractionalRatio`, `PaperLib.Optimization.Dinkelbach.fractionalRatio_def`, `PaperLib.Optimization.Dinkelbach.fractionalRatio_apply`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap_def`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap_apply`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_def`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_empty`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_singleton`.
- `PaperLib.Optimization.Dinkelbach.dinkelbachGap_nonneg_iff_ratio_ge`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap_pos_iff_ratio_gt`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap_le_zero_iff_ratio_le`, `PaperLib.Optimization.Dinkelbach.isMaxOn_fractionalRatio_iff_dinkelbachGap`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_eq_zero_of_isMaxOn`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_nonpos_iff_ratio_le`, `PaperLib.Optimization.Dinkelbach.dinkelbachValue_antitone`.
- `PaperLib.Optimization.Dinkelbach.dinkelbach_surrogate_step_nonneg`, `PaperLib.Optimization.Dinkelbach.dinkelbach_surrogate_monotone`, `PaperLib.Optimization.Dinkelbach.dinkelbach_surrogate_strict_of_lt`, `PaperLib.Optimization.Dinkelbach.dinkelbach_surrogate_tendsto`, `PaperLib.Optimization.Dinkelbach.dinkelbach_surrogate_tendsto_of_bddAbove`, `PaperLib.Optimization.Dinkelbach.dinkelbach_surrogate_finite_termination`, `PaperLib.Optimization.Dinkelbach.dinkelbach_surrogate_finite_termination_of_le`.
- `PaperLib.Optimization.Dinkelbach.bilinear_le_half_weighted_sq`, `PaperLib.Optimization.Dinkelbach.bilinear_eq_half_weighted_sq_self`, `PaperLib.Optimization.Dinkelbach.convexOn_weighted_sq_sum`, `PaperLib.Optimization.Dinkelbach.two_rpow_tangent_le`, `PaperLib.Optimization.Dinkelbach.cos_quadratic_lower_bound`, `PaperLib.Optimization.Dinkelbach.cos_quadratic_upper_bound`.
- `PaperLib.Optimization.Dinkelbach.dinkelbachGap_nonneg_iff_sharpness_neg_den`, `PaperLib.Optimization.Dinkelbach.dinkelbachGap_nonneg_iff_sharpness_zero_den`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in Fractional.DinkelbachFractional (Nonlinear Fractional Programming, Dinkelbach Transform, and Surrogate Bounds). (15 declarations; Dinkelbach 1967; Nocedal & Wright 2006)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Fractional.DinkelbachFractional (Nonlinear Fractional Programming, Dinkelbach Transform, and Surrogate Bounds). (15 declarations; Dinkelbach 1967; Nocedal & Wright 2006)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Fractional.DinkelbachFractional (Nonlinear Fractional Programming, Dinkelbach Transform, and Surrogate Bounds). (4 declarations; Dinkelbach 1967; Nocedal & Wright 2006)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*


### Dinkelbach's Parametric Method for Nonlinear Fractional Programming

`PaperLib.Optimization.Fractional.DinkelbachMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/DinkelbachMax.lean) · 39 public theorems · 2 definitions · 613 lines

Universe-polymorphic formalization of Dinkelbach's parametric transformation, optimality equivalence, convex value-function calculus, iterative ratio ascent, geometric/superlinear contraction, and approximate stopping bounds for nonlinear fractional maximization (Jagannathan 1966; Dinkelbach 1967; Schaible 1976) under standard Lean axioms:

1. **Core definitions & sign calculus**: `PaperLib.Optimization.dinkelbachAux`, `PaperLib.Optimization.dinkelbachOptVal` (building on `PaperLib.Optimization.dinkelbachRatio` from `PaperLib.Optimization.Fractional.DinkelbachMin`), factorization `N x - μ * D x = D x * (N x / D x - μ)`, sign equivalences, and concavity (`PaperLib.Optimization.concaveOn_dinkelbachAux`).
2. **Optimality equivalence**: `PaperLib.Optimization.isMaxOn_dinkelbachRatio_iff`, `PaperLib.Optimization.isGreatest_dinkelbachRatio_image_iff`, and `PaperLib.Optimization.isMaxOn_dinkelbachRatio_iff_of_isGreatest`.
3. **Parametric value function**: `PaperLib.Optimization.bddAbove_dinkelbachAux_of_bdd`, `PaperLib.Optimization.bddAbove_dinkelbachAux_of_isCompact`, `PaperLib.Optimization.exists_isMaxOn_dinkelbachAux_of_isCompact`, `PaperLib.Optimization.convexOn_univ_dinkelbachOptVal`, `PaperLib.Optimization.dinkelbachOptVal_le_sub_mul_of_le`, `PaperLib.Optimization.antitone_dinkelbachOptVal`, `PaperLib.Optimization.strictAnti_dinkelbachOptVal_of_pos_inf`, `PaperLib.Optimization.sub_mul_le_dinkelbachOptVal_of_le`, `PaperLib.Optimization.abs_dinkelbachOptVal_sub_le`, `PaperLib.Optimization.continuous_dinkelbachOptVal`, and the sign trichotomy (`PaperLib.Optimization.dinkelbachOptVal_eq_zero_of_isGreatest`, `PaperLib.Optimization.dinkelbachOptVal_pos_iff`, `PaperLib.Optimization.dinkelbachOptVal_neg_iff`, `PaperLib.Optimization.dinkelbachOptVal_eq_zero_iff`).
4. **Iterative algorithm & stopping**: `PaperLib.Optimization.dinkelbachStep_le`, `PaperLib.Optimization.dinkelbachStep_lt`, `PaperLib.Optimization.monotone_dinkelbach_iterates`, `PaperLib.Optimization.dinkelbach_contraction_step`, `PaperLib.Optimization.dinkelbach_gap_le_geom`, `PaperLib.Optimization.tendsto_dinkelbach_iterates`, `PaperLib.Optimization.tendsto_dinkelbach_superlinear`, `PaperLib.Optimization.dinkelbach_suboptimality_param_le`, and `PaperLib.Optimization.dinkelbach_suboptimality_le`.
5. **Sharpness counterexample**: `PaperLib.Optimization.dinkelbach_neg_denom_counterexample` (together with a closed-form concave-over-convex benchmark example).

**Public declarations** (extracted from source; the module docstring lists none)

`dinkelbachAux`, `dinkelbachAux_def`, `dinkelbachAux_apply`, `dinkelbachOptVal`, `dinkelbachOptVal_def`, `dinkelbachOptVal_apply`, `dinkelbachAux_eq_mul_sub_dinkelbachRatio`, `dinkelbachAux_self_dinkelbachRatio`, `dinkelbachAux_nonpos_iff`, `dinkelbachAux_lt_zero_iff`, `dinkelbachAux_nonneg_iff`, `dinkelbachAux_pos_iff`, `dinkelbachAux_eq_zero_iff`, `concaveOn_dinkelbachAux`, `isMaxOn_dinkelbachRatio_iff`, `isGreatest_dinkelbachRatio_image_iff`, `isMaxOn_dinkelbachRatio_iff_of_isGreatest`, `bddAbove_dinkelbachAux_of_bdd`, `bddAbove_dinkelbachAux_of_isCompact`, `exists_isMaxOn_dinkelbachAux_of_isCompact`, `convexOn_univ_dinkelbachOptVal`, `dinkelbachOptVal_le_sub_mul_of_le`, `antitone_dinkelbachOptVal`, `strictAnti_dinkelbachOptVal_of_pos_inf`, `sub_mul_le_dinkelbachOptVal_of_le`, `abs_dinkelbachOptVal_sub_le`, `continuous_dinkelbachOptVal`, `dinkelbachOptVal_eq_zero_of_isGreatest`, `dinkelbachOptVal_pos_iff`, `dinkelbachOptVal_neg_iff`, `dinkelbachOptVal_eq_zero_iff`, `dinkelbachStep_le`, `dinkelbachStep_lt`, `monotone_dinkelbach_iterates`, `dinkelbach_contraction_step`, `dinkelbach_gap_le_geom`, `tendsto_dinkelbach_iterates`, `tendsto_dinkelbach_superlinear`, `dinkelbach_suboptimality_param_le`, `dinkelbach_suboptimality_le` …

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Jagannathan 1966](https://doi.org/10.1287/mnsc.12.7.609), *On Some Properties of Programming Problems in Parametric form Pertaining to Fractional Programming*; [Schaible 1976](https://doi.org/10.1287/mnsc.22.8.868), *Fractional Programming. II, On Dinkelbach's Algorithm*


### Dinkelbach's Parametric Method for Fractional Minimization

`PaperLib.Optimization.Fractional.DinkelbachMin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/DinkelbachMin.lean) · 55 public theorems · 3 definitions · 1,035 lines

Flags: 2 formalization caveats

Formalization of Dinkelbach's parametric transformation for fractional minimization problems $\inf_{x \in S} N(x) / D(x)$ over an arbitrary feasible domain `S : Set α` in a type `α : Type*`:

1. **Core definitions and parametric `sInf` API**: `PaperLib.Optimization.dinkelbachRatio`, `PaperLib.Optimization.dinkelbachParamObj`, and `PaperLib.Optimization.dinkelbachParamVal` (`sInf` over `(dinkelbachParamObj N D q) '' S`), together with `_def`, `@[simp, grind =]` `_apply`, sign, and bounded-below `sInf` characterizations.
2. **Assumption-free optimality links**: for any `xStar ∈ S` with `∀ x ∈ S, 0 < D x`, `PaperLib.Optimization.isMinOn_dinkelbachRatio_iff_paramObj` gives the exact equivalence between minimality of `dinkelbachRatio N D` on `S` at `xStar` and minimality of `dinkelbachParamObj N D (dinkelbachRatio N D xStar)` on `S` at `xStar` (with zero compactness or all-parameter attainment assumptions), alongside `PaperLib.Optimization.dinkelbachParamVal_eq_zero_of_isMinOn_dinkelbachRatio` and root-attainment converses.
3. **Parametric value function properties (Dinkelbach 1967)**: antitonicity, strict antitonicity (`PaperLib.Optimization.strictAnti_dinkelbachParamVal`), concavity as a pointwise infimum of affine functions (`PaperLib.Optimization.concaveOn_dinkelbachParamVal`), global continuity on `ℝ` (`PaperLib.Optimization.continuous_dinkelbachParamVal`), existence and uniqueness of the zero root (`PaperLib.Optimization.existsUnique_dinkelbachParamVal_eq_zero` and the uniformly positive denominator corollary `PaperLib.Optimization.existsUnique_dinkelbachParamVal_eq_zero_of_bddBelow_den`), ratio attainment (`PaperLib.Optimization.exists_isMinOn_dinkelbachRatio`), and compact-domain specializations.
4. **Dinkelbach iteration step bounds**: single-step monotone improvement (`PaperLib.Optimization.dinkelbachStep_ratio_le`), strict-descent optimality characterization (`PaperLib.Optimization.dinkelbachStep_ratio_lt_iff`), denominator monotonicity (`PaperLib.Optimization.dinkelbachStep_den_le`), and Schaible's ratio contraction inequality (`PaperLib.Optimization.dinkelbachStep_ratio_sub_le_contraction`).
5. **Concrete examples**: a positive compact-interval example on `Set.Icc (0 : ℝ) 1` with interior rational minimizer, plus sharpness counterexamples on `Set.Ioc (0 : ℝ) 1` (unbounded ratio despite all-parameter attainment) and `Set.Ici (1 : ℝ)` (non-attained parametric infima).

**Main declarations**

- `PaperLib.Optimization.dinkelbachRatio`, `PaperLib.Optimization.dinkelbachParamObj`, `PaperLib.Optimization.dinkelbachParamVal`, `PaperLib.Optimization.dinkelbachParamVal_empty`, `PaperLib.Optimization.dinkelbachParamVal_le_of_mem`, `PaperLib.Optimization.le_dinkelbachParamVal_iff`, `PaperLib.Optimization.dinkelbachParamVal_eq_of_isMinOn`, `PaperLib.Optimization.isMinOn_dinkelbachParamObj_iff_eq`.
- `PaperLib.Optimization.isMinOn_dinkelbachRatio_of_paramObj`, `PaperLib.Optimization.isMinOn_paramObj_of_isMinOn_dinkelbachRatio`, `PaperLib.Optimization.isMinOn_dinkelbachRatio_iff_paramObj`, `PaperLib.Optimization.dinkelbachParamVal_eq_zero_of_isMinOn_dinkelbachRatio`, `PaperLib.Optimization.isMinOn_dinkelbachRatio_of_isMinOn_of_paramVal_eq_zero`, `PaperLib.Optimization.dinkelbachParamVal_eq_zero_iff_of_isMinOn`.
- `PaperLib.Optimization.antitone_dinkelbachParamVal_of_bddBelow`, `PaperLib.Optimization.antitone_dinkelbachParamVal`, `PaperLib.Optimization.strictAnti_dinkelbachParamVal`, `PaperLib.Optimization.concaveOn_dinkelbachParamVal_of_bddBelow`, `PaperLib.Optimization.concaveOn_dinkelbachParamVal`, `PaperLib.Optimization.continuous_dinkelbachParamVal_of_bddBelow`, `PaperLib.Optimization.continuous_dinkelbachParamVal`, `PaperLib.Optimization.bddBelow_dinkelbachRatio_of_bddBelow_den`, `PaperLib.Optimization.existsUnique_dinkelbachParamVal_eq_zero`, `PaperLib.Optimization.existsUnique_dinkelbachParamVal_eq_zero_of_bddBelow_den`, `PaperLib.Optimization.exists_isMinOn_dinkelbachRatio`, `PaperLib.Optimization.dinkelbachParamVal_eq_zero_iff_eq_sInf_ratio`, `PaperLib.Optimization.existsUnique_dinkelbachParamVal_eq_zero_of_isCompact`.
- `PaperLib.Optimization.dinkelbachStep_paramVal_eq`, `PaperLib.Optimization.dinkelbachStep_ratio_le`, `PaperLib.Optimization.dinkelbachStep_ratio_lt_iff`, `PaperLib.Optimization.dinkelbachStep_den_le`, `PaperLib.Optimization.dinkelbachStep_ratio_sub_mul_den_le`, `PaperLib.Optimization.dinkelbachStep_ratio_sub_le_contraction`.

**Literature-linked results**

- *theorem, exact match* — Dinkelbach optimality equivalence, concavity/continuity/strict antitonicity and unique zero root of the parametric value function, and Schaible's step contraction. (55 declarations; Dinkelbach 1967; Schaible 1976; Crouzeix & Ferland 1991)

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Schaible 1976](https://doi.org/10.1287/mnsc.22.8.868), *Fractional Programming. II, On Dinkelbach's Algorithm*; [Crouzeix & Ferland 1991](https://doi.org/10.1007/bf01582887), *Algorithms for generalized fractional programming*


### Generalized Fractional Programming and Parametric Dinkelbach Methods

`PaperLib.Optimization.Fractional.GeneralizedDinkelbach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/GeneralizedDinkelbach.lean) · 76 public theorems · 8 definitions · 1,072 lines

Flags: 1 formalization caveat

Generalized fractional programming and the parametric iterative method of Jagannathan (1966), Dinkelbach (1967), and Crouzeix, Ferland, and Schaible (1983, 1985) for maximizing `x ↦ min_{i ∈ I} f i x / g i x` over `s : Set α`, covering the fractional objective, residual, and value envelope (`genFracObj`, `dinkelbachResidual`, `dinkelbachVal`), positive-denominator threshold equivalences and Weierstrass compact attainment, two-sided difference-quotient bounds, `StrictAnti` and `LipschitzWith` regularity, unique root and optimality certificates, iterative `IsDinkelbachSeq` and stationary-freezing `dinkelbachIter` sequences, global `(1 - m / M)` q-linear convergence, cluster-point optimality, `≤ S.card` finite-set termination, single-ratio convexity, and multi-ratio box + unbounded non-attainment sharpness witnesses.

**Main declarations**

- `Optimization.Fractional.genFracObj`, `Optimization.Fractional.dinkelbachResidual`, `Optimization.Fractional.dinkelbachVal`: generalized fractional objective, parametric residual, and master value function.
- `Optimization.Fractional.le_genFracObj_iff_nonneg_dinkelbachResidual`, `Optimization.Fractional.lt_genFracObj_iff_pos_dinkelbachResidual`, `Optimization.Fractional.le_genFracObj_iff_forall_mul_le`, `Optimization.Fractional.dinkelbachResidual_eq_zero_iff`: threshold and root characterizations.
- `ContinuousOn.genFracObj`, `ContinuousOn.dinkelbachResidual`, `Optimization.Fractional.exists_isMaxOn_genFracObj_of_isCompact`, `Optimization.Fractional.exists_isMaxOn_dinkelbachResidual_of_isCompact`: continuity and compact attainment.
- `Optimization.Fractional.dinkelbachVal_sub_bounds`, `Optimization.Fractional.strictAnti_dinkelbachVal`, `Optimization.Fractional.lipschitzWith_dinkelbachVal`, `Optimization.Fractional.dinkelbachVal_eq_zero_iff`, `Optimization.Fractional.isMaxOn_genFracObj_iff_dinkelbachVal_eq_zero`: envelope regularity and root theory.
- `Optimization.Fractional.IsDinkelbachSeq`, `Optimization.Fractional.dinkelbachIter`, `Optimization.Fractional.sub_genFracObj_le_one_sub_div_mul`, `Optimization.Fractional.sub_genFracObj_le_pow_mul_of_isDinkelbachSeq`, `Optimization.Fractional.tendsto_genFracObj_of_isDinkelbachSeq`, `Optimization.Fractional.isMaxOn_genFracObj_of_mapClusterPt_isDinkelbachSeq`, `Optimization.Fractional.exists_le_card_isMaxOn_of_isDinkelbachSeq_finset`, `Optimization.Fractional.convexOn_dinkelbachVal_singleton`: q-linear convergence, cluster-point optimality, finite termination, and single-ratio convexity.
- `Optimization.Fractional.isMaxOn_genFracObj_fin_two_box_witness`, `Optimization.Fractional.not_exists_isMaxOn_genFracObj_Ici_witness`: concrete box and sharpness witnesses.

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Jagannathan 1966](https://doi.org/10.1287/mnsc.12.7.609), *On Some Properties of Programming Problems in Parametric form Pertaining to Fractional Programming*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Crouzeix, Ferland & Schaible 1985](https://doi.org/10.1007/bf00941314), *An algorithm for generalized fractional programs*; [Crouzeix, Ferland & Schaible 1986](https://doi.org/10.1007/bf00938484), *A note on an algorithm for generalized fractional programs*


### Hyperbolic Cutting Planes, Alternating Minimization, and Conic Epigraph Lifts

`PaperLib.Optimization.Fractional.HyperbolicCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/HyperbolicCut.lean) · 80 public theorems · 10 definitions · 858 lines

Flags: 4 formalization caveats

Majorize-minimize alternating subproblem theory, Konno–Kuno–Yajima linear hyperbolic cutting planes, and rotated/Lorentz second-order cone reformulations for multiplicative and sum-of-ratios fractional programming:

1. **Quadratic auxiliary subproblems and alternating minimization**: `PaperLib.Optimization.hyperbolicAuxTerm`, `PaperLib.Optimization.hyperbolicAuxObj`, closed-form minimizers `PaperLib.Optimization.optAuxZeta`, `PaperLib.Optimization.optAuxBeta`, `PaperLib.Optimization.optRatioZeta`, `PaperLib.Optimization.optRatioBeta`, majorize-minimize sandwich descent, and fixed-point stationarity.
2. **Konno–Kuno–Yajima linear hyperbolic cutting planes**: `PaperLib.Optimization.hyperbolicCut`, `PaperLib.Optimization.hyperbolicCutLinearMap`, valid outer approximation on `{1 ≤ ζ * β}`, ray contact, strict separation of `ζ₀ * β₀ < 1`, and `PaperLib.Optimization.IsHyperbolicCutFeasible`.
3. **Conic quadratic reformulations**: embeddings into `ProperCone.rotatedSecondOrderCone`, `ProperCone.secondOrderCone`, and finite `EuclideanSpace ℝ (Fin n)` cones.
4. **Concrete witnesses**: separation of `(1/2, 1/2)` and `(1/4, 1)`, single-cut gap `(3/2, 1/2)`, strict `Fin 2` alternating descent, and `Fin 2` cone boundary witnesses.

**Main declarations**

- **Auxiliary subproblems and alternating descent**: `PaperLib.Optimization.hyperbolicAuxTerm`, `PaperLib.Optimization.hyperbolicAuxObj`, `PaperLib.Optimization.optAuxZeta`, `PaperLib.Optimization.optAuxBeta`, `PaperLib.Optimization.optRatioZeta`, `PaperLib.Optimization.optRatioBeta`, `PaperLib.Optimization.hyperbolicAuxTerm_eq_add_sq`, `PaperLib.Optimization.mul_le_hyperbolicAuxTerm`, `PaperLib.Optimization.hyperbolicAuxTerm_eq_mul_iff`, `PaperLib.Optimization.isMinOn_hyperbolicAuxTerm_optAux`, `PaperLib.Optimization.hyperbolicAuxTerm_optRatio_sub_div`, `PaperLib.Optimization.hyperbolicAuxTerm_optRatio_eq_div_iff`, `PaperLib.Optimization.alternating_hyperbolicAux_sandwich`, `PaperLib.Optimization.alternating_sum_div_le`, `PaperLib.Optimization.alternating_sum_div_antitone`, `PaperLib.Optimization.alternating_fixedPoint_mul_eq`, `PaperLib.Optimization.alternating_fixedPoint_optRatio_eq`.
- **Linear hyperbolic cutting planes**: `PaperLib.Optimization.hyperbolicCut`, `PaperLib.Optimization.hyperbolicCutLinearMap`, `PaperLib.Optimization.hyperbolicCut_eq_sub_sq`, `PaperLib.Optimization.hyperbolicCut_nonpos_of_one_le_mul`, `PaperLib.Optimization.hyperbolicCut_ray`, `PaperLib.Optimization.hyperbolicCut_self`, `PaperLib.Optimization.hyperbolicCut_self_nonpos_iff`, `PaperLib.Optimization.hyperbolicCut_ray_proj_eq_zero`, `PaperLib.Optimization.hyperbolicCut_eq_zero_of_one_le_mul_iff`, `PaperLib.Optimization.hyperbolicCut_self_pos_of_mul_lt_one`, `PaperLib.Optimization.IsHyperbolicCutFeasible`, `PaperLib.Optimization.hyperbolicCutFeasibleSet`, `PaperLib.Optimization.convex_isHyperbolicCutFeasible`, `PaperLib.Optimization.isHyperbolicCutFeasible_of_one_le_mul`, `PaperLib.Optimization.not_isHyperbolicCutFeasible_insert_self`, `PaperLib.Optimization.isHyperbolicCutFeasible_pos_iff`, `PaperLib.Optimization.hyperbolicCutFeasibleSet_pos_eq`, `PaperLib.Optimization.sInf_hyperbolicCutFeasible_mono`, `PaperLib.Optimization.sInf_hyperbolicCutFeasible_le_sInf_one_le_mul`, `PaperLib.Optimization.sInf_hyperbolicAuxTerm_cutFeasible_le_mul`.
- **Conic quadratic reformulations**: `PaperLib.Optimization.one_le_mul_iff_polarLiftVec_mem_rotatedSecondOrderCone`, `PaperLib.Optimization.one_le_mul_iff_rotatedSecondOrderEquiv_mem_secondOrderCone`, `PaperLib.Optimization.one_le_mul_iff_lorentz_norm`, `PaperLib.Optimization.sq_le_iff_polarLiftVec_mem_rotatedSecondOrderCone`, `PaperLib.Optimization.sq_le_iff_rotatedSecondOrderEquiv_mem_secondOrderCone`, `PaperLib.Optimization.euclidean_sqrt_sum_sq_le_iff`, `PaperLib.Optimization.mem_secondOrderCone_euclideanSpace_iff`, `PaperLib.Optimization.mem_rotatedSecondOrderCone_euclideanSpace_iff`, `PaperLib.Optimization.mem_secondOrderCone_rotatedSecondOrderEquiv_euclideanSpace_iff`.

**Literature-linked results**

- *theorem, close match* — Alternating majorization-minimization descent, hyperbolic cutting-plane separation, and rotated/Lorentz second-order cone epigraph equivalences. (80 declarations; Konno, Kuno & Yajima 1994; Konno & Kuno 1992; Lobo, Vandenberghe, Boyd & Lebret 1998; Alizadeh & Goldfarb 2003)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Konno, Kuno & Yajima 1994](https://doi.org/10.1007/bf01096534), *Global minimization of a generalized convex multiplicative function*; [Konno & Kuno 1992](https://doi.org/10.1007/bf01580893), *Linear multiplicative programming*; [Lobo, Vandenberghe, Boyd & Lebret 1998](https://doi.org/10.1016/s0024-3795(98)10032-0), *Applications of second-order cone programming*; [Alizadeh & Goldfarb 2003](https://doi.org/10.1007/s10107-002-0339-5), *Second-order cone programming*


### Fractional Programming: Quadratic and Lagrangian Dual Transforms

`PaperLib.Optimization.Fractional.LagrangianDualTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/LagrangianDualTransform.lean) · 93 public theorems · 20 definitions · 1,480 lines

Flags: 3 formalization caveats

Shen–Yu quadratic transform and Lagrangian dual transform for multi-ratio and sum-of-logarithms-of-ratios fractional programs, block-coordinate ascent monotonicity, cluster-point stationarity, unscaled base-2 logarithm shift behavior, and `Fin 2` witnesses.

**Main declarations (in `namespace PaperLib.Optimization`)**

- Quadratic transform: `quadTransformTerm`, `multiRatioObj`, `quadTransformObj`, `quadTransformTerm_eq_sub_sq`, `quadTransformTerm_le_div`, `quadTransformTerm_eq_div_iff`, `strictConcaveOn_quadTransformTerm`, `hasDerivAt_quadTransformTerm`, `deriv_quadTransformTerm`, `deriv_quadTransformTerm_eq_zero_iff`, `quadTransformObj_le_multiRatioObj`, `quadTransformObj_eq_multiRatioObj_iff`, `isMaxOn_quadTransformObj_iff`, `sSup_quadTransformObj_eq_sSup_multiRatioObj`.
- Lagrangian dual & joint quadratic-log transforms: `lagrangianDualLogTerm`, `lagrangianDualLogbTwoTerm`, `lagrangianDualLogbTwoTerm_eq_div_log`, `lagrangianDualLogbTwoUnscaledTerm`, `unscaledLogbShiftConst`, `jointQuadLogTerm`, `jointQuadLogUnscaledTerm`, `sumLogRatioObj`, `lagrangianDualObj`, `lagrangianDualUnscaledObj`, `jointQuadLogObj`, `jointQuadLogUnscaledObj`, `lagrangianDualLogTerm_le_log`, `lagrangianDualLogTerm_eq_log_iff`, `hasDerivAt_lagrangianDualLogTerm`, `deriv_lagrangianDualLogTerm`, `strictConcaveOn_lagrangianDualLogTerm`, `lagrangianDualLogbTwoTerm_le_logb`, `lagrangianDualLogbTwoTerm_eq_logb_iff`, `hasDerivAt_lagrangianDualLogbTwoTerm`, `deriv_lagrangianDualLogbTwoTerm`, `deriv_lagrangianDualLogbTwoTerm_eq_zero_iff`, `strictConcaveOn_lagrangianDualLogbTwoTerm`, `lagrangianDualLogbTwoUnscaledTerm_le`, `lagrangianDualLogbTwoUnscaledTerm_eq_iff`, `hasDerivAt_lagrangianDualLogbTwoUnscaledTerm`, `deriv_lagrangianDualLogbTwoUnscaledTerm`, `deriv_lagrangianDualLogbTwoUnscaledTerm_div_eq`, `deriv_lagrangianDualLogbTwoUnscaledTerm_div_pos`, `jointQuadLogTerm_le_lagrangianDualLogbTwoTerm`, `jointQuadLogTerm_eq_iff`, `hasDerivAt_jointQuadLogTerm_xi`, `deriv_jointQuadLogTerm_xi`, `deriv_jointQuadLogTerm_xi_eq_zero_iff`, `hasDerivAt_jointQuadLogTerm_chi`, `deriv_jointQuadLogTerm_chi`, `deriv_jointQuadLogTerm_chi_eq_zero`, `jointQuadLogUnscaledTerm_le_lagrangianDualLogbTwoUnscaledTerm`, `jointQuadLogUnscaledTerm_le`, `jointQuadLogUnscaledTerm_eq_iff`, `lagrangianDualObj_le_sumLogRatioObj`, `lagrangianDualObj_eq_sumLogRatioObj_iff`, `jointQuadLogObj_le_lagrangianDualObj`, `jointQuadLogObj_eq_lagrangianDualObj_iff`, `jointQuadLogObj_le_sumLogRatioObj`, `jointQuadLogObj_eq_sumLogRatioObj_iff`, `jointQuadLogUnscaledObj_le`, `jointQuadLogUnscaledObj_eq_iff`, `isMaxOn_lagrangianDualObj_iff`, `isMaxOn_jointQuadLogObj_iff`, `isMaxOn_jointQuadLogUnscaledObj_iff`.
- Block-coordinate ascent & cluster-point stationarity: `IsFPBlockAscentSeq`, `IsFPBlockAscentSeq.mem_X`, `IsFPBlockAscentSeq.chi_nonneg`, `IsFPBlockAscentSeq.jointQuadLogObj_succ_self`, `IsFPBlockAscentSeq.mono_sumLogRatioObj`, `IsFPBlockAscentSeq.mono_jointQuadLogObj`, `IsFPBlockAscentSeq.tendsto_sumLogRatioObj`, `IsFPBlockAscentSeq.exists_mapClusterPt`, `IsFPBlockAscentSeq.exists_clusterPt`, `IsFPBlockAscentSeq.exists_clusterPt_self`, `IsFPBlockAscentSeq.eq_ratio_of_clusterPt`, `IsFPBlockAscentSeq.eq_ratio_of_clusterPt_self`, `IsFPBlockAscentSeq.deriv_eq_zero_of_clusterPt`, `IsFPBlockAscentSeq.deriv_eq_zero_of_clusterPt_self`.

**Literature-linked results**

- *theorem, close match* — Concavity, variational tightness, supremum equivalence, monotone ascent, and cluster-point stationarity of fractional-programming transforms. (93 declarations; Shen & Yu 2018; Shen & Yu 2018; Tseng 2001)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812748), *Fractional Programming for Communication Systems—Part II: Uplink Scheduling via Matching*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*


### Linear Fractional Programming and the Charnes–Cooper Transformation

`PaperLib.Optimization.Fractional.LinearFractional.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/LinearFractional/Basic.lean) · 66 public theorems · 9 definitions · 982 lines

Flags: 3 formalization caveats

Reusable theory for conic and inequality-constrained linear fractional programming (LFP) over `[AddCommGroup E] [Module ℝ E]` and arbitrary constraint index type `ι : Type*`: Charnes–Cooper LP formulation, cone-scaling instances, forward/inverse perspective bijection, optimality and `sInf`/`sSup` equivalences, `0 ≤ t` homogenization, ray monotonicity, topological closure, and concrete `Fin 2 → ℝ` solved and sharpness witnesses.

**Main declarations**

- **Formulation & cones**: `PaperLib.Optimization.lfpObj`, `PaperLib.Optimization.lfpFeasible`, `PaperLib.Optimization.convex_lfpFeasible`, `PaperLib.Optimization.charnesCooperObj`, `PaperLib.Optimization.charnesCooperObjLinear`, `PaperLib.Optimization.charnesCooperFeasible`, `PaperLib.Optimization.convex_charnesCooperFeasible`, `PaperLib.Optimization.isCone_univ`, `PaperLib.Optimization.isCone_convexCone`, `PaperLib.Optimization.isCone_pointedCone`, `PaperLib.Optimization.isCone_nonnegOrthant`.
- **Bijection & optimality**: `PaperLib.Optimization.charnesCooperMap`, `PaperLib.Optimization.charnesCooperInv`, `PaperLib.Optimization.bijOn_charnesCooperMap`, `PaperLib.Optimization.charnesCooperEquiv`, `PaperLib.Optimization.image_lfpObj_eq_image_charnesCooperObj`, `PaperLib.Optimization.isMinOn_lfpObj_iff_charnesCooper`, `PaperLib.Optimization.isMaxOn_lfpObj_iff_charnesCooper`, `PaperLib.Optimization.sInf_lfpObj_eq_sInf_charnesCooperObj`, `PaperLib.Optimization.sSup_lfpObj_eq_sSup_charnesCooperObj`.
- **Homogenization & closure**: `PaperLib.Optimization.charnesCooperHomogFeasible`, `PaperLib.Optimization.add_smul_mem_lfpFeasible_of_homog_zero`, `PaperLib.Optimization.antitoneOn_lfpObj_ray_of_le`, `PaperLib.Optimization.monotoneOn_lfpObj_ray_of_le`, `PaperLib.Optimization.tendsto_lfpObj_ray`, `PaperLib.Optimization.sInf_lfpObj_eq_sInf_charnesCooperHomog`, `PaperLib.Optimization.sSup_lfpObj_eq_sSup_charnesCooperHomog`, `PaperLib.Optimization.isClosed_charnesCooperHomogFeasible`, `PaperLib.Optimization.closure_charnesCooperFeasible_eq_homog`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Bajalinov 2003](https://doi.org/10.1007/978-1-4419-9174-4), *Linear-Fractional Programming Theory, Methods, Applications and Software*; [Charnes & Cooper 1962](https://doi.org/10.1002/nav.3800090303), *Programming with linear fractional functionals*; [Schaible 1976](https://doi.org/10.1287/mnsc.22.8.858), *Fractional Programming. I, Duality*; [Schaible 1976](https://doi.org/10.1287/mnsc.22.8.868), *Fractional Programming. II, On Dinkelbach's Algorithm*


### Classical and Look-Ahead Newton–Dinkelbach Convergence

`PaperLib.Optimization.Fractional.NewtonDinkelbach.LookAhead` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/NewtonDinkelbach/LookAhead.lean) · 38 public theorems · 3 definitions · 787 lines

Analytical convergence theory for the Classical and Look-Ahead Newton–Dinkelbach root-finding algorithms on globally concave scalar functions `f : ℝ → ℝ`, using the scalar concave superdifferential and non-differentiable concave Bregman divergence from `PaperLib.Optimization.Fractional.NewtonDinkelbach.SuperdiffBregman`.

**Main definitions**

- `PaperLib.Optimization.IsClassicalNDStep`: one step `(δ, g) ↦ (δ', g')` of the classical Newton–Dinkelbach method.
- `PaperLib.Optimization.IsLookAheadNDStep`: one step `(δ, g) ↦ (δ', g')` of the Look-Ahead Newton–Dinkelbach method with look-ahead success flag `laSuccess`.
- `PaperLib.Optimization.IsLookAheadNDTrace`: finite execution trace `(δ, g, succ)` of length `k` of the Look-Ahead Newton–Dinkelbach method.

**Main results**

- Step and trace characterizations (`PaperLib.Optimization`): `isClassicalNDStep_def`, `isClassicalNDStep_iff`, `isLookAheadNDStep_def`, `isLookAheadNDStep_iff`, `IsLookAheadNDStep.isClassicalNDStep_of_false`, `isLookAheadNDTrace_def`, `isLookAheadNDTrace_iff`, `lt_iff_pos_of_strictAnti_zero`, `le_iff_nonpos_of_strictAnti_zero`, `neg_of_mem_scalarConcaveSuperdiff_of_le`.
- Classical Newton–Dinkelbach single-step progress and sharp Bregman monotonicity (`PaperLib.Optimization`): `IsClassicalNDStep.le_next`, `IsClassicalNDStep.next_lt`, `IsClassicalNDStep.apply_next_nonpos`, `IsClassicalNDStep.apply_lt_apply_next`, `IsClassicalNDStep.le_next_slope`, `IsClassicalNDStep.next_slope_neg_of_apply_neg`, `IsClassicalNDStep.ratio_add_le_one`, `IsClassicalNDStep.next_slope_eq_iff`, `IsClassicalNDStep.concaveBregmanDiv_le`, `IsClassicalNDStep.concaveBregmanDiv_eq_iff`, `twoLineMinWitness_classicalNDStep_sSup_ne`.
- Look-Ahead Newton–Dinkelbach single-step, two-step halving, and trace convergence (`PaperLib.Optimization`): `IsLookAheadNDStep.le_next`, `IsLookAheadNDStep.next_lt`, `IsLookAheadNDStep.apply_next_nonpos`, `IsLookAheadNDStep.apply_lt_apply_next`, `IsLookAheadNDStep.le_next_slope`, `IsLookAheadNDStep.next_slope_neg`, `IsLookAheadNDStep.ratio_add_le_one`, `IsLookAheadNDStep.concaveBregmanDiv_lt_half_of_true`, `IsLookAheadNDStep.concaveBregmanDiv_le`, `IsLookAheadNDStep.concaveBregmanDiv_eq_iff`, `two_step_concaveBregmanDiv_lt_half`, `IsLookAheadNDTrace.root_le`, `IsLookAheadNDTrace.strictAnti`, `IsLookAheadNDTrace.concaveBregmanDiv_pos`, `IsLookAheadNDTrace.concaveBregmanDiv_step_two`, `IsLookAheadNDTrace.concaveBregmanDiv_le_pow`, `IsLookAheadNDTrace.concaveBregmanDiv_lt_pow`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Radzik 1992](https://doi.org/10.1109/sfcs.1992.267785), *Newton's method for fractional combinatorial optimization*; [Radzik 1998](https://doi.org/10.1007/978-1-4613-0303-9_6), *Fractional Combinatorial Optimization*


### Radzik's Strongly Polynomial Bounds via Polyhedral Extreme Points

`PaperLib.Optimization.Fractional.NewtonDinkelbach.RadzikBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/NewtonDinkelbach/RadzikBound.lean) · 7 public theorems · 1 definitions · 799 lines

Polyhedral extreme-point existence for line-free finite polyhedra, Radzik's $O(p \log p)$ linear and $O(n^2 \log n)$ quadratic bounds for geometrically decaying sums over $\{-1, 0, 1\}^p$ via integer Cramer determinants (`Matrix.det_le`), and the resulting $O(p \log p)$ Look-Ahead Newton–Dinkelbach iteration bound for binary fractional combinatorial optimization.

**Main results**

- Extreme points of line-free finite polyhedra (`PaperLib.Optimization`): `exists_extremePoint_polyhedron_of_lineFree`, `exists_extremePoint_polyhedron_of_nonneg`.
- Radzik's linear and quadratic bounds (`PaperLib.Optimization`): `two_pow_pred_le_of_radzik`, `radzik_linear_bound`, `radzik_linear_bound_abs`, `radzik_quadratic_bound`, `lookAhead_finiteAffineMin_binary_trace_bound`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Radzik 1992](https://doi.org/10.1109/sfcs.1992.267785), *Newton's method for fractional combinatorial optimization*; [Radzik 1998](https://doi.org/10.1007/978-1-4613-0303-9_6), *Fractional Combinatorial Optimization*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*


### Scalar Concave Superdifferentials, Finite Affine Envelopes, and Concave Bregman Divergences

`PaperLib.Optimization.Fractional.NewtonDinkelbach.SuperdiffBregman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/NewtonDinkelbach/SuperdiffBregman.lean) · 43 public theorems · 5 definitions · 759 lines

Foundational scalar nonsmooth concave analysis on `ℝ`, connecting `PaperLib.Convex.concaveSuperdiff` and `PaperLib.Convex.finsetMinEnvelope` from `PaperLib.Analysis.Convex.FiniteMin` to one-dimensional interval superdifferentials, active-branch characterizations of piecewise-affine minima, and the non-differentiable concave Bregman divergence used to analyze Look-Ahead Newton–Dinkelbach algorithms.

**Main definitions**

- `PaperLib.Optimization.scalarConcaveSuperdiff`: scalar concave superdifferential of `f : ℝ → ℝ` at `δ : ℝ` via `PaperLib.Convex.concaveSuperdiff`.
- `PaperLib.Optimization.finiteAffineMin`: pointwise minimum envelope of a nonempty finite family of affine functions on `ℝ`.
- `PaperLib.Optimization.concaveBregmanDiv`: non-differentiable concave Bregman divergence on `ℝ`.
- `PaperLib.Optimization.twoLineMinWitness`: concrete two-branch piecewise-affine concave witness.

**Main results**

- Scalar concave superdifferential (`PaperLib.Optimization`): `scalarConcaveSuperdiff_def`, `mem_scalarConcaveSuperdiff_iff`, `le_add_of_mem_scalarConcaveSuperdiff`, `isClosed_scalarConcaveSuperdiff`, `convex_scalarConcaveSuperdiff`, `sub_le_of_mem_scalarConcaveSuperdiff`, `le_sub_of_mem_scalarConcaveSuperdiff`, `bddBelow_scalarConcaveSuperdiff`, `bddAbove_scalarConcaveSuperdiff`, `scalarConcaveSuperdiff_antitone`, `antitone_of_mem_scalarConcaveSuperdiff`, `scalarConcaveSuperdiff_nonempty_of_concaveOn`, `sInf_mem_scalarConcaveSuperdiff`, `sSup_mem_scalarConcaveSuperdiff`, `scalarConcaveSuperdiff_eq_Icc`, `mem_scalarConcaveSuperdiff_iff_sInf_le_and_le_sSup`, `sInf_scalarConcaveSuperdiff_le_sSup`, `sInf_eq_sSup_of_mem_scalarConcaveSuperdiff_eq`.
- Finite affine minimum envelope (`PaperLib.Optimization`): `finiteAffineMin_def`, `finiteAffineMin_apply`, `concaveOn_finiteAffineMin`, `continuous_finiteAffineMin`, `strictAnti_finiteAffineMin`, `finiteAffineMin_root`, `finiteAffineMin_eq_zero_iff`, `mem_scalarConcaveSuperdiff_finiteAffineMin_of_mem_activeMinSet`, `mem_scalarConcaveSuperdiff_finiteAffineMin_iff`, `exists_mem_activeMinSet_neg_eq_sInf_scalarConcaveSuperdiff`, `exists_mem_activeMinSet_neg_eq_sSup_scalarConcaveSuperdiff`, `neg_of_mem_scalarConcaveSuperdiff_finiteAffineMin`.
- Concave Bregman divergence (`PaperLib.Optimization`): `concaveBregmanDiv_def`, `concaveBregmanDiv_self`, `concaveBregmanDiv_eq_of_lt`, `concaveBregmanDiv_eq_of_gt`, `add_mul_sub_le_concaveBregmanDiv`, `concaveBregmanDiv_nonneg_of_concaveOn`.
- Witnesses (`PaperLib.Optimization`): `twoLineMinWitness_apply`, `twoLineMinWitness_root_one`, `scalarConcaveSuperdiff_twoLineMinWitness_one`, `scalarConcaveSuperdiff_twoLineMinWitness_two`, `concaveBregmanDiv_twoLineMinWitness_one_two`, `concaveBregmanDiv_twoLineMinWitness_two_one`, `concaveBregmanDiv_twoLineMinWitness_three_one`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*


### Box-Constrained 1D Quadratic Maximization and Ball-Constrained Hermitian Quadratic Optimization

`PaperLib.Optimization.Fractional.QuadBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/QuadBall.lean) · 16 public theorems · 2 definitions · 573 lines

Flags: 1 formalization caveat

This module formalizes two quadratic subproblem solvers used in fractional programming and beamforming optimization:

1. **Box-constrained scalar quadratic maximization** (`PaperLib.Optimization.FractionalProgramming.boxQuadMax`): closed-form global maximizer `min u (max 0 (b / a))` of `x ↦ 2 * b * x - a * x ^ 2` on `Set.Icc 0 u` for `0 < a` and `0 ≤ u` (`isMaxOn_boxQuadMax`), together with the degenerate zero-curvature case `a = 0, b = 0` (`isMaxOn_boxQuadMax_of_eq_zero`).
2. **Ball-constrained Hermitian quadratic maximization on `EuclideanSpace ℂ (Fin M)`** (`PaperLib.Optimization.FractionalProgramming.quadBallObj`): maximizing `2 * Complex.re ⟪f, b⟫_ℂ - Complex.re ⟪f, A f⟫_ℂ` over `{f | ‖f‖ ^ 2 ≤ P}`, including:
- Exact KKT sufficiency (`PaperLib.Optimization.FractionalProgramming.isMaxOn_quadBall_of_kkt`): for any positive operator `A`, if `‖fStar‖ ^ 2 ≤ P`, `0 ≤ η`, `(A + (η : ℂ) • ContinuousLinearMap.id ℂ (EuclideanSpace ℂ (Fin M))) fStar = b`, and `η * (P - ‖fStar‖ ^ 2) = 0`, then `IsMaxOn (quadBallObj A b) {f | ‖f‖ ^ 2 ≤ P} fStar`.
- KKT existence (`PaperLib.Optimization.FractionalProgramming.exists_kkt_quadBall`): for `A = ∑ k : ι, (c k : ℂ) • rankOneOp (u k)` (`∀ k, 0 ≤ c k`), `b = ∑ k : ι, d k • u k` (`∀ k, c k = 0 → d k = 0`), and `0 < P`, existence of a KKT pair `(fStar, η)` proved via `LinearMap.IsSymmetric.eigenvectorBasis` and the intermediate value theorem on `η ≥ 0`.
- Unconditional global maximizer existence for all `0 ≤ P` (`PaperLib.Optimization.FractionalProgramming.exists_isMaxOn_quadBall`).

**Main declarations**

- `PaperLib.Optimization.FractionalProgramming.boxQuadMax`, `PaperLib.Optimization.FractionalProgramming.boxQuadMax_def`, `PaperLib.Optimization.FractionalProgramming.boxQuadMax_zero_zero`, `PaperLib.Optimization.FractionalProgramming.boxQuadMax_mem_Icc`, `PaperLib.Optimization.FractionalProgramming.isMaxOn_boxQuadMax`, `PaperLib.Optimization.FractionalProgramming.isMaxOn_boxQuadMax_of_eq_zero`, `PaperLib.Optimization.FractionalProgramming.isMaxOn_boxQuadMax_of_nonneg`.
- `PaperLib.Optimization.FractionalProgramming.quadBallObj`, `PaperLib.Optimization.FractionalProgramming.quadBallObj_def`, `PaperLib.Optimization.FractionalProgramming.quadBallObj_zero`, `PaperLib.Optimization.FractionalProgramming.isPositive_sum_smul_rankOneOp`, `PaperLib.Optimization.FractionalProgramming.mem_range_sum_smul_rankOneOp`, `PaperLib.Optimization.FractionalProgramming.quadBallObj_sub_eq_of_kkt`, `PaperLib.Optimization.FractionalProgramming.isMaxOn_quadBall_of_kkt`, `PaperLib.Optimization.FractionalProgramming.exists_kkt_quadBall_of_isPositive`, `PaperLib.Optimization.FractionalProgramming.exists_kkt_quadBall`, `PaperLib.Optimization.FractionalProgramming.exists_isMaxOn_quadBall_of_isPositive`, `PaperLib.Optimization.FractionalProgramming.exists_isMaxOn_quadBall`.

**Literature-linked results**

- *theorem, close match* — Closed-form interval maximization and KKT sufficiency and existence for ball-constrained Hermitian quadratic maximization. (16 declarations; Shen & Yu 2018; Moré 1978)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*; [Moré 1978](https://doi.org/10.1007/bfb0067700), *The Levenberg-Marquardt algorithm: Implementation and theory*


### Quadratic Transform for Fractional Programming and Block-Ascent Convergence

`PaperLib.Optimization.Fractional.QuadraticTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/QuadraticTransform.lean) · 19 public theorems · 3 definitions · 307 lines

Flags: 2 formalization caveats

This module develops the scalar quadratic transform for concave-convex fractional programming (Shen and Yu, 2018), together with monotone fractional rescaling and asymptotic convergence properties of two-block alternating maximization:

1. **Scalar quadratic transform**: `PaperLib.Optimization.quadraticTransform`, exact quadratic remainder identity `PaperLib.Optimization.quadraticTransform_sub_div`, global upper bound `PaperLib.Optimization.quadraticTransform_le_div`, closed-form maximizer `PaperLib.Optimization.quadraticTransformOpt`, tightness characterization `PaperLib.Optimization.quadraticTransform_eq_div_iff`, and concavity `PaperLib.Optimization.concaveOn_quadraticTransform`.
2. **Monotone fractional rescaling**: order isomorphism of `x ↦ x / (1 + c * x)` on `[0, ∞)` for `c ≥ 0` (`PaperLib.Optimization.strictMonoOn_self_div_one_add_mul`, `PaperLib.Optimization.self_div_one_add_mul_le_iff`).
3. **Two-block alternating maximization**: `PaperLib.Optimization.IsTwoBlockAlternatingTrajectory`, monotonic objective ascent (`PaperLib.Optimization.IsTwoBlockAlternatingTrajectory.monotone_value`), convergence of bounded trajectories (`PaperLib.Optimization.IsTwoBlockAlternatingTrajectory.tendsto_value`), sequential compactness extraction (`PaperLib.Optimization.exists_subseq_tendsto_of_isCompact`), limit-point block-maximizer persistence (`PaperLib.Optimization.clusterPoint_block_maximizer`), and two-block cluster-point optimality along convergent subsequences (`PaperLib.Optimization.IsTwoBlockAlternatingTrajectory.clusterPoint_block_maximizer`).

**Main declarations**

- **Quadratic transform API**: `PaperLib.Optimization.quadraticTransform`, `PaperLib.Optimization.quadraticTransform_def`, `PaperLib.Optimization.quadraticTransform_apply`, `PaperLib.Optimization.quadraticTransformOpt`, `PaperLib.Optimization.quadraticTransformOpt_def`, `PaperLib.Optimization.quadraticTransformOpt_apply`, `PaperLib.Optimization.quadraticTransform_sub_div`, `PaperLib.Optimization.quadraticTransform_le_div`, `PaperLib.Optimization.quadraticTransform_opt_eq`, `PaperLib.Optimization.quadraticTransform_eq_div_iff`, `PaperLib.Optimization.quadraticTransform_concavity_gap`, `PaperLib.Optimization.concaveOn_quadraticTransform`.
- **Monotone fractional rescaling**: `PaperLib.Optimization.self_div_one_add_mul_eq`, `PaperLib.Optimization.self_div_one_add_mul_le_iff`, `PaperLib.Optimization.self_div_one_add_mul_lt_iff`, `PaperLib.Optimization.strictMonoOn_self_div_one_add_mul`.
- **Two-block alternating maximization**: `PaperLib.Optimization.IsTwoBlockAlternatingTrajectory`, `PaperLib.Optimization.IsTwoBlockAlternatingTrajectory.monotone_value`, `PaperLib.Optimization.IsTwoBlockAlternatingTrajectory.tendsto_value`, `PaperLib.Optimization.exists_subseq_tendsto_of_isCompact`, `PaperLib.Optimization.clusterPoint_block_maximizer`, `PaperLib.Optimization.IsTwoBlockAlternatingTrajectory.clusterPoint_block_maximizer`.

**Literature-linked results**

- *theorem, close match* — Quadratic-transform concavity and tightness, monotone fractional rescaling, and cluster-point block optimality for alternating maximization. (18 declarations; Shen & Yu 2018; Shen & Yu 2018; Tseng 2001)

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812748), *Fractional Programming for Communication Systems—Part II: Uplink Scheduling via Matching*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*


### Quadratic and Lagrangian Dual Transforms for Fractional Programming

`PaperLib.Optimization.Fractional.QuadraticTransformExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/QuadraticTransformExt.lean) · 36 public theorems · 4 definitions · 798 lines

This module formalizes the Shen–Yu quadratic transform for complex/real ratio sums, extensions of the Lagrangian dual transform (`PaperLib.Optimization.lagrangianDualLogTerm`) to `(-1, ∞)` and `Finset ι` weighted sums (`PaperLib.Optimization.FractionalProgramming.logSinrDualObj`), and unconstrained Hermitian positive definite quadratic maximization over `RCLike` spaces.

**Main declarations**

- **Scalar and sum-of-ratios quadratic transform**: `PaperLib.Optimization.FractionalProgramming.quadTransformTerm`, `PaperLib.Optimization.FractionalProgramming.quadTransformTerm_def`, `PaperLib.Optimization.FractionalProgramming.quadTransformTerm_zero_left`, `PaperLib.Optimization.FractionalProgramming.quadTransformTerm_zero_right`, `PaperLib.Optimization.FractionalProgramming.quadTransformTerm_zero_denom`, `PaperLib.Optimization.FractionalProgramming.quadTransformTerm_eq_sub_sq`, `PaperLib.Optimization.FractionalProgramming.quadTransformTerm_opt`, `PaperLib.Optimization.FractionalProgramming.quadTransformTerm_le_div`, `PaperLib.Optimization.FractionalProgramming.quadTransformTerm_eq_div_iff`, `PaperLib.Optimization.FractionalProgramming.isGreatest_range_quadTransformTerm`, `PaperLib.Optimization.FractionalProgramming.concaveOn_quadTransformTerm`, `PaperLib.Optimization.FractionalProgramming.strictConcaveOn_quadTransformTerm`, `PaperLib.Optimization.FractionalProgramming.quadTransformSum`, `PaperLib.Optimization.FractionalProgramming.quadTransformSum_def`, `PaperLib.Optimization.FractionalProgramming.quadTransformSum_le_sum_div`, `PaperLib.Optimization.FractionalProgramming.quadTransformSum_eq_sum_div_iff`, `PaperLib.Optimization.FractionalProgramming.isGreatest_range_quadTransformSum`, `PaperLib.Optimization.FractionalProgramming.concaveOn_quadTransformSum`.
- **Lagrangian dual transform extensions for log-ratio sums**: `PaperLib.Optimization.lagrangianDualLogTerm_zero_left`, `PaperLib.Optimization.lagrangianDualLogTerm_div`, `PaperLib.Optimization.lagrangianDualLogTerm_sub_log_eq`, `PaperLib.Optimization.lagrangianDualLogTerm_le_log_of_neg_one_lt`, `PaperLib.Optimization.lagrangianDualLogTerm_eq_log_iff_of_neg_one_lt`, `PaperLib.Optimization.isGreatest_Ioi_lagrangianDualLogTerm`, `PaperLib.Optimization.isGreatest_Ici_lagrangianDualLogTerm`, `PaperLib.Optimization.strictConcaveOn_Ioi_lagrangianDualLogTerm`, `PaperLib.Optimization.FractionalProgramming.logSinrDualObj`, `PaperLib.Optimization.FractionalProgramming.logSinrDualObj_def`, `PaperLib.Optimization.FractionalProgramming.logSinrDualObj_le_sum_log`, `PaperLib.Optimization.FractionalProgramming.logSinrDualObj_eq_sum_log_iff`, `PaperLib.Optimization.FractionalProgramming.isGreatest_logSinrDualObj`.
- **Unconstrained Hermitian positive definite quadratic maximization**: `PaperLib.Matrix.two_re_dot_sub_hermQuadForm_eq`, `PaperLib.Matrix.two_re_dot_sub_hermQuadForm_le`, `PaperLib.Matrix.two_re_dot_sub_hermQuadForm_eq_iff`, `PaperLib.Matrix.isGreatest_range_two_re_dot_sub_hermQuadForm`, `PaperLib.Matrix.hermQuadLinearCLM`, `PaperLib.Matrix.hermQuadLinearCLM_apply`, `PaperLib.Matrix.hermQuadLinearCLM_eq_zero_iff`, `PaperLib.Matrix.hasFDerivAt_two_re_dot_sub_hermQuadForm`, `PaperLib.Matrix.hasFDerivAt_zero_iff_eq_inv_mulVec`.

**Literature-linked results**

- *theorem, close match* — Variational upper bounds, concavity, Fréchet derivative stationarity, and unconstrained Hermitian positive-definite quadratic maximization. (36 declarations; Shen & Yu 2018; Shen & Yu 2018; Shen, Yu, Zhao & Palomar 2019)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812748), *Fractional Programming for Communication Systems—Part II: Uplink Scheduling via Matching*; [Shen, Yu, Zhao & Palomar 2019](https://doi.org/10.1109/tnet.2019.2943561), *Optimization of MIMO Device-to-Device Networks via Matrix Fractional Programming: A Minorization–Maximization Approach*


### Lagrangian Dual Transform, Complex Quadratic Transform, and Unit-Circle Phase Alignment

`PaperLib.Optimization.Fractional.QuadraticTransformExtra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/QuadraticTransformExtra.lean) · 30 public theorems · 7 definitions · 380 lines

Flags: 2 formalization caveats

Foundational variational majorization-minimization transforms for sum-of-logarithmic-ratios and sum-of-complex-quadratic-ratios fractional programs, together with unit-circle linear phase alignment over continuous and `M`-ary PSK phase constellations:

1. **Lagrangian dual transform**: `PaperLib.Optimization.lagrangianDualTerm`, `PaperLib.Optimization.lagrangianDualSum`, the concave variational upper bound `lagrangianDualTerm r η ≤ Real.log (1 + r)` on `0 ≤ r`, `-1 < η`, and exact tightness characterization `η = r`.
2. **Complex quadratic transform**: `PaperLib.Optimization.complexQuadraticTerm`, `PaperLib.Optimization.optComplexQuadraticAux`, `PaperLib.Optimization.complexQuadraticSum`, completing-the-square remainder identity `complexQuadraticTerm_eq_sub_sq`, upper bound `complexQuadraticTerm_le`, and exact attainment at `optComplexQuadraticAux w d z`.
3. **Unit-circle linear phase alignment**: `PaperLib.Optimization.unitCircleLinearObj`, exact cosine identity `unitCircleLinearObj_eq_two_mul_norm_mul_cos`, continuous global maximum at `Complex.arg a`, and existence of optimal quantized phase shifts on `M`-ary PSK grids `PaperLib.Optimization.discretePskAngle`.

**Main declarations**

- **Lagrangian dual transform**: `PaperLib.Optimization.lagrangianDualTerm`, `PaperLib.Optimization.lagrangianDualSum`, `PaperLib.Optimization.lagrangianDualTerm_le_log`, `PaperLib.Optimization.lagrangianDualTerm_eq_log_iff`, `PaperLib.Optimization.lagrangianDualTerm_self`, `PaperLib.Optimization.lagrangianDualSum_le_sum_log`, `PaperLib.Optimization.lagrangianDualSum_eq_sum_log_iff`.
- **Complex quadratic transform**: `PaperLib.Optimization.complexQuadraticTerm`, `PaperLib.Optimization.optComplexQuadraticAux`, `PaperLib.Optimization.complexQuadraticTerm_eq_sub_sq`, `PaperLib.Optimization.complexQuadraticTerm_le`, `PaperLib.Optimization.complexQuadraticTerm_eq_iff`, `PaperLib.Optimization.complexQuadraticTerm_opt`, `PaperLib.Optimization.complexQuadraticSum`, `PaperLib.Optimization.complexQuadraticSum_le`, `PaperLib.Optimization.complexQuadraticSum_eq_iff`.
- **Unit-circle phase alignment**: `PaperLib.Optimization.unitCircleLinearObj`, `PaperLib.Optimization.unitCircleLinearObj_le`, `PaperLib.Optimization.unitCircleLinearObj_arg`, `PaperLib.Optimization.unitCircleLinearObj_eq_two_mul_norm_mul_cos`, `PaperLib.Optimization.unitCircleLinearObj_eq_two_mul_norm_iff`, `PaperLib.Optimization.discretePskAngle`, `PaperLib.Optimization.exists_opt_discretePskAngle`.

**Literature-linked results**

- *theorem, close match* — Tightness and concavity of Lagrangian dual and complex quadratic transforms, cosine polar identity, and optimal continuous/PSK phase alignment. (30 declarations; Shen & Yu 2018; Shen & Yu 2018; Hunter & Lange 2004; Song, Babu & Palomar 2015)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812748), *Fractional Programming for Communication Systems—Part II: Uplink Scheduling via Matching*; [Hunter & Lange 2004](https://doi.org/10.1198/0003130042836), *A Tutorial on MM Algorithms*; [Song, Babu & Palomar 2015](https://doi.org/10.1109/tsp.2015.2425808), *Optimization Methods for Designing Sequences With Low Autocorrelation Sidelobes*


### Shen–Yu Quadratic Transform for Fractional Programming

`PaperLib.Optimization.Fractional.RatioQuadTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/RatioQuadTransform.lean) · 44 public theorems · 8 definitions · 696 lines

Flags: 2 formalization caveats

Reusable optimization infrastructure for the Shen–Yu quadratic transform across ratio-minimization, finite-sum ratio-minimization, ratio-maximization, and logarithmic signal-to-interference-plus-noise ratio (SINR) fractional programs:

1. **Scalar Minimization Quadratic Transform**: `Optimization.quadMinSurrogate` and `Optimization.quadMinAux`, with upper-bounding (`Optimization.div_le_quadMinSurrogate`, `Optimization.inv_le_quadMinSurrogate`), strict gap off `quadMinAux` (`Optimization.div_lt_quadMinSurrogate`), attainment (`Optimization.quadMinSurrogate_quadMinAux`), `(0, ∞)` optimality characterization (`Optimization.isMinOn_Ioi_quadMinSurrogate_iff`), and exact infimum identity (`Optimization.sInf_quadMinSurrogate_eq_div`).
2. **Finite-Sum Ratio-Minimization Equivalence**: `Optimization.sumQuadMinSurrogate`, sum bound (`Optimization.sum_div_le_sumQuadMinSurrogate`), exact recovery (`Optimization.sumQuadMinSurrogate_eq_sum_div`), and joint minimization equivalence over `C ×ˢ {t | ∀ i ∈ s, 0 < t i}` (`Optimization.isMinOn_sum_div_iff_exists_isMinOn_sumQuadMinSurrogate`).
3. **Ratio-Maximization and Logarithmic SINR Quadratic Transform**: `Optimization.quadMaxSurrogate`, `Optimization.quadMaxAux`, minorization (`Optimization.quadMaxSurrogate_le_div`), strict gap (`Optimization.quadMaxSurrogate_lt_div`), global maximization characterization (`Optimization.isMax_quadMaxSurrogate_iff`), supremum identity (`Optimization.sSup_quadMaxSurrogate_eq_div`), logarithmic SINR surrogate `Optimization.logSinrSurrogate` (`Optimization.one_add_quadMaxSurrogate_quadMaxAux_pos`, `Optimization.logSinrSurrogate_quadMaxAux`, `Optimization.logSinrSurrogate_le`, `Optimization.logSinrSurrogate_lt`), and finite-sum maximization surrogates (`Optimization.sumQuadMaxSurrogate`, `Optimization.sumLogSinrSurrogate`).

**Main declarations**

- `Optimization.quadMinSurrogate`, `Optimization.quadMinSurrogate_def`, `Optimization.quadMinAux`, `Optimization.quadMinAux_def`, `Optimization.quadMinAux_pos`, `Optimization.quadMinSurrogate_quadMinAux`, `Optimization.div_le_quadMinSurrogate`, `Optimization.inv_le_quadMinSurrogate`, `Optimization.div_lt_quadMinSurrogate`, `Optimization.isMinOn_Ioi_quadMinSurrogate_iff`, `Optimization.mem_Ioi_and_isMinOn_quadMinSurrogate_iff`, `Optimization.sInf_quadMinSurrogate_eq_div`.
- `Optimization.sumQuadMinSurrogate`, `Optimization.sumQuadMinSurrogate_def`, `Optimization.sumQuadMinSurrogate_apply`, `Optimization.sum_div_le_sumQuadMinSurrogate`, `Optimization.sumQuadMinSurrogate_eq_sum_div`, `Optimization.eq_quadMinAux_of_isMinOn_sumQuadMinSurrogate`, `Optimization.isMinOn_sum_div_iff_exists_isMinOn_sumQuadMinSurrogate`.
- `Optimization.quadMaxSurrogate`, `Optimization.quadMaxSurrogate_def`, `Optimization.quadMaxAux`, `Optimization.quadMaxAux_def`, `Optimization.quadMaxAux_nonneg`, `Optimization.quadMaxSurrogate_quadMaxAux`, `Optimization.quadMaxSurrogate_le_div`, `Optimization.quadMaxSurrogate_lt_div`, `Optimization.isMax_quadMaxSurrogate_iff`, `Optimization.sSup_quadMaxSurrogate_eq_div`.
- `Optimization.logSinrSurrogate`, `Optimization.logSinrSurrogate_def`, `Optimization.one_add_quadMaxSurrogate_quadMaxAux_pos`, `Optimization.logSinrSurrogate_quadMaxAux`, `Optimization.logSinrSurrogate_le`, `Optimization.logSinrSurrogate_lt`.
- `Optimization.sumQuadMaxSurrogate`, `Optimization.sumQuadMaxSurrogate_def`, `Optimization.sumQuadMaxSurrogate_apply`, `Optimization.sumQuadMaxSurrogate_le_sum_div`, `Optimization.sumQuadMaxSurrogate_eq_sum_div`, `Optimization.isMaxOn_sum_div_iff_exists_isMaxOn_sumQuadMaxSurrogate`, `Optimization.sumLogSinrSurrogate`, `Optimization.sumLogSinrSurrogate_def`, `Optimization.sumLogSinrSurrogate_apply`, `Optimization.sumLogSinrSurrogate_le`, `Optimization.sumLogSinrSurrogate_eq`, `Optimization.isMaxOn_sum_log_sinr_iff_exists_isMaxOn_sumLogSinrSurrogate`.

**Sources**: [Stancu-Minasian 1997](https://doi.org/10.1007/978-94-009-0035-6), *Fractional Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*


### Rank-One Operators, Generalized Rayleigh Quotients, and Sherman–Morrison Beamforming

`PaperLib.Optimization.Fractional.Rayleigh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Fractional/Rayleigh.lean) · 46 public theorems · 8 definitions · 901 lines

Flags: 2 formalization caveats

This module develops finite-dimensional complex Hermitian covariance operators, generalized Rayleigh quotient maximization, and Sherman–Morrison proportionality on `EuclideanSpace ℂ (Fin M)`:

1. **Rank-one outer-product operators** (`PaperLib.Optimization.FractionalProgramming.rankOneOp`): `v ↦ ⟪u, v⟫_ℂ • u` constructed via `ContinuousLinearMap.smulRight (innerSL ℂ u) u`, proved to be self-adjoint and positive with quadratic form `Complex.re ⟪g, rankOneOp u g⟫_ℂ = ‖⟪g, u⟫_ℂ‖ ^ 2`.
2. **Interference-plus-noise and total covariance operators** (`PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp`, `PaperLib.Optimization.FractionalProgramming.totalCovOp`): `σSq • ContinuousLinearMap.id ℂ _ + ∑ k ∈ Finset.univ.erase n, rankOneOp (ζ k)` and `σSq • ContinuousLinearMap.id ℂ _ + ∑ k, rankOneOp (ζ k)`, together with self-adjointness, positive definiteness, `IsUnit`, and `ContinuousLinearEquiv` equivalences for `0 < σSq`.
3. **Generalized Rayleigh quotient maximization** (`PaperLib.Optimization.FractionalProgramming.genRayleighQuotient`, `PaperLib.Optimization.FractionalProgramming.genRayleighQuotient_le_of_eq`): for `0 < σSq` and `(interferencePlusNoiseOp σSq ζ n) w = ζ n`, every `g` satisfies `genRayleighQuotient (interferencePlusNoiseOp σSq ζ n) (ζ n) g ≤ Complex.re ⟪w, ζ n⟫_ℂ`, with exact attainment at `g = (‖w‖⁻¹ : ℂ) • w` when `w ≠ 0`.
4. **Sherman–Morrison proportionality and unit-sphere maximization** (`interferencePlusNoiseOp_apply_of_totalCovOp_eq`, `unitBeamformer`, `isMaxOn_genRayleighQuotient_unitBeamformer_of_totalCovOp_eq`, `exists_isMaxOn_genRayleighQuotient_sphere`): if `(totalCovOp σSq ζ) u = ζ n`, then `(interferencePlusNoiseOp σSq ζ n) u = (1 - ⟪ζ n, u⟫_ℂ) • ζ n` where `1 - ⟪ζ n, u⟫_ℂ` is real and strictly positive, so normalizing `u` (with fallback `EuclideanSpace.single ⟨0, hM⟩ 1` when `ζ n = 0`) yields the exact same unit beamformer as normalizing `w` and maximizes the generalized Rayleigh quotient over the Euclidean unit sphere `{g | ‖g‖ = 1}`.

**Main declarations**

- `PaperLib.Optimization.FractionalProgramming.rankOneOp`, `PaperLib.Optimization.FractionalProgramming.rankOneOp_def`, `PaperLib.Optimization.FractionalProgramming.rankOneOp_apply`, `PaperLib.Optimization.FractionalProgramming.rankOneOp_zero`, `PaperLib.Optimization.FractionalProgramming.rankOneOp_isSymmetric`, `PaperLib.Optimization.FractionalProgramming.rankOneOp_isSelfAdjoint`, `PaperLib.Optimization.FractionalProgramming.inner_rankOneOp_self`, `PaperLib.Optimization.FractionalProgramming.re_inner_rankOneOp_self`, `PaperLib.Optimization.FractionalProgramming.rankOneOp_isPositive`.
- `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp`, `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp_def`, `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp_apply`, `PaperLib.Optimization.FractionalProgramming.totalCovOp`, `PaperLib.Optimization.FractionalProgramming.totalCovOp_def`, `PaperLib.Optimization.FractionalProgramming.totalCovOp_apply`, `PaperLib.Optimization.FractionalProgramming.totalCovOp_eq_interferencePlusNoiseOp_add`, `PaperLib.Optimization.FractionalProgramming.totalCovOp_apply_eq_add`.
- `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp_isSelfAdjoint`, `PaperLib.Optimization.FractionalProgramming.totalCovOp_isSelfAdjoint`, `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp_inner_self`, `PaperLib.Optimization.FractionalProgramming.totalCovOp_inner_self`, `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp_re_inner_self`, `PaperLib.Optimization.FractionalProgramming.totalCovOp_re_inner_self`, `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp_isPositive`, `PaperLib.Optimization.FractionalProgramming.totalCovOp_isPositive`, `PaperLib.Optimization.FractionalProgramming.re_inner_interferencePlusNoiseOp_pos`, `PaperLib.Optimization.FractionalProgramming.re_inner_totalCovOp_pos`, `PaperLib.Optimization.FractionalProgramming.isUnit_interferencePlusNoiseOp`, `PaperLib.Optimization.FractionalProgramming.isUnit_totalCovOp`, `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseEquiv`, `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseEquiv_apply`, `PaperLib.Optimization.FractionalProgramming.apply_interferencePlusNoiseEquiv_symm`, `PaperLib.Optimization.FractionalProgramming.totalCovEquiv`, `PaperLib.Optimization.FractionalProgramming.totalCovEquiv_apply`, `PaperLib.Optimization.FractionalProgramming.apply_totalCovEquiv_symm`.
- `PaperLib.Optimization.FractionalProgramming.genRayleighQuotient`, `PaperLib.Optimization.FractionalProgramming.genRayleighQuotient_def`, `PaperLib.Optimization.FractionalProgramming.genRayleighQuotient_smul`, `PaperLib.Optimization.FractionalProgramming.genRayleighQuotient_le_of_eq`, `PaperLib.Optimization.FractionalProgramming.genRayleighQuotient_eq_of_eq`.
- `PaperLib.Optimization.FractionalProgramming.interferencePlusNoiseOp_apply_of_totalCovOp_eq`, `PaperLib.Optimization.FractionalProgramming.im_one_sub_inner_eq_zero_of_totalCovOp_eq`, `PaperLib.Optimization.FractionalProgramming.re_one_sub_inner_pos_of_totalCovOp_eq`, `PaperLib.Optimization.FractionalProgramming.one_sub_inner_eq_ofReal_of_totalCovOp_eq`, `eq_smul_of_totalCovOp_eq_of_interferencePlusNoiseOp_eq`, `PaperLib.Optimization.FractionalProgramming.norm_inv_smul_eq_of_totalCovOp_eq`, `PaperLib.Optimization.FractionalProgramming.unitBeamformer`, `PaperLib.Optimization.FractionalProgramming.unitBeamformer_def`, `PaperLib.Optimization.FractionalProgramming.norm_unitBeamformer`, `PaperLib.Optimization.FractionalProgramming.unitBeamformer_eq_of_totalCovOp_eq`, `isMaxOn_genRayleighQuotient_unitBeamformer_of_interferencePlusNoiseOp_eq`, `isMaxOn_genRayleighQuotient_unitBeamformer_of_totalCovOp_eq`, `PaperLib.Optimization.FractionalProgramming.exists_isMaxOn_genRayleighQuotient_sphere`.

**Literature-linked results**

- *theorem, close match* — Positive definiteness of regularized covariance sums, generalized Rayleigh quotient maximization, and Sherman–Morrison unit-beamformer equivalence. (46 declarations; Björnson, Bengtsson & Ottersten 2014; Shen & Yu 2018)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björnson, Bengtsson & Ottersten 2014](https://doi.org/10.1109/msp.2014.2312183), *Optimal Multiuser Transmit Beamforming: A Difficult Problem with a Simple Solution Structure*; [Shen & Yu 2018](https://doi.org/10.1109/tsp.2018.2812733), *Fractional Programming for Communication Systems—Part I: Power Control and Beamforming*


