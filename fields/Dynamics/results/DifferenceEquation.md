# Difference Equation

Area `PaperLib.Dynamics.DifferenceEquation` of DeepMind's PaperLib: 33 modules, 864 public theorems, 140 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Clark` | 43 | Clark's Local Stability Criterion and Nonautonomous Monotone Lag Comparison |
| `Comparison` | 15 | Comparison Functions: Class $\mathcal{L}$ and Sontag's Domination Lemma |
| `Contraction` | 32 | Contraction Criteria, Companion Shifts, $2 \times 2$ Jury–Schur, and Invariant Bounds |
| `CubicElimination` | 6 | Cubic Normal-Form Elimination and Quartic Remainder Estimates |
| `CubicJuryCriterion` | 7 | Real Cubic Jury / Schur–Cohn Criterion and Real-Root Escape |
| `DelayExpansion` | 101 | Iterated Delay Expansion Operators, Companion Iteration, and the $\ell^1$ Schur Criterion |
| `DelayLinearization` | 48 | Companion Linearization and Spectral Stability of Multi-Delay Difference Equations |
| `DiscreteLyapunov` | 22 | Direct Discrete Lyapunov Stability and Discrete Barbashin–Krasovskii Theorems |
| `GraphTransformCircle` | 1 | Contracting Graph Transform Construction of Attracting Invariant Circles |
| `Heteroclinic` | 28 | Discrete-Time Heteroclinic Cycles, Networks, and Fragmentary Asymptotic Stability |
| `LinearCanonicalizer` | 6 | Linear Canonicalizer for Planar Discrete-Time Bifurcations |
| `LinearInstability` | 18 | Nonlinear Discrete-Time Lyapunov First Instability |
| `Linearization` | 26 | State-Space Companion Linearization and Delay Equilibrium Stability |
| `LinearizedInstability` | 21 | Nonlinear Linearized Instability and Reducible Nonnegative Cone Repulsion |
| `MixedMonotoneDelay` | 97 | Mixed-Monotone Delay Difference Equations and Pseudo-Fixed-Point Squeezing |
| `MonotoneDelay` | 47 | Monotone Delay Difference Equations and Dissipative Bounds |
| `NeimarkSacker` | 16 | Supercritical Neimark–Sacker Bifurcation for Planar Discrete-Time Systems |
| `NonautonomousStability` | 19 | Nonautonomous Difference Equations and Uniform Global Exponential Stability |
| `PerronAsymptotics` | 4 | Perron's Asymptotic Rate Theorem for Perturbed Linear Difference Equations |
| `PerronRootTest` | 33 | Pituk's Sharp Perron Root Test for Nonautonomous Linear Difference Equations |
| `PoincarePerron` | 15 | Poincaré's Ratio Theorem for Nonautonomous Linear Difference Equations |
| `PolarGraphTransform` | 1 | Contracting Graph Transform for Polar Skew-Product Maps |
| `PolarLiftEstimates` | 15 | Polar Lift, Unit-Circle, and Branch-Cut-Free Logarithm Estimates |
| `PolarNormalForm` | 1 | Polar Normal-Form Reduction for Supercritical Neimark–Sacker Bifurcation |
| `PolarParamDiff` | 3 | Parameter-Difference and Normal-Form Remainder Bounds |
| `PolarRadialContractivity` | 2 | Radial Contractivity and Annulus Invariance for Rescaled Normal-Form Polar Maps |
| `PolarRescalingBounds` | 48 | Polar Rescaling Constants and Angular-Radial Bounds for Cubic Normal Forms |
| `Schroeder` | 3 | Kellett's Class-$\mathcal{K}$ Schröder Linearization Equations |
| `SpectralInstability` | 42 | Delay State-Space Linearization, Clark's Criterion, and Spectral Instability |
| `SpectralInstabilityExt` | 13 | Sylvester Spectral Invariance, Lyapunov First-Method Instability, and Hyperbolic Dichotomy |
| `Stability` | 71 | Discrete-Time Stability, Schur Linearization, Strict Subinvariance, and Cone Comparison |
| `SteinInnerNorm` | 45 | Stein-Adapted Inner-Product Norms, Ellipsoids, Contraction, and Operator Norms |
| `TaylorNormalForm` | 15 | Taylor Normal-Form Estimates and Cubic Complex Reduction |

### Clark's Local Stability Criterion and Nonautonomous Monotone Lag Comparison

`PaperLib.Dynamics.DifferenceEquation.Clark` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/Clark.lean) · 43 public theorems · 5 definitions · 839 lines

This module develops local linearization stability and nonautonomous monotone comparison theory for lag-ordered higher-order difference equations $x_{n+1} = f(x_n, x_{n-1}, \dots, x_{n-k})$:

1. **Lag-ordered `(k + 1)`-step recurrences and companion shift map (`Dynamics`)**: `Dynamics.IsLagSolution`, its index-reversal equivalence with `Dynamics.IsDelaySolution`, the first-order state-space shift operator `Dynamics.lagShiftMap`, and the canonical trajectory `Dynamics.lagOrbit` relating state-space iterates `(lagShiftMap f)^[n]` to scalar lag solutions.
2. **Clark companion matrices, characteristic polynomials, and Schur stability (`Matrix`)**: `Matrix.clarkCompanion`, its matrix-vector action, its characteristic polynomial `X ^ (k + 1) - ∑ i, C (q i) * X ^ (k - i.val)` over arbitrary commutative rings, complex root modulus bounds under `∑ i, |q i| < 1`, and block-contraction Schur stability `Matrix.isSchurStable_clarkCompanion`.
3. **Clark's local asymptotic stability theorem (`Dynamics`)**: Fréchet differentiation of `Dynamics.lagShiftMap` into `Matrix.clarkCompanion`, quantitative local geometric contraction, state-space local asymptotic stability (unconditional and relative to arbitrary subsets), and scalar sequence-level local asymptotic stability whenever `∑ i, |q i| < 1`.
4. **Nonautonomous monotone lag comparison (`Dynamics`)**: sub- and super-solution comparison on `ℕ` (`Dynamics.le_of_monotone_lag_comparison`), `ℤ` (`Dynamics.le_of_monotone_int_lag_comparison`), and two-step `ℤ` recurrences (`Dynamics.le_of_monotone_twoStep_comparison`) over arbitrary preorders.
5. **Nonlinear positive witness and boundary sharpness counterexample**: smooth nonlinear two-step local stability witness `Dynamics.clarkSinStep` (`|1/3| + |1/3| < 1`) and period-4 boundary counterexamples at `∑ i, |q i| = 1` (`q = ![0, -1]`) refuting both Schur stability of `Matrix.clarkCompanion` and local asymptotic stability of `Dynamics.lagShiftMap`.

**Main declarations**

- `Dynamics.IsLagSolution`, `Dynamics.isLagSolution_iff_isDelaySolution`, `Dynamics.lagShiftMap`, `Dynamics.lagOrbit`, `Dynamics.iterate_lagShiftMap_apply_of_isLagSolution`, `Dynamics.iterate_lagShiftMap_apply_lagOrbit`, `Dynamics.isLagSolution_lagOrbit`.
- `Matrix.clarkCompanion`, `Matrix.clarkCompanion_mulVec`, `Matrix.charpoly_clarkCompanion`, `Matrix.norm_lt_one_of_clark_poly_eq_zero`, `Matrix.norm_lt_one_of_aeval_charpoly_clarkCompanion_eq_zero`, `Matrix.norm_pow_clarkCompanion_mulVec_le`, `Matrix.isSchurStable_clarkCompanion`.
- `Dynamics.hasFDerivAt_sum_smul_proj_of_eq`, `Dynamics.hasFDerivAt_lagShiftMap`, `Dynamics.exists_norm_iterate_lagShiftMap_sub_le_of_sum_abs_lt_one`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_lagShiftMap_of_sum_abs_lt_one`, `Dynamics.isDiscreteLocallyAsymptoticallyStableIn_lagShiftMap_of_sum_abs_lt_one`, `Dynamics.isLocallyAsymptoticallyStable_isLagSolution_of_sum_abs_lt_one`.
- `Dynamics.le_of_monotone_lag_comparison`, `Dynamics.le_of_monotone_int_lag_comparison`, `Dynamics.le_of_monotone_twoStep_comparison`.
- `Dynamics.clarkSinStep`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_lagShiftMap_clarkSinStep`, `Dynamics.isLocallyAsymptoticallyStable_isLagSolution_clarkSinStep`, `Dynamics.not_isSchurStable_clarkCompanion_zero_neg_one`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_lagShiftMap_neg_snd`.

**Literature-linked results**

- *theorem, close match* — Clark absolute-sum unit-disk root criterion (∑ |q_j| &lt; 1), Schur stability of the companion matrix, and nonlinear local asymptotic stability of delayed difference equations. (40 declarations; Levin & May 1976)
- *theorem, close match* — Monotone lag comparison principles for scalar higher-order difference inequalities. (3 declarations; Kocic & Ladas 1993)

**Sources**: [Levin & May 1976](https://doi.org/10.1016/0040-5809(76)90043-5), *A note on difference-delay equations*; [Kocic & Ladas 1993](https://doi.org/10.1007/978-94-017-1703-8), *Global Behavior of Nonlinear Difference Equations of Higher Order with Applications*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Comparison Functions: Class $\mathcal{L}$ and Sontag's Domination Lemma

`PaperLib.Dynamics.DifferenceEquation.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/Comparison.lean) · 15 public theorems · 1 definitions · 536 lines

This module develops textbook comparison-function theory on `[0, ∞)`, extending `ODE.IsClassK`, `ODE.IsClassKInf`, and `ODE.IsClassKL` from `PaperLib.Analysis.ODE.ControlBarrier`:

1. **Class $\mathcal{L}$ functions (`ODE.IsClassL`)**: continuous, strictly decreasing functions $\sigma : \mathbb{R}_{\ge 0} \to \mathbb{R}$ tending to $0$ as $t \to +\infty$, with `_def`/`_iff` characterizations, positivity (`ODE.IsClassL.pos`), closure laws (positive scaling, addition, postcomposition with class-$\mathcal{K}$ functions), canonical witnesses (`exp (-c * t)`, `(t + 1)⁻¹`), and negative separation witness (`ODE.not_isClassL_const`).
2. **Sontag's $\mathcal{KL}$ domination lemma**: every Hahn–Khalil class-$\mathcal{KL}$ function $\beta : \mathbb{R}_{\ge 0} \times \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ admits class-$\mathcal{K}_\infty$ functions $\theta_1, \theta_2$ satisfying $\beta(s, t) \le \theta_1(\theta_2(s) e^{-t})$ for all $s, t \ge 0$ (`ODE.IsClassKL.exists_isClassKInf_exp_bound`), proved constructively via Sontag's 1998 decomposition under standard Lean axioms.

**Main declarations**

- `ODE.IsClassL`, `ODE.isClassL_def`, `ODE.isClassL_iff`, `ODE.IsClassL.pos`, `ODE.IsClassL.nonneg`, `ODE.IsClassL.const_mul`, `ODE.IsClassL.add`, `ODE.IsClassL.comp_isClassK`, `ODE.isClassL_exp_neg`, `ODE.isClassL_inv_add_one`, `ODE.not_isClassL_const`.
- `ODE.IsClassKL.exists_isClassKInf_exp_bound` (Sontag 1998, Proposition 7).

**Literature-linked results**

- *theorem, exact match* — Closure properties of class-L comparison functions and Sontag's multiplicative K_∞ exponential domination lemma for class-KL functions. (15 declarations; Kellett 2014)

**Sources**: [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*


### Contraction Criteria, Companion Shifts, $2 \times 2$ Jury–Schur, and Invariant Bounds

`PaperLib.Dynamics.DifferenceEquation.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/Contraction.lean) · 32 public theorems · 4 definitions · 1,134 lines

This module extends `PaperLib.Dynamics.DifferenceEquation` with four reusable components for autonomous discrete-time dynamical systems and higher-order difference equations:

1. **Multi-step distance and squared-norm contraction criteria**: global asymptotic stability on invariant sets `s` from $1$-step distance contraction (`Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_dist_le`), $r$-step distance contraction under continuity at a fixed point (`Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_iterate_dist_le`), Hogan–Zeilberger squared-norm contraction $\alpha \|T^r(x) - x^*\|^2 \le \|x - x^*\|^2$ with $\alpha > 1$ (`Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_iterate_norm_sq_le`), and an `L^∞` delay contraction theorem for $m$-step delay recurrences (`Dynamics.isDiscreteGloballyAsymptoticallyStableIn_companionShift_of_abs_sub_le`, `Dynamics.tendsto_delayOrbit_of_abs_sub_le`).
2. **State-space companion shift (`companionShift`)**: embedding of $m$-step delay difference equations $y_{n+m} = F(y_n, \dots, y_{n+m-1})$ as autonomous first-order systems on `Fin m → α` (`Dynamics.companionShift`) and `EuclideanSpace ℝ (Fin m)` (`Dynamics.euclideanCompanionShift`), with exact orbit correspondence (`Dynamics.companionShift_iterate_apply`), forward invariance, continuity, and convergence equivalences (`Dynamics.tendsto_companionShift_iff`).
3. **$2 \times 2$ Schur–Jury equivalence and multiple-equilibrium obstruction**: exact equivalence between `Matrix.IsSchurStable` for $2 \times 2$ real matrices and the Jury trace–determinant inequalities (`Matrix.isSchurStable_finTwo_iff_jury`), planar Jacobian bridge to `Dynamics.IsPlanarAttractingFixedPt` (`Dynamics.isSchurStable_planarJacobianMatrix_iff`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isPlanarAttractingFixedPt`), and failure of global asymptotic stability in the presence of a second equilibrium in `T2Space` (`Dynamics.not_isDiscreteGloballyAsymptoticallyStableIn_of_exists_ne_fixedPt`).
4. **Positive linear-fractional recurrences and invariant boundedness**: positivity and $(0, \infty)$-invariance of degree-$1$ positive linear-fractional difference equations `Dynamics.posLinearFractionalStep`, and uniform positive lower/upper bounds from nonnegative-coefficient polynomial invariants `P(x_n, ..., x_{n+k-1}) / (x_n ... x_{n+k-1}) = C` with $P(0) > 0$ and dominating monomials $X_i^{d_i} \prod_{j \ne i} X_j$ ($d_i \ge 2$) for each coordinate (`Dynamics.bounded_of_mvPolynomial_div_prod_invariant`), plus sharpness and planar witnesses.

**Main declarations**

- `Dynamics.tendsto_of_iterate_dist_le`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_dist_le`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_iterate_dist_le`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_norm_sq_le`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_iterate_norm_sq_le`, `Dynamics.euclideanSpace_norm_sq_sub`.
- `Dynamics.companionShift`, `Dynamics.companionShift_def`, `Dynamics.companionShift_apply`, `Dynamics.companionShift_apply_lt`, `Dynamics.companionShift_apply_last`, `Dynamics.companionShift_iterate_apply`, `Dynamics.companionShift_const_eq_iff`, `Dynamics.mapsTo_companionShift_iff`, `Dynamics.continuousAt_companionShift`, `Dynamics.tendsto_companionShift_iff`, `Dynamics.euclideanCompanionShift`, `Dynamics.euclideanCompanionShift_def`, `Dynamics.euclideanCompanionShift_apply`, `Dynamics.euclideanCompanionShift_iterate_apply`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_companionShift_of_abs_sub_le`, `Dynamics.tendsto_delayOrbit_of_abs_sub_le`.
- `Matrix.isSchurStable_finTwo_iff_jury`, `Dynamics.isSchurStable_planarJacobianMatrix_iff`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isPlanarAttractingFixedPt`, `Dynamics.not_isDiscreteGloballyAsymptoticallyStableIn_of_exists_ne_fixedPt`.
- `Dynamics.posLinearFractionalStep`, `Dynamics.posLinearFractionalStep_def`, `Dynamics.posLinearFractionalStep_apply`, `Dynamics.posLinearFractionalStep_pos`, `Dynamics.posLinearFractionalStep_mapsTo_Ioi`, `Dynamics.delayOrbit_posLinearFractionalStep_pos`, `Dynamics.bounded_of_mvPolynomial_div_prod_invariant`, `Dynamics.unbounded_invSq_witness`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_planarContr`.

**Literature-linked results**

- *theorem, close match* — Contraction-based global asymptotic stability for higher-order difference equations and invariant-function boundedness for rational difference equations. (28 declarations; Kulenović & Ladas 2001)
- *theorem, close match* — Planar 2×2 Schur–Jury trace-determinant criterion and local asymptotic stability of attracting planar fixed points. (4 declarations; Farebrother 1973)

**Sources**: [Kulenović & Ladas 2001](https://doi.org/10.1201/9781420035384), *Dynamics of Second Order Rational Difference Equations*; [Farebrother 1973](https://doi.org/10.1111/j.1467-9957.1973.tb00090.x), *Simplified Samuelson Conditions for Cubic and Quartic Equations*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Cubic Normal-Form Elimination and Quartic Remainder Estimates

`PaperLib.Dynamics.DifferenceEquation.CubicElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/CubicElimination.lean) · 6 public theorems · 3 definitions · 765 lines

This module formalizes the homogeneous quadratic and cubic complex polynomials `deg2Poly` and `deg3Poly`, the algebraic degree-4 normal-form remainder estimate `Dynamics.ns_cubic_normalForm_elim`, and the planar cubic Taylor expansion and quartic remainder matching lemma `Dynamics.planar_cubic_taylor_remainder` under standard Lean axioms.

**Main declarations**

- `Dynamics.deg2Poly`: homogeneous quadratic polynomial in `w` and `w̄` (with `Dynamics.deg2Poly_def` and `Dynamics.deg2Poly_zero`).
- `Dynamics.deg3Poly`: homogeneous cubic polynomial in `w` and `w̄` (with `Dynamics.deg3Poly_def` and `Dynamics.deg3Poly_zero`).
- `Dynamics.ns_cubic_normalForm_elim`: explicit cancellation of quadratic and non-resonant cubic terms by a near-identity polynomial conjugacy `Φ(w) = w + H₂₃(w)`, giving `O(‖w‖⁴)` remainder and `O(r³)` local Lipschitz bounds on `closedBall 0 r` (`0 ≤ r ≤ 1`).
- `Dynamics.planar_cubic_taylor_remainder`: matches the degree-2 and degree-3 Taylor polynomials of a `C^5` planar map at `(0, 0)` with `deg2Poly`/`deg3Poly` and proves `O(s³)` Lipschitz and `O(‖z‖⁴)` pointwise bounds on the fourth-order Taylor remainder.

**Literature-linked results**

- *theorem, exact match* — Resonant cubic normal-form elimination under nonresonance hypotheses (λ^k ≠ 1 for k = 1, 2, 3, 4) isolating the z|z|^2 resonant term with quartic remainder. (6 declarations; Kuznetsov 2004)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*


### Real Cubic Jury / Schur–Cohn Criterion and Real-Root Escape

`PaperLib.Dynamics.DifferenceEquation.CubicJuryCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/CubicJuryCriterion.lean) · 7 public theorems · 0 definitions · 455 lines

This module establishes the exact algebraic Jury (Schur–Cohn) stability criterion for monic real cubic polynomials $p(z) = z^3 + a_2 z^2 + a_1 z + a_0$ together with intermediate-value real-root escape outside $[-1, 1]$:

1. **Exact real cubic Jury criterion** (`Dynamics.cubic_roots_norm_lt_one_iff_jury`, `Dynamics.cubic_roots_norm_lt_one_of_jury`, `Dynamics.cubic_roots_norm_lt_one_iff_jury_abs`): all complex roots of $z^3 + a_2 z^2 + a_1 z + a_0$ lie strictly inside the open unit disk if and only if $1 + a_2 + a_1 + a_0 > 0$, $-1 + a_2 - a_1 + a_0 < 0$, $|a_0| < 1$, and $1 - a_0^2 + a_0 a_2 - a_1 > 0$ (equivalently $|a_0 a_2 - a_1| < 1 - a_0^2$).
2. **Real-root escape outside $[-1, 1]$** (`Dynamics.exists_real_root_lt_neg_one_of_cubic_eval_neg_one_pos`, `Dynamics.exists_real_root_gt_one_of_cubic_eval_one_neg`): if $p(-1) > 0$, then $p$ admits a real root $r < -1$; if $p(1) < 0$, then $p$ admits a real root $r > 1$.
3. **Domain-authentic witnesses**: `Dynamics.cubic_roots_norm_lt_one_halfX` and `Dynamics.exists_real_root_lt_neg_one_twoX`.

**Main declarations**

- `Dynamics.cubic_roots_norm_lt_one_iff_jury`
- `Dynamics.cubic_roots_norm_lt_one_of_jury`
- `Dynamics.cubic_roots_norm_lt_one_iff_jury_abs`
- `Dynamics.exists_real_root_lt_neg_one_of_cubic_eval_neg_one_pos`
- `Dynamics.exists_real_root_gt_one_of_cubic_eval_one_neg`
- `Dynamics.cubic_roots_norm_lt_one_halfX`
- `Dynamics.exists_real_root_lt_neg_one_twoX`

**Literature-linked results**

- *theorem, exact match* — Exact Jury–Samuelson necessary and sufficient inequalities for a monic real cubic polynomial to have all complex roots inside the open unit disk. (3 declarations; Farebrother 1973)
- *theorem, close match* — Real-root instability witnesses outside [-1, 1] when boundary Jury inequalities at ±1 fail, plus explicit stable and unstable cubic examples. (4 declarations; Farebrother 1990)

**Sources**: [Farebrother 1973](https://doi.org/10.1111/j.1467-9957.1973.tb00090.x), *Simplified Samuelson Conditions for Cubic and Quartic Equations*; [Farebrother 1990](https://doi.org/10.1111/j.1467-9957.1990.tb00431.x), *The Schur and Samuelson Conditions for a Cubic Equation*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*


### Iterated Delay Expansion Operators, Companion Iteration, and the $\ell^1$ Schur Criterion

`PaperLib.Dynamics.DifferenceEquation.DelayExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/DelayExpansion.lean) · 101 public theorems · 13 definitions · 1,187 lines

This module develops the forward-substitution delay expansion method for higher-order autonomous scalar difference equations $x_{n+1} = F_0(x_n, x_{n-1}, \dots, x_{n-k})$ in Lean under standard Lean axioms:

1. **State-space step map, iterated delay expansion, and padded delay operators**: `Dynamics.delayStepMap` realizes the $(k + 1)$-dimensional state-space vectorization $u \mapsto (F_0(u), u_0, \dots, u_{k-1})$, `Dynamics.delayExpand` defines the $m$-step forward-substitution operator $F_m$ recursively via $F_{m+1}(u) = F_m(F_0(u), u_0, \dots, u_{k-1})$ and identifies it with $F_0 \circ S_{F_0}^{[m]}$, and `Dynamics.delayExpandPadded` defines the $(k + 1 + m)$-lag operator $F_m^*$ acting on the shifted window $(x_{n-m}, \dots, x_{n-m-k})$.
2. **Scalar fixed-point preservation, first-argument monotonicity invariance, and solution embedding**: `Dynamics.IsScalarFixedPt` characterizes constant equilibria $F(x, \dots, x) = x$, `Dynamics.delayExpand_const_sub_eq_sum` establishes the telescoping identity along constant histories, `Dynamics.isScalarFixedPt_of_isScalarFixedPt_delayExpand_succ` and `Dynamics.isScalarFixedPt_delayExpand_succ_iff_of_monotone_first` prove that weak monotonicity in the leading argument rules out spurious equilibria on any linear order, and `Dynamics.delayExpand_solution_of_rec` / `Dynamics.delayExpandPadded_solution_of_rec` embed every solution of the $(k + 1)$-lag recurrence into all expanded recurrences.
3. **Linear delay expansion, companion matrices, and characteristic polynomial factorization**: `Dynamics.linearDelayOp`, `Dynamics.delayCompanion`, `Dynamics.delayExpandCoeffs`, `Dynamics.delayExpandCompanion`, `Dynamics.delayCharPoly`, and `Dynamics.delayAuxPoly` formalize linear delay expansion over general rings, proving `delayExpand (linearDelayOp a) m = linearDelayOp (delayExpandCoeffs a m)`, exact characteristic polynomials via Kostant companion reindexing, and `delayCharPoly a m = delayCharPoly a 0 * delayAuxPoly a m`.
4. **Polynomial $\ell^1$ norm, unit-disk root bounds, Schur equivalence, and $C^1$ chain-rule linearization**: the canonical `Polynomial.l1Norm` satisfies `(delayCharPoly a m).l1Norm = 1 + l1Norm (delayExpandCoeffs a m)`, triangle-inequality bounds yield open and closed unit-disk root inclusion, transpose companion iteration yields `(delayCompanion a).IsSchurStable ↔ ∃ m, l1Norm (delayExpandCoeffs a m) < 1` (`↔ ∃ m, (delayCharPoly a m).l1Norm < 2`), and `Dynamics.delayGrad_delayExpand_const` identifies the coordinate gradient of $F_m$ at a differentiable equilibrium with `delayExpandCoeffs`, implying local asymptotic stability of `delayStepMap F₀`.
5. **Concrete witnesses**: explicit `Fin 2 → ℝ` witnesses (`![5 / 4, -3 / 8]`, `![1, 0]`, and `u ↦ -u 0`) establishing non-vacuity when direct one-step $\ell^1$ contraction fails and sharpness of both `< 1` and leading-argument monotonicity.

**Main declarations**

- `Dynamics.delayStepMap`, `Dynamics.delayExpand`, `Dynamics.delayExpandPadded`, `Dynamics.delayExpand_eq_comp_iterate`, `Dynamics.delayExpand_add`.
- `Dynamics.IsScalarFixedPt`, `Dynamics.isScalarFixedPt_delayExpand_of_isScalarFixedPt`, `Dynamics.isScalarFixedPt_delayExpandPadded_iff`, `Dynamics.delayExpand_const_sub_eq_sum`, `Dynamics.isScalarFixedPt_of_isScalarFixedPt_delayExpand_succ`, `Dynamics.isScalarFixedPt_delayExpand_succ_iff_of_monotone_first`, `Dynamics.delayExpand_solution_of_rec`, `Dynamics.delayExpandPadded_solution_of_rec`.
- `Dynamics.linearDelayOp`, `Dynamics.delayCompanion`, `Dynamics.delayExpandCoeffs`, `Dynamics.delayExpandCompanion`, `Dynamics.delayCharPoly`, `Dynamics.delayAuxPoly`, `Dynamics.delayExpand_linearDelayOp`, `Dynamics.charpoly_delayCompanion`, `Dynamics.charpoly_delayExpandCompanion`, `Dynamics.delayCharPoly_eq_mul`.
- `Dynamics.l1Norm_delayCharPoly`, `Dynamics.hasRootsInUnitDisk_delayCharPoly_of_l1Norm_lt_one`, `Dynamics.hasRootsInClosedUnitDisk_delayCharPoly_of_l1Norm_le_one`, `Dynamics.isSchurStable_delayCompanion_iff_exists_l1Norm_lt_one`, `Dynamics.isSchurStable_delayCompanion_iff_exists_poly_l1Norm_lt_two`.
- `Dynamics.delayGrad`, `Dynamics.jacobianMatrix_delayStepMap`, `Dynamics.differentiableAt_delayExpand_const`, `Dynamics.delayGrad_delayExpand_const`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_delayStepMap_of_exists_l1Norm_lt_one`.
- `Dynamics.delayWitnessCoeffs`, `Dynamics.isSchurStable_delayCompanion_delayWitnessCoeffs`, `Dynamics.delayUnitRootCoeffs`, `Dynamics.not_isSchurStable_delayCompanion_delayUnitRootCoeffs`, `Dynamics.exists_spurious_scalarFixedPt_without_monotone`.

**Literature-linked results**

- *theorem, close match* — Polynomial factorization of expanded delay companion matrices and equivalence between Schur stability and existence of an expansion depth with ℓ^1 coefficient sum &lt; 1. (49 declarations; Levin & May 1976)
- *theorem, close match* — Preservation of scalar equilibria under monotone iterated delay expansion, chain-rule gradient identities, and local asymptotic stability via expanded ℓ^1 contraction. (52 declarations; Kocic & Ladas 1993)

**Sources**: [Levin & May 1976](https://doi.org/10.1016/0040-5809(76)90043-5), *A note on difference-delay equations*; [Kocic & Ladas 1993](https://doi.org/10.1007/978-94-017-1703-8), *Global Behavior of Nonlinear Difference Equations of Higher Order with Applications*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Companion Linearization and Spectral Stability of Multi-Delay Difference Equations

`PaperLib.Dynamics.DifferenceEquation.DelayLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/DelayLinearization.lean) · 48 public theorems · 13 definitions · 923 lines

This module develops finite-dimensional state-space embeddings, companion block matrices, $\mathcal{Z}$-transform spectral determinant equivalences, and nonlinear Schur linearization for autonomous vector-valued multi-delay difference equations $q(t + 1) = F(q(t), q(t - 1), \dots, q(t - m))$ on $\mathbb{R}^{\kappa}$:

1. **Multi-delay phase space and canonical orbits**: `Dynamics.delayWindow`, `Dynamics.constDelayState`, `Dynamics.delayStateStep`, `Dynamics.IsMultiDelaySolution`, `Dynamics.delayHistoryWindow`, `Dynamics.delayHistoryOrbit`, their two-way orbit correspondence (`Dynamics.iterate_delayStateStep_delayHistoryWindow`, `Dynamics.isMultiDelaySolution_delayHistoryOrbit`), and the zero-delay topological conjugacy `Dynamics.delayZeroEquiv` (`Dynamics.isDiscreteLocallyAsymptoticallyStable_delayZero_iff`).
2. **Delay companion matrix and $\mathcal{Z}$-transform spectrum**: `Matrix.delayCompanionMatrix` and `Matrix.zTransformPencil`, proving that for any $\lambda \ne 0$, $\lambda \in \sigma_{\mathbb{C}}(\mathrm{delayCompanionMatrix}(M))$ iff $\det(\sum_{k=0}^m \lambda^{-k} M_k - \lambda I) = 0$ (`Matrix.mem_spectrum_delayCompanionMatrix_iff_of_ne_zero`), together with `Matrix.zero_mem_spectrum_delayCompanionMatrix_iff` and the Schur stability equivalence `Matrix.isSchurStable_delayCompanionMatrix_iff`.
3. **Nonlinear Fr\'echet linearization bridge**: `Dynamics.hasFDerivAt_delayStateStep` and `Dynamics.isDiscreteLocallyAsymptoticallyStable_delayStateStep_of_zTransform`, upgrading $\mathcal{Z}$-transform root exclusion on $\{\lambda \in \mathbb{C} : 1 \le \|\lambda\|\}$ to local asymptotic stability in the $(m + 1)$-step history phase space.
4. **Two-step scalar delay witnesses**: contractive and expansive `Fin 2 × Unit` witnesses demonstrating both Schur stability and spectral instability (`Dynamics.isDiscreteLocallyAsymptoticallyStable_twoStepContract`, `Dynamics.not_isSchurStable_twoStepExpand`).

**Main declarations**

- `Dynamics.delayWindow`, `Dynamics.delayWindowCLM`, `Dynamics.constDelayState`, `Dynamics.delayStateStep`, `Dynamics.IsMultiDelaySolution`, `Dynamics.delayHistoryWindow`, `Dynamics.delayHistoryOrbit`, `Dynamics.iterate_delayStateStep_delayHistoryWindow`, `Dynamics.delayHistoryWindow_delayHistoryOrbit`, `Dynamics.isMultiDelaySolution_delayHistoryOrbit`, `Dynamics.delayZeroEquiv`, `Dynamics.isDiscreteLyapunovStable_delayZero_iff`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_delayZero_iff`.
- `Matrix.delayCompanionMatrix`, `Matrix.zTransformPencil`, `Matrix.mem_spectrum_delayCompanionMatrix_iff_of_ne_zero`, `Matrix.zero_mem_spectrum_delayCompanionMatrix_iff`, `Matrix.isSchurStable_delayCompanionMatrix_iff`.
- `Dynamics.hasFDerivAt_delayStateStep`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_delayStateStep_of_zTransform`.
- `Dynamics.twoStepDelayFun`, `Dynamics.twoStepLagMatrices`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_twoStepContract`, `Dynamics.not_isSchurStable_twoStepExpand`.

**Literature-linked results**

- *theorem, close match* — Spectral equivalence between the block delay companion matrix and the z-transform matrix pencil, yielding nonlinear local asymptotic stability when det(z^m I - ∑ z^{m-l} A_l) ≠ 0 on {|z| ≥ 1}. (18 declarations; Levin & May 1976)
- *theorem, close match* — State-space augmentation equivalence, zero-equilibrium translation conjugacy, and Fréchet linearization of vector higher-order difference systems. (30 declarations; Agarwal 2000)

**Sources**: [Levin & May 1976](https://doi.org/10.1016/0040-5809(76)90043-5), *A note on difference-delay equations*; [Agarwal 2000](https://doi.org/10.1201/9781420027020), *Difference Equations and Inequalities*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Direct Discrete Lyapunov Stability and Discrete Barbashin–Krasovskii Theorems

`PaperLib.Dynamics.DifferenceEquation.DiscreteLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/DiscreteLyapunov.lean) · 22 public theorems · 0 definitions · 769 lines

This module establishes direct Lyapunov stability and global asymptotic stability criteria for autonomous discrete-time dynamical systems $x_{n+1} = T(x_n)$ on topological and proper pseudometric spaces, following the classical direct-method and Barbashin–Krasovskii invariance principles of Elaydi (*An Introduction to Difference Equations*, 2005) and Stuart & Humphries (*Dynamical Systems and Numerical Analysis*, 1998):

1. **Direct discrete Lyapunov stability** (`DiscreteLyapunovStability`):
- `Dynamics.isDiscreteLyapunovStableIn_of_isCompact_sublevel_within`, `Dynamics.isDiscreteLyapunovStableIn_of_isCompact_sublevel`, `Dynamics.isDiscreteLyapunovStableIn_of_isCompact_sublevel_of_mem`, and `Dynamics.isDiscreteLyapunovStable_of_isCompact_sublevel`: a positive-definite Lyapunov function `V` nonincreasing along `T` on an invariant set `s` with a compact positive sublevel set `{x ∈ s | V x ≤ c₀}` certifies `Dynamics.IsDiscreteLyapunovStableIn T s xstar` on any topological space.
- `Dynamics.isCompact_sublevel_of_tendsto_norm_cobounded`, `Dynamics.isCompact_sublevel_of_tendsto_cobounded`, `Dynamics.isDiscreteLyapunovStableIn_of_tendsto_cobounded`, `Dynamics.isDiscreteLyapunovStableIn_of_tendsto_atTop`, `Dynamics.isDiscreteLyapunovStable_of_tendsto_cobounded`, and `Dynamics.isDiscreteLyapunovStable_of_tendsto_atTop`: on a proper pseudometric space, radial unboundedness along `Bornology.cobounded X` yields compact sublevels on closed invariant sets `s`, hence Lyapunov stability.
2. **Discrete Barbashin–Krasovskii global asymptotic stability — continuous-map form** (`DiscreteBarbashinContinuous`):
- `Dynamics.tendsto_iterate_of_continuous_lyapunov`: on any topological space, if `T` and `V` are continuous on `s`, `T xstar = xstar`, `V (T x) < V x` on `s \ {xstar}`, and `{x ∈ s | V x ≤ V x₀}` is compact, then `T^[n] x₀ → xstar` as `n → ∞`.
- `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_continuous_lyapunov_cobounded`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_continuous_lyapunov`, and `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_univ_of_continuous_lyapunov`: global asymptotic stability on proper pseudometric spaces under radial unboundedness.
3. **Discrete Barbashin–Krasovskii global asymptotic stability — compact-dissipation form** (`DiscreteBarbashinDissipation`):
- `Dynamics.tendsto_iterate_of_discrete_dissipation`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_dissipation_cobounded`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_dissipation`, and `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_univ_of_dissipation`: replacing continuity of `T` by a continuous positive-definite dissipation lower bound `V (T x) - V x ≤ -W x` yields orbit convergence and global asymptotic stability without any continuity assumption on `T`.
4. **Non-vacuity and sharpness witnesses** (`DiscreteLyapunovWitnesses`):
- `Dynamics.isDiscreteGloballyAsymptoticallyStable_cubicContraction`: global asymptotic stability at `0` for the non-hyperbolic rational contraction `x ↦ x / (1 + x ^ 2)`.
- `Dynamics.isDiscreteGloballyAsymptoticallyStable_discontinuousContraction`: global asymptotic stability for a discontinuous piecewise contraction via the dissipation theorem.
- `Dynamics.strictLyapunov_not_convergent_of_discontinuous`: sharpness counterexample with strict decrease `V (T x) < V x` for all `x ≠ 0` where discontinuity and vanishing dissipation gap allow `T^[n] 2 → 1 ≠ 0`.
- `Dynamics.strictLyapunov_not_convergent_of_not_cobounded`: sharpness counterexample showing that omitting radial unboundedness / compact sublevels allows `T^[n] 1 = n + 1`.

**Main declarations**

- `Dynamics.isDiscreteLyapunovStableIn_of_isCompact_sublevel_within`, `Dynamics.isDiscreteLyapunovStableIn_of_isCompact_sublevel`, `Dynamics.isDiscreteLyapunovStableIn_of_isCompact_sublevel_of_mem`, `Dynamics.isDiscreteLyapunovStable_of_isCompact_sublevel`.
- `Dynamics.isCompact_sublevel_of_tendsto_norm_cobounded`, `Dynamics.isCompact_sublevel_of_tendsto_cobounded`, `Dynamics.isDiscreteLyapunovStableIn_of_tendsto_cobounded`, `Dynamics.isDiscreteLyapunovStableIn_of_tendsto_atTop`, `Dynamics.isDiscreteLyapunovStable_of_tendsto_cobounded`, `Dynamics.isDiscreteLyapunovStable_of_tendsto_atTop`.
- `Dynamics.tendsto_iterate_of_continuous_lyapunov`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_continuous_lyapunov_cobounded`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_continuous_lyapunov`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_univ_of_continuous_lyapunov`.
- `Dynamics.tendsto_iterate_of_discrete_dissipation`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_dissipation_cobounded`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_of_dissipation`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_univ_of_dissipation`.
- `Dynamics.isDiscreteGloballyAsymptoticallyStable_cubicContraction`, `Dynamics.isDiscreteGloballyAsymptoticallyStable_discontinuousContraction`, `Dynamics.strictLyapunov_not_convergent_of_discontinuous`, `Dynamics.strictLyapunov_not_convergent_of_not_cobounded`.

**Literature-linked results**

- *theorem, close match* — Discrete Lyapunov stability on compact sublevel sets and global asymptotic stability under strict continuous Lyapunov decrease or coercive norm dissipation. (18 declarations; Hurt 1967)
- *theorem, close match* — Cubic/discontinuous global attraction witnesses and counterexamples showing failure of convergence when continuity or radial unboundedness is omitted. (4 declarations; Agarwal 2000)

**Sources**: [Hurt 1967](https://doi.org/10.1137/0704053), *Some Stability Theorems for Ordinary Difference Equations*; [Agarwal 2000](https://doi.org/10.1201/9781420027020), *Difference Equations and Inequalities*; [LaSalle 1976](https://doi.org/10.1137/1.9781611970432), *The Stability of Dynamical Systems*


### Contracting Graph Transform Construction of Attracting Invariant Circles

`PaperLib.Dynamics.DifferenceEquation.GraphTransformCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/GraphTransformCircle.lean) · 1 public theorems · 0 definitions · 290 lines

This module implements the invariant-curve persistence and local attraction step of the supercritical Neimark–Sacker bifurcation via the Hadamard–Sacker contracting graph transform on `2π`-periodic Lipschitz radial graphs over `ℝ`, under standard Lean axioms.

**Main declarations**

- `Dynamics.ns_supercritical_circle_of_normalForm`: given a planar map `T w = lam * w + d₁ * ‖w‖ ^ 2 * w + E w` on `Metric.closedBall 0 R₀` with `‖lam‖ = 1 + ε`, `-α_max ≤ (lam⁻¹ * d₁).re ≤ -α_min < 0`, `‖lam⁻¹ * d₁‖ ≤ D₁`, and quadratic/quartic remainder bounds on `E`, for sufficiently small `ε > 0` there exists a forward-invariant, locally attracting closed curve `Γ ⊆ Metric.closedBall 0 (c_out * √ε) \ Metric.ball 0 (c_in * √ε)` homeomorphic to `Metric.sphere (0 : ℂ) 1`.

**Literature-linked results**

- *theorem, close match* — Existence of a continuous invariant closed curve homeomorphic to S^1 for supercritical planar normal-form maps via the polar graph transform. (1 declaration; Iooss 1979)

**Sources**: [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Hirsch, Pugh & Shub 1977](https://doi.org/10.1007/bfb0092042), *Invariant Manifolds*


### Discrete-Time Heteroclinic Cycles, Networks, and Fragmentary Asymptotic Stability

`PaperLib.Dynamics.DifferenceEquation.Heteroclinic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/Heteroclinic.lean) · 28 public theorems · 8 definitions · 1,437 lines

This module develops discrete-time heteroclinic dynamics and Podvigina's transition-matrix criterion for fragmentary asymptotic stability (FAS):

1. **Bi-infinite orbits and heteroclinic connections**: `Dynamics.IsBiInfiniteOrbit`, `Dynamics.IsHeteroclinicConnection`, shift invariance, and preservation under continuous semiconjugacies (`Dynamics.IsHeteroclinicConnection.of_continuous_semiconj`).
2. **Heteroclinic cycles and networks**: `Dynamics.HeteroclinicCycle` with forward invariance of `Dynamics.HeteroclinicCycle.carrierSet`, and `Dynamics.IsHeteroclinicNetwork` with cycle extraction (`Dynamics.IsHeteroclinicNetwork.exists_heteroclinicCycle`).
3. **Local basins and fragmentary asymptotic stability**: `Dynamics.localBasin` and `Dynamics.IsFragmentarilyAsymptoticallyStable` measuring positive Lebesgue measure of trajectories remaining within distance `δ` and converging to an invariant set `H ⊆ ℝ^N`.
4. **Podvigina's transition-matrix FAS criterion**: `Dynamics.HasLogPoincareTransition` models logarithmic return maps near a heteroclinic cycle or network with transition matrix `M`, and `Dynamics.isFragmentarilyAsymptoticallyStable_of_hasLogPoincareTransition` establishes FAS whenever `M` has a simple dominant real eigenvalue `lamMax > 1` with a strictly positive eigenvector `v_max`.
5. **Nontrivial `Fin 2 → ℝ` witnesses**: explicit positive and negative witnesses demonstrating non-vacuity and sharpness on `Fin 2 → ℝ`.

**Main declarations**

- `Dynamics.IsBiInfiniteOrbit`, `Dynamics.isBiInfiniteOrbit_def`, `Dynamics.isBiInfiniteOrbit_iff`, `Dynamics.IsBiInfiniteOrbit.apply`, `Dynamics.IsBiInfiniteOrbit.iterate_add`, `Dynamics.IsBiInfiniteOrbit.shift`.
- `Dynamics.IsHeteroclinicConnection`, `Dynamics.isHeteroclinicConnection_def`, `Dynamics.isHeteroclinicConnection_iff`, `Dynamics.IsHeteroclinicConnection.of_continuous_semiconj`.
- `Dynamics.HeteroclinicCycle`, `Dynamics.HeteroclinicCycle.isHeteroclinicConnection`, `Dynamics.HeteroclinicCycle.carrierSet`, `Dynamics.HeteroclinicCycle.carrierSet_def`, `Dynamics.HeteroclinicCycle.mapsTo_carrierSet`.
- `Dynamics.IsHeteroclinicNetwork`, `Dynamics.isHeteroclinicNetwork_def`, `Dynamics.isHeteroclinicNetwork_iff`, `Dynamics.IsHeteroclinicNetwork.exists_heteroclinicCycle`.
- `Dynamics.localBasin`, `Dynamics.localBasin_def`, `Dynamics.mem_localBasin_iff`, `Dynamics.localBasin_mono`, `Dynamics.localBasin_eq_empty_of_nonpos`, `Dynamics.IsFragmentarilyAsymptoticallyStable`, `Dynamics.isFragmentarilyAsymptoticallyStable_def`, `Dynamics.isFragmentarilyAsymptoticallyStable_iff`, `Dynamics.IsFragmentarilyAsymptoticallyStable.mapsTo`, `Dynamics.IsFragmentarilyAsymptoticallyStable.volume_localBasin_pos`.
- `Dynamics.HasLogPoincareTransition`, `Dynamics.hasLogPoincareTransition_def`, `Dynamics.isFragmentarilyAsymptoticallyStable_of_hasLogPoincareTransition`, `Dynamics.isFragmentarilyAsymptoticallyStable_finTwo_quadratic_half`, `Dynamics.exists_isFragmentarilyAsymptoticallyStable_finTwo`, `Dynamics.not_isFragmentarilyAsymptoticallyStable_two_smul_finTwo`, `Dynamics.exists_not_isFragmentarilyAsymptoticallyStable_finTwo`.

**Literature-linked results**

- *theorem, close match* — Positive Lebesgue measure of local basins and sufficient logarithmic Poincaré transition criterion for fragmentary asymptotic stability, with planar stable and unstable witnesses. (14 declarations; Podvigina 2012)
- *theorem, close match* — Invariance, shift, and topological conjugacy properties of bi-infinite orbits, heteroclinic cycles, and heteroclinic networks. (14 declarations; Krupa & Melbourne 1995)

**Sources**: [Podvigina 2012](https://doi.org/10.1088/0951-7715/25/6/1887), *Stability and bifurcations of heteroclinic cycles of type Z*; [Krupa & Melbourne 1995](https://doi.org/10.1017/s0143385700008270), *Asymptotic stability of heteroclinic cycles in systems with symmetry*; [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*


### Linear Canonicalizer for Planar Discrete-Time Bifurcations

`PaperLib.Dynamics.DifferenceEquation.LinearCanonicalizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/LinearCanonicalizer.lean) · 6 public theorems · 1 definitions · 389 lines

This module constructs the planar shear-and-scaling linear canonicalizer `linCanonP` and establishes quantitative smoothness, conjugacy, and eigenvalue modulus bounds for a `C^5` planar discrete-time family undergoing a transversal unit-circle crossing at `μ = 0` under standard Lean axioms.

**Main declarations**

- `Dynamics.linCanonP`: planar shear-and-scaling continuous linear map `(p₁, p₂) ↦ (p₁ + k₁ p₂, k₂ p₂)` (with `Dynamics.linCanonP_def`, `Dynamics.linCanonP_apply`, and operator-norm estimate `Dynamics.norm_linCanonP_sub_id`).
- `Dynamics.linCanon_conj_rotation`: explicit conjugacy of a planar linear map with complex eigenvalues `α ± i β` to the standard rotation-scaling normal form.
- `Dynamics.real_mvt_bound_ball`: mean-value Lipschitz bound at `0` on `closedBall 0 r`.
- `Dynamics.linear_canonicalizer_family`: parameter-dependent linear canonicalizer `P(μ)`, inverse `P_inv(μ)`, complex multiplier `λ(μ)`, and transversal crossing bounds.

**Literature-linked results**

- *theorem, close match* — Similarity conjugation to planar rotation-scaling form, operator-norm proximity to the identity, and parameter-dependent C^4 canonicalizer family near a Neimark–Sacker bifurcation. (6 declarations; Kuznetsov 2004)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*


### Nonlinear Discrete-Time Lyapunov First Instability

`PaperLib.Dynamics.DifferenceEquation.LinearInstability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/LinearInstability.lean) · 18 public theorems · 2 definitions · 1,248 lines

This module proves the general finite-dimensional **Discrete-Time Lyapunov First Instability Theorem** under standard Lean axioms, without requiring spectral hyperbolicity (allowing neutral eigenvalues on the unit circle `‖z‖ = 1` alongside unstable eigenvalues `1 < ‖z₀‖`):

1. **Modulus-circle coprime polynomial factorization**:
- `Irreducible.norm_eq_of_aeval_eq_zero`: all complex roots of an irreducible real polynomial have equal modulus.
- `Polynomial.exists_coprime_mul_eq_of_norm_ne`: any real polynomial `p : ℝ[X]` without complex roots of modulus `ρ` splits into coprime factors `p = p₁ * p₂` whose complex roots satisfy `‖z‖ < ρ` and `ρ < ‖z‖`, respectively.
2. **Planar `2 × 2` Jury violation root criterion**:
- `Matrix.exists_norm_gt_one_fin_two_iff` and `Matrix.exists_norm_gt_one_of_fin_two_of_violation`: characterizing the existence of a complex characteristic root `z` with `1 < ‖z‖` for `M : Matrix (Fin 2) (Fin 2) ℝ` by `1 - M.trace + M.det < 0 ∨ 1 + M.trace + M.det < 0 ∨ 1 < |M.det|`.
3. **Discrete-Time Lyapunov First Instability (`Dynamics`)**:
- Choosing an unpopulated modulus circle `ρ ∈ (1, ‖z₀‖)` for `L.toLinearMap.charpoly`, Bézout + Cayley–Hamilton primary decomposition splits `E = E₁ ⊕ E₂` into complementary `L`-invariant subspaces on which `ρ⁻¹ • L` acts by a Schur-stable block `N₁` and an invertible block `N₂` with `(N₂⁻¹).IsSchurStable` and `0 < dim E₂`.
- Using Stein series `P₁ = steinSeries N₁ 1` and `P₂ = steinSeries (N₂⁻¹) 1`, the Chetaev quadratic cone functional `W(u, w) = w ⬝ᵥ P₂ *ᵥ w - u ⬝ᵥ P₁ *ᵥ u` satisfies `((1 + ρ ^ 2) / 2) * W y ≤ W (g y)` whenever `0 ≤ W y` in a small ball around `0`, refuting `Dynamics.IsDiscreteLyapunovStable` and `Dynamics.IsDiscreteLocallyAsymptoticallyStable` on arbitrary `[FiniteDimensional ℝ E]` spaces, on `ι → ℝ` with Jacobian matrices, and under planar Jury–Schur–Cohn trace-determinant violations.
4. **Non-hyperbolic nonlinear instability and unit-circle sharpness witnesses (`Fin 2 → ℝ`)**:
- `fun x : Fin 2 → ℝ ↦ ![2 * x 0 + x 1 ^ 2, x 1]` at `0` has eigenvalues `2` and `1` (hence is discrete-time nonhyperbolic on the unit circle), yet is Lyapunov unstable.
- `fun x : Fin 2 → ℝ ↦ ![-x 1, x 0]` at `0` has eigenvalues `±i` on the unit circle, is discrete-time Lyapunov stable, and is not locally asymptotically stable.

**Main declarations**

- `Irreducible.norm_eq_of_aeval_eq_zero`, `Polynomial.exists_coprime_mul_eq_of_norm_ne`.
- `Matrix.exists_norm_gt_one_fin_two_iff`, `Matrix.exists_norm_gt_one_of_fin_two_of_violation`.
- `Dynamics.not_isDiscreteLyapunovStable_of_hasFDerivAt_exists_norm_gt_one`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_of_hasFDerivAt_exists_norm_gt_one`, `Dynamics.not_isDiscreteLyapunovStable_of_hasFDerivAt_of_exists_norm_gt_one`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_of_hasFDerivAt_of_exists_norm_gt_one`, `Dynamics.not_isDiscreteLyapunovStable_of_hasFDerivAt_matrix_exists_norm_gt_one`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_of_hasFDerivAt_matrix_exists_norm_gt_one`, `Dynamics.not_isDiscreteLyapunovStable_fin_two_of_hasFDerivAt_of_violation`, `Dynamics.not_isDiscreteLyapunovStable_fin_two_of_hasFDerivAt_violation`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_fin_two_of_hasFDerivAt_violation`.
- `Dynamics.isDiscreteNonhyperbolicPt_nonhyperbolicQuadratic_finTwo`, `Dynamics.not_isDiscreteLyapunovStable_nonhyperbolicQuadratic_finTwo`, `Dynamics.isDiscreteNonhyperbolicPt_quarterTurn_finTwo`, `Dynamics.isDiscreteLyapunovStable_quarterTurn_finTwo`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_quarterTurn_finTwo`.

**Literature-linked results**

- *theorem, close match* — Converse 2×2 Jury criterion proving existence of an eigenvalue strictly outside the closed unit disk whenever a strict planar Jury inequality is reversed. (7 declarations; Farebrother 1973)
- *theorem, close match* — Nonlinear Lyapunov instability at fixed points whose Fréchet derivative has an eigenvalue of modulus > 1 via primary invariant-subspace splitting, plus nonhyperbolic planar witnesses. (11 declarations; Hurt 1967)

**Sources**: [Farebrother 1973](https://doi.org/10.1111/j.1467-9957.1973.tb00090.x), *Simplified Samuelson Conditions for Cubic and Quartic Equations*; [Hurt 1967](https://doi.org/10.1137/0704053), *Some Stability Theorems for Ordinary Difference Equations*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### State-Space Companion Linearization and Delay Equilibrium Stability

`PaperLib.Dynamics.DifferenceEquation.Linearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/Linearization.lean) · 26 public theorems · 4 definitions · 468 lines

This module lifts autonomous $(m+1)$-step higher-order (delay) difference equations $y_{n+m+1} = F(y_n, \dots, y_{n+m})$ to their first-order state-space shift maps $\Phi_F : X^{m+1} \to X^{m+1}$ sending $(u_0, \dots, u_m) \mapsto (u_1, \dots, u_m, F(u_0, \dots, u_m))$, computes the characteristic polynomial of row Frobenius companion matrices over arbitrary commutative rings, establishes orbit and periodicity correspondences between scalar delay trajectories and $\Phi_F$, and proves a characteristic-root criterion for discrete-time local asymptotic stability of delay equilibria.

**Main declarations**

- `Matrix.rowCompanion`, `Matrix.charpoly_rowCompanion`: `(m + 1) × (m + 1)` row Frobenius companion matrix and its characteristic polynomial over any `CommRing R`.
- `Dynamics.delayStep`, `Dynamics.IsDelaySolution.iterate_delayStep`, `Dynamics.iterate_delayStep_eq_delayOrbit`, `Dynamics.isFixedPt_delayStep_iff`, `Dynamics.isFixedPt_delayStep_const_iff`, `Dynamics.IsDelaySolution.isPeriodicPt_delayStep_iff`, `Dynamics.IsDelaySolution.minimalPeriod_delayStep_dvd_iff`, `Dynamics.IsDelaySolution.minimalPeriod_delayStep_eq_iff`.
- `Dynamics.delayStepLinear`, `HasFDerivAt.delayStep`, `Dynamics.toMatrix'_delayStepLinear`, `Dynamics.charpoly_toMatrix'_delayStepLinear`.
- `Dynamics.isDiscreteLocallyAsymptoticallyStable_delayStep_of_charpoly_roots_lt_one`.

**Literature-linked results**

- *theorem, close match* — Characteristic polynomial of the row companion matrix and linearized local asymptotic stability when all characteristic roots lie strictly inside the unit disk. (17 declarations; Levin & May 1976)
- *theorem, close match* — Bijective correspondence between scalar delay orbits, fixed points, and minimal periods and those of the first-order companion shift map. (18 declarations; Kocic & Ladas 1993)

**Sources**: [Levin & May 1976](https://doi.org/10.1016/0040-5809(76)90043-5), *A note on difference-delay equations*; [Kocic & Ladas 1993](https://doi.org/10.1007/978-94-017-1703-8), *Global Behavior of Nonlinear Difference Equations of Higher Order with Applications*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Nonlinear Linearized Instability and Reducible Nonnegative Cone Repulsion

`PaperLib.Dynamics.DifferenceEquation.LinearizedInstability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/LinearizedInstability.lean) · 21 public theorems · 2 definitions · 888 lines

This module complements `PaperLib.Dynamics.DifferenceEquation.Stability` with discrete-time Lyapunov instability criteria for autonomous difference equations $x_{n+1} = f(x_n)$ at fixed points whose linearization admits a supercritical mode, formalized under standard Lean axioms:

1. **Reducible nonnegative cone instability**: if an entrywise nonnegative matrix $A$ admits a nonzero entrywise nonnegative left eigenvector $A^{\mathsf{T}} u = r u$ or right eigenvector $A v = r v$ with $r > 0$, and $\theta (A x)_i \le f(x)_i$ near $0$ on the nonnegative orthant for some $\theta > r^{-1}$, then $0$ is not Lyapunov stable relative to $\{x \mid \forall i, 0 \le x_i\}$ (`Dynamics.not_isDiscreteLyapunovStableIn_nonneg_of_left_mul_ge`, `Dynamics.not_isDiscreteLyapunovStableIn_nonneg_of_mulVec_ge`, and projection-matrix corollaries `Dynamics.not_isDiscreteLyapunovStableIn_mulVec_of_continuousAt_left_eig` and `Dynamics.not_isDiscreteLyapunovStableIn_mulVec_of_continuousAt_nonneg_eig`).
2. **Invariant-cone Fr\'echet linearized instability**: on real seminormed spaces, if $f(x^*) = x^*$ has Fr\'echet derivative $L$ with continuous linear maps $\pi_u, \pi_s$ obeying $\|y\| \le C \max(\|\pi_u y\|, \|\pi_s y\|)$, $\gamma \|\pi_u y\| \le \|\pi_u(L y)\|$, and $\|\pi_s(L y)\| \le \beta \|\pi_s y\|$ ($0 \le \beta < \gamma$, $1 < \gamma$), then every cone perturbation $x^* + c v \in s$ forces $\neg \mathrm{IsDiscreteLyapunovStableIn}(f, s, x^*)$ (`Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_cone_splitting` and `Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_splitting`).
3. **Dominant real eigenpair and symmetric $\{\pm \mu\}$ criteria**: Ostrowski multi-step norms on deflated complements yield instability for dominant real semisimple eigenpairs (`Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_dominant_eigenpair`) and symmetric supercritical pairs $\{\mu, -\mu\}$ with $\mu > 1$ (`Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_symm_eigenpair` and `Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_symm_pair_ker_zero`).
4. **Witnesses**: reducible, nonlinear saddle, nonlinear bipartite, and unit-circle sharpness witnesses on `Fin 2 → ℝ` and `Fin 3 → ℝ`.

**Main declarations**

- `Dynamics.not_isDiscreteLyapunovStableIn_nonneg_of_left_mul_ge`, `Dynamics.not_isDiscreteLyapunovStableIn_nonneg_of_mulVec_ge`, `Dynamics.not_isDiscreteLyapunovStableIn_mulVec_of_continuousAt_left_eig`, `Dynamics.not_isDiscreteLyapunovStableIn_mulVec_of_continuousAt_nonneg_eig`.
- `Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_cone_splitting`, `Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_splitting`.
- `Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_dominant_eigenpair`, `Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_symm_eigenpair`, `Dynamics.not_isDiscreteLyapunovStableIn_of_hasFDerivAt_symm_pair_ker_zero`.
- `Dynamics.not_isDiscreteLyapunovStableIn_upperTriangular_finTwo`, `Dynamics.not_isDiscreteLyapunovStable_nonlinearSaddle_finTwo`, `Dynamics.not_isDiscreteLyapunovStableIn_nonlinearBipartite_finThree`, `Dynamics.isDiscreteLyapunovStable_quarterTurn_finTwo`.

**Literature-linked results**

- *theorem, close match* — Positive-cone and nonnegative-orthant Lyapunov instability for structured discrete population maps when a nonnegative left eigenvector has eigenvalue > 1. (9 declarations; Li & Schneider 2002)
- *theorem, close match* — Invariant-cone and spectral-splitting linearized instability theorems for discrete-time maps with a dominant unstable eigenpair. (12 declarations; Agarwal 2000)

**Sources**: [Li & Schneider 2002](https://doi.org/10.1007/s002850100132), *Applications of Perron-Frobenius theory to population dynamics*; [Agarwal 2000](https://doi.org/10.1201/9781420027020), *Difference Equations and Inequalities*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Mixed-Monotone Delay Difference Equations and Pseudo-Fixed-Point Squeezing

`PaperLib.Dynamics.DifferenceEquation.MixedMonotoneDelay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/MixedMonotoneDelay.lean) · 97 public theorems · 10 definitions · 1,300 lines

This module develops autonomous higher-order (delay) difference equations under both chronological and lag-ordered indexing conventions, generalized-quadrant ($\tau$-monotone) scalar delay operators, coupled extremal vertex squeezing steps, pseudo-fixed points, and global attractivity:

1. **Lag-ordered delay recurrences and reversal duality**: `Dynamics.IsLagDelaySolution`, `Dynamics.lagRevOp`, and `Dynamics.lagDelayOrbit` for $k$-lag equations $x_{n+k} = F(x_{n+k-1}, \dots, x_n)$ indexed from most recent state (`0`) to oldest lag (`k - 1`), with involutive `Fin.rev` equivalence to `Dynamics.IsDelaySolution` and `Dynamics.delayOrbit`.
2. **$\tau$-order extremal vertices, mixed monotonicity, and pseudo-fixed points**: lower and upper orientation vertices `Dynamics.tauLowerVertex` ($P_\tau(a, b)$) and `Dynamics.tauUpperVertex` ($P_\tau^t(a, b)$), identification of $[P_\tau(a, b), P_\tau^t(a, b)]_\tau$ with $[a, b]^m$, scalar mixed monotonicity `Dynamics.IsTauMonotoneOn`, the competitive planar map `Dynamics.tauPairStep`, and `Dynamics.IsPseudoFixedPtOn` / `Dynamics.HasNoPseudoFixedPtsOn`.
3. **Single-box squeezing and global attractivity**: monotone-antitone convergence of `Dynamics.tauPairStep` iterates on invariant boxes $[a_0, b_0] \subseteq I$, blockwise delay sandwiching, forward invariance, and global convergence of both `Dynamics.IsDelaySolution` / `Dynamics.delayOrbit` and `Dynamics.IsLagDelaySolution` / `Dynamics.lagDelayOrbit` on order-connected intervals $I \subseteq \mathbb{R}$ when $F$ has no pseudo-fixed points in $I$.
4. **Examples and sharpness**: a mixed-monotone two-step rational delay operator `Dynamics.mixedDelayStep` on $[0, \infty)$ whose orbits converge to $1$, and a period-$2$ counterexample on $(0, 2)$ via `Dynamics.flipDelayStep` showing necessity of `Dynamics.HasNoPseudoFixedPtsOn`.

**Main declarations**

- `Dynamics.IsLagDelaySolution`, `Dynamics.lagRevOp`, `Dynamics.lagDelayOrbit`, `Dynamics.isLagDelaySolution_iff_isDelaySolution_lagRevOp`: lag-ordered delay recurrences, canonical orbits, and `Fin.rev` duality with `Dynamics.IsDelaySolution`.
- `Dynamics.tauLowerVertex`, `Dynamics.tauUpperVertex`, `Dynamics.orthantLE_tauLowerVertex_iff`, `Dynamics.orthantInterval_tauLowerVertex_eq_pi`: $\tau$-extremal vertices and box equivalence.
- `Dynamics.IsTauMonotoneOn`, `Dynamics.isTauMonotoneOn_of_coord`, `Dynamics.isTauMonotoneOn_iff_coord`, `Dynamics.isTauMonotoneOn_lagRevOp_iff`: $\tau$-monotonicity and coordinatewise criteria.
- `Dynamics.tauPairStep`, `Dynamics.IsPseudoFixedPtOn`, `Dynamics.HasNoPseudoFixedPtsOn`, `Dynamics.hasNoPseudoFixedPtsOn_iff_le`, `Dynamics.hasNoPseudoFixedPtsOn_const_false_iff_no_twoCycle`: planar vertex iteration and pseudo-fixed-point characterizations.
- `Dynamics.tauPairStep_iterate_bounds`, `Dynamics.exists_tendsto_tauPairStep_of_le`, `Dynamics.tendsto_tauPairStep_of_le`, `Dynamics.mem_Icc_tauPairStep_of_eventually_delay`, `Dynamics.tendsto_of_eventually_delay_tauMonotone_box`, `Dynamics.tendsto_of_isDelaySolution_tauMonotone`, `Dynamics.tendsto_delayOrbit_of_tauMonotone`, `Dynamics.tendsto_of_isLagDelaySolution_tauMonotone`, `Dynamics.tendsto_lagDelayOrbit_of_tauMonotone`, `Dynamics.existsUnique_fixedPt_and_tendsto_delayOrbit_of_tauMonotone`: squeezing and global attractivity theorems (with both weak and strict box-covering variants).
- `Dynamics.mixedDelayStep`, `Dynamics.tendsto_delayOrbit_mixedDelayStep`, `Dynamics.tendsto_lagDelayOrbit_mixedDelayStep`, `Dynamics.isPseudoFixedPtOn_flipDelayStep`, `Dynamics.flipDelayStep_sharpness_hasNoPseudoFixedPtsOn`: mixed-monotone convergence example and pseudo-fixed-point sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Global attractivity of mixed-monotone delay difference equations on invariant order intervals under absence of off-diagonal pseudo-fixed points, with mixed-delay witness and period-2 sharpness counterexample. (76 declarations; Smith 2008)
- *theorem, close match* — Forward-lag and reverse-index duality for higher-order delay difference orbits on invariant boxes. (21 declarations; Kulenović & Merino 2006)

**Sources**: [Smith 2008](https://doi.org/10.1080/10236190802332126), *Global stability for mixed monotone systems*; [Kulenović & Merino 2006](https://doi.org/10.3934/dcdsb.2006.6.97), *A global attractivity result for maps with invariant boxes*; [Kocic & Ladas 1993](https://doi.org/10.1007/978-94-017-1703-8), *Global Behavior of Nonlinear Difference Equations of Higher Order with Applications*


### Monotone Delay Difference Equations and Dissipative Bounds

`PaperLib.Dynamics.DifferenceEquation.MonotoneDelay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/MonotoneDelay.lean) · 47 public theorems · 4 definitions · 960 lines

This module develops autonomous $m$-step higher-order (delay) difference equations $y_{n+m} = F(y_n, \dots, y_{n+m-1})$, canonical delay orbits generated from length-$m$ initial histories, one-step affine dissipative difference inequalities $y_{n+1} \le \alpha y_n + K$ with $\alpha \in [0, 1)$ and their asymptotic superior-limit bounds, and the Hautus–Bolis / Kuang–Cushing global convergence theorem for monotone $m$-step delay difference equations with strict diagonal negative feedback on order-connected intervals $I \subseteq \mathbb{R}$.

**Main declarations**

- `Dynamics.IsDelaySolution`: predicate characterizing a sequence `y : ℕ → α` as a solution of the $m$-step recurrence $y_{n+m} = F(y_n, \dots, y_{n+m-1})$, with `Dynamics.isDelaySolution_def`, `Dynamics.isDelaySolution_iff`, `Dynamics.IsDelaySolution.apply`, `Dynamics.IsDelaySolution.shift`, `Dynamics.IsDelaySolution.congr`, and `Dynamics.isDelaySolution_const_iff`.
- `Dynamics.delayOrbit`: canonical trajectory `ℕ → α` generated by strong recursion from an initial history `init : Fin m → α`, with `Dynamics.delayOrbit_def`, `Dynamics.delayOrbit_lt`, `Dynamics.delayOrbit_add`, `Dynamics.delayOrbit_coe`, `Dynamics.isDelaySolution_delayOrbit`, `Dynamics.eq_delayOrbit_of_isDelaySolution`, `Dynamics.isDelaySolution_iff_eq_delayOrbit`, `Dynamics.delayOrbit_const_of_fixed`, `Dynamics.mem_of_eventually_delay_mapsTo`, and `Dynamics.delayOrbit_mem_of_mapsTo`.
- `Dynamics.le_geom_of_affine_rec`, `Dynamics.le_div_one_sub_add_of_affine_rec`, `Dynamics.eventually_lt_of_affine_rec`, `Dynamics.eventually_lt_add_of_affine_rec`, `Dynamics.isBoundedUnder_le_of_affine_rec`, `Dynamics.isBoundedUnder_and_limsup_le_of_affine_rec`, `Dynamics.limsup_le_of_affine_rec`, `Dynamics.isBoundedUnder_and_limsup_le_of_nonneg_affine_rec`, `Dynamics.limsup_le_of_nonneg_affine_rec`: exact finite-step geometric upper bounds, eventual strict absorption, `IsBoundedUnder`/`IsCoboundedUnder` well-posedness, and `limsup` bounds for affine dissipative difference inequalities $y_{n+1} \le \alpha y_n + K$ ($\alpha \in [0, 1)$).
- `Dynamics.fixed_diag_iff_of_neg_feedback`, `Dynamics.le_diag_and_le_of_le_monotone_delay`, `Dynamics.le_and_diag_le_of_ge_monotone_delay`, `Dynamics.diag_mem_of_monotone_delay`, `Dynamics.mem_of_monotone_delay`, `Dynamics.tendsto_iterate_diag_monotone_delay`, `Dynamics.mem_of_eventually_monotone_delay`, `Dynamics.tendsto_of_eventually_monotone_delay`, `Dynamics.mem_and_tendsto_of_eventually_monotone_delay`, `Dynamics.tendsto_of_isDelaySolution_monotone`, `Dynamics.tendsto_of_isDelaySolution_monotone_init`, `Dynamics.delayOrbit_mem_of_monotone`, `Dynamics.tendsto_delayOrbit_of_monotone`: diagonal sandwich invariance, diagonal iterate convergence, and the Hautus–Bolis / Kuang–Cushing global convergence theorem on order-connected intervals $I \subseteq \mathbb{R}$.
- `Dynamics.avgDelayStep`, `Dynamics.exists_isDelaySolution_avgDelayStep`, `Dynamics.exists_not_isDelaySolution_avgDelayStep`, `Dynamics.tendsto_delayOrbit_avgDelayStep`, `Dynamics.flipDelayStep`, `Dynamics.not_monotoneOn_flipDelayStep`, `Dynamics.delayOrbit_flipDelayStep_mem_and_not_tendsto`: nontrivial two-step monotone convergence witness and period-$2$ non-monotone counterexample on $(0, 2)$ proving sharpness of `MonotoneOn`.

**Literature-linked results**

- *theorem, close match* — Global convergence of coordinatewise monotone higher-order delay difference equations under negative diagonal feedback on compact intervals, plus non-monotone 2-cycle sharpness. (38 declarations; Kulenović & Merino 2006)
- *theorem, close match* — Geometric decay and eventual limsup bounds for scalar affine difference inequalities. (9 declarations; Agarwal 2000)

**Sources**: [Kulenović & Merino 2006](https://doi.org/10.3934/dcdsb.2006.6.97), *A global attractivity result for maps with invariant boxes*; [Agarwal 2000](https://doi.org/10.1201/9781420027020), *Difference Equations and Inequalities*; [Kocic & Ladas 1993](https://doi.org/10.1007/978-94-017-1703-8), *Global Behavior of Nonlinear Difference Equations of Higher Order with Applications*


### Supercritical Neimark–Sacker Bifurcation for Planar Discrete-Time Systems

`PaperLib.Dynamics.DifferenceEquation.NeimarkSacker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/NeimarkSacker.lean) · 16 public theorems · 8 definitions · 961 lines

This module formalizes the normal-form first Lyapunov coefficient and the supercritical Neimark–Sacker (torus) bifurcation theorem for one-parameter families of planar discrete-time dynamical systems $p_{n+1} = F(\mu, p_n)$ at a non-hyperbolic fixed point with simple complex conjugate multipliers $\mu_0 = \alpha_0 + i \beta_0$ on the unit circle ($|\mu_0| = 1$, $\beta_0 > 0$) satisfying the $1$–$4$ non-resonance condition $\mu_0^m \ne 1$ ($1 \le m \le 4$), positive radial crossing speed $d'(0) > 0$, and negative first Lyapunov coefficient $a_1(0) < 0$.

**Main declarations**

- `Dynamics.neimarkSackerG20`, `Dynamics.neimarkSackerG11`, `Dynamics.neimarkSackerG02`, `Dynamics.neimarkSackerG21`, `Dynamics.neimarkSackerFirstLyapunovCoeff`: coordinate-free second- and third-order normal-form coefficients and the first Lyapunov coefficient $a_1(0)$ expressed via `iteratedFDeriv ℝ 2` and `iteratedFDeriv ℝ 3` at $(0, 0)$, with unfolding lemmas `neimarkSackerG20_def`, `neimarkSackerG11_def`, `neimarkSackerG02_def`, `neimarkSackerG21_def`, `neimarkSackerFirstLyapunovCoeff_def`, and `neimarkSackerFirstLyapunovCoeff_eq_of_partials`.
- `Dynamics.neimarkSacker_supercritical_circle`: unconditional theorem (proved under standard Lean axioms via `Dynamics.ns_supercritical_polar_reduction` and `Dynamics.ns_supercritical_circle_of_normalForm`) establishing the bifurcation of a forward-invariant, locally attracting closed curve $\Gamma_\mu \simeq S^1$ around $(0, 0)$ for $\mu \in (0, \mu_1)$ whenever $d'(0) > 0$ and $a_1(0) < 0$.
- `Dynamics.neimarkSacker_supercritical_circle_conj`: coordinate-changed corollary for parameter-dependent families $G(\gamma, p)$ along an equilibrium branch $E(\gamma)$ conjugated by a continuous linear equivalence $M : (\mathbb{R} \times \mathbb{R}) \simeqL[\mathbb{R}] (\mathbb{R} \times \mathbb{R})$.
- `Dynamics.exists_invariant_circle_radial_neimarkSacker`, `Dynamics.not_invariant_circle_of_zero_transversality`, `Dynamics.not_bounded_invariant_set_of_linear_rotation`: theorems under standard Lean axioms proving invariant-circle formation and attraction for the radial model normal form, together with sharpness counterexamples showing that both transversality ($d'(0) > 0$) and cubic nonlinearity ($a_1(0) < 0$) are indispensable.

**Literature-linked results**

- *theorem, exact match* — Explicit real partial-derivative formula for the Neimark–Sacker cubic stability (first Lyapunov) coefficient. (3 declarations; Wan 1978)
- *theorem, exact match* — Supercritical Neimark–Sacker bifurcation theorem establishing emergence of an invariant topological circle of O(√μ) radius, with zero-transversality and linear-center sharpness counterexamples. (13 declarations; Kuznetsov 2004)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Wan 1978](https://doi.org/10.1137/0134013), *Computation of the Stability Condition for the Hopf Bifurcation of Diffeomorphisms on R^2*; [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*


### Nonautonomous Difference Equations and Uniform Global Exponential Stability

`PaperLib.Dynamics.DifferenceEquation.NonautonomousStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/NonautonomousStability.lean) · 19 public theorems · 5 definitions · 582 lines

This module develops foundational theory for discrete-time nonautonomous dynamical systems $x_{k+1} = f_k(x_k)$ on arbitrary types and seminormed / normed additive commutative groups:

1. **Nonautonomous orbits and trajectory characterization**: `Dynamics.nonautonomousOrbit` defined recursively from an initial time $k_0 \in \mathbb{N}$ and state $x_0$, together with `Dynamics.nonautonomousOrbit_def`, `Dynamics.nonautonomousOrbit_zero`, `Dynamics.nonautonomousOrbit_succ`, `Dynamics.nonautonomousOrbit_add`, `Dynamics.isNonautonomousTrajectory_iff_eq_nonautonomousOrbit`, and `Dynamics.nonautonomousOrbit_congr`.
2. **Uniform global exponential stability (UGES)**: zero-start stability `Dynamics.IsDiscreteNonautonomousUGES` and uniform-in-initial-time stability `Dynamics.IsDiscreteNonautonomousUGESUniform`, with `_def`/`_iff` characterizations and the implication `Dynamics.IsDiscreteNonautonomousUGESUniform.isDiscreteNonautonomousUGES`.
3. **Exponential decay implies $\ell^p$ membership and norm convergence**: `Dynamics.memℓp_of_exp_decay` and `Dynamics.tendsto_norm_of_exp_decay`.
4. **Quadratic nonautonomous Lyapunov criterion**: given time-varying lower/upper quadratic bounds $\alpha \|x\|^2 \le V_k(x) \le \beta \|x\|^2$ ($\alpha, \beta > 0$) and one-step descent $V_{k+1}(f_k(x)) - V_k(x) \le -\gamma \|x\|^2$ ($\gamma > 0$), prove `Dynamics.isDiscreteNonautonomousUGESUniform_of_quadraticLyapunov`, `Dynamics.isDiscreteNonautonomousUGES_of_quadraticLyapunov`, `Dynamics.memℓp_nonautonomousOrbit_of_quadraticLyapunov`, and `Dynamics.tendsto_norm_nonautonomousOrbit_of_quadraticLyapunov`.
5. **Nontrivial `EuclideanSpace ℝ (Fin 2)` witnesses**: a genuinely time-varying planar contraction $f_k(x) = (\frac{1}{2} + \frac{1}{4(k+2)}) x$ with time-varying quadratic Lyapunov function $V_k(x) = (1 + (k + 1)^{-1}) \|x\|^2$ witnessing non-vacuity of the criterion, and a $\gamma = 0$ non-convergent witness proving sharpness of strict descent $0 < \gamma$.

**Main declarations**

- `Dynamics.nonautonomousOrbit`, `Dynamics.nonautonomousOrbit_def`, `Dynamics.nonautonomousOrbit_zero`, `Dynamics.nonautonomousOrbit_succ`, `Dynamics.nonautonomousOrbit_add`, `Dynamics.isNonautonomousTrajectory_iff_eq_nonautonomousOrbit`, `Dynamics.nonautonomousOrbit_congr`.
- `Dynamics.IsDiscreteNonautonomousUGES`, `Dynamics.isDiscreteNonautonomousUGES_def`, `Dynamics.isDiscreteNonautonomousUGES_iff`, `Dynamics.IsDiscreteNonautonomousUGESUniform`, `Dynamics.isDiscreteNonautonomousUGESUniform_def`, `Dynamics.isDiscreteNonautonomousUGESUniform_iff`, `Dynamics.IsDiscreteNonautonomousUGESUniform.isDiscreteNonautonomousUGES`.
- `Dynamics.memℓp_of_exp_decay`, `Dynamics.tendsto_norm_of_exp_decay`.
- `Dynamics.isDiscreteNonautonomousUGESUniform_of_quadraticLyapunov`, `Dynamics.isDiscreteNonautonomousUGES_of_quadraticLyapunov`, `Dynamics.memℓp_nonautonomousOrbit_of_quadraticLyapunov`, `Dynamics.tendsto_norm_nonautonomousOrbit_of_quadraticLyapunov`.
- `Dynamics.exists_isDiscreteNonautonomousUGESUniform_euclideanFinTwo`, `Dynamics.exists_not_tendsto_quadraticLyapunov_gamma_zero_euclideanFinTwo`.

**Literature-linked results**

- *theorem, close match* — Time-varying quadratic Lyapunov sufficient theorem for uniform global exponential stability and ℓ^p summability, with planar witness and sharpness at zero dissipation. (6 declarations; Hurt 1967)
- *theorem, close match* — Cocycle identities for nonautonomous discrete orbits and norm convergence / ℓ^p summability from exponential decay. (13 declarations; Agarwal 2000)

**Sources**: [Agarwal 2000](https://doi.org/10.1201/9781420027020), *Difference Equations and Inequalities*; [Hurt 1967](https://doi.org/10.1137/0704053), *Some Stability Theorems for Ordinary Difference Equations*; [Pötzsche 2010](https://doi.org/10.1007/978-3-642-14258-1), *Geometric Theory of Discrete Nonautonomous Dynamical Systems*


### Perron's Asymptotic Rate Theorem for Perturbed Linear Difference Equations

`PaperLib.Dynamics.DifferenceEquation.PerronAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PerronAsymptotics.lean) · 4 public theorems · 2 definitions · 1,072 lines

This module formalizes Pituk's asymptotic root-rate theorem for asymptotically autonomous perturbed linear difference equations $$V_{n+1} = (A + B(n)) V_n \qquad (n \in \mathbb{N})$$ on finite-dimensional complex and real coordinate spaces, where $\|B(n)\| \to 0$ as $n \to \infty$ (M. Pituk, *More on Poincaré's and Perron's theorems for difference equations*, *J. Difference Equ. Appl.* 8 (2002), 201–216, Theorem 2.1): either $V_n = 0$ for all sufficiently large $n$, or there exists an eigenvalue $\lambda \in \mathbb{C}$ of $A$ such that $$ \lim_{n \to \infty} \|V_n\|^{1/n} = \|\lambda\|. $$

**Main declarations**

- `Dynamics.perron_asymptotic_rate_of_tendsto_zero`: Pituk's asymptotic root-rate theorem for complex perturbed linear difference equations `V (n + 1) = (A + B n) *ᵥ V n`.
- `Dynamics.perron_asymptotic_rate_real_of_tendsto_zero`: real-matrix specialization stated in terms of eigenvalues of the complexified matrix `A.map Complex.ofReal`.
- `Dynamics.perron_asymptotic_rate_or_ratio_of_tendsto_zero`: disjunction form combining the ultimate vanishing case, the $n$-th root limit, and the consecutive norm ratio limit.
- `Dynamics.perron_asymptotic_rate_diag_witness`: concrete non-vacuity witness on `Fin 2 → ℂ` with $A = \mathrm{diag}(2, 1/2)$, $B(n) = \mathrm{diag}(1/(n+1), 0)$, and $V_0 = (1, 1)$.

**Literature-linked results**

- *theorem, exact match* — Perron n-th root asymptotic theorem showing lim ‖x(n)‖^{1/n} equals a root modulus of the limiting characteristic polynomial for non-autonomous linear systems with vanishing perturbation. (3 declarations; Pituk 2002)
- *theorem, close match* — Combined Poincaré–Perron dichotomy yielding both n-th root convergence and step-norm ratio convergence when the limiting characteristic modulus has multiplicity one. (1 declaration; Coffman 1964)

**Sources**: [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Coffman 1964](https://doi.org/10.1090/s0002-9947-1964-0156122-9), *Asymptotic Behavior of Solutions of Ordinary Difference Equations*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Pituk's Sharp Perron Root Test for Nonautonomous Linear Difference Equations

`PaperLib.Dynamics.DifferenceEquation.PerronRootTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PerronRootTest.lean) · 33 public theorems · 8 definitions · 1,467 lines

Asymptotic spectral growth theory for nonautonomous $k$th-order homogeneous linear difference equations $x_{n+k} + \sum_{i=0}^{k-1} p_i(n) x_{n+k-1-i} = 0$ ($n \in \mathbb{N}$) with $\lim_{n \to \infty} p_i(n) = q_i$:

1. **Nonautonomous linear lag recurrences, sliding state vectors, and limiting characteristic polynomial**: `Dynamics.IsLinearLagSolution`, `Dynamics.lagState`, `Dynamics.lagState_ne_zero_of_isLinearLagSolution`, and `Dynamics.limitCharpoly`.
2. **Schur triangularization and modulus-layer filtration**: unitary upper-triangular reduction `Dynamics.exists_schur_tri_diag_aeval` and rescaled modulus-layer dominance `Dynamics.exists_dominant_layer_of_schur` without distinct-modulus assumptions.
3. **Pituk's sharp Perron root-test theorem**: for any solution $(x_n)_{n \in \mathbb{N}}$ over $\mathbb{C}$ or $\mathbb{R}$ not eventually zero, $\|X_n\|^{1/n} \to |\lambda|$ and $\limsup_{n \to \infty} |x_n|^{1/n} = |\lambda|$ for a complex root $\lambda$ of `limitCharpoly q` (`Dynamics.tendsto_norm_lagState_rpow_of_isLinearLagSolution`, `Dynamics.pituk_limsup_norm_rpow_of_isLinearLagSolution`, `Dynamics.pituk_limsup_abs_rpow_of_isLinearLagSolution_real`).

**Main declarations**

- `Dynamics.IsLinearLagSolution`, `Dynamics.lagState`, `Dynamics.lagState_ne_zero_of_isLinearLagSolution`, `Dynamics.limitCharpoly`, `Dynamics.limitCharpoly_monic`, `Dynamics.companionOfCoeff`, `Dynamics.pertMatrixOfCoeff`, `Dynamics.diagPowMatrix`, `Dynamics.layerNorm`.
- `Dynamics.exists_schur_tri_diag_aeval`, `Dynamics.exists_dominant_layer_of_schur`.
- `Dynamics.tendsto_norm_lagState_rpow_of_isLinearLagSolution`, `Dynamics.pituk_limsup_norm_rpow_of_isLinearLagSolution`, `Dynamics.pituk_limsup_abs_rpow_of_isLinearLagSolution_real`.

**Literature-linked results**

- *theorem, exact match* — Pituk's limsup n-th root theorem proving limsup |u(n)|^{1/n} equals the modulus of a root of the limiting characteristic polynomial without non-vanishing coefficient assumptions. (4 declarations; Pituk 2002)
- *theorem, close match* — Companion-system reduction, complex Schur triangularization, and off-diagonal diagonal-similarity rescaling for asymptotically constant linear difference equations. (29 declarations; Perron 1909)

**Sources**: [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Perron 1909](https://doi.org/10.1515/crll.1909.136.17), *Über einen Satz des Herrn Poincaré*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Poincaré's Ratio Theorem for Nonautonomous Linear Difference Equations

`PaperLib.Dynamics.DifferenceEquation.PoincarePerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PoincarePerron.lean) · 15 public theorems · 3 definitions · 1,053 lines

This module proves Poincaré's ratio theorem for asymptotically autonomous $k$th-order homogeneous linear difference equations $$x_{n+k} + \sum_{i=0}^{k-1} p_i(n) x_{n+k-1-i} = 0, \qquad n \in \mathbb{N},$$ with $\lim_{n \to \infty} p_i(n) = q_i$:

1. **Ordered Schur reduction for a simple dominant characteristic root**: placing the dominant root $\lambda$ at the top-left diagonal entry of a unitary Schur upper-triangularization of `companionOfCoeff q`, and proving that non-dominant coordinates decay relative to the dominant coordinate (`Dynamics.poincare_ratio_of_isLinearLagSolution_of_root_ne_zero`).
2. **Non-zero constant-term and real-valued specializations**: `Dynamics.poincare_ratio_of_isLinearLagSolution` (when $1 \le k$ and $q_{k-1} \ne 0$) and `Dynamics.poincare_ratio_of_isLinearLagSolution_real` (forcing $\lambda \in \mathbb{R}$ when coefficients and solution are real-valued).
3. **Convergence witness and equal-modulus sharpness counterexample**: `Dynamics.poincareFibSeq` for $x_{n+2} - (1 + \frac{1}{n+1})x_{n+1} - x_n = 0$ with ratio limit $\frac{1 + \sqrt{5}}{2}$ (`Dynamics.tendsto_poincareFibSeq_ratio`), and `Dynamics.oscillatingPeriodFourSeq` solving $x_{n+2} + x_n = 0$ with characteristic roots $\pm i$ of equal modulus $1$, whose ratio $|x_{n+1}/x_n|$ alternates between $2$ and $1/2$ (`Dynamics.not_tendsto_abs_ratio_oscillatingPeriodFourSeq`) while $\limsup_{n \to \infty} |x_n|^{1/n} = 1$ (`Dynamics.limsup_abs_rpow_oscillatingPeriodFourSeq`).

**Main declarations**

- `Dynamics.poincare_ratio_of_isLinearLagSolution_of_root_ne_zero`
- `Dynamics.poincare_ratio_of_isLinearLagSolution`
- `Dynamics.poincare_ratio_of_isLinearLagSolution_real`
- `Dynamics.poincareFibCoeff`, `Dynamics.poincareFibSeq`, `Dynamics.tendsto_poincareFibSeq_ratio`
- `Dynamics.oscillatingPeriodFourSeq`
- `Dynamics.isLinearLagSolution_oscillatingPeriodFourSeq`
- `Dynamics.not_tendsto_abs_ratio_oscillatingPeriodFourSeq`
- `Dynamics.limsup_abs_rpow_oscillatingPeriodFourSeq`

**Literature-linked results**

- *theorem, exact match* — Poincaré's ratio theorem for asymptotically autonomous linear difference equations whose limiting characteristic polynomial has roots of pairwise distinct moduli. (3 declarations; Pituk 2002)
- *theorem, close match* — Golden-ratio convergence for perturbed Fibonacci recurrences and equi-modular period-4 counterexample where |u(n+1)/u(n)| fails to converge while limsup |u(n)|^{1/n} = 1. (12 declarations; Perron 1909)

**Sources**: [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Perron 1909](https://doi.org/10.1515/crll.1909.136.17), *Über einen Satz des Herrn Poincaré*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Contracting Graph Transform for Polar Skew-Product Maps

`PaperLib.Dynamics.DifferenceEquation.PolarGraphTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PolarGraphTransform.lean) · 1 public theorems · 1 definitions · 434 lines

This module constructs the invariant `2π`-periodic Lipschitz radial graph for an abstract polar skew-product map `(θ, ρ) ↦ (Θ θ ρ, R θ ρ)` via the Banach contraction principle on the closed subset of bounded continuous `2π`-periodic `L`-Lipschitz functions with values in `[r_star - δ₀ / 2, r_star + δ₀ / 2]`.

**Main declarations**

- `Dynamics.exists_fixedPoint_abstract_graphTransform`: existence of a continuous, `2π`-periodic, `L`-Lipschitz radial graph `φ : ℝ → ℝ` taking values in `Set.Icc (r_star - δ₀ / 2) (r_star + δ₀ / 2)` and satisfying the graph-invariance identity `φ (Θ θ (φ θ)) = R θ (φ θ)` for all `θ : ℝ` under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Abstract Banach contraction graph-transform fixed-point theorem on 2π-periodic Lipschitz radial graphs maps into a compact annular strip. (1 declaration; Iooss 1979)

**Sources**: [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Hirsch, Pugh & Shub 1977](https://doi.org/10.1007/bfb0092042), *Invariant Manifolds*


### Polar Lift, Unit-Circle, and Branch-Cut-Free Logarithm Estimates

`PaperLib.Dynamics.DifferenceEquation.PolarLiftEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PolarLiftEstimates.lean) · 15 public theorems · 1 definitions · 454 lines

This module provides reusable analytic and topological estimates for planar maps in polar coordinates `z = ρ * exp (θ * I)` on `ℂ`, including Lipschitz and periodicity lemmas for the unit-circle parametrization `rotUnit`, branch-cut-free complex logarithm bounds near `1`, first-order square-root and norm-perturbation difference estimates, and homeomorphism onto the unit circle for positive continuous `2π`-periodic radial graphs.

**Main declarations**

- `Dynamics.rotUnit`, `Dynamics.rotUnit_def`, `Dynamics.rotUnit_add_two_pi`, `Dynamics.rotUnit_add_int_two_pi`, `Dynamics.norm_rotUnit`, `Dynamics.rotUnit_ne_zero`, `Dynamics.norm_rotUnit_sub_le`, `Dynamics.norm_mul_rotUnit`, `Dynamics.norm_mul_rotUnit_sub_le`, `Dynamics.rotUnit_arg_of_norm_one`, `Dynamics.rotUnit_eq_iff`: elementary identities, Lipschitz bounds, and `2π`-periodicity for `θ ↦ Complex.exp ((θ : ℂ) * Complex.I)`.
- `Dynamics.periodic_add_int_two_pi`: integer-multiple `2π`-periodicity for real functions.
- `Dynamics.log_lipschitz_on_quarter_ball`: `(4 / 3)`-Lipschitz bound for `Complex.log` on `Metric.ball (1 : ℂ) (1 / 4)`.
- `Dynamics.sqrt_one_add_sq_norm_diff_bound` and `Dynamics.norm_pert_diff_bound`: quadratic-error radial expansion and two-point norm-perturbation estimates near `1 ∈ ℂ`.
- `Dynamics.homeo_sphere_of_periodic_graph`: homeomorphism onto `Metric.sphere (0 : ℂ) 1` for a scaled positive continuous `2π`-periodic radial graph under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Periodicity, Lipschitz angle/logarithm estimates on B(1, 1/4), polar radial/angular lift bounds, and homeomorphism between positive 2π-periodic polar graphs and S^1. (15 declarations; Iooss 1979)

**Sources**: [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Polar Normal-Form Reduction for Supercritical Neimark–Sacker Bifurcation

`PaperLib.Dynamics.DifferenceEquation.PolarNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PolarNormalForm.lean) · 1 public theorems · 0 definitions · 664 lines

This module constructs the parameter-dependent linear canonicalizer `P(μ)`, the parameter-independent quadratic/cubic normal-form coordinate transformation `Φ`, and its Banach-contraction inverse `ψ` that conjugate a smooth planar discrete-time family `p ↦ F μ p` near a non-hyperbolic unit-circle rotation to the cubic complex normal form `w ↦ λ(μ) w + d₁ ‖w‖² w + E(μ, w)` with quantitative remainder and Lipschitz estimates under standard Lean axioms.

**Main declarations**

- `Dynamics.ns_supercritical_polar_reduction`: reduces a `C^5` planar map `F μ` near `(0, (0, 0))` under transversal crossing (`d 0 = 1`, `deriv d 0 > 0`) and non-resonance up to order `4` to cubic polar normal form with `Re(μ₀⁻¹ d₁) = a₁(0)`, bi-Lipschitz coordinate charts `χ μ` and `χ_inv μ`, `O(ε(μ) ‖w‖² + ‖w‖⁴)` remainder bounds, and `O(ε(μ) r + r³)` local Lipschitz estimates on `closedBall 0 r`.

**Literature-linked results**

- *theorem, close match* — Polar normal-form reduction combining radial annular contractivity, angular invertibility, and the periodic Lipschitz graph transform to produce the supercritical invariant circle. (1 declaration; Iooss 1979)

**Sources**: [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Parameter-Difference and Normal-Form Remainder Bounds

`PaperLib.Dynamics.DifferenceEquation.PolarParamDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PolarParamDiff.lean) · 3 public theorems · 1 definitions · 780 lines

This module establishes the second-order parameter-perturbation estimate for a `C^5` planar discrete-time family `F(μ, x)` conjugated by parameter-dependent linear canonicalizers `P(μ), P_inv(μ) : (ℝ × ℝ) →L[ℝ] (ℝ × ℝ)` satisfying `‖P(μ) - id‖ ≤ C_P |μ|`, `‖P_inv(μ) - id‖ ≤ C_P |μ|`, and `‖λ(μ) - μ₀‖ ≤ C_lam |μ|`, together with the combined polar normal-form remainder and local Lipschitz estimate for `T w = ψ (ftilde μ (Φ w))`.

**Main declarations**

- `Dynamics.clm_near_id_bounds`: two-sided operator bounds `(1 / 2) * ‖v‖ ≤ ‖L v‖ ≤ (3 / 2) * ‖v‖` when `‖L - id‖ ≤ 1 / 2`.
- `Dynamics.planar_param_conjugacy_diff_bound`: uniform `O(|μ| s)` Lipschitz bound for `ftilde μ z - ftilde 0 z - (lam μ - μ₀) * z` over `closedBall 0 s`.
- `Dynamics.polar_normal_form_rem_bound`: quantitative `O(ε ‖w‖² + ‖w‖⁴)` pointwise and `O(ε r + r³)` local Lipschitz bounds for the reduced polar normal-form remainder `E w` under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Near-identity continuous linear inverse bounds, parameterized cubic normal-form conjugacy derivative estimates, and O(|z|^4) remainder Lipschitz bounds. (3 declarations; Iooss 1979)

**Sources**: [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Radial Contractivity and Annulus Invariance for Rescaled Normal-Form Polar Maps

`PaperLib.Dynamics.DifferenceEquation.PolarRadialContractivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PolarRadialContractivity.lean) · 2 public theorems · 0 definitions · 565 lines

This module establishes the radial Lipschitz contractivity bound `1 - ε` and closed-interval self-mapping invariance on `[r_star - s, r_star + s]` (`r_star = √((-q.re)⁻¹)`) for the rescaled polar radial map `Dynamics.nfRad` under standard Lean axioms.

**Main declarations**

- `Dynamics.nfRad_lip_rho`: uniform radial contractivity `|nfRad q lam E ε σ θ ρ₁ - nfRad q lam E ε σ θ ρ₂| ≤ (1 - ε) * |ρ₁ - ρ₂|` on the annulus `[r_star - r_star / 8, r_star + r_star / 8]` when `0 < ε < (sqrtEps0 R₀ M α_min α_max D₁) ^ 2`.
- `Dynamics.nfRad_maps_Icc`: self-mapping property of `nfRad q lam E ε σ θ` on every centered annulus `[r_star - s, r_star + s]` with `r_star / 16 ≤ s ≤ r_star / 8`.

**Literature-linked results**

- *theorem, close match* — Uniform radial Lipschitz contraction and compact annular strip invariance [c_in, c_out] for the √μ-rescaled polar Neimark–Sacker map. (2 declarations; Iooss 1979)

**Sources**: [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Polar Rescaling Constants and Angular-Radial Bounds for Cubic Normal Forms

`PaperLib.Dynamics.DifferenceEquation.PolarRescalingBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/PolarRescalingBounds.lean) · 48 public theorems · 20 definitions · 723 lines

Flags: 1 formalization caveat

This module defines the annulus radii, Lipschitz and error constants, smallness threshold `sqrtEps0`, and rescaled polar coordinate maps `nfZ₀`, `nfH`, `nfZ`, `nfRad`, `nfAng` used in the graph-transform proof of the supercritical Neimark–Sacker invariant circle, together with unfolding identities, norm bounds, `2π`-periodicity, angular Lipschitz estimates, and azimuthal radial variation estimates under standard Lean axioms.

**Main declarations**

- `Dynamics.rLo`, `Dynamics.rHi`, `Dynamics.cIn`, `Dynamics.cOut`, `Dynamics.constCH`, `Dynamics.constCHLip`, `Dynamics.constCTheta`, `Dynamics.constCRho`, `Dynamics.lipSlope`, `Dynamics.constCRTheta`, `Dynamics.constCR0`, `Dynamics.constCRadErr`, `Dynamics.constCR0Lip`, `Dynamics.constCPLip`, `Dynamics.sqrtEps0` and their `*_def` unfolding theorems: quantitative annulus bounds, Lipschitz slopes, error constants, and smallness threshold for the rescaled normal form.
- `Dynamics.rLo_pos`, `Dynamics.rLo_le_rHi`, `Dynamics.cIn_pos`, `Dynamics.cIn_lt_cOut`, `Dynamics.cOut_pos`, `Dynamics.constCH_nonneg`, `Dynamics.constCHLip_nonneg`, `Dynamics.constCRho_nonneg`, `Dynamics.lipSlope_pos`, `Dynamics.constCR0_nonneg`, `Dynamics.sqrtEps0_pos`, `Dynamics.sqrtEps0_spec`, `Dynamics.rStar_bounds`: positivity, ordering, annulus inclusion, and threshold-inequality specifications.
- `Dynamics.nfZ₀`, `Dynamics.nfH`, `Dynamics.nfZ`, `Dynamics.nfRad`, `Dynamics.nfAng`, their `*_def` unfolding theorems, and `Dynamics.nfZ₀_zero`, `Dynamics.nfH_zero`, `Dynamics.nfZ_zero`, `Dynamics.nfRad_zero`, `Dynamics.nfAng_zero`: rescaled polar factors and coordinate lift maps.
- `Dynamics.nfZ₀_sub_one_norm`, `Dynamics.nfZ₀_diff_norm`, `Dynamics.nfH_norm`, `Dynamics.nfH_diff_norm`, `Dynamics.nfG_polar`, `Dynamics.nfRad_per`, `Dynamics.nfAng_per`, `Dynamics.nfZ_mem_ball`, `Dynamics.nfAng_lip`, `Dynamics.nfRad_lip_theta`: remainder bounds, polar identity, `2π`-equivariance, quarter-ball containment, and Lipschitz estimates.

**Literature-linked results**

- *theorem, close match* — Quantitative norm, difference, 2π-periodicity, and angular/radial Lipschitz bounds for the √μ-rescaled Neimark–Sacker polar map on the invariant annulus. (48 declarations; Iooss 1979)

**Sources**: [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Kellett's Class-$\mathcal{K}$ Schröder Linearization Equations

`PaperLib.Dynamics.DifferenceEquation.Schroeder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/Schroeder.lean) · 3 public theorems · 0 definitions · 588 lines

This module develops Kellett's multiplicative Schröder linearization theorems for strictly expanding and strictly contracting comparison functions on `[0, ∞)`:

1. **Expanding Schröder linearization (`ODE.IsClassKInf.exists_schroeder_mul_of_gt`)**: if $f \in \mathcal{K}_\infty$ satisfies $x < f(x)$ for all $x > 0$ and $\gamma > 1$, then there exists $g \in \mathcal{K}$ such that $g(f(x)) = \gamma g(x)$ for all $x \ge 0$.
2. **Contracting Schröder linearization (`ODE.IsClassK.exists_schroeder_mul_of_lt`)**: if $f \in \mathcal{K}$ (not necessarily unbounded) satisfies $f(x) < x$ for all $x > 0$ and $\lambda \in (0, 1)$, then there exists $g \in \mathcal{K}$ such that $g(f(x)) = \lambda g(x)$ for all $x \ge 0$.
3. **Sharpness witness (`ODE.not_exists_schroeder_mul_of_fixed_pos`)**: if $f$ admits a positive fixed point $x_0 > 0$ and $\mu \ne 1$, no class-$\mathcal{K}$ function satisfies $g(f(x)) = \mu g(x)$ on `[0, ∞)`.

**Main declarations**

- `ODE.IsClassKInf.exists_schroeder_mul_of_gt` (Kellett 2014, Lemma 25).
- `ODE.IsClassK.exists_schroeder_mul_of_lt` (Kellett 2014, Corollary 1).
- `ODE.not_exists_schroeder_mul_of_fixed_pos`.

**Literature-linked results**

- *theorem, close match* — Existence of continuous strictly increasing comparison functions solving Schröder's functional inequality φ(α(s)) ≤ c φ(s) when α(s) > s or α(s) &lt; s on (0, ∞). (2 declarations; Kellett 2014)
- *theorem, close match* — Obstruction to Schröder's multiplicative contraction inequality at positive fixed points α(s₀) = s₀ > 0. (1 declaration; Kuczma, Choczewski & Ger 1990)

**Sources**: [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*; [Kuczma, Choczewski & Ger 1990](https://doi.org/10.1017/cbo9781139086639), *Iterative Functional Equations*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*


### Delay State-Space Linearization, Clark's Criterion, and Spectral Instability

`PaperLib.Dynamics.DifferenceEquation.SpectralInstability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/SpectralInstability.lean) · 42 public theorems · 8 definitions · 1,482 lines

This module connects $m$-step delay difference equations $y_{n+m} = F(y_n, \dots, y_{n+m-1})$ with finite-dimensional discrete-time dynamical systems, proves Clark's criterion for delay companion matrices, and establishes general nonlinear spectral instability (Lyapunov's first method):

1. **Delay state-space embedding (`Dynamics.delayStateMap`)**: packages $(x_0, \dots, x_{m-1}) \mapsto (x_1, \dots, x_{m-1}, F(x))$, matches iterates to `Dynamics.delayOrbit`, characterizes constant equilibria, and propagates continuity and Fr\'echet differentiability.
2. **Delay row-companion matrix and Clark's criterion (`Matrix.delayRowCompanionMatrix`)**: computes `(delayRowCompanionMatrix c).charpoly` for all $\tau \ge 0$, proves Clark's 1976 $\ell^1$-criterion $\sum_{i=0}^\tau |c_i| < 1 \implies \mathrm{IsSchurStable}$, and derives local and nonnegative global asymptotic stability criteria for nonlinear delay equations.
3. **General nonlinear spectral instability**: if a fixed point $x^*$ of $f$ has Fr\'echet derivative with an eigenvalue $\mu \in \mathbb{C}$ satisfying $\|\mu\| > 1$ (without hyperbolicity, real eigenvalues, diagonalizability, or nonnegativity), then $x^*$ is not discrete-time Lyapunov stable under $f$.
4. **Nontrivial stability, instability, and sharpness witnesses**: signed and nonnegative two-step delay witnesses, an expanding spiral map, a nonhyperbolic center-plus-unstable map, an unstable two-step delay map, and sharpness counterexamples at $\|\mu\| = 1$ and $\sum |c_i| = 1$.

**Main declarations**

- `Dynamics.delayStateMap`, `Dynamics.delayStateMap_def`, `Dynamics.delayStateMap_apply`, `Dynamics.delayStateMap_apply_castSucc`, `Dynamics.delayStateMap_apply_last`, `Dynamics.iterate_delayStateMap_eq_delayOrbit`, `Dynamics.delayStateMap_const_eq_iff`, `Dynamics.continuous_delayStateMap`, `Dynamics.continuousAt_delayStateMap`, `Dynamics.hasFDerivAt_delayStateMap`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_delayStateMap_of_sum_abs_lt_one`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_nonneg_delayStateMap_of_sum_lt_one`.
- `Matrix.delayRowCompanionMatrix`, `Matrix.delayRowCompanionMatrix_def`, `Matrix.delayRowCompanionMatrix_apply`, `Matrix.delayRowCompanionMatrix_castSucc`, `Matrix.delayRowCompanionMatrix_last`, `Matrix.delayRowCompanionMatrix_charpoly`, `Matrix.delayRowCompanionMatrix_twoTerm_charpoly`, `Matrix.isSchurStable_delayRowCompanionMatrix_of_sum_abs_lt_one`, `Matrix.not_isSchurStable_delayRowCompanionMatrix_unitCircle`.
- `Dynamics.not_isDiscreteLyapunovStable_of_exists_eigenvalue_norm_gt_one`, `Dynamics.not_isDiscreteLyapunovStable_of_mulVecLin_eigenvalue_norm_gt_one`, `Dynamics.not_isDiscreteLyapunovStable_of_charpoly_root_norm_gt_one`, `Dynamics.not_isDiscreteLyapunovStable_of_fderiv_eigenvalue_norm_gt_one`, `Dynamics.not_isDiscreteLyapunovStable_delayStateMap_of_charpoly_root_norm_gt_one`.
- `Dynamics.isDiscreteLocallyAsymptoticallyStable_signedTwoStepDelay`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_nonnegTwoStepDelay`, `Dynamics.not_isDiscreteLyapunovStable_spiralMap`, `Dynamics.not_isDiscreteLyapunovStable_centerUnstableMap`, `Dynamics.not_isDiscreteLyapunovStable_unstableTwoStepDelay`, `Dynamics.isDiscreteLyapunovStable_quarterTurnMap_sharp`.

**Literature-linked results**

- *theorem, close match* — Characteristic polynomial of the delay row companion matrix, local/global stability under ∑ |c_j| &lt; 1, and instability when a characteristic root satisfies |λ| > 1. (29 declarations; Levin & May 1976)
- *theorem, close match* — Spectral linearized instability for differentiable maps on ℝ^m with an eigenvalue outside the closed unit disk, plus spiral, center-unstable, and neutral quarter-turn witnesses. (13 declarations; Li & Schneider 2002)

**Sources**: [Levin & May 1976](https://doi.org/10.1016/0040-5809(76)90043-5), *A note on difference-delay equations*; [Li & Schneider 2002](https://doi.org/10.1007/s002850100132), *Applications of Perron-Frobenius theory to population dynamics*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Sylvester Spectral Invariance, Lyapunov First-Method Instability, and Hyperbolic Dichotomy

`PaperLib.Dynamics.DifferenceEquation.SpectralInstabilityExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/SpectralInstabilityExt.lean) · 13 public theorems · 0 definitions · 1,106 lines

This module develops spectral invariance for composed linear maps, real operator-norm expansion, Lyapunov's first method for discrete-time instability, and the complete hyperbolic stability and instability dichotomy for autonomous difference equations $x_{n+1} = f(x_n)$ on finite-dimensional real normed spaces:

1. **Sylvester nonzero-spectrum identity and spectral bridge** (`Dynamics.mem_complexifiedSpectrum_comp_iff_of_ne_zero`, `Dynamics.isDiscreteHyperbolic_comp_iff`, `Dynamics.isDiscreteAttracting_comp_iff`, `Dynamics.exists_one_lt_norm_complexifiedSpectrum_comp_iff`, `Dynamics.mem_complexifiedSpectrum_toLin'_iff_mem_spectrum_map`): nonzero complexified spectra of $U \circ T$ and $T \circ U$ coincide on arbitrary real modules, preserving discrete hyperbolicity, attraction, and spectral escape; for finite real matrices, the complexified spectrum of `Matrix.toLin' A` agrees with `spectrum ℂ (A.map Complex.ofRealHom)` (bridging to `Dynamics.isDiscreteAttracting_toLin'_iff_isSchurStable` from `PaperLib.Dynamics.DiscreteStability.Jury`).
2. **Real operator-norm expansion, Lyapunov first-method instability, and hyperbolic dichotomy** (`Dynamics.exists_unit_norm_gt_one_of_exists_one_lt_norm`, `Dynamics.not_isDiscreteLyapunovStable_of_exists_one_lt_norm`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_of_exists_one_lt_norm`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isDiscreteAttracting`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isDiscreteAttractingPt`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_iff_isDiscreteAttracting_of_hyperbolic`, `Dynamics.not_isDiscreteLyapunovStable_iff_exists_one_lt_norm_of_hyperbolic`): any real linear endomorphism on a finite-dimensional normed space with an eigenvalue of modulus $> 1$ expands a unit vector strictly above $1$, and any fixed point whose Fréchet derivative admits such an eigenvalue is not discrete-time Lyapunov stable (proved via real polynomial spectral splitting, adapted Stein norms from `PaperLib.Dynamics.DifferenceEquation.SteinInnerNorm` on the contracting and expanding factors, and invariant expanding cones), yielding the complete hyperbolic stability/instability dichotomy.
3. **Hyperbolic saddle example**: `Dynamics.not_isDiscreteLyapunovStable_saddleDiag_finTwo` certifying Lyapunov instability of the hyperbolic saddle $\mathrm{diag}(2, \tfrac{1}{2})$ on $\mathbb{R}^2$.

**Main declarations**

- `Dynamics.mem_complexifiedSpectrum_comp_iff_of_ne_zero`, `Dynamics.isDiscreteHyperbolic_comp_iff`, `Dynamics.isDiscreteAttracting_comp_iff`, `Dynamics.exists_one_lt_norm_complexifiedSpectrum_comp_iff`, `Dynamics.mem_complexifiedSpectrum_toLin'_iff_mem_spectrum_map`.
- `Dynamics.exists_unit_norm_gt_one_of_exists_one_lt_norm`, `Dynamics.not_isDiscreteLyapunovStable_of_exists_one_lt_norm`, `Dynamics.not_isDiscreteLocallyAsymptoticallyStable_of_exists_one_lt_norm`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isDiscreteAttracting`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isDiscreteAttractingPt`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_iff_isDiscreteAttracting_of_hyperbolic`, `Dynamics.not_isDiscreteLyapunovStable_iff_exists_one_lt_norm_of_hyperbolic`.
- `Dynamics.not_isDiscreteLyapunovStable_saddleDiag_finTwo`.

**Literature-linked results**

- *theorem, close match* — Equivalence between nonlinear local asymptotic stability and complexified spectral attraction for hyperbolic fixed points on finite-dimensional real normed spaces, plus instability under an unstable eigenvalue. (7 declarations; Hurt 1967)
- *theorem, close match* — Invariance of non-zero complexified spectra, discrete hyperbolicity, and spectral attraction under linear-equivalence conjugation and coordinate matrix representations. (6 declarations; Li & Schneider 2002)

**Sources**: [Hurt 1967](https://doi.org/10.1137/0704053), *Some Stability Theorems for Ordinary Difference Equations*; [Li & Schneider 2002](https://doi.org/10.1007/s002850100132), *Applications of Perron-Frobenius theory to population dynamics*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Discrete-Time Stability, Schur Linearization, Strict Subinvariance, and Cone Comparison

`PaperLib.Dynamics.DifferenceEquation.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/Stability.lean) · 71 public theorems · 5 definitions · 1,292 lines

This module develops foundational stability and instability theory for discrete-time autonomous dynamical systems $x_{n+1} = f(x_n)$ on topological, metric, and finite-dimensional real normed spaces, together with nonnegative and irreducible matrix criteria:

1. **Discrete-time Lyapunov and asymptotic stability**: topological definitions `Dynamics.IsDiscreteLyapunovStableIn`, `Dynamics.IsDiscreteLyapunovStable`, `Dynamics.IsDiscreteLocallyAsymptoticallyStableIn`, `Dynamics.IsDiscreteLocallyAsymptoticallyStable`, and `Dynamics.IsDiscreteGloballyAsymptoticallyStableIn`, accompanied by subset monotonicity, `T1Space` fixed-point necessity, homeomorphism conjugacy invariance, and `PseudoMetricSpace` / `SeminormedAddCommGroup` characterizations.
2. **Cushing–Zhou irreducible strict subinvariance spectral criterion**: if an irreducible real matrix `A` satisfies `A *ᵥ v ≤ γ • v` for a nonnegative vector `v` with strict inequality in at least one coordinate, then `Matrix.perronRoot A < γ` (`Matrix.perronRoot_lt_of_isIrreducible_mulVec_le_of_lt`), yielding `A.IsSchurStable` at `γ = 1` (`Matrix.isSchurStable_of_isIrreducible_mulVec_le_of_lt`).
3. **Nonlinear Schur linearization**: a fixed point `xstar` of `f : (ι → ℝ) → (ι → ℝ)` whose Fréchet derivative has a Schur-stable matrix `J` (in particular whenever `Matrix.perronRoot J < 1`) is locally exponentially contracting and locally asymptotically stable (`Dynamics.exists_norm_iterate_sub_le_of_isSchurStable`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isSchurStable`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_perronRoot_lt_one`).
4. **Nonnegative matrix comparison and supercritical Perron cone instability**: linear Schur upper bounds on the nonnegative orthant imply global asymptotic stability on `{x | ∀ i, 0 ≤ x i}` (`Dynamics.isDiscreteGloballyAsymptoticallyStableIn_nonneg_of_le_mulVec`), whereas local lower domination on the nonnegative orthant by `θ • A` with `A` irreducible, `1 < Matrix.perronRoot A`, and `(Matrix.perronRoot A)⁻¹ < θ` forces Lyapunov instability at `0` both relative to the nonnegative orthant and unconditionally (`Dynamics.not_isDiscreteLyapunovStableIn_nonneg_of_inv_perronRoot_lt`, `Dynamics.not_isDiscreteLyapunovStableIn_mulVec_of_tendsto_nhdsWithin`, `Dynamics.not_isDiscreteLyapunovStableIn_mulVec_of_continuousAt`).
5. **Nontrivial `Fin 2 → ℝ` witnesses**: explicit contracting and expanding maps on `Fin 2 → ℝ` witnessing non-vacuity and non-tautology of the discrete stability predicates.

**Main declarations**

- `Dynamics.IsDiscreteLyapunovStableIn`, `Dynamics.IsDiscreteLyapunovStable`, `Dynamics.IsDiscreteLocallyAsymptoticallyStableIn`, `Dynamics.IsDiscreteLocallyAsymptoticallyStable`, `Dynamics.IsDiscreteGloballyAsymptoticallyStableIn`.
- `Dynamics.IsDiscreteLyapunovStableIn.isFixedPt`, `Dynamics.isDiscreteLyapunovStableIn_homeomorph_iff`, `Dynamics.isDiscreteLyapunovStableIn_iff_dist`, `Dynamics.isDiscreteLyapunovStableIn_iff_norm`.
- `Matrix.isSchurStable_of_perronRoot_lt_one`, `Matrix.isSchurStable_iff_perronRoot_lt_one`, `Matrix.perronRoot_lt_of_isIrreducible_mulVec_le_of_lt`, `Matrix.perronRoot_lt_one_of_isIrreducible_mulVec_le_of_lt`, `Matrix.isSchurStable_of_isIrreducible_mulVec_le_of_lt`.
- `Dynamics.exists_norm_iterate_sub_le_of_hasFDerivAt_of_isSchurStable`, `Dynamics.exists_norm_iterate_sub_le_of_isSchurStable`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_hasFDerivAt_of_isSchurStable`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isSchurStable`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isSchurStable_toMatrix'`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_perronRoot_lt_one`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_isIrreducible_mulVec_le_of_lt`.
- `Dynamics.iterate_nonneg_and_le_pow_mulVec`, `Dynamics.isDiscreteGloballyAsymptoticallyStableIn_nonneg_of_le_mulVec`, `Dynamics.not_isDiscreteLyapunovStableIn_nonneg_of_inv_perronRoot_lt`, `Dynamics.not_isDiscreteLyapunovStable_of_inv_perronRoot_lt`, `Dynamics.not_isDiscreteLyapunovStableIn_mulVec_of_tendsto_nhdsWithin`, `Dynamics.not_isDiscreteLyapunovStableIn_mulVec_of_continuousAt`.
- `Dynamics.exists_isDiscreteLocallyAsymptoticallyStable_finTwo`, `Dynamics.exists_not_isDiscreteLyapunovStable_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Schur stability and Perron root &lt; 1 for nonnegative matrices, Collatz–Wielandt sub-invariance criteria, global orthant attraction under sublinear matrix domination, and Perron instability. (17 declarations; Li & Schneider 2002)
- *theorem, close match* — Topological conjugation invariance, metric/norm characterizations, and hierarchy of set-relative and global discrete Lyapunov and asymptotic stability predicates. (54 declarations; Hurt 1967)

**Sources**: [Li & Schneider 2002](https://doi.org/10.1007/s002850100132), *Applications of Perron-Frobenius theory to population dynamics*; [Hurt 1967](https://doi.org/10.1137/0704053), *Some Stability Theorems for Ordinary Difference Equations*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Stein-Adapted Inner-Product Norms, Ellipsoids, Contraction, and Operator Norms

`PaperLib.Dynamics.DifferenceEquation.SteinInnerNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/SteinInnerNorm.lean) · 45 public theorems · 4 definitions · 740 lines

Flags: 1 formalization caveat

This module develops quadratic inner-product norms $\|x\|_P = \sqrt{x^\top P x}$ induced by positive-definite real matrices $P \in M_\iota(\mathbb{R})$, together with their open and closed ellipsoidal balls, induced operator norms, and strict contraction properties for Schur-stable matrices:

1. **Stein-adapted quadratic seminorm and norm** (`Matrix.steinInnerNorm`): nonnegativity, homogeneity, triangle and reverse triangle inequalities for positive-semidefinite $P$, continuity, coincidence with the Euclidean $\ell^2$ norm at $P = I$, and norm equivalence with both the Euclidean and supremum norms on $\mathbb{R}^\iota$ when $P$ is positive definite.
2. **Ellipsoidal balls** (`Matrix.steinInnerBall`, `Matrix.steinInnerClosedBall`): openness, closedness, compactness for positive-definite $P$, convexity over $\mathbb{R}$ for positive-semidefinite $P$, and exact topological interior $\mathrm{int}(\overline{B}_P(x_0, \delta)) = B_P(x_0, \delta)$ for $\delta > 0$.
3. **Stein contraction and induced operator norm** (`Matrix.IsSchurStable.exists_steinInnerNorm_contraction`, `Matrix.steinOpNorm`, `Matrix.IsSchurStable.steinOpNorm_lt_one`): strict contraction of a Schur-stable matrix $A$ in the Stein series norm $P = \sum_{k=0}^\infty (A^\top)^k A^k$, basic normed-algebra properties of `Matrix.steinOpNorm`, equivalence with the canonical operator norm on $(\mathbb{R}^\iota, \|\cdot\|_\infty)$, continuity, and strict operator contraction $\|A\|_P < 1$.
4. **Domain-authentic witness**: `Matrix.steinOpNorm_half_one_finTwo_lt_one` certifying strict Stein operator contraction for $\frac{1}{2} I_2$.

**Main declarations**

- `Matrix.steinInnerNorm`, `Matrix.steinInnerNorm_def`, `Matrix.steinInnerNorm_nonneg`, `Matrix.steinInnerNorm_zero`, `Matrix.steinInnerNorm_neg`, `Matrix.steinInnerNorm_smul`, `Matrix.steinInnerNorm_sub_comm`, `Matrix.steinInnerNorm_sq`, `Matrix.steinInnerNorm_pos_of_ne_zero`, `Matrix.steinInnerNorm_eq_zero_iff`, `Matrix.steinInnerNorm_add_le`, `Matrix.steinInnerNorm_sub_le`, `Matrix.abs_steinInnerNorm_sub_le`, `Matrix.continuous_steinInnerNorm`, `Matrix.steinInnerNorm_one`, `Matrix.exists_steinInnerNorm_equiv_euclidean`, `Matrix.exists_steinInnerNorm_equiv_norm`.
- `Matrix.steinInnerBall`, `Matrix.steinInnerClosedBall`, `Matrix.isOpen_steinInnerBall`, `Matrix.isClosed_steinInnerClosedBall`, `Matrix.isCompact_steinInnerClosedBall`, `Matrix.convex_steinInnerBall`, `Matrix.convex_steinInnerClosedBall`, `Matrix.interior_steinInnerClosedBall`.
- `Matrix.IsSchurStable.exists_steinInnerNorm_contraction`, `Matrix.steinOpNorm`, `Matrix.steinInnerNorm_mulVec_le`, `Matrix.steinOpNorm_le_of_forall`, `Matrix.steinOpNorm_le_iff`, `Matrix.steinOpNorm_add_le`, `Matrix.steinOpNorm_smul`, `Matrix.steinOpNorm_mul_le`, `Matrix.steinOpNorm_one_le`, `Matrix.steinOpNorm_one`, `Matrix.steinOpNorm_pow_le`, `Matrix.steinOpNorm_eq_zero_iff`, `Matrix.exists_steinOpNorm_equiv_opNorm`, `Matrix.continuous_steinOpNorm`, `Matrix.IsSchurStable.steinOpNorm_lt_one`, `Matrix.steinOpNorm_half_one_finTwo_lt_one`.

**Literature-linked results**

- *theorem, exact match* — Norm axioms, equivalence with Euclidean/ambient norms, submultiplicativity of the induced Stein operator norm, and strict contraction ‖A‖_P &lt; 1 for every Schur-stable matrix via Stein's Lyapunov equation. (45 declarations; Stein 1952)

**Sources**: [Stein 1952](https://doi.org/10.6028/jres.048.010), *Some general theorems on iterants*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Taylor Normal-Form Estimates and Cubic Complex Reduction

`PaperLib.Dynamics.DifferenceEquation.TaylorNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DifferenceEquation/TaylorNormalForm.lean) · 15 public theorems · 4 definitions · 862 lines

This module provides reusable quantitative estimates for local normal-form reductions near an equilibrium of a planar or Banach-space map:

- `Dynamics.norm_equivRealProdCLM_le`, `Dynamics.norm_equivRealProdCLM_symm_le`, and `Dynamics.half_norm_le_equivRealProdCLM`: sharp norm comparison constants between `ℂ` and `ℝ × ℝ` equipped with the product max-norm.
- `Dynamics.norm_fourPoint_deg2`, `Dynamics.norm_fourPoint_deg3`, `Dynamics.polyH23`, `Dynamics.polyH23_fourPoint`, and `Dynamics.polyH23_lip`: four-point difference and Lipschitz estimates for quadratic and cubic polynomials in `z` and `z̄`.
- `Dynamics.iteratedFDeriv_three_symm`, `Dynamics.mvt_step_zero`, `Dynamics.mvt_quartic_remainder`, and `Dynamics.iteratedFDeriv_cubic_taylor`: symmetry and fourth-order Taylor remainder bounds via iterated mean-value estimates and derivative calculations for symmetric multilinear cubic Taylor polynomials.
- `Dynamics.near_identity_cubic_inverse` and `Dynamics.ns_cubic_normalForm_re_lyapunov`: Banach-contraction inversion of near-identity cubic changes of coordinates and the algebraic first Lyapunov coefficient identity under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_equivRealProdCLM_le`, `norm_equivRealProdCLM_symm_le`, `half_norm_le_equivRealProdCLM`, `norm_fourPoint_deg2`, `norm_fourPoint_deg3`, `polyH23`, `polyH23_def`, `polyH23_zero`, `polyH23_fourPoint`, `polyH23_lip`, `iteratedFDeriv_three_symm`, `mvt_step_zero`, `mvt_quartic_remainder`, `iteratedFDeriv_cubic_taylor`, `near_identity_cubic_inverse`, `ns_cubic_normalForm_re_lyapunov`

**Literature-linked results**

- *theorem, close match* — Third-order symmetric Fréchet Taylor expansion with quartic remainder, four-point polarization bounds, and local C^4 inverse of near-identity polynomial transformations. (14 declarations; Kuznetsov 2004)
- *theorem, exact match* — Invariance of Re(c_1 / λ_0) matching the cubic normal-form resonant coefficient to the explicit Neimark–Sacker first Lyapunov coefficient. (1 declaration; Wan 1978)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Wan 1978](https://doi.org/10.1137/0134013), *Computation of the Stability Condition for the Hopf Bifurcation of Diffeomorphisms on R^2*; [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*


