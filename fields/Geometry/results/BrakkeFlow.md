# Brakke Flow

Area `PaperLib.Geometry.BrakkeFlow` of DeepMind's PaperLib: 8 modules, 465 public theorems, 78 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConeSpectral` | 31 | Spectral, ODE, Gaussian-Cutoff, and Radial-Cone Optimization Estimates |
| `FlatBrakkeFlow` | 15 | Flat Hyperplane and Negative Witnesses for Integral Brakke Flows |
| `IntegralBrakkeFlow` | 84 | Integral Brakke Flows, Huisken Gaussian Density, Tangent Flows, and Cyclic Varifolds |
| `ParabolicGeometry` | 51 | Parabolic Spacetime Geometry, Spines, Covering, and Density Drop |
| `SelfShrinkerStability` | 114 | Self-Shrinker Classes, Asymptotic Cones, Stability Operator, and Weighted Norms |
| `SelfShrinkerTheory` | 28 | Self-Shrinker Hypersurfaces, Finite Ends, and `F`-Stationarity |
| `SphereEntropy` | 55 | Colding–Minicozzi Entropy, Stone's Sphere Entropy, and Generic Self-Shrinkers |
| `WeakSetFlow` | 87 | Classical Mean Curvature Flow, Weak Set Flow, and Level Set Flow |

### Spectral, ODE, Gaussian-Cutoff, and Radial-Cone Optimization Estimates

`PaperLib.Geometry.BrakkeFlow.ConeSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BrakkeFlow/ConeSpectral.lean) · 31 public theorems · 5 definitions · 980 lines

Under standard Lean axioms, scalar differential-inequality lower bounds, Gaussian blow-up scaling ratios, Euclidean Gaussian-weighted smooth cutoff energy estimates, and exact Gamma-function evaluations and spectral optimization for radial test functions on minimal cones with respect to the drift Laplacian $L = \Delta - \frac{1}{2} x \cdot \nabla + \frac{1}{2}$.

**Main declarations**

- **Exponential growth lower bound**: `MeasureTheory.exp_growth_of_hasDerivAt_ge_neg_mul`, `MeasureTheory.exp_growth_witness`, `MeasureTheory.exp_growth_not_of_faster_decay`.
- **Gaussian blow-up scaling ratio and Rayleigh divergence**: `MeasureTheory.gaussianBlowupRatio`, `MeasureTheory.gaussianBlowupRatio_def`, `MeasureTheory.gaussianBlowupRatio_pos`, `MeasureTheory.gaussianBlowupRatio_zero_right`, `MeasureTheory.gaussianBlowupRatio_zero_scale`, `MeasureTheory.gaussianBlowupRatio_eq_exp`, `MeasureTheory.tendsto_gaussianBlowupRatio_uniform`, `MeasureTheory.blowup_rayleigh_tendsto_atBot`.
- **Euclidean Gaussian-weighted cutoff energy vanishing**: `MeasureTheory.gaussianRadialCutoff`, `MeasureTheory.gaussianRadialCutoff_def`, `MeasureTheory.gaussianRadialCutoff_zero`, `MeasureTheory.contDiff_gaussianRadialCutoff`, `MeasureTheory.hasCompactSupport_gaussianRadialCutoff`, `MeasureTheory.gaussianRadialCutoff_eq_one_of_norm_le`, `MeasureTheory.gaussianRadialCutoff_eq_zero_of_norm_ge`, `MeasureTheory.gaussianRadialCutoff_mem_Icc`, `MeasureTheory.exists_gaussian_cutoff_rayleigh_lt`, `MeasureTheory.product_rayleigh_lt_add`.
- **Radial cone $L$-operator Rayleigh quotient, Gamma evaluation, and exact optimization**: `MeasureTheory.coneRadialRayleigh`, `MeasureTheory.coneRadialRayleigh_def`, `MeasureTheory.coneDelta`, `MeasureTheory.coneDelta_def`, `MeasureTheory.coneRadialGamma_integral`, `MeasureTheory.coneRadialRayleigh_integral_eq`, `MeasureTheory.exists_cone_radial_cutoff_rayleigh_lt`, `MeasureTheory.coneRadialRayleigh_ge_neg_one_sub_coneDelta`, `MeasureTheory.exists_coneRadialRayleigh_eq_min`, `MeasureTheory.sInf_coneRadialRayleigh_eq`, `MeasureTheory.coneRadialRayleigh_unbounded_below`, `MeasureTheory.coneDelta_pos`, `MeasureTheory.coneDelta_seven`, `MeasureTheory.tendsto_coneDelta_zero`.

**Literature-linked results**

- *theorem, exact match* — Gaussian blowup ratios, smooth radial cutoffs, and cone radial Rayleigh quotients for the drift stability operator. (4 declarations; Colding & Minicozzi 2012; Huisken 1990; Ecker 2004)
- *theorem, exact match* — Exact infimum of the radial Rayleigh quotient on cones and asymptotic vanishing of the dimensional gap delta. (5 declarations; Colding & Minicozzi 2012; Ecker 2004)

**Sources**: [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Simon 1983](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Colding & Minicozzi 2012](https://doi.org/10.4007/annals.2012.175.2.7), *Generic mean curvature flow I; generic singularities*; [Huisken 1990](https://doi.org/10.4310/jdg/1214444099), *Asymptotic behavior for singularities of the mean curvature flow*


### Flat Hyperplane and Negative Witnesses for Integral Brakke Flows

`PaperLib.Geometry.BrakkeFlow.FlatBrakkeFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BrakkeFlow/FlatBrakkeFlow.lean) · 15 public theorems · 1 definitions · 716 lines

Verified `0`-axiom positive and negative witnesses (under standard Lean axioms) for the integral Brakke flow API in `PaperLib.Geometry.BrakkeFlow.IntegralBrakkeFlow`:

- Static flat hyperplane `coordPlaneSubmodule (n + 1) n` as an integral `n`-Brakke flow, a cyclic integral `n`-varifold, a cyclic integral `n`-Brakke flow, a unit-regular `n`-Brakke flow with empty singular set, and its own Brakke tangent flow, with Huisken Gaussian `n`-density `1` on the hyperplane and `0` off it.
- Multiplicity-`2` flat hyperplane with Huisken Gaussian `n`-density `2`.
- Negative witnesses: Dirac mass failing `IsIntegralBrakkeFlowOn`, `IsCyclicIntegralVarifoldOn`, and `IsUnitRegularBrakkeFlow`, and the zero flow failing `IsSmoothMultiplicityOneMCFNhd`.

**Public declarations** (extracted from source; the module docstring lists none)

`isIntegralBrakkeFlowOn_flatPlane`, `isCyclicIntegralVarifoldOn_flatPlane`, `isCyclicIntegralBrakkeFlow_flatPlane`, `brakkeGaussianDensityRatio_flatPlane_eq_one`, `brakkeGaussianDensity_flatPlane_eq_one`, `brakkeGaussianDensity_flatPlane_eq_zero_of_notMem`, `isSmoothMultiplicityOneMCFNhd_flatPlane`, `isUnitRegularBrakkeFlow_flatPlane`, `brakkeFlowSingularSet_flatPlane_eq_empty`, `isBrakkeTangentFlowAt_flatPlane`, `brakkeGaussianDensity_two_smul_flatPlane_eq_two`, `not_isIntegralBrakkeFlowOn_dirac`, `not_isCyclicIntegralVarifoldOn_dirac`, `not_isUnitRegularBrakkeFlow_dirac`, `not_isSmoothMultiplicityOneMCFNhd_zero`

**Literature-linked results**

- *theorem, exact match* — Verification that static flat hyperplanes are cyclic integral Brakke flows with unit Gaussian density and empty singular set, plus Dirac counterexample. (6 declarations; Brakke 2015; Huisken 1990; White 2009)

**Sources**: [Brakke 2015](https://doi.org/10.1515/9781400867431), *The Motion of a Surface by Its Mean Curvature*; [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Simon 1983](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Huisken 1990](https://doi.org/10.4310/jdg/1214444099), *Asymptotic behavior for singularities of the mean curvature flow*; [White 2009](https://doi.org/10.1215/00127094-2009-019), *Currents and flat chains associated to varifolds, with an application to mean curvature flow*


### Integral Brakke Flows, Huisken Gaussian Density, Tangent Flows, and Cyclic Varifolds

`PaperLib.Geometry.BrakkeFlow.IntegralBrakkeFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BrakkeFlow/IntegralBrakkeFlow.lean) · 84 public theorems · 22 definitions · 1,167 lines

Canonical definitions and verified `0`-axiom API (under standard Lean axioms) for:

1. Backwards heat kernel `backwardsHeatKernel` (`ρ_{X₀}`), parabolic scaling invariance, Huisken Gaussian density ratio `brakkeGaussianDensityRatio` (`Θ_μ(X₀, r)`), monotonicity-to-limit convergence, and Huisken Gaussian density `brakkeGaussianDensity` (`Θ_μ(X₀)`).
2. Parabolic measure/flow dilations `parabolicDilateMeasure`, `parabolicDilateFlow`, Huisken density scaling, and self-similar MCF rescaling `rescaledFlowOfMCF`.
3. Orthogonal mean curvature `HasOrthogonalMeanCurvatureOn`, integral Brakke `X`-flows `IsIntegralBrakkeXFlowOn`, and integral Brakke flows `IsIntegralBrakkeFlowOn`.
4. Spacetime support `brakkeFlowSupport`, weak convergence `IsRadonWeakLimit` / `BrakkeFlowWeakLimit`, tangent flows `IsBrakkeTangentFlowAt` / `brakkeTangentFlowsAt`, smooth multiplicity-one neighborhoods `IsSmoothMultiplicityOneMCFNhd`, regular/singular sets `brakkeFlowRegularSet` / `brakkeFlowSingularSet`, and `IsUnitRegularBrakkeFlow`.
5. Cyclic integral varifolds `IsCyclicIntegralVarifoldOn` and cyclic Brakke flows `IsCyclicIntegralBrakkeFlow`.

**Public declarations** (extracted from source; the module docstring lists none)

`backwardsHeatKernel`, `backwardsHeatKernel_def`, `backwardsHeatKernel_apply`, `backwardsHeatKernel_of_lt`, `backwardsHeatKernel_of_le`, `backwardsHeatKernel_nonneg`, `backwardsHeatKernel_pos`, `backwardsHeatKernel_eq_mul_gaussianVarifoldWeight`, `backwardsHeatKernel_parabolicDil`, `brakkeGaussianDensityRatio`, `brakkeGaussianDensityRatio_def`, `brakkeGaussianDensityRatio_apply`, `brakkeGaussianDensityRatio_eq_lintegral_backwardsHeatKernel`, `brakkeGaussianDensityRatio_le_measureEntropy`, `brakkeGaussianDensityRatio_zero`, `brakkeGaussianDensityRatio_add`, `brakkeGaussianDensityRatio_smul`, `brakkeGaussianDensityRatio_mono`, `brakkeGaussianDensity`, `brakkeGaussianDensity_def`, `brakkeGaussianDensity_apply`, `brakkeGaussianDensity_zero`, `brakkeGaussianDensity_mono`, `tendsto_brakkeGaussianDensityRatio_of_monotoneOn`, `brakkeGaussianDensity_eq_of_const`, `parabolicDilateMeasure`, `parabolicDilateMeasure_def`, `parabolicDilateMeasure_apply`, `parabolicDilateMeasure_zero`, `parabolicDilateMeasure_one`, `parabolicDilateMeasure_one_zero`, `parabolicDilateMeasure_mul`, `parabolicDilateFlow`, `parabolicDilateFlow_def`, `parabolicDilateFlow_apply`, `measureGaussianArea_parabolicDilateMeasure`, `measureEntropy_parabolicDilateMeasure`, `brakkeGaussianDensityRatio_parabolicDilateFlow`, `brakkeGaussianDensityRatio_parabolicDilateFlow_zero`, `parabolicDilateFlow_one` …

**Literature-linked results**

- *theorem, exact match* — Backwards heat kernel, Huisken Gaussian density, parabolic rescalings, Brakke's inequality for integral varifold flows, and weak tangent-flow limits. (9 declarations; Brakke 2015; Huisken 1990; Ilmanen 1994; White 2005)
- *theorem, exact match* — Positivity of the backwards heat kernel and foundational implications for unit-regular and cyclic integral Brakke flows. (4 declarations; Brakke 2015; Huisken 1990; White 2009)

**Sources**: [Brakke 2015](https://doi.org/10.1515/9781400867431), *The Motion of a Surface by Its Mean Curvature*; [Simon 1983](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Huisken 1990](https://doi.org/10.4310/jdg/1214444099), *Asymptotic behavior for singularities of the mean curvature flow*; [Ilmanen 1994](https://doi.org/10.1090/memo/0520), *Elliptic regularization and partial regularity for motion by mean curvature*; [White 2005](https://doi.org/10.4007/annals.2005.161.1487), *A local regularity theorem for mean curvature flow*; [White 2009](https://doi.org/10.1215/00127094-2009-019), *Currents and flat chains associated to varifolds, with an application to mean curvature flow*


### Parabolic Spacetime Geometry, Spines, Covering, and Density Drop

`PaperLib.Geometry.BrakkeFlow.ParabolicGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BrakkeFlow/ParabolicGeometry.lean) · 51 public theorems · 7 definitions · 792 lines

Reusable parabolic spacetime geometry, spacetime spines, quantitative parabolic tube covering, and upper-semicontinuous density-drop infrastructure on `E × ℝ` (`namespace MeasureTheory`).

**Main declarations**

- `MeasureTheory.parabolicBall`, `MeasureTheory.parabolicBall_def`, `MeasureTheory.mem_parabolicBall_iff`, `MeasureTheory.isOpen_parabolicBall`, `MeasureTheory.mem_parabolicBall_self`, `MeasureTheory.mem_parabolicBall_comm`, `MeasureTheory.parabolicBall_mono`, `MeasureTheory.parabolicBall_eq_empty_of_nonpos`, `MeasureTheory.parabolicBall_add`.
- `MeasureTheory.parabolicDist`, `MeasureTheory.parabolicDist_def`, `MeasureTheory.parabolicDist_nonneg`, `MeasureTheory.parabolicDist_self`, `MeasureTheory.parabolicDist_comm`, `MeasureTheory.parabolicDist_eq_zero`, `MeasureTheory.parabolicDist_triangle`, `MeasureTheory.parabolicDist_add_right`, `MeasureTheory.mem_parabolicBall_iff_parabolicDist_lt`.
- `MeasureTheory.parabolicDil`, `MeasureTheory.parabolicDil_def`, `MeasureTheory.parabolicDil_one`, `MeasureTheory.parabolicDil_mul`, `MeasureTheory.parabolicDil_add`, `MeasureTheory.parabolicDil_sub`, `MeasureTheory.parabolicDil_zero`, `MeasureTheory.zero_parabolicDil`, `MeasureTheory.parabolicDist_parabolicDil`, `MeasureTheory.image_parabolicDil_parabolicBall`.
- `MeasureTheory.parabolicTube`, `MeasureTheory.parabolicTube_def`, `MeasureTheory.mem_parabolicTube_iff`, `MeasureTheory.isOpen_parabolicTube`, `MeasureTheory.subset_parabolicTube`, `MeasureTheory.parabolicTube_mono`, `MeasureTheory.parabolicTube_union`, `MeasureTheory.iInter_parabolicTube_eq_closure`.
- `MeasureTheory.IsSpacetimeSpine`, `MeasureTheory.isSpacetimeSpine_def`, `MeasureTheory.isSpacetimeSpine_iff`, `MeasureTheory.isSpacetimeSpine_prod_zero`, `MeasureTheory.isSpacetimeSpine_prod_univ`, `MeasureTheory.IsSpacetimeSpine.zero_mem`, `MeasureTheory.IsSpacetimeSpine.isClosed`.
- `MeasureTheory.parabolicSpineDim`, `MeasureTheory.parabolicSpineDim_def`, `MeasureTheory.parabolicSpineDim_prod_zero`, `MeasureTheory.parabolicSpineDim_prod_univ`, `MeasureTheory.IsSpacetimeSpine.parabolicSpineDim_le`, `MeasureTheory.IsSpacetimeSpine.parabolicSpineDim_le_of_ne_univ`.
- `MeasureTheory.exists_parabolicBall_cover_of_subset_parabolicTube`.
- `MeasureTheory.isOpen_and_dense_eq_bot_of_usc_liminf_drop`.

**Literature-linked results**

- *theorem, exact match* — Parabolic spacetime balls, metric, dilations, invariant spacetime spines, and parabolic spine dimension. (6 declarations; White 2005; Ilmanen 1994; Ecker 2004)
- *theorem, exact match* — Openness/density of liminf density-drop loci and parabolic spine dimension computations. (5 declarations; White 2005; Ecker 2004)

**Sources**: [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [White 2005](https://doi.org/10.4007/annals.2005.161.1487), *A local regularity theorem for mean curvature flow*; [Ilmanen 1994](https://doi.org/10.1090/memo/0520), *Elliptic regularization and partial regularity for motion by mean curvature*


### Self-Shrinker Classes, Asymptotic Cones, Stability Operator, and Weighted Norms

`PaperLib.Geometry.BrakkeFlow.SelfShrinkerStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BrakkeFlow/SelfShrinkerStability.lean) · 114 public theorems · 19 definitions · 1,227 lines

Canonical, paper-independent definitions and verified API under standard Lean axioms for self-shrinker hypersurface classes, the Gaussian `F`-functional and entropy, asymptotic cones at zero, curvature conventions, the Gaussian weighted `L^2_W` inner product, Colding–Minicozzi's drift Laplacian `ℒ` and stability operator `L`, and conical and semi-global weighted Hölder norms:

1. **Shrinker classes, `F`-functional, and entropy**: `selfShrinkerClass`, `IsFlatHyperplane`, `nonFlatSelfShrinkerClass`, `shrinkerFFunctional`, `hypersurfaceEntropy`, `selfShrinkerClassEntropyLt`, `IsSelfShrinkerPair`, entropy inequalities, flat-plane computations, and witnesses.
2. **Asymptotic cone at zero**: `selfShrinkerConeAtZero`, closedness, positive dilation invariance, origin membership, bounded-set collapse, linear and affine subspace limits, and witnesses.
3. **Curvature conventions, `L^2_W`, and stability operator `L`**: `shrinkerScalarMeanCurvature`, `gaussianWeightedInner`, `gaussianWeightedNormSq`, `shrinkerDriftLaplacian`, `shrinkerStabilityOperator`, bilinearity/symmetry/positivity, relation to `shrinkerFFunctional`, and flat-plane and round-sphere witnesses.
4. **Weighted Hölder and semi-global norms**: `conicalWeightedCkNorm`, `conicalWeightedHolderSeminorm`, `conicalWeightedHolderNorm`, `unweightedHolderNorm`, `semiGlobalCylNorm`, `semiGlobalShrinkerNorm`, vanishing, monotonicity, comparison bounds, and finite vs. infinite witnesses.

**Main declarations**

- `MeasureTheory.selfShrinkerClass`, `MeasureTheory.IsFlatHyperplane`, `MeasureTheory.nonFlatSelfShrinkerClass`, `MeasureTheory.shrinkerFFunctional`, `MeasureTheory.hypersurfaceEntropy`, `MeasureTheory.selfShrinkerClassEntropyLt`, `MeasureTheory.IsSelfShrinkerPair`
- `MeasureTheory.selfShrinkerConeAtZero`
- `MeasureTheory.shrinkerScalarMeanCurvature`, `MeasureTheory.gaussianWeightedInner`, `MeasureTheory.gaussianWeightedNormSq`, `MeasureTheory.shrinkerDriftLaplacian`, `MeasureTheory.shrinkerStabilityOperator`
- `MeasureTheory.conicalWeightedCkNorm`, `MeasureTheory.conicalWeightedHolderSeminorm`, `MeasureTheory.conicalWeightedHolderNorm`, `MeasureTheory.unweightedHolderNorm`, `MeasureTheory.semiGlobalCylNorm`, `MeasureTheory.semiGlobalShrinkerNorm`

**Literature-linked results**

- *theorem, exact match* — Self-shrinker moduli classes, Colding-Minicozzi F-functional and entropy, asymptotic cones, and Gaussian-weighted drift Laplacian. (8 declarations; Colding & Minicozzi 2012; Huisken 1990; Bernstein & Wang 2016)
- *theorem, exact match* — Monotonicity and normalization properties of conically weighted C^{k,alpha}_d norms on self-shrinkers. (4 declarations; Colding & Minicozzi 2012; Bernstein & Wang 2016)

**Sources**: [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Simon 1983](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Colding & Minicozzi 2012](https://doi.org/10.4007/annals.2012.175.2.7), *Generic mean curvature flow I; generic singularities*; [Huisken 1990](https://doi.org/10.4310/jdg/1214444099), *Asymptotic behavior for singularities of the mean curvature flow*; [Bernstein & Wang 2016](https://doi.org/10.1007/s00222-016-0659-3), *A sharp lower bound for the entropy of closed hypersurfaces up to dimension six*


### Self-Shrinker Hypersurfaces, Finite Ends, and `F`-Stationarity

`PaperLib.Geometry.BrakkeFlow.SelfShrinkerTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BrakkeFlow/SelfShrinkerTheory.lean) · 28 public theorems · 4 definitions · 1,152 lines

Canonical, paper-independent definitions and verified API under standard Lean axioms for smooth properly embedded self-shrinkers in `ℝ^{n+1}`, finite-end topology, `F`-stationary varifolds, and flat vs. shifted hyperplane witnesses:

1. **Finite ends**: `HasFiniteEnds`, closed-ball characterization, bounded-set and subspace finiteness, and countable parallel lines counterexample.
2. **Properly embedded hypersurfaces and smooth self-shrinkers**: `IsProperlyEmbeddedHypersurface`, `IsSmoothSelfShrinkerHypersurface`, `IsFStationaryVarifoldOn`, `HasGeneralizedMeanCurvatureOn.isFStationaryVarifoldOn`, flat-plane self-shrinker witnesses, and shifted affine hyperplane non-stationarity witnesses.

**Main declarations**

- `MeasureTheory.HasFiniteEnds`
- `MeasureTheory.IsProperlyEmbeddedHypersurface`
- `MeasureTheory.IsSmoothSelfShrinkerHypersurface`
- `MeasureTheory.IsFStationaryVarifoldOn`
- `MeasureTheory.HasGeneralizedMeanCurvatureOn.isFStationaryVarifoldOn`
- `MeasureTheory.not_isFStationaryVarifoldOn_shiftedPlane`
- `MeasureTheory.not_isSmoothSelfShrinkerHypersurface_shiftedPlane`

**Literature-linked results**

- *theorem, exact match* — Finite-ends predicate, properly embedded smooth self-shrinker hypersurfaces, and F-stationary varifolds. (4 declarations; Huisken 1990; Colding & Minicozzi 2012; Ilmanen 1994)
- *theorem, exact match* — F-stationarity of flat hyperplanes through the origin and failure for shifted hyperplanes. (5 declarations; Huisken 1990; Colding & Minicozzi 2012)

**Sources**: [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Simon 1983](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Huisken 1990](https://doi.org/10.4310/jdg/1214444099), *Asymptotic behavior for singularities of the mean curvature flow*; [Colding & Minicozzi 2012](https://doi.org/10.4007/annals.2012.175.2.7), *Generic mean curvature flow I; generic singularities*; [Ilmanen 1994](https://doi.org/10.1090/memo/0520), *Elliptic regularization and partial regularity for motion by mean curvature*


### Colding–Minicozzi Entropy, Stone's Sphere Entropy, and Generic Self-Shrinkers

`PaperLib.Geometry.BrakkeFlow.SphereEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BrakkeFlow/SphereEntropy.lean) · 55 public theorems · 7 definitions · 937 lines

This module formalizes the measure-theoretic and varifold-theoretic Gaussian `F`-functional in `ℝ≥0∞`, Colding–Minicozzi entropy with its invariance and Euclidean product properties, Stone's exact sphere entropy sequence and strict monotonicity, and the class of generic self-shrinkers `S_n^{gen}` in `ℝ^{n+1}`:

1. **Measure and varifold entropy**: `measureGaussianArea`, `measureEntropy`, `gaussianAreaENNReal`, `coldingMinicozziEntropy`, bridge to `gaussianAreaFunctional`, invariance under translations, linear isometries, parabolic dilations, and Euclidean product stabilization (`measureEntropy_prod_volume`), and unit entropy of flat `k`-planes.
2. **Stone's sphere entropy**: `sphereEntropy` (`sphereEntropy 0 = 2`, `sphereEntropy 1 = √(2π / e)`, `sphereEntropy 2 = 4 / e`), sharp numerical bounds (`sphereEntropy 2 < 3/2 < sphereEntropy 1 < 2`, `√2 < sphereEntropy j` for `1 ≤ j`), and strict antitonicity (`strictAnti_sphereEntropy`).
3. **Generic self-shrinkers**: `standardShrinkerCylinder` and `IsGenericShrinkerSet`, closure under linear isometries, topological closedness, origin exclusion, and witnesses.

**Main declarations**

- `MeasureTheory.measureGaussianArea`, `MeasureTheory.measureEntropy`, `MeasureTheory.gaussianAreaENNReal`, `MeasureTheory.coldingMinicozziEntropy`
- `MeasureTheory.measureEntropy_map_add`, `MeasureTheory.measureEntropy_map_linearIsometryEquiv`, `MeasureTheory.measureEntropy_smul_map_smul`, `MeasureTheory.measureEntropy_prod_volume`, `MeasureTheory.coldingMinicozziEntropy_flatPlaneVarifold`
- `MeasureTheory.sphereEntropy`, `MeasureTheory.sphereEntropy_one`, `MeasureTheory.sphereEntropy_two`, `MeasureTheory.strictAntiOn_sphereEntropy`, `MeasureTheory.strictAnti_sphereEntropy`, `MeasureTheory.sqrt_two_lt_sphereEntropy`
- `MeasureTheory.standardShrinkerCylinder`, `MeasureTheory.IsGenericShrinkerSet`, `MeasureTheory.IsGenericShrinkerSet.image_linearIsometryEquiv`, `MeasureTheory.IsGenericShrinkerSet.isClosed`, `MeasureTheory.zero_notMem_of_isGenericShrinkerSet`

**Literature-linked results**

- *theorem, exact match* — Gaussian surface area, Colding-Minicozzi entropy, Stone's sphere entropy, and generic round shrinking cylinders S^k x R^{n-k}. (6 declarations; Colding & Minicozzi 2012; Stone 1994; Bernstein & Wang 2016)
- *theorem, exact match* — Gaussian-area domination by entropy, orthogonal invariance of generic shrinkers, and separation of cylinders from flat hyperplanes. (4 declarations; Colding & Minicozzi 2012; Stone 1994)

**Sources**: [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Colding & Minicozzi 2012](https://doi.org/10.4007/annals.2012.175.2.7), *Generic mean curvature flow I; generic singularities*; [Stone 1994](https://doi.org/10.1007/bf01192093), *A density function and the structure of singularities of the mean curvature flow*; [Bernstein & Wang 2016](https://doi.org/10.1007/s00222-016-0659-3), *A sharp lower bound for the entropy of closed hypersurfaces up to dimension six*


### Classical Mean Curvature Flow, Weak Set Flow, and Level Set Flow

`PaperLib.Geometry.BrakkeFlow.WeakSetFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/BrakkeFlow/WeakSetFlow.lean) · 87 public theorems · 13 definitions · 1,337 lines

Canonical spacetime slice operations, classical mean curvature flow of compact hypersurfaces (possibly with boundary) and their parabolic heat boundaries, Ilmanen–White weak set flows, maximal level set flows, non-fattening, and shrinking-sphere witnesses in `ℝ^{n+1} × ℝ` (`namespace MeasureTheory`).

**Main declarations**

- **Spacetime time projection and slices**: `MeasureTheory.spacetimeTime`, `MeasureTheory.spacetimeSlice`, and their algebraic, order, topological, and parabolic-ball API.
- **Classical mean curvature flow**: `MeasureTheory.manifoldMeanCurvatureVector`, `MeasureTheory.IsClassicalMCFParam`, `MeasureTheory.classicalMCFTrack`, `MeasureTheory.classicalMCFHeatBoundary`, `MeasureTheory.IsClassicalMCF`.
- **Weak set flow and level set flow**: `MeasureTheory.IsWeakSetFlow`, `MeasureTheory.levelSetFlowComplementSeq`, `MeasureTheory.levelSetFlow`, `MeasureTheory.levelSetFlowSlice`, `MeasureTheory.IsNonFatteningLevelSetFlow`, `MeasureTheory.levelSetFlow_slice_zero`, `MeasureTheory.subset_levelSetFlow_of_isWeakSetFlow`.
- **Shrinking-sphere and separating witnesses**: `MeasureTheory.shrinkingSphereFlow`, `MeasureTheory.isClassicalMCFParam_shrinkingSphere`, `MeasureTheory.isClassicalMCF_shrinkingSphere`, `MeasureTheory.exists_isClassicalMCF`, `MeasureTheory.not_isClassicalMCF_singleton`, `MeasureTheory.not_isClassicalMCF_stationarySphere`, `MeasureTheory.levelSetFlow_empty_eq_empty`, `MeasureTheory.isNonFatteningLevelSetFlow_singleton`, `MeasureTheory.not_isNonFatteningLevelSetFlow_ball`.

**Literature-linked results**

- *theorem, exact match* — Classical mean curvature flow tracks, avoidance-based weak set flows, maximal level set flows, and non-fattening predicate. (6 declarations; Evans & Spruck 1991; Chen, Giga & Goto 1991; Ilmanen 1994; White 1995)
- *theorem, exact match* — Non-stationarity of round spheres under MCF and non-fattening / fattening boundary witnesses. (4 declarations; Evans & Spruck 1991; Ilmanen 1994; White 1995)

**Sources**: [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Brakke 2015](https://doi.org/10.1515/9781400867431), *The Motion of a Surface by Its Mean Curvature*; [Evans & Spruck 1991](https://doi.org/10.4310/jdg/1214446559), *Motion of level sets by mean curvature. I*; [Chen, Giga & Goto 1991](https://doi.org/10.4310/jdg/1214446564), *Uniqueness and existence of viscosity solutions of generalized mean curvature flow equations*; [Ilmanen 1994](https://doi.org/10.1090/memo/0520), *Elliptic regularization and partial regularity for motion by mean curvature*; [White 1995](https://doi.org/10.4310/cag.1995.v3.n2.a5), *The topology of hypersurfaces moving by mean curvature*


