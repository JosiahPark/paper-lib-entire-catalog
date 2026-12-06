# Radial Projection

Area `PaperLib.MeasureTheory.RadialProjection` of DeepMind's PaperLib: 6 modules, 82 public theorems, 19 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 31 | Euclidean Radial Projections, Cone Dimension Bounds, and Sharpness Witnesses |
| `CompactVisibility` | 5 | Compact Radial Visibility Regularity and Separated Frostman Submeasures |
| `HeatSemigroup` | 19 | Euclidean Heat-Kernel Semigroup and Quadratic Subordination Inequalities |
| `HyperplaneAverage` | 14 | Orthogonal-Group Hyperplane Projections and Haar Averaging Formulas |
| `OrponenShmerkinWang` | 11 | Mattila–Orponen and Orponen–Shmerkin–Wang Euclidean Radial Projection Pillars |
| `VisibilityEnergy` | 2 | Calderón Heat-Window Energy Bounds and the Mattila–Orponen Radial Visibility Theorem |

### Euclidean Radial Projections, Cone Dimension Bounds, and Sharpness Witnesses

`PaperLib.MeasureTheory.RadialProjection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/RadialProjection/Basic.lean) · 31 public theorems · 3 definitions · 982 lines

Flags: 1 formalization caveat

This module develops the foundational metric and Hausdorff-dimension theory of nonlinear radial projections $\pi^y(x) = \|x - y\|^{-1}(x - y)$ in finite-dimensional Euclidean spaces `EuclideanSpace ℝ (Fin d)` and their induced spherical direction shadows `EuclideanSpace.radialProjSet y E ⊆ S(0, 1)`. We establish translation covariance, isometric equality between spherical and ambient Hausdorff measures and dimensions, universal upper and lower Hausdorff dimension bounds (`dimH (radialProjSet y E) ≤ dimH E` via outer-shell Lipschitz exhaustion and `dimH (E \ {y}) ≤ dimH (radialProjSet y E) + 1` via a general metric product bound `dimH (K ×ˢ [0, 1]) ≤ dimH K + 1` and dyadic radial cone parametrization), unconditional emptiness criteria for radial projection exceptional sets in boundary regimes, and explicit coordinate subspace and planar Borel sharpness/counterexample witnesses.

**Main declarations**

- `EuclideanSpace.radialProj`, `EuclideanSpace.radialProj_def`, `EuclideanSpace.radialProj_self`, `EuclideanSpace.norm_radialProj_of_ne`, `EuclideanSpace.radialProj_mem_sphere_of_ne`, `EuclideanSpace.radialProj_add_right`: ambient Euclidean radial projection map centered at `y`.
- `EuclideanSpace.radialProjSet`, `EuclideanSpace.radialProjSet_def`, `EuclideanSpace.mem_radialProjSet_iff`, `EuclideanSpace.radialProjSet_empty`, `EuclideanSpace.radialProjSet_singleton_self`, `EuclideanSpace.radialProjSet_mono`, `EuclideanSpace.image_coe_radialProjSet`, `EuclideanSpace.radialProjSet_image_add_right`: unit-sphere radial projection set of `E \ {y}` and its basic functorial and translation API.
- `MeasureTheory.dimH_image_coe_radialProjSet`, `MeasureTheory.hausdorffMeasure_image_coe_radialProjSet`, `MeasureTheory.dimH_euclidean_le`, `MeasureTheory.dimH_euclidean_lt_top`, `MeasureTheory.dimH_radialProjSet_le_sub_one`, `MeasureTheory.dimH_radialProjSet_lt_top`, `MeasureTheory.dimH_radialProjSet_lt_ofReal_iff`: isometric comparison with ambient images and finiteness/sphere-dimension bounds.
- `MeasureTheory.dimH_radialProjSet_le`, `MeasureTheory.dimH_prod_Icc_le_add_one`, `MeasureTheory.dimH_diff_singleton_le_dimH_radialProjSet_add_one`, `MeasureTheory.dimH_le_dimH_radialProjSet_add_one`: universal Lipschitz shell upper bound, extended-metric unit-interval product bound, and radial cone dimension bound.
- `MeasureTheory.radialProj_large_exceptional_eq_empty_of_nonpos`, `MeasureTheory.radialProj_lt_self_eq_empty_of_dimH_eq_zero`, `MeasureTheory.dimH_radialProj_lt_self_eq_zero_of_dimH_eq_zero`, `MeasureTheory.radialProj_hausdorffMeasure_zero_eq_empty_of_dimH_pos`, `MeasureTheory.radialProj_hausdorffMeasure_zero_eq_empty_fin_one`: unconditional emptiness of exceptional center sets in nonpositive-exponent, zero-dimensional, and one-dimensional regimes.
- `MeasureTheory.le_dimH_radialProj_exceptional_coordSubspace`, `MeasureTheory.exists_measurableSet_dimH_radialProj_lt_self_gt_zero`, `MeasureTheory.exists_measurableSet_dimH_radialProj_lt_half_gt`: sharpness on $k$-dimensional coordinate subspaces and planar Borel counterexamples showing necessity of the dimension-range hypotheses in small-set and large-set radial projection theorems.

**Literature-linked results**

- *theorem, exact match* — Euclidean radial projection map and spherical direction shadow set. (2 declarations; Mattila & Orponen 2016; Orponen 2019; Orponen, Shmerkin & Wang 2024; Mattila 1995)
- *theorem, exact match* — Isometric spherical Hausdorff measure identity, cone dimension inequality dim_H(E) &lt;= dim_H(pi^y(E)) + 1, and exceptional-set sharpness bounds. (7 declarations; Mattila & Orponen 2016; Orponen 2019; Mattila 1995)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila & Orponen 2016](https://doi.org/10.1090/proc/12985), *Hausdorff dimension, intersections of projections and exceptional plane sections*; [Orponen 2019](https://doi.org/10.2140/apde.2019.12.1273), *On the dimension and smoothness of radial projections*; [Orponen, Shmerkin & Wang 2024](https://doi.org/10.1007/s00039-024-00660-3), *Kaufman and Falconer estimates for radial projections and a continuum version of Beck's theorem*


### Compact Radial Visibility Regularity and Separated Frostman Submeasures

`PaperLib.MeasureTheory.RadialProjection.CompactVisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/RadialProjection/CompactVisibility.lean) · 5 public theorems · 2 definitions · 361 lines

This module establishes the topological and measure-theoretic regularity of spherical radial projection shadows of compact sets in Euclidean space, together with the compact separation lemma for Frostman measures:

- **Spherical surface measure comparison and antipodal invariance**: nullity of `μH[(m : ℝ)] S` on `Metric.sphere 0 1` in `EuclideanSpace ℝ (Fin (m + 1))` implies nullity under Mathlib's spherical surface measure `(volume : Measure _).toSphere`, and antipodal negation `sphereAntipode` preserves `toSphere`.
- **$G_\delta$ Borel measurability of compact invisibility loci**: for every compact subset `K` of `EuclideanSpace ℝ (Fin (m + 1))`, the invisible center set `{y | (volume : Measure _).toSphere (radialProjSet y K) = 0}` is a countable intersection of open sets and hence Borel measurable.
- **Positively separated Frostman submeasures**: given two compact sets supporting positive-mass finite global Frostman measures (with first exponent `0 < s`), restricting to a small closed ball around a positive-density point of the second set and excising a concentric open ball of triple radius from the first set yields compact subsets `K₁ ⊆ K` and `F₁ ⊆ F` of positive mass separated by uniform bounds `2 * δ ≤ ‖x - y‖ ≤ R₀`.

**Main declarations**

- `MeasureTheory.toSphere_eq_zero_of_hausdorffMeasure_eq_zero`, `MeasureTheory.sphereAntipode`, `MeasureTheory.sphereAntipode_def`, `MeasureTheory.toSphere_preimage_sphereAntipode`: Hausdorff-to-spherical nullity comparison and antipodal invariance of spherical surface measure.
- `MeasureTheory.measurableSet_radialProj_toSphere_eq_zero_of_isCompact`: $G_\delta$ Borel measurability of the spherical invisibility locus of a compact set.
- `MeasureTheory.exists_separated_frostman_measures`: extraction of positively separated compact Frostman submeasures.

**Literature-linked results**

- *theorem, exact match* — Antipodal involution on the Euclidean unit sphere. (1 declaration; Mattila & Orponen 2016; Mattila 1995)
- *theorem, exact match* — Nullity transfer from spherical Hausdorff measure to surface measure, measurability of the exceptional visibility set of a compact set, and extraction of positively separated compact Frostman submeasures. (4 declarations; Mattila & Orponen 2016; Frostman 1935; Mattila 1995)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila & Orponen 2016](https://doi.org/10.1090/proc/12985), *Hausdorff dimension, intersections of projections and exceptional plane sections*; [Frostman 1935](https://openalex.org/W620650252), *Potentiel d'équilibre et capacité des ensembles : Avec quelques applications à la théorie des fonctions*


### Euclidean Heat-Kernel Semigroup and Quadratic Subordination Inequalities

`PaperLib.MeasureTheory.RadialProjection.HeatSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/RadialProjection/HeatSemigroup.lean) · 19 public theorems · 2 definitions · 1,101 lines

Flags: 1 formalization caveat

This module develops the `m`-dimensional Euclidean Gaussian heat kernel `euclideanHeatKernel m t`, its measure convolution `euclideanHeatConv m μ t`, and the frequency and physical quadratic scale-subordination identities required for Calderón heat-window visibility estimates:

- **Unit normalization and Chapman–Kolmogorov semigroup identity**: for every `t > 0`, `euclideanHeatKernel m t` integrates to `1` over `EuclideanSpace ℝ (Fin m)`, and completing the square yields `∫ z, K_a(u - z) * K_b(z - v) = K_{a + b}(u - v)` for all `a, b > 0`.
- **Measure heat-convolution semigroup and Plancherel difference law**: for any finite Borel measure `μ` on `EuclideanSpace ℝ (Fin m)`, convolving `euclideanHeatConv m μ a` against `K_b` yields `euclideanHeatConv m μ (a + b)`, and expanding `(μ * K_t - μ * K_{2 t}) ^ 2` via `integral_charFun_norm_sq_mul_exp_eq` identifies its `L^2` integral with `(2 * π) ^ (-m) * ∫ η, ‖charFun μ η‖ ^ 2 * (e ^ (-t ‖η‖ ^ 2) - e ^ (-2 t ‖η‖ ^ 2)) ^ 2`.
- **Scale-subordination bounds**: integrating against `t ^ (-α - 1)` (`0 < α < 1`) bounds the quadratic difference integral by a constant times `∫⁻ η, ‖charFun μ η‖ₑ ^ 2 * ‖η‖ₑ ^ (2 * α)`, while integrating `(ν * K_t) ^ 2` against `t ^ (α - 1)` (`0 < m - 2 * α`) evaluates in `ℝ≥0∞` to an explicit positive constant multiple of `rieszEnergy (m - 2 * α) ν`.

**Main declarations**

- `MeasureTheory.euclideanHeatKernel`, `MeasureTheory.euclideanHeatKernel_def`, `MeasureTheory.integral_euclideanHeatKernel`, `MeasureTheory.integral_euclideanHeatKernel_mul_eq`: Euclidean Gaussian heat kernel, unit mass integral, and Chapman–Kolmogorov semigroup identity.
- `MeasureTheory.euclideanHeatConv`, `MeasureTheory.euclideanHeatConv_def`, `MeasureTheory.integral_euclideanHeatConv_mul_kernel_eq`: measure heat convolution and semigroup action.
- `MeasureTheory.lintegral_euclideanHeatConv_diff_sq_subordination_le`, `MeasureTheory.lintegral_euclideanHeatConv_sq_subordination_eq`: frequency `charFun` difference subordination inequality and physical Riesz-energy subordination identity.

**Literature-linked results**

- *theorem, exact match* — Euclidean Gaussian heat kernel on R^m and heat-kernel convolution of a finite Borel measure. (2 declarations; Mattila & Orponen 2016; Orponen 2019)
- *theorem, exact match* — Unit normalization, Chapman-Kolmogorov semigroup identity, and quadratic scale-subordination estimates for heat-convolved measures. (5 declarations; Mattila & Orponen 2016; Orponen 2019)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Folland 1984](https://openalex.org/W1582706191), *Real Analysis: Modern Techniques and Their Applications*; [Mattila & Orponen 2016](https://doi.org/10.1090/proc/12985), *Hausdorff dimension, intersections of projections and exceptional plane sections*; [Orponen 2019](https://doi.org/10.2140/apde.2019.12.1273), *On the dimension and smoothness of radial projections*


### Orthogonal-Group Hyperplane Projections and Haar Averaging Formulas

`PaperLib.MeasureTheory.RadialProjection.HyperplaneAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/RadialProjection/HyperplaneAverage.lean) · 14 public theorems · 7 definitions · 1,211 lines

This module constructs orthogonal-group hyperplane projections `orthHyperplaneProj m Q` on `EuclideanSpace ℝ (Fin (m + 1))` together with their dual isometric embeddings `orthHyperplaneEmbed m Q` and unit normals `orthNormalVec m Q`, proves that pushing `orthogonalHaarProbMeasure (m + 1)` along any unit-vector orbit yields normalized spherical surface measure, and deduces the four Haar averaging formulas needed for radial visibility:

- **Almost-everywhere hyperplane shadow disjointness**: radial invisibility of a compact set `K₁` from every center in a disjoint set `F₁` forces `(ν₁.map (orthHyperplaneProj m Q))` to assign measure zero to `orthHyperplaneProj m Q '' K₁` for Haar-almost every `Q`.
- **Frequency hyperplane-slice radial identity**: averaging `∫⁻ η, H (orthHyperplaneEmbed m Q η)` over `orthogonalHaarProbMeasure (m + 1)` equals a sphere-volume ratio times `∫⁻ ξ, H ξ * ‖ξ‖ₑ ^ (-1 : ℝ)`.
- **Integrated Riesz `β`-energy contraction**: for `1 ≤ m` and `0 < β < m`, averaging `rieszEnergy β (ν.map (orthHyperplaneProj m Q))` over `Q` is bounded by `C * rieszEnergy β ν`.
- **Uniform `ε ^ m` tube lower bound**: for `0 < ε ≤ ‖z‖ ≤ R₀`, the Haar measure of `{Q | ‖orthHyperplaneProj m Q z‖ ≤ ε}` is bounded below by `c * ε ^ m`.

**Main declarations**

- `MeasureTheory.euclideanEmbedFirst`, `MeasureTheory.orthHyperplaneProj`, `MeasureTheory.orthHyperplaneProj_apply`, `MeasureTheory.orthHyperplaneEmbed`, `MeasureTheory.orthHyperplaneEmbed_apply`, `MeasureTheory.orthSphereOrbit`, `MeasureTheory.orthSphereOrbit_def`, `MeasureTheory.orthNormalVec`, `MeasureTheory.orthNormalVec_def`: orthogonal hyperplane projections, dual embeddings, sphere orbits, and unit normals.
- `MeasureTheory.inner_orthHyperplaneProj_eq`, `MeasureTheory.charFun_map_orthHyperplaneProj`, `MeasureTheory.norm_orthHyperplaneProj_sq_add_inner_sq`, `MeasureTheory.map_orthSphereOrbit_orthogonalHaar`: adjoint, characteristic-function, Pythagorean, and Haar sphere pushforward identities.
- `MeasureTheory.ae_map_orthHyperplaneProj_image_eq_zero`, `MeasureTheory.lintegral_orthHyperplaneEmbed_eq`, `MeasureTheory.lintegral_rieszEnergy_map_orthHyperplaneProj_le`, `MeasureTheory.le_measure_orthHyperplaneProj_norm_le`: orthogonal-group averaging consequences.

**Literature-linked results**

- *theorem, exact match* — Orthogonal-group hyperplane projections, dual isometric embeddings, unit normals, and unit-sphere orbit maps. (5 declarations; Mattila & Orponen 2016; Mattila 1995)
- *theorem, exact match* — Haar averaging over O(m+1): spherical orbit pushforward, null-visibility projection transfer, and Riesz energy bound under orthogonal hyperplane projections. (6 declarations; Mattila & Orponen 2016; Mattila 1995)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila & Orponen 2016](https://doi.org/10.1090/proc/12985), *Hausdorff dimension, intersections of projections and exceptional plane sections*


### Mattila–Orponen and Orponen–Shmerkin–Wang Euclidean Radial Projection Pillars

`PaperLib.MeasureTheory.RadialProjection.OrponenShmerkinWang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/RadialProjection/OrponenShmerkinWang.lean) · 11 public theorems · 2 definitions · 1,149 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module proves the Mattila–Orponen radial visibility theorem on `EuclideanSpace ℝ (Fin d)` under standard Lean axioms, declares the single unified two-set Orponen–Shmerkin–Wang higher-dimensional radial projection pillar (`PaperLib.MeasureTheory.orponen_shmerkin_wang_radialProj_twoSet`), and deduces from it—via Frostman compact extraction and Borel measurability of compact sub-threshold radial projection loci—both the Orponen–Shmerkin–Wang small-set theorem (resolving the Liu–Orponen conjecture), Liu's continuous small-set radial projection bound, the coordinate-subspace exact dimension corollary, and the Orponen–Shmerkin–Wang large-set (Falconer-type) radial projection theorem together with their real-valued Hausdorff dimension interfaces:

- **Mattila–Orponen radial visibility theorem**: for any Borel subset `E` of `EuclideanSpace ℝ (Fin d)` with `ENNReal.ofReal (d - 1) < dimH E`, the set of centers `y` from which `EuclideanSpace.radialProjSet y E` has `(d - 1)`-dimensional Hausdorff measure zero has Hausdorff dimension at most `ENNReal.ofReal (2 * (d - 1) - (dimH E).toReal)`.
- **Orponen–Shmerkin–Wang two-set higher-dimensional radial projection pillar**: for integers `1 ≤ k < d` and Borel subsets `X, Y` of `EuclideanSpace ℝ (Fin d)` with `X` nonempty and `(k : ℝ≥0∞) < max (dimH X) (dimH Y)`, the supremum of `dimH (radialProjSet x Y)` over `x ∈ X` is at least `ENNReal.ofReal (min ((dimH X).toReal + (dimH Y).toReal - k) (min (dimH Y).toReal k))`.
- **Orponen–Shmerkin–Wang small-set radial projection theorem**: deduced for integers `k < d` and any Borel subset `E` of `EuclideanSpace ℝ (Fin d)` with `k - 1 < (dimH E).toReal ≤ k`.
- **Liu's small-set radial projection bound**: deduced for `1 ≤ d` and any Borel subset `E` with `(dimH E).toReal ≤ d - 1` by setting `k = ⌈(dimH E).toReal⌉₊`.
- **Orponen–Shmerkin–Wang large-set radial projection theorem**: deduced for any Borel subset `E` with `ENNReal.ofReal (d - 1) < dimH E` and any threshold `s ≤ d - 1`.

**Megatheorems (literature results taken as axioms)**

- `orponen_shmerkin_wang_radialProj_twoSet` — Orponen–Shmerkin–Wang two-set higher-dimensional radial projection theorem [Orponen, Shmerkin & Wang 2024; Mattila 1995]

**Main results**

- `MeasureTheory.mattila_orponen_radialProj_hausdorffMeasure_zero`, `MeasureTheory.toReal_dimH_radialProj_hausdorffMeasure_zero_le_max`, `MeasureTheory.toReal_dimH_radialProj_hausdorffMeasure_zero_le`: Mattila–Orponen radial visibility theorem (proved unconditionally under standard Lean axioms in `VisibilityEnergy`) and real-valued Hausdorff dimension corollaries.
- `PaperLib.MeasureTheory.orponen_shmerkin_wang_radialProj_twoSet`: unified Orponen–Shmerkin–Wang two-set higher-dimensional radial projection pillar.
- `MeasureTheory.orponen_shmerkin_wang_radialProj_small`, `MeasureTheory.toReal_dimH_radialProj_lt_self_le`, `MeasureTheory.dimH_radialProj_exceptional_coordSubspace_eq`: Orponen–Shmerkin–Wang small-set radial projection theorem (deduced from `orponen_shmerkin_wang_radialProj_twoSet`), real-valued interface, and exact dimension `k` on `k`-dimensional coordinate subspaces.
- `MeasureTheory.liu_radialProj_dimH_le`, `MeasureTheory.toReal_liu_radialProj_dimH_le`: Liu's continuous small-set radial projection bound in `ℝ≥0∞` and `ℝ`.
- `MeasureTheory.orponen_shmerkin_wang_radialProj_large`, `MeasureTheory.toReal_dimH_radialProj_lt_le_max`, `MeasureTheory.toReal_dimH_radialProj_lt_le`: Orponen–Shmerkin–Wang large-set radial projection theorem (deduced from `orponen_shmerkin_wang_radialProj_twoSet`) and real-valued sub-threshold dimension corollaries.

**Literature-linked results**

- *theorem, exact match* — Mattila-Orponen radial visibility theorem and real-valued Hausdorff dimension corollaries under standard Lean axioms. (3 declarations; Mattila & Orponen 2016)
- *theorem, close match* — Unified two-set higher-dimensional Orponen-Shmerkin-Wang radial projection pillar in R^d for 1 &lt;= k &lt; d and max(dim_H(X), dim_H(Y)) > k, combining Orponen-Shmerkin-Wang (2024) with Marstrand-Mattila orthogonal projection. (1 declaration; Orponen, Shmerkin & Wang 2024; Mattila 1995)
- *theorem, close match* — Orponen-Shmerkin-Wang small-set and large-set higher-dimensional Euclidean radial projection theorems, real-valued Hausdorff dimension interfaces, and coordinate-subspace exact dimension corollary deduced from PaperLib.MeasureTheory.orponen_shmerkin_wang_radialProj_twoSet via Frostman compact extraction and Borel measurability of compact sub-threshold radial projection loci. (6 declarations; Orponen, Shmerkin & Wang 2024)
- *theorem, exact match* — Liu's continuous small-set radial projection bound in ENNReal and Real deduced from the Orponen-Shmerkin-Wang small-set theorem via integer ceiling discretization. (2 declarations; Liu 2020; Orponen, Shmerkin & Wang 2024)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila & Orponen 2016](https://doi.org/10.1090/proc/12985), *Hausdorff dimension, intersections of projections and exceptional plane sections*; [Orponen, Shmerkin & Wang 2024](https://doi.org/10.1007/s00039-024-00660-3), *Kaufman and Falconer estimates for radial projections and a continuum version of Beck's theorem*; [Liu 2020](https://doi.org/10.4171/rmi/1227), *On Hausdorff dimension of radial projections*


### Calderón Heat-Window Energy Bounds and the Mattila–Orponen Radial Visibility Theorem

`PaperLib.MeasureTheory.RadialProjection.VisibilityEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/RadialProjection/VisibilityEnergy.lean) · 2 public theorems · 3 definitions · 1,295 lines

This module proves the Mattila–Orponen radial visibility theorem (`dimH_radialProj_hausdorffMeasure_zero_le`) under standard Lean axioms by combining Frostman measure separation (`CompactVisibility`), orthogonal-group hyperplane averaging (`HyperplaneAverage`), and Euclidean heat-semigroup subordination (`HeatSemigroup`) with a positive-scale Calderón heat window on `EuclideanSpace ℝ (Fin m)`:

- **Calderón heat window and telescoping identity**: `calderonHeatWindow m ε v` integrates the positive heat-kernel density `K_u v / u` over `Ioc (2 * ε ^ 2) (3 * ε ^ 2)`. On the spatial side it is everywhere nonnegative, vanishes faster than `ε ^ (m + 2)` off compact sets as `ε → 0⁺`, and satisfies a uniform `ε ^ (-m)` lower bound on `{‖v‖ ≤ ε}`; on the scale side, rescaling `u = 2 * t` and `u = 3 * t` on `(ε ^ 2, ∞)` expresses measure convolutions with `calderonHeatWindow m ε` as `∫_{ε ^ 2}^∞ ((μ * K_t - μ * K_{2 t}) * K_t) dt / t`.
- **Weighted AM–GM domination and asymptotic contradiction**: weighted AM–GM bounds the `ε`-uniform maximal dominator integrated against `ν_Q` by the sum of the frequency `charFun` difference subordination bound and the physical Riesz `β`-energy subordination identity from `HeatSemigroup`. Averaging over `orthogonalHaarProbMeasure (m + 1)` yields a finite global dominator, so two applications of Lebesgue's dominated convergence theorem send the double expectation to `0` along `ε_k = δ / (k + 1)`, contradicting the uniform positive tube lower bound.

**Main definitions**

- `MeasureTheory.calderonHeatWindow`, `MeasureTheory.calderonHeatWindow_def`: positive-scale Calderón heat window on `EuclideanSpace ℝ (Fin m)`.

**Main results**

- `MeasureTheory.dimH_radialProj_hausdorffMeasure_zero_le`: unconditional standard-Lean-axiom proof of the Mattila–Orponen Hausdorff dimension bound on `{y | μH[d - 1] (radialProjSet y E) = 0}` for every Borel set `E ⊆ EuclideanSpace ℝ (Fin d)` with `ENNReal.ofReal (d - 1) < dimH E`.

**Literature-linked results**

- *theorem, exact match* — Positive-scale Calderon heat-window kernel used in the visibility energy estimate. (1 declaration; Mattila & Orponen 2016)
- *theorem, exact match* — Mattila-Orponen radial visibility theorem: upper bound on the Hausdorff dimension of viewpoints from which a Borel set has zero spherical (m-dimensional Hausdorff) radial projection measure. (1 declaration; Mattila & Orponen 2016; Orponen 2019)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila & Orponen 2016](https://doi.org/10.1090/proc/12985), *Hausdorff dimension, intersections of projections and exceptional plane sections*; [Orponen 2019](https://doi.org/10.2140/apde.2019.12.1273), *On the dimension and smoothness of radial projections*


