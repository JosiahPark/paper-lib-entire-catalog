# Finite Volume — UnstaggeredCentral – WellBalanced

Area `PaperLib.NumericalAnalysis.FiniteVolume` of DeepMind's PaperLib: 81 modules, 3,697 public theorems, 662 definitions. This file is part 2 of 2 (10 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UnstaggeredCentral/ConstrainedTransport` | 51 | Constrained Transport Divergence Cleaning for Unstaggered Central Schemes |
| `UnstaggeredCentral/Limiter` | 51 | Three-Argument Minmod and MC-$\theta$ Slope Limiters |
| `UnstaggeredCentral/Projection` | 100 | Two-Dimensional Unstaggered Central Projections and Space-Time Balance |
| `VanAlbadaLimiter` | 23 | van Albada Slope Limiter |
| `VanAlbadaLimiterExt` | 33 | van Albada Slope Limiter |
| `VanLeerLimiter` | 13 | Regularized van Leer Slope Limiter |
| `WENO` | 69 | WENO-Z Nonlinear Weights, Compact WENO Reconstruction, and Bivariate Smoothness Indicators |
| `WeakConservation` | 52 | Multidimensional Weak Conservation Laws and Polytopal Cell Gauss–Green |
| `WeakConvergence1D` | 1 | 1D Lax–Wendroff Weak Convergence for Conservative Finite-Volume Schemes |
| `WellBalanced` | 60 | Well-Balanced Reconstruction and Subtracted Quadrature Schemes for Balance Laws |

### Constrained Transport Divergence Cleaning for Unstaggered Central Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.UnstaggeredCentral.ConstrainedTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/UnstaggeredCentral/ConstrainedTransport.lean) · 51 public theorems · 11 definitions · 545 lines

Flags: 1 formalization caveat

Reusable finite-volume theory for the two-dimensional unstaggered central constrained transport method (CTM) on uniform Cartesian grids indexed by `ℤ × ℤ`:

1. **Centered 2D discrete divergence and four-cell averages** (`\label{def:uc-ctm-operators}`): `centralDiv2D` linked to 1D `centralDiff` (`centralDiv2D_eq_centralDiff`), linearity and constant-vanishing laws (`centralDiv2D_zero`, `centralDiv2D_const`, `centralDiv2D_add`, `centralDiv2D_smul`), bilinear four-cell main-to-staggered and staggered-to-main averaging operators `cellAvgToStag` and `stagAvgToMain` over arbitrary real modules `[AddCommGroup E] [Module ℝ E]`, and exact commutation with `centralDiv2D` (`centralDiv2D_cellAvgToStag`, `centralDiv2D_stagAvgToMain`).
2. **Induction potential and two-stage CTM updates** (`\label{def:uc-ctm-operators}`): out-of-plane electric potential `inductionOmega`, midpoint staggered potential `ctmStagMidpointOmega`, staggered updates `ctmStagUpdateX` / `ctmStagUpdateY`, main-grid updates `ctmMainUpdateX` / `ctmMainUpdateY`, single step `ctmMainStep`, multi-step iteration `ctmIterate`, and constant-state preservation (`ctmMainUpdateX_const`, `ctmMainUpdateY_const`).
3. **Exact discrete divergence preservation** (`\label{thm:uc-ctm-divergence-free}`): `centralDiv2D_ctmStagUpdate` (four-cell average identity for arbitrary `Ωhalf`), `centralDiv2D_ctmStagUpdate_eq_zero`, `centralDiv2D_ctmMainUpdate` (nine-point average identity), `centralDiv2D_ctmMainUpdate_eq_zero`, and inductive `k`-step persistence under any sequence of midpoint potentials (`centralDiv2D_ctmStep_iterate`).
4. **Positive and negative witnesses** (`\label{prop:uc-ctm-witnesses}`): concrete nonzero electric potential preserving `centralDiv2D = 0` versus a sign-flipped induction update violating `centralDiv2D = 0`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteVolume`: `centralDiv2D`, `centralDiv2D_def`, `centralDiv2D_eq_centralDiff`, `centralDiv2D_zero`, `centralDiv2D_const`, `centralDiv2D_add`, `centralDiv2D_sub`, `centralDiv2D_smul`, `cellAvgToStag`, `cellAvgToStag_def`, `cellAvgToStag_zero`, `cellAvgToStag_const`, `cellAvgToStag_add`, `cellAvgToStag_sub`, `cellAvgToStag_smul`, `stagAvgToMain`, `stagAvgToMain_def`, `stagAvgToMain_zero`, `stagAvgToMain_const`, `stagAvgToMain_add`, `stagAvgToMain_sub`, `stagAvgToMain_smul`, `centralDiv2D_cellAvgToStag`, `centralDiv2D_stagAvgToMain`, `inductionOmega`, `inductionOmega_def`, `inductionOmega_zero_vel`, `inductionOmega_zero_mag`, `inductionOmega_self`, `ctmStagMidpointOmega`, `ctmStagMidpointOmega_def`, `ctmStagMidpointOmega_zero`, `ctmStagMidpointOmega_const`, `ctmStagUpdateX`, `ctmStagUpdateX_def`, `ctmStagUpdateX_zero_dt`, `ctmStagUpdateX_const`, `ctmStagUpdateY`, `ctmStagUpdateY_def`, `ctmStagUpdateY_zero_dt`, `ctmStagUpdateY_const`, `ctmMainUpdateX`, `ctmMainUpdateX_def`, `ctmMainUpdateX_zero_dt`, `ctmMainUpdateX_const`, `ctmMainUpdateY`, `ctmMainUpdateY_def`, `ctmMainUpdateY_zero_dt`, `ctmMainUpdateY_const`, `ctmMainStep`, `ctmMainStep_def`, `ctmMainStep_fst`, `ctmMainStep_snd`, `ctmIterate`, `ctmIterate_zero`, `ctmIterate_succ`, `centralDiv2D_ctmStagUpdate`, `centralDiv2D_ctmStagUpdate_eq_zero`, `centralDiv2D_ctmMainUpdate`, `centralDiv2D_ctmMainUpdate_eq_zero`, `centralDiv2D_ctmStep_iterate`, `centralDiv2D_seq_eq_zero_of_ctmMainUpdate`.

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Touma 2010](https://doi.org/10.1016/j.apnum.2010.02.006), *Unstaggered central schemes with constrained transport treatment for ideal and shallow water magnetohydrodynamics*; [Tóth 2000](https://doi.org/10.1006/jcph.2000.6519), *The ∇·B=0 Constraint in Shock-Capturing Magnetohydrodynamics Codes*; [Jiang & Tadmor 1998](https://doi.org/10.1137/s106482759631041x), *Nonoscillatory Central Schemes for Multidimensional Hyperbolic Conservation Laws*


### Three-Argument Minmod and MC-$\theta$ Slope Limiters

`PaperLib.NumericalAnalysis.FiniteVolume.UnstaggeredCentral.Limiter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/UnstaggeredCentral/Limiter.lean) · 51 public theorems · 5 definitions · 430 lines

Flags: 1 formalization caveat

Reusable three-argument minmod and monotonized-central (MC-$\theta$) slope limiter infrastructure for unstaggered central finite-volume schemes directly on `ℝ`, `ℤ → ℝ`, and `ℤ → ℤ → (ι → ℝ)`:

1. **Three-argument minmod limiter** (`\label{def:uc-lim-minmod-three}`): `minmodThree`, equivalence with nested two-argument `minmod` (`minmodThree_eq_minmod_minmod`), idempotence, zero absorption, argument-swap symmetries, oddness, positive homogeneity and division scaling, contraction bounds (`abs_minmodThree_le_min`, `abs_minmodThree_le_left`, `abs_minmodThree_le_mid`, `abs_minmodThree_le_right`), sign preservation, and opposite-sign clipping.
2. **MC-$\theta$ difference and slope limiters** (`\label{prop:uc-lim-mc-theta-properties}`): 1D limited difference `mcThetaDiff`, cell slope `mcThetaSlope`, and 2D componentwise directional differences `mcThetaDiffX` and `mcThetaDiffY` on `ℤ → ℤ → (ι → ℝ)`, with zero and constant annihilation, exactness on affine states for `1 ≤ θ` (`mcThetaDiff_affine`, `mcThetaSlope_affine`), extremum clipping (`mcThetaDiff_eq_zero_of_extremum`), central and `θ`-scaled one-sided contraction bounds (`abs_mcThetaDiff_le_central`, `abs_mcThetaDiff_le_theta_diff`), oddness, positive scaling, shift invariance (`mcThetaDiff_add_const`), and directional symmetry/scaling in 2D.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteVolume`: `minmodThree`, `minmodThree_def`, `minmodThree_eq_minmod_minmod`, `minmodThree_self`, `minmodThree_zero_left`, `minmodThree_zero_mid`, `minmodThree_zero_right`, `minmodThree_comm_left_mid`, `minmodThree_comm_mid_right`, `minmodThree_comm_left_right`, `minmodThree_neg`, `minmodThree_mul_of_nonneg`, `minmodThree_div_of_pos`, `abs_minmodThree_le_min`, `abs_minmodThree_le_left`, `abs_minmodThree_le_mid`, `abs_minmodThree_le_right`, `minmodThree_nonneg_of_nonneg`, `minmodThree_nonpos_of_nonpos`, `minmodThree_eq_zero_of_mul_nonpos_left_mid`, `minmodThree_eq_zero_of_mul_nonpos_mid_right`, `minmodThree_eq_zero_of_mul_nonpos_left_right`, `mcThetaDiff`, `mcThetaDiff_def`, `mcThetaDiff_zero`, `mcThetaDiff_const`, `mcThetaDiff_affine`, `mcThetaDiff_eq_zero_of_extremum`, `abs_mcThetaDiff_le_central`, `abs_mcThetaDiff_le_theta_diff`, `mcThetaDiff_neg`, `mcThetaDiff_mul_of_nonneg`, `mcThetaDiff_add_const`, `mcThetaSlope`, `mcThetaSlope_def`, `mcThetaSlope_zero`, `mcThetaSlope_const`, `mcThetaSlope_affine`, `mcThetaSlope_eq_zero_of_extremum`, `mcThetaSlope_neg`, `mcThetaSlope_mul_of_nonneg`, `mcThetaSlope_add_const`, `mcThetaDiffX`, `mcThetaDiffX_def`, `mcThetaDiffY`, `mcThetaDiffY_def`, `mcThetaDiffX_zero`, `mcThetaDiffY_zero`, `mcThetaDiffX_const`, `mcThetaDiffY_const`, `mcThetaDiffX_neg`, `mcThetaDiffY_neg`, `mcThetaDiffX_smul_of_nonneg`, `mcThetaDiffY_smul_of_nonneg`, `mcThetaDiffX_add_const`, `mcThetaDiffY_add_const`.

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [van Leer 1977](https://doi.org/10.1016/0021-9991(77)90095-x), *Towards the ultimate conservative difference scheme. IV. A new approach to numerical convection*; [Nessyahu & Tadmor 1990](https://doi.org/10.1016/0021-9991(90)90260-8), *Non-oscillatory central differencing for hyperbolic conservation laws*; [Jiang & Tadmor 1998](https://doi.org/10.1137/s106482759631041x), *Nonoscillatory Central Schemes for Multidimensional Hyperbolic Conservation Laws*


### Two-Dimensional Unstaggered Central Projections and Space-Time Balance

`PaperLib.NumericalAnalysis.FiniteVolume.UnstaggeredCentral.Projection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/UnstaggeredCentral/Projection.lean) · 100 public theorems · 18 definitions · 1,073 lines

Flags: 2 formalization caveats

Reusable 2D Cartesian finite-volume unstaggered central (UC) projection operators, quadrature derivations, quadratic exactness, space-time divergence-balance identities, and well-balanced error-function step invariance on canonical real modules and Banach spaces:

1. **2D grid operators and projections** (`\label{def:uc-proj-averages-projections}`): `avgX`, `avgY`, `stagAvgX`, `stagAvgY`, `jumpX`, `jumpY`, `stagJumpX`, `stagJumpY`, `forwardDiffX`, `forwardDiffY`, `forwardProj2D`, `backwardProj2D` over `[AddCommGroup E]` / `[Module ℝ E]`.
2. **Quadratic exactness** (`\label{thm:uc-proj-quadratic-exact}`): `forwardProj2D_quadratic` and `backwardProj2D_quadratic` over `ℝ` for bivariate quadratics.
3. **Exact 2D Lebesgue integral derivation** (`\label{thm:uc-proj-quadrature}`): `cellRecon2D`, `stagRecon2D`, `forwardProj2D_eq_sum_integral`, and `backwardProj2D_eq_sum_integral` over `[NormedAddCommGroup E]`, `[NormedSpace ℝ E]`, `[CompleteSpace E]`.
4. **Exact 2D space-time divergence-balance identity** (`\label{thm:uc-proj-spacetime-balance}`): `spacetime_divergence_integral_eq`, `spacetime_balance_integral_eq`, and `spacetime_cellAverage_balance_eq` for $C^1$ fields satisfying $w_t + F_x + G_y = S$ on $[x_0, x_1] \times [y_0, y_1] \times [t_0, t_1]$.
5. **General well-balanced error-function step theorem** (`\label{thm:uc-proj-well-balanced-step}`): `ucErrorPredictor`, `ucErrorEvolution`, `ucErrorBackward`, and `ucWellBalancedStep` preserving zero perturbation for $k$-step `Nat.iterate`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteVolume`: `avgX`, `avgY`, `stagAvgX`, `stagAvgY`, `jumpX`, `jumpY`, `stagJumpX`, `stagJumpY`, `forwardDiffX`, `forwardDiffY`, `forwardProj2D`, `backwardProj2D`, `forwardProj2D_zero`, `backwardProj2D_zero`, `forwardProj2D_const`, `backwardProj2D_const`, `forwardProj2D_add`, `forwardProj2D_smul`, `backwardProj2D_add`, `backwardProj2D_smul`, `forwardProj2D_quadratic`, `backwardProj2D_quadratic`, `cellRecon2D`, `stagRecon2D`, `forwardProj2D_eq_sum_integral`, `backwardProj2D_eq_sum_integral`, `spacetime_divergence_integral_eq`, `spacetime_balance_integral_eq`, `spacetime_cellAverage_balance_eq`, `ucErrorPredictor`, `ucErrorEvolution`, `ucErrorBackward`, `ucWellBalancedStep`, `ucErrorPredictor_zero`, `ucErrorEvolution_zero`, `ucErrorBackward_zero`, `ucWellBalancedStep_zero`, `ucWellBalancedStep_iterate_zero`.

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Jiang & Tadmor 1998](https://doi.org/10.1137/s106482759631041x), *Nonoscillatory Central Schemes for Multidimensional Hyperbolic Conservation Laws*; [Touma, Koley & Klingenberg 2016](https://doi.org/10.1137/140992667), *Well-Balanced Unstaggered Central Schemes for the Euler Equations with Gravitation*; [Touma & Khankan 2011](https://doi.org/10.1016/j.amc.2011.11.059), *Well-balanced unstaggered central schemes for one and two-dimensional shallow water equation systems*


### van Albada Slope Limiter

`PaperLib.NumericalAnalysis.FiniteVolume.VanAlbadaLimiter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/VanAlbadaLimiter.lean) · 23 public theorems · 2 definitions · 297 lines

Flags: 1 formalization caveat

Algebraic identities, symmetry, sign preservation, Sweby TVD bounds, and sharp magnitude estimates for the ratio-form and regularized two-argument symmetric van Albada (1982) finite-volume slope limiters: $$\phi_{\mathrm{VA}}(r) = \frac{r^2 + r}{r^2 + 1}, \qquad \mathrm{VA}_\varepsilon(a, b) = \frac{(a^2 + \varepsilon^2) b + (b^2 + \varepsilon^2) a}{a^2 + b^2 + 2\varepsilon^2}.$$

**Main declarations**

- Ratio-form limiter `NumericalAnalysis.FiniteVolume.vanAlbadaLimiter`: `vanAlbadaLimiter_apply`, `vanAlbadaLimiter_zero`, `vanAlbadaLimiter_one`, `vanAlbadaLimiter_neg_one`, `vanAlbadaLimiter_symm`, `vanAlbadaLimiter_nonneg_of_nonneg`, `vanAlbadaLimiter_le_two`, `vanAlbadaLimiter_le_two_mul_of_nonneg`, `vanAlbadaLimiter_sweby_bounds`, `vanAlbadaLimiter_le_one_add_sqrt_two_div_two`, `vanAlbadaLimiter_one_add_sqrt_two`, `abs_vanAlbadaLimiter_le_one_add_sqrt_two_div_two`.
- Regularized symmetric slope form `NumericalAnalysis.FiniteVolume.vanAlbadaSlope`: `vanAlbadaSlope_apply`, `vanAlbadaSlope_comm`, `vanAlbadaSlope_neg`, `vanAlbadaSlope_self`, `vanAlbadaSlope_zero_left`, `vanAlbadaSlope_zero_right`, `vanAlbadaSlope_zero_eq_mul_limiter`, `vanAlbadaSlope_nonneg_of_nonneg`, `vanAlbadaSlope_nonpos_of_nonpos`, `abs_vanAlbadaSlope_le_max`, `abs_vanAlbadaSlope_zero_le_min`.

**Literature-linked results**

- *theorem, exact match* — Symmetry, Sweby TVD admissibility, sharp (1 + √2)/2 bound, and sign/magnitude preservation for the van Albada limiter. (7 declarations; Sweby 1984; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Sweby 1984](https://doi.org/10.1137/0721062), *High Resolution Schemes Using Flux Limiters for Hyperbolic Conservation Laws*


### van Albada Slope Limiter

`PaperLib.NumericalAnalysis.FiniteVolume.VanAlbadaLimiterExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/VanAlbadaLimiterExt.lean) · 33 public theorems · 2 definitions · 510 lines

Flags: 1 formalization caveat

Algebraic identities, symmetry, homogeneity, smoothness, global Lipschitz continuity, and sharp slope-ratio and adjacent-slope difference estimates for the regularized and simplified two-argument van Albada (1982) slope limiters $$\mathrm{VA}_\varepsilon(a, b) = \frac{(a^2 + \varepsilon^2) b + (b^2 + \varepsilon^2) a}{a^2 + b^2 + 2\varepsilon^2}, \qquad \mathrm{VA}(a, b) = \frac{a^2 b + a b^2}{a^2 + b^2}.$$

**Main declarations**

- `NumericalAnalysis.FiniteVolume`:
- Regularized limiter: `vanAlbadaEps`, `vanAlbadaEps_def`, `vanAlbadaEps_eq_central_factor`, `vanAlbadaEps_comm`, `vanAlbadaEps_neg`, `vanAlbadaEps_self`, `vanAlbadaEps_zero_eps`.
- Simplified limiter: `vanAlbada`, `vanAlbada_def`, `vanAlbada_eq_vanAlbadaEps_zero`, `vanAlbada_eq_central_factor`, `vanAlbada_comm`, `vanAlbada_neg`, `vanAlbada_zero_left`, `vanAlbada_zero_right`, `vanAlbada_self`, `vanAlbada_mul`, `vanAlbada_div`, `vanAlbada_one_left`, `vanAlbada_one_right`.
- Regularity and Lipschitz continuity: `hasDerivAt_vanAlbada_one`, `abs_deriv_vanAlbada_one_le`, `contDiff_vanAlbada_one`, `abs_vanAlbada_one_sub_le`, `abs_vanAlbada_sub_le`.
- Sharp slope-ratio and adjacent-slope estimates: `abs_vanAlbada_sub_half_right_le`, `abs_vanAlbada_sub_half_left_le`, `vanAlbada_div_right_mem_Icc`, `vanAlbada_div_left_mem_Icc`, `abs_vanAlbada_le_right`, `abs_vanAlbada_le_left`, `abs_vanAlbada_sub_vanAlbada_le`, `vanAlbada_one_add_sqrt_two`, `vanAlbada_one_sub_sqrt_two`, `vanAlbada_diff_sharp`.

**Literature-linked results**

- *theorem, exact match* — C^∞ smoothness of the normalized van Albada profile, global Lipschitz continuity, and sharp adjacent-slope difference estimates. (7 declarations; Sweby 1984; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Sweby 1984](https://doi.org/10.1137/0721062), *High Resolution Schemes Using Flux Limiters for Hyperbolic Conservation Laws*


### Regularized van Leer Slope Limiter

`PaperLib.NumericalAnalysis.FiniteVolume.VanLeerLimiter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/VanLeerLimiter.lean) · 13 public theorems · 1 definitions · 161 lines

Flags: 1 formalization caveat

Algebraic, symmetry, sign-preservation, and total-variation-diminishing (TVD) contraction bounds for the regularized two-argument van Leer (1974) slope limiter $$\mathrm{VL}_\varepsilon(a, b) = \frac{\mathrm{sign}(a) + \mathrm{sign}(b)}{2}\,\frac{2|a||b|}{|a| + |b| + \varepsilon}$$ with regularization parameter $\varepsilon \ge 0$.

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `vanLeerLimiter`, `vanLeerLimiter_def`, `vanLeerLimiter_comm`, `vanLeerLimiter_zero_left`, `vanLeerLimiter_zero_right`, `vanLeerLimiter_eq_zero_of_mul_nonpos`, `vanLeerLimiter_of_pos`, `vanLeerLimiter_of_neg`, `vanLeerLimiter_nonneg_of_nonneg`, `vanLeerLimiter_nonpos_of_nonpos`, `abs_vanLeerLimiter_le_two_min`, `abs_vanLeerLimiter_le_two_left`, `abs_vanLeerLimiter_le_two_right`, `vanLeerLimiter_self`.

**Literature-linked results**

- *theorem, exact match* — Symmetry, extremum clipping, sign preservation, and factor-of-two TVD contraction bounds for van Leer's slope limiter. (6 declarations; van Leer 1974; Sweby 1984)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [van Leer 1974](https://doi.org/10.1016/0021-9991(74)90019-9), *Towards the ultimate conservative difference scheme. II. Monotonicity and conservation combined in a second-order scheme*; [Sweby 1984](https://doi.org/10.1137/0721062), *High Resolution Schemes Using Flux Limiters for Hyperbolic Conservation Laws*


### WENO-Z Nonlinear Weights, Compact WENO Reconstruction, and Bivariate Smoothness Indicators

`PaperLib.NumericalAnalysis.FiniteVolume.WENO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/WENO.lean) · 69 public theorems · 9 definitions · 911 lines

Finite-volume WENO infrastructure built directly on canonical `Fin (m + 1) → ℝ`, arbitrary real modules `Module ℝ E`, multivariate polynomials `MvPolynomial (Fin 2) ℝ`, and two-dimensional Lebesgue measure `MeasureTheory.volume` (zero proxy structures):

1. **WENO-Z nonlinear weights and stencil blending** (Borges–Carmona–Costa–Don): the global fourth-order oscillation indicator `wenoZTau`, unnormalized weights `wenoZRawWeight`, normalized simplex weights `wenoZWeight`, and linear stencil blending `wenoZBlend` over any real module. We establish nonnegativity, exact vanishing characterization `wenoZTau_eq_zero_iff`, partition of unity (`wenoZWeight_nonneg`, `wenoZWeight_pos`, `wenoZWeight_le_one`, `sum_wenoZWeight_eq_one`), recovery of optimal linear weights (`wenoZWeight_of_tau_zero`, `wenoZWeight_of_const_si`, `wenoZWeight_of_eq_si`), the exact algebraic perturbation identity `wenoZWeight_sub_linear` with sharp perturbation bounds (`abs_wenoZWeight_sub_linear_le_of_le`, `abs_wenoZWeight_sub_linear_le`), monotonicity and discontinuity weight suppression (`wenoZWeight_div_linear_le_of_le`, `wenoZWeight_div_linear_lt_of_lt`, `wenoZWeight_le_ratio_of_le`, `wenoZWeight_le_factored_ratio`), constant reproduction (`wenoZBlend_const`), and exact preservation of arbitrary linear functionals (`wenoZBlend_map_linear`, covering cell-average conservation).
2. **Compact WENO (CWENO) central polynomial reconstruction** (Levy–Puppo–Russo): the central stencil reconstruction `cwenoCentral`, assembled stencil family `cwenoStencils`, and full nonlinear reconstruction `cwenoRecon` on any real vector space. We establish exact recovery of the optimal high-order polynomial under linear weights (`cweno_optimal_combination`), constant reproduction (`cwenoCentral_const`, `cwenoRecon_const`), smooth-limit recovery (`cwenoRecon_eq_pOpt_of_tau_zero`, `cwenoRecon_eq_pOpt_of_const_si`), the exact reconstruction deviation identity `cwenoRecon_sub_pOpt`, and exact preservation of linear functionals (`cwenoCentral_map_linear`, `cwenoRecon_map_linear`).
3. **Bivariate Jiang–Shu smoothness indicator on `MvPolynomial (Fin 2) ℝ`**: iterated formal partial derivatives `mvPolyPartial` and the 2D $L^2$ smoothness indicator `bivSmoothnessIndicator` integrated over any set `V : Set (Fin 2 → ℝ)` with respect to `MeasureTheory.volume`. We establish nonnegativity (`bivSmoothnessIndicator_nonneg`), vanishing on constants (`bivSmoothnessIndicator_C`), constant-shift invariance (`bivSmoothnessIndicator_add_C`), quadratic homogeneity (`bivSmoothnessIndicator_smul`), and the exact closed-form evaluation on arbitrary bivariate affine polynomials (`bivSmoothnessIndicator_affine`, `bivSmoothnessIndicator_affine_pos`, `bivSmoothnessIndicator_affine_unitSquare`).

**Main declarations**

- WENO-Z weights & blending: `NumericalAnalysis.FiniteVolume.wenoZTau`, `NumericalAnalysis.FiniteVolume.wenoZRawWeight`, `NumericalAnalysis.FiniteVolume.wenoZWeight`, `NumericalAnalysis.FiniteVolume.wenoZBlend`, `NumericalAnalysis.FiniteVolume.wenoZTau_nonneg`, `NumericalAnalysis.FiniteVolume.wenoZTau_const`, `NumericalAnalysis.FiniteVolume.wenoZTau_eq_zero_iff`, `NumericalAnalysis.FiniteVolume.wenoZTau_ge_of_succ`, `NumericalAnalysis.FiniteVolume.wenoZRawWeight_ge_linear`, `NumericalAnalysis.FiniteVolume.wenoZRawWeight_pos`, `NumericalAnalysis.FiniteVolume.sum_wenoZRawWeight_pos`, `NumericalAnalysis.FiniteVolume.wenoZWeight_nonneg`, `NumericalAnalysis.FiniteVolume.wenoZWeight_pos`, `NumericalAnalysis.FiniteVolume.wenoZWeight_le_one`, `NumericalAnalysis.FiniteVolume.sum_wenoZWeight_eq_one`, `NumericalAnalysis.FiniteVolume.wenoZWeight_of_tau_zero`, `NumericalAnalysis.FiniteVolume.wenoZWeight_of_const_si`, `NumericalAnalysis.FiniteVolume.wenoZWeight_of_eq_si`, `NumericalAnalysis.FiniteVolume.wenoZWeight_sub_linear`, `NumericalAnalysis.FiniteVolume.abs_wenoZWeight_sub_linear_le_of_le`, `NumericalAnalysis.FiniteVolume.abs_wenoZWeight_sub_linear_le`, `NumericalAnalysis.FiniteVolume.wenoZWeight_div_linear_le_of_le`, `NumericalAnalysis.FiniteVolume.wenoZWeight_div_linear_lt_of_lt`, `NumericalAnalysis.FiniteVolume.wenoZWeight_le_ratio_of_le`, `NumericalAnalysis.FiniteVolume.wenoZWeight_le_factored_ratio`, `NumericalAnalysis.FiniteVolume.wenoZBlend_const`, `NumericalAnalysis.FiniteVolume.wenoZBlend_map_linear`, `NumericalAnalysis.FiniteVolume.wenoZWeight_twoStencil_witness`.
- Compact WENO reconstruction: `NumericalAnalysis.FiniteVolume.cwenoCentral`, `NumericalAnalysis.FiniteVolume.cwenoStencils`, `NumericalAnalysis.FiniteVolume.cwenoRecon`, `NumericalAnalysis.FiniteVolume.cweno_optimal_combination`, `NumericalAnalysis.FiniteVolume.cwenoCentral_const`, `NumericalAnalysis.FiniteVolume.cwenoCentral_map_linear`, `NumericalAnalysis.FiniteVolume.cwenoRecon_eq_pOpt_of_tau_zero`, `NumericalAnalysis.FiniteVolume.cwenoRecon_eq_pOpt_of_const_si`, `NumericalAnalysis.FiniteVolume.cwenoRecon_const`, `NumericalAnalysis.FiniteVolume.cwenoRecon_sub_pOpt`, `NumericalAnalysis.FiniteVolume.cwenoRecon_map_linear`.
- Bivariate smoothness indicator: `NumericalAnalysis.FiniteVolume.mvPolyPartial`, `NumericalAnalysis.FiniteVolume.bivSmoothnessIndicator`, `NumericalAnalysis.FiniteVolume.mvPolyPartial_C`, `NumericalAnalysis.FiniteVolume.bivSmoothnessIndicator_nonneg`, `NumericalAnalysis.FiniteVolume.bivSmoothnessIndicator_C`, `NumericalAnalysis.FiniteVolume.bivSmoothnessIndicator_add_C`, `NumericalAnalysis.FiniteVolume.bivSmoothnessIndicator_smul`, `NumericalAnalysis.FiniteVolume.bivSmoothnessIndicator_affine`, `NumericalAnalysis.FiniteVolume.ofReal_bivSmoothnessIndicator_affine`, `NumericalAnalysis.FiniteVolume.bivSmoothnessIndicator_affine_pos`, `NumericalAnalysis.FiniteVolume.bivSmoothnessIndicator_affine_unitSquare`.

**Literature-linked results**

- *theorem, exact match* — Optimal-weight recovery and deviation bounds for WENO-Z weights, exactness of CWENO reconstruction, and nonnegativity/affine evaluation of bivariate smoothness indicators. (8 declarations; Borges, Carmona, Costa & Don 2008; Castro, Costa & Don 2011; Levy, Puppo & Russo 2000; Shu 2020)

**Sources**: [Hesthaven 2018](https://doi.org/10.1137/1.9781611975109), *Numerical Methods for Conservation Laws*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Borges, Carmona, Costa & Don 2008](https://doi.org/10.1016/j.jcp.2007.11.038), *An improved weighted essentially non-oscillatory scheme for hyperbolic conservation laws*; [Castro, Costa & Don 2011](https://doi.org/10.1016/j.jcp.2010.11.028), *High order weighted essentially non-oscillatory WENO-Z schemes for hyperbolic conservation laws*; [Liu, Osher & Chan 1994](https://doi.org/10.1006/jcph.1994.1187), *Weighted Essentially Non-oscillatory Schemes*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*; [Levy, Puppo & Russo 1999](https://doi.org/10.1051/m2an:1999152), *Central WENO schemes for hyperbolic systems of conservation laws*; [Levy, Puppo & Russo 2000](https://doi.org/10.1137/s1064827599359461), *Compact Central WENO Schemes for Multidimensional Conservation Laws*; [Shu 2020](https://doi.org/10.1017/s0962492920000057), *Essentially non-oscillatory and weighted essentially non-oscillatory schemes*


### Multidimensional Weak Conservation Laws and Polytopal Cell Gauss–Green

`PaperLib.NumericalAnalysis.FiniteVolume.WeakConservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/WeakConservation.lean) · 52 public theorems · 8 definitions · 1,212 lines

Reusable finite-volume foundations on canonical Euclidean coordinate spaces `Fin d → ℝ`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Multidimensional scalar weak conservation solutions (`IsWeakConservationSolution`)**: local integrability of the initial datum `u₀`, state `u`, and flux composition `f ∘ u`, together with the distributional weak formulation of $\partial_t u + \nabla \cdot f(u) = 0$ on $(0, \infty) \times \mathbb{R}^d$ with initial trace $u_0$, classical-to-weak soundness (`isWeakConservationSolution_of_classical`), constant-state solutions, and non-solution witnesses (`not_isWeakConservationSolution_const_mismatch`).
2. **Polytopal cell Gauss–Green identity (`HasCellGaussGreen`) and affine parallelepiped witness**: abstract cell divergence identity for constant flux vectors against $C^1$ test functions, its closed-cell normal cancellation corollary (`HasCellGaussGreen.sum_faceInt_const_eq_zero`), and a concrete verification on every nondegenerate $(n + 1)$-dimensional affine parallelepiped $p + L([0, 1]^{n + 1})$ via `ContinuousLinearEquiv.integral_divergence_affineFluxPullback`.
3. **Uniform Cartesian cube mesh**: scaling equivalence `uniformCubeEquiv`, cell geometry `uniformCubeCell`, Lebesgue volume, a.e. disjointness, local finiteness, neighbor-swap involution `uniformCubeSwap`, and face-integral compatibility.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteVolume.IsWeakConservationSolution`, `PaperLib.NumericalAnalysis.FiniteVolume.isWeakConservationSolution_iff`, `PaperLib.NumericalAnalysis.FiniteVolume.IsWeakConservationSolution.locallyIntegrable_init`, `PaperLib.NumericalAnalysis.FiniteVolume.IsWeakConservationSolution.locallyIntegrable_state`, `PaperLib.NumericalAnalysis.FiniteVolume.IsWeakConservationSolution.locallyIntegrable_flux`, `PaperLib.NumericalAnalysis.FiniteVolume.IsWeakConservationSolution.weak_eq`, `PaperLib.NumericalAnalysis.FiniteVolume.isWeakConservationSolution_const`, `PaperLib.NumericalAnalysis.FiniteVolume.not_isWeakConservationSolution_const_mismatch`, `PaperLib.NumericalAnalysis.FiniteVolume.isWeakConservationSolution_of_classical`, `PaperLib.NumericalAnalysis.FiniteVolume.HasCellGaussGreen`, `PaperLib.NumericalAnalysis.FiniteVolume.hasCellGaussGreen_iff`, `PaperLib.NumericalAnalysis.FiniteVolume.HasCellGaussGreen.sum_faceInt_const_eq_zero`, `PaperLib.NumericalAnalysis.FiniteVolume.parallelepipedFaceInt`, `PaperLib.NumericalAnalysis.FiniteVolume.parallelepipedFaceInt_linear`, `PaperLib.NumericalAnalysis.FiniteVolume.parallelepipedFaceNormal`, `PaperLib.NumericalAnalysis.FiniteVolume.hasCellGaussGreen_affineParallelepiped`, `PaperLib.NumericalAnalysis.FiniteVolume.not_hasCellGaussGreen_unitCube_zeroFaceInt`, `PaperLib.NumericalAnalysis.FiniteVolume.uniformCubeEquiv`, `PaperLib.NumericalAnalysis.FiniteVolume.uniformCubeOrigin`, `PaperLib.NumericalAnalysis.FiniteVolume.uniformCubeCell`, `PaperLib.NumericalAnalysis.FiniteVolume.uniformCubeSwap`.

**Literature-linked results**

- *theorem, exact match* — Classical-to-weak soundness, geometric face-normal closure, and cell Gauss–Green satisfaction on affine parallelepipeds and uniform Cartesian grids. (7 declarations; Lax & Wendroff 1960; Eymard, Gallouët & Herbin 2000; Shi & Shu 2018)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Lax & Wendroff 1960](https://doi.org/10.1002/cpa.3160130205), *Systems of conservation laws*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Shi & Shu 2018](https://doi.org/10.1016/j.compfluid.2017.06.018), *On local conservation of numerical methods for conservation laws*


### 1D Lax–Wendroff Weak Convergence for Conservative Finite-Volume Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.WeakConvergence1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/WeakConvergence1D.lean) · 1 public theorems · 0 definitions · 1,226 lines

Establishes the global 1D Lax–Wendroff weak convergence theorem (`tendsto_isWeakConservationSolution1D_of_conservativeFV`) directly on canonical `ℝ`, `ℤ → ℝ`, and `ℕ → ℤ → ℝ` carriers via `PaperLib.NumericalAnalysis.FiniteVolume.GridReconstruction`: given a.e. bounded convergence of $U_m = \mathrm{fvTimeSpaceApprox}(\Delta t_m, \Delta x_m, u_m)$ to $u$, initial convergence $U_m(0, \cdot) \to u_0$, and a local flux consistency/oscillation modulus $|F_m^n(j) - f(u_m^n(j))| \le \mathrm{err}_m(n, j)$ vanishing in $L^1_{\mathrm{loc}}$, proves `IsWeakConservationSolution1D f u₀ u`.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.tendsto_isWeakConservationSolution1D_of_conservativeFV`

**Literature-linked results**

- *theorem, exact match* — Global 1D Lax–Wendroff theorem showing that bounded a.e. limits of consistent conservative finite-volume schemes are weak solutions. (1 declaration; Lax & Wendroff 1960; LeVeque 2002; Godlewski & Raviart 1996)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Lax & Wendroff 1960](https://doi.org/10.1002/cpa.3160130205), *Systems of conservation laws*


### Well-Balanced Reconstruction and Subtracted Quadrature Schemes for Balance Laws

`PaperLib.NumericalAnalysis.FiniteVolume.WellBalanced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/WellBalanced.lean) · 60 public theorems · 11 definitions · 844 lines

Domain-agnostic finite-volume infrastructure for one-dimensional hyperbolic balance laws $\partial_t u + \partial_x f(u, x) = s(u, x)$ directly on real modules, normed vector spaces, and Banach spaces:

1. **Affine three-slope exactness of `minmodThree`** (`\label{prop:fvwb-minmod3-affine}`): exactness of `minmodThree` (imported from `PaperLib.NumericalAnalysis.FiniteVolume.UnstaggeredCentral.Limiter`) on affine three-point stencils (`minmodThree_slopes_affine`, `minmodThree_slopes_cellCenter_affine`).
2. **Stationary balance solutions and consistent spatial numerical fluxes** (`\label{def:fvwb-stationary-balance}`, `\label{thm:fvwb-stationary-cell-integral}`): `IsStationaryBalanceSolution` with domain monotonicity, the Banach-space cell-integral balance identity `integral_source_eq_flux_sub_of_isStationaryBalanceSolution` (and continuous-source corollary `integral_source_eq_flux_sub_of_continuousOn`), and `IsConsistentSpatialFlux` bridged to `laxFriedrichsFlux` (`isConsistentSpatialFlux_laxFriedrichsFlux`).
3. **Exact-integral, subtracted, and quadrature semi-discrete operators** (`\label{def:fvwb-semidiscrete-methods}`, `\label{thm:fvwb-semidiscrete-well-balanced}`, `\label{def:fvwb-quadrature-semidiscrete}`, `\label{thm:fvwb-quadrature-well-balanced}`): `balanceLawRhs` with zero-source reduction `forwardEuler_balanceLawRhs_zero_source_eq_conservativeUpdate` and semi-discrete equilibrium preservation `balanceLawRhs_eq_zero_of_stationary` (`balanceLawRhs_avgOp_eq_zero_of_stationary`); `subtractedBalanceLawRhs` (`subtractedBalanceLawRhs_eq_balanceLawRhs`); unit-interval quadrature nodes `cellQuadNode`, averages `cellQuadAvg`, subtracted quadrature operator `quadBalanceLawRhs` (`quadBalanceLawRhs_eq_zero_of_stationary`), and first-order flux-difference operator `firstOrderWbRhs` (`quadBalanceLawRhs_eq_firstOrderWbRhs`, `firstOrderWbRhs_eq_zero_of_stationary`).
4. **Castro–Gallardo–López–Parés (CGLP) fluctuation reconstruction** (`\label{def:fvwb-cglp-recon}`, `\label{thm:fvwb-cglp-properties}`): `cglpRecon`, stationary recovery `cglpRecon_eq_of_zero_fluctuation`, first-order reduction `cglpRecon_const_stdRecon_eq_uLoc`, cell-functional conservation (`avgOp_cglpRecon_eq`, `avgOp_cglpRecon_eq_of_avgOp_uLoc`), and fluctuation error identity and $O(\Delta x^p)$ accuracy transfer (`cglpRecon_sub_eq`, `norm_cglpRecon_sub_le`).
5. **SSP Runge–Kutta equilibrium preservation** (`\label{thm:fvwb-ssp-rk-equilibrium}`): `forwardEulerStep_eq_of_zero`, `shuOsherStages_eq_of_zero`, optimal 2-stage 2nd-order Heun SSP coefficients `shuOsherRk2Alpha` and `shuOsherRk2Beta` (`shuOsherRk2_strong_stability`), and stagewise and multi-step rollout equilibrium preservation for TVDRK2 and TVDRK3.
6. **Exponential balance-law equilibrium and sharpness witnesses** (`\label{prop:fvwb-linear-balance-witness}`): on $\partial_t u + \partial_x u = u$ with $u^\star(x) = \mathrm{e}^x$, exact equilibrium of CGLP and `firstOrderWbRhs` versus strict failure of naive piecewise-constant reconstruction on exact cell averages.

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `minmodThree_slopes_affine`, `minmodThree_slopes_cellCenter_affine`, `IsStationaryBalanceSolution`, `IsStationaryBalanceSolution.mono`, `IsStationaryBalanceSolution.hasDerivAt`, `integral_source_eq_flux_sub_of_isStationaryBalanceSolution`, `integral_source_eq_flux_sub_of_continuousOn`, `IsConsistentSpatialFlux`, `isConsistentSpatialFlux_laxFriedrichsFlux`, `balanceLawRhs`, `forwardEuler_balanceLawRhs_zero_source_eq_conservativeUpdate`, `balanceLawRhs_eq_zero_of_stationary`, `balanceLawRhs_avgOp_eq_zero_of_stationary`, `subtractedBalanceLawRhs`, `subtractedBalanceLawRhs_eq_balanceLawRhs`, `cellQuadNode`, `cellQuadNode_zero`, `cellQuadNode_one`, `cellQuadNode_half_eq_cellCenter`, `cellQuadNode_mem_Icc`, `cellQuadAvg`, `cellQuadAvg_add`, `cellQuadAvg_sub`, `cellQuadAvg_smul`, `cellQuadAvg_const`, `quadBalanceLawRhs`, `quadBalanceLawRhs_eq_zero_of_stationary`, `firstOrderWbRhs`, `quadBalanceLawRhs_eq_firstOrderWbRhs`, `firstOrderWbRhs_eq_zero_of_stationary`, `cglpRecon`, `cglpRecon_eq_of_zero_fluctuation`, `cglpRecon_const_stdRecon_eq_uLoc`, `avgOp_cglpRecon_eq`, `avgOp_cglpRecon_eq_of_avgOp_uLoc`, `cglpRecon_sub_eq`, `norm_cglpRecon_sub_le`, `forwardEulerStep_eq_of_zero`, `shuOsherStages_eq_of_zero`, `shuOsherRk2Alpha`, `shuOsherRk2Beta`, `shuOsherRk2Alpha_sum_eq_one`, `shuOsherRk2_strong_stability`, `shuOsherStages_rk2_eq_of_zero`, `shuOsherStages_rk2_iterate_eq_of_zero`, `shuOsherStages_rk3_eq_of_zero`, `shuOsherStages_rk3_iterate_eq_of_zero`, `isStationaryBalanceSolution_exp`, `balanceLawRhs_exp_cglpRecon_eq_zero`, `firstOrderWbRhs_exp_eq_zero`, `balanceLawRhs_exp_piecewiseConst_eq_cellAverageInt`, `cellAverageInt_exp_neg_one_pos`, `balanceLawRhs_exp_piecewiseConst_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Exact well-balancing of subtracted-quadrature and equilibrium-perturbation reconstructions and preservation of stationary equilibria under SSP-RK2 and SSP-RK3 time integration. (9 declarations; Greenberg & Leroux 1996; Kurganov & Petrova 2007; Castro, Morales de Luna & Parés 2017; Gottlieb, Shu & Tadmor 2001)

**Sources**: [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Greenberg & Leroux 1996](https://doi.org/10.1137/0733001), *A Well-Balanced Scheme for the Numerical Processing of Source Terms in Hyperbolic Equations*; [Bermúdez & Vázquez 1994](https://doi.org/10.1016/0045-7930(94)90004-3), *Upwind methods for hyperbolic conservation laws with source terms*; [Kurganov & Petrova 2007](https://doi.org/10.4310/cms.2007.v5.n1.a6), *A Second-Order Well-Balanced Positivity Preserving Central-Upwind Scheme for the Saint-Venant System*; [Kurganov 2018](https://doi.org/10.1017/s0962492918000028), *Finite-volume schemes for shallow-water equations*; [Kurganov & Levy 2000](https://doi.org/10.1137/s1064827599360236), *A Third-Order Semidiscrete Central Scheme for Conservation Laws and Convection-Diffusion Equations*; [Castro, Morales de Luna & Parés 2017](https://doi.org/10.1016/bs.hna.2016.10.002), *Well-Balanced Schemes and Path-Conservative Numerical Methods*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*


