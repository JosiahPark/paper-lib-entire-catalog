# Variational SPDE

Area `PaperLib.Probability.VariationalSPDE` of DeepMind's PaperLib: 49 modules, 714 public theorems, 65 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CylindricalAlgebra` | 21 | Cylindrical Hilbert–Schmidt Wiener Integrals: Uniqueness, Martingale Property, and Linearity |
| `CylindricalBdg` | 12 | Burkholder–Davis–Gundy $L^1$ Bound for Cylindrical Wiener Integrals |
| `CylindricalBdgLp` | 5 | Da Prato–Zabczyk $L^p$ Moment Inequality for Cylindrical Wiener Integrals |
| `CylindricalCalculus` | 6 | Cylindrical Stochastic Calculus: Quadratic Variation, BDG-$1$, and Inner Integrals |
| `CylindricalDensity` | 6 | Density of Elementary Cylindrical Integrands and Hilbert-Space Doob Maximal Bound |
| `CylindricalElem` | 19 | Elementary Cylindrical Integrals, Grid Merging, and Doob $L^2$ Bound |
| `CylindricalExistence` | 6 | Existence of Cylindrical Hilbert–Schmidt Wiener Integrals |
| `CylindricalGrid` | 12 | Cylindrical Elementary Integrand Grid Refinement and Martingale Structure |
| `CylindricalInner` | 4 | Cylindrical Scalar Inner Stochastic Integrals |
| `CylindricalIntegral` | 48 | Normal Cylindrical Brownian Motions, Progressive Processes, and Hilbert–Schmidt Step Integrals |
| `CylindricalIto` | 3 | Hilbert-Space Itô Squared-Norm Formula for Cylindrical SPDEs |
| `CylindricalNoise` | 55 | Cylindrical Brownian Families and Hilbert–Schmidt Stochastic Integrals |
| `CylindricalQuadVar` | 3 | Cylindrical Quadratic Variation |
| `CylindricalSmoothIto` | 1 | Smoothed Itô $L^p$ Moment Inequality for Bounded Cylindrical Wiener Integrals |
| `CylindricalStepApprox` | 1 | Elementary Step Approximation of Strongly Progressive Hilbert–Schmidt Integrands |
| `CylindricalStop` | 10 | First Hitting Times and Stopped Cylindrical Wiener Integrals |
| `CylindricalWiener` | 12 | Cylindrical Hilbert–Schmidt Wiener Integral Existence and Calculus |
| `DifferenceEnergy` | 1 | Two-Solution Variational Itô Difference Energy Identity |
| `EnergyStability` | 16 | Variational SPDE Energy Bounds, Two-Solution Stability, and the Sublinear Bridge |
| `ExpSmooth` | 18 | Causal Exponential Smoothing and Full-Measure Sequence Extraction |
| `GalerkinApriori` | 11 | Uniform-in-`n` Galerkin A Priori Estimates and Product-Measure Helpers |
| `GalerkinBasis` | 64 | Nested Galerkin Bases, Operator Continuity, and Product Tent Mollification |
| `GalerkinEnergy` | 7 | Uniform Energy Bounds and Stopped Uniqueness for Cut-Off Galerkin SDEs |
| `GalerkinInvariant` | 42 | Faedo–Galerkin Projections and Weak-Limit Minty Identification |
| `GalerkinLimit` | 4 | Mollified Galerkin Weak-Limit Extraction |
| `GalerkinMinty` | 1 | Mollified Galerkin Exponential Minty Inequality |
| `GalerkinMollify` | 12 | Regularized Mollified and Radially Cut-Off Galerkin Coefficients |
| `GalerkinPicard` | 1 | Globally Lipschitz Hilbert-Space SDEs via Picard Iteration |
| `GalerkinSde` | 1 | Exact Finite-Dimensional Galerkin SDE Solutions |
| `GalerkinTruncated` | 1 | Untruncated Mollified Galerkin SDE Solutions via Radial Cutoffs and Localization |
| `ItoEnergy` | 38 | Exponentially Weighted Itô Energy Calculus, Uniqueness, and Dissipativity |
| `MonotoneCoercive` | 90 | Gelfand Triples, Hemicontinuity, and Krylov–Rozovskii–Liu–Röckner Operators |
| `ProgressiveMeasure` | 27 | Progressive Measures, Pettis Measurability, and Hilbert–Schmidt Weak Compactness |
| `ProgressiveWeak` | 6 | Progressive-Preserving Weak Compactness and Hilbert Semimartingale `S^2` Upgrade |
| `ReflexiveCompactness` | 2 | Reflexive Bochner Weak Sequential Compactness |
| `Solution` | 66 | Cylindrical Stochastic Integrals and Variational SPDE Solutions |
| `SteklovDrift` | 8 | Deterministic Steklov Averaging Limits for Variational SPDE Drift Terms |
| `SteklovInner` | 2 | Steklov Inner-Product Wiener Integral Convergence in Measure |
| `SteklovLimits` | 1 | Steklov Drift-Square Convergence in Measure |
| `SteklovMoments` | 11 | Steklov Moment, Fubini, and Elementary Integral Bounds |
| `SteklovQuadVar` | 1 | Steklov Quadratic-Variation Convergence in `L¹` |
| `VariationalExistence` | 3 | Infinite-Dimensional Minty Monotonicity and Variational SPDE Existence |
| `VariationalGalerkin` | 1 | Infinite-Dimensional Galerkin Weak Limit for Variational SPDEs |
| `VariationalIto` | 2 | Krylov–Rozovskii Variational Itô Formula |
| `VariationalItoPrep` | 10 | Stochastic Preparatory Tools for the Variational Itô Formula |
| `VariationalItoSmooth` | 10 | Exponentially Smoothed Approximations for the Variational Itô Formula |
| `VariationalItoSubseq` | 4 | Split BDG Bound and Diagonal Subsequence for the Variational Itô Formula |
| `VariationalProj` | 12 | Galerkin Projection, Hilbert–Schmidt, and Weak-Limit Helper Lemmas |
| `WellPosedness` | 17 | Krylov–Rozovskii and Liu–Röckner Variational SPDE Well-Posedness |

### Cylindrical Hilbert–Schmidt Wiener Integrals: Uniqueness, Martingale Property, and Linearity

`PaperLib.Probability.VariationalSPDE.CylindricalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalAlgebra.lean) · 21 public theorems · 0 definitions · 1,168 lines

This module establishes the algebraic and martingale calculus of cylindrical Hilbert–Schmidt Wiener integrals on `[0, T]`:

- `IsCylindricalHSWienerIntegral.congr_process_ae`: transfer along `P`-a.e. pointwise equality.
- `IsCylindricalHSWienerIntegral.ae_eq_eval` and `.ae_forall_eq`: uniqueness up to indistinguishability on `[0, T]`.
- `IsCylindricalHSWienerIntegral.martingale_min`: stopping at `T` yields an `ℱ`-martingale.
- `IsCylindricalHSWienerIntegral.integral_norm_sub_sq_eq`: increment Itô isometry on `[s, t]`.
- `IsCylindricalHSWienerIntegral.add`, `.comp_clm`, `.smul`, `.neg`, `.sub`, `.finset_sum`: linearity and left composition with bounded linear operators.
- `IsCylindricalHSWienerIntegral.inner_sub_ae_eq`: pulling a bounded `ℱ a`-measurable inner product outside a cylindrical Wiener integral over `(a, b] ⊆ [0, T]`.

**Public declarations** (extracted from source; the module docstring lists none)

`sub_min_eq_sub_max_min`, `Ioc_max_min_eq_inter`, `norm_innerSL_le`, `ae_eq_of_tendsto_integral_norm_sq_sub`, `tendsto_setIntegral_norm_sq_of_tendsto_L2`, `integrable_setIntegral_Icc_le`, `integrable_hs_sub_step_norm_sq`, `integral_hs_diff_Icc_le`, `exists_common_refined_cylindricalElem`, `IsCylindricalHSWienerIntegral.congr_process_ae`, `IsCylindricalHSWienerIntegral.ae_eq_eval`, `IsCylindricalHSWienerIntegral.ae_forall_eq`, `IsCylindricalHSWienerIntegral.martingale_min`, `IsCylindricalHSWienerIntegral.integral_norm_sub_sq_eq`, `IsCylindricalHSWienerIntegral.add`, `IsCylindricalHSWienerIntegral.comp_clm`, `IsCylindricalHSWienerIntegral.smul`, `IsCylindricalHSWienerIntegral.neg`, `IsCylindricalHSWienerIntegral.sub`, `IsCylindricalHSWienerIntegral.finset_sum`, `IsCylindricalHSWienerIntegral.inner_sub_ae_eq`

**Literature-linked results**

- *theorem, close match* — Common grid refinements, linearity, and L2 limit-uniqueness lemmas for elementary cylindrical stochastic integrals. (21 declarations; Krylov & Rozovskii 1981; van Neerven, Veraar & Weis 2008)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [van Neerven, Veraar & Weis 2008](https://doi.org/10.1016/j.jfa.2008.03.015), *Stochastic evolution equations in UMD Banach spaces*


### Burkholder–Davis–Gundy $L^1$ Bound for Cylindrical Wiener Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalBdg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalBdg.lean) · 12 public theorems · 0 definitions · 818 lines

Builds on `ProbabilityTheory.IsCylindricalHSWienerIntegral` to establish:

1. **Progressive & supremum regularity helpers**: `[0, t]`-integrals of strongly progressive processes are `ℱ t`-strongly measurable (`IsStronglyProgressiveOn.stronglyMeasurable_setIntegral_Icc`), together with compact-`Iic` supremum bounds and integrability helpers.
2. **Finite-grid stopped Wiener integrals**: stopping a cylindrical Wiener integral `I` at a finite-grid stopping time `τ` preserves the Wiener-integral representation and satisfies `E[sup_{s ≤ T} ‖I_{s ∧ τ}‖^2] ≤ 4 E[∫_0^τ ‖Φ_s‖_HS^2 ds]` (`IsCylindricalHSWienerIntegral.integral_sq_sSup_stopped_grid_le`).
3. **Elementary $p = 1$ BDG inequality**: dyadic hitting times yield Lenglart's tail inequality and, by layer-cake integration, `E[sup_{t ≤ T} ‖I_t‖] ≤ 9 E[(∫_0^T ‖Φ_s‖_HS^2 ds)^{1/2}]` (`IsCylindricalHSWienerIntegral.integral_sSup_norm_le_bdg`).

**Public declarations** (extracted from source; the module docstring lists none)

`bddAbove_norm_image_Iic`, `bddAbove_abs_image_Iic`, `norm_le_sSup_image_Iic`, `abs_le_sSup_image_Iic`, `measurable_sSup_abs_image_Iic`, `isStronglyProgressiveOn_of_continuousOn`, `IsStronglyProgressiveOn.stronglyMeasurable_setIntegral_Icc`, `integrable_sqrt_of_integrable`, `integrable_sSup_abs_sub`, `measurableSet_eq_grid_of_stop`, `IsCylindricalHSWienerIntegral.integral_sq_sSup_stopped_grid_le`, `IsCylindricalHSWienerIntegral.integral_sSup_norm_le_bdg`

**Literature-linked results**

- *theorem, close match* — Burkholder-Davis-Gundy maximal L1 norm bounds for stopped dyadic and continuous Hilbert-space cylindrical martingales. (12 declarations; Burkholder 1973; Krylov & Rozovskii 1981)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*


### Da Prato–Zabczyk $L^p$ Moment Inequality for Cylindrical Wiener Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalBdgLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalBdgLp.lean) · 5 public theorems · 0 definitions · 786 lines

Builds on `ProbabilityTheory.integral_norm_rpow_le_setIntegral_of_bounded` via first-hitting-time localization, Young absorption, and Fatou's lemma to establish the Da Prato–Zabczyk $L^p$ moment inequality for $p \ge 2$ on a separable complete real Hilbert driver space `U` and a complete real Hilbert target space `H`:

**Main declarations**

- `ProbabilityTheory.integral_setIntegral_hilbertSchmidtNorm_rpow_swap`: Fubini exchange of expectation and time integral for `‖Φ s ω‖_HS ^ p` on `Ioc a b`.
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.memLp_and_integral_norm_sub_rpow_le`: increment Da Prato–Zabczyk $L^p$ membership and moment bound on `[a, b] ⊆ [0, T]` for `2 ≤ p`.
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.memLp_and_integral_norm_rpow_le`: Da Prato–Zabczyk $L^p$ membership and moment bound on `[0, t] ⊆ [0, T]` for `2 ≤ p`.
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.integral_norm_sub_rpow_le_setIntegral`: Fubini-swapped increment $L^p$ moment bound on `Ioc a b`.
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.integral_norm_rpow_le_setIntegral`: Fubini-swapped `[0, t]` $L^p$ moment bound on `Icc 0 t`.

**Literature-linked results**

- *theorem, close match* — Higher-moment Lp bounds for Hilbert-Schmidt cylindrical stochastic integrals in terms of integrated Hilbert-Schmidt norms. (5 declarations; Burkholder 1973; van Neerven, Veraar & Weis 2008)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*; [van Neerven, Veraar & Weis 2008](https://doi.org/10.1016/j.jfa.2008.03.015), *Stochastic evolution equations in UMD Banach spaces*


### Cylindrical Stochastic Calculus: Quadratic Variation, BDG-$1$, and Inner Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalCalculus.lean) · 6 public theorems · 0 definitions · 1,402 lines

This module completes the stochastic calculus for cylindrical Hilbert–Schmidt Wiener integrals on `[0, T]`:

1. **Scalar quadratic variation martingale**: `IsCylindricalHSWienerIntegral.martingale_sq_sub_energy` constructs a continuous, monotone, adapted process `Q` agreeing a.s. with `∫_0^{min t T} ‖Φ_s‖_HS^2 ds` such that `I (min t T) ^ 2 - Q t` is an `ℱ`-martingale.
2. **Burkholder–Davis–Gundy $p = 1$ maximal inequality**: `IsCylindricalHSWienerIntegral.integral_sSup_abs_le` establishes `E[sup_{t ≤ T} |I_t|] ≤ 9 E[(∫_0^T ‖Φ_s‖_HS^2 ds)^{1/2}]` via hitting times, continuous-time optional stopping, Doob's $L^2$ maximal inequality, and the layer-cake formula.
3. **Existence of cylindrical scalar inner stochastic integrals**: `exists_isCylindricalInnerIntegral` constructs `M_t = ∫_0^t ⟪X_s, Φ_s dW_s⟫_H` satisfying `IsCylindricalInnerIntegral` via radial ball clamping and BDG-$1$ Cauchy convergence.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_clampBall_le_norm`, `norm_clampBall_le_radius`, `clampBall_eq_self_of_norm_le`, `IsCylindricalHSWienerIntegral.martingale_sq_sub_energy`, `IsCylindricalHSWienerIntegral.integral_sSup_abs_le`, `exists_isCylindricalInnerIntegral`

**Literature-linked results**

- *theorem, close match* — Ball-clamping localization estimates and existence of scalar cylindrical inner stochastic integrals via BDG maximal control. (6 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Density of Elementary Cylindrical Integrands and Hilbert-Space Doob Maximal Bound

`PaperLib.Probability.VariationalSPDE.CylindricalDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalDensity.lean) · 6 public theorems · 1 definitions · 1,166 lines

This module establishes two core ingredients for cylindrical stochastic calculus:

1. $L^2([0, T] \times \Omega; L_2(U, H))$ density of uniformly bounded, strictly-increasing-grid elementary cylindrical integrands (`ProbabilityTheory.exists_hsStepApprox_tendsto`).
2. Continuous-time Doob $L^2$ maximal inequality on `[0, T]` for Banach/Hilbert-valued continuous martingales (`ProbabilityTheory.memLp_and_integral_sq_sSup_norm_Iic_le`).

**Main declarations**

- `ProbabilityTheory.hsStepApprox_isStronglyProgressiveOn`, `ProbabilityTheory.exists_hsStepApprox_tendsto`
- `ProbabilityTheory.martingale_comp_min_const`, `ProbabilityTheory.integral_norm_sq_eq_toReal_eLpNorm_sq`, `ProbabilityTheory.abs_sq_sub_sq_le_young`, `ProbabilityTheory.memLp_and_integral_sq_sSup_norm_Iic_le`

**Literature-linked results**

- *theorem, close match* — Strong progressive measurability and L2 density of finite-mode step approximants for Hilbert-Schmidt integrands. (6 declarations; Krylov & Rozovskii 1981; Dawson 1975)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Dawson 1975](https://doi.org/10.1016/0047-259x(75)90054-8), *Stochastic evolution equations and related measure processes*


### Elementary Cylindrical Integrals, Grid Merging, and Doob $L^2$ Bound

`PaperLib.Probability.VariationalSPDE.CylindricalElem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalElem.lean) · 19 public theorems · 0 definitions · 1,153 lines

Foundation for cylindrical Hilbert–Schmidt Wiener integration on a separable complete Hilbert space `U` and complete Hilbert target space `H`:

- `ProbabilityTheory.countable_of_hBasis`: any Hilbert basis of a separable Hilbert space has a countable index type.
- `ProbabilityTheory.memLp_and_integral_sq_sSup_norm_Iic_le_of_martingale`: continuous-time Banach Doob $L^2$ maximal inequality on `[0, T]` via dyadic grids.
- `ProbabilityTheory.hilbertSchmidtNorm_add_le`, `hilbertSchmidtNorm_add_sq_le`, `hilbertSchmidtNorm_sub_sq_le`: Hilbert–Schmidt triangle inequalities.
- `ProbabilityTheory.IsCylindricalPreBrownian.integral_norm_sub_sq_cylindricalElemIntegral`: difference Itô isometry for elementary cylindrical integrals on arbitrary grids and mode sets.
- `ProbabilityTheory.IsNormalCylindricalBrownian.martingale_cylindricalElemIntegral_min`: continuous-time martingale property of stopped elementary cylindrical integrals.

**Public declarations** (extracted from source; the module docstring lists none)

`countable_of_hBasis`, `memLp_and_integral_sq_sSup_norm_Iic_le_of_martingale`, `hilbertSchmidtNorm_add_le`, `hilbertSchmidtNorm_add_sq_le`, `hilbertSchmidtNorm_sub_sq_le`, `finiteRank_apply_of_mem`, `finiteRank_apply_of_notMem`, `finiteRank_isHilbertSchmidt`, `hsStepApprox_isHilbertSchmidt`, `isStronglyProgressiveOn_hilbertSchmidtNorm_sq`, `hsStepApprox_apply_of_notMem`, `integrableOn_hilbertSchmidtNorm_sq_hsStepApprox`, `IsCylindricalPreBrownian.memLp_and_integral_cylindricalElemIntegral_min`, `refine_elem_grid`, `exists_merged_grid`, `integrable_hsStepApprox_sub_sq`, `integrable_hs_sub_stepApprox`, `IsCylindricalPreBrownian.integral_norm_sub_sq_cylindricalElemIntegral`, `IsNormalCylindricalBrownian.martingale_cylindricalElemIntegral_min`

**Literature-linked results**

- *theorem, close match* — Finite-rank Hilbert-Schmidt operator projections, step-approximant norm bounds, and Doob L2 maximal estimates. (19 declarations; Krylov & Rozovskii 1981; Dawson 1975)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Dawson 1975](https://doi.org/10.1016/0047-259x(75)90054-8), *Stochastic evolution equations and related measure processes*


### Existence of Cylindrical Hilbert–Schmidt Wiener Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalExistence.lean) · 6 public theorems · 0 definitions · 735 lines

This module provides reusable integrability helpers for squared Hilbert–Schmidt norms of progressive processes and constructs the continuous $L^2$ martingale cylindrical Hilbert–Schmidt Wiener integral on `[0, T]` (`ProbabilityTheory.exists_isCylindricalHSWienerIntegral_martingale`, `ProbabilityTheory.exists_isCylindricalHSWienerIntegral`).

**Main declarations**

- `ProbabilityTheory.abs_hilbertSchmidtNorm_sub_le`, `ProbabilityTheory.integrable_setIntegral_Icc_of_isStronglyProgressiveOn`, `ProbabilityTheory.integrable_hsStepApprox_norm_sq`, `ProbabilityTheory.integrable_hs_diff_norm_sq`
- `ProbabilityTheory.exists_isCylindricalHSWienerIntegral_martingale`, `ProbabilityTheory.exists_isCylindricalHSWienerIntegral`

**Literature-linked results**

- *theorem, close match* — Completion of elementary stochastic integrals to construct continuous square-integrable martingale Hilbert-Schmidt Wiener integrals. (6 declarations; Krylov & Rozovskii 1981; van Neerven, Veraar & Weis 2008)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [van Neerven, Veraar & Weis 2008](https://doi.org/10.1016/j.jfa.2008.03.015), *Stochastic evolution equations in UMD Banach spaces*


### Cylindrical Elementary Integrand Grid Refinement and Martingale Structure

`PaperLib.Probability.VariationalSPDE.CylindricalGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalGrid.lean) · 12 public theorems · 0 definitions · 638 lines

This module provides countable Hilbert-basis utilities, finite-rank Hilbert–Schmidt algebra, common grid refinement, exact difference Itô isometry, and continuous-time martingale structure for elementary cylindrical integrands.

**Main declarations**

- `ProbabilityTheory.countable_of_hilbertBasis`, `ProbabilityTheory.exists_finset_exhaustion`, `ProbabilityTheory.clm_eq_of_hilbertBasis`, `ProbabilityTheory.finiteRank_apply_hilbertBasis`, `ProbabilityTheory.isHilbertSchmidt_finiteRank`, `ProbabilityTheory.isHilbertSchmidt_hsStepApprox`, `ProbabilityTheory.hilbertSchmidtNorm_sq_sub_le_two_mul`: countable Hilbert-basis and finite-rank Hilbert–Schmidt helpers.
- `ProbabilityTheory.exists_refined_cylindricalElem`, `ProbabilityTheory.integral_norm_sq_cylindricalElemIntegral_sub_eq`, `ProbabilityTheory.memLp_cylindricalElemIntegral_min`, `ProbabilityTheory.martingale_cylindricalElemIntegral_min`: common grid refinement, exact difference Itô isometry, and martingale property for elementary cylindrical integrals.
- `ProbabilityTheory.hs_norm_sq_isStronglyProgressiveOn`: strong progressiveness of the squared Hilbert–Schmidt norm.

**Literature-linked results**

- *theorem, close match* — Countable Hilbert-basis exhaustions, time-grid refinements, and exact L2 isometry for stopped elementary cylindrical integrals. (12 declarations; Krylov & Rozovskii 1981; Dawson 1975)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Dawson 1975](https://doi.org/10.1016/0047-259x(75)90054-8), *Stochastic evolution equations and related measure processes*


### Cylindrical Scalar Inner Stochastic Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalInner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalInner.lean) · 4 public theorems · 0 definitions · 761 lines

Builds on `ProbabilityTheory.IsCylindricalHSWienerIntegral` and the elementary $p = 1$ BDG bound (`CylindricalBdg`) to establish unconditional existence, indistinguishability uniqueness, and the $p = 1$ Burkholder–Davis–Gundy inequality for cylindrical scalar inner stochastic integrals `M_t = ∫_0^t ⟪X_s, Φ_s dW_s⟫_H`:

1. `IsNormalCylindricalBrownian.exists_isCylindricalInnerIntegral`: existence via radial ball clamping, $p = 1$ BDG Cauchy bounds, fast-subsequence Borel–Cantelli uniform convergence, and Fatou's lemma.
2. `IsCylindricalInnerIntegral.ae_forall_eq`: pathwise indistinguishability on `[0, T]`.
3. `IsCylindricalInnerIntegral.integral_sSup_abs_le_bdg`: `E[sup_{t ≤ T} |M_t|] ≤ 9 E[(sup_{t ≤ T} ‖X_t‖) (∫_0^T ‖Φ_s‖_HS^2 ds)^{1/2}]`.

**Public declarations** (extracted from source; the module docstring lists none)

`integrable_sSup_mul_sqrt_hs`, `IsNormalCylindricalBrownian.exists_isCylindricalInnerIntegral`, `IsCylindricalInnerIntegral.ae_forall_eq`, `IsCylindricalInnerIntegral.integral_sSup_abs_le_bdg`

**Literature-linked results**

- *theorem, close match* — Existence, almost-everywhere path uniqueness, and BDG supremum bounds for scalar cylindrical inner stochastic integrals. (4 declarations; Krylov & Rozovskii 1981; Burkholder 1973)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*


### Normal Cylindrical Brownian Motions, Progressive Processes, and Hilbert–Schmidt Step Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalIntegral.lean) · 48 public theorems · 5 definitions · 1,008 lines

Flags: 1 formalization caveat

Foundational probabilistic infrastructure for variational stochastic partial differential equations directly on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers in `ProbabilityTheory`:

1. **Normal cylindrical Brownian motions (`ProbabilityTheory.IsNormalCylindricalBrownian`)**: probability-measure cylindrical pre-Brownian families with continuous paths, mutually independent coordinate paths, ambient $\mathcal{F}_0$-null completeness, and right-continuous filtrations, plus stability under ambient null augmentation and right-continuous enlargement and unconditional realization in arbitrary universe.
2. **Strong progressivity on $[0, T]$ and continuous sup-moment processes (`ProbabilityTheory.IsStronglyProgressiveOn`, `ProbabilityTheory.HasContinuousSupMoment`)**: finite-horizon progressive measurability with algebraic closure, indicator measurability, and Carathéodory composition, plus continuous $L^p$ running-supremum processes, expected-energy continuity, Fubini energy swap, and product-$L^p$ membership.
3. **Radial ball clamping and Hilbert–Schmidt step approximants (`ProbabilityTheory.clampBall`, `ProbabilityTheory.hsStepApprox`)**: continuous radial ball retraction and piecewise-constant finite-mode operator approximants with exact squared Hilbert–Schmidt integral identity.

**Main declarations**

- `ProbabilityTheory.IsNormalCylindricalBrownian`, `ProbabilityTheory.IsCylindricalPreBrownian.ambientNullAugmentation`, `ProbabilityTheory.IsCylindricalPreBrownian.rightCont`, `ProbabilityTheory.exists_isNormalCylindricalBrownian`, `ProbabilityTheory.not_isNormalCylindricalBrownian_const_of_nontrivial`
- `ProbabilityTheory.IsStronglyProgressiveOn`, `ProbabilityTheory.IsStronglyProgressiveOn.comp_caratheodory`, `ProbabilityTheory.HasContinuousSupMoment`, `ProbabilityTheory.measurable_sSup_norm_image_Iic`, `ProbabilityTheory.continuousOn_integral_norm_sq_of_hasContinuousSupMoment`, `ProbabilityTheory.integral_setIntegral_norm_sq_swap_of_hasContinuousSupMoment`, `ProbabilityTheory.HasContinuousSupMoment.memLp_prod`
- `ProbabilityTheory.clampBall`, `ProbabilityTheory.norm_clampBall_le`, `ProbabilityTheory.continuous_clampBall`, `ProbabilityTheory.hsStepApprox`, `ProbabilityTheory.integral_hilbertSchmidtNorm_sq_hsStepApprox`

**Literature-linked results**

- *theorem, close match* — Normal cylindrical Brownian families, null-augmented right-continuous filtrations, strong progressive measurability, and step approximations. (48 declarations; Krylov & Rozovskii 1981; van Neerven, Veraar & Weis 2008)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [van Neerven, Veraar & Weis 2008](https://doi.org/10.1016/j.jfa.2008.03.015), *Stochastic evolution equations in UMD Banach spaces*


### Hilbert-Space Itô Squared-Norm Formula for Cylindrical SPDEs

`PaperLib.Probability.VariationalSPDE.CylindricalIto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalIto.lean) · 3 public theorems · 0 definitions · 1,173 lines

Builds on `CylindricalQuadVar` and `ItoEnergy` to establish the pathwise and expected Itô squared-norm identities for Hilbert-space semimartingales driven by a cylindrical Hilbert–Schmidt Wiener integral:

1. `ProbabilityTheory.ito_norm_sq_hilbert`: for `Y_t = Y_0 + ∫_0^t b_s ds + I_t` in `H`, `‖Y_t‖^2 = ‖Y_0‖^2 + 2 ∫_0^t ⟪b_s, Y_s⟫ ds + 2 M_t + ∫_0^t ‖Φ_s‖_HS^2 ds` on `[0, T]`.
2. `ProbabilityTheory.integral_norm_sq_hilbert`: expected squared-norm identity at every `t ≤ T`.
3. `ProbabilityTheory.integral_exp_neg_mul_norm_sq_hilbert`: constant-rate exponentially weighted expected Itô identity on `[0, T]`.

**Public declarations** (extracted from source; the module docstring lists none)

`ito_norm_sq_hilbert`, `integral_norm_sq_hilbert`, `integral_exp_neg_mul_norm_sq_hilbert`

**Literature-linked results**

- *theorem, close match* — Hilbert-space squared-norm Itô identity and expected exponentially discounted energy balance. (3 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Cylindrical Brownian Families and Hilbert–Schmidt Stochastic Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalNoise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalNoise.lean) · 55 public theorems · 6 definitions · 966 lines

This module develops cylindrical filtered pre-Brownian families, truncated operator-valued elementary stochastic integrals against orthonormal Hilbert bases, cross-mode and cross-time orthogonality, the finite-mode Itô isometry, Hilbert–Schmidt energy bounds, discrete Hilbert martingales with Doob $L^2$ maximal bounds, $Q^{1/2}$-coloring bounds, and separating witnesses.

**Main declarations**

- `ProbabilityTheory.IsCylindricalPreBrownian`, `IsCylindricalPreBrownian.isFilteredPreBrownianReal`, `IsCylindricalPreBrownian.comp_injective`: cylindrical filtered pre-Brownian families, coordinate projections, and injective restriction.
- `ProbabilityTheory.cylindricalElemIntegral`, `cylindricalElemIntegral_apply`, `cylindricalElemIntegral_zero`, `cylindricalElemIntegral_succ`, `cylindricalElemIntegral_empty`: truncated cylindrical elementary stochastic integrals in a real inner product space `H`.
- `IsCylindricalPreBrownian.integral_inner_smul_sub_eq_zero_of_ne`, `IsCylindricalPreBrownian.integral_inner_smul_sub_eq_zero_of_le`, `IsCylindricalPreBrownian.memLp_cylindricalElemIntegral`, `IsCylindricalPreBrownian.integral_cylindricalElemIntegral_eq_zero`, `IsCylindricalPreBrownian.integral_norm_sq_cylindricalElemIntegral`, `IsCylindricalPreBrownian.integral_norm_sq_cylindricalElemIntegral_le`, `ProbabilityTheory.isHilbertSchmidt_of_finite_hilbertBasis`, `IsCylindricalPreBrownian.integral_norm_sq_cylindricalElemIntegral_univ`: cross-mode and cross-time orthogonality, $L^2$ membership, zero mean, Itô isometry, and Hilbert–Schmidt bounds.
- `ProbabilityTheory.sampledFiltration`, `IsCylindricalPreBrownian.martingale_cylindricalElemIntegral`, `IsCylindricalPreBrownian.integral_sq_partialSups_cylindricalElemIntegral_le`, `IsCylindricalPreBrownian.integral_sq_partialSups_cylindricalElemIntegral_hs_le`, `ProbabilityTheory.hilbertSchmidtNorm_comp_left_le`, `ProbabilityTheory.isHilbertSchmidt_comp_and_hilbertSchmidtNorm_le`: sampled filtrations, the `H`-valued martingale property, Doob $L^2$ maximal bounds, and $Q^{1/2}$-coloring ideal bounds.
- `ProbabilityTheory.isCylindricalPreBrownian_const_of_unique`, `ProbabilityTheory.not_isCylindricalPreBrownian_const_of_nontrivial`, `ProbabilityTheory.exists_isCylindricalPreBrownian_fin_one`, `ProbabilityTheory.exists_isCylindricalPreBrownian_fin_two`, `ProbabilityTheory.exists_forall_isFilteredPreBrownianReal_and_not_isCylindricalPreBrownian`: single-mode lifting, two-mode duplicated separation, and unconditional concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Filtered cylindrical pre-Brownian motions, independent increments across orthogonal modes, and discrete elementary stochastic integrals. (55 declarations; Krylov & Rozovskii 1981; Dawson 1975)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Dawson 1975](https://doi.org/10.1016/0047-259x(75)90054-8), *Stochastic evolution equations and related measure processes*


### Cylindrical Quadratic Variation

`PaperLib.Probability.VariationalSPDE.CylindricalQuadVar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalQuadVar.lean) · 3 public theorems · 0 definitions · 1,499 lines

Builds on `CylindricalInner` to establish:

1. `IsCylindricalHSWienerIntegral.norm_sub_sq_eq`: increment Itô isometry `E[‖I_b - I_a‖^2] = E[∫_a^b ‖Φ_s‖_HS^2 ds]`.
2. `isCylindricalHSWienerIntegral_hsStepApprox`: elementary step integrands satisfy `IsCylindricalHSWienerIntegral`.
3. `IsCylindricalHSWienerIntegral.tendsto_dyadic_quadVar`: $L^1(P)$ convergence of dyadic quadratic variation `∑_{k < 2^m} ‖I(t_{k+1}) - I(t_k)‖^2` to `∫_0^t ‖Φ_s‖_HS^2 ds`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsCylindricalHSWienerIntegral.norm_sub_sq_eq`, `isCylindricalHSWienerIntegral_hsStepApprox`, `IsCylindricalHSWienerIntegral.tendsto_dyadic_quadVar`

**Literature-linked results**

- *theorem, close match* — Convergence of dyadic squared-increment sums to the integrated Hilbert-Schmidt norm for step approximants. (3 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Smoothed Itô $L^p$ Moment Inequality for Bounded Cylindrical Wiener Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalSmoothIto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalSmoothIto.lean) · 1 public theorems · 0 definitions · 1,244 lines

Establishes the smoothed power-function Taylor expansion and dyadic quadratic-variation approximation yielding the $L^p$ ($p > 2$) Itô differential moment inequality for uniformly bounded cylindrical Hilbert–Schmidt Wiener integrals on `[0, u] ⊆ [0, T]`:

**Main declarations**

- `ProbabilityTheory.integral_norm_rpow_le_setIntegral_of_bounded`: $L^p$ ($p > 2$) Itô moment inequality for uniformly bounded cylindrical Hilbert–Schmidt Wiener integrals.

**Literature-linked results**

- *theorem, close match* — Expected p-th power norm inequality for bounded Hilbert-space Itô processes. (1 declaration; Krylov & Rozovskii 1981; Burkholder 1973)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*


### Elementary Step Approximation of Strongly Progressive Hilbert–Schmidt Integrands

`PaperLib.Probability.VariationalSPDE.CylindricalStepApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalStepApprox.lean) · 1 public theorems · 1 definitions · 890 lines

Proves `ProbabilityTheory.IsNormalCylindricalBrownian.exists_hsStepApprox_tendsto`: every strongly progressive Hilbert–Schmidt integrand `Φ ∈ L^2([0, T] × Ω; L_2(U, H))` can be approximated in `L^2([0, T] × Ω; L_2(U, H))` by bounded finite-mode elementary step integrands `hsStepApprox` on monotone grids in `[0, T]`, using finite-mode projection, ball clamping, backward Steklov mollification (via Lebesgue differentiation), and uniform grid discretization.

**Public declarations** (extracted from source; the module docstring lists none)

`IsNormalCylindricalBrownian.exists_hsStepApprox_tendsto`

**Literature-linked results**

- *theorem, close match* — Approximation of strongly progressive Hilbert-Schmidt integrands in mean-square integrated norm by elementary step processes. (1 declaration; Krylov & Rozovskii 1981; van Neerven, Veraar & Weis 2008)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [van Neerven, Veraar & Weis 2008](https://doi.org/10.1016/j.jfa.2008.03.015), *Stochastic evolution equations in UMD Banach spaces*


### First Hitting Times and Stopped Cylindrical Wiener Integrals

`PaperLib.Probability.VariationalSPDE.CylindricalStop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalStop.lean) · 10 public theorems · 1 definitions · 701 lines

Provides stopping-time infrastructure for continuous Hilbert-space processes and cylindrical Hilbert–Schmidt Wiener integrals:

1. `ProbabilityTheory.firstHitTime` and its stopping-time measurability and pre-hit norm bounds.
2. `ProbabilityTheory.isStronglyProgressiveOn_indicator_le_stop`: strong progressivity of `1_{s ≤ τ ω} · Φ s ω` for any bounded `ℱ`-stopping time `τ ≤ T`.
3. `ProbabilityTheory.IsCylindricalHSWienerIntegral.stopped`: stopping a cylindrical Hilbert–Schmidt Wiener integral at an arbitrary bounded `ℱ`-stopping time `τ ≤ T`.

**Public declarations** (extracted from source; the module docstring lists none)

`firstHitTime`, `firstHitTime_le`, `firstHitTime_mem_of_continuousOn`, `firstHitTime_le_iff_of_lt`, `measurableSet_firstHitTime_le`, `norm_lt_of_lt_firstHitTime`, `norm_le_of_le_firstHitTime_of_pos`, `firstHitTime_eq_of_sSup_lt`, `measurableSet_min_stop_le`, `isStronglyProgressiveOn_indicator_le_stop`, `IsCylindricalHSWienerIntegral.stopped`

**Literature-linked results**

- *theorem, close match* — Capped norm-threshold hitting times, stopping-time measurability, and localization of cylindrical stochastic integrals. (10 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Cylindrical Hilbert–Schmidt Wiener Integral Existence and Calculus

`PaperLib.Probability.VariationalSPDE.CylindricalWiener` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/CylindricalWiener.lean) · 12 public theorems · 0 definitions · 1,376 lines

Existence, pathwise uniqueness, continuous-time martingale property, Doob $L^2$ maximal inequality, algebraic linearity, and adapted operator-indicator calculus for `ProbabilityTheory.IsCylindricalHSWienerIntegral` on a separable complete Hilbert driver space `U` and complete Hilbert target space `H`.

**Main declarations**

- `ProbabilityTheory.IsNormalCylindricalBrownian.exists_isCylindricalHSWienerIntegral`
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.of_ae_eq`
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.congr_integrand_ae`
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.ae_forall_eq_of_ae_eq`
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.mart_min`
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.integral_sq_sSup_norm_le`
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.wAdd`, `ProbabilityTheory.IsCylindricalHSWienerIntegral.wSmul`, `ProbabilityTheory.IsCylindricalHSWienerIntegral.wSub`
- `ProbabilityTheory.IsCylindricalHSWienerIntegral.indicator_Ioc_comp_left`, `ProbabilityTheory.IsCylindricalHSWienerIntegral.comp_left`, `ProbabilityTheory.IsCylindricalHSWienerIntegral.inner_const`

**Literature-linked results**

- *theorem, close match* — Existence, almost-everywhere integrand congruence, bounded linear operator commutation, and inner-product pairing for Hilbert-Schmidt Wiener integrals. (12 declarations; Krylov & Rozovskii 1981; van Neerven, Veraar & Weis 2008)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [van Neerven, Veraar & Weis 2008](https://doi.org/10.1016/j.jfa.2008.03.015), *Stochastic evolution equations in UMD Banach spaces*


### Two-Solution Variational Itô Difference Energy Identity

`PaperLib.Probability.VariationalSPDE.DifferenceEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/DifferenceEnergy.lean) · 1 public theorems · 0 definitions · 732 lines

This module proves the Krylov–Rozovskii / Liu–Röckner two-solution difference variational Itô energy identity `ProbabilityTheory.HasVariationalDifferenceEnergy` for any two solutions `(u₁, X₁)` and `(u₂, X₂)` of a coercive-monotone variational SPDE on a separable Gelfand triple:

- `ProbabilityTheory.IsVariationalSPDESolution.hasVariationalDifferenceEnergy_of_coerciveMonotone`: for any coercive-monotone admissible variational SPDE on `[0, T]` and any two variational solutions `(u₁, X₁)` and `(u₂, X₂)`, their difference satisfies `HasVariationalDifferenceEnergy`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsVariationalSPDESolution.hasVariationalDifferenceEnergy_of_coerciveMonotone`

**Literature-linked results**

- *theorem, close match* — Derivation of the pathwise two-solution variational difference energy identity for coercive monotone SPDE solutions. (1 declaration; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Variational SPDE Energy Bounds, Two-Solution Stability, and the Sublinear Bridge

`PaperLib.Probability.VariationalSPDE.EnergyStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/EnergyStability.lean) · 16 public theorems · 1 definitions · 937 lines

Under standard Lean axioms, a priori energy calculus, two-solution stability and uniqueness, and the sublinear dual-growth admissibility bridge for variational SPDEs on a Gelfand triple $V \hookrightarrow H \hookrightarrow V^*$:

1. **Product-$L^p$, expected variational Itô identity, and Grönwall a priori energy bounds**: Fubini compatibility, product-$L^p$ / $L^2$ regularity, expected Itô squared-norm balance, and coercivity + Grönwall bounds in $L^2(\Omega; H)$ and $L^p([0, T] \times \Omega; V)$.
2. **Two-solution difference energy, $L^2(\Omega; H)$ stability, and pathwise uniqueness**: `HasVariationalDifferenceEnergy`, monotonicity + Grönwall continuous dependence, $P$-indistinguishability of $X$, $(\mathrm{d}t|_{[0, T]} \otimes P)$-a.e. uniqueness of $u$, zero-at-origin realization, positive/negative witnesses, and a non-injectivity counterexample.
3. **Sublinear dual-growth and signed-coefficient admissibility bridge**: Banach–Alaoglu demicontinuity of $A$, Hilbert–Schmidt to operator-norm continuity of $B$, Carathéodory progressive composition, and signed-shift reduction to `IsCoerciveMonotoneVariationalSPDE`.

**Main declarations**

- `ProbabilityTheory.IsVariationalSPDESolution.ae_ae_eq_embed`, `ProbabilityTheory.IsVariationalSPDESolution.memLp_prod_u`, `ProbabilityTheory.IsVariationalSPDESolution.memLp_prod_X`, `ProbabilityTheory.IsVariationalSPDESolution.integral_norm_sq_eq`, `ProbabilityTheory.IsVariationalSPDESolution.integral_energy_le_gronwall`, `ProbabilityTheory.IsVariationalSPDESolution.integral_V_energy_le_gronwall`
- `ProbabilityTheory.HasVariationalDifferenceEnergy`, `ProbabilityTheory.hasVariationalDifferenceEnergy_def`, `ProbabilityTheory.hasVariationalDifferenceEnergy_iff`, `ProbabilityTheory.IsVariationalSPDESolution.continuous_dependence_norm_sq`, `ProbabilityTheory.IsVariationalSPDESolution.pathwise_unique_X`, `ProbabilityTheory.IsVariationalSPDESolution.ae_prod_unique_u`, `ProbabilityTheory.IsVariationalSPDESolution.hasVariationalDifferenceEnergy_zero_right`, `ProbabilityTheory.exists_hasVariationalDifferenceEnergy_nontrivial`, `ProbabilityTheory.not_hasVariationalDifferenceEnergy_zero_of_ne`, `ProbabilityTheory.exists_nonunique_u_of_not_injective_embed`
- `ProbabilityTheory.isCoerciveMonotoneVariationalSPDE_sublinear`

**Literature-linked results**

- *theorem, close match* — Mean energy Gronwall bounds, two-solution difference energy stability, and pathwise uniqueness for variational SPDE solutions. (16 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010; Ichikawa 1982)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*; [Ichikawa 1982](https://doi.org/10.1016/0022-247x(82)90041-5), *Stability of semilinear stochastic evolution equations*


### Causal Exponential Smoothing and Full-Measure Sequence Extraction

`PaperLib.Probability.VariationalSPDE.ExpSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/ExpSmooth.lean) · 18 public theorems · 1 definitions · 1,021 lines

Provides the deterministic real and Bochner-analytic building blocks for the Krylov–Rozovskii variational Itô formula (`VariationalIto.lean`):

1. Causal exponential smoothing `ProbabilityTheory.expSmooth` on `[0, T]`: factorization, continuity, 1D Fubini integral identities, `L^p` contraction, and `L^p` convergence as `λ → ∞`.
2. Pointwise full-measure sequence extraction `ProbabilityTheory.exists_seq_tendsto_mul_zero_of_integrableOn` for upgrading weak continuity plus a continuous energy identity to strong continuity in `H`.

**Public declarations** (extracted from source; the module docstring lists none)

`expSmooth`, `expSmooth_eq_factor`, `expSmooth_zero`, `integral_exp_mul_Icc`, `integral_exp_mul_right_Icc`, `expSmooth_const`, `integrableOn_exp_smul`, `integrableOn_exp_neg_smul`, `expSmooth_add`, `expSmooth_sub`, `map_expSmooth`, `continuousOn_expSmooth`, `integral_expSmooth_sub`, `expSmooth_setIntegral_real`, `norm_expSmooth_rpow_le`, `integral_norm_expSmooth_rpow_le`, `tendsto_expSmooth_of_continuous`, `tendsto_integral_norm_expSmooth_sub_rpow`, `exists_seq_tendsto_mul_zero_of_integrableOn`

**Literature-linked results**

- *theorem, close match* — Causal exponential convolution regularizers, strong Lp convergence as the smoothing rate tends to infinity, and differential identities. (18 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Uniform-in-`n` Galerkin A Priori Estimates and Product-Measure Helpers

`PaperLib.Probability.VariationalSPDE.GalerkinApriori` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinApriori.lean) · 11 public theorems · 0 definitions · 1,094 lines

Establishes uniform-in-`n` a priori energy, `L^p(V)`, `L^q(V*)`, and Hilbert–Schmidt bounds for exact finite-dimensional Galerkin SDE solutions on `H_n = galerkinHilbert ι d n`, together with Tonelli/Fubini swaps and `(prodAmbMeasure P T)`-a.e. conversion helpers reused across the Galerkin limit and variational existence proofs.

**Public declarations** (extracted from source; the module docstring lists none)

`continuousOn_setIntegral_Icc_nnreal_sde`, `integrableOn_inner_of_continuousOn_sde`, `integral_setIntegral_swap_abs`, `integrable_prodAmb_of_iterated_abs`, `galerkin_exp_apriori_bounds`, `ae_ae_of_ae_prodAmbMeasure`, `ae_prodAmbMeasure_of_ae_ae`, `ae_eq_of_forall_setIntegral_inner_onb`, `integrable_inner_of_memLp_two`, `ae_eq_prodAmb_of_weak_eval`, `integral_exp_neg_mul_norm_sq_prodAmb`

**Literature-linked results**

- *theorem, close match* — Fubini interchange lemmas, weak orthonormal-basis identification on product spaces, and uniform Galerkin exponential energy bounds. (11 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Nested Galerkin Bases, Operator Continuity, and Product Tent Mollification

`PaperLib.Probability.VariationalSPDE.GalerkinBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinBasis.lean) · 64 public theorems · 14 definitions · 1,388 lines

Flags: 1 formalization caveat

Finite-dimensional Galerkin approximation infrastructure for the Krylov–Rozovskii variational SPDE existence proof: Carathéodory strong progressivity, polynomial dual-growth continuity of monotone hemicontinuous drifts and Hilbert–Schmidt diffusions, nested finite-dimensional subspaces $S_n \subset V$ and $H_n = \iota(S_n) \subset H$ with continuous inverses and orthogonal projections, elementary product tent mollification on finite-dimensional Hilbert spaces (with exact Jensen, Lipschitz, monotonicity, coercivity, and Riemann-sum strong progressivity estimates), and globally Lipschitz radially cut-off regularized Galerkin coefficients.

**Main declarations**

- `isStronglyProgressiveOn_comp_caratheodory`, `rpow_add_le_add_rpow`, `add_rpow_le_two_rpow_mul`
- `norm_drift_le_of_growth`, `hilbertSchmidtNorm_sq_le_of_coercive_growth`, `continuous_drift_apply_of_coerciveMonotone`, `continuous_hsToColumns_diffusion_of_coerciveMonotone`
- `galerkinSubspace`, `galerkinHilbert`, `galerkinLift`, `embed_galerkinLift`, `galerkinProj`, `tendsto_galerkinProj`, `galerkinDriftVec`, `inner_galerkinDriftVec`, `galerkinDiffOp`
- `tent1D`, `tentProd`, `integral_tentProd`, `mollifyH`, `norm_mollifyH_sub_le`, `norm_sq_mollifyH_le`, `norm_rpow_mollifyH_le`, `tendsto_mollifyH_zero`, `isStronglyProgressiveOn_mollifyH`, `radialCutoff`

**Literature-linked results**

- *theorem, close match* — Nested finite-dimensional Galerkin subspaces in V and H, projected drift and diffusion operators, and finite-dimensional tent-kernel mollification. (66 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010; Hausenblas 2003)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*; [Hausenblas 2003](https://doi.org/10.1023/a:1020552804087), *Approximation for Semilinear Stochastic Evolution Equations*


### Uniform Energy Bounds and Stopped Uniqueness for Cut-Off Galerkin SDEs

`PaperLib.Probability.VariationalSPDE.GalerkinEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinEnergy.lean) · 7 public theorems · 0 definitions · 1,392 lines

Establishes uniform-in-`(m, M)` energy, `L^p(V)`, Hilbert–Schmidt diffusion, and `S^2` maximal bounds together with stopped pathwise uniqueness for radially cut-off mollified Galerkin SDE solutions on `galerkinHilbert ι d n`.

**Main declarations**

- `ProbabilityTheory.galerkinTruncated_apriori_bounds`
- `ProbabilityTheory.galerkinTruncated_stopped_eq`
- `ProbabilityTheory.regMoll_continuous_and_progressive`
- `ProbabilityTheory.ae_forall_eq_zero_of_integral_norm_sq_eq_zero`

**Literature-linked results**

- *theorem, close match* — Uniform a priori energy bounds and local stopping consistency for mollified radial-cutoff Galerkin approximations. (7 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Faedo–Galerkin Projections and Weak-Limit Minty Identification

`PaperLib.Probability.VariationalSPDE.GalerkinInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinInvariant.lean) · 42 public theorems · 2 definitions · 918 lines

Deterministic operator-projection and weak-limit identification infrastructure for the Faedo–Galerkin method in variational stochastic partial differential equations. Given a continuous linear trial embedding $e : F \to_L V$ and a pivot projection $P_H : H \to_L H$, this module constructs the Faedo–Galerkin projected drift $A_e : F \to F^*$ and projected diffusion $B_{e, P_H} : F \to \mathcal{L}(U, H)$, proves uniform subspace-independent inheritance of hemicontinuity, $c$-shifted dissipativity, Krylov–Rozovskii joint variational monotonicity, Liu–Röckner local variational monotonicity, $p$-coercivity, and $(p - 1)$-growth under contractive pivot projections ($\|P_H\| \le 1$), bridges `TauCeti.PDE.existsUnique_galerkinSolution` to global $C^1$ autonomous linear Galerkin trajectories, exhibits non-contractive counterexamples when $\|P_H\| > 1$, and establishes the integral Minty–Browder weak-limit drift identification theorem on $\sigma$-finite measure spaces and separable Banach spaces.

**Main declarations**

- `ProbabilityTheory.galerkinDrift`, `ProbabilityTheory.galerkinDiffusion`, `ProbabilityTheory.norm_galerkinDrift_le`: Faedo–Galerkin projected drift and diffusion operators and their algebraic/functorial calculus.
- `ContinuousLinearMap.IsHilbertSchmidt.comp_left`, `ProbabilityTheory.hilbertSchmidtNorm_comp_le_of_norm_le_one`: contractive left-composition stability and Hilbert–Schmidt norm contraction under $\|P_H\| \le 1$.
- `ProbabilityTheory.IsHemicontinuous.galerkinDrift`, `ProbabilityTheory.IsShiftedDissipative.galerkinDrift`, `ProbabilityTheory.IsVariationalMonotone.galerkin`, `ProbabilityTheory.IsLocallyVariationalMonotone.galerkin`, `ProbabilityTheory.IsVariationalCoercive.galerkin`, `ProbabilityTheory.IsVariationalCoercive.galerkin_isometry`, `ProbabilityTheory.HasVariationalGrowth.galerkinDrift`: uniform subspace-independent inheritance of variational SPDE hypotheses.
- `ProbabilityTheory.existsUnique_galerkinLinearTrajectory`, `ProbabilityTheory.not_isVariationalMonotone_galerkin_two_smul_id`, `ProbabilityTheory.not_isVariationalMonotone_galerkin_two_smul_id_euclideanFinTwo`, `ProbabilityTheory.isVariationalMonotone_galerkin_cubicAllenCahnDrift_const`, `ProbabilityTheory.isVariationalCoercive_galerkin_cubicAllenCahnDrift_const`: autonomous linear Galerkin $C^1$ solvability, non-contractive counterexamples, and cubic Allen–Cahn Galerkin specializations.
- `ProbabilityTheory.integrable_sub_apply_of_minty_dominated`, `ProbabilityTheory.integral_sub_apply_nonpos_of_minty`, `ProbabilityTheory.integral_sub_apply_eq_zero_of_minty`, `ProbabilityTheory.ae_eq_comp_of_forall_setIntegral_sub_apply_eq_zero`, `ProbabilityTheory.ae_eq_comp_of_integral_minty_indicator`, `ProbabilityTheory.ae_eq_const_iff_integral_minty_indicator`, `ProbabilityTheory.ae_eq_cubicAllenCahnDrift_restrict_Icc_iff`, `ProbabilityTheory.not_ae_eq_zero_cubicAllenCahnDrift_single_restrict_Icc`: integral Minty–Browder directional orthogonality, almost-everywhere functional identification on separable spaces, indicator Minty weak-limit identification, and concrete witnesses on `EuclideanSpace ℝ (Fin 2)` over `Measure.restrict volume (Set.Icc (0 : ℝ) 1)`.

**Literature-linked results**

- *theorem, close match* — Orthogonal-projection invariance and algebraic identities for Galerkin-projected drift and Hilbert-Schmidt diffusion coefficients. (42 declarations; Krylov & Rozovskii 1981; Hausenblas 2003)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Hausenblas 2003](https://doi.org/10.1023/a:1020552804087), *Approximation for Semilinear Stochastic Evolution Equations*


### Mollified Galerkin Weak-Limit Extraction

`PaperLib.Probability.VariationalSPDE.GalerkinLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinLimit.lean) · 4 public theorems · 0 definitions · 1,078 lines

Extracts a weakly convergent subsequence from the regularized mollified finite-dimensional Galerkin SDE solutions via progressive weak compactness and upgrades the limiting path to a continuous `S^2` semimartingale.

**Public declarations** (extracted from source; the module docstring lists none)

`galerkin_mollified_weak_limit`, `tendsto_zero_of_abs_le_young`, `isStronglyProgressiveOn_galerkinDriftVec_comp`, `galerkin_mollified_psi_approx`

**Literature-linked results**

- *theorem, close match* — Weak Bochner limit extraction for mollified finite-dimensional Galerkin approximations. (4 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Mollified Galerkin Exponential Minty Inequality

`PaperLib.Probability.VariationalSPDE.GalerkinMinty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinMinty.lean) · 1 public theorems · 0 definitions · 1,277 lines

Derives the exponentially weighted finite-dimensional Minty inequality for the weak limit of regularized mollified Galerkin SDE solutions.

**Public declarations** (extracted from source; the module docstring lists none)

`galerkin_mollified_minty_ineq`

**Literature-linked results**

- *theorem, close match* — Limsup monotonicity inequality identifying the weak drift limit of mollified Galerkin solutions. (1 declaration; Minty 1962; Krylov & Rozovskii 1981)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Minty 1962](https://doi.org/10.1215/s0012-7094-62-02933-2), *Monotone (nonlinear) operators in Hilbert space*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*


### Regularized Mollified and Radially Cut-Off Galerkin Coefficients

`PaperLib.Probability.VariationalSPDE.GalerkinMollify` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinMollify.lean) · 12 public theorems · 8 definitions · 1,282 lines

Flags: 3 formalization caveats

Forcing-truncated, product-tent-mollified, and radially cut-off finite-dimensional Galerkin coefficients `(b̂_m, σ̂_m)` and `(b^{(m, M)}, σ^{(m, M)})` on `galerkinHilbert ι d n`, proving exact monotonicity with identical shift `K`, uniform-in-`m` coercivity and `L^q`/`L^2` growth, uniform-in-`M` coercivity, global Lipschitz and uniform boundedness of the cut-off coefficients, and pointwise convergence `(b̂_m, σ̂_m) → (b_n, σ_n)` as `m → ∞`.

**Main declarations**

- `powerDissip`, `regRawDrift`, `regRawCol`, `regMollDrift`, `regMollCol`, `regMollDiff`, `regCutDrift`, `regCutDiff`, `hsToColumns_regMollDiff`
- `regMoll_monotone`, `regMoll_and_regCut_estimates`, `regCut_lipschitz_bounded_progressive`, `regMoll_tendsto_pointwise`

**Literature-linked results**

- *theorem, close match* — Power-dissipative perturbations, tent-mollified and radially truncated Galerkin coefficients, global Lipschitzness, and pointwise convergence. (12 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Globally Lipschitz Hilbert-Space SDEs via Picard Iteration

`PaperLib.Probability.VariationalSPDE.GalerkinPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinPicard.lean) · 1 public theorems · 0 definitions · 1,343 lines

Establishes `ProbabilityTheory.exists_globalLipschitz_hilbert_sde`: strong existence via Picard iteration for globally bounded, globally Lipschitz Hilbert-space SDEs driven by a normal cylindrical Brownian motion.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_globalLipschitz_hilbert_sde`

**Literature-linked results**

- *theorem, close match* — Existence of strong solutions to globally Lipschitz Hilbert-space stochastic differential equations driven by cylindrical Brownian motion. (1 declaration; Krylov & Rozovskii 1981; Ichikawa 1982)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Ichikawa 1982](https://doi.org/10.1016/0022-247x(82)90041-5), *Stability of semilinear stochastic evolution equations*


### Exact Finite-Dimensional Galerkin SDE Solutions

`PaperLib.Probability.VariationalSPDE.GalerkinSde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinSde.lean) · 1 public theorems · 0 definitions · 852 lines

Constructs exact finite-dimensional Galerkin SDE solutions `(X^n, I^n)` on `H_n = galerkinHilbert ι d n` for every coercive-monotone variational SPDE by passing to the mollification limit `m → ∞` in `exists_galerkin_mollified_solution` via progressive weak compactness, the Hilbert semimartingale `S^2` upgrade, and the exponentially weighted Minty monotonicity trick, and pairs them with the uniform-in-`n` a priori bounds from `galerkin_exp_apriori_bounds`.

**Main declarations**

- `ProbabilityTheory.exists_galerkin_sde_solution`: existence of exact strong continuous `S^2`-solutions `(X^n, I^n)` to the finite-dimensional Galerkin SDE for all `n : ℕ`, together with uniform-in-`n` energy, `L^p(V)`, `L^q(V*)`, and Hilbert–Schmidt bounds.

**Literature-linked results**

- *theorem, close match* — Existence of continuous adapted solutions to finite-dimensional coercive monotone Galerkin SDEs. (1 declaration; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Untruncated Mollified Galerkin SDE Solutions via Radial Cutoffs and Localization

`PaperLib.Probability.VariationalSPDE.GalerkinTruncated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/GalerkinTruncated.lean) · 1 public theorems · 0 definitions · 649 lines

Constructs global strong continuous `L^2`-supremum solutions `(X^m, I^m)` on the finite-dimensional Galerkin Hilbert subspace `galerkinHilbert ι d n` for the untruncated mollified Galerkin SDE `(regMollDrift, regMollDiff)` with uniform-in-`m` energy, `L^p(V)`, `L^q(V*)`, and Hilbert–Schmidt diffusion bounds.

**Main declarations**

- `ProbabilityTheory.exists_galerkin_mollified_solution`: for each fixed Galerkin level `n` and initial datum `X₀ ∈ L^2(ℱ 0; H)`, constructs for every mollification index `m : ℕ` a strong continuous `L^2`-supremum solution `(X^m, I^m)` on `H_n` starting from `P_n X₀`, with uniform-in-`m` bounds on `E[sup_{t ≤ T} ‖X^m t‖^2]`, `E[∫_0^T ‖j_n(X^m s)‖^p ds]`, `E[∫_0^T ‖b̂_m(X^m s)‖^q ds]`, and `E[∫_0^T ‖σ̂_m(X^m s)‖_HS^2 ds]`.

**Literature-linked results**

- *theorem, close match* — Global-in-time existence for mollified Galerkin SDEs by splicing radially truncated solutions across exit stopping times. (1 declaration; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Exponentially Weighted Itô Energy Calculus, Uniqueness, and Dissipativity

`PaperLib.Probability.VariationalSPDE.ItoEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/ItoEnergy.lean) · 38 public theorems · 2 definitions · 1,005 lines

Analytic and measure-theoretic energy calculus for variational stochastic partial differential equations in a Gelfand triple $V \hookrightarrow H \equiv H^* \hookrightarrow V^*$, covering variable-rate and constant-rate exponentially weighted primitive identities and subsolution inequalities, mean and two-solution variational Itô energy balances, Krylov–Rozovskii coercive a priori estimates, Burkholder–Davis–Gundy maximal square-norm Young absorption, global monotone $L^2(\Omega; H)$ stability and Liu–Röckner pathwise locally monotone uniqueness, strictly dissipative absorbing balls, stationary moments, synchronous coupling uniqueness of invariant laws, and concrete witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `exp_neg_integral_mul_sub_eq_integral`, `exp_neg_mul_sub_eq_integral`, `exp_neg_integral_mul_le_add_integral`, `exp_neg_mul_le_add_integral`
- `SatisfiesMeanVariationalEnergy`, `SatisfiesTwoSolutionMeanEnergy`, `SatisfiesTwoSolutionMeanEnergy.symm`
- `exp_neg_mul_integral_norm_sq_add_coercive_le`, `integral_norm_sq_le_of_isVariationalCoercive`, `integrable_sqrt_mul_of_nonneg`, `integral_le_two_mul_add_sq_mul_of_bdg`
- `integral_norm_sub_sq_le_exp_mul`, `ae_eq_of_isVariationalMonotone`, `integral_exp_neg_local_mul_norm_sub_sq_le`, `ae_eq_of_isLocallyVariationalMonotone`
- `integral_norm_sq_le_absorbing_of_neg_two_mul`, `integral_norm_sq_le_div_of_le_div`, `integral_norm_sq_le_div_of_stationary`, `two_mul_stationary_add_coercive_le`, `stationary_coercive_le`, `ae_eq_zero_and_map_eq_of_synchronous_contraction`
- `exists_satisfiesMeanVariationalEnergy_damped_euclideanFinTwo`, `exists_not_satisfiesMeanVariationalEnergy_euclideanFinTwo`, `exists_not_absorbing_bound_of_pos_drift_euclideanFinTwo`

**Literature-linked results**

- *theorem, close match* — Mean variational energy and two-solution difference energy predicates together with exponentially discounted Gronwall inequalities. (38 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Gelfand Triples, Hemicontinuity, and Krylov–Rozovskii–Liu–Röckner Operators

`PaperLib.Probability.VariationalSPDE.MonotoneCoercive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/MonotoneCoercive.lean) · 90 public theorems · 7 definitions · 1,009 lines

Deterministic operator-theoretic foundations of variational stochastic partial differential equations on an evolution (Gelfand) triple $V \hookrightarrow H \equiv H^* \hookrightarrow V^*$, covering hemicontinuity and $c$-shifted Gelfand-triple dissipativity, the shifted Minty–Browder characterization, joint Krylov–Rozovskii and Liu–Röckner monotonicity, local monotonicity, $p$-coercivity, and $(p - 1)$-growth hypotheses, quantitative Young pairing bounds, linear Gårding operators under sub-coercive Hilbert–Schmidt noise, and the nonlinear cubic Allen–Cahn drift with focusing and non-nuclear counterexamples.

**Main declarations**

- `ProbabilityTheory.IsHemicontinuous`, `ProbabilityTheory.isHemicontinuous_of_continuous`, `ProbabilityTheory.isHemicontinuous_continuousLinearMap`, `ProbabilityTheory.exists_not_isHemicontinuous`
- `ProbabilityTheory.IsShiftedDissipative`, `ProbabilityTheory.isShiftedDissipative_iff_sub_smul_gelfandDual_comp`, `ProbabilityTheory.eq_apply_iff_forall_sub_le`, `ProbabilityTheory.eq_apply_iff_forall_sub_nonpos`
- `ProbabilityTheory.IsVariationalMonotone`, `ProbabilityTheory.IsLocallyVariationalMonotone`, `ProbabilityTheory.IsVariationalCoercive`, `ProbabilityTheory.HasVariationalGrowth`, `ProbabilityTheory.isLocallyVariationalMonotone_zero_iff`, `ProbabilityTheory.isVariationalMonotone_of_isShiftedDissipative_of_lipschitz`, `ProbabilityTheory.abs_apply_le_of_hasVariationalGrowth`, `ProbabilityTheory.isVariationalCoercive_neg_of_garding`
- `ProbabilityTheory.cubicAllenCahnDrift`, `ProbabilityTheory.inner_norm_sq_smul_sub`, `ProbabilityTheory.isVariationalMonotone_cubicAllenCahnDrift_const`, `ProbabilityTheory.isVariationalCoercive_cubicAllenCahnDrift_const`, `ProbabilityTheory.not_isVariationalMonotone_cubicAllenCahnDrift_of_neg`, `ProbabilityTheory.not_isVariationalCoercive_cubicAllenCahnDrift_of_neg`, `ProbabilityTheory.not_isHilbertSchmidt_id_lp_real`

**Literature-linked results**

- *theorem, close match* — Hemicontinuity, shifted dissipativity, variational monotonicity, coercivity, growth hypotheses, and the stochastic cubic Allen-Cahn drift operator. (90 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010; Minty 1962)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*; [Minty 1962](https://doi.org/10.1215/s0012-7094-62-02933-2), *Monotone (nonlinear) operators in Hilbert space*


### Progressive Measures, Pettis Measurability, and Hilbert–Schmidt Weak Compactness

`PaperLib.Probability.VariationalSPDE.ProgressiveMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/ProgressiveMeasure.lean) · 27 public theorems · 6 definitions · 1,124 lines

Flags: 2 formalization caveats

Measure-theoretic and Hilbert-space weak-compactness infrastructure for Krylov–Rozovskii variational SPDE existence:

1. **Separability of reflexive duals and Banach-space Pettis measurability**: `separableSpace_of_separableSpace_strongDual`, `separableSpace_strongDual_of_reflexive`, and `stronglyMeasurable_of_forall_dual`.
2. **Progressive σ-algebra and measure on `[0, T] × Ω`**: `progMeasurableSpace`, `timeMeasure`, `prodAmbMeasure`, `progMeasure`, equivalence with `IsStronglyProgressiveOn`, and Fubini / `eLpNorm` integration bridges.
3. **Weak sequential compactness in uniformly convex `Lp` spaces**: `tendsto_toWeakSpace_iff_forall_dual`, `norm_le_of_tendsto_weak`, `exists_subseq_tendsto_weak_lp_of_uniformConvex`, and `exists_subseq_tendsto_weak_hilbert_prog`.
4. **Hilbert–Schmidt `ℓ²(κ, H)` correspondence and weak continuity of cylindrical Wiener integrals**: `hsToColumns`, `IsStronglyProgressiveOn.comp_hsToColumns`, and `exists_subseq_tendsto_weak_hs`.

**Public declarations** (extracted from source; the module docstring lists none)

`separableSpace_of_separableSpace_strongDual`, `separableSpace_strongDual_of_reflexive`, `stronglyMeasurable_of_forall_dual`, `progMeasurableSpace`, `progMeasurableSpace_le`, `toIic`, `measurable_toIic`, `toIic_coe_of_mem`, `toIic_val_of_mem`, `timeMeasure`, `prodAmbMeasure`, `progMeasure`, `isFiniteMeasure_progMeasure`, `IsStronglyProgressiveOn.stronglyMeasurable_prog`, `isStronglyProgressiveOn_of_stronglyMeasurable_prog`, `prodAmbMeasure_eq_map`, `integral_prodAmbMeasure`, `integral_progMeasure_eq_iterated`, `lintegral_prodAmbMeasure`, `eLpNorm_progMeasure_rpow`, `integrable_of_memLp_progMeasure`, `ae_ae_of_ae_progMeasure`, `tendsto_toWeakSpace_iff_forall_dual`, `norm_le_of_tendsto_weak`, `exists_subseq_tendsto_weak_lp_of_uniformConvex`, `exists_subseq_tendsto_weak_hilbert_prog`, `hsToColumns`, `columnOperator_hsToColumns`, `norm_hsToColumns`, `isHilbertSchmidt_columnOperator`, `hsToColumns_columnOperator`, `IsStronglyProgressiveOn.comp_hsToColumns`, `exists_subseq_tendsto_weak_hs`

**Literature-linked results**

- *theorem, close match* — Progressive σ-algebra measures on [0, T] × Ω, weak-to-strong measurability in separable reflexive spaces, and isometric lp(2) embeddings of Hilbert-Schmidt operators. (29 declarations; Krylov & Rozovskii 1981; van Neerven, Veraar & Weis 2008)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [van Neerven, Veraar & Weis 2008](https://doi.org/10.1016/j.jfa.2008.03.015), *Stochastic evolution equations in UMD Banach spaces*


### Progressive-Preserving Weak Compactness and Hilbert Semimartingale `S^2` Upgrade

`PaperLib.Probability.VariationalSPDE.ProgressiveWeak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/ProgressiveWeak.lean) · 6 public theorems · 0 definitions · 925 lines

Provides foundational weak-compactness and semimartingale moment tools shared by the finite-dimensional Galerkin SDE construction (`GalerkinSde`), the Krylov–Rozovskii variational Itô formula (`VariationalIto`), and the variational SPDE existence proof (`VariationalExistence`):

1. `ProbabilityTheory.exists_subseq_tendsto_weak_bochner_prog` and `ProbabilityTheory.exists_subseq_tendsto_weak_bochner_dual_prog`: extract a **strongly progressive** weak limit converging against every ambient product test field in `L^q(prodAmbMeasure P T; E*)`, using Mazur's lemma (`Convex.mem_of_tendsto_weak`) on the closed convex subspace of progressively measurable `Lp` classes.
2. `ProbabilityTheory.hasContinuousSupMoment_of_hilbert_semimartingale`: upgrades any continuous strongly progressive Hilbert-space semimartingale with an integrable drift-pairing upper bound to `HasContinuousSupMoment ℱ P T 2` with an explicit quantitative BDG bound via stopping at `firstHitTime` and Fatou's lemma.
3. `ProbabilityTheory.tendsto_integral_setIntegral_inner_of_weak` and `ProbabilityTheory.ae_eq_of_forall_setIntegral_eq_real`: weak convergence of time-integrated Bochner drifts and a.e. equality from matching set integrals.

**Public declarations** (extracted from source; the module docstring lists none)

`ae_eq_of_forall_setIntegral_eq_real`, `memLp_prog_and_amb_of_iterated_rpow`, `exists_subseq_tendsto_weak_bochner_prog`, `exists_subseq_tendsto_weak_bochner_dual_prog`, `tendsto_integral_setIntegral_inner_of_weak`, `hasContinuousSupMoment_of_hilbert_semimartingale`

**Literature-linked results**

- *theorem, close match* — Weak Bochner subsequence extraction on progressive product spaces and supremum-moment bounds for Hilbert semimartingales. (6 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Reflexive Bochner Weak Sequential Compactness

`PaperLib.Probability.VariationalSPDE.ReflexiveCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/ReflexiveCompactness.lean) · 2 public theorems · 0 definitions · 823 lines

Weak sequential compactness in reflexive Bochner spaces `L^p(μ; E)` (`1 < p < ∞`) and their duals `L^q(μ; V*)` over finite measure spaces `(α, μ)` for separable reflexive Banach spaces `E`, `V`:

- `exists_subseq_tendsto_weak_bochner`: weak sequential compactness in `L^p(μ; E)` tested against all `ψ ∈ L^q(μ; E*)`, constructed via diagonal scalar extraction on a countable `ℚ`-span of a dense sequence in `E*`, pointwise Hahn–Banach / reflexivity reconstruction, Pettis measurability, and simple-function approximation in `L^q(μ; E*)`.
- `exists_subseq_tendsto_weak_bochner_dual`: dual specialization in `L^q(μ; V*)` tested against all `v ∈ L^p(μ; V)`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_subseq_tendsto_weak_bochner`, `exists_subseq_tendsto_weak_bochner_dual`

**Literature-linked results**

- *theorem, close match* — Weak sequential compactness for bounded sequences in Lp(μ; V) and Lp'(μ; StrongDual ℝ V) for separable reflexive Banach spaces V. (2 declarations; Krylov & Rozovskii 1981; Minty 1962)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Minty 1962](https://doi.org/10.1215/s0012-7094-62-02933-2), *Monotone (nonlinear) operators in Hilbert space*


### Cylindrical Stochastic Integrals and Variational SPDE Solutions

`PaperLib.Probability.VariationalSPDE.Solution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/Solution.lean) · 66 public theorems · 5 definitions · 1,106 lines

This module formalizes the stochastic-integral specifications, Krylov–Rozovskii / Liu–Röckner coercive-monotone admissibility predicate, and variational solution predicate for stochastic partial differential equations on a Gelfand triple $V \hookrightarrow H \hookrightarrow V^*$, directly on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers in `ProbabilityTheory`:

1. **Cylindrical Hilbert–Schmidt Wiener and scalar inner integrals (`ProbabilityTheory.IsCylindricalHSWienerIntegral`, `ProbabilityTheory.IsCylindricalInnerIntegral`)**: $L^2$-limit characterization of the $H$-valued cylindrical stochastic integral $\int_0^t \Phi_s\,\mathrm{d}W_s$ via `ProbabilityTheory.hsStepApprox` and `ProbabilityTheory.cylindricalElemIntegral`, together with the truncated $L^1(P; C([0, T]))$ characterization of the scalar Itô martingale $\int_0^t \langle X_s, \Phi_s\,\mathrm{d}W_s \rangle_H$, zero-integrand realizations, and almost-sure vanishing.
2. **Coercive-monotone variational SPDE admissibility and solutions (`ProbabilityTheory.IsCoerciveMonotoneVariationalSPDE`, `ProbabilityTheory.IsVariationalSPDESolution`)**: full Krylov–Rozovskii / Liu–Röckner hypotheses (normal cylindrical Brownian motion, reflexive dense Gelfand triple, progressive coefficients, integrable forcing, hemicontinuity, joint monotonicity, joint $p$-coercivity, polynomial dual growth), weak evolution equation, pathwise Itô energy identity, and almost-sure initial-condition agreement (`IsVariationalSPDESolution.ae_eval_zero_eq`).
3. **Witnesses (under standard Lean axioms)**: general affine-drift + additive-noise admissibility (`isCoerciveMonotoneVariationalSPDE_affine`), stationary Hilbert-space solutions (`isVariationalSPDESolution_const_of_hilbert`), nontrivial positive witnesses on `EuclideanSpace ℝ (Fin 2)` with a weighted diagonal embedding, and negative sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.IsCylindricalHSWienerIntegral`, `ProbabilityTheory.IsCylindricalHSWienerIntegral.congr_integrand`, `ProbabilityTheory.isCylindricalHSWienerIntegral_zero`, `ProbabilityTheory.IsCylindricalHSWienerIntegral.ae_eq_zero_of_zero`
- `ProbabilityTheory.IsCylindricalInnerIntegral`, `ProbabilityTheory.IsCylindricalInnerIntegral.congr_integrand`, `ProbabilityTheory.isCylindricalInnerIntegral_zero`
- `ProbabilityTheory.IsCoerciveMonotoneVariationalSPDE`, `ProbabilityTheory.IsVariationalSPDESolution`, `ProbabilityTheory.IsVariationalSPDESolution.ae_eval_zero_eq`
- `ProbabilityTheory.surjective_inclusionInDoubleDual_hilbert`, `ProbabilityTheory.isCoerciveMonotoneVariationalSPDE_affine`, `ProbabilityTheory.isCoerciveMonotoneVariationalSPDE_restoring_of_hilbert`, `ProbabilityTheory.isVariationalSPDESolution_const_of_hilbert`, `ProbabilityTheory.exists_isCoerciveMonotoneVariationalSPDE_nontrivial`, `ProbabilityTheory.not_isCoerciveMonotoneVariationalSPDE_of_coercivityConst_nonpos`, `ProbabilityTheory.exists_isVariationalSPDESolution_nontrivial`, `ProbabilityTheory.not_isVariationalSPDESolution_zero_of_ne_zero`

**Literature-linked results**

- *theorem, close match* — Cylindrical Hilbert-Schmidt and inner stochastic integral predicates together with coercive monotone variational SPDE hypothesis and solution structures. (66 declarations; Krylov & Rozovskii 1981; Pardoux 1980; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Deterministic Steklov Averaging Limits for Variational SPDE Drift Terms

`PaperLib.Probability.VariationalSPDE.SteklovDrift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/SteklovDrift.lean) · 8 public theorems · 0 definitions · 878 lines

This module establishes the pathwise deterministic Steklov averaging limits needed for the variational Itô difference-energy identity:

- `ProbabilityTheory.aestronglyMeasurable_strongDual_apply` and `ProbabilityTheory.aemeasurable_norm_strongDual`: measurability of dual-norm and weak pairings for separable Banach spaces `V`.
- `ProbabilityTheory.exists_delta_eLpNorm_translate_le` and `ProbabilityTheory.tendsto_integral_norm_rpow_translate_zero`: continuity of translations in `L^p(ℝ; V)` for `1 ≤ p < ∞`.
- `ProbabilityTheory.tendsto_steklov_telescoping`: Steklov telescoping limit `h⁻¹ ∫_0^{t-h} (g (r + h) - g r) dr → g t - g 0` for continuous `g` on `[0, t]`.
- `ProbabilityTheory.tendsto_steklov_drift` and `ProbabilityTheory.tendsto_steklov_drift_error`: convergence of Steklov drift averages `h⁻¹ ∫_0^{t-h} ⟪Y(r + α h), b(r + h) - b(r)⟫ dr` to `∫_0^t Ystar_s (w_s) ds` for every `α ∈ [0, 1]`, and convergence of the drift difference error `h⁻¹ ∫_0^{t-h} ⟪Y(r + h) - Y(r), b(r + h) - b(r)⟫ dr` to `0`.

**Public declarations** (extracted from source; the module docstring lists none)

`aestronglyMeasurable_strongDual_apply`, `aemeasurable_norm_strongDual`, `exists_delta_eLpNorm_translate_le`, `tendsto_integral_norm_rpow_translate_zero`, `tendsto_steklov_telescoping`, `integrableOn_strongDual_apply`, `tendsto_steklov_drift`, `tendsto_steklov_drift_error`

**Literature-linked results**

- *theorem, close match* — Lp time-translation continuity and convergence of Steklov-averaged dual drift pairings. (8 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Steklov Inner-Product Wiener Integral Convergence in Measure

`PaperLib.Probability.VariationalSPDE.SteklovInner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/SteklovInner.lean) · 2 public theorems · 0 definitions · 1,347 lines

This module proves convergence in measure of the Steklov average of the stochastic inner-product term against the cylindrical inner integral: `h_n⁻¹ ∫_0^{t - h_n} ⟪Y_r, I_{r + h_n} - I_r⟫ dr → M_t` in measure as `h_n → 0⁺`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_leftRiemannSum_Icc_of_ae_continuous`, `tendsto_steklov_inner_wiener_inMeasure`

**Literature-linked results**

- *theorem, close match* — Convergence in measure of Steklov-regularized inner stochastic integrals. (2 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Steklov Drift-Square Convergence in Measure

`PaperLib.Probability.VariationalSPDE.SteklovLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/SteklovLimits.lean) · 1 public theorems · 1 definitions · 639 lines

This module proves convergence in measure of the Steklov squared drift increments `h_n⁻¹ ∫_0^{t - h_n} ‖b(r + h_n) - b(r)‖² dr → 0` for variational SPDE processes `Y = b + I` using orthogonal projections onto finite-dimensional subspaces of `ι(V)`:

- `ProbabilityTheory.tendsto_steklov_drift_sq_inMeasure`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_steklov_drift_sq_inMeasure`

**Literature-linked results**

- *theorem, close match* — Convergence in measure to zero of squared Steklov drift increment remainders. (1 declaration; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Steklov Moment, Fubini, and Elementary Integral Bounds

`PaperLib.Probability.VariationalSPDE.SteklovMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/SteklovMoments.lean) · 11 public theorems · 1 definitions · 916 lines

This module provides the foundational moment, Fubini, and elementary-integral infrastructure for Steklov quadratic-variation and drift-square limits:

- `ProbabilityTheory.aestronglyMeasurable_setIntegral_Icc_of_continuousOn`: measurability of parameter-dependent Bochner integrals `ω ↦ ∫ r in [0, L], f r ω` for continuous-path measurable processes.
- `ProbabilityTheory.steklov_rectangle_integral_le`: deterministic Tonelli bound `h⁻¹ ∫_0^L (∫_r^{r + h} g s ds) dr ≤ ∫_0^{L + h} g s ds` for nonnegative integrable `g`.
- `ProbabilityTheory.integral_sq_steklov_brownian_prod_sub_le`: `L²` variance bound for coordinate Brownian Steklov quadratic-variation fluctuations.
- `ProbabilityTheory.integral_steklov_norm_sq_wiener_le`: `L¹(P)` upper bound for the Steklov quadratic variation of any cylindrical Hilbert–Schmidt Wiener integral.
- `ProbabilityTheory.isCylindricalHSWienerIntegral_cylindricalElemIntegral`: every elementary step integral satisfies `IsCylindricalHSWienerIntegral`.

**Public declarations** (extracted from source; the module docstring lists none)

`aestronglyMeasurable_setIntegral_Icc_of_continuousOn`, `steklov_rectangle_integral_le`, `integral_abs_le_sqrt_integral_sq`, `norm_le_sSup_Iic`, `integrable_setIntegral_Icc_sub`, `gaussianFourthMoment`, `gaussianFourthMoment_nonneg`, `integral_sq_steklov_brownian_prod_sub_le`, `integral_setIntegral_norm_sq_wiener_sub_eq`, `integral_steklov_norm_sq_wiener_le`, `isCylindricalHSWienerIntegral_cylindricalElemIntegral`, `cylindricalElemIntegral_sub_on_cell`

**Literature-linked results**

- *theorem, close match* — Gaussian fourth-moment bounds and mean-square estimates for Steklov-averaged cylindrical Wiener increments. (11 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Steklov Quadratic-Variation Convergence in `L¹`

`PaperLib.Probability.VariationalSPDE.SteklovQuadVar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/SteklovQuadVar.lean) · 1 public theorems · 0 definitions · 787 lines

This module proves `L¹(P)` convergence of the Steklov quadratic-variation averages `h_n⁻¹ ∫_0^{t - h_n} ‖I(r + h_n) - I(r)‖² dr → ∫_0^t ‖Φ_s‖_{HS}² ds` for every cylindrical Hilbert–Schmidt Wiener integral `I` of `Φ` on `[0, T]`:

- `ProbabilityTheory.tendsto_steklov_norm_sq_wiener_L1`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_steklov_norm_sq_wiener_L1`

**Literature-linked results**

- *theorem, close match* — L1 convergence of Steklov-averaged Wiener squared norms to the integrated Hilbert-Schmidt norm. (1 declaration; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Infinite-Dimensional Minty Monotonicity and Variational SPDE Existence

`PaperLib.Probability.VariationalSPDE.VariationalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/VariationalExistence.lean) · 3 public theorems · 0 definitions · 1,495 lines

Completes the Krylov–Rozovskii / Liu–Röckner existence proof for coercive-monotone variational SPDEs on a separable Gelfand triple `ι : V →L[ℝ] H`:

1. Establishes the infinite-dimensional Minty monotonicity inequality (`ProbabilityTheory.galerkin_infdim_minty_ineq`) from the Galerkin weak limit quadruple `(u, η, Z, X)` via the exponential Itô energy identity.
2. Identifies `Z = B(u)` and `η = A(u)` almost everywhere on `prodAmbMeasure P T` (`ProbabilityTheory.galerkin_infdim_minty`) using hemicontinuity and dominated convergence.
3. Transfers the cylindrical Wiener integral `I` and scalar inner integral `M` from `Z` to `B(u)` and rewrites the weak evolution and pathwise Itô identities to produce an exact `IsVariationalSPDESolution` (`ProbabilityTheory.exists_isVariationalSPDESolution_proof`).

**Main declarations**

- `ProbabilityTheory.galerkin_infdim_minty_ineq`
- `ProbabilityTheory.galerkin_infdim_minty`
- `ProbabilityTheory.exists_isVariationalSPDESolution_proof`

**Literature-linked results**

- *theorem, exact match* — Infinite-dimensional stochastic Minty monotonicity argument and existence of variational SPDE solutions. (3 declarations; Krylov & Rozovskii 1981; Pardoux 1980; Minty 1962)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*; [Minty 1962](https://doi.org/10.1215/s0012-7094-62-02933-2), *Monotone (nonlinear) operators in Hilbert space*


### Infinite-Dimensional Galerkin Weak Limit for Variational SPDEs

`PaperLib.Probability.VariationalSPDE.VariationalGalerkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/VariationalGalerkin.lean) · 1 public theorems · 0 definitions · 796 lines

Extracts a subsequence of exact finite-dimensional Galerkin SDE solutions (`exists_galerkin_sde_solution`) along a dense sequence `d : ℕ → V` converging weakly to a quadruple `(u, η, Z, X)` satisfying the weak evolution equation, the pathwise Krylov–Rozovskii variational Itô formula, the exponentially weighted expected energy identity on `prodAmbMeasure P T`, and weak convergence of the terminal state `ι (u_n(T)) ⇀ X(T)` in `L^2(P; H)`.

**Main declarations**

- `ProbabilityTheory.galerkin_infdim_weak_limit`

**Literature-linked results**

- *theorem, close match* — Weak Bochner limit extraction across state, drift, and diffusion components of Galerkin SPDE approximations. (1 declaration; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Krylov–Rozovskii Variational Itô Formula

`PaperLib.Probability.VariationalSPDE.VariationalIto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/VariationalIto.lean) · 2 public theorems · 0 definitions · 1,138 lines

Completes Steps E–G of the Krylov–Rozovskii variational Itô formula:

- `variational_ito_pathwise`: Steps E & F — purely deterministic construction of the continuous `H`-valued version `X` via Riesz representation, full-measure sequence extraction (`exists_seq_tendsto_mul_zero_of_integrableOn`), norm identification `‖X t‖^2 = Φ t`, strong convergence `X_k t → X t`, and continuity `ContinuousOn X (Iic T)`.
- `exists_variational_ito_solution`: Step G — assembles the continuous `H`-valued semimartingale modification `X` and scalar stochastic integral `M` satisfying the weak evolution equation, the pathwise Itô squared-norm identity, and the exponentially weighted expected energy identity.

**Public declarations** (extracted from source; the module docstring lists none)

`variational_ito_pathwise`, `exists_variational_ito_solution`

**Literature-linked results**

- *theorem, exact match* — Continuous H-valued modification and pathwise squared-norm Itô energy formula on a Gelfand triple V ⊂ H ⊂ V*. (2 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Stochastic Preparatory Tools for the Variational Itô Formula

`PaperLib.Probability.VariationalSPDE.VariationalItoPrep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/VariationalItoPrep.lean) · 10 public theorems · 0 definitions · 1,081 lines

Provides the stochastic building blocks for the Krylov–Rozovskii variational Itô formula (`VariationalIto.lean`) and infinite-dimensional variational SPDE existence (`VariationalExistence.lean`):

1. `ProbabilityTheory.IsCylindricalInnerIntegral.congr_integrand_ae`: almost-everywhere integrand congruence for scalar cylindrical inner integrals.
2. `ProbabilityTheory.exists_stronglyMeasurable_v_approx`: dense `V`-valued bounded measurable approximation of `L^2(P; H)` initial data.
3. `ProbabilityTheory.exists_v_step_wiener_approx`: dense `V`-valued continuous adapted elementary step Wiener integral approximation in `L^p([0, T] × Ω; V)` and `L^2([0, T] × Ω; HS)`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsCylindricalInnerIntegral.congr_integrand_ae`, `exists_stronglyMeasurable_v_approx`, `exists_v_step_wiener_approx`, `expSmooth_congr_ae`, `integrableOn_of_integrableOn_rpow`, `isStronglyProgressiveOn_expSmooth`, `isStronglyProgressiveOn_ite_zero_null`, `exists_everywhere_integrable_version`, `tendsto_integral_expSmooth_sub_rpow_prod`, `smoothRemainder_energy_bound`

**Literature-linked results**

- *theorem, close match* — Step-function V-approximations, progressively measurable modifications, and exponential-smoothing remainder bounds. (10 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Exponentially Smoothed Approximations for the Variational Itô Formula

`PaperLib.Probability.VariationalSPDE.VariationalItoSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/VariationalItoSmooth.lean) · 10 public theorems · 3 definitions · 1,345 lines

Implements Steps A–C of the Krylov–Rozovskii variational Itô formula proof via causal exponential smoothing `expSmooth lam`:

- `isStronglyProgressiveOn_expSmooth` and `exists_everywhere_integrable_version`: progressive measurability of exponential smoothings and null-set zeroing to everywhere-integrable versions.
- `smoothState`, `smoothDrift`, `smoothDual`: the smoothed Hilbert-space semimartingales `X_λ`, drifts `b_λ = lam • (ι ∘ u - X_λ)`, and smoothed dual drifts `η_λ`.
- `smoothState_stepA`: semimartingale representation `X_λ t = X₀ + ∫_0^t b_λ + I t`, weak pairing `⟪X_λ t, ι v⟫ = L_v t - lam⁻¹ η_λ(v)`, `⟪b_λ, ι v⟫ = η_λ(v)`, and `⟪b_λ, X_λ⟫ = η_λ(u) - lam⁻¹ ‖b_λ‖^2`.
- `smoothState_stepB`: uniform-in-`λ` `HasContinuousSupMoment ℱ P T 2 X_λ`, pathwise Itô squared-norm identity on `X_λ`, and `L^1(P)` integrability of the dissipation integral.
- `smoothState_dissipation_tendsto` and `tendsto_integral_abs_smoothDual_sub`: vanishing of `lam⁻¹ E[∫_0^T ‖b_λ‖^2]`, `E[∫_0^T ‖X_λ - ι ∘ u‖^2]`, and `E[∫_0^T |η_λ(u) - η(u)|]` as `lam → ∞`.

**Public declarations** (extracted from source; the module docstring lists none)

`smoothState`, `smoothState_def`, `smoothDrift`, `smoothDrift_def`, `smoothDual`, `smoothDual_def`, `smoothState_zero`, `smoothDual_zero`, `ae_forall_weak_eq`, `smoothState_stepA`, `smoothState_stepB`, `smoothState_dissipation_tendsto`, `tendsto_integral_abs_smoothDual_sub`

**Literature-linked results**

- *theorem, close match* — Exponentially smoothed state, drift, and dual pairings and convergence of dissipation remainders. (10 declarations; Krylov & Rozovskii 1981; Pardoux 1980)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


### Split BDG Bound and Diagonal Subsequence for the Variational Itô Formula

`PaperLib.Probability.VariationalSPDE.VariationalItoSubseq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/VariationalItoSubseq.lean) · 4 public theorems · 0 definitions · 1,435 lines

Implements the split BDG bound and Step D of the Krylov–Rozovskii variational Itô formula:

- `IsCylindricalInnerIntegral.integral_sSup_abs_sub_le_bdg_split`: sharper split BDG bound for the difference of two cylindrical scalar inner stochastic integrals with the same Hilbert–Schmidt diffusion `Φ`, trading a cutoff `R ≥ 0` on `‖Φ‖_HS` for an `L^2([0, T] × Ω; H)` state difference.
- `smoothState_cauchy_subseq`: Step D — Cauchy convergence of the smoothed scalar martingales `M_λ` and diagonal subsequence extraction `lam k → ∞` with pathwise uniform convergence of `M_{lam k}` and `‖X_{lam k}‖^2` and a.e.-in-time strong convergence `X_{lam k} → ι ∘ u`.
- `variational_ito_pathwise`: Steps E & F — purely deterministic construction of the continuous `H`-valued version `X` via Riesz representation, full-measure sequence extraction (`exists_seq_tendsto_mul_zero_of_integrableOn`), norm identification `‖X t‖^2 = Φ t`, strong convergence `X_k t → X t`, and continuity `ContinuousOn X (Iic T)`.
- `exists_variational_ito_solution`: Step G — assembles the continuous `H`-valued semimartingale modification `X` and scalar stochastic integral `M` satisfying the weak evolution equation, the pathwise Itô squared-norm identity, and the exponentially weighted expected energy identity.

**Public declarations** (extracted from source; the module docstring lists none)

`holderConj_div_sub_one`, `tendsto_integral_tail_hs_zero`, `IsCylindricalInnerIntegral.integral_sSup_abs_sub_le_bdg_split`, `smoothState_cauchy_subseq`

**Literature-linked results**

- *theorem, close match* — Uniform-on-[0, T] Cauchy subsequence extraction in H for exponentially smoothed variational trajectories. (4 declarations; Krylov & Rozovskii 1981; Burkholder 1973)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*


### Galerkin Projection, Hilbert–Schmidt, and Weak-Limit Helper Lemmas

`PaperLib.Probability.VariationalSPDE.VariationalProj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/VariationalProj.lean) · 12 public theorems · 0 definitions · 1,407 lines

Projection, Hilbert–Schmidt, strong-progressivity, and weak-limit passage lemmas supporting `galerkin_infdim_weak_limit` and the infinite-dimensional Minty monotonicity step.

**Main declarations**

- `ProbabilityTheory.isStronglyProgressiveOn_strongDual_of_eval`
- `ProbabilityTheory.ae_eq_zero_of_forall_setIntegral_prod_eq_zero`
- `ProbabilityTheory.galerkinProj_eq_subtypeL_comp`, `ProbabilityTheory.hsToColumns_apply`, `ProbabilityTheory.hilbertSchmidtNorm_sq_eq_tsum`, `ProbabilityTheory.hilbertSchmidtNorm_galerkinProj_comp_eq`, `ProbabilityTheory.inner_hsToColumns_galerkinProj`, `ProbabilityTheory.tendsto_hilbertSchmidtNorm_sq_galerkinProj`, `ProbabilityTheory.tendsto_integral_hilbertSchmidtNorm_sq_galerkinProj`
- `ProbabilityTheory.galerkin_weak_eq_passes_to_limit`
- `ProbabilityTheory.galerkin_identify_terminal_limit`
- `ProbabilityTheory.galerkin_exp_energy_prodAmb_of_ito`

**Literature-linked results**

- *theorem, close match* — Monotone convergence of projected Hilbert-Schmidt norms and weak limit identification of Galerkin SPDE approximations. (12 declarations; Krylov & Rozovskii 1981; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


### Krylov–Rozovskii and Liu–Röckner Variational SPDE Well-Posedness

`PaperLib.Probability.VariationalSPDE.WellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/VariationalSPDE/WellPosedness.lean) · 17 public theorems · 0 definitions · 881 lines

Canonical well-posedness pillars, global consequences, concrete SPDE instantiations, and unconditional base cases under standard Lean axioms and hypothesis-sharpness counterexamples for coercive-monotone variational SPDEs on a separable Gelfand triple $V \hookrightarrow H \hookrightarrow V^*$:

1. **Canonical Krylov–Rozovskii / Liu–Röckner pillars (`megatheorem`)**:
- `ProbabilityTheory.exists_isVariationalSPDESolution` (Krylov–Rozovskii 1979; Prévôt–Röckner 2007 / Liu–Röckner 2015, Theorem 4.2.4): existence of a variational SPDE solution `(u, X)` on `[0, T]` for every `ℱ 0`-strongly measurable `X₀ ∈ L^2(P; H)`.
- `ProbabilityTheory.IsVariationalSPDESolution.hasVariationalDifferenceEnergy` (Krylov–Rozovskii 1979, Theorem 3.2; Liu–Röckner 2015, Theorem 4.2.5): two-solution difference variational Itô energy identity `HasVariationalDifferenceEnergy` on `[0, T]`.
2. **Under standard Lean axioms, cubic Allen–Cahn admissibility bridge**: `ProbabilityTheory.isCoerciveMonotoneVariationalSPDE_cubicAllenCahn` on any complete real Hilbert space `H` with `p = 4`, `θ = κ > 0`, and constant Hilbert–Schmidt diffusion `B₀`.
3. **Global well-posedness and concrete SPDE consequences (`@[megatheorem_corollary]`)**: unconditional $L^2(\Omega; H)$ continuous dependence, pathwise indistinguishability of `X` and `(dt|_{[0, T]} ⊗ P)`-a.e. uniqueness of `u`, global existence-and-uniqueness with Grönwall $H$-energy and $V$-dissipation bounds, literal Liu–Röckner sublinear dual-growth well-posedness, Gårding affine-drift + additive-noise well-posedness, and defocusing cubic Allen–Cahn SPDE well-posedness.
4. **Unmarked (under standard Lean axioms) base-case witnesses and sharpness counterexamples**: damped linear evolution on any complete Hilbert space and concretely on `EuclideanSpace ℝ (Fin 2)` (with two distinct non-constant solutions and exact difference energy), stationary restoring-drift realization with a non-identity weighted diagonal embedding, finite-time superlinear blowup non-existence for $A(v) = v^3$ on $\mathbb{R}$, and failure of coercive-monotone admissibility for $A(v) = v^3$.

**Main declarations**

- `ProbabilityTheory.exists_isVariationalSPDESolution`, `ProbabilityTheory.IsVariationalSPDESolution.hasVariationalDifferenceEnergy`
- `ProbabilityTheory.IsStronglyProgressiveOn.hilbertSchmidtNorm_sq`, `ProbabilityTheory.isCoerciveMonotoneVariationalSPDE_cubicAllenCahn`
- `ProbabilityTheory.IsVariationalSPDESolution.continuous_dependence_of_coerciveMonotone`, `ProbabilityTheory.IsVariationalSPDESolution.pathwise_unique_of_coerciveMonotone`, `ProbabilityTheory.exists_unique_isVariationalSPDESolution`, `ProbabilityTheory.exists_unique_isVariationalSPDESolution_sublinear`, `ProbabilityTheory.exists_unique_isVariationalSPDESolution_affine`, `ProbabilityTheory.exists_unique_isVariationalSPDESolution_cubicAllenCahn`
- `ProbabilityTheory.isCoerciveMonotoneVariationalSPDE_dampedLinear`, `ProbabilityTheory.isVariationalSPDESolution_dampedLinear`, `ProbabilityTheory.hasVariationalDifferenceEnergy_dampedLinear`, `ProbabilityTheory.exists_dampedLinear_wellPosedness_baseCase_finTwo`, `ProbabilityTheory.exists_stationary_baseCase_weightedDiag`, `ProbabilityTheory.not_exists_isVariationalSPDESolution_superlinear_blowup`, `ProbabilityTheory.not_isCoerciveMonotoneVariationalSPDE_cubic_antidissipative`

**Literature-linked results**

- *theorem, exact match* — Krylov-Rozovskii-Pardoux existence, pathwise uniqueness, continuous dependence, and stochastic cubic Allen-Cahn well-posedness on Gelfand triples. (17 declarations; Krylov & Rozovskii 1981; Pardoux 1980; Liu & Röckner 2010)

**Sources**: [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Krylov & Rozovskii 1981](https://doi.org/10.1007/bf01084893), *Stochastic evolution equations*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*; [Liu & Röckner 2010](https://doi.org/10.1016/j.jfa.2010.05.012), *SPDE in Hilbert space with locally monotone coefficients*


