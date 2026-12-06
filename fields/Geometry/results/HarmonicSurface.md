# Harmonic Surface

Area `PaperLib.Geometry.HarmonicSurface` of DeepMind's PaperLib: 8 modules, 308 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryIsothermal` | 5 | Boundary Isothermal Coordinates on Upper Half-Balls |
| `ConformalMetricHarmonic` | 66 | Conformal Surface Metrics, $\wp$-Harmonic Mappings, and Hopf Differentials |
| `HarmonicMapBochner` | 17 | Bochner Identities and Schoen–Yau Zero-Order Factorization for $\wp$-Harmonic Maps |
| `HarmonicSchwarz` | 6 | The Duren–Heinz Euclidean Harmonic Schwarz Lemma |
| `Isothermal` | 47 | Isothermal Coordinates and the Harmonic–Minimal Equivalence for Immersed Surfaces |
| `MinimalHopf` | 78 | Minimal Surfaces, the Hopf Differential, and Hyperelliptic Quadratic Differentials |
| `ReichStrebel` | 67 | Reich–Strebel Energy Identities, Wolf–Hitchin Monotonicity, and Planar Logarithmic Cutoffs |
| `WpMinimalGraph` | 22 | Minimal Graphs in $(\Omega, \wp) \times \mathbb{R}$, Normal, Pullback, and Curvature |

### Boundary Isothermal Coordinates on Upper Half-Balls

`PaperLib.Geometry.HarmonicSurface.BoundaryIsothermal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HarmonicSurface/BoundaryIsothermal.lean) · 5 public theorems · 2 definitions · 1,484 lines

This module proves the existence of local boundary isothermal coordinates on upper half-balls `halfBall z₀ δ` (`z₀.im = 0`, `0 < δ`) for smooth positive-definite `2 × 2` Riemannian metrics `g`, together with its immersion and minimal-immersion corollaries, unconditionally under standard Lean axioms:

1. **Boundary-orthogonalizing smooth shear and diagonal normalization**: reduces any smooth positive-definite `2 × 2` metric `g` on `halfBall z₀ δ` to a pullback metric `g₂` on `halfBall 0 δ₂` satisfying `g₂ 0 = 1` and `g₂ x 0 1 = 0` along the real axis.
2. **Boundary isothermal coordinates on upper half-balls** (`Complex.exists_isothermalChart_halfBall`): proved via Lipschitz conjugate reflection of `Complex.metricBeltramiCoeff (g₂ z)` across `ℝ`, radial smooth cutoff and rescaling in `supportedHolderSubmodule (1 / 2) (closedBall 0 1)`, conjugate-equivariance of the Cauchy–Beurling fixed point, local `C¹` inversion preserving `{im = 0}` and `{im > 0}`, and interior `C^∞` elliptic bootstrap via `TauCeti.contDiffOn_of_contDiffOn_one_jHolomorphic`.
3. **Conformal and minimal half-ball immersions & sharpness** (`Complex.exists_isothermalImmersion_halfBall`, `Complex.exists_isothermalMinimalImmersion_halfBall`, `Complex.exists_isothermalChart_halfBall_const`, `Complex.not_exists_halfBall_boundary_fixing_of_im_ne_zero`).

**Main declarations**

- `Complex.exists_isothermalChart_halfBall`
- `Complex.exists_isothermalImmersion_halfBall`
- `Complex.exists_isothermalMinimalImmersion_halfBall`
- `Complex.exists_isothermalChart_halfBall_const`, `Complex.not_exists_halfBall_boundary_fixing_of_im_ne_zero`

**Sources**: [Courant 1977](https://doi.org/10.1007/978-1-4612-9917-2), *Dirichlet's Principle, Conformal Mapping, and Minimal Surfaces*; [Hamilton 1975](https://doi.org/10.1007/bfb0087227), *Harmonic Maps of Manifolds with Boundary*; [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*; [Chern 1955](https://doi.org/10.1090/s0002-9939-1955-0074856-1), *An elementary proof of the existence of isothermal parameters on a surface*


### Conformal Surface Metrics, $\wp$-Harmonic Mappings, and Hopf Differentials

`PaperLib.Geometry.HarmonicSurface.ConformalMetricHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HarmonicSurface/ConformalMetricHarmonic.lean) · 66 public theorems · 11 definitions · 1,287 lines

Foundational infrastructure in `namespace Complex` for smooth conformal surface metrics `(Ω, ℘)` on planar domains, $\wp$-harmonic mappings, and the Hopf quadratic differential (paired with `PaperLib.Geometry.HarmonicSurface.HarmonicMapBochner` for Bochner identities, minimal graphs in `(Ω, ℘) × ℝ`, Schoen–Yau zero-order factorization, and the Duren–Heinz harmonic Schwarz lemma):

1. **Conformal surface metrics `(Ω, ℘)` and bridge to `TauCeti.Manifold.isothermalMetric`**:
- `conformalMetricOpenR2`, `conformalMetricToR2`, `conformalIsothermalMetric`: realization of the conformal metric `℘(w)^2 |dw|^2` on open `Ω ⊆ ℂ` via `TauCeti.Manifold.isothermalMetric`.
- `conformalGaussCurvature`: exact curvature `-Δ (log ℘) / ℘^2`, proved equal to the Levi-Civita sectional curvature of `conformalIsothermalMetric` (`conformalGaussCurvature_eq_sectionalCurvature`), together with scaling, flat, Poincaré disk, and round-sphere curvature witnesses.
- `conformalMetricArea`: conformal metric area `∫ w in Ω, ℘ w ^ 2`, bridged to `ℝ²` Lebesgue integration via `Complex.orthonormalBasisOneI.repr`.
- Wirtinger–Laplacian bridge (`euclidLaplacian2D_comp_repr_symm`, `four_mul_planarWirtingerDeriv_planarWirtingerDerivBar`).
2. **$\wp$-Harmonic mappings and Hopf differential**:
- `IsWpHarmonicOn`, `wpHopfDiff`, `wpHolomorphicDerivSq`, `wpAntiholomorphicDerivSq`, `wpJacobian`, `wpEnergyDensity`, and energy-area-Hopf identities.
- Forward Hopf theorem (`differentiableOn_wpHopfDiff_of_isWpHarmonicOn`) and diffeomorphism converse (`isWpHarmonicOn_of_differentiableOn_wpHopfDiff`), plus the rank-1 counterexample `f z = z.re`, `℘ w = Real.exp w.im` (`rankOneCounterexample_wpHopfDiff`).
- Conformal precomposition invariance (`IsWpHarmonicOn.comp_holomorphic`) and equivalence with the real PDE system (`isWpHarmonicOn_iff_realSystem`).

**Main declarations**

- `Complex.conformalMetricOpenR2`, `Complex.conformalMetricToR2`, `Complex.conformalIsothermalMetric`, `Complex.conformalGaussCurvature`, `Complex.conformalGaussCurvature_eq_sectionalCurvature`, `Complex.conformalMetricArea`.
- `Complex.IsWpHarmonicOn`, `Complex.wpHopfDiff`, `Complex.wpHolomorphicDerivSq`, `Complex.wpAntiholomorphicDerivSq`, `Complex.wpJacobian`, `Complex.wpEnergyDensity`, `Complex.differentiableOn_wpHopfDiff_of_isWpHarmonicOn`, `Complex.isWpHarmonicOn_of_differentiableOn_wpHopfDiff`, `Complex.rankOneCounterexample_wpHopfDiff`, `Complex.IsWpHarmonicOn.comp_holomorphic`, `Complex.isWpHarmonicOn_iff_realSystem`.

**Sources**: [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*; [Hélein 2002](https://doi.org/10.1017/cbo9780511543036), *Harmonic Maps, Conservation Laws and Moving Frames*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Schoen & Yau 1978](https://doi.org/10.1007/bf01403164), *On univalent harmonic maps between surfaces*; [Wolf 1989](https://doi.org/10.4310/jdg/1214442885), *The Teichmüller theory of harmonic maps*; [Hitchin 1987](https://doi.org/10.1112/plms/s3-55.1.59), *The Self-Duality Equations on a Riemann Surface*


### Bochner Identities and Schoen–Yau Zero-Order Factorization for $\wp$-Harmonic Maps

`PaperLib.Geometry.HarmonicSurface.HarmonicMapBochner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HarmonicSurface/HarmonicMapBochner.lean) · 17 public theorems · 4 definitions · 1,030 lines

This module complements `PaperLib.Geometry.HarmonicSurface.ConformalMetricHarmonic` (and pairs with `PaperLib.Geometry.HarmonicSurface.WpMinimalGraph` and `PaperLib.Geometry.HarmonicSurface.HarmonicSchwarz`) with:

1. **Exact Bochner formulas for $C^3$ $\wp$-harmonic maps**:
- `Complex.laplacian_log_wpHolomorphicDerivSq`: `Δ (fun w ↦ Real.log (wpHolomorphicDerivSq ℘ f w)) z = -2 * K_℘(f z) * J_℘(f)(z)`.
- `Complex.laplacian_log_wpAntiholomorphicDerivSq`: `Δ (fun w ↦ Real.log (wpAntiholomorphicDerivSq ℘ f w)) z = 2 * K_℘(f z) * J_℘(f)(z)`.
- `Complex.wpBeltramiModulus`, `Complex.wpBeltramiSqrtModulus` (`m = ‖∂_{\bar z} f / ∂_z f‖`), `Complex.laplacian_log_wpBeltramiModulus` (`Δ (log m) = 2 * K_℘(f) * J_℘(f)`), and `Complex.laplacian_log_wpBeltramiSqrtModulus` (`Δ (log μ) = K_℘(f) * J_℘(f)`).
2. **Schoen–Yau (1997) zero-order factorization (`Proposition \ref{prop2}`)**:
- `Complex.hasSimilarityFactorizationAt_of_planarWirtingerDerivBar_eq_mul`: Cauchy-transform + `W^{1,4}_loc` Morrey + weak Leibniz + Weyl lemma similarity principle for any `C¹` solution of `∂_{\bar z} u = a * u` with continuous coefficient `a`.
- `Complex.hasSimilarityFactorizationAt_planarWirtingerDeriv_of_isWpHarmonicOn`, `Complex.hasSimilarityFactorizationAt_star_planarWirtingerDerivBar_of_isWpHarmonicOn`, and isolated-zero / exact asymptotic order consequences (`wpHolomorphicSection`, `wpAntiholomorphicSection`, `eqOn_zero_or_exists_analyticOrderAt_wpHolomorphicSection_...`).

**Main declarations**

- `Complex.laplacian_log_wpHolomorphicDerivSq`, `Complex.laplacian_log_wpAntiholomorphicDerivSq`, `Complex.wpBeltramiModulus`, `Complex.wpBeltramiSqrtModulus`, `Complex.laplacian_log_wpBeltramiModulus`, `Complex.laplacian_log_wpBeltramiSqrtModulus`.
- `Complex.hasSimilarityFactorizationAt_of_planarWirtingerDerivBar_eq_mul`, `Complex.hasSimilarityFactorizationAt_planarWirtingerDeriv_of_isWpHarmonicOn`, `Complex.hasSimilarityFactorizationAt_star_planarWirtingerDerivBar_of_isWpHarmonicOn`, `Complex.wpHolomorphicSection`, `Complex.wpAntiholomorphicSection`, `Complex.exists_analyticOrderAt_wpHolomorphicSection_of_isWpHarmonicOn`, `Complex.exists_analyticOrderAt_wpAntiholomorphicSection_of_isWpHarmonicOn`.

**Sources**: [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*; [Hélein 2002](https://doi.org/10.1017/cbo9780511543036), *Harmonic Maps, Conservation Laws and Moving Frames*; [Eells & Ratto 1993](https://doi.org/10.1515/9781400882502), *Harmonic Maps and Minimal Immersions with Symmetries*; [Schoen & Yau 1978](https://doi.org/10.1007/bf01403164), *On univalent harmonic maps between surfaces*; [Wolf 1989](https://doi.org/10.4310/jdg/1214442885), *The Teichmüller theory of harmonic maps*


### The Duren–Heinz Euclidean Harmonic Schwarz Lemma

`PaperLib.Geometry.HarmonicSurface.HarmonicSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HarmonicSurface/HarmonicSchwarz.lean) · 6 public theorems · 0 definitions · 531 lines

This module proves the sharp Euclidean harmonic Schwarz lemma (Duren 2004, p. 76):

**Main declarations**

- `Complex.heinz_arctan_half_angle_integral`: exact half-angle integral of the Poisson kernel on `[0, π / 2]`.
- `Complex.planarPoissonIntegral_le_four_div_pi_mul_arctan`: sharp extremal bound for the planar Poisson integral of mean-zero boundary data bounded by `1`.
- `Complex.heinz_harmonic_schwarz_lemma`, `Complex.heinz_harmonic_schwarz_lemma_of_harmonicOnNhd`, `Complex.norm_fderiv_zero_le_four_div_pi`, `Complex.heinz_harmonic_schwarz_identity_comparison`.

**Sources**: [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*; [Courant 1977](https://doi.org/10.1007/978-1-4612-9917-2), *Dirichlet's Principle, Conformal Mapping, and Minimal Surfaces*; [Schoen & Yau 1978](https://doi.org/10.1007/bf01403164), *On univalent harmonic maps between surfaces*


### Isothermal Coordinates and the Harmonic–Minimal Equivalence for Immersed Surfaces

`PaperLib.Geometry.HarmonicSurface.Isothermal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HarmonicSurface/Isothermal.lean) · 47 public theorems · 14 definitions · 1,309 lines

This module provides metric-based isothermal coordinate infrastructure on planar domains in `ℂ` and its connection to conformal minimal immersions in `EuclideanSpace ℝ (Fin n)`, proved under standard Lean axioms:

1. **Riemannian metric evaluation, conformality, induced metrics, and 2D mean-curvature trace** (`Complex.riemannianMetricEval`, `Complex.IsMetricConformalWithinAt`, `Complex.IsMetricConformalAt`, `Complex.IsOrientationPreservingWithinAt`, `Complex.IsOrientationPreservingAt`, `Complex.inducedMetricWithin`, `Complex.inducedMetric`, `Complex.meanCurvatureVector_eq_inducedMetric_trace`, `Complex.halfBall`, `Complex.openHalfBall`).
2. **Harmonicity–minimality equivalence under conformality** (`Complex.isHarmonicAtVec_iff_secondFundamentalForm_trace_eq_zero_of_isConformalImmersionAt`, `Complex.isHarmonicAtVec_comp_of_meanCurvatureVector_eq_zero`): for a `C²` immersion `u : ℂ → EuclideanSpace ℝ (Fin n)` with `TauCeti.meanCurvatureVector u = 0` on an open set, any `C²` `inducedMetric u`-conformal reparametrization `u ∘ φ` is harmonic.
3. **Metric rotation operator, Beltrami coefficient, and interior smooth isothermal coordinates** (`Complex.metricJCLM`, `Complex.metricBeltramiCoeff`, `Complex.exists_isothermalChart_ball`): algebraic properties of `J_M` and `μ_M`, including `‖metricBeltramiCoeff M‖ < 1` and Beltrami intertwining `Beltrami.linearMap (metricBeltramiCoeff M) (metricJCLM M v) = I * ...`, together with smooth interior isothermal coordinates proved from `TauCeti.exists_isothermalChart` and sharpness of positive definiteness (`Complex.not_exists_isMetricConformalAt_degenerate`).

**Main declarations**

- `Complex.halfBall`, `Complex.openHalfBall`, `Complex.uniqueDiffOn_halfBall`
- `Complex.riemannianMetricEval`, `Complex.IsMetricConformalWithinAt`, `Complex.IsMetricConformalAt`, `Complex.IsOrientationPreservingWithinAt`, `Complex.IsOrientationPreservingAt`, `Complex.inducedMetricWithin`, `Complex.inducedMetric`, `Complex.meanCurvatureVector_eq_inducedMetric_trace`
- `Complex.isHarmonicAtVec_iff_secondFundamentalForm_trace_eq_zero_of_isConformalImmersionAt`, `Complex.isHarmonicAtVec_comp_of_meanCurvatureVector_eq_zero`
- `Complex.det_pos_of_posDef_two`, `Complex.metricJCLM`, `Complex.metricJCLM_sq_neg`, `Complex.metricJCLM_isometry`, `Complex.metricJCLM_orth`, `Complex.metricJCLM_det_pos`, `Complex.contDiffOn_metricJCLM`
- `Complex.metricBeltramiCoeff`, `Complex.norm_metricBeltramiCoeff_lt_one`, `Complex.beltrami_linearMap_metricJCLM`, `Complex.contDiffOn_metricBeltramiCoeff`
- `Complex.exists_isothermalChart_ball`, `Complex.not_exists_isMetricConformalAt_degenerate`

**Sources**: [Courant 1977](https://doi.org/10.1007/978-1-4612-9917-2), *Dirichlet's Principle, Conformal Mapping, and Minimal Surfaces*; [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Chern 1955](https://doi.org/10.1090/s0002-9939-1955-0074856-1), *An elementary proof of the existence of isothermal parameters on a surface*


### Minimal Surfaces, the Hopf Differential, and Hyperelliptic Quadratic Differentials

`PaperLib.Geometry.HarmonicSurface.MinimalHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HarmonicSurface/MinimalHopf.lean) · 78 public theorems · 16 definitions · 865 lines

Flags: 2 formalization caveats

Pointwise conformal energy-area defect identities and Hopf differential factorizations in `EuclideanSpace ℝ (Fin n)`, planarity-colinearity equivalence for weakly conformal holomorphic curves `v : ℂ → Fin n → ℂ` on preconnected sets, Weingarten curvature identities, `(ℤ/2ℤ)ⁿ` coordinate reflection cocycles, isotropic obstructions in `ℂ³`, and hyperelliptic quadratic differential polynomial families (`namespace Complex`).

**Main declarations**

- `Complex.vecDirichletEnergyDensity`, `Complex.vecAreaDensity`, `Complex.vecHopfDiff`, `Complex.vecHolomorphicDeriv`, `Complex.vecDirichletEnergyDensity_eq_vecAreaDensity_iff`, `Complex.IsRealTwoPlaneValued`, `Complex.AreComplexColinearOn`, `Complex.isRealTwoPlaneValued_iff_areComplexColinearOn`.
- `Complex.frobSq_eq_two_mul_abs_det`, `Complex.coordReflectionMatrix_mulVec_crossProduct`, `Complex.exists_colinear_of_isotropic_fin_three`, `Complex.genusTwoQuadPoly_prod_eq`, `Complex.genusTwoQuadPoly_not_isSquare`, `Complex.genusThreeQuadPoly_linearIndependent`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Strebel 1984](https://doi.org/10.1007/978-3-662-02414-0), *Quadratic Differentials*; [Guest 1997](https://doi.org/10.1017/cbo9781139174848), *Harmonic Maps, Loop Groups, and Integrable Systems*; [Hitchin 1987](https://doi.org/10.1112/plms/s3-55.1.59), *The Self-Duality Equations on a Riemann Surface*; [Wolf 1989](https://doi.org/10.4310/jdg/1214442885), *The Teichmüller theory of harmonic maps*


### Reich–Strebel Energy Identities, Wolf–Hitchin Monotonicity, and Planar Logarithmic Cutoffs

`PaperLib.Geometry.HarmonicSurface.ReichStrebel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HarmonicSurface/ReichStrebel.lean) · 67 public theorems · 8 definitions · 862 lines

Analytic and variational infrastructure on `ℂ` for conformal energy densities, Hopf differentials, Reich–Strebel quasiconformal energy differences, Wolf–Hitchin hyperbolic-cosine monotonicity, second variations of Beltrami rational terms, and planar 2D logarithmic cutoff Dirichlet energies.

**Main declarations**

- **Reich–Strebel**: `conformalEnergyDensity`, `hopfDiffCoeff`, `reichStrebelLinearTerm`, `reichStrebelQuadTerm`, `reichStrebelDiff`, `reichStrebel_pointwise_eq`, `reichStrebel_pointwise_comp_eq`, `reichStrebelDiff_tree_eq`, `reichStrebelDiff_le_of_le`, `reichStrebelDiff_lt_of_lt`.
- **Wolf–Hitchin**: `cosh_log_inv_eq`, `strictAntiOn_cosh_log_inv`, `tendsto_cosh_log_inv_one`, `conformalEnergyDensity_eq_two_mul_norm_hopf_mul_cosh`, `wolf_energyDensity_strictAnti_and_tendsto`.
- **Beltrami second variation**: `hasDerivAt_beltramiNormSqRatio_zero`, `hasDerivAt_deriv_beltramiNormSqRatio_zero`, `hasDerivAt_beltramiRatio_zero`, `hasDerivAt_deriv_beltramiRatio_zero`, `hasDerivAt_reichStrebelDiff_zero`, `hasDerivAt_deriv_reichStrebelDiff_zero`.
- **Planar cutoffs**: `annulusLogCutoff`, `norm_fderiv_comp_norm`, `integral_polar_annulusLogCutoff`, `norm_fderiv_annulusLogCutoff`, `dirichletEnergy_annulusLogCutoff`, `tendsto_dirichletEnergy_annulusLogCutoff`, `smoothAnnulusLogCutoff`, `contDiff_smoothAnnulusLogCutoff`, `smoothTransitionDirichletConst`, `dirichletEnergy_smoothAnnulusLogCutoff`, `dirichletEnergy_smoothAnnulusLogCutoff_le`, `tendsto_dirichletEnergy_smoothAnnulusLogCutoff`.

**Sources**: [Strebel 1984](https://doi.org/10.1007/978-3-662-02414-0), *Quadratic Differentials*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*; [Wolf 1989](https://doi.org/10.4310/jdg/1214442885), *The Teichmüller theory of harmonic maps*; [Hitchin 1987](https://doi.org/10.1112/plms/s3-55.1.59), *The Self-Duality Equations on a Riemann Surface*; [Schoen & Yau 1978](https://doi.org/10.1007/bf01403164), *On univalent harmonic maps between surfaces*


### Minimal Graphs in $(\Omega, \wp) \times \mathbb{R}$, Normal, Pullback, and Curvature

`PaperLib.Geometry.HarmonicSurface.WpMinimalGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HarmonicSurface/WpMinimalGraph.lean) · 22 public theorems · 7 definitions · 1,485 lines

This module implements minimal-graph geometry in the warped product $(\Omega, \wp) \times \mathbb{R}$, complementing `PaperLib.Geometry.HarmonicSurface.ConformalMetricHarmonic` and `PaperLib.Geometry.HarmonicSurface.HarmonicMapBochner`:

1. **Minimal graph flux and quasilinear PDE in $(\Omega, \wp) \times \mathbb{R}$**:
- `Complex.wpMinimalGraphFlux`, `Complex.wpMinimalGraphFluxCoord`, `Complex.wpMinimalGraphOp`, `Complex.IsWpMinimalGraphOn`.
- Exact coincidence with `MinimalSurface.graphFlux`, `MinimalSurface.minimalGraphOp`, and `MinimalSurface.IsMinimalGraphOn` when `℘ ≡ 1` (`wpMinimalGraphFlux_one`, `wpMinimalGraphOp_one`, `isWpMinimalGraphOn_one_iff`).
- Exact conformal pullback identity `Complex.div_wpMinimalGraphFlux_comp_eq_laplacian`: `(div X_℘(u))(repr (f z)) * |J_f(z)| = Δ(u ∘ repr ∘ f)(z)`.
2. **Conformal minimal immersion factor, unit normal `\eqref{nn}`, and Gaussian curvature `\eqref{curva}`–`\eqref{kal}`**:
- `Complex.wpConformalImmersionFactor` (`λ = ℘(f)^2 * (‖∂_z f‖ + ‖∂_{\bar z} f‖)^2`), `Complex.wpMinimalUnitNormalHoriz`, `Complex.wpMinimalUnitNormalVert` (`\eqref{nn}`), unit norm and tangent-plane orthogonality (`wpMinimalUnitNormal_norm_sq`, `wpMinimalUnitNormal_orthogonal`), and exact curvature formulas (`wpMinimalCurvature_eq_curva`, `wpMinimalCurvature_eq_kal`).

**Main declarations**

- `Complex.wpMinimalGraphFlux`, `Complex.wpMinimalGraphFluxCoord`, `Complex.wpMinimalGraphOp`, `Complex.IsWpMinimalGraphOn`, `Complex.isWpMinimalGraphOn_one_iff`, `Complex.div_wpMinimalGraphFlux_eq_of_contDiffAt`, `Complex.div_wpMinimalGraphFlux_comp_eq_laplacian`.
- `Complex.wpConformalImmersionFactor`, `Complex.wpMinimalUnitNormalHoriz`, `Complex.wpMinimalUnitNormalVert`, `Complex.wpMinimalUnitNormal_norm_sq`, `Complex.wpMinimalUnitNormal_orthogonal`, `Complex.wpMinimalCurvature_eq_curva`, `Complex.wpMinimalCurvature_eq_kal`.

**Sources**: [Giaquinta & Martinazzi 2012](https://doi.org/10.1007/978-88-7642-443-4), *An Introduction to the Regularity Theory for Elliptic Systems, Harmonic Maps and Minimal Graphs*; [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Schoen & Yau 1978](https://doi.org/10.1007/bf01403164), *On univalent harmonic maps between surfaces*


