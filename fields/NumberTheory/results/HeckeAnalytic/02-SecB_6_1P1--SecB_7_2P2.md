# Hecke Analytic — SecB_6_1P1 – SecB_7_2P2

Area `PaperLib.NumberTheory.HeckeAnalytic` of DeepMind's PaperLib: 131 modules, 2,878 public theorems, 492 definitions. This file is part 2 of 2 (36 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SecB_6_1P1` | 9 | Zero-Free Regions and Logarithmic-Derivative Estimates for Unitary Hecke L-Functions |
| `SecB_6_1P1/BorelLandau` | 21 | Borel–Carathéodory, Blaschke-product Landau estimates, and Ingham concentric-circle bounds |
| `SecB_6_1P1/DirichletCoeff` | 34 | Dirichlet coefficients, von Mangoldt series, and Euler logarithm of unitary Hecke L-series |
| `SecB_6_1P1/GammaStripBounds` | 24 | Archimedean gamma-factor, Mellin strip, and lattice-scaling estimates |
| `SecB_6_1P1/HeckeStripBound` | 14 | Global meromorphic continuation, symmetries, and vertical-strip bounds for Hecke L-functions |
| `SecB_6_1P1/LandauPositivity` | 19 | Positivity and Landau Sum-Over-Zeros Bounds for Unitary Hecke L-Functions |
| `SecB_6_1P1/SummatoryAsymptotic` | 8 | Summatory asymptotics for unitary Hecke characters |
| `SecB_6_1P1/ZeroFreeRegion` | 2 | Classical Zero-Free Region for Unitary Hecke L-Functions |
| `SecB_6_1P2` | 10 | Zero-Free Regions, Logarithmic Derivative Bounds, and Reciprocal Bounds for Hecke L-Functions |
| `SecB_6_1P2/AnalyticTools` | 4 | Complex-Analytic Tools for Zero-Free Regions and Boundary Reciprocal Bounds |
| `SecB_6_1P2/HeckeFiniteL` | 20 | Finite Hecke L-Functions of Continuous Idele-Class Characters and Prime-Power Bounds |
| `SecB_6_1P2/RayClassB61` | 6 | Section B.6.1 Theorems for Ray Class and Finite-Order Hecke Characters |
| `SecB_6_1P3` | 19 | Slow Growth of Reciprocal Partial Hecke `L`-Functions on Horizontal Segments |
| `SecB_6_1P3/ComplexAnalysis` | 6 | Complex-Analytic Tools for Logarithmic Derivatives and Reciprocals |
| `SecB_6_1P3/DualUnfolding` | 1 | Dual-lattice Mellin unfolding for normalized unitary Hecke characters |
| `SecB_6_1P3/GammaStirling` | 9 | Reciprocal Hecke Gamma Stirling estimates and vertical-strip `WeakFEPair.Λ₀` bounds |
| `SecB_6_1P3/NormalizedGrowth` | 1 | Global continuation and Phragmén–Lindelöf vertical-strip growth for normalized Hecke characters |
| `SecB_7_1P2` | 6 | Dirichlet Polynomials of `L'_f(s, χ) / L_f(s, χ)` on the `1`-Line |
| `SecB_7_1P2/Defs` | 42 | Canonical Unitary Hecke L-Functions, Twisted von Mangoldt Polynomials, and Analytic Primitives |
| `SecB_7_1P2/DualGrowth` | 2 | Polynomial Vertical Strip Growth for Normalized Unitary Hecke L-Functions |
| `SecB_7_1P2/GammaDualBounds` | 10 | Reciprocal Hecke Gamma Bounds and Dual Mellin Estimates on `Re s = -1/2` |
| `SecB_7_1P2/HeckeZeroFree` | 1 | Classical Zero-Free Region and Logarithmic-Derivative Bound for Unitary Hecke L-Functions |
| `SecB_7_1P2/PerronOneLine` | 14 | Quantitative One-Line Truncated Perron Formula and Rectangular Contour Shifts |
| `SecB_7_1P2/ZeroFreeBase` | 9 | Blaschke–Borel–Carathéodory, 3-4-1, and Growth Infrastructure for Zero-Free Regions |
| `SecB_7_1P2/ZetaZeroFree` | 3 | Classical Zero-Free Region and Logarithmic-Derivative Bound for `dedekindZetaC` |
| `SecB_7_2P1` | 10 | Euler Products on the 1-Line for Finite Hecke L-Functions (Part 1) |
| `SecB_7_2P1/LogDerivAsymptotics` | 9 | Uniform Logarithmic-Derivative Asymptotics on the Line `Re(s) = 1` |
| `SecB_7_2P1/NormOneCharacters` | 8 | Norm-One Trivial Unitary Hecke Characters and Analytic Dedekind Log-Derivative |
| `SecB_7_2P1/PartialSummation` | 33 | Partial Summation and Prime-Power Norm Regrouping for Hecke Analytic Series |
| `SecB_7_2P1/UniformNewman` | 4 | Uniform Newman Tauberian Theorem on Compact Sets of the Imaginary Axis |
| `SecB_7_2P2` | 18 | Euler Products of Finite Hecke `L`-Functions on the `1`-Line |
| `SecB_7_2P2/AbelTail` | 12 | Discrete Abel Summation on the 1-Line and Ordered Euler-Logarithm Limits |
| `SecB_7_2P2/HeckeEulerLog` | 35 | Hecke Euler-Product Logarithms, Higher-Power Tails, and Unitary Dichotomy |
| `SecB_7_2P2/LogDerivLimit` | 12 | Uniform 1-Line Convergence of Hecke Logarithmic Derivatives |
| `SecB_7_2P2/OscillatoryTail` | 24 | The Oscillatory Tail Function `G_x(t)` on `ℝ \ {t₀}` |
| `SecB_7_2P2/UniformNewman` | 9 | Uniform Newman Tauberian Theorem on Compact Vertical Segments |

### Zero-Free Regions and Logarithmic-Derivative Estimates for Unitary Hecke L-Functions

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P1.lean) · 9 public theorems · 0 definitions · 869 lines

This module assembles the zero-free region, Dirichlet-series, summatory-asymptotic, and Ingham-style logarithmic-derivative estimates for finite Hecke L-functions `L_f(s, χ)` attached to unitary Hecke characters `χ : HeckeCharacter K` (`χ.shift = 0`) over any number field `K : Type*`.

**Main declarations**

- `HeckeAnalytic.logDeriv_unitaryHeckeLFunctionC_eq_LSeries`
- `HeckeAnalytic.norm_logDeriv_unitaryHeckeLFunctionC_of_re_gt`
- `HeckeAnalytic.exists_holomorphicLog_unitaryHeckeLFunctionC`
- `HeckeAnalytic.ingham_log_and_logDeriv_bound_unitaryHeckeLFunctionC`
- `HeckeAnalytic.ingham_logDeriv_bound_unitaryHeckeLFunctionC`
- `HeckeAnalytic.classical_logDeriv_bound_unitaryHeckeLFunctionC`
- `HeckeAnalytic.classical_logDeriv_bound_on_oneLine_unitaryHeckeLFunctionC`
- `HeckeAnalytic.nonvacuity_rat_trivial_hecke`
- `HeckeAnalytic.nonvacuity_rat_quadratic_hecke`

**Literature-linked results**

- *theorem, close match* — Holomorphic logarithms, Ingham concentric-circle bounds, and classical logarithmic-derivative estimates in the zero-free region and on Re(s) = 1 for unitary Hecke L-functions. (9 declarations; Coleman 1990; Montgomery & Vaughan 2006; Lagarias, Montgomery & Odlyzko 1979)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*


### Borel–Carathéodory, Blaschke-product Landau estimates, and Ingham concentric-circle bounds

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P1.BorelLandau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P1/BorelLandau.lean) · 21 public theorems · 5 definitions · 1,123 lines

This module establishes the complex-analytic tools behind classical zero-free region and logarithmic-derivative estimates for analytic `L`-functions:

- Shifted Borel–Carathéodory bounds and Cauchy derivative estimates on general open disks (`borelCaratheodory_sub_ball`, `borelCaratheodory_ball`, `borelCaratheodory_deriv_ball`).
- Finiteness of zeros in a closed subdisk (`finite_zeros_closedBall_of_differentiableOn`) and Landau's logarithmic-derivative lemma via finite Blaschke products (`landau_logDeriv_ball`), together with explicit right-half-plane specializations (`landau_neg_re_logDeriv_le_of_no_zeros_right`, `landau_neg_re_logDeriv_le_sub_inv_of_zero`).
- Simple connectivity of zero-free regions `Ω(η, T₀)` (`zeroFreeDomain`, `isOpen_zeroFreeDomain`, `isSimplyConnected_zeroFreeDomain`), global holomorphic logarithms matching a given logarithm on `{s | 1 < s.re}` (`exists_holomorphicLog_zeroFreeDomain`), and concentric-circle Borel–Carathéodory bounds (`inghamCenter`, `inghamCircle₁`, `inghamCircle₂`, `mem_closedBall_inghamCenter_of_re_mem`, `ingham_borelCaratheodory_estimates`).

**Main declarations**

- `HeckeAnalytic.borelCaratheodory_sub_ball`
- `HeckeAnalytic.borelCaratheodory_ball`
- `HeckeAnalytic.borelCaratheodory_deriv_ball`
- `HeckeAnalytic.finite_zeros_closedBall_of_differentiableOn`
- `HeckeAnalytic.landau_logDeriv_ball`
- `HeckeAnalytic.landau_neg_re_logDeriv_le_of_no_zeros_right`
- `HeckeAnalytic.landau_neg_re_logDeriv_le_sub_inv_of_zero`
- `HeckeAnalytic.zeroFreeDomain`
- `HeckeAnalytic.isOpen_zeroFreeDomain`
- `HeckeAnalytic.isSimplyConnected_zeroFreeDomain`
- `HeckeAnalytic.exists_holomorphicLog_zeroFreeDomain`
- `HeckeAnalytic.inghamCenter`
- `HeckeAnalytic.inghamCircle₁`
- `HeckeAnalytic.inghamCircle₂`
- `HeckeAnalytic.mem_closedBall_inghamCenter_of_re_mem`
- `HeckeAnalytic.ingham_borelCaratheodory_estimates`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Dirichlet coefficients, von Mangoldt series, and Euler logarithm of unitary Hecke L-series

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P1.DirichletCoeff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P1/DirichletCoeff.lean) · 34 public theorems · 5 definitions · 1,092 lines

Flags: 1 formalization caveat

For a number field `K` and a unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`), this module develops the basic coefficient, summatory, logarithmic-derivative, and Euler-logarithm estimates on the half-plane `Re s > 1`:

1. **Dirichlet coefficients, real-indexed coefficients, and summatory function**: `unitaryHeckeCoeff`, `unitaryHeckeRealCoeff`, `unitaryHeckeSummatory`, the ideal-indexed Dirichlet series representation `LSeries_unitaryHeckeCoeff_eq_tsum`, and multiplicativity `unitaryHeckeCoeff_isMultiplicative`.
2. **Divisor and growth bounds**: `card_normFiber_le_card_divisors_pow`, `norm_unitaryHeckeCoeff_le_card_divisors_pow`, `card_divisors_isBigO_rpow`, `unitaryHeckeCoeff_isBigO_rpow`, `unitaryHeckeSummatory_isBigO_id`, and `unitaryHeckeSummatory_isBigO_rpow`.
3. **Von Mangoldt coefficients**: `unitaryHeckeVonMangoldtCoeff`, its prime-power support, logarithmic norm bounds, and `LSeriesHasSum_unitaryHeckeVonMangoldtCoeff`.
4. **Log-derivative and Euler-product logarithm bounds on `Re s > 1`**: `norm_logDeriv_unitaryHeckeLSeries_le`, `exists_bound_neg_logDeriv_dedekindZeta`, `exists_bound_norm_logDeriv_unitaryHeckeLSeries`, `unitaryHeckeLogSeries`, its exponential, holomorphy, derivative, and logarithmic growth bound `exists_bound_norm_unitaryHeckeLogSeries`.

**Main declarations**

- `HeckeAnalytic.unitaryHeckeCoeff`
- `HeckeAnalytic.unitaryHeckeRealCoeff`
- `HeckeAnalytic.unitaryHeckeSummatory`
- `HeckeAnalytic.LSeries_unitaryHeckeCoeff_eq_tsum`
- `HeckeAnalytic.unitaryHeckeCoeff_isMultiplicative`
- `HeckeAnalytic.norm_unitaryHeckeCoeff_le_card_divisors_pow`
- `HeckeAnalytic.unitaryHeckeCoeff_isBigO_rpow`
- `HeckeAnalytic.unitaryHeckeSummatory_isBigO_id`
- `HeckeAnalytic.unitaryHeckeSummatory_isBigO_rpow`
- `HeckeAnalytic.unitaryHeckeVonMangoldtCoeff`
- `HeckeAnalytic.norm_unitaryHeckeVonMangoldtCoeff_le_finrank_mul_log`
- `HeckeAnalytic.norm_unitaryHeckeVonMangoldtCoeff_le_finrank_sq_mul_log`
- `HeckeAnalytic.unitaryHeckeVonMangoldtCoeff_isBigO_log`
- `HeckeAnalytic.LSeriesHasSum_unitaryHeckeVonMangoldtCoeff`
- `HeckeAnalytic.exists_bound_norm_logDeriv_unitaryHeckeLSeries`
- `HeckeAnalytic.unitaryHeckeLogSeries`
- `HeckeAnalytic.exists_bound_norm_unitaryHeckeLogSeries`

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*


### Archimedean gamma-factor, Mellin strip, and lattice-scaling estimates

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P1.GammaStripBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P1/GammaStripBounds.lean) · 24 public theorems · 2 definitions · 760 lines

Complex-analytic and archimedean estimates supporting polynomial vertical-strip bounds for unitary Hecke L-functions:

- `norm_LSeries_unitary_le_of_re_ge`: tail dominance on `Re s ≥ σ > 1`.
- `harmonicPlaceDeg_neg_m`, `harmonicDeg_neg_m`, `archWeight_neg_m`, `harmonicPoly_traceToEuclidean_smul`, `archChar_neg_eq_inv`, `mixedInner_unit_smul_traceToEuclidean`, `archWeight_surfaceScale`: archimedean symmetries.
- `norm_heckeGammaFactor_one_sub_mul_inv_le`, `orderLE_heckeGammaFactor_inv`, `differentiable_heckeGammaFactor_inv`, `heckeGammaFactor_zero_inv_eq_zero`: Stirling-type ratios, growth order `≤ 1`, and holomorphy for reciprocal Hecke gamma factors.
- `exists_pnat_mul_fractionalIdeal_eq_coeIdeal`, `tsum_idealSet_rpow_le`, `exists_strip_Λ₀_bound`, `stripCosetWeight`, `stripTheta_inv`, `stripWeightedFEPair`: dual lattice scaling, weighted Poisson transformation, and vertical-strip Mellin bounds.

**Main declarations**

- `HeckeAnalytic.norm_LSeries_unitary_le_of_re_ge`
- `HeckeAnalytic.norm_heckeGammaFactor_one_sub_mul_inv_le`
- `HeckeAnalytic.exists_pnat_mul_fractionalIdeal_eq_coeIdeal`
- `HeckeAnalytic.archChar_neg_eq_inv`
- `HeckeAnalytic.archWeight_surfaceScale`
- `HeckeAnalytic.tsum_idealSet_rpow_le`
- `HeckeAnalytic.exists_strip_Λ₀_bound`
- `HeckeAnalytic.orderLE_heckeGammaFactor_inv`
- `HeckeAnalytic.differentiable_heckeGammaFactor_inv`
- `HeckeAnalytic.stripCosetWeight`
- `HeckeAnalytic.stripTheta_inv`
- `HeckeAnalytic.stripWeightedFEPair`

**Sources**: [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Rademacher 1959](https://doi.org/10.1007/bf01162949), *On the Phragmén-Lindelöf theorem and some applications*


### Global meromorphic continuation, symmetries, and vertical-strip bounds for Hecke L-functions

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P1.HeckeStripBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P1/HeckeStripBound.lean) · 14 public theorems · 3 definitions · 1,364 lines

For every number field `K` (universe-polymorphic `K : Type*`) and every unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`), this file defines the canonical global finite Hecke L-function `unitaryHeckeLFunctionC χ hχ : ℂ → ℂ` via `TauCeti.meromorphicContinuation`, establishes its global meromorphic continuation, holomorphy away from the possible simple pole at `1 - I * t`, symmetries (Dedekind zeta at `1`, imaginary norm-power shifts, functional conjugation `χ⁻¹` at `conj s`, and coincidence with primitive ray class L-functions), and polynomial vertical-strip bounds on `-1/2 ≤ Re s ≤ 3/2` via Phragmén–Lindelöf interpolation.

**Main declarations**

- `HeckeAnalytic.unitaryHeckeLFunctionC`
- `HeckeAnalytic.unitaryHeckeLFunctionC_def`
- `HeckeAnalytic.meromorphicNFOn_unitaryHeckeLFunctionC`
- `HeckeAnalytic.unitaryHeckeLFunctionC_congr_char`
- `HeckeAnalytic.unitaryHeckeLFunctionC_eq_LSeries`
- `HeckeAnalytic.unitaryHeckeLFunctionC_mul_normPow`
- `HeckeAnalytic.differentiable_unitaryHeckeLFunctionC_of_forall_ne_normPow`
- `HeckeAnalytic.analyticAt_unitaryHeckeLFunctionC_of_ne_pole`
- `HeckeAnalytic.unitaryHeckeLFunctionC_one_eq_dedekindZetaC`
- `HeckeAnalytic.unitaryHeckeLFunctionC_inv_conj`
- `HeckeAnalytic.unitaryHeckeLFunctionC_ofRayClassCharacter`
- `HeckeAnalytic.exists_strip_poly_bound_normalized`
- `HeckeAnalytic.exists_strip_poly_bound_unitary`
- `HeckeAnalytic.exists_strip_poly_bound_entire`
- `HeckeAnalytic.exists_halfPlane_poly_bound_entire`

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*


### Positivity and Landau Sum-Over-Zeros Bounds for Unitary Hecke L-Functions

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P1.LandauPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P1/LandauPositivity.lean) · 19 public theorems · 1 definitions · 1,161 lines

This module supplies the analytic inputs for the classical de la Vallée Poussin–Landau zero-free region of `unitaryHeckeLFunctionC χ hχ` for any unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`) over a number field `K : Type*`:

1. **Positivity inequalities on `Re s > 1`** for arbitrary unitary Hecke characters:
- `positivity_trivial_unitary`: `0 ≤ Re (-ζ_K'/ζ_K)(σ)`;
- `positivity_three_four_one_unitary`: the `3-4-1` inequality for `ζ_K`, `L_f(s, χ)`, and `L_f(s, χ ^ 2)` (including primes ramified for `χ` that become unramified for `χ ^ 2`);
- `positivity_one_add_unitary`: `0 ≤ Re (-ζ_K'/ζ_K)(σ) + Re (-L_f'/L_f)(σ, χ)`.
2. **Nonvanishing on `Re s ≥ 1`** and removable-singularity completion `subOneMulDedekindZeta`:
- `unitaryHeckeLFunctionC_ne_zero_of_one_le_re`, `unitaryHeckeLFunctionC_one_ne_zero_of_one_le_re`;
- `subOneMulDedekindZeta`, `differentiable_subOneMulDedekindZeta`, and order-of-vanishing lemmas.
3. **Landau sum-over-zeros upper bounds**:
- `landau_sum_zeros_bound_entire` (entire unitary Hecke L-functions);
- `landau_sum_zeros_bound_one` (Dedekind zeta function `χ = 1`).
4. **Pure algebraic de la Vallée Poussin inequalities**:
- `zfr_complex_algebra`, `zfr_real_nonzero_im_algebra`, `zfr_no_two_real_algebra`.

**Main declarations**

- `HeckeAnalytic.positivity_trivial_unitary`
- `HeckeAnalytic.positivity_three_four_one_unitary`
- `HeckeAnalytic.positivity_one_add_unitary`
- `HeckeAnalytic.unitaryHeckeLFunctionC_ne_zero_of_one_lt_re`
- `HeckeAnalytic.unitaryHeckeLFunctionC_ne_zero_of_one_le_re`
- `HeckeAnalytic.unitaryHeckeLFunctionC_one_ne_zero_of_one_le_re`
- `HeckeAnalytic.subOneMulDedekindZeta`
- `HeckeAnalytic.differentiable_subOneMulDedekindZeta`
- `HeckeAnalytic.landau_sum_zeros_bound_entire`
- `HeckeAnalytic.landau_sum_zeros_bound_one`
- `HeckeAnalytic.zfr_complex_algebra`
- `HeckeAnalytic.zfr_real_nonzero_im_algebra`
- `HeckeAnalytic.zfr_no_two_real_algebra`

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*


### Summatory asymptotics for unitary Hecke characters

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P1.SummatoryAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P1/SummatoryAsymptotic.lean) · 8 public theorems · 1 definitions · 484 lines

For a number field `K` (universe-polymorphic `K : Type*`) and a unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`), this file proves:

1. **Classification of unitary characters trivial on `C_K¹`**:
- `normPow_I_mul_injective`: `t ↦ normPow K (Complex.I * t)` is injective on `ℝ`.
- `trivial_on_normOne_iff_existsUnique_normPow`: `χ` is trivial on `IdeleClassGroup.normOne K` if and only if there is a unique `t₀ : ℝ` with `χ = normPow K (-(Complex.I * t₀))`.
- `nontrivial_on_normOne_iff_forall_ne_normPow`: `χ` is nontrivial on `IdeleClassGroup.normOne K` if and only if `χ ≠ normPow K (Complex.I * t)` for all `t : ℝ`.
2. **Summatory asymptotic in the trivial-on-`C_K¹` case**:
- `tendsto_idealSummatory_unitaryHeckeWeight_one_div`: for `χ = 1`, the summatory function divided by `x` converges to `NumberField.dedekindZeta_residue K`.
- `tendsto_idealSummatory_mul_normPow_div`: twisting `χ = normPow K (-(I * t₀))` by `normPow K (I * t₀)` yields the same limit `NumberField.dedekindZeta_residue K`.
- `existsUnique_normPow_and_tendsto_idealSummatory_div`: if `χ` is trivial on `C_K¹`, then there is a unique `t₀ : ℝ` with `χ = normPow K (-(I * t₀))` and the twisted ideal summatory function divided by `x` tends to `NumberField.dedekindZeta_residue K`.
3. **Summatory cancellation in the nontrivial-on-`C_K¹` case**:
- `tendsto_idealSummatory_unitaryHeckeWeight_div_zero`: if `χ` is nontrivial on `C_K¹`, then the ideal summatory function of `unitaryHeckeWeight χ hχ` divided by `x` tends to `0`.
- `isLittleO_idealSummatory_unitaryHeckeWeight`: equivalently, the ideal summatory function is `o(x)` as `x → ∞`.

**Main declarations**

- `HeckeAnalytic.normPow_I_mul_injective`
- `HeckeAnalytic.trivial_on_normOne_iff_existsUnique_normPow`
- `HeckeAnalytic.nontrivial_on_normOne_iff_forall_ne_normPow`
- `HeckeAnalytic.tendsto_idealSummatory_unitaryHeckeWeight_one_div`
- `HeckeAnalytic.tendsto_idealSummatory_mul_normPow_div`
- `HeckeAnalytic.existsUnique_normPow_and_tendsto_idealSummatory_div`
- `HeckeAnalytic.tendsto_idealSummatory_unitaryHeckeWeight_div_zero`
- `HeckeAnalytic.isLittleO_idealSummatory_unitaryHeckeWeight`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Newman 1980](https://doi.org/10.1080/00029890.1980.11995126), *Simple Analytic Proof of the Prime Number Theorem*


### Classical Zero-Free Region for Unitary Hecke L-Functions

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P1.ZeroFreeRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P1/ZeroFreeRegion.lean) · 2 public theorems · 4 definitions · 1,452 lines

This module proves the classical de la Vallée Poussin–Landau zero-free region for the global analytic continuation `unitaryHeckeLFunctionC χ hχ` of any unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`) over any number field `K : Type*`:

1. **Classical zero-free region** (`classical_zero_free_region_unitaryHeckeLFunctionC`): There exists an absolute constant `A > 0` such that for every number field `K` and every unitary Hecke character `χ : HeckeCharacter K`, there exists `A_{K,χ} ≥ 1` such that `unitaryHeckeLFunctionC χ hχ` has no zeros in `Re s ≥ 1 - A / ([K : ℚ] ^ 4 * log (A_{K,χ} * (|Im s| + 3)))` away from any pole `s = 1 - I * t` (when `χ = normPow K (I * t)`), except possibly a single simple real zero `σ ∈ [1 - A / ([K : ℚ] ^ 4 * log (A_{K,χ} * 3)), 1)` when `χ ^ 2 = 1`.
2. **Explicit conductor specialization for finite-order ray class characters** (`classical_zero_free_region_rayClassCharacter`): bridges `HeckeMaster.heckeTate_master_proof` to give `A_{K,χ} = |d_K| * N(f_χ)` with explicit degree dependence in the denominator.

**Main declarations**

- `HeckeAnalytic.classical_zero_free_region_unitaryHeckeLFunctionC`
- `HeckeAnalytic.classical_zero_free_region_rayClassCharacter`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*


### Zero-Free Regions, Logarithmic Derivative Bounds, and Reciprocal Bounds for Hecke L-Functions

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P2.lean) · 10 public theorems · 0 definitions · 403 lines

This module establishes logarithmic-derivative estimates in the classical zero-free region and on the `1`-line, together with polynomial reciprocal bounds on the `1`-line, for finite Hecke `L`-functions `L_f(s, χ)` attached to finite-order Hecke characters and their imaginary norm-power twists, as well as specializations to the continued Dedekind zeta function `dedekindZetaC K` and the Riemann zeta function `riemannZeta`. All results are proved unconditionally under standard Lean axioms, building on `PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P2.HeckeFiniteL`, `PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P2.RayClassB61`, and `TauCeti.GlobalNumberFields.HeckeCharacter`.

**Main results**

- `LFunctions.finiteHeckeLFunction_mul_normPow_I_mul`: twisting a unitary Hecke character `χ` by `HeckeCharacter.normPow K (Complex.I * t₀)` shifts `finiteHeckeLFunction χ` vertically by `Complex.I * t₀`.
- `LFunctions.norm_logDeriv_finiteHeckeLFunction_le_log_sq_of_isFiniteOrder`: `‖logDeriv (finiteHeckeLFunction χ) s‖ ≤ C * (Real.log |s.im|) ^ 2` in the classical zero-free region for every finite-order Hecke character `χ : HeckeCharacter K`.
- `LFunctions.isBigO_logDeriv_finiteHeckeLFunction_one_line_of_isFiniteOrder` and `LFunctions.isBigO_logDeriv_finiteHeckeLFunction_one_line_of_isFiniteOrder_mul_normPow`: `logDeriv (finiteHeckeLFunction χ) (1 + it) = O((Real.log |t|) ^ 2)` on the `1`-line for finite-order Hecke characters and their imaginary norm-power twists.
- `LFunctions.isBigO_logDeriv_dedekindZetaC_one_line`: `logDeriv (dedekindZetaC K) (1 + it) = O((Real.log |t|) ^ 2)` for every number field `K`.
- `LFunctions.exists_isBigO_inv_finiteHeckeLFunction_one_line_of_isFiniteOrder` and `LFunctions.exists_isBigO_inv_finiteHeckeLFunction_one_line_of_isFiniteOrder_mul_normPow`: existence of `N > 0` with `(finiteHeckeLFunction χ (1 + it))⁻¹ = O(|t| ^ N)` on the `1`-line for finite-order Hecke characters and their imaginary norm-power twists.
- `LFunctions.exists_isBigO_inv_dedekindZetaC_one_line`: polynomial reciprocal bound on the `1`-line for `dedekindZetaC K`.
- `LFunctions.isBigO_logDeriv_riemannZeta_one_line` and `LFunctions.exists_isBigO_inv_riemannZeta_one_line`: concrete witnesses over `ℚ` for `riemannZeta`.

**Literature-linked results**

- *theorem, close match* — Squared-logarithmic derivative bounds and polynomial reciprocal bounds on Re(s) = 1 for finite-order Hecke L-functions, norm-power twists, Dedekind zeta, and Riemann zeta. (10 declarations; Coleman 1990; Montgomery & Vaughan 2006; Heath-Brown 1992)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*


### Complex-Analytic Tools for Zero-Free Regions and Boundary Reciprocal Bounds

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P2.AnalyticTools` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P2/AnalyticTools.lean) · 4 public theorems · 0 definitions · 421 lines

This helper module proves the pure complex-analytic ingredients underlying Section B.6.1 (logarithmic-derivative bounds from zero-free regions and polynomial reciprocal bounds on the 1-line):

1. **Borel–Carathéodory derivative bound** (`norm_deriv_le_of_re_le_on_ball`): If `f` is holomorphic on `Metric.ball z₀ R` and `(f z).re ≤ U` on `Metric.ball z₀ R`, then for every `0 < r < R` and every `s ∈ Metric.closedBall z₀ r`, `‖deriv f s‖ ≤ 2 * R / (R - r) ^ 2 * (U - (f z₀).re)` (Ingham, Theorem E, p. 50; here proved cleanly from Mathlib's `Complex.borelCaratheodory_zero` and Cauchy's derivative estimate, with explicit constant `4 * R / (R - r) ^ 2 * (U - (f z₀).re)` or the sharp `2 * R / (R - r) ^ 2`).
2. **Concentric-disc logarithmic-derivative transfer** (`norm_logDeriv_le_of_zeroFree_ball`): Given a holomorphic, nowhere-vanishing function `g` on `Metric.ball s₀ R` with an upper bound `Real.log ‖g z‖ ≤ U` on the ball and a lower bound on `Real.log ‖g s₀‖`, extracts a holomorphic branch of `log g` on the ball and bounds `‖logDeriv g s‖` on `Metric.closedBall s₀ r`.
3. **Phragmén–Lindelöf vertical-strip polynomial bound** (`exists_norm_le_mul_abs_im_of_vertical_strip`): Upgrades an `O(|t| ^ α)` bound on the left edge `Re s = a` and an `O(1)` bound on the right edge `Re s = b` (under finite-order growth in the strip) to a uniform `O(|t| ^ α)` bound on the closed strip `[a, b]` for large `|t|`.
4. **3-4-1 + horizontal FTC reciprocal lower bound** (`inv_norm_le_rpow_of_threeFourOne_and_deriv`): From a 3-4-1 lower bound `‖g (σ + it)‖ ≥ (σ - 1) ^ (3/4) / (B * |t| ^ α)` on `(1, σ₀]` and a uniform derivative bound `‖deriv g (x + it)‖ ≤ A * |t| ^ N` on `[1, σ₀]`, chooses `σ₁(t) = 1 + (2 * A * B) ^ (-4) * |t| ^ (-4 * (N + α))` to deduce `‖g (1 + it)‖⁻¹ ≤ C * |t| ^ M` for large `|t|`.

**Main results**

- `TauCeti.LFunctions.norm_deriv_le_of_re_le_on_ball`
- `TauCeti.LFunctions.norm_logDeriv_le_of_zeroFree_ball`
- `TauCeti.LFunctions.exists_norm_le_mul_rpow_on_verticalStrip`
- `TauCeti.LFunctions.inv_norm_le_of_threeFourOne_and_deriv_bound`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Finite Hecke L-Functions of Continuous Idele-Class Characters and Prime-Power Bounds

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P2.HeckeFiniteL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P2/HeckeFiniteL.lean) · 20 public theorems · 3 definitions · 780 lines

This module defines the finite Hecke `L`-function `finiteHeckeLFunction χ` for any continuous idele-class character `χ : TauCeti.GlobalNumberFields.HeckeCharacter K` (reusing `TauCeti.LFunctions.unitaryHeckeWeight` and `TauCeti.meromorphicContinuation`), establishes its basic reduction to the unitary part `χ.unitaryPart` via real shift by `χ.shift`, proves the prime-power logarithmic-series bound on `Re s > 1` (the `|Z_{F,χ}(s₀)|` estimate preceding (B.6.1.20)), and proves the general concentric-disc logarithmic-derivative transfer from a zero-free region `σ ≥ 1 - η(|t|)` satisfying Ingham's assumptions (1)–(3) to `‖logDeriv L_f(σ + it, χ)‖ = O((log |t|) ^ 2)`.

**Main definitions**

- `TauCeti.LFunctions.heckeUnitaryWeight`: unitary ideal weight of `χ.unitaryPart`.
- `TauCeti.LFunctions.finiteHeckeLFunction`: canonical meromorphic continuation of the finite Hecke `L`-series attached to `χ : HeckeCharacter K`.
- `TauCeti.LFunctions.IsZeroFreeProfile`: Ingham's regularity and decay assumptions (1)–(3) on a zero-free profile function `η : ℝ → ℝ`.

**Main results**

- `TauCeti.LFunctions.finiteHeckeLFunction_eq_unitaryPart`: `finiteHeckeLFunction χ s = finiteHeckeLFunction χ.unitaryPart (s + χ.shift)`.
- `TauCeti.LFunctions.finiteHeckeLFunction_one`: `finiteHeckeLFunction 1 = dedekindZetaC K`.
- `TauCeti.LFunctions.finiteHeckeLFunction_ofRayClassCharacter`: identification with `heckeLFunctionC` for finite-order (ray class) characters.
- `TauCeti.LFunctions.norm_primePowSum_unitary_le`: prime-power logarithm bound on `Re s > 1`.
- `TauCeti.LFunctions.norm_logDeriv_LSeries_unitary_le_of_one_lt_re`: `O(1 / (σ - 1) ^ 2)` bound on `logDeriv L(s, w)` for `1 < Re s`.
- `TauCeti.LFunctions.norm_logDeriv_le_log_sq_of_zeroFreeProfile`: concentric-disc Borel–Carathéodory transfer (B.6.1.17)–(B.6.1.20) giving `‖logDeriv f s‖ ≤ C * (log |s.im|) ^ 2`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*


### Section B.6.1 Theorems for Ray Class and Finite-Order Hecke Characters

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P2.RayClassB61` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P2/RayClassB61.lean) · 6 public theorems · 0 definitions · 670 lines

This helper module discharges all Section B.6.1 Part 2 results unconditionally in Lean with standard axioms for every number field `K : Type` and every finite-order Hecke character `χ : HeckeCharacter K` (equivalently, every ray class character `η : RayClassCharacter 𝔪`):

1. **Zero-free region and strip convexity input** (`exists_convexity_bound_primitiveRayClass`, `exists_classical_zeroFreeProfile_primitiveRayClass`): Discharges the `HeckeTateSpec` hypothesis from `RayClassAnalytic.rayClassLFunctionData` to invoke `WeissZfr.weiss_zero_free_region_and_band_counts` and `ConvexityBound.hecke_strip_convexity_of_tate`.
2. **Theorem B.6.1.3 for ray class characters** (`norm_logDeriv_heckeLFunctionC_le_log_sq`): Applies `norm_logDeriv_le_log_sq_of_zeroFreeProfile` to obtain `‖logDeriv (heckeLFunctionC ψ.character) s‖ ≤ C * (Real.log |s.im|) ^ 2` uniformly in the classical zero-free region `1 - α * η(|s.im|) ≤ s.re` for large `|s.im|`.
3. **Corollary B.6.1.5 (Logarithmic derivative on the 1-line)** (`isBigO_logDeriv_heckeLFunctionC_one_line`): `(fun t : ℝ ↦ logDeriv (heckeLFunctionC ψ.character) (1 + t * I)) =O[cocompact ℝ] (fun t : ℝ ↦ (Real.log |t|) ^ 2)`.
4. **Theorem B.6.1.6 (Polynomial growth of reciprocals on the 1-line)** (`exists_isBigO_inv_heckeLFunctionC_one_line`): Follows equations (B.6.1.22)–(B.6.1.33) via the strip derivative bound, the 3-4-1 inequality `1 ≤ ‖ζ_K(σ)^3 * L_f(σ + it, χ)^4 * L_f(σ + 2it, χ^2)‖`, and horizontal FTC (`inv_norm_le_of_threeFourOne_and_deriv_bound`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_convexity_bound_primitiveRayClass`, `exists_classical_zeroFreeProfile_primitiveRayClass`, `norm_logDeriv_heckeLFunctionC_le_log_sq`, `isBigO_logDeriv_heckeLFunctionC_one_line`, `exists_deriv_bound_heckeLFunctionC_strip`, `exists_isBigO_inv_heckeLFunctionC_one_line`

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Stark 1974](https://doi.org/10.1007/bf01405166), *Some effective cases of the Brauer-Siegel Theorem*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*


### Slow Growth of Reciprocal Partial Hecke `L`-Functions on Horizontal Segments

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P3` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P3.lean) · 19 public theorems · 2 definitions · 990 lines

This module establishes the slow-growth estimates near poles of `1 / L_{Σ_K - S}(χ, s)` for every continuous Hecke character `χ : TauCeti.GlobalNumberFields.HeckeCharacter K` of any number field `K` and any finite set `S` of places of `K` containing all archimedean places (or finite set `S_f` of finite places):

1. **Local logarithmic-derivative partial fraction** (`exists_logDeriv_partialHeckeL_sub_sum_le`): applying Titchmarsh's Lemma α (`exists_norm_logDeriv_sub_sum_le_of_closedBall`) to the polynomial vertical-strip bound (`exists_norm_partialHeckeL_le_on_strip`) and the right half-plane lower bound (`inv_norm_partialHeckeL_le_dedekindZeta`).
2. **Slow growth on horizontal segments, Part I** (`exists_slow_growth_partialHeckeL`, `exists_slow_growth_partialHeckeLOfPlaces`, `exists_slow_growth_partialHeckeL_two_sided`): existence of `A > 0` such that:
- for all sufficiently large `T`, there exists `t ∈ (T, T + 1)` with `|t| ^ (-A) < ‖L_{Σ_K - S}(χ, σ + it)‖` uniformly for `-1 ≤ σ ≤ 2`;
- for every `B > 1` and all sufficiently large `T` (independently of `B`), there exists a measurable subset `E ⊆ [T, T + 1]` of Lebesgue measure `1 / B` such that `T ^ (-A * B) < ‖L_{Σ_K - S}(χ, σ + it)‖` for all `t ∈ [T, T + 1] \ E` and all `-1 ≤ σ ≤ 2`.
3. **Slow growth of derivatives of `1 / L_{Σ_K - S}(χ, s)`, Part II** (`exists_seq_iteratedDeriv_inv_partialHeckeL_le`, `exists_seq_iteratedDeriv_inv_partialHeckeLOfPlaces_le`): for every `m : ℕ`, existence of `A, β > 0` and a strictly increasing sequence `{T_k}_{k ∈ ℤ}` with `lim_{|k| → ∞} |T_k| = ∞` and `T_k = O(|k|)` such that `sup_{σ ∈ [-1, 2]} ‖∂_s^m (1 / L_{Σ_K - S}(χ, σ + i T_k))‖ ≤ A * |T_k| ^ β` for all `k ∈ ℤ`.
4. **Canonical specializations & non-vacuity witnesses**: specializations to the Dedekind zeta function `dedekindZetaC K`, primitive ray class `L`-functions `heckeLFunctionC ψ.character`, the Riemann zeta function `riemannZeta` (recovering Titchmarsh Theorem 9.7), and a concrete witness over `ℚ` with a nonempty set of places containing the archimedean place.

**Main declarations**

- `TauCeti.LFunctions.finitePlacesOf`, `TauCeti.LFunctions.partialHeckeLOfPlaces`: transparent compatibility alias for `TauCeti.GlobalNumberFields.finitePlacesOf` and `S`-imprimitive Hecke `L`-function indexed by `Finset (Place K)`.
- `TauCeti.LFunctions.exists_logDeriv_partialHeckeL_sub_sum_le`: local partial-fraction bound for `logDeriv (partialHeckeL χ S)`.
- `TauCeti.LFunctions.exists_slow_growth_partialHeckeL_two_sided`, `TauCeti.LFunctions.exists_slow_growth_partialHeckeL`, `TauCeti.LFunctions.exists_slow_growth_partialHeckeLOfPlaces`: existential and measure-exception horizontal lower bounds for `partialHeckeL`.
- `TauCeti.LFunctions.exists_seq_iteratedDeriv_inv_partialHeckeL_le`, `TauCeti.LFunctions.exists_seq_iteratedDeriv_inv_partialHeckeLOfPlaces_le`: polynomial bounds on `∂_s^m (1 / L_{Σ_K - S}(χ, s))` along a bilateral sequence `T : ℤ → ℝ`.
- `TauCeti.LFunctions.exists_slow_growth_dedekindZetaC`, `TauCeti.LFunctions.exists_seq_iteratedDeriv_inv_dedekindZetaC_le`, `TauCeti.LFunctions.exists_slow_growth_heckeLFunctionC`, `TauCeti.LFunctions.exists_seq_iteratedDeriv_inv_heckeLFunctionC_le`, `TauCeti.LFunctions.exists_slow_growth_riemannZeta`, `TauCeti.LFunctions.exists_seq_iteratedDeriv_inv_riemannZeta_le`: specializations to Dedekind zeta, ray class Hecke `L`-functions, and `riemannZeta`.

**Literature-linked results**

- *theorem, close match* — Local logarithmic-derivative partial-fraction bounds and horizontal-segment slow-growth estimates for reciprocal partial Hecke, Dedekind, and Riemann L-functions and their derivatives. (19 declarations; Montgomery & Vaughan 2006; Coleman 1990)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*


### Complex-Analytic Tools for Logarithmic Derivatives and Reciprocals

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P3.ComplexAnalysis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P3/ComplexAnalysis.lean) · 6 public theorems · 0 definitions · 969 lines

This module provides reusable complex-analytic estimates used in the study of Hecke and Dirichlet L-functions:

1. **Titchmarsh Lemma α** (`exists_norm_logDeriv_sub_sum_le_of_closedBall`): local partial-fraction approximation of `logDeriv f` on a quarter-disc with Jensen zero-count control on the half-disc.
2. **Horizontal integration of logarithmic derivatives** (`abs_log_norm_sub_sum_le_of_logDeriv_bound`): integrating a uniform horizontal bound on `logDeriv f - ∑ m ρ / (s - ρ)` via the one-dimensional real mean value theorem.
3. **Titchmarsh §9.7 horizontal lower-bound lemmas** (`exists_measurableSet_measure_eq_and_sum_log_abs_sub_ge`, `exists_mem_Ioo_sum_log_abs_sub_ge`): measure-exception and existential lower bounds for `∑ m ρ * Real.log |t - ρ.im|` on unit intervals `[T, T + 1]`.
4. **Iterated derivative bounds** (`exists_norm_iteratedDeriv_inv_le`, `norm_iteratedDeriv_le_of_closedBall_bound`): quantitative bounds on `iteratedDeriv m (1 / f)` via Leibniz's rule and Cauchy's integral estimate on a closed ball.

**Main declarations**

- `TauCeti.LFunctions.exists_norm_logDeriv_sub_sum_le_of_closedBall`
- `TauCeti.LFunctions.abs_log_norm_sub_sum_le_of_logDeriv_bound`
- `TauCeti.LFunctions.exists_measurableSet_measure_eq_and_sum_log_abs_sub_ge`
- `TauCeti.LFunctions.exists_mem_Ioo_sum_log_abs_sub_ge`
- `TauCeti.LFunctions.exists_norm_iteratedDeriv_inv_le`
- `TauCeti.LFunctions.norm_iteratedDeriv_le_of_closedBall_bound`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*


### Dual-lattice Mellin unfolding for normalized unitary Hecke characters

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P3.DualUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P3/DualUnfolding.lean) · 1 public theorems · 1 definitions · 933 lines

For a normalized unitary Hecke character `χ₀` (`χ₀.shift = 0`, `heckeAvgImShift χ₀ = 0`) of a number field `K`, a nonzero integral ideal `J`, and a unit fundamental domain `D`, this file constructs a `WeakFEPair ℂ` (`exists_dualUnfolded_weakFEPair`) whose primal kernel is `weightedMellinKernel p m v D (idealLattice K J) (finiteCondLatticeWeight χ₀ J)` and whose dual kernel is explicitly unfolded on a scaled trace-dual integral ideal `J'`, yielding the left-edge bound `‖P.Λ (s / 2)‖ ≤ K_c * ‖heckeGammaFactor p m (-v) (1 - s)‖` on any vertical line `s.re = a` with `a < 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_dualUnfolded_weakFEPair`

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Reciprocal Hecke Gamma Stirling estimates and vertical-strip `WeakFEPair.Λ₀` bounds

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P3.GammaStirling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P3/GammaStirling.lean) · 9 public theorems · 1 definitions · 705 lines

Flags: 1 formalization caveat

This file supplies the archimedean Stirling estimates and Mellin strip bounds used for polynomial vertical-strip growth of finite Hecke L-functions:

1. `invHeckeGamma p m v`: the entire reciprocal of `heckeGammaFactor p m v`.
2. `exists_norm_invHeckeGamma_le_exp_on_strip`: exponential vertical-strip upper bound `‖invHeckeGamma p m v s‖ ≤ C * exp (B * |s.im|)` on any strip `a ≤ s.re ≤ b`, `T ≤ |s.im|`.
3. `exists_norm_heckeGammaFactor_ratio_le_on_line`: polynomial upper bound on any vertical line `s.re = a`, `T ≤ |s.im|`, for the functional-equation Gamma ratio `‖heckeGammaFactor p m (-v) (1 - s) * invHeckeGamma p m v s‖ ≤ C * |s.im| ^ N`.
4. `exists_norm_weakFEPair_Λ₀_le_on_strip`: for any `P : WeakFEPair ℂ`, `P.Λ₀ (s / 2)` is uniformly bounded on every vertical strip `a ≤ s.re ≤ b`.

**Public declarations** (extracted from source; the module docstring lists none)

`invHeckeGamma`, `invHeckeGamma_def`, `invHeckeGamma_eq_inv`, `differentiable_invHeckeGamma`, `harmonicPlaceDeg_neg`, `harmonicDeg_neg`, `heckeGammaFactor_neg_freq`, `exists_norm_invHeckeGamma_le_exp_on_strip`, `exists_norm_heckeGammaFactor_ratio_le_on_line`, `exists_norm_weakFEPair_Λ₀_le_on_strip`

**Sources**: [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*


### Global continuation and Phragmén–Lindelöf vertical-strip growth for normalized Hecke characters

`PaperLib.NumberTheory.HeckeAnalytic.SecB_6_1P3.NormalizedGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_6_1P3/NormalizedGrowth.lean) · 1 public theorems · 9 definitions · 950 lines

For a normalized unitary Hecke character `χ₀` (`χ₀.shift = 0`, `heckeAvgImShift χ₀ = 0`) of a number field `K`, this file constructs an explicit global meromorphic representation `L₀ : ℂ → ℂ` (`exists_global_continuation_and_growth_normalized`) that:

1. is meromorphic on `ℂ` and analytic on `ℂ \ {1}` (in particular analytic at `s = 0`),
2. agrees with `LSeries (normCoeff K (unitaryHeckeWeight χ₀ hχ₀).toIdealArithmeticFunction)` on `{s : ℂ | 1 < s.re}`, and
3. satisfies polynomial vertical-strip growth `‖L₀ s‖ ≤ A₀ * |s.im| ^ N` for `T₀ < |s.im|` on every vertical strip `a ≤ s.re ≤ b`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_global_continuation_and_growth_normalized`

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Rademacher 1959](https://doi.org/10.1007/bf01162949), *On the Phragmén-Lindelöf theorem and some applications*


### Dirichlet Polynomials of `L'_f(s, χ) / L_f(s, χ)` on the `1`-Line

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_1P2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_1P2.lean) · 6 public theorems · 0 definitions · 1,292 lines

This module assembles the main analytic theorems for an arbitrary number field `K` and unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`), analyzing the boundary behavior on `Re(s) = 1` of the truncated twisted von Mangoldt Dirichlet polynomials `∑_{N(I) ≤ x} χ(I) Λ_K(I) / N(I) ^ s` (`twistedVonMangoldtDirichletPoly χ hχ x s`) as `x → ∞` through endpoint-avoiding cutoffs `endpointAvoidingSet b = ℤ ∪ {x | b ≤ dist(x, ℤ)}`:

1. **Shifted Dedekind zeta case (`χ = ‖·‖^{-i t₀}`):** for any `t₀ : ℝ`, `b > 0`, and compact `K_im ⊆ ℝ \ {t₀}`, the remainder `f_x(s) = ∑_{N(I) ≤ x} χ(I) Λ_K(I) / N(I) ^ s -` `(-ζ'_K(s - i t₀) / ζ_K(s - i t₀) + x^{1 + i t₀ - s} / (1 + i t₀ - s))` is analytic on a neighborhood of `{1 + i t | t ≠ t₀}` and converges uniformly to `0` on `{1 + i t | t ∈ K_im}` as `x → ∞` along `atTop ⊓ 𝓟 (endpointAvoidingSet b)`.
2. **Removable-singularity extension and Mertens-type limit at `s = 1 + i t₀`:** decomposing `ζ'_K(s - i t₀) / ζ_K(s - i t₀) - x^{1 + i t₀ - s} / (1 + i t₀ - s)` via the regularized logarithmic derivative `H(s - i t₀)` and the entire polar kernel `polarKernelExt x (1 + i t₀) s` extends `f_x(s)` analytically across `s = 1 + i t₀`, yielding both the exact limit `∑_{N(I) ≤ x} χ(I) Λ_K(I) / N(I)^{1 + i t₀} - log x → -H(1)` as `x → ∞` (for all real `x → ∞`) and the `O(1)` asymptotic `∑_{N(I) ≤ x} Λ_K(I) / N(I) = log x + O(1)`.
3. **Non-norm-power unitary Hecke character case (`∀ t : ℝ, χ ≠ ‖·‖^{i t}`):** for any `b > 0` and compact `K_im ⊆ ℝ`, the remainder `f_x(s) = ∑_{N(I) ≤ x} χ(I) Λ_K(I) / N(I) ^ s + L'_f(s, χ) / L_f(s, χ)` is analytic on a zero-free neighborhood of `1 + i ℝ` and converges uniformly to `0` on `{1 + i t | t ∈ K_im}` as `x → ∞` along `atTop ⊓ 𝓟 (endpointAvoidingSet b)`.

**Main declarations**

- `LFunctions.normPow_neg_shift`
- `LFunctions.tendstoUniformlyOn_twistedVonMangoldtDirichletPoly_normPow_neg`
- `LFunctions.tendsto_twistedVonMangoldtDirichletPoly_normPow_neg_sub_log`
- `LFunctions.isBigO_twistedVonMangoldtDirichletPoly_one_sub_log`
- `LFunctions.tendstoUniformlyOn_twistedVonMangoldtDirichletPoly_of_not_normPow`
- `LFunctions.secB71_nonvacuity_rat`

**Literature-linked results**

- *theorem, close match* — Uniform 1-line convergence and removable-singularity Mertens asymptotics for twisted von Mangoldt Dirichlet polynomials of unitary Hecke characters. (6 declarations; Montgomery & Vaughan 2006; Neukirch 1999; Hecke 1920)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*


### Canonical Unitary Hecke L-Functions, Twisted von Mangoldt Polynomials, and Analytic Primitives

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_1P2.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_1P2/Defs.lean) · 42 public theorems · 7 definitions · 1,308 lines

This module provides the global meromorphic continuation and analytic foundations needed for explicit Perron/contour-shift arguments with unitary Hecke characters over arbitrary number fields:

1. **Global meromorphic continuation and canonical finite Hecke L-functions**: `exists_meromorphic_sub_one_mul_LSeries_normalized`, `exists_meromorphic_eqOn_LSeries_unitaryHeckeCharacter`, `unitaryHeckeL`, and its shift, trivial-character, analyticity, and boundary-nonvanishing API (`unitaryHeckeL_def`, `meromorphicNFOn_unitaryHeckeL`, `meromorphic_unitaryHeckeL`, `unitaryHeckeL_eq_LSeries`, `analyticOnNhd_unitaryHeckeL_of_one_lt_re`, `unitaryHeckeL_mul_normPow`, `unitaryHeckeL_one`, `unitaryHeckeL_normPow`, `unitaryHeckeL_normPow_neg`, `analyticOnNhd_unitaryHeckeL_of_not_normPow`, `unitaryHeckeL_ne_zero_of_one_le_re`), together with the corresponding Dedekind zeta continuation and nonvanishing corollaries (`exists_analyticOnNhd_sub_one_mul_dedekindZetaC`, `analyticAt_dedekindZetaC_of_re_pos`, `dedekindZetaC_ne_zero_of_one_le_re`, `exists_analyticOnNhd_logDeriv_dedekindZetaC_sub_inv_one_sub`).
2. **Twisted von Mangoldt function and finite Dirichlet polynomials**: `twistedVonMangoldt` (`twistedVonMangoldt_def`, `twistedVonMangoldt_one`, `norm_twistedVonMangoldt_le_vonMangoldt`, `LSeriesSummable_normCoeff_twistedVonMangoldt`, `LSeries_normCoeff_twistedVonMangoldt_eq_neg_logDeriv_unitaryHeckeL`) and `twistedVonMangoldtDirichletPoly` (`twistedVonMangoldtDirichletPoly_def`, `differentiable_twistedVonMangoldtDirichletPoly`, `analyticOnNhd_twistedVonMangoldtDirichletPoly`, `twistedVonMangoldtDirichletPoly_mul_normPow`, `twistedVonMangoldtDirichletPoly_eq_idealSummatory`, `twistedVonMangoldtDirichletPoly_zero`).
3. **Endpoint-avoiding cutoffs, removable-singularity polar kernels, and sub-polynomial decay**: `endpointAvoidingSet` (`endpointAvoidingSet_def`, `mem_endpointAvoidingSet`, `intCast_mem_endpointAvoidingSet`, `natCast_mem_endpointAvoidingSet`, `mem_endpointAvoidingSet_of_distInt_ge`, `neBot_atTop_inf_principal_endpointAvoidingSet`), `polarKernelExt` (`polarKernelExt_def`, `polarKernelExt_of_ne`, `polarKernelExt_self`, `differentiable_polarKernelExt`, `tendsto_polarKernelExt`), and the sub-polynomial decay limits `tendsto_pow_log_div_exp_div_log_atTop`, `tendsto_log_div_exp_div_log_atTop`, and `tendsto_pow_log_log_div_rpow_div_log_log_atTop`.

**Main declarations**

- `TauCeti.LFunctions.exists_meromorphic_sub_one_mul_LSeries_normalized`, `TauCeti.LFunctions.exists_meromorphic_eqOn_LSeries_unitaryHeckeCharacter`, `TauCeti.LFunctions.unitaryHeckeL`: global meromorphic continuation and canonical Hecke L-function of a unitary Hecke character.
- `TauCeti.LFunctions.exists_analyticOnNhd_sub_one_mul_dedekindZetaC`, `TauCeti.LFunctions.exists_analyticOnNhd_logDeriv_dedekindZetaC_sub_inv_one_sub`: holomorphic regularizations of `(s - 1) ζ_K(s)` and `ζ_K'(s)/ζ_K(s) - 1/(1 - s)` on `Re s > 0`.
- `TauCeti.LFunctions.twistedVonMangoldt`, `TauCeti.LFunctions.twistedVonMangoldtDirichletPoly`: twisted ideal von Mangoldt coefficients and their truncated Dirichlet polynomials.
- `TauCeti.LFunctions.endpointAvoidingSet`, `TauCeti.LFunctions.polarKernelExt`: endpoint-avoiding real cutoffs and the entire extension of `(1 - x^(z₀ - s)) / (z₀ - s)`.
- `TauCeti.LFunctions.tendsto_pow_log_div_exp_div_log_atTop`, `TauCeti.LFunctions.tendsto_log_div_exp_div_log_atTop`, `TauCeti.LFunctions.tendsto_pow_log_log_div_rpow_div_log_log_atTop`: sub-polynomial decay limits.

**Literature-linked results**

- *theorem, close match* — Meromorphic continuation, norm-power shift identities, 1-line nonvanishing, and negative logarithmic-derivative Dirichlet series identities for unitary Hecke L-functions and Dedekind zeta. (42 declarations; Hecke 1920; Neukirch 1999; Coleman 1990)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*


### Polynomial Vertical Strip Growth for Normalized Unitary Hecke L-Functions

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_1P2.DualGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_1P2/DualGrowth.lean) · 2 public theorems · 0 definitions · 838 lines

For every number field `K` and every normalized unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`, `heckeAvgImShift χ = 0`), this module combines the reciprocal Gamma bounds and dual-lattice Mellin estimates on `Re s = -1/2` from `GammaDualBounds` with the Phragmén–Lindelöf principle in `-1/2 ≤ Re s ≤ 3/2` to establish polynomial vertical-strip growth of the analytic continuation of `(s - 1) * L(χ, s)` (and of `L(χ, s)` when `χ ≠ 1`).

**Main declarations**

- `TauCeti.LFunctions.exists_analyticOnNhd_sub_one_mul_LSeries_normalized_with_growth`: meromorphic and analytic continuation of `(s - 1) * L(χ, s)` with polynomial growth `O((|s.im| + 3) ^ ([K : ℚ] + 2))` on `1/4 ≤ Re s ≤ 3`.
- `TauCeti.LFunctions.exists_analyticOnNhd_LSeries_normalized_with_growth`: meromorphic and analytic continuation of `L(χ, s)` for `χ ≠ 1` with polynomial growth `O((|s.im| + 3) ^ ([K : ℚ] + 2))` on `1/4 ≤ Re s`.

**Literature-linked results**

- *theorem, close match* — Polynomial vertical-strip growth of the analytic continuation of (s - 1) * L(chi, s) and L(chi, s) for normalized unitary Hecke characters. (2 declarations; Hecke 1920; Narkiewicz 2004)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*


### Reciprocal Hecke Gamma Bounds and Dual Mellin Estimates on `Re s = -1/2`

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_1P2.GammaDualBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_1P2/GammaDualBounds.lean) · 10 public theorems · 3 definitions · 1,390 lines

This module provides the archimedean Gamma-ratio and dual-lattice Mellin estimates used to establish polynomial vertical-strip growth of normalized unitary Hecke `L`-functions:

1. **Reciprocal Hecke Gamma factor**: `invHeckeGammaFactor`, its entirety (`differentiable_invHeckeGammaFactor`), and quadratic exponential bound (`isBigO_invHeckeGammaFactor_exp_sq`).
2. **Algebraic Gamma-ratio bound on `Re s = -1/2`** (`norm_heckeGammaFactor_dual_mul_inv_le_of_re_eq_neg_half`): using only the Gamma recurrence and conjugate symmetry (without Stirling), the ratio `heckeGammaFactor p (-m) (-v) (1 - s) / heckeGammaFactor p m v s` on `Re s = -1/2` is bounded by `C * (|s.im| + 3) ^ [K : ℚ]`.
3. **Dual lattice pullback and unfolding on `Re (1 - s) = 3/2`** (`norm_dual_mellin_le_of_re_eq_neg_half`): pulling back the Euclidean dual lattice of `J * 𝔣` along `z ↦ N₀⁻¹ • traceToEuclidean K z` reduces the dual Mellin kernel of `secWeightedFEPair` to an ideal-lattice Mellin kernel for the dual infinity type `(p, -m, -v)`.

**Main declarations**

- `TauCeti.LFunctions.invHeckeGammaFactor`, `TauCeti.LFunctions.differentiable_invHeckeGammaFactor`, `TauCeti.LFunctions.isBigO_invHeckeGammaFactor_exp_sq`.
- `TauCeti.LFunctions.norm_heckeGammaFactor_dual_mul_inv_le_of_re_eq_neg_half`.
- `TauCeti.LFunctions.secCosetDualWeight`, `TauCeti.LFunctions.secWeightedFEPair`, `TauCeti.LFunctions.norm_dual_mellin_le_of_re_eq_neg_half`.

**Literature-linked results**

- *theorem, close match* — Entirety and quadratic-exponential bounds for reciprocal Hecke Gamma factors and dual-lattice Mellin estimates on Re(s) = -1/2. (10 declarations; Hecke 1920; Neukirch 1999)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Classical Zero-Free Region and Logarithmic-Derivative Bound for Unitary Hecke L-Functions

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_1P2.HeckeZeroFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_1P2/HeckeZeroFree.lean) · 1 public theorems · 0 definitions · 571 lines

Using the Blaschke–Borel–Carathéodory–Landau lemmas, 3-4-1 inequality, and vertical-strip growth bounds from `ZeroFreeBase`, this module proves the classical zero-free region `σ > 1 - C / log (|t| + 3)` and the `O((log (|t| + 3)) ^ 2)` logarithmic-derivative bound on `σ ≥ 1 - α * C / log (|t| + 3)` for every unitary Hecke character `χ` (`χ.shift = 0`) that is not a pure imaginary norm power, under standard Lean axioms. Its 1-to-1 companion outline is.

**Main declarations**

- `LFunctions.exists_zero_free_and_logDeriv_bound_unitaryHeckeL`

**Literature-linked results**

- *theorem, exact match* — Classical zero-free region and O((log(|t| + 3))^2) logarithmic-derivative bound for unitary Hecke L-functions not coming from pure imaginary norm powers. (1 declaration; Coleman 1990; Heath-Brown 1992; Lagarias, Montgomery & Odlyzko 1979)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*


### Quantitative One-Line Truncated Perron Formula and Rectangular Contour Shifts

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_1P2.PerronOneLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_1P2/PerronOneLine.lean) · 14 public theorems · 4 definitions · 1,485 lines

This module establishes quantitative one-line truncated Perron bounds for ideal arithmetic functions dominated by the ideal von Mangoldt function $\Lambda_K$, together with rectangular contour-shift identities across one or two simple poles and explicit side-integral estimates.

**Main declarations**

- `TauCeti.LFunctions.norm_normCoeff_vonMangoldt_le_finrank_mul_natVonMangoldt`, `TauCeti.LFunctions.norm_normCoeff_vonMangoldt_le`, `TauCeti.LFunctions.norm_normCoeff_le_finrank_mul_natVonMangoldt`, `TauCeti.LFunctions.sum_normCoeff_vonMangoldt_div_rpow_le`: fiber and pole bounds for the norm-regrouped ideal von Mangoldt function.
- `TauCeti.LFunctions.exists_perron_oneLine_error_nonint`, `TauCeti.LFunctions.exists_perron_oneLine_error_natCast_step`, `TauCeti.LFunctions.exists_perron_oneLine_error_natCast`, `TauCeti.LFunctions.exists_perron_oneLine_error_all`: quantitative truncated Perron error bounds on $\mathrm{Re}(s) = 1$.
- `TauCeti.LFunctions.perronRectVerticalIntegral`, `TauCeti.LFunctions.perronRectHorizontalIntegral`, `TauCeti.LFunctions.perron_rect_shift_one_pole`, `TauCeti.LFunctions.perron_rect_shift_two_poles`: rectangular contour integrals and shifts.
- `TauCeti.LFunctions.norm_perronRectVerticalIntegral_neg_le`, `TauCeti.LFunctions.norm_perronRectHorizontalIntegral_le`: contour side bounds.

**Literature-linked results**

- *theorem, close match* — Quantitative truncated Perron error bounds on Re(s) = 1 and rectangular contour-shift residue identities across one or two simple poles. (14 declarations; Montgomery & Vaughan 2006; Davenport 1980; Lagarias, Montgomery & Odlyzko 1979)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*


### Blaschke–Borel–Carathéodory, 3-4-1, and Growth Infrastructure for Zero-Free Regions

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_1P2.ZeroFreeBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_1P2/ZeroFreeBase.lean) · 9 public theorems · 0 definitions · 1,379 lines

Using the polynomial vertical-strip growth of normalized unitary Hecke L-functions from `DualGrowth` and the local Blaschke–Borel–Carathéodory–Landau method, this module proves:

1. **General Blaschke–Borel–Carathéodory–Landau lemmas** on disks `closedBall s₀ R`:
- `neg_re_logDeriv_le_of_analyticOnNhd_closedBall`,
- `neg_re_logDeriv_le_of_analyticOnNhd_closedBall_drop`,
- `norm_logDeriv_le_of_zero_free_ball`,
- `borelCaratheodory_ratio_chain`.
2. **Dirichlet-series inverse, pole, and 3-4-1 bounds** for unitary Hecke L-functions on `1 < s.re`:
- `exists_inv_norm_LSeries_unitary_le`: `‖L(s, w)⁻¹‖ ≤ C / (s.re - 1)` for `1 < s.re ≤ 2`,
- `exists_neg_re_logDeriv_dedekindZetaC_real_le`: `-(logDeriv ζ_K σ).re ≤ 1 / (σ - 1) + C₀`,
- `three_four_one_unitaryHeckeL`: `0 ≤ 3 * (-logDeriv ζ_K(σ)).re + 4 * (-logDeriv L(σ + it, χ)).re +` `(-logDeriv L(σ + 2it, χ²)).re + C_cond`.
3. **Vertical-strip polynomial growth wrappers** for `unitaryHeckeL` and `dedekindZetaC`:
- `exists_norm_unitaryHeckeL_le_of_not_normPow`,
- `exists_norm_dedekindZetaC_le_away_from_one`.

**Public declarations** (extracted from source; the module docstring lists none)

`neg_re_logDeriv_le_of_analyticOnNhd_closedBall`, `neg_re_logDeriv_le_of_analyticOnNhd_closedBall_drop`, `norm_logDeriv_le_of_zero_free_ball`, `borelCaratheodory_ratio_chain`, `exists_inv_norm_LSeries_unitary_le`, `exists_neg_re_logDeriv_dedekindZetaC_real_le`, `three_four_one_unitaryHeckeL`, `exists_norm_unitaryHeckeL_le_of_not_normPow`, `exists_norm_dedekindZetaC_le_away_from_one`

**Literature-linked results**

- *theorem, close match* — Blaschke-Borel-Caratheodory-Landau logarithmic-derivative bounds on disks, the 3-4-1 inequality for unitary Hecke L-functions, and vertical-strip growth wrappers. (9 declarations; Coleman 1990; Montgomery & Vaughan 2006; Lagarias, Montgomery & Odlyzko 1979)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*


### Classical Zero-Free Region and Logarithmic-Derivative Bound for `dedekindZetaC`

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_1P2.ZetaZeroFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_1P2/ZetaZeroFree.lean) · 3 public theorems · 0 definitions · 683 lines

Using the Blaschke–Borel–Carathéodory–Landau lemmas, 3-4-1 inequality, and vertical-strip growth bounds from `ZeroFreeBase`, this module proves the classical de la Vallée Poussin zero-free region `σ > 1 - C / log (|t| + 3)` and the `O((log (|t| + 3)) ^ 2)` logarithmic-derivative bound on `σ ≥ 1 - α * C / log (|t| + 3)` (`|t| ≥ 1`) for `dedekindZetaC K`.

**Main declarations**

- `TauCeti.LFunctions.exists_zero_free_and_logDeriv_bound_dedekindZetaC`

**Literature-linked results**

- *theorem, exact match* — Classical de la Vallee Poussin zero-free region and squared-logarithmic derivative bound near Re(s) = 1 for the Dedekind zeta function. (3 declarations; Lagarias, Montgomery & Odlyzko 1979; Coleman 1990; Montgomery & Vaughan 2006)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Coleman 1990](https://doi.org/10.1112/s0025579300013000), *A zero-free region for the Hecke L-functions*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Euler Products on the 1-Line for Finite Hecke L-Functions (Part 1)

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P1.lean) · 10 public theorems · 0 definitions · 751 lines

This module assembles the uniform boundary convergence theorems for reciprocal partial Euler logarithms of finite Hecke $L$-functions $L(s, \chi)$ along compact subsets of the vertical line $\mathrm{Re}(s) = 1$, for a number field $F$ and a unitary Hecke character $\chi$ of the idele class group $C_F$.

**Main declarations**

- `NumberField.HeckeAnalytic.unitaryHeckeWeight_primePower_eq_primeIdealHeckeCharVal_pow`: evaluation of the unitary Hecke weight on prime powers via `primeIdealHeckeCharVal`.
- `NumberField.HeckeAnalytic.weightEulerLogTerm_unitary_eq_sum_unramifiedFiber`: regrouping of the norm-$n$ Euler-logarithm coefficient over unramified prime powers of norm `n`.
- `NumberField.HeckeAnalytic.sum_Icc_weightEulerLogTerm_eq_unramifiedPrimePowers`: identification of norm-grouped partial sums `⌈x⌉₊ ≤ n ≤ ⌊X⌋₊` with unramified prime-power sums over `x ≤ N(𝔭^m) ≤ X`.
- `NumberField.HeckeAnalytic.tendstoUniformlyOn_invLogWeight_mul_heckePoleOscillation_away`: uniform decay of `(log N)⁻¹ * g_N(s)` to `0` on `1 + i((-∞, t₀ - A] ∪ [t₀ + A, +∞))`.
- `NumberField.HeckeAnalytic.tendstoUniformlyOn_eulerLog_normPow` and `NumberField.HeckeAnalytic.eulerProduct_oneLine_trivialOnNormOne`: uniform boundary convergence and asymptotics in the norm-character case `χ|_{C_F¹} = 1`.
- `NumberField.HeckeAnalytic.eulerProduct_oneLine_nontrivialOnNormOne`: uniform boundary convergence and asymptotics in the nontrivial-on-`C_F¹` case.
- `NumberField.HeckeAnalytic.witness_eulerProduct_oneLine_trivial_cyclotomic`, `NumberField.HeckeAnalytic.witness_eulerProduct_oneLine_trivial_normPow_rat`, and `NumberField.HeckeAnalytic.witness_eulerProduct_oneLine_nontrivial_rat`: concrete intended-domain witnesses instantiating both regimes on nonempty compact intervals.

**Literature-linked results**

- *theorem, close match* — Uniform convergence on compact subsets of Re(s) = 1 for truncated Euler-logarithm series of unitary Hecke characters in both norm-power and nontrivial regimes. (10 declarations; Montgomery & Vaughan 2006; Conrad 2005; Zagier 1997)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Conrad 2005](https://doi.org/10.4153/cjm-2005-012-6), *Partial Euler Products on the Critical Line*; [Zagier 1997](https://doi.org/10.1080/00029890.1997.11990704), *Newman's Short Proof of the Prime Number Theorem*


### Uniform Logarithmic-Derivative Asymptotics on the Line `Re(s) = 1`

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P1.LogDerivAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P1/LogDerivAsymptotics.lean) · 9 public theorems · 1 definitions · 976 lines

This module establishes uniform asymptotics on compact segments of the vertical line `Re(s) = 1` for the logarithmic-derivative partial sums `weightLogDerivPartialSum (unitaryHeckeWeight χ hχ).1 x s` of a unitary Hecke character `χ` of a number field `F`, using the uniform Newman Tauberian theorem (`UniformNewman`).

**Main declarations**

- `NumberField.HeckeAnalytic.continuous_weightLogDerivPartialSum`: continuity of `s ↦ weightLogDerivPartialSum w x s`.
- `NumberField.HeckeAnalytic.intervalIntegral_exp_neg_mul_idealSummatory`: exact truncated Laplace transform identity for an ideal summatory function.
- `NumberField.HeckeAnalytic.weightLogDerivPartialSum_normPow_neg_I_mul`: shifting identity expressing the partial sum for `χ = ‖·‖ ^ (-I * t₀)` as the trivial-weight partial sum evaluated at `s - I * t₀`.
- `NumberField.HeckeAnalytic.dedekindZetaRegLogDeriv`, `NumberField.HeckeAnalytic.analyticAt_dedekindZetaRegLogDeriv`, `NumberField.HeckeAnalytic.dedekindZetaRegLogDeriv_eq_of_one_lt_re`: canonical analytic extension of `-ζ_F'(s) / ζ_F(s) - 1 / (s - 1)` to `Re(s) ≥ 1`.
- `NumberField.HeckeAnalytic.tendstoUniformlyOn_weightLogDerivPartialSum_real_sub_poleOscillation`, `NumberField.HeckeAnalytic.tendstoUniformlyOn_weightLogDerivPartialSum_sub_heckePoleOscillation`, `NumberField.HeckeAnalytic.continuousOn_weightLogDerivPartialSum_sub_heckePoleOscillation`: uniform boundary asymptotics and continuity in the norm-character case.
- `exists_analyticOnNhd_tendstoUniformlyOn_weightLogDerivPartialSum_nontrivial`: existence of the analytic continuation `L₀` and uniform boundary convergence in the nontrivial-on-`C_F¹` case.

**Literature-linked results**

- *theorem, close match* — Uniform convergence on compact segments of Re(s) = 1 for logarithmic-derivative partial sums of unitary Hecke characters in both norm-character and nontrivial regimes. (9 declarations; Zagier 1997; Newman 1980; Hecke 1920)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Zagier 1997](https://doi.org/10.1080/00029890.1997.11990704), *Newman's Short Proof of the Prime Number Theorem*; [Newman 1980](https://doi.org/10.1080/00029890.1980.11995126), *Simple Analytic Proof of the Prime Number Theorem*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*


### Norm-One Trivial Unitary Hecke Characters and Analytic Dedekind Log-Derivative

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P1.NormOneCharacters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P1/NormOneCharacters.lean) · 8 public theorems · 1 definitions · 288 lines

This module classifies unitary Hecke characters of a number field $F$ that are trivial on the norm-one idele class group $C_F^1$, constructs an explicit unitary Hecke character of $\mathbb{Q}$ that is nontrivial on $C_{\mathbb{Q}}^1$, and upgrades the regularized logarithmic derivative of the Dedekind zeta function $\zeta_F$ to an analytic function on a neighborhood of $\{\mathrm{Re}\, s \ge 1\}$.

**Main declarations**

- `NumberField.HeckeAnalytic.normPow_apply_eq_one_of_mem_normOne`: every norm character `‖·‖ ^ s` is trivial on the norm-one idele class group `C_F¹`.
- `NumberField.HeckeAnalytic.normPow_injective`: the map `s ↦ ‖·‖ ^ s` from `ℂ` to `HeckeCharacter F` is injective.
- `NumberField.HeckeAnalytic.normPow_neg_I_mul_injective`: the purely imaginary parametrization `t₀ ↦ ‖·‖ ^ (-I * t₀)` from `ℝ` to `HeckeCharacter F` is injective.
- `NumberField.HeckeAnalytic.trivialOnNormOne_iff_exists_normPow`: a unitary Hecke character is trivial on `C_F¹` if and only if it equals `‖·‖ ^ (-I * t₀)` for some `t₀ : ℝ`.
- `NumberField.HeckeAnalytic.existsUnique_normPow_of_trivialOnNormOne`: uniqueness of the real parameter `t₀` for a unitary Hecke character trivial on `C_F¹`.
- `NumberField.HeckeAnalytic.not_trivialOnNormOne_iff`: a unitary Hecke character is nontrivial on `C_F¹` if and only if it is not equal to `‖·‖ ^ (I * t)` for any `t : ℝ`.
- `NumberField.HeckeAnalytic.exists_nontrivialOnNormOne_rat`: existence of a unitary Hecke character of `ℚ` nontrivial on `C_ℚ¹` (from the odd quadratic Dirichlet character mod `4`).
- `NumberField.HeckeAnalytic.exists_analyticOnNhd_neg_deriv_dedekindZeta_div_sub`: `-ζ_F'(s) / ζ_F(s) - 1 / (s - 1)` extends from `Re s > 1` to a function analytic at every `s` with `1 ≤ s.re`.

**Literature-linked results**

- *theorem, close match* — Classification of unitary Hecke characters trivial on the norm-one idele class group as imaginary norm powers and neighborhood analyticity of the regularized Dedekind logarithmic derivative. (8 declarations; Neukirch 1999; Hecke 1920)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*


### Partial Summation and Prime-Power Norm Regrouping for Hecke Analytic Series

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P1.PartialSummation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P1/PartialSummation.lean) · 33 public theorems · 9 definitions · 748 lines

Flags: 1 formalization caveat

This module establishes the discrete partial summation apparatus, uniform convergence criteria for inverse-logarithm weighted tails, prime-power norm regrouping for multiplicative ideal weights, and the boundary pole oscillation kernel used in the analytic study of Euler logarithms of Hecke $L$-functions on the vertical line $\mathrm{Re}(s) = 1$.

**Main declarations**

- `verticalLineSegment`, `mem_verticalLineSegment`, `isCompact_verticalLineSegment`, `re_eq_one_of_mem_verticalLineSegment`: vertical line segments $\{1 + it : t \in K\} \subset \mathbb{C}$ and their compactness.
- `invLogWeight`, `invLogDiff`, `sum_Icc_invLogDiff`, `sum_Icc_norm_invLogDiff`, `summable_norm_invLogDiff_tail`, `tsum_norm_invLogDiff_tail`: the sequence $a_n = 1 / \log n$ ($n > 1$) and telescoping properties of its first differences.
- `sum_Icc_zero_mul_eq_partialSummation`, `sum_Icc_mul_eq_partialSummation`: discrete partial summation formulas on `[0, N]` and `[M, N]`.
- `summable_mul_invLogDiff_tail`, `norm_tsum_mul_invLogDiff_tail_le`, `tendstoUniformlyOn_sum_Icc_mul_invLogDiff`, `continuousOn_tsum_mul_invLogDiff_tail`: absolute and uniform convergence of inverse-logarithm difference tails.
- `primePowerNormFiber`, `weightLogDerivCoeff`, `weightLogDerivPartialSum`, `weightLogDerivPartialSum_eq_idealSummatory`, `weightEulerLogCoeff`, `weightEulerLogTerm`, `weightEulerLogTerm_eq_invLogWeight_mul`, `sum_Icc_weightEulerLogTerm_eq_primePowersLE`, `sum_Icc_weightEulerLogTerm_between`: prime-power norm regrouping for a `TauCeti.MultiplicativeIdealWeight`.
- `heckePoleOscillation`, `heckePoleOscillation_eq_sub_one_div`, `continuousOn_heckePoleOscillation`, `exists_pos_le_norm_one_add_I_mul_sub`, `norm_heckePoleOscillation_le`, `tendstoUniformlyOn_invLogWeight_mul_heckePoleOscillation`, `tendsto_heckePoleOscillation_at_pole`: the pole oscillation kernel $-(1 - n^{1 + it_0 - s}) / (1 + it_0 - s)$, its uniform bounds away from $1 + it_0$, and its removable singularity at $s = 1 + it_0$.

**Literature-linked results**

- *theorem, close match* — Partial-summation identities expressing truncated Euler-logarithm sums in terms of von Mangoldt partial sums and reciprocal-logarithm differences. (33 declarations; Montgomery & Vaughan 2006; Conrad 2005)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Conrad 2005](https://doi.org/10.4153/cjm-2005-012-6), *Partial Euler Products on the Critical Line*


### Uniform Newman Tauberian Theorem on Compact Sets of the Imaginary Axis

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P1.UniformNewman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P1/UniformNewman.lean) · 4 public theorems · 0 definitions · 341 lines

This module extends Newman's Tauberian theorem for bounded Laplace transforms from pointwise convergence at `0` to uniform convergence along compact subsets of the imaginary axis.

**Main declarations**

- `NumberField.HeckeAnalytic.exists_convex_newmanDetour_subset_shift`: constructs a common open convex domain `U` and detour width `δ > 0` whose imaginary shifts `U + I * τ` stay inside `Ω` for all `τ ∈ K`.
- `NumberField.HeckeAnalytic.tendsto_integral_exp_neg_mul_one_sub_sq`: dominated convergence decay of the uniform detour integral `∫ s in -1..1, exp (-(T * δ * (1 - s ^ 2)))` to `0` as `T → ∞`.
- `NumberField.HeckeAnalytic.tendstoUniformlyOn_newmanLaplace`: uniform Newman Tauberian theorem on compact subsets `K ⊆ ℝ` for `G` holomorphic on an open neighborhood `Ω` of the closed right half-plane.
- `NumberField.HeckeAnalytic.tendstoUniformlyOn_newmanLaplace_of_analyticAt`: pointwise-analyticity variant assuming `AnalyticAt ℂ G z` on the imaginary axis `re z = 0`.

**Literature-linked results**

- *theorem, exact match* — Uniform parameter-dependent version of Newman's contour Tauberian theorem on compact parameter sets. (4 declarations; Newman 1980; Zagier 1997)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Newman 1980](https://doi.org/10.1080/00029890.1980.11995126), *Simple Analytic Proof of the Prime Number Theorem*; [Zagier 1997](https://doi.org/10.1080/00029890.1997.11990704), *Newman's Short Proof of the Prime Number Theorem*


### Euler Products of Finite Hecke `L`-Functions on the `1`-Line

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P2.lean) · 18 public theorems · 0 definitions · 993 lines

For any number field `K : Type*` and any unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`), this module establishes the theory of partial prime sums and partial Euler products on the boundary line `Re s = 1`, proved using standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Locally uniform convergence of partial prime sums**: `LFunctions.tendstoLocallyUniformlyOn_partialPrimeSum_of_nontrivial` on `ℝ` when `χ|_{C_K¹} ≠ 1`, and `LFunctions.tendstoLocallyUniformlyOn_partialPrimeSum_of_normPow` on `ℝ \ {t₀}` when `χ = |·|^{-i t₀}`.
2. **Exponential factorization of `E_{f, x}(1 + it, χ) * L_f(1 + it, χ)`**:
- `LFunctions.partialEulerFactorInv_mul_L_eq_exp_of_normPow`: on any compact `S ⊆ ℝ \ {t₀}` when `χ = |·|^{-i t₀}`, for every `ε > 0` there exists `x₀ > 2` and for each `x ≥ x₀` a continuous function `F_x` on `S` with `‖F_x(t)‖ ≤ 2 * ε / log x` such that `E_{f, x}(1 + it, χ) * L_f(1 + it, χ) = exp (F_x(t) + G_x(t) + H_x(1 + it))`, where `G_x(t) = oscillatoryTail t₀ x t` and `H_x` is the higher-prime-power tail;
- `LFunctions.partialEulerFactorInv_mul_L_eq_exp_of_nontrivial`: on any compact `S ⊆ ℝ` when `χ|_{C_K¹} ≠ 1`, `E_{f, x}(1 + it, χ) * L_f(1 + it, χ) = exp (F_x(t) + H_x(1 + it))` with `‖F_x(t)‖ ≤ 2 * ε / log x`.
3. **Uniform and locally uniform convergence of partial Euler products**: `LFunctions.tendstoUniformlyOn_partialEulerFactorInv_mul_L_of_nontrivial`, `LFunctions.tendstoUniformlyOn_partialEulerFactorInv_mul_L_of_normPow`, `LFunctions.tendstoLocallyUniformlyOn_partialEulerFactorInv_of_nontrivial`, `LFunctions.tendstoLocallyUniformlyOn_partialEulerProd_of_nontrivial`, `LFunctions.tendstoLocallyUniformlyOn_partialEulerFactorInv_of_normPow`, and `LFunctions.tendstoLocallyUniformlyOn_partialEulerProd_of_normPow`.
4. **Mertens' product theorem for `K` with strict `< x` cutoff**: `LFunctions.partialEulerFactorInv_at_pole_eq_real_prod`, `LFunctions.mertens_partialEulerFactorInv_normPow` (`E_{f, x}(1 + i t₀, |·|^{-i t₀}) * (exp γ * κ_K * log x) → 1`), and `LFunctions.tendsto_partialEulerFactorInv_at_pole_zero`.
5. **Pointwise convergence on `1 + iℝ` and non-uniformity near `t₀`**: `LFunctions.tendsto_partialEulerFactorInv_pointwise_of_normPow`, `LFunctions.not_tendstoUniformlyOn_partialEulerFactorInv_mul_L_near_pole`, and `LFunctions.not_tendstoUniformlyOn_partialEulerProd_near_pole`.
6. **Concrete witnesses over `ℚ`**: `LFunctions.witness_trivial_rat` and `LFunctions.witness_nontrivial_chi4_rat`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendstoLocallyUniformlyOn_partialPrimeSum_of_nontrivial`, `tendstoLocallyUniformlyOn_partialPrimeSum_of_normPow`, `partialEulerFactorInv_mul_L_eq_exp_of_normPow`, `partialEulerFactorInv_mul_L_eq_exp_of_nontrivial`, `tendstoUniformlyOn_partialEulerFactorInv_mul_L_of_nontrivial`, `tendstoUniformlyOn_partialEulerFactorInv_mul_L_of_normPow`, `tendstoLocallyUniformlyOn_partialEulerFactorInv_of_nontrivial`, `tendstoLocallyUniformlyOn_partialEulerProd_of_nontrivial`, `tendstoLocallyUniformlyOn_partialEulerFactorInv_of_normPow`, `tendstoLocallyUniformlyOn_partialEulerProd_of_normPow`, `partialEulerFactorInv_at_pole_eq_real_prod`, `mertens_partialEulerFactorInv_normPow`, `tendsto_partialEulerFactorInv_at_pole_zero`, `tendsto_partialEulerFactorInv_pointwise_of_normPow`, `not_tendstoUniformlyOn_partialEulerFactorInv_mul_L_near_pole`, `not_tendstoUniformlyOn_partialEulerProd_near_pole`, `witness_trivial_rat`, `witness_nontrivial_chi4_rat`

**Literature-linked results**

- *theorem, close match* — Locally uniform convergence of partial prime sums and partial Euler products on Re(s) = 1, Mertens-type pole decay, and failure of uniform convergence across the pole. (18 declarations; Montgomery & Vaughan 2006; Conrad 2005; Molteni 2002)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Conrad 2005](https://doi.org/10.4153/cjm-2005-012-6), *Partial Euler Products on the Critical Line*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*


### Discrete Abel Summation on the 1-Line and Ordered Euler-Logarithm Limits

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P2.AbelTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P2/AbelTail.lean) · 12 public theorems · 0 definitions · 818 lines

This module combines the uniform 1-line convergence of the von Mangoldt partial sums (`LogDerivLimit`) with exact discrete Abel summation against `1 / log n` to establish:

1. `abelSum_invLog_of_tendstoUniformlyOn`: general discrete Abel summation turning uniform convergence `S_n(t) → L(t)` on `K ⊆ ℝ` into an explicit tail function `F_x` continuous on `K` with `‖F_x(t)‖ ≤ 2 * ε / log x`.
2. `unitaryEulerLogCoeff_eq_vonMangoldt_div_log`, `partialPrimePowerLogSum_sub_eq_sum_range`, and `unitaryEulerLogCoeff_div_cpow_eq_sub`: exact arithmetic bridge between `partialPrimePowerLogSum` and the von Mangoldt partial sums divided by `log n`.
3. **Theorem B.7.2.1 (2)** (`exists_tail_partialPrimePowerLogSum_of_nontrivial`): for `χ|_{C_K¹} ≠ 1` and compact `S ⊆ ℝ`, for every `ε > 0` there exists `x₀ > 2` and for all `x ≥ x₀` a continuous function `F_x` on `S` with `‖F_x(t)‖ ≤ 2 * ε / log x` such that `partialPrimePowerLogSum w N (1 + it) - partialPrimePowerLogSum w x (1 + it) → F_x(t)` uniformly on `S` as `N → ∞`.
4. **Theorem B.7.2.1 (1)** (`exists_tail_partialPrimePowerLogSum_of_normPow`): for `χ = |·|^{-i t₀}` and compact `S ⊆ ℝ \ {t₀}`, for every `ε > 0` there exists `x₀ > 2` and for all `x ≥ x₀` a continuous function `F_x` on `S` with `‖F_x(t)‖ ≤ 2 * ε / log x` such that `partialPrimePowerLogSum w N (1 + it) - partialPrimePowerLogSum w x (1 + it) → F_x(t) + G_x(t)` uniformly on `S` as `N → ∞`, where `G_x(t) = oscillatoryTail t₀ x t`.
5. **Exponential identification** (`exp_eq_of_tendsto_sum_Icc_unitaryEulerLogCoeff`, `tendstoUniformlyOn_partialPrimePowerLogSum_of_nontrivial`, `tendstoUniformlyOn_partialPrimePowerLogSum_of_normPow`): on compact `S ⊆ ℝ` (or `S ⊆ ℝ \ {t₀}`), `partialPrimePowerLogSum w x (1 + it)` converges uniformly to a continuous logarithm `P(t)` with `exp (P t) = unitaryHeckeLFunction hχ (1 + I * t)`.

**Public declarations** (extracted from source; the module docstring lists none)

`abelSum_invLog_of_tendstoUniformlyOn`, `unitaryEulerLogCoeff_eq_vonMangoldt_div_log`, `partialPrimePowerLogSum_eq_sum_Icc`, `partialPrimePowerLogSum_sub_eq_sum_range`, `unitaryEulerLogCoeff_div_cpow_eq_sub`, `exists_tail_partialPrimePowerLogSum_of_nontrivial`, `exists_tail_partialPrimePowerLogSum_of_normPow`, `exists_differentiableOn_exp_eq_unitaryHeckeLFunction_of_nontrivial`, `tendstoUniformlyOn_partialPrimePowerLogSum_of_nontrivial`, `exp_eq_of_tendsto_sum_Icc_unitaryEulerLogCoeff`, `continuous_partialPrimePowerLogSum_one_add_mul_I`, `tendstoUniformlyOn_partialPrimePowerLogSum_of_normPow`

**Literature-linked results**

- *theorem, close match* — Abel summation tail bounds relating prime-sum remainders and logarithmic-derivative partial sums on compact subsets of Re(s) = 1. (12 declarations; Montgomery & Vaughan 2006; Conrad 2005)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Conrad 2005](https://doi.org/10.4153/cjm-2005-012-6), *Partial Euler Products on the Critical Line*


### Hecke Euler-Product Logarithms, Higher-Power Tails, and Unitary Dichotomy

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P2.HeckeEulerLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P2/HeckeEulerLog.lean) · 35 public theorems · 14 definitions · 1,153 lines

Flags: 1 formalization caveat

This module builds the arithmetic-analytic bridge for Section B.7.2 on a number field `K` and a unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`), using verbatim PaperLib/TauCeti carriers:

1. **Dichotomy of unitary Hecke characters on `C_K¹`** (`isTrivialOnNormOne_iff_exists_normPow`): a unitary Hecke character `χ` is trivial on the compact norm-one idele class group `IdeleClassGroup.normOne K` if and only if there exists a unique `t₀ : ℝ` such that `χ = HeckeCharacter.normPow K (-(I * t₀))`.
2. **Euler-logarithm coefficients of a unitary ideal weight** (`unitaryEulerLogCoeff w n`): `w.1 A / (primePowerExponent A : ℂ)` summed over prime-power ideals `A` of norm `n`, which satisfies `‖unitaryEulerLogCoeff w n‖ ≤ [K : ℚ]` (uniformly bounded in `n`), has `LSeriesHasSum` equal to `w.1.primePowSum s` on `1 < s.re`, and satisfies `exp (w.1.primePowSum s) = LSeries (normCoeff K w.toIdealArithmeticFunction) s`.
3. **Absolute convergence and uniform bounds for the higher-prime-power tail `H_x(s)`**: for `w : UnitaryIdealWeight K`, `x : ℝ`, and `s : ℂ` with `1 ≤ s.re`:
- `higherPrimePowerLogSum w s`: `∑'_{v, k} w(v)^{k+2} / ((k + 2) * N(v)^{(k+2)s})`, absolutely convergent and uniformly bounded on `1 ≤ s.re`.
- `higherPrimePowerLogTail w x s`: the tail `H_x(s) = -∑_{N(v) < x, N(v)^{k+2} ≥ x} w(v)^{k+2} / ((k + 2) * N(v)^{(k+2)s})`, which converges to `0` uniformly on `{s | 1 ≤ s.re}` as `x → ∞`.
4. **Partial Euler products and prime sums on the 1-line**:
- `partialPrimeSum w x s = ∑_{N(v) < x} w(v) / N(v)^s`
- `partialEulerFactorInv w x s = ∏_{N(v) < x} (1 - w(v) / N(v)^s)` (the function `E_{f,x}(s, χ)`)
- `partialEulerProd w x s = ∏_{N(v) < x} (1 - w(v) / N(v)^s)⁻¹` (the reciprocal partial product)
- Exact logarithmic identity `partialEulerFactorInv_eq_exp` relating `E_{f,x}(s, w)` to `partialPrimePowerLogSum` and `higherPrimePowerLogTail`.

**Main declarations**

- `TauCeti.LFunctions.isTrivialOnNormOne_iff_exists_normPow`, `TauCeti.LFunctions.existsUnique_normPow_of_trivial_on_normOne`: characterization of unitary Hecke characters trivial on `C_K¹`.
- `TauCeti.LFunctions.unitaryEulerLogCoeff`: norm-regrouped coefficients of `log L(s, w)` with uniform bound `norm_unitaryEulerLogCoeff_le`.
- `TauCeti.LFunctions.LSeriesHasSum_unitaryEulerLogCoeff`: `LSeriesHasSum` to `w.1.primePowSum s` on `1 < s.re`.
- `TauCeti.LFunctions.higherPrimePowerLogTerm`, `TauCeti.LFunctions.higherPrimePowerLogTail`: higher prime power tail `H_x(s)` and uniform decay `tendstoUniformlyOn_higherPrimePowerLogTail`.
- `TauCeti.LFunctions.partialPrimeSum`, `TauCeti.LFunctions.partialPrimePowerLogSum`, `TauCeti.LFunctions.partialEulerFactorInv`, `TauCeti.LFunctions.partialEulerProd`: the partial sums and partial Euler products for `N(v) < x`.
- `TauCeti.LFunctions.partialEulerFactorInv_eq_exp`: exact exponential identity relating `E_{f,x}(s, w)` to `partialPrimePowerLogSum` and `higherPrimePowerLogTail`.

**Literature-linked results**

- *theorem, close match* — Absolute convergence of higher-prime-power Euler-logarithm tails on Re(s) > 1/2 and exponential factorization of partial Euler products. (35 declarations; Montgomery & Vaughan 2006; Conrad 2005; Molteni 2002)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Conrad 2005](https://doi.org/10.4153/cjm-2005-012-6), *Partial Euler Products on the Critical Line*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*


### Uniform 1-Line Convergence of Hecke Logarithmic Derivatives

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P2.LogDerivLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P2/LogDerivLimit.lean) · 12 public theorems · 1 definitions · 1,149 lines

This module establishes the canonical continuation of finite Hecke `L`-functions and the uniform 1-line convergence of the von Mangoldt partial sums `∑_{N(A) ≤ x} χ(A) Λ_K(A) / N(A)^{1 + it}` (Theorem B.7.1.2) for every number field `K` and every unitary Hecke character `χ : HeckeCharacter K` (`χ.shift = 0`):

1. **Canonical finite Hecke L-function continuation `unitaryHeckeLFunction`** on `{s | 0 < s.re}` (for `χ|_{C_K¹} ≠ 1`) and `{s | 1 - 1/[K:ℚ] < s.re} \ {1 + i t₀}` (for `χ = |·|^{-i t₀}`), nonvanishing on `{s | 1 ≤ s.re}` (resp. `{s | 1 ≤ s.re} \ {1 + i t₀}`).
2. **Holomorphic continuation of the logarithmic derivative**:
- When `χ` is nontrivial on `C_K¹`, `-L_f'/L_f` is holomorphic on an open neighborhood of `{s | 1 ≤ s.re}` (`exists_isOpen_differentiableOn_neg_logDeriv_unitaryHeckeLFunction`).
- For the Dedekind zeta function `ζ_K`, `-ζ_K'/ζ_K - 1/(s - 1)` extends holomorphically to an open neighborhood of `{s | 1 ≤ s.re}` (`exists_isOpen_differentiableOn_neg_logDeriv_dedekindZeta_sub`).
3. **Uniform 1-line von Mangoldt convergence** on compact subsets of `ℝ` (resp. `ℝ \ {0}` for `ζ_K`) via `UniformNewman.tendstoUniformlyOn_newmanLaplace_integral` and `UnitaryHeckePNT.isLittleO_idealSummatory_vonMangoldtTransform_unitaryHeckeWeight` / `TauCeti.primeIdealTheorem` (`tendstoUniformlyOn_vonMangoldt_one_add_mul_I_of_nontrivial`, `tendstoUniformlyOn_vonMangoldt_dedekindZeta_one_add_mul_I`).

**Public declarations** (extracted from source; the module docstring lists none)

`unitaryHeckeLFunction`, `analyticOnNhd_unitaryHeckeLFunction_of_nontrivial`, `eqOn_unitaryHeckeLFunction_LSeries_of_nontrivial`, `unitaryHeckeLFunction_ne_zero_of_nontrivial`, `unitaryHeckeWeight_normPow_neg_I_mul`, `LSeries_unitaryHeckeWeight_normPow_neg_I_mul`, `unitaryHeckeLFunction_eq_dedekindZeta_shift`, `eqOn_unitaryHeckeLFunction_LSeries_of_normPow`, `differentiableOn_and_ne_zero_unitaryHeckeLFunction_of_normPow`, `exists_isOpen_differentiableOn_neg_logDeriv_dedekindZeta_sub`, `exists_isOpen_differentiableOn_neg_logDeriv_unitaryHeckeLFunction`, `tendstoUniformlyOn_vonMangoldt_one_add_mul_I_of_nontrivial`, `tendstoUniformlyOn_vonMangoldt_dedekindZeta_one_add_mul_I`

**Literature-linked results**

- *theorem, close match* — Neighborhood analyticity and boundary limit formulas for negative logarithmic derivatives of Dedekind zeta and unitary Hecke L-functions on Re(s) >= 1. (12 declarations; Neukirch 1999; Hecke 1920; Zagier 1997)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Zagier 1997](https://doi.org/10.1080/00029890.1997.11990704), *Newman's Short Proof of the Prime Number Theorem*


### The Oscillatory Tail Function `G_x(t)` on `ℝ \ {t₀}`

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P2.OscillatoryTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P2/OscillatoryTail.lean) · 24 public theorems · 4 definitions · 522 lines

This module defines and analyzes the oscillatory tail function `oscillatoryTail t₀ x t` corresponding to `G_x(t)` in Section B.7.2:

**Main declarations**

- `TauCeti.LSeries.oscillatoryCutoff`: `M = max 3 ⌈x⌉₊`.
- `TauCeti.LSeries.oscillatoryTailTerm`: the `k`-th term of the series defining `G_x(t)`.
- `TauCeti.LSeries.oscillatoryTail`: the function `G_x(t)`.
- `TauCeti.LSeries.summable_oscillatoryTailTerm`: absolute convergence.
- `TauCeti.LSeries.norm_oscillatoryTail_le`: explicit bound `4 / (|t - t₀| * log (M - 1))`.
- `TauCeti.LSeries.exists_norm_oscillatoryTail_le_div_log`: uniform `O_K(1 / log x)` bound on compact `K ⊆ ℝ \ {t₀}`.
- `TauCeti.LSeries.continuousOn_oscillatoryTail`: continuity on `{t | t ≠ t₀}`.
- `TauCeti.LSeries.tendstoUniformlyOn_oscillatoryTail_partialSum`: uniform convergence of the defining series on compact `K ⊆ ℝ \ {t₀}`.
- `TauCeti.LSeries.sum_abel_oscillatoryTail`, `TauCeti.LSeries.tendstoUniformlyOn_abel_oscillatoryTail`: exact Abel-summation identity connecting `oscillatoryTail` to the telescoping difference sum.

**Literature-linked results**

- *theorem, close match* — Summability, continuity away from t_0, pointwise decay, and non-uniform oscillation near the pole for the 1-line oscillatory Euler-product tail. (24 declarations; Conrad 2005; Molteni 2002)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Conrad 2005](https://doi.org/10.4153/cjm-2005-012-6), *Partial Euler Products on the Critical Line*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*


### Uniform Newman Tauberian Theorem on Compact Vertical Segments

`PaperLib.NumberTheory.HeckeAnalytic.SecB_7_2P2.UniformNewman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HeckeAnalytic/SecB_7_2P2/UniformNewman.lean) · 9 public theorems · 0 definitions · 500 lines

This module upgrades Newman's contour-detour Tauberian theorem and the ordered boundary convergence of bounded Dirichlet series to uniform convergence over compact vertical shifts `K ⊆ ℝ` (and locally uniform convergence on `ℝ`), on standard Lean axioms.

**Main results**

- `PaperLib.LSeries.tendstoUniformlyOn_integral_newmanDetour_mul_kernel_param`: uniform vanishing of parameterized Newman detour integrals over `K₀`.
- `PaperLib.LSeries.tendstoUniformlyOn_integral_newmanDetour_mul_kernel`: uniform vanishing of shift-family Newman detour integrals over compact `K ⊆ ℝ`.
- `PaperLib.LSeries.tendstoUniformlyOn_newmanLaplace_param`: parameterized uniform Newman Tauberian theorem over `K₀`.
- `PaperLib.LSeries.tendstoUniformlyOn_newmanLaplace_integral`: shift-family uniform Newman Tauberian theorem over compact `K ⊆ ℝ`.
- `PaperLib.LSeries.exists_uniform_newmanDetour_shift`: uniform convex detour domain and bound for `z ↦ F (z + 1 + I * t) + stepCorrection a (z + I * t)` over compact `K₀ ⊆ ℝ`.
- `PaperLib.LSeries.tendstoUniformlyOn_dirichlet_of_tendstoUniformlyOn_stepIntegral`: transfer from uniform step-integral convergence to uniform Dirichlet partial-sum convergence on `K₀`.
- `PaperLib.LSeries.tendstoUniformlyOn_boundedDirichlet_ordered_one_add_mul_I`: uniform ordered boundary convergence on `1 + I * K` for bounded holomorphic Dirichlet series.
- `PaperLib.LSeries.tendstoLocallyUniformlyOn_boundedDirichlet_ordered_one_add_mul_I`: locally uniform boundary convergence on `ℝ` for bounded holomorphic Dirichlet series.
- `PaperLib.LSeries.tendstoUniformlyOn_boundedDirichlet_ordered_one_add_mul_I_of_analyticAt`: pointwise boundary-analyticity formulation.

**Literature-linked results**

- *theorem, exact match* — Locally uniform and compactly uniform Newman Tauberian convergence theorems for parameterized Laplace-Dirichlet integrals and Dirichlet series on Re(s) = 1. (9 declarations; Newman 1980; Zagier 1997)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Newman 1980](https://doi.org/10.1080/00029890.1980.11995126), *Simple Analytic Proof of the Prime Number Theorem*; [Zagier 1997](https://doi.org/10.1080/00029890.1997.11990704), *Newman's Short Proof of the Prime Number Theorem*


