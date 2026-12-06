# Covering

Area `PaperLib.MeasureTheory.Covering` of DeepMind's PaperLib: 29 modules, 999 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ApproximateContinuity` | 64 | Approximate Limits, Lusin–Menchoff Approximate Continuity, and Closed-Ball Lebesgue Points |
| `ApproximateDiff` | 7 | Approximate Differentiability, Chain Rule, Inverse Derivative, and Examples |
| `ApproximateDiff/Basic` | 21 | Approximate Differentiability: Definitions, Characterization, and Whitney Jets |
| `ApproximateDiff/FedererArea` | 14 | Federer's Area Formula and Lusin Condition (N) |
| `ApproximateDiff/WhitneyLusin` | 10 | Whitney's $C^1$ Approximation Theorem and Lusin Metric Completeness |
| `AsymptoticallyDoubling` | 42 | Asymptotically Doubling Measures, Closed Decompositions, and Lebesgue Density |
| `BesicovitchDifferentiation` | 39 | Besicovitch Ball Families, $\sigma$-Finite-Dimensional Metrics, and Preiss's Theorem |
| `ClosedBallAverage` | 35 | Closed-Ball Integral Averages, Differentiation, and $L^p$ Structure |
| `ClosedBallMaximal` | 39 | Closed-Ball Maximal Operators and Universal Besicovitch Maximal Inequalities |
| `DensityTopology` | 85 | Essential Closure, Closed-Ball Lebesgue Density Spaces, and the Density Topology |
| `DiscAveraging` | 22 | Open-Ball Besicovitch Bounds and Planar Disc Averaging |
| `DoublingMetricMeasure` | 60 | Borel-Regular and Globally Doubling Metric Measure Spaces |
| `HalfBallBesicovitch` | 3 | Half-Ball Besicovitch Covering and Measure Extraction in Normed Spaces |
| `IntervalSubcover` | 33 | Multiplicity-Two Interval Coverings and Quadratic Norm Sublevel Ratios |
| `LocalDoublingDensity` | 25 | Locally Doubling Measures and the Full-Measure Local Density Criterion |
| `OuterDensity` | 13 | Outer Regularity and the Beresnevich–Dickinson–Velani Lebesgue Density Criterion |
| `Quasiadditive` | 47 | Quasiadditive Set Functions and Ball Differentiation |
| `RectangleUbiquity` | 41 | Local Ubiquity of Axis-Aligned Rectangles and Full-Measure Limsup Theorems |
| `ScaleLoci` | 30 | Semicontinuity of Ball Measures and Borel Complexity of Volume-Growth Loci |
| `StrongDifferentiation/Defs` | 103 | Planar Axis-Parallel Rectangles, Differentiation Bases, Oscillation, and Zygmund Spaces |
| `StrongDifferentiation/IteratedMaximal` | 33 | Iterated Maximal Operators and the Zygmund `L(1 + log⁺ L)` Weak-Type Estimate |
| `StrongDifferentiation/SaksDivergence` | 21 | Bohr–Saks Hyperbolic Rectangle Fans and Saks's Divergence Theorem |
| `StrongDifferentiation/ZygmundDifferentiation` | 10 | Jessen–Marcinkiewicz–Zygmund Strong Differentiation and Planar Lebesgue Density |
| `SubspaceBallCovering` | 13 | Volumetric Ball Covering Bounds in Finite-Dimensional Normed Spaces and Subspaces |
| `ThinSet` | 49 | Thin and Fat Sets for Doubling Measures, Offset-Ball Vitali Nullity, and Porosity |
| `UltrametricVitali` | 38 | Ultrametric Vitali Covering, Non-Archimedean Differentiation, and Satellite Obstructions |
| `VariableRadius` | 18 | Variable-Radius Cupini–Fornaro Covering Theorem |
| `VitaliLebesgueDensity` | 44 | Symmetric Vitali Covering and Lebesgue Density for Outer Measures |
| `VolumetricCovering` | 40 | Volumetric Covering Bounds, Space-Form Volume Factors, and Hyperbolic Plane Area |

### Approximate Limits, Lusin–Menchoff Approximate Continuity, and Closed-Ball Lebesgue Points

`PaperLib.MeasureTheory.Covering.ApproximateContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ApproximateContinuity.lean) · 64 public theorems · 6 definitions · 1,005 lines

Let `(X, d)` be a pseudometric space equipped with a `σ`-algebra and a measure `μ`. A map `f : X → Y` into a topological space `Y` has **approximate limit** `y` at `x` (`MeasureTheory.HasApproxLimitAt μ f x y`) when every `V ∈ 𝓝 y` satisfies `x ∈ TauCeti.essentialExterior μ {z : X | f z ∉ V}`, and is **approximately continuous** at `x` (`MeasureTheory.IsApproxContinuousAt μ f x`) when it has approximate limit `f x` at `x`. For `f : X → E` into a seminormed additive commutative group `E`, `x : X` is a **closed-ball Lebesgue point** (`MeasureTheory.IsClosedBallLebesguePoint μ f x`) when `⨍⁻ z in closedBall x r, ‖f z - f x‖ₑ ∂μ → 0` as `r → 0⁺`.

**Main declarations**

- `MeasureTheory.HasApproxLimitAt`, `MeasureTheory.IsApproxContinuousAt`, `MeasureTheory.approxContLocus`, `MeasureTheory.IsClosedBallLebesguePoint`, `MeasureTheory.isClosedBallLebesguePoint_iff_tendsto_average_norm_sub`.
- `MeasureTheory.HasApproxLimitAt.unique`, `MeasureTheory.HasApproxLimitAt.congr_ae_nhds`, `ContinuousAt.isApproxContinuousAt`, `ContinuousAt.comp_hasApproxLimitAt`, `MeasureTheory.hasApproxLimitAt_prodMk_iff`, `MeasureTheory.isApproxContinuousAt_iff_exists_essentialInterior_nhds`, `MeasureTheory.forall_essentialInterior_preimage_iff`.
- `MeasureTheory.ae_isApproxContinuousAt_of_essentialInterior_ae_eq`, `Besicovitch.ae_isApproxContinuousAt`, `IsUnifLocDoublingMeasure.ae_isApproxContinuousAt`, `MeasureTheory.IsClosedBallLebesguePoint.isApproxContinuousAt`, `MeasureTheory.IsApproxContinuousAt.isClosedBallLebesguePoint_of_ae_norm_le`, `MeasureTheory.dyadicSpikeFun`, `MeasureTheory.isApproxContinuousAt_dyadicSpikeFun_zero`, `MeasureTheory.not_isClosedBallLebesguePoint_dyadicSpikeFun_zero`.

**Literature-linked results**

- *theorem, close match* — Approximate limits, approximate-continuity locus, algebraic stability, essential-interior characterizations, and Lusin-Menchoff almost-everywhere approximate continuity. (51 declarations; Federer 1996; Goffman, Neugebauer & Nishiura 1961; Evans & Gariepy 2015)
- *theorem, close match* — Closed-ball Lebesgue points, comparison with approximate continuity under essential boundedness, and the dyadic spike counterexample. (13 declarations; Federer 1996; Evans & Gariepy 2015; Stein 1970)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Goffman, Neugebauer & Nishiura 1961](https://doi.org/10.1215/s0012-7094-61-02847-2), *Density topology and approximate continuity*; [Stein 1970](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions (PMS-30)*


### Approximate Differentiability, Chain Rule, Inverse Derivative, and Examples

`PaperLib.MeasureTheory.Covering.ApproximateDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ApproximateDiff.lean) · 7 public theorems · 0 definitions · 568 lines

This umbrella module re-exports the core theory of approximate differentiability (`MeasureTheory.Covering.ApproximateDiff.Basic`), Whitney's $C^1$ approximation theorem and Lusin metric completeness (`MeasureTheory.Covering.ApproximateDiff.WhitneyLusin`), and Federer's area formula with Lusin condition (N) redefinition (`MeasureTheory.Covering.ApproximateDiff.FedererArea`), and adds:

1. **Chain Rule**: `MeasureTheory.ae_hasApproxDiffAtOn_comp` and `MeasureTheory.ae_approxDeriv_comp`.
2. **Inverse Approximate Derivative**: `OpenPartialHomeomorph.ae_hasApproxDiffAtOn_symm` and `OpenPartialHomeomorph.ae_approxDeriv_symm`.
3. **`[Nontrivial]` Separation Witnesses**:
- `MeasureTheory.exists_hasApproxDiffAt_not_differentiableAt`: an explicit function on any nontrivial finite-dimensional space that is approximately differentiable at `0` with `approxDeriv` zero, yet discontinuous and non-differentiable at `0`.
- `MeasureTheory.not_satisfiesLusinN_cantorFunction`: the Cantor–Lebesgue function is differentiable (hence approximately differentiable) almost everywhere yet fails Lusin's condition (N).

**Main declarations**

- `MeasureTheory.ae_hasApproxDiffAtOn_comp`, `MeasureTheory.ae_approxDeriv_comp`
- `OpenPartialHomeomorph.ae_hasApproxDiffAtOn_symm`, `OpenPartialHomeomorph.ae_approxDeriv_symm`
- `MeasureTheory.exists_hasApproxDiffAt_not_differentiableAt`
- `MeasureTheory.not_satisfiesLusinN_cantorFunction`

**Literature-linked results**

- *theorem, close match* — Almost-everywhere chain rule and inverse derivative formula for approximately differentiable maps. (4 declarations; Federer 1996; Evans & Gariepy 2015)
- *theorem, close match* — Discontinuous approximately differentiable witness and failure of Lusin's condition (N) for the Cantor-Lebesgue function. (3 declarations; Federer 1996; Bogachev 2007)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Approximate Differentiability: Definitions, Characterization, and Whitney Jets

`PaperLib.MeasureTheory.Covering.ApproximateDiff.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ApproximateDiff/Basic.lean) · 21 public theorems · 3 definitions · 1,131 lines

Flags: 1 formalization caveat

This module develops the foundational theory of approximate differentiability on finite-dimensional spaces and Euclidean space `EuclideanSpace ℝ (Fin n)` with values in a normed space `F`:

1. **Definitions and basic calculus**: `MeasureTheory.HasApproxDiffAtOn`, `MeasureTheory.HasApproxDiffAt`, `MeasureTheory.approxDeriv`, uniqueness at Lebesgue density points (`MeasureTheory.HasApproxDiffAtOn.unique`), and approximate continuity (`MeasureTheory.HasApproxDiffAtOn.isApproxContinuousAt`).
2. **Characterization and Agreement**: `MeasureTheory.hasApproxDiffAtOn_iff_exists_essentialInterior_tendsto`, `MeasureTheory.ae_hasApproxDiffAtOn_of_eqOn`, and `MeasureTheory.ae_approxDeriv_eq_of_eqOn`.
3. **Measurability and compact Whitney jets**: `MeasureTheory.aestronglyMeasurable_approxDeriv` and `MeasureTheory.exists_isCompact_whitneyJet_of_ae_hasApproxDiffAtOn`.

**Main declarations**

- `MeasureTheory.HasApproxDiffAtOn`, `MeasureTheory.HasApproxDiffAt`, `MeasureTheory.approxDeriv`
- `MeasureTheory.hasApproxDiffAtOn_iff_exists_essentialInterior_tendsto`
- `MeasureTheory.ae_hasApproxDiffAtOn_of_eqOn`, `MeasureTheory.ae_approxDeriv_eq_of_eqOn`
- `MeasureTheory.aestronglyMeasurable_approxDeriv`
- `MeasureTheory.exists_isCompact_whitneyJet_of_ae_hasApproxDiffAtOn`

**Literature-linked results**

- *theorem, close match* — Strong measurability of the approximate derivative and extraction of compact Whitney 1-jets from almost-everywhere approximate differentiability. (2 declarations; Federer 1996; Whitney 1951; Evans & Gariepy 2015)
- *theorem, close match* — Approximate differentiability on subsets and globally, totalized approximate derivative, uniqueness, approximate continuity, and agreement on measurable sets. (19 declarations; Federer 1996; Evans & Gariepy 2015)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Whitney 1951](https://doi.org/10.2140/pjm.1951.1.143), *On totally differentiable and smooth functions*


### Federer's Area Formula and Lusin Condition (N)

`PaperLib.MeasureTheory.Covering.ApproximateDiff.FedererArea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ApproximateDiff/FedererArea.lean) · 14 public theorems · 1 definitions · 966 lines

This module proves Federer's area / change-of-variables formula and the null-set redefinition theorem for maps failing Lusin's condition (N):

1. **Lusin condition (N)**: `MeasureTheory.SatisfiesLusinN` and its invariance under `DifferentiableOn` maps (`DifferentiableOn.satisfiesLusinN`).
2. **Countable `C¹`-injective exhaustion**: an a.e. approximately differentiable map `Φ : EuclideanSpace ℝ (Fin n) → EuclideanSpace ℝ (Fin n)` on an open set `U` decomposes `U` into countably many pairwise disjoint Borel sets `A p` on each of which `Φ` agrees with an injective `C¹` map, a Borel singular set `U_sing` on which `approxDeriv Φ U = 0` det and `volume (Φ '' U_sing) = 0`, and a Lebesgue-null set `Z`.
3. **Federer's Area Formula**: both the `ℝ≥0∞`-valued `lintegral` version (`MeasureTheory.lintegral_comp_mul_abs_det_approxDeriv_eq_lintegral_mul_encard`) and the Bochner `IntegrableOn` / `integral` versions (`MeasureTheory.integrableOn_abs_det_approxDeriv_smul_iff`, `MeasureTheory.integral_comp_abs_det_approxDeriv_smul_eq_integral_encard_toReal_smul`), plus null-set redefinition (`MeasureTheory.exists_null_redefine_satisfiesLusinN`).

**Main declarations**

- `MeasureTheory.SatisfiesLusinN`
- `MeasureTheory.lintegral_comp_mul_abs_det_approxDeriv_eq_lintegral_mul_encard`
- `MeasureTheory.integrableOn_abs_det_approxDeriv_smul_iff`
- `MeasureTheory.integral_comp_abs_det_approxDeriv_smul_eq_integral_encard_toReal_smul`
- `MeasureTheory.exists_null_redefine_satisfiesLusinN`

**Literature-linked results**

- *theorem, close match* — Lusin's condition (N), countable C^1-injective Borel decomposition of a.e. approximately differentiable maps, and null-set redefinition to enforce Lusin (N). (8 declarations; Federer 1996; Evans & Gariepy 2015)
- *theorem, exact match* — Locality of approximate derivatives and Federer's area formula in lintegral and Bochner-integral forms. (6 declarations; Federer 1996; Evans & Gariepy 2015)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Whitney's $C^1$ Approximation Theorem and Lusin Metric Completeness

`PaperLib.MeasureTheory.Covering.ApproximateDiff.WhitneyLusin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ApproximateDiff/WhitneyLusin.lean) · 10 public theorems · 1 definitions · 1,329 lines

Flags: 1 formalization caveat

This module proves:

1. **Whitney's $C^1$ Extension Theorem** (`MeasureTheory.exists_contDiff_eqOn_of_whitneyJet`) on compact subsets of `EuclideanSpace ℝ (Fin n)` via a Whitney dyadic decomposition and smooth lattice partition of unity (`TauCeti.latticeBump`).
2. **Whitney's $C^1$ Approximation Theorem** under standard Lean axioms (`MeasureTheory.ae_hasApproxDiffAtOn_iff_forall_exists_contDiff_measure_lt`): an a.e. strongly measurable map `f : EuclideanSpace ℝ (Fin n) → F` on an open set `U` is approximately differentiable a.e. on `U` iff for every `ε > 0` there exists `g ∈ C¹` agreeing with `f` off a subset of `U` of measure `< ε`.
3. **Lusin Metric Completeness**: the Lusin distance `MeasureTheory.lusinDist` on a measurable set of finite measure is complete, and every Cauchy sequence admits a subsequence eventually constant outside a null set.

**Main declarations**

- `MeasureTheory.exists_contDiff_eqOn_of_whitneyJet`
- `MeasureTheory.exists_isCompact_contDiff_eqOn_of_ae_hasApproxDiffAtOn`
- `MeasureTheory.ae_hasApproxDiffAtOn_iff_forall_exists_contDiff_measure_lt`
- `MeasureTheory.lusinDist`, `MeasureTheory.tendsto_lusinDist_of_cauchy`

**Literature-linked results**

- *theorem, exact match* — Whitney's C^1 extension theorem from compact Whitney jets and Whitney's C^1 Lusin-approximation characterization of a.e. approximate differentiability. (3 declarations; Whitney 1934; Whitney 1951; Federer 1996)
- *theorem, close match* — Lusin disagreement distance on finite-measure sets and Cauchy completeness modulo null sets. (7 declarations; Federer 1996; Bogachev 2007)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Stein 1970](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions (PMS-30)*; [Whitney 1934](https://doi.org/10.1090/s0002-9947-1934-1501735-3), *Analytic extensions of differentiable functions defined in closed sets*; [Whitney 1951](https://doi.org/10.2140/pjm.1951.1.143), *On totally differentiable and smooth functions*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Asymptotically Doubling Measures, Closed Decompositions, and Lebesgue Density

`PaperLib.MeasureTheory.Covering.AsymptoticallyDoubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/AsymptoticallyDoubling.lean) · 42 public theorems · 2 definitions · 1,198 lines

Builds on `MeasureTheory.IsAsymptoticallyDoubling` from `PaperLib.MeasureTheory.Geometric.MetricDensity` and the semicontinuity / Borel scale-locus theory in `PaperLib.MeasureTheory.Covering.ScaleLoci` to establish:

- Unconditional pointwise characterization of `limsup μ(closedBall x (2*r)) / μ(closedBall x r) < ⊤` and the locally-finite conull-support bridge to `IsAsymptoticallyDoubling`.
- Bridges from `IsDoublingMeasureWith`, `IsDoublingMeasure`, `IsUnifLocDoublingMeasure`, `IsLocallyDoublingOn`, `IsAhlforsRegularUpTo`, `IsUnifLocAhlforsRegularOn`, pointwise `s`-density along `(2r)^s`, and finite Hausdorff-measure restrictions `μH[s].restrict E`.
- Automatic separability of `μ.support` for Borel measures finite on closed balls, and the monotone countable closed locally doubling decomposition `doublingDecomposition`.
- Quantitative local covering number bounds (`≤ M^4`, `≤ M^{4k}`, `≤ M^{4 ⌈-log₂ ε⌉₊}`).
- Closed-ball Lebesgue density theorem for arbitrary (possibly non-measurable) sets `S ⊆ X` (without separability or inner-regularity hypotheses on `X`), dual zero-density and indicator forms, necessity of conull support, and separating concrete witnesses on `ℝ`.

**Main declarations**

- **Characterizations and bridges**: `MeasureTheory.limsup_closedBall_div_lt_top_iff`, `MeasureTheory.isAsymptoticallyDoubling_iff_ae_exists`, `MeasureTheory.IsAsymptoticallyDoubling.measure_compl_support`, `MeasureTheory.isAsymptoticallyDoubling_iff_ae_limsup_closedBall_div_lt_top`, `MeasureTheory.isAsymptoticallyDoubling_zero`, `MeasureTheory.IsAsymptoticallyDoubling.smul`, `MeasureTheory.IsDoublingMeasureWith.isAsymptoticallyDoubling`, `MeasureTheory.IsDoublingMeasure.isAsymptoticallyDoubling`, `MeasureTheory.IsUnifLocDoublingMeasure.isAsymptoticallyDoubling`, `MeasureTheory.IsLocallyDoublingOn.isAsymptoticallyDoubling`, `MeasureTheory.IsAhlforsRegularUpTo.isAsymptoticallyDoubling`, `MeasureTheory.IsUnifLocAhlforsRegularOn.isAsymptoticallyDoubling`, `MeasureTheory.isAsymptoticallyDoubling_of_ae_density_bounds`, `MeasureTheory.ae_limsup_hausdorffMeasure_restrict_closedBall_div_le_one`, `MeasureTheory.isAsymptoticallyDoubling_hausdorffMeasure_restrict`.
- **Support and decomposition**: `MeasureTheory.separableSpace_support_of_finite_closedBall`, `MeasureTheory.doublingDecomposition` (`_def`, `mem_`, `isClosed_`, `monotone_`, `measure_closedBall_bounds_of_mem_`, `measure_support_diff_iUnion_`, `measure_compl_iUnion_`).
- **Covering bounds**: `MeasureTheory.one_le_of_local_doubling_on`, `MeasureTheory.exists_finset_cover_closedBall_half`, `MeasureTheory.exists_finset_cover_closedBall_two_pow`, `MeasureTheory.exists_finset_cover_closedBall_mul`.
- **Lebesgue density and witnesses**: `MeasureTheory.ae_tendsto_closedBall_density`, `MeasureTheory.ae_tendsto_closedBall_density_restrict`, `MeasureTheory.ae_tendsto_closedBall_density_zero`, `MeasureTheory.ae_tendsto_closedBall_density_indicator`, `MeasureTheory.ae_tendsto_closedBall_density_of_separableSpace`, `MeasureTheory.ae_tendsto_closedBall_density_of_innerRegular`, `MeasureTheory.measure_compl_support_eq_zero_of_ae_tendsto_closedBall_div`, `MeasureTheory.isAsymptoticallyDoubling_volume_real`, `MeasureTheory.ae_tendsto_closedBall_density_volume_real`, `MeasureTheory.isAsymptoticallyDoubling_dirac`, `MeasureTheory.factorialAtomicMeasureReal` (`_def`, `isFiniteMeasure_`, `isAsymptoticallyDoubling_`, `not_isLocallyDoublingOn_`, `not_isUnifLocDoublingMeasure_`, `not_isDoublingMeasure_`), `MeasureTheory.exists_isAsymptoticallyDoubling_not_locallyDoubling_real`.

**Literature-linked results**

- *theorem, close match* — Pointwise characterization of asymptotically doubling measures, bridges from doubling/Ahlfors/Hausdorff measures, closed locally doubling decompositions, and factorial atomic counterexamples. (31 declarations; Federer 1996; Mattila 1995; Heinonen 2001)
- *theorem, close match* — Closed-ball Lebesgue density theorem and finite atomic measure properties for asymptotically doubling measures. (11 declarations; Federer 1996; Mattila 1995)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on analysis on metric spaces*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Besicovitch Ball Families, $\sigma$-Finite-Dimensional Metrics, and Preiss's Theorem

`PaperLib.MeasureTheory.Covering.BesicovitchDifferentiation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/BesicovitchDifferentiation.lean) · 39 public theorems · 13 definitions · 1,465 lines

This module develops Besicovitch ball families, finite-dimensional and $\sigma$-finite-dimensional metrics in the sense of Preiss (1981), and Preiss's characterization of Polish metric spaces on which the Lebesgue differentiation theorem for closed-ball integral averages holds for every locally finite Borel measure.

**Main declarations**

- `MeasureTheory.IsBesicovitchFamily` (`_def`, `_iff`, `.lt_dist`, `.injective_centers`, `.comp_injective`, `isBesicovitchFamily_singleton`, `Isometry.isBesicovitchFamily`).
- `MeasureTheory.IsFiniteDimMetricOn` (`_def`, `_iff`, `.mono`, `_empty`, `_subsingleton`, `.finite_and_card_le`, `isFiniteDimMetricOn_iff_fintype`), `MeasureTheory.IsSigmaFiniteDimMetric` (`_def`, `_iff`, `IsFiniteDimMetricOn.isSigmaFiniteDimMetric`).
- `MeasureTheory.ae_tendsto_closedBall_average_of_isSigmaFiniteDimMetric`, `MeasureTheory.isSigmaFiniteDimMetric_of_ae_tendsto_closedBall_indicator`, `MeasureTheory.isSigmaFiniteDimMetric_of_ae_tendsto_closedBall_average`, `MeasureTheory.isSigmaFiniteDimMetric_iff_ae_tendsto_closedBall_average`.
- `MeasureTheory.IsBesicovitchFamily.card_le_of_isEmpty_satelliteConfig`, `MeasureTheory.isFiniteDimMetric_univ_global_of_hasBesicovitchCovering`, `MeasureTheory.isFiniteDimMetric_univ_of_hasBesicovitchCovering`, `MeasureTheory.isSigmaFiniteDimMetric_of_hasBesicovitchCovering`, `MeasureTheory.isFiniteDimMetricOn_univ_real`, `MeasureTheory.isSigmaFiniteDimMetric_real`, `MeasureTheory.isFiniteDimMetricOn_univ_euclidean_fin_two`, `MeasureTheory.isSigmaFiniteDimMetric_euclidean_fin_two`, `MeasureTheory.StarMetricPoint`, `MeasureTheory.isFiniteDimMetricOn_univ_starMetricPoint`, `MeasureTheory.isSigmaFiniteDimMetric_starMetricPoint`, `MeasureTheory.exists_besicovitchFamily_starMetricPoint`, `MeasureTheory.not_exists_global_besicovitch_bound_starMetricPoint`, `MeasureTheory.not_hasBesicovitchCovering_starMetricPoint`.

**Literature-linked results**

- *theorem, close match* — Bridges from Besicovitch covering spaces, Euclidean witnesses, and the countable star metric space separating local sigma-finite-dimensionality from global Besicovitch covering. (15 declarations; Preiss 1983; Besicovitch 1945; Federer 1996)
- *theorem, exact match* — Besicovitch closed-ball families, finite- and sigma-finite-dimensional metrics, and Preiss's equivalence with universal closed-ball Lebesgue differentiation. (25 declarations; Preiss 1983; Federer 1996)

**Sources**: [Preiss 1983](https://zbmath.org/?q=an%3A0502.28002), *Dimension of metrics and differentiation of measures*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Besicovitch 1945](https://doi.org/10.1017/s0305004100022453), *A general form of the covering principle and relative differentiation of additive functions*


### Closed-Ball Integral Averages, Differentiation, and $L^p$ Structure

`PaperLib.MeasureTheory.Covering.ClosedBallAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ClosedBallAverage.lean) · 35 public theorems · 1 definitions · 1,458 lines

Flags: 1 formalization caveat

This module develops the Layer 3 theory of fixed-radius closed-ball integral averages `closedBallAvg μ r f x := ⨍ y in Metric.closedBall x r, f y ∂μ` on metric and pseudometric measure spaces, together with doubling $L^p$ operator bounds, pointwise and $L^p$ approximation as $r \to 0^+$, symmetric-difference continuity of closed-ball measures at points with null spheres, and structural theorems on the Banach space `Lp ℝ p μ`.

**Main declarations**

- `closedBallAvg`, `closedBallAvg_def`, `closedBallAvg_apply`, `closedBallAvg_real_eq`, `closedBallAvg_zero`, `closedBallAvg_const`, `closedBallAvg_congr_ae`, `closedBallAvg_congr_on_closedBall`, `closedBallAvg_add`, `closedBallAvg_sub`, `closedBallAvg_neg`, `closedBallAvg_smul`, `norm_closedBallAvg_le`, `enorm_closedBallAvg_le_setLAverage`, `enorm_closedBallAvg_rpow_le`, `enorm_closedBallAvg_le`, `norm_closedBallAvg_le_eLpNorm`.
- `stronglyMeasurable_closedBallAvg_of_sFinite`, `stronglyMeasurable_closedBallAvg`, `aestronglyMeasurable_closedBallAvg`, `eLpNorm_closedBallAvg_le_of_aestronglyMeasurable`, `eLpNorm_closedBallAvg_le`, `memLp_closedBallAvg`.
- `tendsto_closedBallAvg_of_continuousAt`, `ae_tendsto_closedBallAvg_of_memLp`, `tendsto_eLpNorm_closedBallAvg_sub`.
- `tendsto_measure_symmDiff_closedBall_of_measure_sphere_eq_zero`, `measure_sphere_eq_zero_of_continuousOn_closedBall_measure`, `tendsto_measure_symmDiff_closedBall_of_continuousOn`, `tendsto_measure_closedBall_of_tendsto_symmDiff`, `tendsto_measureReal_closedBall_of_tendsto_symmDiff`.
- `separableSpace_lp_of_isBorelRegular_of_secondCountable`, `separableSpace_lp_of_isDoublingMetricMeasure`, `not_finiteDimensional_lp_of_infinite`.
- `closedBallAvg_indicator_Icc_zero_one_at_half`, `closedBallAvg_indicator_Icc_zero_one_at_two`.

**Literature-linked results**

- *theorem, close match* — Closed-ball integral average operator, Tonelli strong measurability, doubling strong-type (p, p) bounds, and pointwise a.e. and L^p convergence as r -> 0+. (27 declarations; Heinonen 2001; Federer 1996; Stein 1970)
- *theorem, close match* — Symmetric-difference continuity of closed-ball measures at null spheres and separability/infinite-dimensionality of L^p on doubling metric measure spaces. (8 declarations; Heinonen 2001; Bogachev 2007)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on analysis on metric spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Stein 1970](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions (PMS-30)*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Closed-Ball Maximal Operators and Universal Besicovitch Maximal Inequalities

`PaperLib.MeasureTheory.Covering.ClosedBallMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ClosedBallMaximal.lean) · 39 public theorems · 1 definitions · 883 lines

Flags: 1 formalization caveat

On an arbitrary metric measure space `(X, d, μ)` whose measure need not be doubling or translation-invariant, open-ball averages need not agree with closed-ball averages because metric spheres can carry positive singular mass, and open-ball maximal functions need not satisfy measure-independent weak-type `(1, 1)` estimates because Vitali enlargement multiplies ball measures by uncontrollable factors. By contrast, when `(X, d)` admits no Besicovitch satellite configuration of `N + 1` points at parameter `τ > 1`, the centered closed-ball Hardy–Littlewood maximal operator

**Main declarations**

- `MeasureTheory.closedBallMaximalFunction`: the centered closed-ball Hardy–Littlewood maximal operator `x ↦ ⨆ r > 0, ⨍⁻ y in closedBall x r, ‖f y‖ₑ ∂μ`, together with its algebraic and order interface (`closedBallMaximalFunction_def`, `setLAverage_closedBall_le_closedBallMaximalFunction`, `setLIntegral_closedBall_le_measure_mul_closedBallMaximalFunction`, `closedBallMaximalFunction_le`, `lt_closedBallMaximalFunction_iff`, `closedBallMaximalFunction_mono_ae`, `closedBallMaximalFunction_congr_ae`, `closedBallMaximalFunction_enorm`, `closedBallMaximalFunction_zero`, `closedBallMaximalFunction_const`, `closedBallMaximalFunction_le_eLpNormEssSup`, `closedBallMaximalFunction_add_le`, `closedBallMaximalFunction_const_smul`).
- `MeasureTheory.closedBallMaximalFunction_eq_maximalFunction_of_isAddHaarMeasure`, `MeasureTheory.enorm_le_closedBallMaximalFunction_of_tendsto`, `MeasureTheory.ae_enorm_le_closedBallMaximalFunction_of_isUnifLocDoublingMeasure`, `MeasureTheory.ae_enorm_le_closedBallMaximalFunction_of_hasBesicovitchCovering`: agreement with `TauCeti.maximalFunction` for additive Haar measures on finite-dimensional real normed spaces, and pointwise / almost-everywhere Lebesgue lower bounds `‖f x‖ₑ ≤ M_{cb} f x`.
- `MeasureTheory.closedBallMaximalFunction_eq_iSup_rat`, `Measurable.setLIntegral_closedBall`, `Measurable.setLAverage_closedBall`, `MeasureTheory.measurable_closedBallMaximalFunction`, `MeasureTheory.aemeasurable_closedBallMaximalFunction`: reduction of the closed-ball supremum to positive rational radii by outer continuity of finite measures along decreasing closed balls, joint Tonelli measurability of fixed-radius closed-ball integrals and averages, and Borel / almost-everywhere measurability of `closedBallMaximalFunction` when positive-radius closed balls have finite measure.
- `Besicovitch.mul_measure_le_mul_lintegral_of_forall_exists_closedBall`, `Besicovitch.mul_measure_le_mul_lintegral_of_forall_exists_closedBall_self`: two-measure and self-measure radius-bounded Besicovitch covering inequalities with constant `N`.
- `Besicovitch.mul_measure_lt_closedBallMaximalFunction_le`, `Besicovitch.measure_lt_closedBallMaximalFunction_le`, `Besicovitch.exists_mul_measure_lt_closedBallMaximalFunction_le`, `Besicovitch.ae_closedBallMaximalFunction_lt_top`: universal weak-type `(1, 1)` Besicovitch maximal inequalities for arbitrary measures without finiteness assumptions, and almost-everywhere finiteness on `[HasBesicovitchCovering X]`.
- `Besicovitch.lintegral_rpow_closedBallMaximalFunction_le`, `Besicovitch.lintegral_rpow_closedBallMaximalFunction_le_of_aemeasurable_enorm`, `Besicovitch.eLpNorm_closedBallMaximalFunction_le`, `Besicovitch.exists_lintegral_rpow_closedBallMaximalFunction_le`, `Besicovitch.exists_eLpNorm_closedBallMaximalFunction_le`, `Besicovitch.eLpNorm_closedBallMaximalFunction_lt_top`: universal strong-type `(p, p)` Besicovitch maximal inequalities (`1 < p < ∞`) with constant `2 ^ p * p / (p - 1) * N` via operator-level Marcinkiewicz interpolation.
- `MeasureTheory.lintegral_enorm_indicator_Icc_zero_one`, `MeasureTheory.lintegral_closedBallMaximalFunction_indicator_Icc_zero_one_eq_top`, `MeasureTheory.eLpNorm_one_closedBallMaximalFunction_indicator_Icc_zero_one_eq_top`, `MeasureTheory.exists_besicovitch_closedBallMaximalFunction_witness`: non-vacuity witness on `ℝ` showing that `1_{[0, 1]}` has unit `L¹` norm while its closed-ball maximal function has infinite `L¹` integral, demonstrating sharpness of `1 < p`.

**Literature-linked results**

- *theorem, close match* — Universal measure-independent Besicovitch weak-type (1, 1) and Marcinkiewicz strong-type (p, p) inequalities for the centered closed-ball maximal operator. (12 declarations; Besicovitch 1945; Besicovitch 1946; Federer 1996; Mattila 1995)
- *theorem, close match* — Centered closed-ball maximal operator, rational-radius supremum measurability, Haar open-ball equivalence, and L^1 non-integrability sharpness witnesses. (27 declarations; Federer 1996; Stein 1970)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Stein 1970](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions (PMS-30)*; [Besicovitch 1945](https://doi.org/10.1017/s0305004100022453), *A general form of the covering principle and relative differentiation of additive functions*; [Besicovitch 1946](https://doi.org/10.1017/s0305004100022660), *A general form of the covering principle and relative differentiation of additive functions. II*


### Essential Closure, Closed-Ball Lebesgue Density Spaces, and the Density Topology

`PaperLib.MeasureTheory.Covering.DensityTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/DensityTopology.lean) · 85 public theorems · 6 definitions · 1,023 lines

Let `μ` be a measure on a pseudometric space `X`. Complementing `TauCeti.essentialInterior`, `TauCeti.essentialExterior`, and `TauCeti.essentialBoundary`, this module introduces the **essential closure** `MeasureTheory.essentialClosure μ s := (TauCeti.essentialExterior μ s)ᶜ` consisting of all points at which `s` does not have `μ`-density zero along concentric closed balls, records its Kuratowski-type finite union, monotonicity, null-invariance, and boundary-splitting identities, and unifies the Besicovitch and uniformly locally doubling closed-ball Lebesgue density regimes under a single typeclass `MeasureTheory.HasClosedBallLebesgueDensity μ`.

**Main declarations**

- `MeasureTheory.essentialClosure`, `MeasureTheory.essentialClosure_def`, `MeasureTheory.mem_essentialClosure`, `MeasureTheory.essentialClosure_union`, `MeasureTheory.essentialClosure_compl`, `MeasureTheory.essentialClosure_ae_eq`
- `MeasureTheory.HasClosedBallLebesgueDensity`, `MeasureTheory.instHasClosedBallLebesgueDensityOfBesicovitch`, `MeasureTheory.instHasClosedBallLebesgueDensityOfUnifLocDoubling`, `MeasureTheory.not_hasClosedBallLebesgueDensity_count_real`
- `MeasureTheory.IsDensityOpen`, `MeasureTheory.IsOpen.isDensityOpen`, `MeasureTheory.isDensityOpen_sUnion`
- `MeasureTheory.DensitySpace`, `MeasureTheory.toDensitySpace`, `MeasureTheory.ofDensitySpace`, `MeasureTheory.instTopologicalSpaceDensitySpace`, `MeasureTheory.continuous_ofDensitySpace`, `MeasureTheory.isDensityOpen_compl_rat_real`
- `MeasureTheory.isClosed_densitySpace_of_measure_eq_zero`, `MeasureTheory.discreteTopology_subtype_densitySpace_of_measure_eq_zero`, `MeasureTheory.isNowhereDense_densitySpace_iff_measure_eq_zero`, `MeasureTheory.isMeagre_densitySpace_iff_measure_eq_zero`, `MeasureTheory.instBaireSpaceDensitySpace`, `MeasureTheory.isCompact_densitySpace_iff_finite`

**Literature-linked results**

- *theorem, close match* — Essential closure operator, Kuratowski union and boundary-splitting laws, and the unified closed-ball Lebesgue density typeclass. (35 declarations; Federer 1996; Bogachev 2007)
- *theorem, close match* — Density-open sets, the density topology on DensitySpace, Hausdorff/Baire/meagre characterizations, and equivalence of density-compactness with finiteness. (61 declarations; Goffman, Neugebauer & Nishiura 1961; Bogachev 2007)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Goffman, Neugebauer & Nishiura 1961](https://doi.org/10.1215/s0012-7094-61-02847-2), *Density topology and approximate continuity*


### Open-Ball Besicovitch Bounds and Planar Disc Averaging

`PaperLib.MeasureTheory.Covering.DiscAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/DiscAveraging.lean) · 22 public theorems · 2 definitions · 1,140 lines

This file develops two-measure open-ball Besicovitch covering inequalities on general metric spaces and finite-dimensional real normed spaces, together with planar disc-averaging estimates on `ℂ` equipped with normalized Lebesgue measure.

**Main declarations**

- `Besicovitch.measure_le_mul_of_forall_exists_ball`, `Besicovitch.measure_le_multiplicity_mul_of_forall_exists_ball`, `Besicovitch.measure_le_multiplicity_mul_of_forall_exists_ball_one`, `Besicovitch.measureReal_le_multiplicity_mul_of_forall_exists_ball`: two-measure open-ball Besicovitch covering inequalities on bounded sets without requiring uniform upper bounds on the chosen radii, in both `ℝ≥0∞` and `Measure.real` forms.
- `MeasureTheory.unitDiscMeasure`: normalized planar Lebesgue measure `(ENNReal.ofReal Real.pi)⁻¹ • volume` on `ℂ`, together with `unitDiscMeasure_def`, `unitDiscMeasure_apply`, `unitDiscMeasure_ball`, `unitDiscMeasure_closedBall`, `unitDiscMeasure_ball_zero_one`, `isLocallyFiniteMeasure_unitDiscMeasure`, `isFiniteMeasure_unitDiscMeasure_restrict_ball`, and `isProbabilityMeasure_unitDiscMeasure_ball`.
- `MeasureTheory.exists_exceptional_set_unitDisc_le_of_forall_ball_le`, `MeasureTheory.exists_exceptional_set_unitDisc_le_six_of_forall_ball_le`: the planar disc averaging lemma transferring local disc inequalities `μ₂ (ball x r) ≤ μ₁ (ball x r)` off a measurable exceptional set `S` to global mass control off a controlled measurable exceptional set `E ⊆ ball 0 1`, without `[SigmaFinite]` hypotheses on `μ₁` or `μ₂`.
- `MeasureTheory.discBadLocus`, `MeasureTheory.discBadLocus_def`, `MeasureTheory.mem_discBadLocus_iff`, `MeasureTheory.discBadLocus_subset`, `MeasureTheory.measurableSet_discBadLocus`: the bad locus of points `x ∈ ball 0 1` whose `r / 2`-ball intersected with `ball 0 (1 - r)` lies inside `S`.
- `MeasureTheory.measure_diff_discBadLocus_le`, `MeasureTheory.exists_const_measure_diff_discBadLocus_le`, `MeasureTheory.exists_exceptional_set_diff_discBadLocus_le`, `MeasureTheory.exists_const_exceptional_set_diff_discBadLocus_le`: the combined Besicovitch and disc-averaging theorem with shared bad locus `discBadLocus S r`, with explicit universal constants `16 * Besicovitch.multiplicity ℂ` and `9 * Besicovitch.multiplicity ℂ + 1`.
- `MeasureTheory.exists_discAveraging_witness_empty`, `MeasureTheory.exists_discAveraging_witness_ball`, `MeasureTheory.exists_mem_discBadLocus_and_not`: concrete non-vacuity and non-tautology witnesses on `ℂ` with `unitDiscMeasure`.

**Literature-linked results**

- *theorem, close match* — Two-measure open-ball Besicovitch covering inequalities on bounded sets without uniform radius bounds. (4 declarations; Besicovitch 1945; Mattila 1995; Federer 1996)
- *theorem, broader than source* — Normalized planar unit-disc Lebesgue measure, Fubini-Tonelli disc averaging, and bad-locus exceptional-set measure bounds. (21 declarations; Mattila 1995; Federer 1996; Rudin 1987)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; Rudin 1987, *Real and Complex Analysis*; [Besicovitch 1945](https://doi.org/10.1017/s0305004100022453), *A general form of the covering principle and relative differentiation of additive functions*


### Borel-Regular and Globally Doubling Metric Measure Spaces

`PaperLib.MeasureTheory.Covering.DoublingMetricMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/DoublingMetricMeasure.lean) · 60 public theorems · 3 definitions · 912 lines

This module develops two canonical Layer 3 measure-theoretic interfaces on pseudometric spaces: Borel-regular metric measure spaces (`MeasureTheory.IsBorelRegularMetricMeasure`), where every subset has a Borel superset of equal measure and every open ball of positive radius has strictly positive finite measure; and globally closed-ball doubling metric measure spaces (`MeasureTheory.IsDoublingMetricMeasureWith` and `MeasureTheory.IsDoublingMetricMeasure`), where every closed ball of positive radius has strictly positive finite measure and satisfies the uniform global doubling inequality $\mu(\overline{B}(x, 2r)) \le \gamma\,\mu(\overline{B}(x, r))$ for a constant $\gamma \ge 1$.

**Main declarations**

- `IsBorelRegularMetricMeasure`, `isBorelRegularMetricMeasure_iff`, `IsBorelRegularMetricMeasure.toIsOpenPosMeasure`, `IsBorelRegularMetricMeasure.toIsLocallyFiniteMeasure`, `IsBorelRegularMetricMeasure.measure_ball_pos`, `IsBorelRegularMetricMeasure.measure_ball_lt_top`, `IsBorelRegularMetricMeasure.measure_closedBall_pos`, `IsBorelRegularMetricMeasure.measure_closedBall_lt_top`, `isBorelRegularMetricMeasure_of_borelSpace`, `IsBorelRegularMetricMeasure.exists_borel_ae_eq_of_measure_ne_top`, `IsBorelRegularMetricMeasure.exists_borel_superset_ae_eq`, `IsBorelRegularMetricMeasure.exists_borel_ae_eq`.
- `IsDoublingMetricMeasureWith`, `isDoublingMetricMeasureWith_def`, `isDoublingMetricMeasureWith_iff`, `IsDoublingMetricMeasure`, `isDoublingMetricMeasure_iff`, `IsDoublingMetricMeasureWith.isDoublingMetricMeasure`, `IsDoublingMetricMeasureWith.mono`, `IsDoublingMetricMeasureWith.measure_closedBall_two_pow_mul_le`, `IsDoublingMetricMeasureWith.measureReal_closedBall_two_pow_mul_le`, `IsDoublingMetricMeasureWith.measure_closedBall_le_of_dist_le`, `IsDoublingMetricMeasureWith.measureReal_closedBall_le_of_dist_le`, `IsDoublingMetricMeasureWith.exists_pos_le_measureReal_closedBall_of_isBounded`, `IsDoublingMetricMeasureWith.sInf_measureReal_closedBall_pos_of_isBounded`.
- `IsDoublingMetricMeasureWith.metric_isDoublingWith`, `IsDoublingMetricMeasure.toMetricIsDoubling`, `IsDoublingMetricMeasure.toSeparableSpace`, `IsDoublingMetricMeasure.toSecondCountableTopology`, `IsDoublingMetricMeasure.toProperSpace`, `IsDoublingMetricMeasure.toSigmaFinite`, `IsDoublingMetricMeasure.toIsUnifLocDoublingMeasure`, `IsDoublingMetricMeasure.toIsOpenPosMeasure`, `IsDoublingMetricMeasure.toIsLocallyFiniteMeasure`, `IsDoublingMetricMeasure.toIsBorelRegularMetricMeasure`.
- `isBorelRegularMetricMeasure_of_isAddHaarMeasure`, `isDoublingMetricMeasureWith_of_isAddHaarMeasure`, `isDoublingMetricMeasure_of_isAddHaarMeasure`, `isBorelRegularMetricMeasure_real_volume`, `isDoublingMetricMeasureWith_real_volume`, `isDoublingMetricMeasure_real_volume`, `isBorelRegularMetricMeasure_euclidean_volume`, `isDoublingMetricMeasureWith_euclidean_volume`, `isDoublingMetricMeasure_euclidean_volume`, `not_isBorelRegularMetricMeasure_zero`, `not_isDoublingMetricMeasure_zero`, `isFiniteMeasure_factorial_atomic_real`, `not_isDoublingMetricMeasure_factorial_atomic_real`.

**Literature-linked results**

- *theorem, close match* — Borel-regular metric measure spaces with positive finite open balls and Borel-hull measure approximations. (20 declarations; Federer 1996; Mattila 1995)
- *theorem, close match* — Globally doubling metric measure spaces, multi-scale dyadic bounds, metric-doubling/separability/properness implications, and Haar/atomic witnesses. (46 declarations; Heinonen 2001; Ambrosio 2002; Federer 1996)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on analysis on metric spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Ambrosio 2002](https://doi.org/10.1023/a:1016548402502), *Fine Properties of Sets of Finite Perimeter in Doubling Metric Measure Spaces*


### Half-Ball Besicovitch Covering and Measure Extraction in Normed Spaces

`PaperLib.MeasureTheory.Covering.HalfBallBesicovitch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/HalfBallBesicovitch.lean) · 3 public theorems · 1 definitions · 707 lines

This module establishes a compactness packing bound and a finite-dimensional Besicovitch-type covering and coloring theorem for families of closed balls in an arbitrary finite-dimensional real normed space `E` whose half-radius balls cover a target set, together with a single-round finite pairwise-disjoint measure-extraction principle for `limsup` families of half-balls under an arbitrary finite Borel measure `μ`. Unlike Vitali covering arguments, the covering constant depends only on the geometry of `E` and requires no doubling hypothesis on `μ`. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.MeasureTheory.exists_card_le_of_pairwise_dist_ge`: compactness packing bound for `(δ * ρ)`-separated finite subsets of a closed ball of radius `R * ρ` in `E`.
- `PaperLib.MeasureTheory.exists_halfBall_besicovitch_coloring_const`: finite half-ball Besicovitch extraction and `K`-coloring with a constant `K ≥ 1` depending only on `E`.
- `PaperLib.MeasureTheory.exists_finset_pairwiseDisjoint_closedBall_measure_ge`: single-round extraction of finitely many pairwise disjoint closed balls inside an open set `U` capturing at least a `1 / (2 * K)` fraction of `μ U` from a `μ`-almost-everywhere half-ball `limsup` cover.

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Daviaud 2025](https://doi.org/10.1016/j.aim.2025.110304), *A dimensional mass transference principle for Borel probability measures and applications*


### Multiplicity-Two Interval Coverings and Quadratic Norm Sublevel Ratios

`PaperLib.MeasureTheory.Covering.IntervalSubcover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/IntervalSubcover.lean) · 33 public theorems · 5 definitions · 750 lines

Flags: 2 formalization caveats

This module develops two pieces of one-dimensional real-variable covering geometry in Lean with standard axioms:

1. **Multiplicity-two interval subcover pruning and measure-ratio transfer**: On any `[LinearOrder α]`, every finite family of closed intervals `Set.Icc (l i) (u i)` or open intervals `Set.Ioo (l i) (u i)` admits a subfamily with the exact same union and pointwise covering multiplicity at most `2`. Combined with a general `lintegral` multiplicity bound and inner regularity of Lebesgue measure on `ℝ`, any (possibly uncountable) open-interval cover of measurable `E ⊆ ℝ` with local ratios `volume.real (E ∩ I_i) ≤ c * volume.real (D ∩ I_i)` transfers to `volume.real E ≤ 2 * c * volume.real D` (and `2 * c * (b - a)` on `Set.Icc a b`).
2. **Quadratic norm sublevel intervals and endpoint ratio bounds**: In any real inner product space `E`, `quadSublevelClosed x y t R` and `quadSublevelOpen x y t r` are governed by `quadDiscriminant x y C`, `quadLeftRoot x y t C`, and `quadRightRoot x y t C`. For `y ≠ 0`, they coincide with `Set.Icc` and `Set.Ioo` between the roots, have Lebesgue measure at most `2 * C / ‖y‖`, and satisfy non-strict and strict endpoint-intersection measure ratio bounds whenever an endpoint of the outer interval lies in `Set.Icc a b`.
3. **Sharpness and non-vacuity witnesses**: A three-interval cover pruned to multiplicity `≤ 2`, a two-interval sharpness witness refuting multiplicity `1` on `[0, 3]`, and a `EuclideanSpace ℝ (Fin 2)` quadratic sublevel witness.

**Main declarations**

- `MeasureTheory.exists_subset_biUnion_eq_and_card_le_two_Icc`, `MeasureTheory.exists_subset_biUnion_eq_and_card_le_two_Ioo`
- `MeasureTheory.sum_measure_inter_le_mul`, `MeasureTheory.sum_measureReal_inter_Ioo_le_two_mul`, `MeasureTheory.sum_measureReal_inter_Icc_le_two_mul_of_Ioo`, `MeasureTheory.sum_measureReal_inter_Icc_le_two_mul`
- `MeasureTheory.measure_le_two_mul_of_forall_mem_Ioo_cover_Ioo`, `MeasureTheory.measureReal_le_two_mul_of_forall_mem_Ioo_cover`, `MeasureTheory.measureReal_le_two_mul_of_forall_mem_Ioo_cover_Ioo`, `MeasureTheory.measureReal_le_two_mul_sub_of_forall_mem_Ioo_cover`, `MeasureTheory.measureReal_le_two_mul_sub_of_forall_mem_Ioo_cover_Ioo`
- `MeasureTheory.quadSublevelClosed`, `MeasureTheory.quadSublevelOpen`, `MeasureTheory.quadDiscriminant`, `MeasureTheory.quadLeftRoot`, `MeasureTheory.quadRightRoot`
- `MeasureTheory.quadDiscriminant_zero_nonpos`, `MeasureTheory.quadDiscriminant_eq_add`, `MeasureTheory.quadSublevelClosed_eq_Icc`, `MeasureTheory.quadRightRoot_sub_quadLeftRoot`, `MeasureTheory.quadLeftRoot_le_quadRightRoot`, `MeasureTheory.quadRightRoot_sub_quadLeftRoot_le`, `MeasureTheory.measureReal_quadSublevelClosed_le`, `MeasureTheory.measureReal_quadSublevelClosed_le_of_le_norm`, `MeasureTheory.quadSublevelOpen_eq_Ioo`, `MeasureTheory.mem_quadSublevelOpen_self_and_discriminant_pos`
- `MeasureTheory.measureReal_quadSublevelOpen_inter_Icc_le`, `MeasureTheory.measureReal_quadSublevelOpen_inter_Icc_lt`
- `MeasureTheory.exists_intervalSubcover_three_pruned_witness`, `MeasureTheory.not_exists_intervalSubcover_card_le_one_witness`, `MeasureTheory.exists_quadSublevel_euclidean_fin_two_witness`

**Literature-linked results**

- *theorem, close match* — Multiplicity-two pruning of finite closed/open interval covers on linear orders and factor-two Lebesgue measure-ratio transfer on R. (13 declarations; Mattila 1995; Stein 1970; Grafakos 2014)
- *theorem, broader than source* — Quadratic norm sublevel intervals along affine lines in real inner product spaces, discriminant/root formulas, and endpoint intersection measure bounds. (20 declarations; Mattila 1995; Stein 1970)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Stein 1970](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions (PMS-30)*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Locally Doubling Measures and the Full-Measure Local Density Criterion

`PaperLib.MeasureTheory.Covering.LocalDoublingDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/LocalDoublingDensity.lean) · 25 public theorems · 1 definitions · 590 lines

Locally doubling measures on a subset `K` of a pseudometric space `X` (`MeasureTheory.IsLocallyDoublingOn μ K`), bridges from Ahlfors regularity, Mathlib's `IsUnifLocDoublingMeasure`, and real-valued measures `μ.real`, and the Vitali `5r`-covering full-measure local density criterion: if a finite Borel measure `μ` on a separable pseudometric space is locally doubling on `K` and a `μ`-null-measurable set `E` has uniform lower density `c > 0` on small balls around each `x ∈ K`, then `μ (K \ E) = 0` (and `μ E = μ Set.univ`, or `μ E = 1` for probability measures, when `μ Kᶜ = 0`).

**Main declarations**

- `MeasureTheory.IsLocallyDoublingOn`, `MeasureTheory.isLocallyDoublingOn_def`, `MeasureTheory.isLocallyDoublingOn_iff`, `MeasureTheory.IsLocallyDoublingOn.mono_set`, `MeasureTheory.isLocallyDoublingOn_empty`, `MeasureTheory.IsLocallyDoublingOn.ball_two_pow_mul_le`, `MeasureTheory.IsLocallyDoublingOn.ball_five_mul_le`, `MeasureTheory.isLocallyDoublingOn_of_measureReal`
- `MeasureTheory.IsAhlforsRegularUpTo.isLocallyDoublingOn`, `MeasureTheory.IsUnifLocAhlforsRegularOn.isLocallyDoublingOn`, `MeasureTheory.IsUnifLocDoublingMeasure.isLocallyDoublingOn`
- `MeasureTheory.measure_diff_eq_zero_of_forall_pos_density`, `MeasureTheory.measure_eq_univ_of_forall_pos_density`, `MeasureTheory.measure_eq_one_of_forall_pos_density`, `MeasureTheory.measure_eq_one_of_forall_pos_density_of_measurableSet`, `MeasureTheory.measure_eq_one_of_uniform_pos_density`, `MeasureTheory.measure_diff_eq_zero_of_forall_pos_density_measureReal`, `MeasureTheory.measure_eq_univ_of_forall_pos_density_measureReal`, `MeasureTheory.measure_eq_one_of_forall_pos_density_measureReal`, `MeasureTheory.measure_diff_eq_zero_of_forall_pos_density_closedBall`, `MeasureTheory.measure_eq_univ_of_forall_pos_density_closedBall`, `MeasureTheory.measure_eq_one_of_forall_pos_density_closedBall`
- `MeasureTheory.isLocallyDoublingOn_volume_univ`, `MeasureTheory.isLocallyDoublingOn_volume_Icc`, `MeasureTheory.not_measure_eq_one_of_zero_density`, `MeasureTheory.exists_isFiniteMeasure_not_isLocallyDoublingOn_real`

**Literature-linked results**

- *theorem, close match* — Locally doubling measures on subsets, dyadic/5r ball scaling, Ahlfors/uniformly-locally-doubling bridges, and non-locally-doubling separation witnesses. (13 declarations; Heinonen 2001; Mattila 1995)
- *theorem, close match* — Vitali 5r-covering full-measure criterion upgrading uniform positive local ball density on K to μ(K \ E) = 0. (12 declarations; Heinonen 2001; Federer 1996; Evans & Gariepy 2015)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on analysis on metric spaces*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*


### Outer Regularity and the Beresnevich–Dickinson–Velani Lebesgue Density Criterion

`PaperLib.MeasureTheory.Covering.OuterDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/OuterDensity.lean) · 13 public theorems · 0 definitions · 300 lines

Outer-regularity-based full-measure criterion (Beresnevich–Dickinson–Velani 2006, Lemma 6): if `μ` is a finite Borel measure on a pseudometric space `X` and a measurable (or `μ`-null-measurable) set `A` captures at least `f (μ.real U)` of the real measure of every open set `U ⊆ X`, where `f : ℝ → ℝ` is monotone on `[0, ∞)` and strictly positive on `(0, ∞)`, then `μ A = μ Set.univ` (and `μ.real A = μ.real Set.univ`).

**Main declarations**

- `MeasureTheory.measure_eq_univ_of_forall_isOpen_measureReal_le`, `MeasureTheory.measure_eq_univ_of_forall_isOpen_measureReal_le₀`, `MeasureTheory.measureReal_eq_univ_of_forall_isOpen_measureReal_le`, `MeasureTheory.measureReal_eq_univ_of_forall_isOpen_measureReal_le₀`
- `MeasureTheory.measure_eq_univ_of_forall_isOpen_strictMonoOn`, `MeasureTheory.measure_eq_univ_of_forall_isOpen_strictMonoOn₀`, `MeasureTheory.measureReal_eq_univ_of_forall_isOpen_strictMonoOn`, `MeasureTheory.measureReal_eq_univ_of_forall_isOpen_strictMonoOn₀`
- `MeasureTheory.measure_eq_univ_of_forall_isOpen_le`, `MeasureTheory.measure_eq_univ_of_forall_isOpen_le₀`
- `MeasureTheory.measure_Icc_sdiff_singleton_eq_univ`, `MeasureTheory.not_measure_eq_univ_of_monotoneOn_const_zero`, `MeasureTheory.not_measure_eq_univ_of_infinite_measure`

**Literature-linked results**

- *theorem, exact match* — Beresnevich-Dickinson-Velani outer-regularity full-measure criterion under monotone strictly positive open-set density gauges, with sharpness counterexamples. (13 declarations; Beresnevich, Dickinson & Velani 2006; Bogachev 2007)

**Sources**: [Beresnevich, Dickinson & Velani 2006](https://doi.org/10.1090/memo/0846), *Measure theoretic laws for lim sup sets*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Quasiadditive Set Functions and Ball Differentiation

`PaperLib.MeasureTheory.Covering.Quasiadditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/Quasiadditive.lean) · 47 public theorems · 4 definitions · 1,018 lines

Flags: 2 formalization caveats

This module develops the general theory of quasiadditive set functions on open subsets of a topological space, pointwise upper and lower open-ball derivatives with respect to a measure, universal weak-type `(1, 1)` estimates and almost-everywhere finiteness on Besicovitch metric spaces, and the sharp almost-everywhere comparison `upperBallDeriv ≤ C * lowerBallDeriv` on finite-dimensional real normed spaces equipped with an additive Haar measure.

**Main declarations**

- `MeasureTheory.IsQuasiadditiveOn`, `MeasureTheory.IsQuasiadditive`: open-set and global `C`-quasiadditivity predicates for set functions `Φ : Set X → ℝ≥0∞`.
- `MeasureTheory.IsQuasiadditiveOn.tsum_le`, `MeasureTheory.IsQuasiadditiveOn.le_mul_of_subset`, `MeasureTheory.IsQuasiadditiveOn.const_mul`, `MeasureTheory.IsQuasiadditiveOn.add`, `MeasureTheory.IsQuasiadditive.measure`, `MeasureTheory.IsQuasiadditive.measure_inter`, `MeasureTheory.isQuasiadditiveOn_of_monotone_of_iUnion`: indexed disjoint summation via `tsum_eq_iSup_sum`, quasi-monotonicity, algebraic closure, `1`-quasiadditivity of measures and restrictions, and the monotone finite-union criterion.
- `MeasureTheory.upperBallDeriv`, `MeasureTheory.lowerBallDeriv`, `MeasureTheory.tendsto_ball_div_of_upperBallDeriv_le_lowerBallDeriv`, `MeasureTheory.exists_ball_le_mul_of_upperBallDeriv_lt`, `MeasureTheory.exists_ball_le_real_mul_of_upperBallDeriv_lt_top`: upper/lower open-ball derivatives, local germ invariance, convergence criterion, and small-scale ball domination.
- `Besicovitch.mul_measure_lt_upperBallDeriv_le`, `Besicovitch.ae_upperBallDeriv_lt_top_of_locally_lt_top`, `Besicovitch.measure_lt_upperBallDeriv_le_multiplicity`, `Besicovitch.ae_upperBallDeriv_lt_top_normedSpace`: universal weak-type `(1, 1)` Besicovitch estimates and almost-everywhere finiteness of `upperBallDeriv` for arbitrary measures on Besicovitch metric spaces and finite-dimensional real normed spaces.
- `MeasureTheory.ae_upperBallDeriv_le_mul_lowerBallDeriv`, `MeasureTheory.ae_upperBallDeriv_le_mul_lowerBallDeriv_of_lt_top`, `MeasureTheory.ae_tendsto_ball_div_of_one`: sharp almost-everywhere oscillation bound `upperBallDeriv Φ μ x ≤ C * lowerBallDeriv Φ μ x` on finite-dimensional real normed spaces with an additive Haar measure, together with almost-everywhere limit existence when `C = 1`.
- `MeasureTheory.isQuasiadditive_volume_inter_Ioo`, `MeasureTheory.not_isQuasiadditiveOn_sqrt_volume_Ioo`, `MeasureTheory.upperBallDeriv_sqrt_volume_eq_top`: positive witness of restricted Lebesgue measure on `ℝ` and refutation of finite quasiadditivity for `(volume U) ^ (1 / 2)` on `(0, 1)`.

**Literature-linked results**

- *theorem, close match* — C-quasiadditive set functions on open subsets, countable disjoint summation, quasi-monotonicity, and concrete positive/negative interval witnesses. (19 declarations; Federer 1996; Mattila 1995)
- *theorem, close match* — Upper and lower open-ball derivatives, Besicovitch weak-type (1, 1) and a.e. finiteness bounds, and sharp a.e. domination by lower ball derivatives under Haar measure. (28 declarations; Besicovitch 1945; Federer 1996; Mattila 1995)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Besicovitch 1945](https://doi.org/10.1017/s0305004100022453), *A general form of the covering principle and relative differentiation of additive functions*


### Local Ubiquity of Axis-Aligned Rectangles and Full-Measure Limsup Theorems

`PaperLib.MeasureTheory.Covering.RectangleUbiquity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/RectangleUbiquity.lean) · 41 public theorems · 5 definitions · 1,419 lines

Axis-aligned open and closed rectangles in `Fin d → ℝ`, rectangle `limsup` sets, `c`-regular side-length sequences, local rectangle ubiquity on `[0, 1]^d` (including equivalence between `L^\infty` and Euclidean `L^2` balls), almost-cover congruent rectangle packings inside finite-measure open sets, and the Kleinbock–Wang full-measure theorem for shrinking targets of axis-aligned rectangles.

**Main declarations**

- `MeasureTheory.openAxisRect`, `MeasureTheory.openAxisRect_def`, `MeasureTheory.mem_openAxisRect_iff`, `MeasureTheory.closedAxisRect`, `MeasureTheory.closedAxisRect_def`, `MeasureTheory.mem_closedAxisRect_iff`, `MeasureTheory.openAxisRect_subset_closedAxisRect`, `MeasureTheory.isOpen_openAxisRect`, `MeasureTheory.isClosed_closedAxisRect`, `MeasureTheory.measurableSet_openAxisRect`, `MeasureTheory.measurableSet_closedAxisRect`, `MeasureTheory.volume_openAxisRect`, `MeasureTheory.volume_real_openAxisRect`
- `MeasureTheory.rectLimsup`, `MeasureTheory.rectLimsup_def`, `MeasureTheory.mem_rectLimsup_iff`, `MeasureTheory.measurableSet_rectLimsup`
- `MeasureTheory.IsSeqCRegular`, `MeasureTheory.isSeqCRegular_def`, `MeasureTheory.isSeqCRegular_iff`, `MeasureTheory.IsSeqCRegular.le_pow_mul_of_step`, `MeasureTheory.IsSeqCRegular.exists_geometric_decay`
- `MeasureTheory.IsLocallyUbiquitousRect`, `MeasureTheory.isLocallyUbiquitousRect_def`, `MeasureTheory.isLocallyUbiquitousRect_iff`, `MeasureTheory.isLocallyUbiquitousRect_iff_volume_real`, `MeasureTheory.isLocallyUbiquitousRect_iff_euclideanBall`
- `MeasureTheory.exists_disjoint_openAxisRect_packing_of_open`, `MeasureTheory.isLocallyDoublingOn_volume_Icc_pi`, `MeasureTheory.volume_inter_rectLimsup_eq_one_of_eventually_antitone`, `MeasureTheory.volume_inter_rectLimsup_eq_one`, `MeasureTheory.volume_ball_inter_rectLimsup_eq`
- `MeasureTheory.isSeqCRegular_geometric`, `MeasureTheory.not_isSeqCRegular_const_one`, `MeasureTheory.isLocallyUbiquitousRect_Icc`, `MeasureTheory.not_isLocallyUbiquitousRect_empty`, `MeasureTheory.volume_inter_rectLimsup_eq_zero_of_summable_witness`

**Literature-linked results**

- *theorem, broader than source* — Local rectangle ubiquity on [0, 1]^d, congruent rectangle packing in open sets, and full-measure limsup theorems for c-regular shrinking axis-aligned rectangles. (12 declarations; Beresnevich, Dickinson & Velani 2006; Mattila 1995; Federer 1996)
- *theorem, close match* — Open and closed axis-aligned rectangles in R^d, rectangle limsup sets, and c-regular geometric side-length decay. (29 declarations; Beresnevich, Dickinson & Velani 2006; Bogachev 2007)

**Sources**: [Beresnevich, Dickinson & Velani 2006](https://doi.org/10.1090/memo/0846), *Measure theoretic laws for lim sup sets*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*


### Semicontinuity of Ball Measures and Borel Complexity of Volume-Growth Loci

`PaperLib.MeasureTheory.Covering.ScaleLoci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ScaleLoci.lean) · 30 public theorems · 5 definitions · 550 lines

Joint semicontinuity of open-ball and closed-ball measures on pseudometric spaces, closedness of the local doubling locus `localDoublingLocus`, `$G_\delta$` / closed / Borel complexity of the upper and lower power-growth loci (`upperPowerLocusLt`, `upperPowerLocusLe`, `lowerPowerLocusLe`, `lowerPowerLocusLt`), and the `$F_\sigma$` characterization of the asymptotic lower-density locus `{x | c < liminf_{r → 0⁺} μ (closedBall x r) / r ^ s}`.

**Main declarations**

- **Semicontinuity**: `MeasureTheory.lowerSemicontinuous_measure_ball_prod`, `MeasureTheory.tendsto_measure_closedBall_nhdsGT`, `MeasureTheory.upperSemicontinuous_measure_closedBall_prod`, `MeasureTheory.upperSemicontinuous_measure_closedBall`, `MeasureTheory.measurable_measure_closedBall` (building on `MeasureTheory.lowerSemicontinuous_measure_ball` and `MeasureTheory.measurable_measure_ball` from `PaperLib.MeasureTheory.Geometric.PointwiseDimension`).
- **Local doubling locus**: `MeasureTheory.localDoublingLocus` (`_def`, `mem_`, `isClosed_`, `measurableSet_`).
- **Upper and lower power-growth loci**: `MeasureTheory.upperPowerLocusLt` (`_def`, `mem_`, `isGδ_`, `measurableSet_`), `MeasureTheory.upperPowerLocusLe` (`_def`, `mem_`, `isGδ_`, `measurableSet_`), `MeasureTheory.lowerPowerLocusLe` (`_def`, `mem_`, `isClosed_`, `measurableSet_`), `MeasureTheory.lowerPowerLocusLt` (`_def`, `mem_`, `measurableSet_lowerPowerLocusLt_of_nonpos`, `isGδ_lowerPowerLocusLt_of_measure_sphere_eq_zero`, `measurableSet_lowerPowerLocusLt_of_measure_sphere_eq_zero`), `MeasureTheory.isGδ_setOf_forall_lt_measure_ball`.
- **Asymptotic lower-density `$F_\sigma$` locus**: `MeasureTheory.exists_closed_iUnion_eq_setOf_lt_liminf_closedBall_div`, `MeasureTheory.isGδ_compl_setOf_lt_liminf_closedBall_div`, `MeasureTheory.measurableSet_setOf_lt_liminf_closedBall_div`.

**Literature-linked results**

- *theorem, close match* — Joint lower/upper semicontinuity and Borel measurability of open- and closed-ball measures and closedness of the local doubling locus. (10 declarations; Mattila 1995; Federer 1996)
- *theorem, close match* — G_delta, closed, and F_sigma Borel hierarchy classifications of upper/lower power-growth and asymptotic lower-density loci. (20 declarations; Mattila 1995; Kechris 1995)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Planar Axis-Parallel Rectangles, Differentiation Bases, Oscillation, and Zygmund Spaces

`PaperLib.MeasureTheory.Covering.StrongDifferentiation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/StrongDifferentiation/Defs.lean) · 103 public theorems · 11 definitions · 1,184 lines

Flags: 1 formalization caveat

This module develops foundational planar strong differentiation infrastructure with respect to families of half-open axis-parallel rectangles `[a, b) × [c, d)` in `ℝ × ℝ` equipped with planar Lebesgue measure `volume : Measure (ℝ × ℝ)` and the canonical product sup-metric:

1. **Axis-parallel rectangles and differentiation bases**: half-open rectangles `PaperLib.MeasureTheory.axisRect`, the full planar rectangle family `PaperLib.MeasureTheory.allAxisRects` (`ℛ`), side-restricted families `PaperLib.MeasureTheory.sideAxisRects` (`ℛ_C`), exact Lebesgue volume and metric diameter formulas, the differentiation basis predicate `PaperLib.MeasureTheory.IsRectDiffBasis`, and metric, closure, and infimum characterizations of `IsRectDiffBasis (sideAxisRects C)`.
2. **Shrinking rectangle filters, averages, oscillation, and differentiability classes**: the shrinking filter `PaperLib.MeasureTheory.rectShrinkFilter`, integral average `PaperLib.MeasureTheory.rectAvg`, `ℝ≥0∞`-valued upper oscillation functional `PaperLib.MeasureTheory.rectOscillation` (`δ_M(z, f)`), zero-oscillation limit characterization, infinite-oscillation characterization, subadditivity, vanishing at continuity points, and the strong differentiation class `PaperLib.MeasureTheory.rectDiffClass` (`ℱ(M)`).
3. **Planar Orlicz and Zygmund `L(1 + log⁺ L)(ℝ²)` classes**: modular planar Orlicz membership `PaperLib.MeasureTheory.MemPlanarOrlicz`, the Zygmund profile `PaperLib.MeasureTheory.zygmundProfile` (`|t| * (1 + log (max 1 |t|))`) with convexity, monotonicity, `Δ₂` doubling, and submultiplicativity, and the planar Zygmund class `PaperLib.MeasureTheory.MemPlanarLLogL` with `L¹` embedding, vector-space closure, and bounded-function inclusion criteria.

**Main declarations**

- `PaperLib.MeasureTheory.axisRect`, `PaperLib.MeasureTheory.allAxisRects`, `PaperLib.MeasureTheory.sideAxisRects`, `PaperLib.MeasureTheory.IsRectDiffBasis`.
- `PaperLib.MeasureTheory.volume_axisRect`, `PaperLib.MeasureTheory.volume_real_axisRect`, `PaperLib.MeasureTheory.diam_axisRect`, `PaperLib.MeasureTheory.diam_axisRect_le`, `PaperLib.MeasureTheory.max_le_diam_axisRect`, `PaperLib.MeasureTheory.isRectDiffBasis_allAxisRects`, `PaperLib.MeasureTheory.not_isRectDiffBasis_empty`, `PaperLib.MeasureTheory.isRectDiffBasis_sideAxisRects_iff`, `PaperLib.MeasureTheory.isRectDiffBasis_sideAxisRects_iff_closure`, `PaperLib.MeasureTheory.isRectDiffBasis_sideAxisRects_iff_sInf`.
- `PaperLib.MeasureTheory.rectShrinkFilter`, `PaperLib.MeasureTheory.hasBasis_rectShrinkFilter`, `PaperLib.MeasureTheory.IsRectDiffBasis.rectShrinkFilter_neBot`, `PaperLib.MeasureTheory.rectAvg`, `PaperLib.MeasureTheory.rectOscillation`, `PaperLib.MeasureTheory.rectOscillation_eq_zero_iff_tendsto`, `PaperLib.MeasureTheory.rectOscillation_eq_top_iff`, `PaperLib.MeasureTheory.rectOscillation_add_le`, `PaperLib.MeasureTheory.rectOscillation_eq_zero_of_continuousWithinAt`, `PaperLib.MeasureTheory.rectOscillation_eq_zero_of_continuousAt`, `PaperLib.MeasureTheory.rectOscillation_eq_zero_of_continuous`, `PaperLib.MeasureTheory.rectDiffClass`, `PaperLib.MeasureTheory.rectDiffClass_antitone`, `PaperLib.MeasureTheory.mem_rectDiffClass_of_continuous`.
- `PaperLib.MeasureTheory.MemPlanarOrlicz`, `PaperLib.MeasureTheory.zygmundProfile`, `PaperLib.MeasureTheory.convexOn_zygmundProfile`, `PaperLib.MeasureTheory.zygmundProfile_two_mul_le`, `PaperLib.MeasureTheory.MemPlanarLLogL`, `PaperLib.MeasureTheory.MemPlanarLLogL.integrable`, `PaperLib.MeasureTheory.memPlanarLLogL_of_integrable_of_bdd`, `PaperLib.MeasureTheory.memPlanarLLogL_of_support_subset_Icc_of_bdd`.

**Literature-linked results**

- *theorem, exact match* — Axis-parallel rectangle bases, rectangle averages and oscillation, strong differentiation class, modular planar Orlicz class, and the Zygmund L(1 + log+ L) profile. (11 declarations; de Guzmán 1975; Jessen, Marcinkiewicz & Zygmund 1935; Orlicz 1931)
- *theorem, exact match* — Strong differentiability of continuous functions, convexity and Delta_2 doubling of the Zygmund profile, and inclusion L^1 cap L^infty subset L(1 + log+ L) subset L^1. (5 declarations; de Guzmán 1975; Jessen, Marcinkiewicz & Zygmund 1935)

**Sources**: [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in R^n*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Jessen, Marcinkiewicz & Zygmund 1935](https://doi.org/10.4064/fm-25-1-217-234), *Note on the differentiability of multiple integrals*; [Orlicz 1931](https://doi.org/10.4064/sm-3-1-200-211), *Über konjugierte Exponentenfolgen*


### Iterated Maximal Operators and the Zygmund `L(1 + log⁺ L)` Weak-Type Estimate

`PaperLib.MeasureTheory.Covering.StrongDifferentiation.IteratedMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/StrongDifferentiation/IteratedMaximal.lean) · 33 public theorems · 6 definitions · 970 lines

This module develops the one-dimensional uncentered Hardy–Littlewood maximal operator, strong planar rectangle maximal operators, directional slicewise maximal operators, and the iterated weak-type `L(1 + log⁺ L)` distribution inequality on `ℝ × ℝ`:

1. **One-dimensional uncentered maximal function**: `PaperLib.MeasureTheory.uncenteredMaximal1D` over half-open intervals `Set.Ico a b` containing `x`, equivalent open-interval (`Set.Ioo a b`) and rational-endpoint suprema, lower semicontinuity, Borel measurability, and the weak-type `(1, 1)` estimate `PaperLib.MeasureTheory.volume_uncenteredMaximal1D_gt_le` with constant `2`.
2. **Strong planar rectangle maximal operators**: `PaperLib.MeasureTheory.strongRectMaximalWithin` at diameter scale `η : ℝ≥0∞` and `PaperLib.MeasureTheory.strongRectMaximal`, scale monotonicity, scalar homogeneity, lower semicontinuity, Borel measurability, and oscillation domination `PaperLib.MeasureTheory.rectOscillation_le_strongRectMaximal_add`.
3. **Directional slicewise maximal operators**: `PaperLib.MeasureTheory.sliceMaximalFst` and `PaperLib.MeasureTheory.sliceMaximalSnd` on `ℝ × ℝ → ℝ≥0∞`, joint Borel measurability via rational open-interval suprema and Tonelli's theorem, and pointwise domination `PaperLib.MeasureTheory.strongRectMaximal_le_sliceMaximalSnd_sliceMaximalFst`.
4. **Zygmund `L(1 + log⁺ L)` weak-type distribution inequality**: `PaperLib.MeasureTheory.volume_strongRectMaximal_gt_le`, `PaperLib.MeasureTheory.volume_strongRectMaximalWithin_gt_le`, and `PaperLib.MeasureTheory.volume_strongRectMaximal_gt_le_of_memPlanarLLogL` with explicit constant `40`.

**Main declarations**

- `PaperLib.MeasureTheory.uncenteredMaximal1D`, `PaperLib.MeasureTheory.uncenteredMaximal1D_eq_iSup_Ioo`, `PaperLib.MeasureTheory.uncenteredMaximal1D_eq_iSup_rat`, `PaperLib.MeasureTheory.lowerSemicontinuous_uncenteredMaximal1D`, `PaperLib.MeasureTheory.measurable_uncenteredMaximal1D`, `PaperLib.MeasureTheory.volume_uncenteredMaximal1D_gt_le`.
- `PaperLib.MeasureTheory.strongRectMaximalWithin`, `PaperLib.MeasureTheory.strongRectMaximal`, `PaperLib.MeasureTheory.strongRectMaximalWithin_mono`, `PaperLib.MeasureTheory.strongRectMaximalWithin_le_strongRectMaximal`, `PaperLib.MeasureTheory.strongRectMaximal_const_mul`, `PaperLib.MeasureTheory.lowerSemicontinuous_strongRectMaximalWithin`, `PaperLib.MeasureTheory.lowerSemicontinuous_strongRectMaximal`, `PaperLib.MeasureTheory.measurable_strongRectMaximal`, `PaperLib.MeasureTheory.rectOscillation_le_strongRectMaximal_add`.
- `PaperLib.MeasureTheory.sliceMaximalFst`, `PaperLib.MeasureTheory.sliceMaximalSnd`, `PaperLib.MeasureTheory.measurable_sliceMaximalFst`, `PaperLib.MeasureTheory.measurable_sliceMaximalSnd`, `PaperLib.MeasureTheory.measurable_sliceMaximalSnd_sliceMaximalFst`, `PaperLib.MeasureTheory.strongRectMaximal_le_sliceMaximalSnd_sliceMaximalFst`.
- `PaperLib.MeasureTheory.volume_strongRectMaximal_gt_le`, `PaperLib.MeasureTheory.volume_strongRectMaximalWithin_gt_le`, `PaperLib.MeasureTheory.volume_strongRectMaximal_gt_le_of_memPlanarLLogL`.

**Literature-linked results**

- *theorem, exact match* — Uncentered 1D Hardy-Littlewood maximal operator, strong planar rectangle maximal operators, and directional slicewise maximal operators. (5 declarations; de Guzmán 1975; Jessen, Marcinkiewicz & Zygmund 1935)
- *theorem, exact match* — 1D Hardy-Littlewood weak-(1,1) bound, pointwise domination of the strong maximal function by iterated directional maximal operators, and the Jessen-Marcinkiewicz-Zygmund weak-type L(1 + log+ L) inequality. (5 declarations; Jessen, Marcinkiewicz & Zygmund 1935; de Guzmán 1975; Fefferman 1981)

**Sources**: [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in R^n*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Jessen, Marcinkiewicz & Zygmund 1935](https://doi.org/10.4064/fm-25-1-217-234), *Note on the differentiability of multiple integrals*; [Fefferman 1981](https://doi.org/10.2307/2374188), *Strong Differentiation with Respect to Measures*


### Bohr–Saks Hyperbolic Rectangle Fans and Saks's Divergence Theorem

`PaperLib.MeasureTheory.Covering.StrongDifferentiation.SaksDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/StrongDifferentiation/SaksDivergence.lean) · 21 public theorems · 7 definitions · 1,455 lines

This module constructs discrete Bohr–Saks hyperbolic rectangle fans and establishes Saks's divergence theorem showing that the planar Zygmund space `L(1 + log⁺ L)(ℝ²)` is optimal among all planar Orlicz classes for strong differentiation with respect to `PaperLib.MeasureTheory.allAxisRects`:

1. **Bohr–Saks hyperbolic rectangle fans**: individual fan rectangles `PaperLib.MeasureTheory.bohrSaksRect` and their finite union `PaperLib.MeasureTheory.bohrSaksFan`, exact area amplification `PaperLib.MeasureTheory.volume_real_bohrSaksFan` (`((M + 1) / 2) * 2 ^ (M - 1) * δ ^ 2` via dyadic lattice strip decomposition), and uniform corner-spike integral averages `PaperLib.MeasureTheory.rectAvg_corner_bohrSaksRect` and `PaperLib.MeasureTheory.exists_bohrSaksRect_rectAvg_eq`.
2. **Pointwise-everywhere amplified rectangle covering**: `PaperLib.MeasureTheory.exists_amplified_rect_spike` combines discrete anisotropic grid translation averaging with `2 * M`-stage measure halving to produce, for any `P₀ ∈ allAxisRects`, `2 ≤ M`, `1 ≤ A`, and `0 < η`, a finite-measure Borel set `W` with `volume.real W ≤ 11 * volume.real P₀ / ((M + 1) * 2 ^ (M - 1))` whose indicator of height `A * 2 ^ (M - 1)` achieves rectangle average `≥ A` on some rectangle in `allAxisRects` of diameter `< η` containing `z` at *every* point `z ∈ P₀`.
3. **Saks's divergence theorem**: for any monotone profile `Φ : ℝ → ℝ` on `[0, ∞)` satisfying `Φ 0 = 0` and `Φ t / (t * log t) → 0` as `t → ∞`, `PaperLib.MeasureTheory.exists_memPlanarOrlicz_rectOscillation_eq_top` constructs a nonnegative Borel measurable function `f₀ ∈ L¹(ℝ²) ∩ Φ(L)(ℝ²)` with `rectOscillation allAxisRects f₀ z = ⊤` at every `z ∈ ℝ × ℝ` (hence `f₀ ∉ rectDiffClass allAxisRects`), and under `Φ(t) → 0` as `t → 0⁺` (automatic when `Φ` is convex on `[0, ∞)`, proved in `PaperLib.MeasureTheory.tendsto_nhdsWithin_Ioi_zero_of_convexOn`), `PaperLib.MeasureTheory.exists_pos_memPlanarOrlicz_rectOscillation_eq_top` constructs a strictly positive witness `f : ℝ × ℝ → (0, ∞)` with the same properties.

**Main declarations**

- `PaperLib.MeasureTheory.bohrSaksRect`, `PaperLib.MeasureTheory.volume_real_bohrSaksRect`, `PaperLib.MeasureTheory.diam_bohrSaksRect_le`, `PaperLib.MeasureTheory.bohrSaksFan`, `PaperLib.MeasureTheory.volume_real_bohrSaksFan`, `PaperLib.MeasureTheory.rectAvg_corner_bohrSaksRect`, `PaperLib.MeasureTheory.exists_bohrSaksRect_rectAvg_eq`.
- `PaperLib.MeasureTheory.exists_amplified_rect_spike`.
- `PaperLib.MeasureTheory.exists_memPlanarOrlicz_rectOscillation_eq_top`, `PaperLib.MeasureTheory.exists_memPlanarOrlicz_notMem_rectDiffClass`, `PaperLib.MeasureTheory.tendsto_nhdsWithin_Ioi_zero_of_convexOn`, `PaperLib.MeasureTheory.exists_pos_memPlanarOrlicz_rectOscillation_eq_top`, `PaperLib.MeasureTheory.exists_pos_memPlanarOrlicz_rectOscillation_eq_top_of_convexOn`.

**Literature-linked results**

- *theorem, exact match* — Bohr-Saks hyperbolic fan rectangles and their finite union. (2 declarations; Saks 1934; de Guzmán 1975)
- *theorem, exact match* — Exact area amplification of Bohr-Saks fans and Saks's divergence theorem: every planar Orlicz class strictly larger than L(1 + log+ L) contains a function whose strong rectangular oscillation is identically infinite. (7 declarations; Saks 1934; de Guzmán 1975; Marstrand 1977)

**Sources**: [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in R^n*; [Saks 1934](https://doi.org/10.4064/fm-22-1-257-261), *Remark on the differentiability of the Lebesgue indefinite integral*; [Marstrand 1977](https://doi.org/10.1112/blms/9.2.209), *A Counter-Example in the Theory of Strong Differentiation*


### Jessen–Marcinkiewicz–Zygmund Strong Differentiation and Planar Lebesgue Density

`PaperLib.MeasureTheory.Covering.StrongDifferentiation.ZygmundDifferentiation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/StrongDifferentiation/ZygmundDifferentiation.lean) · 10 public theorems · 1 definitions · 521 lines

This module establishes the Jessen–Marcinkiewicz–Zygmund strong differentiation theorem on `L(1 + log⁺ L)(ℝ²)` and the strong planar rectangle Lebesgue density theorem:

1. **Modular density of continuous compactly supported functions in `L(1 + log⁺ L)(ℝ²)`**: `PaperLib.MeasureTheory.exists_continuous_hasCompactSupport_integral_zygmundProfile_lt` approximates any `u` satisfying `MemPlanarLLogL u` arbitrarily closely in the `zygmundProfile` modular by a continuous compactly supported planar function `v` via bounded-ball clamping, dominated convergence, `L¹` compact-support continuous approximation, `1`-Lipschitz clamping, and the quasi-triangle inequality for `zygmundProfile`.
2. **Jessen–Marcinkiewicz–Zygmund theorem**: `PaperLib.MeasureTheory.ae_rectOscillation_allAxisRects_eq_zero_of_memPlanarLLogL` proves that every `f` in `MemPlanarLLogL` has zero upper rectangle oscillation `rectOscillation allAxisRects f` almost everywhere on `ℝ × ℝ`, yielding `MemPlanarLLogL.mem_rectDiffClass_allAxisRects`, `MemPlanarLLogL.mem_rectDiffClass`, almost-everywhere convergence of rectangle averages `PaperLib.MeasureTheory.ae_tendsto_rectAvg_of_memPlanarLLogL`, and the bounded-`L¹` corollary `PaperLib.MeasureTheory.ae_rectOscillation_allAxisRects_eq_zero_of_integrable_of_bdd`.
3. **Strong rectangle Lebesgue density theorem**: `PaperLib.MeasureTheory.ae_rectOscillation_indicator_eq_zero`, `PaperLib.MeasureTheory.ae_tendsto_volume_real_inter_div`, and `PaperLib.MeasureTheory.ae_restrict_tendsto_volume_real_inter_div_one` establish almost-everywhere strong density convergence `volume.real (E ∩ R) / volume.real R → E.indicator 1 z` along `rectShrinkFilter M z` for every measurable set `E ⊆ ℝ × ℝ` and subfamily `M ⊆ allAxisRects`.

**Main declarations**

- `PaperLib.MeasureTheory.exists_continuous_hasCompactSupport_integral_zygmundProfile_lt`.
- `PaperLib.MeasureTheory.ae_rectOscillation_allAxisRects_eq_zero_of_memPlanarLLogL`, `PaperLib.MeasureTheory.ae_rectOscillation_eq_zero_of_memPlanarLLogL`, `PaperLib.MeasureTheory.MemPlanarLLogL.mem_rectDiffClass_allAxisRects`, `PaperLib.MeasureTheory.MemPlanarLLogL.mem_rectDiffClass`, `PaperLib.MeasureTheory.ae_rectOscillation_allAxisRects_eq_zero_of_integrable_of_bdd`, `PaperLib.MeasureTheory.ae_tendsto_rectAvg_of_memPlanarLLogL`.
- `PaperLib.MeasureTheory.ae_rectOscillation_indicator_eq_zero`, `PaperLib.MeasureTheory.ae_tendsto_volume_real_inter_div`, `PaperLib.MeasureTheory.ae_restrict_tendsto_volume_real_inter_div_one`.

**Literature-linked results**

- *theorem, exact match* — Modular density of C_c(R^2) in L(1 + log+ L)(R^2), the Jessen-Marcinkiewicz-Zygmund strong differentiation theorem, and the strong planar rectangle Lebesgue density theorem. (6 declarations; Jessen, Marcinkiewicz & Zygmund 1935; de Guzmán 1975)

**Sources**: [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in R^n*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Jessen, Marcinkiewicz & Zygmund 1935](https://doi.org/10.4064/fm-25-1-217-234), *Note on the differentiability of multiple integrals*


### Volumetric Ball Covering Bounds in Finite-Dimensional Normed Spaces and Subspaces

`PaperLib.MeasureTheory.Covering.SubspaceBallCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/SubspaceBallCovering.lean) · 13 public theorems · 0 definitions · 334 lines

Explicit volumetric covering-number and packing-number upper bounds for subsets of closed balls in finite-dimensional real normed spaces and in finite-dimensional subspaces of arbitrary (possibly infinite-dimensional) real normed spaces, under standard Lean axioms.

**Main declarations**

- `Metric.isSeparated_image_iff_of_isometry`, `Metric.packingNumber_image_of_isometry'`, `Metric.packingNumber_image_of_isometry`: preservation of `Metric.IsSeparated` and `Metric.packingNumber` under isometries.
- `Metric.packingNumber_le_of_subset_closedBall`, `Metric.coveringNumber_le_of_subset_closedBall`, `Metric.exists_finset_isCover_isSeparated_closedBall`, `Metric.exists_finite_isCover_closedBall_card_le`: volumetric packing/covering bounds and finite internal `ε`-nets in finite-dimensional real normed spaces.
- `Metric.packingNumber_le_of_subset_subspace_closedBall`, `Metric.coveringNumber_le_of_subset_subspace_closedBall`, `Metric.exists_finset_isCover_isSeparated_subspace_closedBall`, `Metric.exists_finite_isCover_subspace_closedBall_card_le`, `Metric.exists_finite_isCover_subspace_closedBall_zero_card_le`: subspace volumetric packing and covering bounds in arbitrary real normed spaces.
- `Metric.coveringNumber_closedBall_zero_sharpness`: sharpness of the volumetric bound at zero radius.

**Literature-linked results**

- *theorem, exact match* — Isometric preservation of separation and packing numbers and volumetric (1 + 2r/ε)^d packing/covering bounds on closed balls of finite-dimensional subspaces. (15 declarations; Pisier 1989; Milman & Schechtman 1986; Vershynin 2018)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Milman & Schechtman 1986](https://doi.org/10.1007/bfb0075912), *Asymptotic Theory of Finite Dimensional Normed Spaces*; Vershynin 2018, *High-dimensional probability: An introduction with applications in data science*


### Thin and Fat Sets for Doubling Measures, Offset-Ball Vitali Nullity, and Porosity

`PaperLib.MeasureTheory.Covering.ThinSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/ThinSet.lean) · 49 public theorems · 2 definitions · 784 lines

This module develops the measure-theoretic and geometric theory of thin and fat subsets for globally doubling metric measures (`MeasureTheory.IsThinForDoublingMeasures` and `MeasureTheory.IsFatForDoublingMeasures`) on pseudometric spaces, establishes the offset-ball Vitali nullity theorem for arbitrary locally finite globally doubling measures, and deduces universal doubling-measure nullity and thinness for uniformly porous sets, proper linear subspaces, and Euclidean graphs of Lipschitz functions.

**Main declarations**

- `MeasureTheory.IsDoublingMetricMeasureWith.isDoublingMeasureWith`, `MeasureTheory.IsDoublingMetricMeasure.toIsDoublingMeasure`, `MeasureTheory.isDoublingMetricMeasureWith_iff_closedBall_half`, `MeasureTheory.isDoublingMetricMeasure_iff_closedBall_half`.
- `MeasureTheory.IsThinForDoublingMeasures`, `MeasureTheory.isThinForDoublingMeasures_def`, `MeasureTheory.isThinForDoublingMeasures_iff`, `MeasureTheory.isThinForDoublingMeasures_empty`, `MeasureTheory.IsThinForDoublingMeasures.mono`, `MeasureTheory.IsThinForDoublingMeasures.union`, `MeasureTheory.isThinForDoublingMeasures_union`, `MeasureTheory.IsThinForDoublingMeasures.iUnion`, `Set.Countable.isThinForDoublingMeasures_biUnion`.
- `MeasureTheory.IsFatForDoublingMeasures`, `MeasureTheory.isFatForDoublingMeasures_def`, `MeasureTheory.isFatForDoublingMeasures_iff`, `MeasureTheory.IsFatForDoublingMeasures.mono`, `MeasureTheory.IsFatForDoublingMeasures.diff_of_isThinForDoublingMeasures`, `MeasureTheory.isFatForDoublingMeasures_of_isOpen_nonempty`, `MeasureTheory.isFatForDoublingMeasures_of_interior_nonempty`, `MeasureTheory.isFatForDoublingMeasures_univ`, `MeasureTheory.IsFatForDoublingMeasures.not_isThinForDoublingMeasures`, `MeasureTheory.not_isThinForDoublingMeasures_univ`.
- `MeasureTheory.IsDoublingMeasureWith.measure_ball_two_pow_mul_le`, `MeasureTheory.measure_eq_zero_of_isClosed_of_offset_balls`, `MeasureTheory.measure_eq_zero_of_isClosed_of_offset_balls_thickening`, `MeasureTheory.isThinForDoublingMeasures_of_isClosed_of_offset_balls`, `MeasureTheory.isThinForDoublingMeasures_of_isClosed_of_offset_balls_thickening`.
- `Metric.IsUniformlyPorous.measure_eq_zero_of_isDoublingMeasure`, `Metric.IsUniformlyPorous.isThinForDoublingMeasures`, `Submodule.isThinForDoublingMeasures_of_lt_top`, `LipschitzWith.isClosed_euclideanGraph`, `LipschitzWith.isUniformlyPorous_euclideanGraph`, `LipschitzWith.measure_euclideanGraph_eq_zero_of_isDoublingMeasure`, `LipschitzWith.volume_euclideanGraph_eq_zero`, `LipschitzWith.isThinForDoublingMeasures_euclideanGraph`.
- `Set.Finite.isThinForDoublingMeasures`, `MeasureTheory.isThinForDoublingMeasures_singleton`, `MeasureTheory.isThinForDoublingMeasures_singleton_real`, `MeasureTheory.isThinForDoublingMeasures_range_rat`, `Metric.not_isUniformlyPorous_range_rat`, `MeasureTheory.isFatForDoublingMeasures_Ioo_zero_one`, `MeasureTheory.isFatForDoublingMeasures_Icc_zero_one`, `MeasureTheory.not_isThinForDoublingMeasures_Ioo_zero_one`, `MeasureTheory.not_isThinForDoublingMeasures_Icc_zero_one`, `MeasureTheory.isThinForDoublingMeasures_euclideanNormCone`, `MeasureTheory.isFatForDoublingMeasures_euclideanUnitBall`, `MeasureTheory.not_isThinForDoublingMeasures_euclideanUnitBall`.

**Literature-linked results**

- *theorem, close match* — Doubling-measure bridges, thin and fat sets for globally doubling metric measures, sigma-ideal closure, and Euclidean thin/fat witnesses. (41 declarations; Heinonen 2001; Mattila 1995)
- *theorem, close match* — Offset-ball Vitali nullity theorem and universal doubling-measure nullity for uniformly porous sets, proper subspaces, and Euclidean Lipschitz graphs. (9 declarations; Mattila 1995; Heinonen 2001; Federer 1996)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on analysis on metric spaces*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*


### Ultrametric Vitali Covering, Non-Archimedean Differentiation, and Satellite Obstructions

`PaperLib.MeasureTheory.Covering.UltrametricVitali` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/UltrametricVitali.lean) · 38 public theorems · 4 definitions · 878 lines

This module develops dimension-free Vitali and measurable disjoint ball coverings on ultrametric spaces, the canonical ultrametric Vitali family and concentric closed-ball differentiation theorems for locally finite Borel measures, and quantitative Besicovitch satellite multiplicity bounds contrasted with the infinite-dimensional Hilbert space obstruction on $\ell^2(\mathbb{N}, \mathbb{R})$:

1. **Exact finite disjointification and $\tau$-enlargement Vitali covering**: On any ultrametric pseudometric space (`IsUltrametricDist X`), finite unions of closed or open balls admit pairwise disjoint subfamilies with identical union (`IsUltrametricDist.exists_subset_pairwiseDisjoint_biUnion_closedBall_eq`, `IsUltrametricDist.exists_subset_pairwiseDisjoint_biUnion_ball_eq`), and arbitrary families of uniformly bounded radii admit pairwise disjoint subfamilies whose $\tau$-enlargements cover every original ball for any $\tau > 1$ without dimensional or $1 + 2\tau$ geometric loss (`IsUltrametricDist.exists_disjoint_subfamily_covering_enlargement_closedBall`, `IsUltrametricDist.exists_disjoint_subfamily_covering_enlargement_ball`).
2. **Almost-everywhere disjoint ball covering, Vitali family, and differentiation**: On a second-countable ultrametric pseudometric space with open sets measurable, every positive closed ball is open, so Lindelöf exhaustion combined with finite exact disjointification extracts a finite disjoint closed-ball family capturing at least half the measure of any target set (`IsUltrametricDist.exists_finset_disjoint_closedBall_measure_diff_le`). Iterating across remnants yields countable pairwise disjoint closed-ball coverings up to $\mu$-null sets for any `SFinite` measure (`IsUltrametricDist.exists_disjoint_closedBall_covering_ae`) and outer-regular $(\mu(s) + \varepsilon)$-mass disjoint coverings (`IsUltrametricDist.exists_countable_disjoint_closedBall_measure_le_add`), assembling the canonical Vitali family (`IsUltrametricDist.vitaliFamily`) and concentric closed-ball Radon–Nikodym, Lebesgue density, and Bochner Lebesgue differentiation theorems.
3. **Quantitative Besicovitch multiplicity and failure on $\ell^2(\mathbb{N}, \mathbb{R})$**: We introduce the quantitative satellite-free Besicovitch covering class `HasBesicovitchCoveringWith α N`, prove its characterization of `HasBesicovitchCovering α`, monotonicity in $N$, isometric and subtype permanence, non-existence at $N = 0$ on nonempty spaces, finite-dimensional real normed space bounds at `Besicovitch.multiplicity E` and $5^{\mathrm{finrank}_{\mathbb{R}} E}$, and construct explicit $(N + 1)$-point satellite configurations (`Besicovitch.lpTwoSatelliteConfig`) refuting `HasBesicovitchCoveringWith` at every $N$ and `HasBesicovitchCovering` on `lp (fun _ : ℕ ↦ ℝ) 2`.

**Main declarations**

- `IsUltrametricDist.exists_subset_pairwiseDisjoint_biUnion_closedBall_eq`, `IsUltrametricDist.exists_subset_pairwiseDisjoint_biUnion_ball_eq`
- `IsUltrametricDist.exists_disjoint_subfamily_covering_enlargement_closedBall`, `IsUltrametricDist.exists_disjoint_subfamily_covering_union_enlargement_closedBall`, `IsUltrametricDist.exists_disjoint_subfamily_covering_enlargement_ball`, `IsUltrametricDist.exists_disjoint_subfamily_covering_union_enlargement_ball`
- `IsUltrametricDist.exists_finset_disjoint_closedBall_measure_diff_le`, `IsUltrametricDist.exists_disjoint_closedBall_covering_ae_of_finiteMeasure`, `IsUltrametricDist.exists_disjoint_closedBall_covering_ae`, `IsUltrametricDist.exists_countable_disjoint_closedBall_measure_le_add`
- `IsUltrametricDist.vitaliFamily`, `IsUltrametricDist.vitaliFamily_setsAt`, `IsUltrametricDist.tendsto_filterAt`
- `IsUltrametricDist.ae_tendsto_rnDeriv`, `IsUltrametricDist.ae_tendsto_measure_inter_div_of_measurableSet`, `IsUltrametricDist.ae_tendsto_measure_inter_div`, `IsUltrametricDist.ae_restrict_tendsto_measure_inter_div`, `IsUltrametricDist.ae_eq_setOf_tendsto_measure_inter_div`, `IsUltrametricDist.ae_tendsto_average_closedBall_norm_sub`, `IsUltrametricDist.ae_tendsto_average_closedBall`
- `HasBesicovitchCoveringWith`, `hasBesicovitchCoveringWith_iff`, `HasBesicovitchCoveringWith.hasBesicovitchCovering`, `hasBesicovitchCovering_iff_exists`, `not_hasBesicovitchCoveringWith_zero`, `HasBesicovitchCoveringWith.mono`
- `Isometry.hasBesicovitchCoveringWith`, `Subtype.hasBesicovitchCoveringWith`, `Isometric.hasBesicovitchCoveringWith_iff`, `NormedSpace.hasBesicovitchCoveringWith_multiplicity`, `NormedSpace.hasBesicovitchCoveringWith_five_pow_finrank`
- `Besicovitch.SatelliteConfig.restrict`, `Besicovitch.lpTwoSatelliteConfig`, `Besicovitch.not_hasBesicovitchCoveringWith_lp_two`, `Besicovitch.not_hasBesicovitchCovering_lp_two`, `Besicovitch.exists_nontrivial_hasBesicovitchCoveringWith`, `Besicovitch.exists_nontrivial_not_hasBesicovitchCoveringWith`

**Literature-linked results**

- *theorem, close match* — Exact finite ball disjointification, dimension-free τ-enlargement Vitali covering, and concentric closed-ball differentiation on ultrametric spaces. (19 declarations; Federer 1996; Mattila 1995)
- *theorem, close match* — Quantitative Besicovitch satellite multiplicity bounds on finite-dimensional normed spaces and infinite-dimensional satellite obstructions on l^2(N). (20 declarations; Besicovitch 1945; Federer 1996; Preiss 1983)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on analysis on metric spaces*; [Besicovitch 1945](https://doi.org/10.1017/s0305004100022453), *A general form of the covering principle and relative differentiation of additive functions*; [Preiss 1983](https://zbmath.org/?q=an%3A0502.28002), *Dimension of metrics and differentiation of measures*


### Variable-Radius Cupini–Fornaro Covering Theorem

`PaperLib.MeasureTheory.Covering.VariableRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/VariableRadius.lean) · 18 public theorems · 2 definitions · 712 lines

On a finite-dimensional real normed space `E`, classical Besicovitch covering requires a uniform upper bound on ball radii. In elliptic regularity and Calderón–Zygmund theory on unbounded domains with spatially varying local scales (Cupini–Fornaro, *Differentiability results for higher order elliptic systems*), one works instead with an unbounded positive Lipschitz radius function `ρ : E → ℝ` satisfying `LipschitzWith κ ρ` with Lipschitz constant `κ < 1 / 2`.

**Main declarations**

- `Besicovitch.variableRadiusShellSpan`, `Besicovitch.variableRadiusOverlapBound`: explicit dyadic shell-span and geometric overlap multiplicity bounds depending only on `finrank ℝ E` and `κ < 1 / 2`.
- `Besicovitch.one_sub_two_mul_le_of_mem_closedBall_two_mul`, `Besicovitch.le_one_add_two_mul_of_mem_closedBall_two_mul`, `Besicovitch.radius_bounds_of_mem_closedBall_two_mul`, `Besicovitch.one_sub_two_mul_le_of_mem_ball_two_mul`, `Besicovitch.le_one_add_two_mul_of_mem_ball_two_mul`, `Besicovitch.radius_bounds_of_mem_ball_two_mul`, `Besicovitch.one_sub_two_mul_lt_of_mem_ball_two_mul`, `Besicovitch.lt_one_add_two_mul_of_mem_ball_two_mul`, `Besicovitch.radius_strict_bounds_of_mem_ball_two_mul`: bilateral radius comparison on doubled balls `Metric.closedBall x (2 * ρ x)` and `Metric.ball x (2 * ρ x)` for `LipschitzWith κ ρ`.
- `Besicovitch.exists_countable_covering_ball_doubled_overlap_le`, `Besicovitch.exists_countable_covering_ball_doubled_overlap`: set-based variable-radius covering theorem with explicit and existential uniform doubled-ball overlap multiplicity `ξ`.
- `Besicovitch.exists_countable_indexed_covering_ball_doubled_overlap`: injective countable indexed form of the variable-radius covering theorem.
- `Besicovitch.tsum_indicator_ball_le`, `Besicovitch.lintegral_sum_ball_le`, `Besicovitch.lintegral_sum_ball_indexed_le`: pointwise indicator-sum and `lintegral` overlap inequalities for finite-multiplicity ball families.
- `Besicovitch.exists_variableRadius_const_witness`, `Besicovitch.exists_variableRadius_unbounded_witness`, `Besicovitch.variableRadius_critical_lipschitz_counterexample`: nontrivial positive witnesses (constant and unbounded radii) and sharpness counterexample at `κ = 1 / 2`.

**Literature-linked results**

- *theorem, broader than source* — Bilateral radius comparison on doubled balls, dyadic-shell Besicovitch covering with uniform doubled-ball overlap for κ &lt; 1/2, and critical κ = 1/2 counterexample. (18 declarations; Besicovitch 1945; Federer 1996; Stein 1970; Evans & Gariepy 2015)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Stein 1970](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions (PMS-30)*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Besicovitch 1945](https://doi.org/10.1017/s0305004100022453), *A general form of the covering principle and relative differentiation of additive functions*


### Symmetric Vitali Covering and Lebesgue Density for Outer Measures

`PaperLib.MeasureTheory.Covering.VitaliLebesgueDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/VitaliLebesgueDensity.lean) · 44 public theorems · 4 definitions · 1,121 lines

This module develops the geometric measure theory Vitali covering theorem and Lebesgue density theorem directly for outer measures `μ : MeasureTheory.OuterMeasure X` on a pseudometric space `X`, following Leon Simon, *Lectures on Geometric Measure Theory*, Chapter 1, Section 3. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `IsOpenSigmaFinite`: open `σ`-finiteness predicate on `MeasureTheory.OuterMeasure X`.
- `IsClosedBallDoubling`: global closed-ball doubling predicate on `MeasureTheory.OuterMeasure X`.
- `HasSymmetricVitali`: symmetric Vitali covering property for closed balls.
- `SatisfiesLebesgueDensity`: outer-measure Lebesgue density property on Carathéodory-measurable sets.

**Main results**

- `isBorelRegular_iff_of_borelSpace`: characterization of `PaperLib.MeasureTheory.OuterMeasure.IsBorelRegular` on `[MeasurableSpace X] [BorelSpace X]`.
- `IsOpenSigmaFinite.of_univ_lt_top`, `IsOpenSigmaFinite.of_closedBall_lt_top`, `isOpenSigmaFinite_zero`: sufficient criteria and zero simp rule for open `σ`-finiteness.
- `IsClosedBallDoubling.closedBall_two_pow_mul_le`, `IsClosedBallDoubling.closedBall_three_mul_le`, `IsClosedBallDoubling.closedBall_five_mul_le`, `IsClosedBallDoubling.closedBall_lt_top_of_isOpenSigmaFinite`, `IsClosedBallDoubling.isOpenSigmaFinite_iff_closedBall_lt_top`: multiscale `2 ^ k * r`, `3 * r`, and `5 * r` bounds and equivalence between open `σ`-finiteness and ball finiteness.
- `HasSymmetricVitali.of_isBorelRegular_of_isClosedBallDoubling`, `HasSymmetricVitali.of_isOpenSigmaFinite_of_isClosedBallDoubling`: derivation of the symmetric Vitali property from Borel regularity and closed-ball doubling on a separable pseudometric space.
- `ae_tendsto_closedBall_density_one`, `SatisfiesLebesgueDensity.of_isBorelRegular_of_isOpenSigmaFinite_of_hasSymmetricVitali`, `SatisfiesLebesgueDensity.of_isClosedBallDoubling`, `ae_tendsto_closedBall_density_compl_zero`, `ae_tendsto_closedBall_density_indicator`: outer density `1`, Lebesgue density on Carathéodory sets, and complement/indicator convergence.
- `SatisfiesLebesgueDensity.ae_toMeasure_restrict`, `SatisfiesLebesgueDensity.ae_restrict`: measure restriction bridges.
- `isOpenSigmaFinite_volume_real`, `isClosedBallDoubling_volume_real`, `hasSymmetricVitali_volume_real`, `satisfiesLebesgueDensity_volume_real`, `isOpenSigmaFinite_dirac_add_restrict_Ioi_real`, `not_isClosedBallDoubling_dirac_add_restrict_Ioi_real`, `hasSymmetricVitali_count_real`, `not_isOpenSigmaFinite_count_real`, `not_satisfiesLebesgueDensity_count_real`, `exists_not_isClosedBallDoubling_real`, `exists_hasSymmetricVitali_not_satisfiesLebesgueDensity_real`: positive Lebesgue-measure and sharpness counterexample results on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Open sigma-finiteness, closed-ball doubling, symmetric Vitali covering, and the outer-measure Lebesgue density theorem with sharpness counterexamples on R. (44 declarations; Simon 1984; Federer 1996; Mattila 1995)

**Sources**: [Simon 1984](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Volumetric Covering Bounds, Space-Form Volume Factors, and Hyperbolic Plane Area

`PaperLib.MeasureTheory.Covering.VolumetricCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Covering/VolumetricCovering.lean) · 40 public theorems · 12 definitions · 1,495 lines

Flags: 1 formalization caveat

Volumetric covering inequalities on metric measure spaces, finite-dimensional real normed spaces with additive Haar measure, constant-curvature space-form volume comparison models, and the Lorentz-invariant Riemannian area measure on the hyperbolic plane `PaperLib.Geometry.Hyperbolic.HyperboloidSpace (EuclideanSpace ℝ (Fin 2))`.

**Main declarations**

- `MeasureTheory.measure_le_coveringNumber_mul_of_measure_closedBall_le`, `MeasureTheory.coveringNumber_mul_le_of_ball_measure_bounds`, `MeasureTheory.coveringNumber_le_of_ball_measure_bounds`
- `MeasureTheory.addHaar_closedBall_scaling`, `MeasureTheory.normedSpace_volumetric_covering_lower`, `MeasureTheory.normedSpace_volumetric_covering_minkowski`, `MeasureTheory.cthickening_subset_three_halves_smul_closure_of_convex`, `MeasureTheory.cthickening_subset_three_halves_smul_of_convex`, `MeasureTheory.normedSpace_convex_covering_three_div`, `MeasureTheory.normedSpace_convex_covering_ratio_three_pow`
- `MeasureTheory.sinhDivId`, `MeasureTheory.spaceFormBallVolFactor`, `MeasureTheory.spaceFormBallVolFactor_pos`, `MeasureTheory.spaceFormBallVolFactor_mono`, `MeasureTheory.spaceFormBallVolFactor_anti_curvature`, `MeasureTheory.spaceFormBallVolFactor_flat`, `MeasureTheory.spaceFormBallVolFactor_neg_two`, `MeasureTheory.spaceFormBallVolFactor_div_le_of_nonpos`
- `MeasureTheory.coveringNumber_ratio_of_spaceForm`, `MeasureTheory.coveringNumber_ratio_of_spaceForm_local`, `MeasureTheory.coveringNumber_inter_closedBall_le_poly`
- `PaperLib.Geometry.Hyperbolic.HyperboloidSpace.instMeasurableSpace`, `PaperLib.Geometry.Hyperbolic.HyperboloidSpace.instBorelSpace`, `MeasureTheory.hyperboloidSpatialHomeomorph`, `MeasureTheory.hyperboloidPlaneSpatialEquiv`, `MeasureTheory.hyperbolicAreaMeasure`, `MeasureTheory.hyperbolicAreaMeasure_closedBall_origin`, `MeasureTheory.hyperbolicAreaMeasure_closedBall`, `MeasureTheory.hyperbolicAreaMeasure_closedBall_le_and_ge`
- `MeasureTheory.euclidean_plane_convex_covering_witness`, `MeasureTheory.hyperbolic_plane_volumetric_growth_witness`, `MeasureTheory.hyperbolicAreaMeasure_local_poly_covering_witness`

**Literature-linked results**

- *theorem, close match* — Volumetric covering-number lower/upper bounds on metric measure spaces and Minkowski/convex 3^d covering-ratio estimates on finite-dimensional normed spaces. (11 declarations; Pisier 1989; Vershynin 2018; Gromov 2007)
- *theorem, close match* — Space-form ball volume factors under nonpositive curvature and Lorentz-invariant area of closed geodesic balls in the hyperboloid model of the hyperbolic plane. (31 declarations; Gromov 2007; Ratcliffe 2006)

**Sources**: [Gromov 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; Vershynin 2018, *High-dimensional probability: An introduction with applications in data science*


