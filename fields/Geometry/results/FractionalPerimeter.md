# Fractional Perimeter

Area `PaperLib.Geometry.FractionalPerimeter` of DeepMind's PaperLib: 25 modules, 453 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallCurvature` | 8 | Fractional Mean Curvature of Euclidean Balls and Divergence at `s ≥ 1` |
| `BallCurvatureExt` | 5 | Non-Local Mean Curvature on Balls and Exterior Touching-Ball Formula |
| `Basic` | 40 | Fractional Perimeter and Nonlocal Almost Minimizers |
| `EllipticKernel` | 47 | Elliptic Non-Local Kernels, Non-Local Perimeters, and Mean Curvature |
| `ExtensionMonotonicity` | 4 | Caffarelli--Roquejoffre--Savin Extension Blow-Up Limit and Half-Space Lower Bound |
| `ExtensionTrace` | 5 | The Caffarelli--Roquejoffre--Savin Extension--Trace Energy Estimate |
| `FirstVariation` | 6 | First Variation of Fractional Perimeter and Nonlocal Euler–Lagrange Equation |
| `FirstVariationRegularized` | 17 | Regularized Kernel Divergence Identities and Deformation Families |
| `FractionalPoincare` | 9 | Radial Rearrangement, Fractional Poincaré Inequality, and Radial Riesz Integrals |
| `GraphBounds` | 11 | Symmetries and Kernel Bounds for Nonlocal Minimal Graphs |
| `GraphComparison` | 3 | A Priori `L^∞` Bounds and Comparison for Nonlocal Minimal Graphs |
| `GraphEulerLagrange` | 1 | Euler--Lagrange Equation for Locally Fractional Minimal Graphs |
| `GraphMeanCurvature` | 12 | Fractional Graph Mean Curvature and Strong Maximum Principle |
| `HalfSpace` | 18 | Fractional Minimality of Half-Spaces and Half-Planes |
| `HalfSpaceStationary` | 5 | Linear-Isometric Invariance of Fractional Stationarity and Stationarity of Half-Spaces |
| `Interpolation` | 32 | Whole-Space $W^{s,1}$ Gagliardo Interpolation and $L^1$-Continuity of Fractional Perimeter |
| `MeanCurvature` | 27 | Principal-Value Nonlocal Mean Curvature and Smooth-Domain Continuity |
| `QuasiMinimal` | 57 | Scale-Dependent Fractional Almost Minimality, Quasi-Minimality, and Bi-Lipschitz Distortion |
| `RegularBoundary` | 10 | Regular $C^{k,\gamma}$ Boundaries, Null Frontier Measure, and Riesz Mean Curvature |
| `RestrictedInterpolation` | 3 | Restricted $BV_{\mathrm{loc}}$--$W^{s,1}$ Interpolation on Balls |
| `Stability` | 25 | Lower Semicontinuity and Sequential Stability of Fractional Almost Minimizers |
| `Stationary` | 61 | Fractional Stationary Sets and the Caffarelli--Silvestre Half-Ball Energy |
| `StationaryDensity` | 5 | Half-Space Caffarelli--Silvestre Extension Energy and Stationary Surface Density |
| `VerticalKernel` | 12 | Vertical-Slice Fractional Kernel Primitives and Bump Functions |
| `Viscosity` | 30 | Non-Local Mean Curvature Viscosity Solutions |

### Fractional Mean Curvature of Euclidean Balls and Divergence at `s ≥ 1`

`PaperLib.Geometry.FractionalPerimeter.BallCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/BallCurvature.lean) · 8 public theorems · 2 definitions · 730 lines

Flags: 1 formalization caveat

This module proves explicit constancy, strict positivity, and `r ^ (-s)` scaling of the nonlocal `s`-mean curvature `fractionalMeanCurvature s` on open and closed Euclidean balls in `ℝⁿ` (`2 ≤ n`, `0 < s < 1`), together with divergence of the principal-value integral on the unit ball when `1 ≤ s` (`not_hasFractionalMeanCurvatureAt_unitBall_of_one_le`).

**Main declarations**

- `TauCeti.PDE.fractionalMeanCurvature_unitBall_pos`: strict positivity of `fractionalMeanCurvature s (ball 0 1) x` for `x ∈ sphere 0 1` (`2 ≤ n`, `0 < s < 1`).
- `TauCeti.PDE.unitBallFractionalMeanCurvature`, `TauCeti.PDE.unitBallFractionalMeanCurvature_pos`: canonical positive unit-ball nonlocal curvature constant `c_{n,s} > 0`.
- `TauCeti.PDE.fractionalMeanCurvature_ball_eq_const`, `TauCeti.PDE.fractionalMeanCurvature_ball_pos`, `TauCeti.PDE.fractionalMeanCurvature_closedBall_eq_const`, `TauCeti.PDE.fractionalMeanCurvature_closedBall_pos`: constancy, `r ^ (-s)` scaling, and strict positivity of `fractionalMeanCurvature` on Euclidean balls (`2 ≤ n`, `0 < s < 1`, `0 < r`).
- `TauCeti.PDE.not_hasFractionalMeanCurvatureAt_unitBall_of_one_le`: divergence of the truncated principal-value integral on the unit ball when `1 ≤ s`.

**Literature-linked results**

- *theorem, close match* — Constancy, strict positivity, radial scaling of fractional mean curvature on open and closed Euclidean balls, and principal-value divergence for s >= 1. (8 declarations; Figalli, Fusco, Maggi et al. 2014; Abatangelo & Valdinoci 2014; Caffarelli, Roquejoffre & Savin 2010)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Figalli, Fusco, Maggi et al. 2014](https://doi.org/10.1007/s00220-014-2244-1), *Isoperimetry and Stability Properties of Balls with Respect to Nonlocal Energies*; [Abatangelo & Valdinoci 2014](https://doi.org/10.1080/01630563.2014.901837), *A Notion of Nonlocal Curvature*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*


### Non-Local Mean Curvature on Balls and Exterior Touching-Ball Formula

`PaperLib.Geometry.FractionalPerimeter.BallCurvatureExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/BallCurvatureExt.lean) · 5 public theorems · 1 definitions · 1,109 lines

Flags: 1 formalization caveat

This module establishes the two-sided mean curvature comparison for symmetric uniformly elliptic kernels `K` (`IsEllipticFractionalKernel d s lam Lam K`, `d ≥ 1`, `0 < s < 1`) on Euclidean balls and the non-principal-value representation formula at boundary points touched from the exterior by an open ball:

1. **Unit-ball Riesz curvature**: `MeasureTheory.unitBallRieszMeanCurvature`, its strict positivity `MeasureTheory.unitBallRieszMeanCurvature_pos`, and rotational invariance `MeasureTheory.hasNonlocalMeanCurvature_unitBallRiesz`.
2. **General ball comparison**: `MeasureTheory.hasNonlocalMeanCurvature_ball_bounds` proves that for every ball `B = Metric.ball x₀ r` (`r > 0`) and `x ∈ frontier B`, `H_{K, B}(x)` exists as a finite real number bounded between `lam * r ^ (-s) * unitBallRieszMeanCurvature d s` and `Lam * r ^ (-s) * unitBallRieszMeanCurvature d s`.
3. **Exterior touching-ball formula**: `MeasureTheory.hasNonlocalMeanCurvature_of_exterior_ball` expressing `H_{K, E}(x)` as `-H_{K, B}(x) + 2 ∫_{(E ∪ B)ᶜ} K(x - y) dy` whenever `B = Metric.ball x₀ r ⊆ Eᶜ` touches `x ∈ frontier B`.

**Main declarations**

- `MeasureTheory.unitBallRieszMeanCurvature`, `MeasureTheory.unitBallRieszMeanCurvature_def`
- `MeasureTheory.unitBallRieszMeanCurvature_pos`, `MeasureTheory.hasNonlocalMeanCurvature_unitBallRiesz`
- `MeasureTheory.hasNonlocalMeanCurvature_ball_bounds`
- `MeasureTheory.hasNonlocalMeanCurvature_of_exterior_ball`

**Literature-linked results**

- *theorem, close match* — Two-sided nonlocal mean curvature bounds on balls for symmetric uniformly elliptic kernels and non-principal-value representation at exterior touching balls. (5 declarations; Figalli, Fusco, Maggi et al. 2014; Caffarelli, Roquejoffre & Savin 2010; Caffarelli & Valdinoci 2013)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*; [Figalli, Fusco, Maggi et al. 2014](https://doi.org/10.1007/s00220-014-2244-1), *Isoperimetry and Stability Properties of Balls with Respect to Nonlocal Energies*; [Abatangelo & Valdinoci 2014](https://doi.org/10.1080/01630563.2014.901837), *A Notion of Nonlocal Curvature*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Caffarelli & Valdinoci 2013](https://doi.org/10.1016/j.aim.2013.08.007), *Regularity properties of nonlocal minimal surfaces via limiting arguments*


### Fractional Perimeter and Nonlocal Almost Minimizers

`PaperLib.Geometry.FractionalPerimeter.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/Basic.lean) · 40 public theorems · 8 definitions · 1,374 lines

This module establishes the foundational measure-theoretic theory of the nonlocal interaction functional `MeasureTheory.nonlocalInteraction`, the localized fractional `s`-perimeter `MeasureTheory.fractionalPerimeter`, the Gagliardo ball energy `MeasureTheory.fractionalGagliardoBall`, and fractional `Λ`-almost minimizers, minimizers, supersolutions, and subsolutions on a finite-dimensional real inner product space `E`.

**Main declarations**

- `MeasureTheory.nonlocalInteraction`: the nonlocal `s`-interaction `L(A, B)` of two sets.
- `MeasureTheory.fractionalPerimeter`: the localized fractional `s`-perimeter `Per_s(E₀, Ω)`.
- `MeasureTheory.fractionalPerimeter_add_nonlocalInteraction_eq`: the exact additive difference identity `eq::PerF_PerE` in `ℝ≥0∞`, together with `MeasureTheory.toReal_fractionalPerimeter_sub_eq`.
- `MeasureTheory.fractionalGagliardoBall` and `MeasureTheory.fractionalGagliardoBall_indicator_sub_compl`: the localized Gagliardo energy `J_Ω` and its identity `J_Ω(χ_{E₀} - χ_{E₀ᶜ}) = 8 Per_s(E₀, Ω)`.
- `MeasureTheory.IsFractionalAlmostMinimalOn`, `MeasureTheory.IsFractionalLocallyAlmostMinimal`, `MeasureTheory.IsFractionalMinimizerOn`, `MeasureTheory.IsFractionalSupersol`, `MeasureTheory.IsFractionalSubsol`: almost minimality, local almost minimality, minimality, and the supersolution/subsolution properties.
- `MeasureTheory.isFractionalAlmostMinimalOn_iff_supersol_and_subsol`: equivalence of almost minimality with simultaneous supersolution and subsolution properties.

**Literature-linked results**

- *theorem, exact match* — Symmetry, additivity, scaling, translation invariance, Gagliardo indicator representation, and supersolution-subsoluton characterization of localized fractional s-perimeters. (40 declarations; Caffarelli, Roquejoffre & Savin 2010; Di Nezza, Palatucci & Valdinoci 2011; Caffarelli & Valdinoci 2010)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Ambrosio, De Philippis & Martinazzi 2010](https://doi.org/10.1007/s00229-010-0399-4), *Gamma-convergence of nonlocal perimeter functionals*; [Caffarelli & Valdinoci 2010](https://doi.org/10.1007/s00526-010-0359-6), *Uniform estimates and limiting arguments for nonlocal minimal surfaces*


### Elliptic Non-Local Kernels, Non-Local Perimeters, and Mean Curvature

`PaperLib.Geometry.FractionalPerimeter.EllipticKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/EllipticKernel.lean) · 47 public theorems · 10 definitions · 889 lines

Flags: 1 formalization caveat

This module develops the foundational measure-theoretic definitions and basic integrability estimates for non-local perimeters and principal-value non-local mean curvature operators associated with symmetric, uniformly elliptic singular kernels `K : ℝ^d → ℝ` (`d ≥ 1`, `0 < s < 1`):

1. **Signed characteristic and uniformly elliptic kernels**: `MeasureTheory.signedCharacteristic`, `MeasureTheory.IsEllipticFractionalKernel`, and specialization to the homogeneous Riesz kernel `PaperLib.MeasureTheory.rieszKernel ((d : ℝ) + s)`.
2. **Non-local `K`-perimeter and mixed-order perimeter**: `MeasureTheory.nonlocalPerimeterK`, `MeasureTheory.fullNonlocalPerimeterK`, `MeasureTheory.mixedOrderPerimeter`, and `MeasureTheory.fullMixedOrderPerimeter` unifying fractional `α`-perimeters (`0 < α < 1`) and De Giorgi's classical perimeter (`α = 1`).
3. **Principal-value non-local mean curvature**: `MeasureTheory.truncNonlocalMeanCurvature`, `MeasureTheory.HasNonlocalMeanCurvature`, and `MeasureTheory.nonlocalMeanCurvatureK`, together with complementation duality and truncated tail integrability.

**Main declarations**

- `MeasureTheory.signedCharacteristic`
- `MeasureTheory.IsEllipticFractionalKernel`, `MeasureTheory.isEllipticFractionalKernel_riesz`
- `MeasureTheory.nonlocalCrossSet`, `MeasureTheory.nonlocalPerimeterK`, `MeasureTheory.fullNonlocalPerimeterK`, `MeasureTheory.nonlocalPerimeterK_univ_eq`, `MeasureTheory.mixedOrderPerimeter`, `MeasureTheory.fullMixedOrderPerimeter`
- `MeasureTheory.truncNonlocalMeanCurvature`, `MeasureTheory.HasNonlocalMeanCurvature`, `MeasureTheory.nonlocalMeanCurvatureK`
- `MeasureTheory.integrableOn_norm_sub_rpow_compl_ball`, `MeasureTheory.integrableOn_signedCharacteristic_mul_kernel_compl_ball`

**Literature-linked results**

- *theorem, close match* — Riesz specialization, complementation symmetries, scaling laws, ball finiteness, and exterior integrability for uniformly elliptic nonlocal perimeter and curvature operators. (47 declarations; Cozzi 2017; Caffarelli, Roquejoffre & Savin 2010; Di Nezza, Palatucci & Valdinoci 2011)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*; [Cozzi 2017](https://doi.org/10.1016/j.jfa.2017.02.016), *Regularity results and Harnack inequalities for minimizers and solutions of nonlocal problems: A unified approach via fractional De Giorgi classes*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Abatangelo & Valdinoci 2014](https://doi.org/10.1080/01630563.2014.901837), *A Notion of Nonlocal Curvature*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*


### Caffarelli--Roquejoffre--Savin Extension Blow-Up Limit and Half-Space Lower Bound

`PaperLib.Geometry.FractionalPerimeter.ExtensionMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/ExtensionMonotonicity.lean) · 4 public theorems · 2 definitions · 1,339 lines

This module proves the Caffarelli--Roquejoffre--Savin blow-up limit for the half-ball extension energy `Φ_{E, x}(R)`, the unconditional half-space energy lower bound under local monotonicity, and the half-space base-case and empty-set sharpness theorems under standard Lean axioms.

**Main declarations**

- `PaperLib.Geometry.FractionalPerimeter.caffarelli_roquejoffre_savin_blowup_phi_limit`
- `PaperLib.Geometry.FractionalPerimeter.csPhi_halfSpace_le_of_monotoneOn`
- `PaperLib.Geometry.FractionalPerimeter.monotoneOn_and_tendsto_csPhi_halfSpace`
- `PaperLib.Geometry.FractionalPerimeter.not_tendsto_csPhi_empty_halfSpace_of_pos`

**Literature-linked results**

- *theorem, close match* — Caffarelli-Roquejoffre-Savin reduced-boundary blow-up limit for the half-ball extension energy, unconditional half-space energy lower bound under monotonicity, half-space base case, and empty-set sharpness. (4 declarations; Caffarelli, Roquejoffre & Savin 2010; Caffarelli & Silvestre 2007; Caffarelli & Valdinoci 2010)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Caffarelli & Valdinoci 2010](https://doi.org/10.1007/s00526-010-0359-6), *Uniform estimates and limiting arguments for nonlocal minimal surfaces*


### The Caffarelli--Roquejoffre--Savin Extension--Trace Energy Estimate

`PaperLib.Geometry.FractionalPerimeter.ExtensionTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/ExtensionTrace.lean) · 5 public theorems · 3 definitions · 1,129 lines

This module proves the Caffarelli--Roquejoffre--Savin extension--trace energy estimate (Caffarelli--Roquejoffre--Savin 2010, *Comm. Pure Appl. Math.* 63(9), Proposition 7.1(a)) under standard Lean axioms, together with its general Gagliardo boundary-energy form for functions in the weighted tail space `L_{s/2}(E)` and the shifted-ball hypothesis-sharpness counterexample:

1. **General Gagliardo extension--trace bound (`MeasureTheory.csExtensionEnergyBall_le_setLIntegral_gagliardo`)**: in any finite-dimensional real inner product space `E` of dimension `n ≥ 1`, there exists a dimensional constant `C > 0` (independent of `s ∈ (0, 1)`) such that for every `g ∈ L_{s/2}(E)`, `x ∈ E`, and `R > 0`, `Φ_s(g; x, R) ≤ C R^{s - n} ∫_{z ∈ B_R(x)} ∫_{y ∈ E} |g(y) - g(z)|² ‖z - y‖^{-(n + s)} dy dz`.
2. **Sharp `s`-uniform set extension--trace bound (`MeasureTheory.csPhi_le_fractionalPerimeter_ball`)**: specializing `g` to the signed indicator `χ̃_{E₀}` of any Lebesgue null-measurable set `E₀ ⊆ E` gives `Φ_{E₀, x}(R) ≤ C R^{s - n} Per_s(E₀, B_R(x))` with `C > 0` independent of `s ∈ (0, 1)`.
3. **Caffarelli--Roquejoffre--Savin Proposition 7.1(a) (`MeasureTheory.caffarelli_roquejoffre_savin_extension_trace` and `MeasureTheory.caffarelli_roquejoffre_savin_extension_trace_innerProductSpace`)**: deduces `Φ_{E₀, x}(R) ≤ C s⁻¹ R^{s - n} Per_s(E₀, B_{2R}(x))` on `EuclideanSpace ℝ (Fin n)` and on any finite-dimensional real inner product space `E` (`1 ≤ Module.finrank ℝ E`).
4. **Sharpness of centering `B_{2R}(x)` at `x` (`MeasureTheory.tendsto_fractionalPerimeter_shifted_ball_ball_zero`)**: as `‖v‖ → ∞`, `Per_s(B_1(v), B_2(0)) → 0` while `Φ_{B_1(v), x₀ + v}(1) = Φ_{B_1(0), x₀}(1)`.

**Main declarations**

- `MeasureTheory.csExtensionEnergyBall_le_setLIntegral_gagliardo`
- `MeasureTheory.csPhi_le_fractionalPerimeter_ball`
- `MeasureTheory.caffarelli_roquejoffre_savin_extension_trace`
- `MeasureTheory.caffarelli_roquejoffre_savin_extension_trace_innerProductSpace`
- `MeasureTheory.tendsto_fractionalPerimeter_shifted_ball_ball_zero`

**Literature-linked results**

- *theorem, exact match* — Caffarelli-Roquejoffre-Savin extension-trace energy estimate bounding the half-ball Caffarelli-Silvestre energy by localized fractional perimeter and weighted Gagliardo seminorms. (5 declarations; Caffarelli, Roquejoffre & Savin 2010; Caffarelli & Silvestre 2007; Di Nezza, Palatucci & Valdinoci 2011)

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*


### First Variation of Fractional Perimeter and Nonlocal Euler–Lagrange Equation

`PaperLib.Geometry.FractionalPerimeter.FirstVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/FirstVariation.lean) · 6 public theorems · 1 definitions · 987 lines

This module proves (under standard Lean axioms) the first variation of the global fractional `s`-perimeter `nonlocalInteraction s Ω Ωᶜ` along smooth ambient deformations, the fractional dilation identity, and the nonlocal Euler–Lagrange equation `H_s^Ω = 0` for fractional perimeter-stationary smooth domains in `TauCeti.PDE`.

**Main declarations**

- `TauCeti.PDE.hasDerivAt_nonlocalInteraction_compl_toReal_deformation`: first variation of `t ↦ (nonlocalInteraction s ((fun x ↦ x + t • X x) '' Ω) ((fun x ↦ x + t • X x) '' Ω)ᶜ).toReal` along `Φ_t(x) = x + t • X x` (`X ∈ C¹(ℝⁿ, ℝⁿ)`) on a compact smooth-boundary domain `Ω ⊆ ℝⁿ` (`2 ≤ n`, `0 < s < 1`), yielding `∫ x, fractionalMeanCurvature s Ω x * ⟪X x, boundaryOutwardUnitNormal Ω x⟫_ℝ ∂surfaceMeasure Ω`.
- `TauCeti.PDE.integral_fractionalMeanCurvature_mul_inner_self`: fractional dilation identity `∫ x, fractionalMeanCurvature s Ω x * ⟪x, boundaryOutwardUnitNormal Ω x⟫_ℝ ∂surfaceMeasure Ω =` `((n : ℝ) - s) * (nonlocalInteraction s Ω Ωᶜ).toReal`.
- `TauCeti.PDE.IsFractionalStationaryDomain`, `TauCeti.PDE.isFractionalStationaryDomain_iff_fractionalMeanCurvature_eq_zero`, `TauCeti.PDE.not_isFractionalStationaryDomain_closedBall`, `TauCeti.PDE.isFractionalStationaryDomain_empty`: critical-point predicate for compact smooth-boundary domains with vanishing first variation along all `X ∈ C^∞(ℝⁿ, ℝⁿ)`, the Euler–Lagrange characterization `fractionalMeanCurvature s Ω = 0` on `frontier Ω`, and empty / closed-ball stationarity witnesses.

**Literature-linked results**

- *theorem, exact match* — First variation of global fractional s-perimeter along smooth deformations, fractional dilation identity, and vanishing nonlocal mean curvature characterization. (6 declarations; Figalli, Fusco, Maggi et al. 2014; Caffarelli, Roquejoffre & Savin 2010; Abatangelo & Valdinoci 2014)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Figalli, Fusco, Maggi et al. 2014](https://doi.org/10.1007/s00220-014-2244-1), *Isoperimetry and Stability Properties of Balls with Respect to Nonlocal Energies*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Abatangelo & Valdinoci 2014](https://doi.org/10.1080/01630563.2014.901837), *A Notion of Nonlocal Curvature*


### Regularized Kernel Divergence Identities and Deformation Families

`PaperLib.Geometry.FractionalPerimeter.FirstVariationRegularized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/FirstVariationRegularized.lean) · 17 public theorems · 1 definitions · 944 lines

This module provides internal `C¹` diffeomorphism cutoff families, regularized-kernel divergence identities, and global finiteness `TauCeti.PDE.fractionalPerimeterGlobal_lt_top` supporting the first variation of the fractional `s`-perimeter.

**Main declarations**

- `TauCeti.PDE.fractionalPerimeterGlobal_lt_top`: finiteness of `nonlocalInteraction s Ω Ωᶜ` on any compact smooth-boundary domain `Ω ⊆ ℝⁿ` (`2 ≤ n`, `0 < s < 1`).
- `TauCeti.PDE.exists_cutoff_c1_diffeomorph_family`: ambient `C¹` compactly supported cutoff of a vector field `X ∈ C¹(ℝⁿ, ℝⁿ)` producing bi-Lipschitz orientation-preserving `C¹` diffeomorphisms.
- `TauCeti.PDE.integral_regularized_divergence_split`: Gauss–Green divergence splitting for the regularized kernel `(‖x - y‖² + ε²) ^ (-(n + s) / 2)`.

**Literature-linked results**

- *theorem, close match* — Compactly supported C1 diffeomorphism cutoff families, regularized-kernel divergence identities, and global fractional s-perimeter finiteness on compact smooth domains. (17 declarations; Figalli, Fusco, Maggi et al. 2014; Abatangelo & Valdinoci 2014; Di Nezza, Palatucci & Valdinoci 2011)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Figalli, Fusco, Maggi et al. 2014](https://doi.org/10.1007/s00220-014-2244-1), *Isoperimetry and Stability Properties of Balls with Respect to Nonlocal Energies*; [Abatangelo & Valdinoci 2014](https://doi.org/10.1080/01630563.2014.901837), *A Notion of Nonlocal Curvature*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*


### Radial Rearrangement, Fractional Poincaré Inequality, and Radial Riesz Integrals

`PaperLib.Geometry.FractionalPerimeter.FractionalPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/FractionalPoincare.lean) · 9 public theorems · 0 definitions · 646 lines

This module establishes reusable measure-theoretic and integral estimates for fractional perimeters and Riesz kernels on `EuclideanSpace ℝ (Fin d)`:

1. **Radial rearrangement**: comparing the Riesz kernel integral `∫_{Ω \ E} ‖x - y‖ ^ (-(d + s)) dy` against the concentric ball replacement `∫_{Ω \ B_ρ(x)} ‖x - y‖ ^ (-(d + s)) dy` when `|Ω ∩ B_ρ(x)| = |Ω ∩ E|`, for both Lebesgue lower integrals (`MeasureTheory.setLIntegral_norm_sub_rpow_le_of_measure_inter_ball_eq` and `MeasureTheory.setLIntegral_norm_sub_rpow_le_of_isOpen_measure_inter_ball_eq`) and Bochner integrals (`MeasureTheory.setIntegral_norm_sub_rpow_le_of_measure_inter_ball_eq`).
2. **Indicator oscillation and fractional Poincaré inequality in a ball**: exact identity `MeasureTheory.setLIntegral_indicator_sub_average_eq` for `∫_{B_r(c)} |χ_E - (χ_E)_{B_r(c)}|`, the lower bound `MeasureTheory.min_measure_inter_measure_sdiff_le_setLIntegral_indicator_sub_average`, and the localized fractional Poincaré inequality `MeasureTheory.setLIntegral_indicator_sub_average_le_fractionalPerimeter`.
3. **Exact radial annulus and exterior-ball Riesz integrals**: `MeasureTheory.integrableOn_norm_sub_rpow_annulus`, `MeasureTheory.setIntegral_norm_sub_rpow_annulus`, and `MeasureTheory.setIntegral_norm_sub_rpow_compl_ball`.

**Main declarations**

- `MeasureTheory.setLIntegral_norm_sub_rpow_le_of_measure_inter_ball_eq`
- `MeasureTheory.setLIntegral_norm_sub_rpow_le_of_isOpen_measure_inter_ball_eq`
- `MeasureTheory.setIntegral_norm_sub_rpow_le_of_measure_inter_ball_eq`
- `MeasureTheory.setLIntegral_indicator_sub_average_eq`
- `MeasureTheory.min_measure_inter_measure_sdiff_le_setLIntegral_indicator_sub_average`
- `MeasureTheory.setLIntegral_indicator_sub_average_le_fractionalPerimeter`
- `MeasureTheory.integrableOn_norm_sub_rpow_annulus`
- `MeasureTheory.setIntegral_norm_sub_rpow_annulus`
- `MeasureTheory.setIntegral_norm_sub_rpow_compl_ball`

**Literature-linked results**

- *theorem, close match* — Radial ball-replacement rearrangement inequalities for Riesz kernels, fractional Poincaré inequalities for set indicators, and explicit annulus/exterior Riesz integrals. (9 declarations; Di Nezza, Palatucci & Valdinoci 2011; Figalli, Fusco, Maggi et al. 2014; Caffarelli, Roquejoffre & Savin 2010)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Figalli, Fusco, Maggi et al. 2014](https://doi.org/10.1007/s00220-014-2244-1), *Isoperimetry and Stability Properties of Balls with Respect to Nonlocal Energies*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*


### Symmetries and Kernel Bounds for Nonlocal Minimal Graphs

`PaperLib.Geometry.FractionalPerimeter.GraphBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/GraphBounds.lean) · 11 public theorems · 0 definitions · 1,165 lines

This module establishes invariance of `MeasureTheory.IsFractionalLocallyAlmostMinimal` under translations, positive dilations, complements, and almost-everywhere equality; reflection and rescaling symmetries for two-dimensional subgraphs `{x : WithLp 2 (ℝ × ℝ) | x.2 < u x.1}`; and horizontal and vertical nonlocal kernel interaction bounds on two-dimensional vertical strips, providing the analytic ingredients for De Giorgi level-set truncation and comparison in `PaperLib.Geometry.FractionalPerimeter.GraphComparison`.

**Main declarations**

- `MeasureTheory.IsFractionalLocallyAlmostMinimal.preimage_addRight`, `MeasureTheory.IsFractionalLocallyAlmostMinimal.smul`, `MeasureTheory.IsFractionalLocallyAlmostMinimal.compl`, `MeasureTheory.IsFractionalLocallyAlmostMinimal.congr_ae`: symmetry and invariance of local fractional almost minimality.
- `MeasureTheory.volume_graph_eq_zero`, `MeasureTheory.isFractionalLocallyAlmostMinimal_subgraph_neg`, `MeasureTheory.isFractionalLocallyAlmostMinimal_subgraph_rescale`: nullity of measurable graphs and reflection/rescaling of locally almost minimal subgraphs in `WithLp 2 (ℝ × ℝ)`.
- `MeasureTheory.nonlocalInteraction_withLp_eq`, `MeasureTheory.nonlocalInteraction_box_far_le`, `MeasureTheory.nonlocalInteraction_strip_slab_le`, `MeasureTheory.nonlocalInteraction_top_slice_le`: two-dimensional coordinate integral formula and far-field, strip-to-slab, and top-slice nonlocal interaction estimates on vertical strips.

**Literature-linked results**

- *theorem, close match* — Translation, dilation, complement, reflection, and rescaling symmetries of locally s-minimal subgraphs together with strip and slab nonlocal interaction bounds. (11 declarations; Dipierro, Savin & Valdinoci 2016; Lombardini 2018; Caffarelli, Roquejoffre & Savin 2010)

**Sources**: [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1007/s00526-016-1020-9), *Graph properties for nonlocal minimal surfaces*; [Lombardini 2018](https://doi.org/10.4171/ifb/402), *Approximation of sets of finite fractional perimeter by smooth sets and comparison of local and global s-minimal surfaces*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*


### A Priori `L^∞` Bounds and Comparison for Nonlocal Minimal Graphs

`PaperLib.Geometry.FractionalPerimeter.GraphComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/GraphComparison.lean) · 3 public theorems · 3 definitions · 1,315 lines

This module derives a priori uniform upper and lower `L^∞` bounds on `(a, b)` for two-dimensional locally `s`-minimal continuous graphs via De Giorgi level-set truncation, together with the subgraph comparison principle `u₁ ≤ u₂` under dominated exterior data `w₁ ≤ w₂`.

**Main declarations**

- `MeasureTheory.bddAbove_image_Ioo_of_isFractionalLocallyAlmostMinimal`: uniform upper bound on `u '' Ioo a b` via two-step De Giorgi level-set truncation.
- `MeasureTheory.bddBelow_image_Ioo_of_isFractionalLocallyAlmostMinimal`: uniform lower bound on `u '' Ioo a b` by vertical reflection symmetry.
- `MeasureTheory.le_of_isFractionalLocallyAlmostMinimal_subgraph`: global comparison principle for locally `0`-almost minimal continuous graphs on `(a, b) × ℝ`.

**Literature-linked results**

- *theorem, exact match* — Uniform a priori L-infinity bounds via De Giorgi level-set truncation and subgraph comparison principle for continuous locally s-minimal graphs. (3 declarations; Dipierro, Savin & Valdinoci 2016; Cozzi 2017; Caffarelli, Roquejoffre & Savin 2010)

**Sources**: [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1007/s00526-016-1020-9), *Graph properties for nonlocal minimal surfaces*; [Cozzi 2017](https://doi.org/10.1016/j.jfa.2017.02.016), *Regularity results and Harnack inequalities for minimizers and solutions of nonlocal problems: A unified approach via fractional De Giorgi classes*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*


### Euler--Lagrange Equation for Locally Fractional Minimal Graphs

`PaperLib.Geometry.FractionalPerimeter.GraphEulerLagrange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/GraphEulerLagrange.lean) · 1 public theorems · 1 definitions · 1,469 lines

This module derives the nonlocal Euler--Lagrange equation `fractionalGraphMeanCurvature s u x = 0` on `(c₁, c₂)` for two-dimensional locally `0`-almost minimal graphs (`0 < s < 1`) that are `C^{1,η}` on `[c₁, c₂]` with `s < η ≤ 1`.

**Main declarations**

- `MeasureTheory.fractionalGraphMeanCurvature_eq_zero_of_isFractionalLocallyAlmostMinimal`: first-variation Euler--Lagrange equation `fractionalGraphMeanCurvature s u x = 0` on `(c₁, c₂)` for locally `0`-almost minimal graphs.

**Literature-linked results**

- *theorem, exact match* — Pointwise vanishing of the nonlocal graph mean curvature operator for C^{1,eta} locally s-minimal graphs with eta > s. (1 declaration; Dipierro, Savin & Valdinoci 2016; Dipierro, Savin & Valdinoci 2016; Barrios, Figalli & Valdinoci 2014)

**Sources**: [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1007/s00526-016-1020-9), *Graph properties for nonlocal minimal surfaces*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1016/j.jfa.2016.11.016), *Boundary behavior of nonlocal minimal surfaces*; [Barrios, Figalli & Valdinoci 2014](https://doi.org/10.2422/2036-2145.201202_007), *Bootstrap regularity for integro-differential operators and its application to nonlocal minimal surfaces*


### Fractional Graph Mean Curvature and Strong Maximum Principle

`PaperLib.Geometry.FractionalPerimeter.GraphMeanCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/GraphMeanCurvature.lean) · 12 public theorems · 2 definitions · 779 lines

Flags: 1 formalization caveat

This module defines the fractional graph slope function `fractionalGraphSlope s p = ∫ t in 0..p, (1 + t ^ 2) ^ (-(2 + s) / 2)` and the folded principal-value nonlocal graph mean curvature operator `fractionalGraphMeanCurvature s u x`, proves continuity of `fractionalGraphMeanCurvature s u` on `C^{1,η}` regions with `η > s`, and establishes the strong maximum principle `fractionalGraphMeanCurvature s u₂ a < fractionalGraphMeanCurvature s u₁ a` when `u₁ ≤ u₂` touch at `a` with `u₁ < u₂` on a nonempty open interval.

**Main declarations**

- `MeasureTheory.fractionalGraphSlope` and `MeasureTheory.fractionalGraphMeanCurvature`: the fractional graph slope function and folded nonlocal graph mean curvature operator.
- `MeasureTheory.fractionalGraphSlope_zero`, `MeasureTheory.fractionalGraphSlope_neg`, `MeasureTheory.hasDerivAt_fractionalGraphSlope`, `MeasureTheory.strictMono_fractionalGraphSlope`, `MeasureTheory.abs_fractionalGraphSlope_sub_le`, `MeasureTheory.abs_fractionalGraphSlope_le`: analytic and monotonicity properties of `fractionalGraphSlope`.
- `MeasureTheory.integrableOn_fractionalGraphMeanCurvature_integrand` and `MeasureTheory.fractionalGraphMeanCurvature_continuousOn`: integrability and continuity of nonlocal graph mean curvature on `C^{1,η}` intervals (`s < η ≤ 1`).
- `MeasureTheory.fractionalGraphMeanCurvature_lt_of_le_of_lt`: strong maximum principle at an interior or boundary touching point.

**Literature-linked results**

- *theorem, exact match* — Monotonicity and Lipschitz bounds for the fractional graph slope, continuity of nonlocal graph mean curvature on C^{1,eta} graphs, and strong maximum principle at touching points. (12 declarations; Dipierro, Savin & Valdinoci 2016; Dipierro, Savin & Valdinoci 2016; Barrios, Figalli & Valdinoci 2014)

**Sources**: [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1007/s00526-016-1020-9), *Graph properties for nonlocal minimal surfaces*; [Abatangelo & Valdinoci 2014](https://doi.org/10.1080/01630563.2014.901837), *A Notion of Nonlocal Curvature*; [Barrios, Figalli & Valdinoci 2014](https://doi.org/10.2422/2036-2145.201202_007), *Bootstrap regularity for integro-differential operators and its application to nonlocal minimal surfaces*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1016/j.jfa.2016.11.016), *Boundary behavior of nonlocal minimal surfaces*


### Fractional Minimality of Half-Spaces and Half-Planes

`PaperLib.Geometry.FractionalPerimeter.HalfSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/HalfSpace.lean) · 18 public theorems · 3 definitions · 975 lines

This module proves that every open half-space `{x : E | ⟪x, ν⟫_ℝ < 0}` (and `{x : E | 0 < ⟪x, ν⟫_ℝ}`, as well as shifted half-spaces `{x : E | ⟪x, ν⟫_ℝ < c}`) in a finite-dimensional real inner product space `E` has finite fractional `s`-perimeter on bounded domains for `0 < s < 1`, satisfies the `0`-supersolution and `0`-subsolution properties on every bounded domain, is a fractional `s`-minimizer on every bounded null-measurable domain `K`, and is locally `s`-minimal on every domain `Ω` (in particular, `MeasureTheory.IsLocallyFractionalMinimizer`).

**Main declarations**

- `MeasureTheory.IsLocallyFractionalMinimizer`: predicate for sets that are `0`-almost minimal on every bounded open subset of `E`.
- `MeasureTheory.fractionalPerimeter_halfSpace_lt_top`: finiteness of `Per_s(H, K)` for any half-space `H` and bounded domain `K` when `0 < s < 1`.
- `MeasureTheory.isFractionalSupersol_halfSpace` and `MeasureTheory.isFractionalSubsol_halfSpace`: `0`-supersolution and `0`-subsolution properties of half-spaces on bounded domains.
- `MeasureTheory.isFractionalMinimizerOn_halfSpace`: `s`-minimality of half-spaces on bounded null-measurable domains `K`.
- `MeasureTheory.isLocallyFractionalMinimizer_halfSpace` and `MeasureTheory.isFractionalLocallyAlmostMinimal_halfSpace`: local `s`-minimality of half-spaces on `Set.univ` and on arbitrary domains `Ω`.
- `MeasureTheory.isFractionalLocallyAlmostMinimal_halfPlane_strip` and `MeasureTheory.fractionalPerimeter_halfPlane_strip_eq_top`: local `s`-minimality and perimeter divergence of horizontal half-planes on infinite 2D vertical strips `(a, b) × ℝ`.

**Literature-linked results**

- *theorem, exact match* — Finite bounded-domain fractional s-perimeter and global/local s-minimality of open half-spaces and two-dimensional half-planes. (18 declarations; Caffarelli, Roquejoffre & Savin 2010; Lombardini 2018; Caffarelli & Valdinoci 2010)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Lombardini 2018](https://doi.org/10.4171/ifb/402), *Approximation of sets of finite fractional perimeter by smooth sets and comparison of local and global s-minimal surfaces*; [Caffarelli & Valdinoci 2010](https://doi.org/10.1007/s00526-010-0359-6), *Uniform estimates and limiting arguments for nonlocal minimal surfaces*


### Linear-Isometric Invariance of Fractional Stationarity and Stationarity of Half-Spaces

`PaperLib.Geometry.FractionalPerimeter.HalfSpaceStationary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/HalfSpaceStationary.lean) · 5 public theorems · 5 definitions · 822 lines

This module proves under standard Lean axioms that local and global fractional `s`-stationarity (`MeasureTheory.IsFractionalStationaryOn` and `MeasureTheory.IsFractionalStationary`) are invariant under cross-space linear isometry equivalences `L : E ≃ₗᵢ[ℝ] F`, and that every open half-space `{x : E | 0 < ⟪x, ν⟫_ℝ}`, `{x : E | c < ⟪x, ν⟫_ℝ}`, and `{x : E | ⟪x, ν⟫_ℝ < c}` (`0 < s < 1`, `‖ν‖ = 1`) in a finite-dimensional real inner product space `E` is globally `s`-stationary.

**Public declarations** (extracted from source; the module docstring lists none)

`IsFractionalStationaryOn.preimage_linearIsometryEquiv`, `IsFractionalStationary.preimage_linearIsometryEquiv`, `isFractionalStationary_halfSpace_gt`, `isFractionalStationary_halfSpace_gt_const`, `isFractionalStationary_halfSpace_lt`

**Literature-linked results**

- *theorem, close match* — Cross-space linear-isometry invariance of local and global fractional s-stationarity and global s-stationarity of open half-spaces. (5 declarations; Caffarelli, Roquejoffre & Savin 2010; Figalli, Fusco, Maggi et al. 2014)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Figalli, Fusco, Maggi et al. 2014](https://doi.org/10.1007/s00220-014-2244-1), *Isoperimetry and Stability Properties of Balls with Respect to Nonlocal Energies*


### Whole-Space $W^{s,1}$ Gagliardo Interpolation and $L^1$-Continuity of Fractional Perimeter

`PaperLib.Geometry.FractionalPerimeter.Interpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/Interpolation.lean) · 32 public theorems · 2 definitions · 1,332 lines

Flags: 1 formalization caveat

This module bridges the canonical fractional Sobolev energy `TauCeti.gagliardoEnergy 1 s Set.univ`, seminorm `TauCeti.gagliardoSeminorm 1 s Set.univ`, and membership predicate `TauCeti.MemWsp 1 s Set.univ` with the nonlocal interaction functional `MeasureTheory.nonlocalInteraction` on a finite-dimensional real inner product space `E`, proves the Brasco--Lindgren--Parini $BV$--$W^{s,1}$ interpolation inequality bounding `TauCeti.gagliardoEnergy 1 s Set.univ u` and `TauCeti.gagliardoSeminorm 1 s Set.univ u` in terms of the $L^1$ norm and the distributional total variation `TauCeti.totalVariationOn volume ⊤ u`, deduces the continuous embedding $L^1(E) \cap BV(E) \hookrightarrow W^{s,1}(E)$, specializes this interpolation to characteristic functions to obtain fractional-classical perimeter interpolation and $L^1$-continuity of the fractional perimeter under uniform classical perimeter bounds, and records benchmark positivity and $s \le 0$ divergence sharpness witnesses on Euclidean balls.

**Main declarations**

- `MeasureTheory.gagliardoEnergy_one_univ_eq`, `MeasureTheory.abs_toReal_gagliardoEnergy_one_univ_sub_le`, and `MeasureTheory.gagliardoEnergy_one_univ_indicator_one`: canonical bridge identities expressing `TauCeti.gagliardoEnergy 1 s Set.univ u` as the double Lebesgue integral `∫⁻ x, ∫⁻ y, ‖u x - u y‖ₑ * (ENNReal.ofReal ‖x - y‖)⁻¹ ^ (dim E + s)`, establishing the reverse triangle inequality on `ℝ`, and relating indicator energy to `MeasureTheory.nonlocalInteraction s A Aᶜ`.
- `MeasureTheory.w1sGagliardo`, `MeasureTheory.w1sGagliardo_def`, `MeasureTheory.w1sGagliardo_zero`, `MeasureTheory.w1sGagliardo_const`, `MeasureTheory.w1sGagliardo_neg`, `MeasureTheory.w1sGagliardo_congr_ae`, `MeasureTheory.w1sGagliardo_smul_right`, `MeasureTheory.w1sGagliardo_add_le`, `MeasureTheory.w1sGagliardo_sub_le`, `MeasureTheory.abs_toReal_w1sGagliardo_sub_le`, and `MeasureTheory.w1sGagliardo_indicator_one`: compatibility alias and forwarding shims unifying `MeasureTheory.w1sGagliardo` onto `TauCeti.gagliardoEnergy 1 s Set.univ`.
- `MeasureTheory.bvGagliardoConst`, `MeasureTheory.bvGagliardoConst_pos`, and `MeasureTheory.bvGagliardoConst_eq_finrank_mul_volume_ball`: the sharp dimensional interpolation constant and its unit-ball volume formula via `InnerProductSpace.volume_ball`.
- `MeasureTheory.gagliardoEnergy_one_univ_le_l1_rpow_mul_totalVariation_rpow`, `MeasureTheory.exists_gagliardoEnergy_one_univ_le_l1_rpow_mul_totalVariation_rpow`, `MeasureTheory.toReal_gagliardoEnergy_one_univ_le_of_integrable`, `MeasureTheory.memWsp_one_univ_of_integrable_of_totalVariation_lt_top`, and `MeasureTheory.gagliardoSeminorm_one_univ_le_of_integrable` (with forwarding shims `MeasureTheory.w1sGagliardo_le_l1_rpow_mul_totalVariation_rpow`, `MeasureTheory.exists_w1sGagliardo_le_l1_rpow_mul_totalVariation_rpow`, and `MeasureTheory.toReal_w1sGagliardo_le_of_integrable`): explicit and existential $BV$--$W^{s,1}$ interpolation inequalities and the $L^1 \cap BV \hookrightarrow W^{s,1}$ embedding.
- `MeasureTheory.nonlocalInteraction_compl_le_volume_rpow_mul_perimeter_rpow`, `MeasureTheory.exists_nonlocalInteraction_compl_le_volume_rpow_mul_perimeter_rpow`, and `MeasureTheory.toReal_nonlocalInteraction_compl_le_volume_rpow_mul_perimeter_rpow`: fractional-classical perimeter interpolation for sets of finite volume.
- `MeasureTheory.nonlocalInteraction_compl_lt_top_of_perimeter_lt_top`: finiteness of the global fractional perimeter `nonlocalInteraction s A Aᶜ` from finite classical perimeter in dimensions `2 ≤ Module.finrank ℝ E`, without assuming `volume A < ⊤`.
- `MeasureTheory.tendsto_toReal_nonlocalInteraction_compl_of_tendsto_l1_of_volume_lt_top` and `MeasureTheory.tendsto_toReal_nonlocalInteraction_compl_of_tendsto_l1`: $L^1$-continuity of the global fractional perimeter under a uniform classical perimeter bound.
- `MeasureTheory.toReal_nonlocalInteraction_ball_compl_pos` and `MeasureTheory.nonlocalInteraction_unitBall_compl_eq_top_of_nonpos`: benchmark strict positivity and finiteness on balls for `0 < s < 1`, and divergence to `⊤` on the unit ball for `s ≤ 0`.

**Literature-linked results**

- *theorem, close match* — Whole-space BV-W^{s,1} Gagliardo interpolation inequalities, perimeter-volume bounds for global fractional perimeter, and L1 continuity under finite classical perimeter. (32 declarations; Di Nezza, Palatucci & Valdinoci 2011; Ambrosio, De Philippis & Martinazzi 2010; Lombardini 2018; Lombardini 2018)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Ambrosio, De Philippis & Martinazzi 2010](https://doi.org/10.1007/s00229-010-0399-4), *Gamma-convergence of nonlocal perimeter functionals*; [Lombardini 2018](https://doi.org/10.4171/ifb/402), *Approximation of sets of finite fractional perimeter by smooth sets and comparison of local and global s-minimal surfaces*; [Lombardini 2018](https://doi.org/10.1515/ans-2018-2016), *Fractional Perimeters from a Fractal Perspective*


### Principal-Value Nonlocal Mean Curvature and Smooth-Domain Continuity

`PaperLib.Geometry.FractionalPerimeter.MeanCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/MeanCurvature.lean) · 27 public theorems · 5 definitions · 1,451 lines

Flags: 1 formalization caveat

This module develops (under standard Lean axioms) the signed principal-value nonlocal `s`-mean curvature, its symmetries, and its uniform boundary convergence, continuity, and `surfaceMeasure` integrability on smooth bounded Euclidean domains in `TauCeti.PDE`.

**Main declarations**

- `TauCeti.PDE.fractionalMeanCurvatureTrunc`, `TauCeti.PDE.HasFractionalMeanCurvatureAt`, `TauCeti.PDE.fractionalMeanCurvature`: truncated and principal-value nonlocal `s`-mean curvature with rigid-motion invariance, radial sphere constancy, complement negation, and dilation scaling.
- `TauCeti.PDE.hasFractionalMeanCurvatureAt_halfSpace_zero`, `TauCeti.PDE.fractionalMeanCurvature_halfSpace`: vanishing of nonlocal mean curvature on boundary hyperplanes of Euclidean half-spaces.
- `TauCeti.PDE.hasFractionalMeanCurvatureAt_of_isSmoothBoundedDomain`, `TauCeti.PDE.tendstoUniformlyOn_fractionalMeanCurvatureTrunc`, `TauCeti.PDE.tendstoUniformlyOn_integral_regularizedKernel_fractionalMeanCurvature`, `TauCeti.PDE.continuousOn_fractionalMeanCurvature`, `TauCeti.PDE.integrable_fractionalMeanCurvature`: principal-value existence, uniform boundary convergence (for both hard ball truncations and smooth regularized kernels), continuity along `frontier Ω`, and `surfaceMeasure` integrability on smooth bounded domains (`2 ≤ n`, `0 < s < 1`).

**Literature-linked results**

- *theorem, exact match* — Rigid-motion invariance, complement negation, dilation scaling, half-space vanishing, and uniform convergence and continuity of fractional s-mean curvature on smooth bounded domains. (27 declarations; Caffarelli, Roquejoffre & Savin 2010; Abatangelo & Valdinoci 2014; Figalli, Fusco, Maggi et al. 2014)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Abatangelo & Valdinoci 2014](https://doi.org/10.1080/01630563.2014.901837), *A Notion of Nonlocal Curvature*; [Figalli, Fusco, Maggi et al. 2014](https://doi.org/10.1007/s00220-014-2244-1), *Isoperimetry and Stability Properties of Balls with Respect to Nonlocal Energies*


### Scale-Dependent Fractional Almost Minimality, Quasi-Minimality, and Bi-Lipschitz Distortion

`PaperLib.Geometry.FractionalPerimeter.QuasiMinimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/QuasiMinimal.lean) · 57 public theorems · 7 definitions · 1,409 lines

This module develops the variational theory of scale-dependent `(Λ, γ)`-almost minimal sets, Almgren `(K, β)`-quasi-minimal and `Q`-quasi-minimal sets, bi-Lipschitz distortion estimates for the nonlocal interaction and localized fractional `s`-perimeter, and the nonlocal `L^p` Massari functional on finite-dimensional real inner product spaces.

**Main declarations**

- `MeasureTheory.fractionalPerimeter_eq_add_of_symmDiff_subset` and `MeasureTheory.fractionalPerimeter_le_add_iff_on_subset`: exact additive subdomain localization of `MeasureTheory.fractionalPerimeter` for competitors supported in `B ⊆ Ω`.
- `MeasureTheory.IsFractionalScaleAlmostMinimalOn`, `MeasureTheory.IsFractionalLocallyScaleAlmostMinimal`, `MeasureTheory.IsFractionalScaleSupersol`, and `MeasureTheory.IsFractionalScaleSubsol`: scale-dependent `(Λ, γ)`-almost minimality, local scale-almost minimality, supersolutions, and subsolutions, `MeasureTheory.isFractionalScaleAlmostMinimalOn_two_mul_of_supersol_and_subsol`, equivariance, monotonicity, bridges, and sequential stability on balls (`MeasureTheory.isFractionalScaleAlmostMinimalOn_ball_of_tendsto`, `MeasureTheory.tendsto_fractionalPerimeter_subball_of_isFractionalScaleAlmostMinimalOn`).
- `MeasureTheory.IsFractionalQuasiMinimalOn` and `MeasureTheory.IsFractionalQQuasiMinimalOn`: Almgren `(K, β)`-quasi-minimality and scale-invariant `Q`-quasi-minimality, local `r ^ (n - s)` perimeter bounds, radial exhaustion finiteness, and reduction to `(Λ, β)`-scale-almost minimality (`MeasureTheory.exists_isFractionalScaleAlmostMinimalOn_of_quasiMinimalOn`).
- `MeasureTheory.nonlocalInteraction_le_of_lipschitz_measure_le` and `MeasureTheory.fractionalPerimeter_le_of_lipschitz_measure_le`: `(1 + K * ε)` distortion under `(1 + ε)`-bi-Lipschitz measurable bijections, specialized to volume-preserving and Fréchet differentiable maps (`MeasureTheory.fractionalPerimeter_le_of_lipschitz_measurePreserving`, `MeasureTheory.fractionalPerimeter_le_of_lipschitz_hasFDerivAt`).
- `MeasureTheory.lpMassariFunctional` and `MeasureTheory.isFractionalScaleAlmostMinimalOn_of_minimizer_lpMassariFunctional`: minimizers of the nonlocal `L^p` Massari functional (`n / s < p`) are `(Λ, s - n / p)`-scale-almost minimal.

**Literature-linked results**

- *theorem, close match* — Subdomain localization, bi-Lipschitz distortion bounds for nonlocal interaction and fractional perimeter, scale-almost minimality of Lp Massari minimizers, and quasi-minimality implications. (57 declarations; Almgren 1976; Bombieri 1982; Caffarelli, Roquejoffre & Savin 2010; Caffarelli & Valdinoci 2010)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Almgren 1976](https://doi.org/10.1090/memo/0165), *Existence and regularity almost everywhere of solutions to elliptic variational problems with constraints*; [Bombieri 1982](https://doi.org/10.1007/bf00250836), *Regularity theory for almost minimal currents*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Cozzi 2017](https://doi.org/10.1016/j.jfa.2017.02.016), *Regularity results and Harnack inequalities for minimizers and solutions of nonlocal problems: A unified approach via fractional De Giorgi classes*; [Caffarelli & Valdinoci 2010](https://doi.org/10.1007/s00526-010-0359-6), *Uniform estimates and limiting arguments for nonlocal minimal surfaces*


### Regular $C^{k,\gamma}$ Boundaries, Null Frontier Measure, and Riesz Mean Curvature

`PaperLib.Geometry.FractionalPerimeter.RegularBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/RegularBoundary.lean) · 10 public theorems · 2 definitions · 886 lines

This module defines local $C^{k,\gamma}$ boundary regularity for open sets $E \subseteq \mathbb{R}^d$ ($d \ge 1$, $k \ge 1$, $\gamma \in [0, 1]$) via rigid graph charts (`MeasureTheory.HasLocalCkHolderBoundary`) and establishes two fundamental geometric-analytic properties of regular boundaries:

1. **Null Lebesgue measure of $C^{1,0}$ frontiers**: every open set with a local $C^{k,\gamma}$ boundary ($k \ge 1$) has $d$-dimensional Lebesgue null frontier (`MeasureTheory.volume_frontier_eq_zero_of_hasLocalCkHolderBoundary`).
2. **Principal-value convergence of Riesz mean curvature**: for $0 < s < \alpha$ with $\alpha \in (0, 1]$, every open set with a local $C^{1,\alpha}$ boundary admits a finite real principal-value $s$-mean curvature $\mathrm{H}_{k_{d+s}, E}(x) \in \mathbb{R}$ at every boundary point $x \in \partial E$ (`MeasureTheory.exists_hasNonlocalMeanCurvature_riesz_of_hasLocalCkHolderBoundary`), so that `nonlocalMeanCurvatureK (rieszKernel ((d : ℝ) + s)) E x = 0` characterizes genuine principal-value vanishing (`MeasureTheory.nonlocalMeanCurvatureK_riesz_eq_zero_iff_hasNonlocalMeanCurvature`).

**Main declarations**

- `MeasureTheory.HasLocalCkHolderBoundary`, `MeasureTheory.hasLocalCkHolderBoundary_def`, `MeasureTheory.hasLocalCkHolderBoundary_iff`
- `MeasureTheory.HasCkHolderBoundary.hasLocalCkHolderBoundary`, `MeasureTheory.HasLocalCkHolderBoundary.isOpen`, `MeasureTheory.HasLocalCkHolderBoundary.mono_order`, `MeasureTheory.hasLocalCkHolderBoundary_euclideanUpperHalfSpace`
- `MeasureTheory.volume_frontier_eq_zero_of_hasLocalCkHolderBoundary`, `MeasureTheory.volume_frontier_eq_zero_of_hasCkHolderBoundary`
- `MeasureTheory.exists_hasNonlocalMeanCurvature_riesz_of_hasLocalCkHolderBoundary`, `MeasureTheory.nonlocalMeanCurvatureK_riesz_eq_zero_iff_hasNonlocalMeanCurvature`

**Literature-linked results**

- *theorem, close match* — Null Lebesgue measure of C^{1,0} frontiers and pointwise principal-value convergence of Riesz nonlocal mean curvature on C^{1,alpha} boundaries with alpha > s. (10 declarations; Abatangelo & Valdinoci 2014; Figalli, Fusco, Maggi et al. 2014; Caffarelli, Roquejoffre & Savin 2010)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Abatangelo & Valdinoci 2014](https://doi.org/10.1080/01630563.2014.901837), *A Notion of Nonlocal Curvature*; [Figalli, Fusco, Maggi et al. 2014](https://doi.org/10.1007/s00220-014-2244-1), *Isoperimetry and Stability Properties of Balls with Respect to Nonlocal Energies*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*


### Restricted $BV_{\mathrm{loc}}$--$W^{s,1}$ Interpolation on Balls

`PaperLib.Geometry.FractionalPerimeter.RestrictedInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/RestrictedInterpolation.lean) · 3 public theorems · 0 definitions · 524 lines

This module establishes the cross-interaction representation of localized fractional perimeter and the restricted $BV_{\mathrm{loc}}$--$W^{s,1}$ interpolation inequality on Euclidean balls in any finite-dimensional real inner product space `E` (`1 ≤ Module.finrank ℝ E`):

1. **Cross-interaction representation (`MeasureTheory.setLIntegral_compl_prod_compl_indicator_one`)**: for null-measurable sets `E₀, Ω ⊆ E`, integrating `‖1_{E₀}(x) - 1_{E₀}(y)‖ₑ ‖x - y‖^{-(dim E + s)}` over `(Ωᶜ ×ˢ Ωᶜ)ᶜ` equals `2 * fractionalPerimeter s E₀ Ω`.
2. **Restricted $BV_{\mathrm{loc}}$--$W^{s,1}$ interpolation on balls (`MeasureTheory.setLIntegral_compl_prod_compl_ball_le` and `MeasureTheory.fractionalPerimeter_ball_le_perimeter_ball`)**: for `0 < s < 1`, `R > 0`, and any `ε > 0`, the cross-ball Gagliardo integral of `u ∈ BV_{\mathrm{loc}} ∩ L^∞` is bounded by `ε^{-(1 - s)/s} R^{1 - s} / (1 - s)` times the total variation on `ball x₀ ((1 + ε^{-1/s}) * R)` plus `ε R^{dim E - s} / s * ‖u‖_{L^∞}`, yielding the localized `fractionalPerimeter`--`perimeter` interpolation with an arbitrarily small absorber `ε`.

**Main declarations**

- `MeasureTheory.setLIntegral_compl_prod_compl_indicator_one`
- `MeasureTheory.setLIntegral_compl_prod_compl_ball_le`
- `MeasureTheory.fractionalPerimeter_ball_le_perimeter_ball`

**Literature-linked results**

- *theorem, close match* — Cross-interaction integral identity for localized fractional s-perimeter and restricted BV_loc-W^{s,1} perimeter bound on Euclidean balls. (3 declarations; Lombardini 2018; Ambrosio, De Philippis & Martinazzi 2010; Di Nezza, Palatucci & Valdinoci 2011)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Lombardini 2018](https://doi.org/10.4171/ifb/402), *Approximation of sets of finite fractional perimeter by smooth sets and comparison of local and global s-minimal surfaces*; [Ambrosio, De Philippis & Martinazzi 2010](https://doi.org/10.1007/s00229-010-0399-4), *Gamma-convergence of nonlocal perimeter functionals*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*


### Lower Semicontinuity and Sequential Stability of Fractional Almost Minimizers

`PaperLib.Geometry.FractionalPerimeter.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/Stability.lean) · 25 public theorems · 1 definitions · 882 lines

This module establishes local convergence in measure (`L¹_loc` convergence) of sets, lower semicontinuity of the nonlocal interaction functional `MeasureTheory.nonlocalInteraction` and the localized fractional `s`-perimeter `MeasureTheory.fractionalPerimeter`, unconditional collar-tail vanishing for every null-measurable domain `Ω` with finite exterior interaction `nonlocalInteraction s Ω Ωᶜ < ⊤` (in particular every Euclidean ball for `0 < s < 1`), and sequential stability and perimeter convergence for fractional `Λ`-almost minimizers.

**Main declarations**

- `MeasureTheory.TendstoSetLocallyInMeasure`: local convergence in measure (`L¹_loc` convergence of indicators) of a family of sets along a filter, with equivalences on bounded sets (`MeasureTheory.tendstoSetLocallyInMeasure_iff_isBounded`) and balls (`MeasureTheory.tendstoSetLocallyInMeasure_iff_ball`).
- `MeasureTheory.nonlocalInteraction_le_liminf` and `MeasureTheory.fractionalPerimeter_le_liminf`: Fatou lower semicontinuity of `L_s(A, B)` and `Per_s(E₀, Ω)` under local convergence in measure along any countably generated `NeBot` filter.
- `MeasureTheory.fractionalPerimeter_splice_le`: sharp `ℝ≥0∞` splicing inequality bounding `Per_s((F ∩ Ω) ∪ (E₁ \ Ω), Ω)` by `Per_s(F, Ω) + L_s(Ω, (E₁ ∆ E₀) \ Ω)`.
- `MeasureTheory.tendsto_nonlocalInteraction_symmDiff_sdiff_of_lt_top` and `MeasureTheory.tendsto_nonlocalInteraction_ball_symmDiff_sdiff`: unconditional collar-tail vanishing for domains with finite exterior interaction and for Euclidean balls when `0 < s < 1`.
- `MeasureTheory.isFractionalAlmostMinimalOn_of_tendsto` and `MeasureTheory.tendsto_fractionalPerimeter_of_isFractionalAlmostMinimalOn`: sequential stability of fractional `Λ`-almost minimizers and convergence of localized `s`-perimeters under collar-tail vanishing, with unconditional specializations for Euclidean balls (`MeasureTheory.isFractionalAlmostMinimalOn_ball_of_tendsto`, `MeasureTheory.tendsto_fractionalPerimeter_ball_of_isFractionalAlmostMinimalOn`) and local almost minimizers (`MeasureTheory.isFractionalLocallyAlmostMinimal_of_tendsto`).

**Literature-linked results**

- *theorem, exact match* — Fatou lower semicontinuity of nonlocal interaction and fractional perimeter, collar-tail vanishing, and sequential stability and perimeter convergence of fractional almost minimizers. (25 declarations; Caffarelli, Roquejoffre & Savin 2010; Caffarelli & Valdinoci 2010; Ambrosio, De Philippis & Martinazzi 2010; Lombardini 2018)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Caffarelli & Valdinoci 2010](https://doi.org/10.1007/s00526-010-0359-6), *Uniform estimates and limiting arguments for nonlocal minimal surfaces*; [Ambrosio, De Philippis & Martinazzi 2010](https://doi.org/10.1007/s00229-010-0399-4), *Gamma-convergence of nonlocal perimeter functionals*; [Lombardini 2018](https://doi.org/10.4171/ifb/402), *Approximation of sets of finite fractional perimeter by smooth sets and comparison of local and global s-minimal surfaces*


### Fractional Stationary Sets and the Caffarelli--Silvestre Half-Ball Energy

`PaperLib.Geometry.FractionalPerimeter.Stationary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/Stationary.lean) · 61 public theorems · 9 definitions · 981 lines

This module develops the general variational and extension-energy infrastructure for sets of zero fractional `s`-mean curvature on a finite-dimensional real inner product space `E`:

1. **Signed indicator `MeasureTheory.signedIndicator`**: `χ̃_E = χ_{Eᶜ} - χ_E`, its algebraic identities, complementation/preimage naturality, almost-everywhere congruence, and membership in the weighted tail space `L_{s/2}(E)`.
2. **Smooth compactly supported ODE flows and `s`-stationary sets**: the global autonomous flow `MeasureTheory.testFieldFlow` generated by `T ∈ 𝓓(Ω, E)`, its group law, bijectivity, global Lipschitz regularity, null-measurability preservation, and the local and global stationarity predicates `MeasureTheory.IsFractionalStationaryOn` and `MeasureTheory.IsFractionalStationary`, together with complementation, translation, positive scaling, and empty/full-space witnesses.
3. **Caffarelli--Silvestre extension and half-ball energy functional `Φ_{E, x}(R)`**: the upper half-ball `MeasureTheory.upperHalfBall`, the set extension `MeasureTheory.csSetExtension`, the weighted Dirichlet energy density `MeasureTheory.csEnergyDensity`, the normalized half-ball energy `MeasureTheory.csExtensionEnergyBall`, and the monotonicity functional `MeasureTheory.csPhi`, together with almost-everywhere congruence, complementation, translation, orthogonal (including cross-space linear-isometric), positive-scaling, and blow-up invariances, as well as empty, full-space, and constant-in-radius half-space evaluations.

**Main declarations**

- `MeasureTheory.signedIndicator`, `MeasureTheory.sq_sub_signedIndicator`, `MeasureTheory.memWeightedLs_signedIndicator`: signed indicator `χ̃_E` and `L_{s/2}(E)` bound.
- `MeasureTheory.testFieldFlow`, `MeasureTheory.testFieldFlow_zero`, `MeasureTheory.hasDerivAt_testFieldFlow`, `MeasureTheory.testFieldFlow_add`, `MeasureTheory.testFieldFlow_bijective`, `MeasureTheory.exists_lipschitzWith_testFieldFlow`, `MeasureTheory.testFieldFlow_image_sdiff_eq`, `MeasureTheory.nullMeasurableSet_image_testFieldFlow`: ODE flows of test vector fields.
- `MeasureTheory.IsFractionalStationaryOn`, `MeasureTheory.IsFractionalStationary`, `MeasureTheory.IsFractionalStationary.compl`, `MeasureTheory.IsFractionalStationary.preimage_addRight`, `MeasureTheory.IsFractionalStationary.preimage_smul`, `MeasureTheory.isFractionalStationary_empty`, `MeasureTheory.isFractionalStationary_univ`: fractional `s`-stationary sets and their symmetries.
- `MeasureTheory.upperHalfBall`, `MeasureTheory.csSetExtension`, `MeasureTheory.csEnergyDensity`, `MeasureTheory.csExtensionEnergyBall`, `MeasureTheory.csPhi`, `MeasureTheory.csPhi_congr_ae`, `MeasureTheory.csPhi_compl`, `MeasureTheory.csPhi_preimage_addRight`, `MeasureTheory.csPhi_preimage_linearIsometryEquiv`, `MeasureTheory.csPhi_preimage_lie`, `MeasureTheory.csPhi_preimage_smul`, `MeasureTheory.csPhi_eq_blowup`, `MeasureTheory.csPhi_empty`, `MeasureTheory.csPhi_univ`, `MeasureTheory.csPhi_halfSpace_eq_zero_one`, `MeasureTheory.csPhi_halfSpace_eq_of_norm_eq_one`, `MeasureTheory.monotoneOn_csPhi_halfSpace`, `MeasureTheory.tendsto_csPhi_halfSpace_nhdsGT_zero`: Caffarelli--Silvestre half-ball energy functional, symmetries, and half-space witnesses.

**Literature-linked results**

- *theorem, exact match* — Group law and Lipschitz properties of test-field flows, scaling and isometric naturality of s-stationarity and half-ball extension energies, and monotonicity on half-spaces. (61 declarations; Caffarelli, Roquejoffre & Savin 2010; Caffarelli & Silvestre 2007; Caffarelli & Valdinoci 2010)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Caffarelli & Valdinoci 2010](https://doi.org/10.1007/s00526-010-0359-6), *Uniform estimates and limiting arguments for nonlocal minimal surfaces*


### Half-Space Caffarelli--Silvestre Extension Energy and Stationary Surface Density

`PaperLib.Geometry.FractionalPerimeter.StationaryDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/StationaryDensity.lean) · 5 public theorems · 2 definitions · 1,295 lines

Flags: 1 formalization caveat

This module evaluates in closed form the Caffarelli--Silvestre half-ball extension energy of a half-space and deduces the lower classical perimeter density estimate on balls centered at reduced boundary points where the extension energy is monotone, in any finite-dimensional real inner product space `E` (`1 ≤ Module.finrank ℝ E`), under standard Lean axioms:

1. **Closed-form half-space extension energy (`PaperLib.Geometry.FractionalPerimeter.halfSpaceCsPhiVal`, `PaperLib.Geometry.FractionalPerimeter.csPhi_halfSpace_zero_one`, and `PaperLib.Geometry.FractionalPerimeter.csPhi_halfSpace_ge_div_one_sub`)**: for every `0 < s < 1` and unit vector `ν ∈ E` (`‖ν‖ = 1`), `Φ_{{y | 0 < ⟪y, ν⟫}, 0}(1) = 2 π^{n/2 - 1} Γ((s + 1)/2) Γ((1 - s)/2) /` `(Γ(s/2) Γ((n - s)/2 + 1))`, bounded below by `c_n * s / (1 - s)` (`c_n > 0`).
2. **Lower surface density estimate (`PaperLib.Geometry.FractionalPerimeter.perimeter_ball_ge_of_monotoneOn_csPhi`)**: combining monotonicity of `Φ`, the blow-up limit, the Caffarelli--Roquejoffre--Savin extension--trace estimate, and restricted perimeter interpolation yields `perimeter volume ⟨ball x R, isOpen_ball⟩ E₀ ≥ c(n, s) R^{n - 1}` for all `x ∈ ∂*E₀` and `R > 0`, with `c(n, s) > 0` uniformly bounded away from `0` and bounded above on `[s₀, 1)` as `s → 1⁻`.

**Main declarations**

- `PaperLib.Geometry.FractionalPerimeter.halfSpaceCsPhiVal`, `PaperLib.Geometry.FractionalPerimeter.halfSpaceCsPhiVal_def`, `PaperLib.Geometry.FractionalPerimeter.halfSpaceCsPhiVal_pos`
- `PaperLib.Geometry.FractionalPerimeter.csPhi_halfSpace_zero_one`, `PaperLib.Geometry.FractionalPerimeter.csPhi_halfSpace_ge_div_one_sub`
- `PaperLib.Geometry.FractionalPerimeter.perimeter_ball_ge_of_monotoneOn_csPhi`

**Literature-linked results**

- *theorem, close match* — Evaluation of the half-space Caffarelli-Silvestre extension energy and lower classical perimeter density bounds at reduced boundary points with monotone extension energy. (5 declarations; Caffarelli, Roquejoffre & Savin 2010; Caffarelli & Silvestre 2007; Caffarelli & Valdinoci 2010)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Caffarelli & Valdinoci 2010](https://doi.org/10.1007/s00526-010-0359-6), *Uniform estimates and limiting arguments for nonlocal minimal surfaces*


### Vertical-Slice Fractional Kernel Primitives and Bump Functions

`PaperLib.Geometry.FractionalPerimeter.VerticalKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/VerticalKernel.lean) · 12 public theorems · 4 definitions · 751 lines

Flags: 1 formalization caveat

This module establishes exact vertical-slice integrals of the two-dimensional Riesz interaction kernel `(r ^ 2 + (y - y') ^ 2) ^ (-(2 + s) / 2)` over half-lines `[z, ∞)` and `(-∞, z)` in terms of `MeasureTheory.fractionalGraphSlope`, radial folding over `ℝ`, compactly supported `C^1` quadratic bump functions `MeasureTheory.smoothBumpFn` with Lipschitz derivative bounds, and the bump-weighted four-term slope cancellation bound `MeasureTheory.slope_bump_fold_bound`.

**Main declarations**

- `MeasureTheory.improperSlopeConst`: improper normalization constant `∫ t in Ioi 0, (1 + t ^ 2) ^ (-(2 + s) / 2)`.
- `MeasureTheory.lintegral_Ici_rpow_sq` and `MeasureTheory.lintegral_Iio_rpow_sq`: vertical-slice `lintegral` evaluations over `[z, ∞)` and `(-∞, z)`.
- `MeasureTheory.lintegral_real_fold`: folding `∫⁻ x', g x'` into `∫⁻ h in Ioi 0, (g (x + h) + g (x - h))`.
- `MeasureTheory.smoothBumpFn` and `MeasureTheory.lipschitzWith_smoothBumpFn`: compactly supported quadratic bump function `(1 - ((x - x₀) / δ₀) ^ 2) ^ 2` on `(x₀ - δ₀, x₀ + δ₀)` and its Lipschitz bound `4 / δ₀`.
- `MeasureTheory.slope_bump_fold_bound`: bump-weighted four-term fractional slope folding estimate.

**Literature-linked results**

- *theorem, close match* — Exact vertical-slice half-line integrals of the 2D Riesz kernel in terms of fractionalGraphSlope, radial folding identities, and bump-weighted four-term slope cancellation bounds. (12 declarations; Dipierro, Savin & Valdinoci 2016; Dipierro, Savin & Valdinoci 2016; Barrios, Figalli & Valdinoci 2014)

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1007/s00526-016-1020-9), *Graph properties for nonlocal minimal surfaces*; [Barrios, Figalli & Valdinoci 2014](https://doi.org/10.2422/2036-2145.201202_007), *Bootstrap regularity for integro-differential operators and its application to nonlocal minimal surfaces*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1016/j.jfa.2016.11.016), *Boundary behavior of nonlocal minimal surfaces*


### Non-Local Mean Curvature Viscosity Solutions

`PaperLib.Geometry.FractionalPerimeter.Viscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/FractionalPerimeter/Viscosity.lean) · 30 public theorems · 3 definitions · 497 lines

This module defines viscosity subsolutions, supersolutions, and solutions for the non-local mean curvature operator `H_{K, E}` in `ℝ^d` and establishes their foundational API:

1. **Viscosity subsolutions, supersolutions, and solutions**: `MeasureTheory.IsNonlocalMeanCurvatureViscositySubsol`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySupersol`, and `MeasureTheory.IsNonlocalMeanCurvatureViscositySol`, tested at boundary points `x ∈ frontier E ∩ Ω` admitting exterior (respectively interior) touching open balls `Metric.ball x₀ r` (`r > 0`).
2. **Projections, monotonicity, and complementation duality**: projection lemmas `.subsol` and `.supersol`, domain (`Ω₁ ⊆ Ω₂`) and constant (`C₁ ≤ C₂`) monotonicity, and complementation duality `E ↦ Eᶜ` negating the curvature bound (`C₀ ↦ -C₀`).
3. **Pointwise sufficiency and exterior-ball equivalence**: pointwise sufficiency from `H_{K, E}(x)` and, for measurable sets `E` and symmetric uniformly elliptic kernels `K` of order `s ∈ (0, 1)` (`d ≥ 1`), equivalence with `nonlocalMeanCurvatureK K E x ≤ C₀` at exterior touching-ball points via `MeasureTheory.hasNonlocalMeanCurvature_of_exterior_ball`.
4. **Boundary witnesses**: empty-frontier sets `Set.univ` and `∅` are viscosity solutions for any `K`, `Ω`, `C₀`, balls `Metric.ball x₀ r` (`r > 0`) are viscosity supersolutions for `C₀ = 0`, and small balls `Metric.ball 0 r` (`r > 0`) fail to be viscosity subsolutions for `C₀ = 0` (and for any `C₀` when `r` is sufficiently small).

**Main declarations**

- `MeasureTheory.IsNonlocalMeanCurvatureViscositySubsol`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySupersol`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySol`
- `MeasureTheory.IsNonlocalMeanCurvatureViscositySol.subsol`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySol.supersol`
- `MeasureTheory.IsNonlocalMeanCurvatureViscositySubsol.mono_set`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySubsol.mono_const`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySupersol.mono_set`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySupersol.mono_const`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySol.mono_set`
- `MeasureTheory.isNonlocalMeanCurvatureViscositySubsol_compl_iff`, `MeasureTheory.isNonlocalMeanCurvatureViscositySupersol_compl_iff`, `MeasureTheory.isNonlocalMeanCurvatureViscositySol_compl_iff`, `MeasureTheory.IsNonlocalMeanCurvatureViscositySol.subsol_compl_zero`
- `MeasureTheory.isNonlocalMeanCurvatureViscositySubsol_of_forall_hasNonlocalMeanCurvature`, `MeasureTheory.isNonlocalMeanCurvatureViscositySubsol_of_forall_eq_zero`, `MeasureTheory.isNonlocalMeanCurvatureViscositySubsol_iff_nonlocalMeanCurvatureK_le`, `MeasureTheory.isNonlocalMeanCurvatureViscositySupersol_iff_le_nonlocalMeanCurvatureK`
- `MeasureTheory.isNonlocalMeanCurvatureViscositySol_univ`, `MeasureTheory.isNonlocalMeanCurvatureViscositySol_empty`, `MeasureTheory.isNonlocalMeanCurvatureViscositySupersol_ball_zero`, `MeasureTheory.not_isNonlocalMeanCurvatureViscositySubsol_ball_zero`

**Literature-linked results**

- *theorem, exact match* — Complementation duality, monotonicity, equivalence with classical pointwise nonlocal mean curvature inequalities, and ball non-subsolution witnesses. (30 declarations; Caffarelli, Roquejoffre & Savin 2010; Chambolle, Morini & Ponsiglione 2015; Caffarelli & Souganidis 2008; Caffarelli & Valdinoci 2013)

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Chambolle, Morini & Ponsiglione 2015](https://doi.org/10.1007/s00205-015-0880-z), *Nonlocal Curvature Flows*; [Caffarelli & Souganidis 2008](https://doi.org/10.1007/s00205-008-0181-x), *Convergence of Nonlocal Threshold Dynamics Approximations to Front Propagation*; [Caffarelli & Valdinoci 2013](https://doi.org/10.1016/j.aim.2013.08.007), *Regularity properties of nonlocal minimal surfaces via limiting arguments*


