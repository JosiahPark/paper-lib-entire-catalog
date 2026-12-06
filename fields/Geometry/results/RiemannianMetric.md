# Riemannian Metric

Area `PaperLib.Geometry.RiemannianMetric` of DeepMind's PaperLib: 19 modules, 534 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConeTransport/Automorphism` | 24 | Cone Automorphism Group and Smooth Submersion onto Positive Densities |
| `ConeTransport/Basic` | 65 | Scaled Metric Cones, Cone $L^2$ Spaces, and Pushforward Measures |
| `ConeTransport/BiLipAction` | 53 | Oriented Bi-Lipschitz Homeomorphisms and Half-Density Action on Cone $L^2$ |
| `ConeTransport/BoxCovering` | 2 | Open-Set Coordinate-Box Covering and 1D Coordinate Slicing |
| `ConeTransport/BoxMatching` | 19 | Chart Jacobian, Basis-Aligned Linearization, and Multi-Box Matching |
| `ConeTransport/BoxVolume` | 19 | Chart-Box Riemannian Volume Bounds, Slicing, and Covering Families |
| `ConeTransport/ChartBox` | 12 | Positive-Determinant Local Linearization, Coordinate Boxes, and Multi-Box Matching |
| `ConeTransport/DiffeoToolkit` | 18 | Differential-Topology Diffeomorphism Toolkit on Interior Charts |
| `ConeTransport/FlowRealization` | 9 | WFR Continuity Bound, Gauge Upper Bound, and Simple-Step Cone Approximation |
| `ConeTransport/Realization` | 9 | Global WFR–Cone Orbit Isometry and Surjectivity of Pushforward |
| `ConeTransport/StepRealization` | 1 | Smooth Diffeomorphism Realization for Nonempty Cone-Step Densities |
| `DistanceVolume` | 39 | Geodesic Distance Determination, Comparison, and Volume Density Ratios |
| `DpAsymptoticRigidity` | 4 | Blow-Up Asymptotic and Riemannian Isometry Rigidity of the `d_p` Distance |
| `DpEuclideanLocalization` | 1 | Scale-Invariant Euclidean Localization for the `d_p` Constant |
| `DpRigidity` | 16 | The `d_p` Distance: Scaling, Universal Euclidean Constant, and Continuity |
| `EmbeddingQuotient` | 61 | Induced Metrics from Ambient Chord Distances and Rigid-Motion Embedding Quotients |
| `RelativeSpectral` | 94 | Relative Spectral Geometry, Hilbert–Schmidt Metric Norms, and Cotangent Inequalities |
| `SingularMetric` | 59 | Singular Riemannian Metrics, Pullbacks, and Piecewise $C^1$ Pseudolength |
| `SingularPseudoDist` | 29 | Singular Riemannian Pseudodistance and the Kolmogorov Metric Quotient |

### Cone Automorphism Group and Smooth Submersion onto Positive Densities

`PaperLib.Geometry.RiemannianMetric.ConeTransport.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/Automorphism.lean) · 24 public theorems · 3 definitions · 431 lines

This module develops the smooth automorphism group $\mathrm{Aut}(\mathcal{C}(N)) \cong \mathrm{Diff}(N) \ltimes C^\infty(N, \mathbb{R}^+)$ of the metric cone over a smooth manifold $N$, its embedding into the cone $L^2$ space $L^2(N, \mathcal{C}(N); \mu_N)$, and the smooth submersion $\pi_0 : \mathrm{Aut}(\mathcal{C}(N)) \to \mathcal{M}(N)$ sending $(\varphi, f)$ to $\varphi_*(f^2 \mu_N)$.

**Main declarations**

- `Manifold.ConeAut`: bundled smooth diffeomorphisms paired with strictly positive smooth densities on $N$, equipped with the semidirect-product `Group` instance.
- `Manifold.coneAutToConeL2`: canonical embedding of `Manifold.ConeAut I N` into `MeasureTheory.ConeL2 (TauCeti.riemannianVolume I N)` with continuity and injectivity (`Manifold.coneAutToConeL2_injective`, `Manifold.eq_of_coneAutToConeL2_ae_eq`).
- `Manifold.coneAutSubmersion`: smooth submersion $\pi_0(\varphi, f) = \varphi_*(f^2 \mu_N)$ as a finite Borel measure on $N$.
- `Manifold.conePushforwardMeasure_coneAutToConeL2_eq_submersion`: commuting diagram relating `conePushforwardMeasure` and `coneAutSubmersion`.
- `Manifold.wfrDist_coneAutSubmersion_eq_iInf_coneL2Dist`: Wasserstein–Fisher–Rao distance between smooth densities equals the $\Gamma(N)$-orbit distance in $L^2(N, \mathcal{C}(N))$.
- `Manifold.exists_coneAut_sphere_witness`: concrete non-vacuity witness on $S^2$.

**Sources**: [Chizat, Peyré, Schmitzer & Vialard 2018](https://doi.org/10.1016/j.jfa.2018.03.008), *Unbalanced optimal transport: Dynamic and Kantorovich formulations*; [Liero, Mielke & Savaré 2017](https://doi.org/10.1007/s00222-017-0759-8), *Optimal Entropy-Transport problems and a new Hellinger–Kantorovich distance between positive measures*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Scaled Metric Cones, Cone $L^2$ Spaces, and Pushforward Measures

`PaperLib.Geometry.RiemannianMetric.ConeTransport.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/Basic.lean) · 65 public theorems · 12 definitions · 1,200 lines

Flags: 1 formalization caveat

This module develops the measure-theoretic and metric foundations of cone-valued $L^2$ spaces $L^2(M, \mathcal{C}(N))$ over an arbitrary measure space $(M, m)$ and pseudometric or metric space $N$:

1. **Scaled metric cone**: the parameter-scaled cone distance `Metric.coneScaledDist`, its law-of-cosines identity `Metric.coneScaledDist_sq` (using `MeasureTheory.wfrKernel`), bi-Lipschitz equivalence with `Metric.coneDist`, and canonical Borel measurable, second-countable, and complete metric structures on `Metric.MetricCone N`.
2. **Cone $L^2$ space**: `MeasureTheory.ConeL2`, radial and angular projections `hatRad` and `dirPart`, the $L^2$ metric `coneL2Dist`, squared integral decompositions `coneL2Dist_sq_eq` and `coneL2Dist_sq_eq_hatRad`, triangle inequality `coneL2Dist_triangle`, and metric completeness `exists_tendsto_coneL2Dist_of_cauchy`.
3. **Normalized source and pushforward measures**: the radial-square density measure `coneSourceMeasure` ($r^2 \, m$, independent of $\delta$) and directional pushforward measure `conePushforwardMeasure`, basepoint independence `conePushforwardMeasure_indep_base`, and Lebesgue/Bochner integration formulas.

**Main declarations**

- `Metric.coneScaledDist`, `Metric.coneScaledDist_sq`, `Metric.MetricCone.dirOr`, `Metric.MetricCone.instMeasurableSpace`, `Metric.MetricCone.instSecondCountableTopology`, `Metric.MetricCone.instCompleteSpace`
- `MeasureTheory.ConeL2`, `MeasureTheory.hatRad`, `MeasureTheory.dirPart`, `MeasureTheory.coneL2Dist`, `MeasureTheory.coneL2Dist_sq_eq`, `MeasureTheory.coneL2Dist_sq_eq_hatRad`, `MeasureTheory.coneL2Dist_triangle`, `MeasureTheory.exists_tendsto_coneL2Dist_of_cauchy`
- `MeasureTheory.coneSourceMeasure`, `MeasureTheory.conePushforwardMeasure`, `MeasureTheory.isFiniteMeasure_conePushforwardMeasure`, `MeasureTheory.conePushforwardMeasure_constVertex`, `MeasureTheory.conePushforwardMeasure_indep_base`, `MeasureTheory.lintegral_conePushforwardMeasure`, `MeasureTheory.conePushforwardMeasure_eq_integral`, `MeasureTheory.exists_coneL2_pushforward_dirac_witness`

**Sources**: [Chizat, Peyré, Schmitzer & Vialard 2018](https://doi.org/10.1016/j.jfa.2018.03.008), *Unbalanced optimal transport: Dynamic and Kantorovich formulations*; [Liero, Mielke & Savaré 2017](https://doi.org/10.1007/s00222-017-0759-8), *Optimal Entropy-Transport problems and a new Hellinger–Kantorovich distance between positive measures*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure theory. Vol. I, II*


### Oriented Bi-Lipschitz Homeomorphisms and Half-Density Action on Cone $L^2$

`PaperLib.Geometry.RiemannianMetric.ConeTransport.BiLipAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/BiLipAction.lean) · 53 public theorems · 8 definitions · 1,343 lines

This module develops the group $\Gamma(M)$ of orientation-preserving locally bi-Lipschitz homeomorphisms of a smooth oriented Riemannian manifold $M$ (with or without boundary) and its measure-preserving isometric right half-density action on `MeasureTheory.ConeL2`:

1. **Locally Lipschitz maps on manifolds with corners**: `Manifold.IsLocallyLipschitz`, closure under composition, inclusion of $C^1$ maps, chartwise null-set preservation, and Rademacher's a.e. manifold differentiability theorem `Manifold.IsLocallyLipschitz.ae_mdifferentiableAt`.
2. **Group $\Gamma(M)$ of oriented bi-Lipschitz homeomorphisms**: `Manifold.OrientedBiLipDiffeo` equipped with a `Group` structure (`refl`, `symm`, `trans`, `*`, `⁻¹`), canonical embedding `Manifold.OrientedBiLipDiffeo.ofDiffeomorph` of orientation-preserving smooth diffeomorphisms, strict Borel measurability and positivity a.e. of the Riemannian Jacobian `Manifold.OrientedBiLipDiffeo.jacobian`, and global bi-Lipschitz change-of-variables formulas (`map_withDensity_jacobian`, `lintegral_jacobian_mul_comp`, `integral_jacobian_smul_comp`, `integral_jacobian_mul_comp`) proved via the Lipschitz area formula without requiring $C^1$ regularity.
3. **Isometric right half-density action on `ConeL2`**: `Manifold.coneAct`, invariance of the cone $L^2$ distance `Manifold.coneL2Dist_coneAct_right`, and invariance of the cone pushforward measure `Manifold.conePushforwardMeasure_coneAct`.

**Main declarations**

- `Manifold.IsLocallyLipschitz`, `Manifold.IsLocallyLipschitz.comp`, `Manifold.IsLocallyLipschitz.of_contMDiff`, `Manifold.IsLocallyLipschitz.isNullSet_image`, `Manifold.IsLocallyLipschitz.ae_mdifferentiableAt`
- `Manifold.OrientedBiLipDiffeo`, `Manifold.OrientedBiLipDiffeo.refl`, `Manifold.OrientedBiLipDiffeo.symm`, `Manifold.OrientedBiLipDiffeo.trans`, `Manifold.OrientedBiLipDiffeo.ofDiffeomorph`, `Manifold.OrientedBiLipDiffeo.jacobian`, `Manifold.OrientedBiLipDiffeo.ae_jacobian_pos`, `Manifold.OrientedBiLipDiffeo.map_withDensity_jacobian`, `Manifold.OrientedBiLipDiffeo.lintegral_jacobian_mul_comp`, `Manifold.OrientedBiLipDiffeo.integral_jacobian_smul_comp`, `Manifold.OrientedBiLipDiffeo.integral_jacobian_mul_comp`
- `Manifold.coneAct`, `Manifold.coneL2Dist_coneAct_right`, `Manifold.coneSourceMeasure_coneAct`, `Manifold.conePushforwardMeasure_coneAct`

**Sources**: [Chizat, Peyré, Schmitzer & Vialard 2018](https://doi.org/10.1016/j.jfa.2018.03.008), *Unbalanced optimal transport: Dynamic and Kantorovich formulations*; [Liero, Mielke & Savaré 2017](https://doi.org/10.1007/s00222-017-0759-8), *Optimal Entropy-Transport problems and a new Hellinger–Kantorovich distance between positive measures*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*


### Open-Set Coordinate-Box Covering and 1D Coordinate Slicing

`PaperLib.Geometry.RiemannianMetric.ConeTransport.BoxCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/BoxCovering.lean) · 2 public theorems · 0 definitions · 870 lines

Reusable Layer 3 Riemannian-volume box-covering and slicing infrastructure for smooth realization:

1. **`Manifold.exists_fin_boxes_subset_isOpen`**: covers all but `ε₀` of the Riemannian volume of any finite-volume open subset `W ⊆ I.interior M` by finitely many pairwise disjoint chart coordinate boxes on each of which `TauCeti.chartVolumeDensity` oscillates by at most a factor `1 + η`.
2. **`MeasureTheory.coordBox_slice_coordZero`**: slices any coordinate box `closedCoordBox b c w` along coordinate `0` into `k` pairwise disjoint coordinate sub-boxes whose `b.addHaar` measures equal `(1 - δ_gap) * p i` times the measure of the parent box.

**Main declarations**

- `Manifold.exists_fin_boxes_subset_isOpen`
- `MeasureTheory.coordBox_slice_coordZero`

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure theory. Vol. I, II*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Chart Jacobian, Basis-Aligned Linearization, and Multi-Box Matching

`PaperLib.Geometry.RiemannianMetric.ConeTransport.BoxMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/BoxMatching.lean) · 19 public theorems · 4 definitions · 1,482 lines

Layer 3 differential-topology and Riemannian-volume box-matching infrastructure:

1. **Chart Jacobian (`jacobian_ofDiffeomorph_mul_chartVolumeDensity_eq`, `jacobian_ofDiffeomorph_eq_of_affine`)**: expresses the Jacobian of `Φ : M ≃ₘ^∞⟮I, I⟯ M` at interior points in terms of coordinate Fréchet determinants and `TauCeti.chartVolumeDensity`.
2. **Basis-aligned chart linearization (`flipZeroCLE`, `chartAlignCLE`, `exists_linearize_local_at_chart`, `exists_isOrientationPreserving_chartAffine_near_fin`)**: simultaneously linearizes an orientation-preserving diffeomorphism around finitely many interior points into exact affine chart maps `c_T + (B₂ ∘ B₁)(p - c_S)`.
3. **Multi-box matching (`exists_diffeomorph_match_boxes`)**: constructs a global orientation-preserving `Φ : M ≃ₘ^∞⟮I, I⟯ M` mapping shrunk source boxes affinely onto target boxes.

**Main declarations**

- `Manifold.jacobian_ofDiffeomorph_mul_chartVolumeDensity_eq`, `Manifold.jacobian_ofDiffeomorph_eq_of_affine`
- `Diffeomorph.flipZeroCLE`, `Diffeomorph.chartAlignCLE`
- `Diffeomorph.exists_linearize_local_at_chart`, `Diffeomorph.exists_isOrientationPreserving_chartAffine_near_fin`
- `Diffeomorph.exists_diffeomorph_match_boxes`

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Chart-Box Riemannian Volume Bounds, Slicing, and Covering Families

`PaperLib.Geometry.RiemannianMetric.ConeTransport.BoxVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/BoxVolume.lean) · 19 public theorems · 0 definitions · 1,289 lines

Reusable analytic, discrete-weight, coordinate-box volume, and finite open-covering infrastructure for smooth diffeomorphism realization in `ConeTransport`:

- Integral Cauchy–Schwarz and WFR-kernel bounds (`setIntegral_mul_le_sqrt_sq_mul`, `abs_setIntegral_mul_wfrKernel_le`, `integrable_rad_mul`).
- Strict positive discrete WFR weight extraction (`exists_strict_discrete_weights_wfrDist_sq_add_gt`) and empty-support cone-step baseline (`coneStep_empty_case_lt`).
- Chart coordinate-box Riemannian volume bounds (`measureReal_extChartAt_symm_closedCoordBox_bounds`, `closedCoordBox_subset_ball_bounds`, `setIntegral_sqrt_jacobian_bounds`), `Fintype` coordinate slicing (`coordBox_slice_fintype`), and disjoint finite chart-box families covering open sets up to prescribed measure defect (`exists_boxes_cover_family`).

**Main declarations**

- `Manifold.setIntegral_mul_le_sqrt_sq_mul`, `Manifold.abs_setIntegral_mul_wfrKernel_le`, `Manifold.integrable_rad_mul`
- `Manifold.coneStep_empty_case_lt`, `Manifold.exists_strict_discrete_weights_wfrDist_sq_add_gt`
- `Manifold.coordBox_slice_fintype`, `Manifold.measureReal_extChartAt_symm_closedCoordBox_bounds`, `Manifold.closedCoordBox_subset_ball_bounds`, `Manifold.setIntegral_sqrt_jacobian_bounds`, `Manifold.exists_boxes_cover_family`

**Sources**: [Chizat, Peyré, Schmitzer & Vialard 2018](https://doi.org/10.1016/j.jfa.2018.03.008), *Unbalanced optimal transport: Dynamic and Kantorovich formulations*; [Liero, Mielke & Savaré 2017](https://doi.org/10.1007/s00222-017-0759-8), *Optimal Entropy-Transport problems and a new Hellinger–Kantorovich distance between positive measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure theory. Vol. I, II*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*


### Positive-Determinant Local Linearization, Coordinate Boxes, and Multi-Box Matching

`PaperLib.Geometry.RiemannianMetric.ConeTransport.ChartBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/ChartBox.lean) · 12 public theorems · 6 definitions · 1,478 lines

Reusable Layer 3 differential-topology and Riemannian-chart box infrastructure supporting smooth realization on manifolds with or without boundary:

1. **`GL⁺(E)` local linearization germs (`RealizableGerm`, `realizableGerm_of_det_pos`)**: every orientation-preserving linear automorphism `L : E ≃L[ℝ] E` (`0 < L.toLinearMap.det`) is realizable as the local germ around any point `c₀ : E` of an orientation-preserving `C^n` diffeomorphism supported in an arbitrary ball `ball c₀ R`, proved by factoring through `SL(d, ℝ)` via `SpecialLinearGroup.diagonal_transvection_induction'`, $N$-th roots of transvections and positive scalings, and planar rotations.
2. **Coordinate box contraction diffeomorphisms (`exists_diffeomorph_real_scale_compact`, `coordBox`, `closedCoordBox`, `exists_diffeomorph_box_contract`)**: 1D and $d$-dimensional smooth diffeomorphisms compactly supported in open coordinate boxes that contract prescribed inner boxes linearly onto uniform cubes.

**Main declarations**

- `Diffeomorph.RealizableGerm`, `Diffeomorph.realizableGerm_of_det_pos`
- `Diffeomorph.exists_diffeomorph_real_scale_compact`
- `MeasureTheory.coordBox`, `MeasureTheory.closedCoordBox`
- `Diffeomorph.exists_diffeomorph_box_contract`

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure theory. Vol. I, II*


### Differential-Topology Diffeomorphism Toolkit on Interior Charts

`PaperLib.Geometry.RiemannianMetric.ConeTransport.DiffeoToolkit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/DiffeoToolkit.lean) · 18 public theorems · 1 definitions · 1,489 lines

Pure differential-topology and Riemannian-nullness results on manifolds with or without boundary modelled on finite-dimensional real normed spaces of dimension `≥ 2`, avoiding PL triangulation machinery:

1. **Interior connectedness and punctured connectedness**: the intrinsic interior `I.interior M` of a connected `C^n` (`n ≠ 0`) manifold with corners is connected, removing a finite set from a preconnected open subset of `I.interior M` preserves preconnectedness when `1 < Module.rank ℝ E`, and `I.boundary M` has `riemannianVolume` zero.
2. **Orientation-preserving multi-point isotopy**: any two injective finite configurations in a preconnected open subset `V ⊆ I.interior M` (in particular, in `I.interior M` of a connected manifold of dimension `≥ 2`) are intertwined by a `C^n` diffeomorphism compactly supported in `V` that preserves every orientation of `M`.
3. **Radial and local scalar scaling**: compactly supported `C^n` radial scaling diffeomorphisms on inner product and normed spaces, preserving every orientation.
4. **Local chart linearization and conformal multi-point realization**: modifying any diffeomorphism locally around finitely many interior points to read in charts as an exact affine map with prescribed Jacobian determinant magnitudes, plus disjoint chart ball families.

**Main declarations**

- `ModelWithCorners.isPreconnected_interior`, `ModelWithCorners.isConnected_interior`: preconnectedness and connectedness of `I.interior M`.
- `TauCeti.isPreconnected_sdiff_finite_of_isOpen_interior`, `TauCeti.isPreconnected_interior_sdiff_finite`: finite-set deletion in dimension `≥ 2`.
- `TauCeti.riemannianVolume_boundary_eq_zero`: `I.boundary M` is Riemannian-volume null.
- `Diffeomorph.exists_isOrientationPreserving_apply_eq_of_isOpen`, `Diffeomorph.exists_isOrientationPreserving_comp_eq_of_isOpen`, `Diffeomorph.exists_isOrientationPreserving_comp_eq_of_connected`: compactly supported orientation-preserving point motion and finite-configuration matching.
- `Diffeomorph.exists_radialScale_inner`, `Diffeomorph.exists_localScale_normedSpace`: compactly supported radial and local scalar scaling diffeomorphisms on model spaces.
- `Diffeomorph.isOrientationPreserving_chartExtend_of_eqOn_compl_ball`, `Diffeomorph.exists_linearize_local`, `Diffeomorph.exists_isOrientationPreserving_affine_near_fin`: chart-extended orientation preservation, local linearization, and finite affine realization.
- `TauCeti.exists_pairwise_disjoint_open_nhds`, `TauCeti.exists_pairwise_disjoint_chartBalls_in_interior`: pairwise disjoint open neighborhoods and Euclidean chart balls inside `I.interior M`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*


### WFR Continuity Bound, Gauge Upper Bound, and Simple-Step Cone Approximation

`PaperLib.Geometry.RiemannianMetric.ConeTransport.FlowRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/FlowRealization.lean) · 9 public theorems · 1 definitions · 1,044 lines

Establishes the analytic and approximation infrastructure connecting the cone-$L^2$ metric `MeasureTheory.coneL2Dist` with the Wasserstein–Fisher–Rao distance `MeasureTheory.wfrDist` on pushforward measures:

1. **Cone-to-WFR continuity bound (`wfrDist_conePushforwardMeasure_le_coneL2Dist`)**: for any measure space $(M, m)$, second-countable Borel pseudometric space $N$, and $\delta > 0$, $\mathrm{WFR}_\delta(\mu_{q_1}, \mu_{q_2}) \le d_{L^2, \delta}(q_1, q_2)$, proved rigorously by splitting $M$ along the sign of `wfrKernel δ`, routing the negative-kernel mass onto the diagonal of $N \times N$, and applying `MeasureTheory.lintegral_sqrt_rnDeriv_mul_le_map` on the nonnegative-kernel region.
2. **Gauge-invariant upper bound (`wfrDist_conePushforwardMeasure_le_coneL2Dist_coneAct`)**: $\mathrm{WFR}_\delta(\mu_{q_1}, \mu_{q_2}) \le d_{L^2, \delta}(q_1, q_2 \cdot \gamma)$ for every $\gamma \in \mathrm{OrientedBiLipDiffeo}\ o$.
3. **Finite-step `ConeL2` maps and $L^2$ density (`coneStep`, `exists_coneStep_coneL2Dist_lt`, `exists_coneStep_interior_coneL2Dist_lt`, `exists_coneStep_compact_interior_coneL2Dist_lt`, `exists_coneStep_isOpen_interior_coneL2Dist_lt`)**: finite-step ray maps supported on pairwise disjoint measurable, interior, compact, or open subsets approximate any $q \in L^2(M, \mathcal{C}(N))$ arbitrarily closely in `coneL2Dist δ`.

**Main declarations**

- `MeasureTheory.wfrDist_conePushforwardMeasure_le_coneL2Dist`
- `Manifold.wfrDist_conePushforwardMeasure_le_coneL2Dist_coneAct`
- `MeasureTheory.coneStep`, `MeasureTheory.conePushforwardMeasure_coneStep`, `MeasureTheory.exists_coneStep_coneL2Dist_lt`
- `Manifold.exists_coneStep_interior_coneL2Dist_lt`, `Manifold.exists_coneStep_compact_interior_coneL2Dist_lt`, `Manifold.exists_coneStep_isOpen_interior_coneL2Dist_lt`

**Sources**: [Chizat, Peyré, Schmitzer & Vialard 2018](https://doi.org/10.1016/j.jfa.2018.03.008), *Unbalanced optimal transport: Dynamic and Kantorovich formulations*; [Liero, Mielke & Savaré 2017](https://doi.org/10.1007/s00222-017-0759-8), *Optimal Entropy-Transport problems and a new Hellinger–Kantorovich distance between positive measures*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure theory. Vol. I, II*


### Global WFR–Cone Orbit Isometry and Surjectivity of Pushforward

`PaperLib.Geometry.RiemannianMetric.ConeTransport.Realization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/Realization.lean) · 9 public theorems · 0 definitions · 891 lines

Establishes the full WFR–cone orbit correspondence on oriented manifolds with corners of dimension $\ge 2$:

1. **Open-interior and general cone-step realization** (`exists_diffeomorph_coneL2Dist_coneAct_lt_of_coneStep`, `iInf_coneL2Dist_coneAct_eq_wfrDist_of_coneStep`).
2. **Global WFR–cone orbit isometry** (`exists_diffeomorph_coneL2Dist_coneAct_lt`, `iInf_coneL2Dist_coneAct_eq_wfrDist`): for all $q_1, q_2 \in L^2(M, \mathcal{C}(N); \mu_M)$, $$\inf_{\gamma \in \Gamma(M)} d_{L^2, \delta}(q_1, q_2 \cdot \gamma) = \mathrm{WFR}_\delta(\mu_{q_1}, \mu_{q_2}),$$ already approached arbitrarily closely over smooth orientation-preserving diffeomorphisms $\Phi \in \mathrm{Diff}^+(M)$.
3. **Second-countable Dirac density & pushforward surjectivity** (`exists_finset_dirac_wfrDist_lt_of_secondCountable`, `exists_coneL2_conePushforwardMeasure_eq_of_finset_dirac`, `exists_coneL2_conePushforwardMeasure_eq`): every finite Borel measure on a complete second-countable metric space $N$ arises as $\mu_q = \mathrm{conePushforwardMeasure}\ q\ u_0$ for some $q \in L^2(M, \mathcal{C}(N); \mu_M)$.
4. **Non-vacuity witnesses** (`exists_finset_dirac_realization_witness`, `exists_coneIso_realization_witness`).

**Main declarations**

- `Manifold.exists_diffeomorph_coneL2Dist_coneAct_lt_of_coneStep`
- `Manifold.iInf_coneL2Dist_coneAct_eq_wfrDist_of_coneStep`
- `Manifold.exists_diffeomorph_coneL2Dist_coneAct_lt`
- `Manifold.iInf_coneL2Dist_coneAct_eq_wfrDist`
- `MeasureTheory.exists_finset_dirac_wfrDist_lt_of_secondCountable`
- `Manifold.exists_coneL2_conePushforwardMeasure_eq_of_finset_dirac`
- `Manifold.exists_coneL2_conePushforwardMeasure_eq`
- `Manifold.exists_finset_dirac_realization_witness`, `Manifold.exists_coneIso_realization_witness`

**Sources**: [Chizat, Peyré, Schmitzer & Vialard 2018](https://doi.org/10.1016/j.jfa.2018.03.008), *Unbalanced optimal transport: Dynamic and Kantorovich formulations*; [Liero, Mielke & Savaré 2017](https://doi.org/10.1007/s00222-017-0759-8), *Optimal Entropy-Transport problems and a new Hellinger–Kantorovich distance between positive measures*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Smooth Diffeomorphism Realization for Nonempty Cone-Step Densities

`PaperLib.Geometry.RiemannianMetric.ConeTransport.StepRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/ConeTransport/StepRealization.lean) · 1 public theorems · 0 definitions · 1,473 lines

Proves `Manifold.exists_diffeomorph_coneL2Dist_coneAct_lt_of_coneStep_nonempty`: for finite-step cone maps `coneStep m U ...` and `coneStep m V ...` supported on nonempty pairwise disjoint open sets inside `I.interior M`, an orientation-preserving smooth diffeomorphism `Φ : M ≃ₘ^∞⟮I, I⟯ M` brings `coneL2Dist δ q₁ (coneAct q₂ γ)` within `wfrDist δ μ_{q₁} μ_{q₂} + ε`.

**Main declarations**

- `Manifold.exists_diffeomorph_coneL2Dist_coneAct_lt_of_coneStep_nonempty`

**Sources**: [Chizat, Peyré, Schmitzer & Vialard 2018](https://doi.org/10.1016/j.jfa.2018.03.008), *Unbalanced optimal transport: Dynamic and Kantorovich formulations*; [Liero, Mielke & Savaré 2017](https://doi.org/10.1007/s00222-017-0759-8), *Optimal Entropy-Transport problems and a new Hellinger–Kantorovich distance between positive measures*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Geodesic Distance Determination, Comparison, and Volume Density Ratios

`PaperLib.Geometry.RiemannianMetric.DistanceVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/DistanceVolume.lean) · 39 public theorems · 5 definitions · 1,055 lines

Flags: 1 formalization caveat

For `g : ContMDiffRiemannianMetric I n E (TangentSpace I)` on a `C¹` manifold `M`, this module defines `g.edist` and `g.volume` without installing a global `RiemannianBundle` instance on `M`, proves atomlessness under `[Nontrivial E]` (`volume_singleton_zeroDim_eq_one` showing sharpness), recovers `g` along coordinate rays (`g₁.edist = g₂.edist ↔ g₁ = g₂`), establishes quadratic comparison and uniform convergence on compact manifolds in `frameTopology`, and constructs the positive `C^n` Radon–Nikodym volume ratio `g₁.volumeRatio g₂`.

**Main declarations**

- `Bundle.ContMDiffRiemannianMetric.edist`, `Bundle.ContMDiffRiemannianMetric.volume`
- `TauCeti.nullSingletonClass_riemannianVolume`, `nullSingletonClass_volume`, `volume_singleton_zeroDim_eq_one`, `tendsto_edist_extChartAt_ray_div`, `edist_eq_iff`
- `mul_edist_le_of_forall_inner_le`, `edist_le_mul_of_forall_inner_le`, `eventually_inner_le_of_tendsto_frameTopology`, `eventually_edist_le_of_tendsto_frameTopology`, `isClopen_setOf_edist_lt_top`, `exists_toReal_edist_le_of_compactSpace`
- `volumeRatio`, `volumeRatio_eq_chartVolumeDensity_div`, `contMDiff_volumeRatio`, `volume_eq_withDensity_volumeRatio`, `integral_volume_eq_integral_volumeRatio_smul`, `tendstoUniformly_volumeRatio_of_tendsto_frameTopology`

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*


### Blow-Up Asymptotic and Riemannian Isometry Rigidity of the `d_p` Distance

`PaperLib.Geometry.RiemannianMetric.DpAsymptoticRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/DpAsymptoticRigidity.lean) · 4 public theorems · 0 definitions · 1,124 lines

For a `C^k` Riemannian metric `g` on a compact, connected, boundaryless `T₃` manifold `M` of positive dimension `n = dim M < p`, this module proves that the Lee–Naber–Neumayer `p`-distance `g.dpDist p` recovers the intrinsic Riemannian distance `g.edist` at infinitesimal scales with exact universal Euclidean leading constant `euclideanDpConst n p`: `g.dpDist p x y / (g.edist x y).toReal ^ ((p - n) / p) → euclideanDpConst n p` uniformly as `(g.edist x y).toReal → 0⁺`.

**Main declarations**

- `Bundle.ContMDiffRiemannianMetric.exists_abs_dpDist_div_rpow_sub_euclideanDpConst_le`: uniform small-scale blow-up asymptotic of `g.dpDist p x y / (g.edist x y).toReal ^ ((p - n) / p)` towards `euclideanDpConst n p`.
- `Bundle.ContMDiffRiemannianMetric.edist_eq_of_dpDist_equiv`: a `dpDist p`-preserving bijection between equal-dimensional compact connected boundaryless manifolds preserves `edist`.
- `Bundle.ContMDiffRiemannianMetric.nonempty_riemannianIsometry_of_dpDist_equiv`: smooth Riemannian isometry rigidity for `dpDist p`-preserving bijections.
- `Bundle.ContMDiffRiemannianMetric.flatTorusThree_dpDist_rigidity_witness`: non-degenerate witness on the flat 3-torus `UnitAddTorus (Fin 3)` at `p = 4`.

**Sources**: [Hebey 1996](https://doi.org/10.1007/bfb0092907), *Sobolev Spaces on Riemannian Manifolds*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Gromov 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*


### Scale-Invariant Euclidean Localization for the `d_p` Constant

`PaperLib.Geometry.RiemannianMetric.DpEuclideanLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/DpEuclideanLocalization.lean) · 1 public theorems · 1 definitions · 902 lines

For integers `n ≥ 1` and exponents `p > n`, this module establishes a scale-invariant dyadic localization inequality for `C^1` functions on Euclidean balls in `ℝⁿ` with the sharp universal constant `euclideanDpConst n p` up to an arbitrary multiplicative error `1 + η`.

**Main declarations**

- `Bundle.ContMDiffRiemannianMetric.abs_sub_le_euclideanDpConst_mul_dyadic`: scale-invariant Euclidean localization bound on balls for all `1 ≤ n < p`.

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Hebey 1996](https://doi.org/10.1007/bfb0092907), *Sobolev Spaces on Riemannian Manifolds*


### The `d_p` Distance: Scaling, Universal Euclidean Constant, and Continuity

`PaperLib.Geometry.RiemannianMetric.DpRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/DpRigidity.lean) · 16 public theorems · 2 definitions · 1,193 lines

Flags: 2 formalization caveats

For a `C^k` Riemannian metric `g` on a `C^1` finite-dimensional manifold `M` and exponent `p > dim M`, this module defines the Lee–Naber–Neumayer `p`-distance `g.dpDist p x y`, establishes its basic metric and scaling properties, defines the universal Euclidean `p`-distance constant `euclideanDpConst n p` together with its Morrey upper bound, positivity, scaling/rotation invariance, and compactly supported smooth near-extremizers, and proves global finiteness, strict positivity on distinct points, and joint continuity of `g.dpDist p` on compact connected boundaryless manifolds.

**Main declarations**

- `Bundle.ContMDiffRiemannianMetric.dpDist`: the `C^1` variational `p`-distance `d_{p,g}(x, y)`.
- `Bundle.ContMDiffRiemannianMetric.dpDist_def`, `dpDist_nonneg`, `dpDist_self`, `dpDist_comm`, `dpDist_triangle`, `abs_sub_le_dpDist`, `dpDist_rescale_const_sq`: basic API and exact scaling under constant metric rescaling.
- `Bundle.ContMDiffRiemannianMetric.euclideanDpConst`: the universal Euclidean `p`-distance constant `c_{n,p}` on `EuclideanSpace ℝ (Fin n)`.
- `Bundle.ContMDiffRiemannianMetric.euclideanDpConst_def`, `euclideanDpConst_pos`, `euclideanDpConst_bddAbove`, `abs_sub_le_euclideanDpConst_mul`, `exists_contDiff_hasCompactSupport_abs_sub_gt`: positivity, Morrey upper bound, exact Euclidean scaling/rotation invariance, and compactly supported smooth near-extremizers.
- `Bundle.ContMDiffRiemannianMetric.dpDist_bddAbove`, `dpDist_pos_of_ne`, `dpDist_eq_zero_iff`, `continuous_dpDist`: global finiteness, definiteness, and continuity of `dpDist` on compact connected boundaryless manifolds.

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Hebey 1996](https://doi.org/10.1007/bfb0092907), *Sobolev Spaces on Riemannian Manifolds*


### Induced Metrics from Ambient Chord Distances and Rigid-Motion Embedding Quotients

`PaperLib.Geometry.RiemannianMetric.EmbeddingQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/EmbeddingQuotient.lean) · 61 public theorems · 19 definitions · 1,247 lines

This module develops induced-metric rigidity from ambient chord distances and the rigid-motion quotient topology and metric on smooth embeddings of a manifold into a real inner product space:

- **Induced metric & chord-distance rigidity**: every `C^(n + 1)` smooth embedding `ι : M → F` induces `TauCeti.SmoothEmbedding.inducedMetric ι`; on a boundaryless manifold, equal pairwise chord distances force equal pullback inner products and induced metrics, and in finite dimensions characterize equivalence up to `F ≃ᵃⁱ[ℝ] F`.
- **Weak Whitney topology, rigid-motion quotient & quotient metric**: smooth embeddings carry `TauCeti.SmoothEmbedding.weakWhitneyTopology` with a continuous `F ≃ᵃⁱ[ℝ] F` action, an open quotient projection onto `TauCeti.SmoothEmbedding.RigidMotionQuotient`, and—for any finite compact chart cover and finite-dimensional `F`— `TauCeti.SmoothEmbedding.rigidMotionQuotientMetricSpace` inducing the quotient topology.
- **Descent, continuity & nontrivial witness**: chord distances and `inducedMetric` descend continuously to `RigidMotionQuotient`, and circle embeddings witness nontriviality.

**Main declarations**

- `AffineIsometryEquiv.toContMDiffMap`, `AffineIsometryEquiv.toDiffeomorph`, `LinearIsometryEquiv.toContMDiffMap`, `TauCeti.SmoothEmbedding.inducedMetric`, `TauCeti.norm_mvfderiv_eq_of_dist_eq`, `TauCeti.inner_mvfderiv_eq_of_dist_eq`, `TauCeti.SmoothEmbedding.inducedMetric_eq_of_dist_eq`, `TauCeti.forall_dist_eq_iff_exists_affineIsometryEquiv`, `TauCeti.forall_dist_eq_iff_exists_linearIsometryEquiv_add`
- `TauCeti.SmoothEmbedding.weakWhitneyTopology`, `TauCeti.SmoothEmbedding.rigidMotionSetoid`, `TauCeti.SmoothEmbedding.RigidMotionQuotient`, `TauCeti.SmoothEmbedding.rigidMotionQuotientTopology`, `TauCeti.SmoothEmbedding.isOpenQuotientMap_rigidMotionQuotient_mk`, `ContMDiffMap.finiteAtlasSeminorm_linearIsometryEquiv_comp`, `ContMDiffMap.finiteAtlasSeminorm_smul_sub_smul`, `ContMDiffMap.rigidMotionOrbitalDist`, `ContMDiffMap.exists_rigidMotionOrbitalDist_eq`, `TauCeti.SmoothEmbedding.rigidMotionQuotientDist`, `TauCeti.SmoothEmbedding.rigidMotionQuotientMetricSpace`
- `TauCeti.SmoothEmbedding.RigidMotionQuotient.chordDist`, `TauCeti.SmoothEmbedding.RigidMotionQuotient.tendstoUniformly_chordDist`, `TauCeti.SmoothEmbedding.RigidMotionQuotient.inducedMetric`, `TauCeti.SmoothEmbedding.continuous_inducedMetric`, `TauCeti.SmoothEmbedding.RigidMotionQuotient.continuous_inducedMetric`, `TauCeti.SmoothEmbedding.nontrivial_rigidMotionQuotient_circle`

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*


### Relative Spectral Geometry, Hilbert–Schmidt Metric Norms, and Cotangent Inequalities

`PaperLib.Geometry.RiemannianMetric.RelativeSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/RelativeSpectral.lean) · 94 public theorems · 15 definitions · 1,480 lines

Flags: 1 formalization caveat

For `C^k` Riemannian metrics `g₀, g, g₁, g₂` (of any smoothness `k : ℕ∞ω`, including `k = 0`) on a `C¹` manifold `M` modelled on a finite-dimensional real normed space `E`, this module develops the pointwise linear-algebraic and spectral comparison calculus without installing a global `RiemannianBundle` instance on `M`:

- **Dual metric on cotangent fibres:** `cotangentNorm`, `cotangentInner`, and `cotangentInnerBilin`, agreeing with the gradient norm on `TauCeti.WithMetric g`, continuous on differentials of `C¹` functions, and scaling by `c ^ (-1/2)` under constant rescaling.
- **Relative metric endomorphism:** `g₀.relativeEndo g x : TangentSpace I x →ₗ[ℝ] TangentSpace I x`, characterized by `g₀(T u, v) = g(u, v)`, symmetric and positive definite for both `g₀` and `g`, inverting under `g₀ ↔ g`, and satisfying `det T = (g₀.volumeRatio g x) ^ 2`.
- **Hilbert–Schmidt norms and determinants:** `metricNorm`, `invMetricNorm`, `metricDiffNorm`, `invMetricDiffNorm`, `metricDet`, `invMetricDet`, the duality identities `g₀.invMetricNorm g x = g.metricNorm g₀ x` and `g.invMetricDiffNorm g g₀ x = g₀.metricDiffNorm g g₀ x`, and continuity on `M` for every `k`.
- **Simultaneous diagonalization and continuous ordered eigenvalues:** `relativeEigenvalues` (`0 < λ₀ ≤ ⋯ ≤ λ_{n-1}`), `exists_orthonormalBasis_diagonalize`, continuity of each ordered eigenvalue via symmetric matrix square-root conjugation and Weyl's inequality, and the pointwise `L^p` gradient-norm perturbation bound `abs_rpow_volumeRatio_mul_cotangentNorm_sub_le`.
- **Determinant–norm AM–GM bounds and cotangent Cauchy–Schwarz:** sharp AM–GM bounds controlling `metricDet`, `invMetricDet`, `volumeRatio`, and `volumeRatio⁻¹` by powers of `metricNorm` and `invMetricNorm`; Hilbert–Schmidt cotangent bilinear norm `cotangentBilinNorm` and quadratic perturbation estimates.
- **Constant rescaling of `edist` and `volume`**, plus a non-degenerate witness on `UnitAddTorus (Fin 3)`.

**Public declarations** (extracted from source; the module docstring lists none)

`cotangentNorm`, `cotangentNorm_def`, `cotangentNorm_nonneg`, `cotangentNorm_zero`, `cotangentNorm_neg`, `cotangentNorm_smul`, `cotangentNorm_add_le`, `cotangentNorm_eq_zero_iff`, `cotangentNorm_apply_le`, `cotangentNorm_eq_norm_rieszDual`, `cotangentNorm_eq_norm_withMetric`, `cotangentNorm_mvfderiv_eq_norm_mgradient`, `continuous_cotangentNorm_mvfderiv`, `cotangentNorm_rescale_const`, `cotangentInner`, `cotangentInner_def`, `cotangentInner_eq_apply_rieszDual`, `cotangentInner_comm`, `cotangentInner_self_eq_sq`, `cotangentInner_add_left`, `cotangentInner_smul_left`, `cotangentInner_add_right`, `cotangentInner_smul_right`, `cotangentInnerBilin`, `cotangentInnerBilin_apply`, `relativeEndo`, `relativeEndo_def`, `inner_relativeEndo_left`, `inner_relativeEndo_right`, `eq_relativeEndo_iff`, `relativeEndo_self`, `relativeEndo_isSymmetric`, `relativeEndo_symm_isSymmetric`, `inner_relativeEndo_pos`, `relativeEndo_comp_symm`, `relativeEndo_symm_comp`, `relativeEndo_rescale_const`, `rescale_const_relativeEndo`, `det_relativeEndo_eq_volumeRatio_sq`, `metricNorm` …

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*


### Singular Riemannian Metrics, Pullbacks, and Piecewise $C^1$ Pseudolength

`PaperLib.Geometry.RiemannianMetric.SingularMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/SingularMetric.lean) · 59 public theorems · 13 definitions · 1,008 lines

This module develops the differential-geometric theory of $C^n$ singular Riemannian metrics on smooth manifolds modelled on real normed spaces: fiberwise positive semidefinite symmetric continuous bilinear forms on tangent spaces, the induced fiberwise seminorm and null (vertical) subspace, positive definiteness and compatibility with `Bundle.ContMDiffRiemannianMetric`, simplified constructors on normed spaces and open subsets, functorial pullback along $C^{n+1}$ maps, curve energy, and pseudolength along piecewise $C^1$ curves.

**Main declarations**

- `Manifold.SingularRiemannianMetric`: $C^n$ family of positive semidefinite symmetric continuous bilinear forms on the tangent spaces of a $C^1$ manifold.
- `Manifold.SingularRiemannianMetric.seminorm`, `form_apply_sq_le`, `abs_form_apply_le`, `seminorm_add_le`: fiberwise seminorm, Cauchy–Schwarz inequality, and triangle inequality.
- `Manifold.SingularRiemannianMetric.nullSubspace`, `form_eq_zero_of_mem_nullSubspace`, `exists_isCompl_nullSubspace`, `IsPosDef`, `isPosDef_iff_nullSubspace_eq_bot`: null subspace, positive-definite complements, and non-degeneracy characterization.
- `Manifold.SingularRiemannianMetric.ofRiemannianMetric`, `ofSimplified`, `ofOpens`: bridges from non-degenerate Riemannian metrics and bilinear-form maps on normed spaces and open subsets.
- `Manifold.SingularRiemannianMetric.pullback`, `pullback_id`, `pullback_comp`, `isPosDef_pullback`, `mem_nullSubspace_pullback_iff`: functorial pullback along $C^{n+1}$ maps.
- `Manifold.SingularRiemannianMetric.curveEnergy`, `pseudoLength`, `concatPath`, `integrableOn_seminorm_of_isPiecewiseContMDiffOn`, `pseudoLength_add`, `pseudoLength_concatPath`, `pseudoLength_sq_le_curveEnergy`, `pseudoLength_pullback`, `pseudoLength_ofRiemannianMetric_eq_toReal_pathELength`, `eqOn_const_of_pseudoLength_eq_zero`: piecewise $C^1$ curve energy, pseudolength calculus, invariance under reparametrization and pullback, comparison with `Manifold.pathELength`, and constancy of zero-length curves for positive definite metrics.
- `Manifold.SingularRiemannianMetric.euclideanReal`, `fstPullbackMetric`: concrete non-degenerate and degenerate singular Riemannian metric benchmarks on $\mathbb{R}$ and $\mathbb{R} \times \mathbb{R}$.

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*


### Singular Riemannian Pseudodistance and the Kolmogorov Metric Quotient

`PaperLib.Geometry.RiemannianMetric.SingularPseudoDist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RiemannianMetric/SingularPseudoDist.lean) · 29 public theorems · 7 definitions · 786 lines

Flags: 1 formalization caveat

This module develops the intrinsic pseudodistance $d_g(x, y)$ induced by a $C^n$ singular Riemannian metric $g$ on a $C^1$ manifold $M$ by minimizing piecewise $C^1$ pseudolength, together with the resulting pseudometric space structure on connected manifolds and its Kolmogorov metric quotient $M / {\sim_g}$.

**Main declarations**

- `Manifold.exists_isPiecewiseContMDiffOn_of_connectedSpace`: on any connected $C^1$ manifold modelled on a real normed space (including manifolds with boundary or corners), any two points are joined by a piecewise $C^1$ curve on $[0, 1]$.
- `Manifold.SingularRiemannianMetric.pseudoDistSet`, `pseudoDist`, `pseudoDist_nonneg`, `pseudoDist_le_pseudoLength`, `pseudoDist_self`, `pseudoDist_comm`, `pseudoDist_triangle`: infimal piecewise $C^1$ pseudodistance and its pseudometric axioms.
- `Manifold.SingularRiemannianMetric.le_pseudoDist_pullback`, `pseudoDist_pullback_eq_of_diffeomorph`: pullback contraction ($1$-Lipschitz property) and isometric invariance under $C^{n+1}$ diffeomorphisms.
- `Manifold.SingularRiemannianMetric.pseudoDist_le_of_chart_segment`, `tendsto_pseudoDist_self_nhds`, `continuous_pseudoDist`: local Euclidean Lipschitz bound in coordinate charts and joint continuity of $d_g$ on $M \times M$.
- `Manifold.SingularRiemannianMetric.pseudoDist_ofRiemannianMetric_eq_toReal_riemannianEDist`, `pseudoDist_ofRiemannianMetric_eq_zero_iff`: compatibility with `Manifold.riemannianEDist` for non-degenerate Riemannian metrics.
- `Manifold.SingularRiemannianMetric.pseudoMetricSpace`, `indistinguishableSetoid`, `MetricQuotient`, `metricQuotientMk`, `surjective_metricQuotientMk`, `instMetricSpaceMetricQuotient`, `separationQuotientIsometryEquiv`: pseudometric structure on $M$ (kept as an explicit definition to avoid topological diamonds), Kolmogorov metric quotient, and canonical isometric equivalence with Mathlib's `SeparationQuotient`.
- `Manifold.SingularRiemannianMetric.continuous_metricQuotientMk`, `instConnectedSpaceMetricQuotient`, `instPathConnectedSpaceMetricQuotient`, `instSecondCountableTopologyMetricQuotient`, `isOpenMap_metricQuotientMk_pseudoMetric`: topological properties of the Kolmogorov metric quotient.

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*


