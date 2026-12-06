# Symmetrization

Area `PaperLib.Geometry.Symmetrization` of DeepMind's PaperLib: 7 modules, 311 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 119 | Orthogonal Hyperplane Reflections, Minkowski Symmetrization, and Steiner Symmetrization |
| `CompactSteiner` | 68 | Closed Steiner Symmetrization, Hyperspace Convergence, and Polar Inclusion |
| `DenseRounding` | 15 | Hausdorff Continuity, Measurability, and Dense Steiner Rounding |
| `MeanWidthBounds` | 34 | Spherical Lipschitz Bounds, Urysohn's Inequality, and 1D Mean-Radius Identities |
| `MeanWidthGain` | 17 | Unconditional Mean-Width Gain Inequality (under standard Lean axioms) |
| `Nikodym` | 30 | Support-Function Sphere Isometry, Nikodým Metric, and Hausdorff–Nikodým Equivalence |
| `SteinerSchwarzRearrange/RieszSobolevRearrangement` | 28 | Symmetric Decreasing Rearrangement, Riesz–Sobolev, and Steiner Symmetrization |

### Orthogonal Hyperplane Reflections, Minkowski Symmetrization, and Steiner Symmetrization

`PaperLib.Geometry.Symmetrization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Symmetrization/Basic.lean) · 119 public theorems · 14 definitions · 1,443 lines

Flags: 4 formalization caveats

Foundations of orthogonal hyperplane reflections, geometric functionals (`meanRadius`, `centeredSupportFun`, `circumradius`, `volumeRadius`, `momentOfInertia`), Minkowski symmetrization, closed convex Steiner symmetrization, and iterated symmetrization on real inner product spaces and Mathlib's `ConvexBody E`.

**Main declarations**

- `EuclideanGeometry.orthReflection`: orthogonal reflection across `(ℝ ∙ u)ᗮ` as `E ≃ₗᵢ[ℝ] E` (requiring no `[CompleteSpace E]`), with explicit formula, involution, orthogonality, inner-product symmetry, and volume preservation.
- `ConvexBody.meanRadius`, `ConvexBody.centeredSupportFun`, `ConvexBody.circumradius`, `ConvexBody.volumeRadius`, `ConvexBody.momentOfInertia`: mean radius against `TauCeti.Probability.uniformSphereMeasure`, centered support function, circumradius, volume radius, and second moment of inertia for convex bodies.
- `Set.minkowskiSymmetral`, `ConvexBody.minkowskiSymmetral`: Minkowski (Blaschke) symmetrization `(1 / 2) • (K + orthReflection u '' K)`, support-function averaging, mean-radius invariance, circumradius contraction, and Brunn–Minkowski volume increase.
- `Set.steinerLineSection`, `Set.steinerSymmetral`, `ConvexBody.steinerSymmetral`: closed convex Steiner symmetrization, midpoint characterization (`Set.mem_steinerSymmetral_iff_midpoint`), comparison with Minkowski symmetrization (`ConvexBody.steinerSymmetral_le_minkowskiSymmetral`), hyperplane collapse (`ConvexBody.steinerSymmetral_eq_orthComplProj_of_subset_orthogonal`), a.e. bridge to `TauCeti.steinerSymmetrization`, volume invariance, moment-of-inertia decrease, and a 2D strict mean-radius decrease witness (`ConvexBody.exists_convexBody_meanRadius_steinerSymmetral_lt`).
- `ConvexBody.iteratedSteinerSymmetral`, `ConvexBody.iteratedMinkowskiSymmetral`: iterated Steiner and Minkowski symmetrization sequences with comparison, volume, and mean-radius laws.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Webster 1994](https://doi.org/10.1093/oso/9780198531470.001.0001), *Convexity*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Steiner 1838](https://doi.org/10.1515/crll.1838.18.281), *Einfache Beweise der isoperimetrischen Hauptsätze*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Bianchi, Gardner & Gronchi 2016](https://doi.org/10.1016/j.aim.2016.10.003), *Symmetrization in geometry*


### Closed Steiner Symmetrization, Hyperspace Convergence, and Polar Inclusion

`PaperLib.Geometry.Symmetrization.CompactSteiner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Symmetrization/CompactSteiner.lean) · 68 public theorems · 4 definitions · 1,479 lines

Flags: 3 formalization caveats

Measure-theoretic closed Steiner symmetrization `Set.closedSteinerSymmetral` for arbitrary compact and null-measurable sets, spherical symmetrization `Set.sphericalSymmetral`, hyperspace circumradius and Hausdorff-to-`L¹` convergence, and the Lutwak–Yang–Zhang polar Steiner inclusion and boundary-equality theorem.

**Main declarations**

- `Set.closedSteinerSymmetral`, `Set.sphericalSymmetral`: closed Steiner and spherical symmetrals.
- `ConvexBody.closedSteinerSymmetral_eq_steinerSymmetral`, `IsCompact.closedSteinerSymmetral`, `Set.closedSteinerSymmetral_ae_eq_tauCeti`, `Set.volume_closedSteinerSymmetral`, `Set.perimeter_closedSteinerSymmetral_le`, `Set.closedSteinerSymmetral_iInter_of_antitone`: section upper semicontinuity, compactness, volume/perimeter/interior/nested-intersection laws.
- `Set.circumradius`, `Set.tendsto_circumradius_of_tendsto_hausdorffDist`, `Set.tendsto_circumradius_iInter_of_antitone`, `Set.exists_subseq_tendsto_hausdorffDist_of_isCompact_subset_closedBall`, `Set.tendsto_volume_symmDiff_of_tendsto_hausdorffDist`: circumradius, Blaschke selection, equal-volume Hausdorff-to-`L¹` convergence, and grid witness `Set.unitIntervalGrid`.
- `ConvexBody.steinerSymmetral_polarBody_le_polarBody_iff`, `ConvexBody.innerSupportFun_eq_one_of_steinerSymmetral_polarBody_eq_polarBody`: Lutwak–Yang–Zhang polar Steiner inclusion and boundary equality.

**Sources**: [Baernstein 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Bianchi, Gardner & Gronchi 2016](https://doi.org/10.1016/j.aim.2016.10.003), *Symmetrization in geometry*; [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*; [Kawohl 1985](https://doi.org/10.1007/bfb0075060), *Rearrangements and Convexity of Level Sets in PDE*; [Chlebík, Cianchi & Fusco 2005](https://doi.org/10.4007/annals.2005.162.525), *The perimeter inequality under Steiner symmetrization: Cases of equality*


### Hausdorff Continuity, Measurability, and Dense Steiner Rounding

`PaperLib.Geometry.Symmetrization.DenseRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Symmetrization/DenseRounding.lean) · 15 public theorems · 1 definitions · 1,011 lines

This module develops the Hausdorff-metric continuity and Borel measurability of volume radius, moment of inertia, Minkowski symmetrization, and Steiner symmetrization on `ConvexBody E`, and proves single-body dense Steiner rounding (Bianchi–Klain–Lutwak–Yang–Zhang), its symmetric ball-sandwich corollary, and an abstract deterministic Lyapunov rounding criterion for iterated Steiner symmetrizations.

**Main declarations**

- `ConvexBody.continuous_volumeRadius`, `ConvexBody.tendsto_volume_real_symmDiff_of_tendsto`, `ConvexBody.tendsto_volume_symmDiff_of_tendsto`, `ConvexBody.abs_momentOfInertia_sub_le`, `ConvexBody.continuous_momentOfInertia`: Hausdorff continuity of volume radius, symmetric-difference measure, and second moment of inertia on `ConvexBody E`.
- `ConvexBody.dist_minkowskiSymmetral_le`, `ConvexBody.continuous_minkowskiSymmetral_sphere`: quantitative and topological joint continuity of Minkowski symmetrization on `Metric.sphere (0 : E) 1 × ConvexBody E`.
- `ConvexBody.continuousAt_steinerSymmetral_of_interior_nonempty`, `ConvexBody.continuous_steinerSymmetral_of_interior_nonempty`: joint continuity of closed convex Steiner symmetrization at every `(u₀, K₀)` where `K₀` has nonempty interior.
- `ConvexBody.measurable_steinerSymmetral_sphere`: joint Borel measurability of closed convex Steiner symmetrization on all of `Metric.sphere (0 : E) 1 × ConvexBody E` (without any interior hypothesis), via monotone outer approximation `K + closedBall 0 (1 / (m + 1))`.
- `ConvexBody.exists_momentOfInertia_steinerSymmetral_lt_of_ne_closedBall`, `ConvexBody.exists_mem_dense_momentOfInertia_steinerSymmetral_lt`: strict moment-of-inertia decrease for any full-dimensional non-ball along a direction in any dense subset of the sphere.
- `ConvexBody.exists_iteratedSteinerSymmetral_hausdorffDist_lt_of_dense`, `ConvexBody.exists_iteratedSteinerSymmetral_sandwich_of_dense`: Bianchi–Klain–Lutwak–Yang–Zhang single-body dense Steiner rounding and its symmetric ball-sandwich corollary.
- `ConvexBody.tendsto_iteratedSteinerSymmetral_of_frequently_ball_drop`: deterministic Lyapunov convergence criterion for iterated Steiner symmetrization sequences.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Volčič 2012](https://doi.org/10.1007/s00526-012-0493-4), *Random Steiner symmetrizations of sets and functions*; [Bianchi, Klain, Lutwak et al. 2011](https://doi.org/10.1016/j.aam.2011.04.005), *A countable set of directions is sufficient for Steiner symmetrization*


### Spherical Lipschitz Bounds, Urysohn's Inequality, and 1D Mean-Radius Identities

`PaperLib.Geometry.Symmetrization.MeanWidthBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Symmetrization/MeanWidthBounds.lean) · 34 public theorems · 3 definitions · 912 lines

Flags: 1 formalization caveat

This module develops quantitative uniform-to-$L^1$/$L^2$ bounds on the unit sphere, Urysohn's inequality relating volume radius to mean radius, and one-dimensional mean-radius identities for convex bodies `ConvexBody E` in finite-dimensional real inner product spaces:

- **Spherical Lipschitz $L^\infty$–$L^1$–$L^2$ polynomial bound**: using the symmetric-Beta marginal of a linear functional under `TauCeti.Probability.uniformSphereMeasure`, we define `ConvexBody.sphericalCapBoxConst` and prove that every $R$-Lipschitz function `f : C(Metric.sphere (0 : EuclideanSpace ℝ (Fin d)) 1, ℝ)` (`d ≥ 1`, `R > 0`) with `‖f‖ ≤ 4 * R` (or zero mean) satisfies `‖f‖ ^ d ≤ sphericalCapBoxConst d * R ^ (d - 1) * ∫ θ, |f θ| ∂σ` and `‖f‖ ^ d ≤ sphericalCapBoxConst d * R ^ (d - 1) * √(∫ θ, (f θ) ^ 2 ∂σ)`. Specializations yield unconditional bounds for `K.centeredSupportFun` and `(K.iteratedMinkowskiSymmetral u n).centeredSupportFun`, together with a full-dimensional 2D counterexample (holding for all `n : ℕ`, including `n ≥ 1`) refuting the unnormalized right-cone constant `d * R ^ (d - 1) / vol(B^{d-1}(0, 1))`.
- **Mean-radius continuity and Urysohn's inequality**: `ConvexBody.meanRadius` is $1$-Lipschitz in the Hausdorff metric, `dist K (closedBall 0 K.meanRadius_nonneg) = ‖K.centeredSupportFunSphere‖`, and combining mean-radius antitonicity along Steiner symmetrizations with single-body dense Steiner rounding (`exists_iteratedSteinerSymmetral_hausdorffDist_lt_of_dense`) yields Urysohn's inequality `K.volumeRadius ≤ K.meanRadius` for every `K : ConvexBody E` in any nontrivial finite-dimensional real inner product space `E`, plus the unit-volume lower bounds `1 ≤ K.meanRadius` and `1 ≤ (K.iteratedSteinerSymmetral u n).meanRadius` and the unconditional `d = 1` identities.

**Main declarations**

- `ConvexBody.centeredSupportFunSphere`, `ConvexBody.circumradius_iteratedMinkowskiSymmetral_le`: bundled centered support function on the unit sphere and circumradius contraction along iterated Minkowski symmetrizations.
- `ConvexBody.sphericalCapBoxConst`, `ConvexBody.sphericalCapBoxConst_pos`, `ConvexBody.pow_supNorm_le_sphericalCapBoxConst_mul_l1`, `ConvexBody.pow_supNorm_le_sphericalCapBoxConst_mul_l2`, `ConvexBody.pow_supNorm_le_sphericalCapBoxConst_mul_l1_of_integral_eq_zero`, `ConvexBody.pow_supNorm_le_sphericalCapBoxConst_mul_l2_of_integral_eq_zero`, `ConvexBody.pow_supNorm_centeredSupportFun_le_mul_l1`, `ConvexBody.pow_supNorm_centeredSupportFun_le_mul_l2`, `ConvexBody.pow_supNorm_centeredSupportFun_iteratedMinkowskiSymmetral_le_mul_l1`, `ConvexBody.pow_supNorm_centeredSupportFun_iteratedMinkowskiSymmetral_le_mul_l2`: spherical cap polynomial $L^\infty$–$L^1$–$L^2$ bounds for Lipschitz functions and centered support functions.
- `ConvexBody.unnormalizedRightConeConst`, `ConvexBody.exists_convexBody_counterexample_unnormalizedRightConeConst_finTwo`: unnormalized right-cone constant and full-dimensional 2D counterexample for all `n : ℕ`.
- `ConvexBody.dist_closedBall_meanRadius_eq_norm_centeredSupportFunSphere`, `ConvexBody.abs_meanRadius_sub_le_dist`, `ConvexBody.continuous_meanRadius`, `ConvexBody.volumeRadius_le_meanRadius`, `ConvexBody.one_le_meanRadius_of_volume_eq_unitBall`, `ConvexBody.one_le_meanRadius_iteratedSteinerSymmetral`, `ConvexBody.meanRadius_eq_half_volume_finOne`, `ConvexBody.meanRadius_iteratedSteinerSymmetral_one_eq_one`: Hausdorff distance to the mean-radius ball, $1$-Lipschitz continuity of mean radius, Urysohn's inequality, and unconditional `d = 1` identities.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Milman & Schechtman 1986](https://doi.org/10.1007/bfb0075912), *Asymptotic Theory of Finite Dimensional Normed Spaces*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*


### Unconditional Mean-Width Gain Inequality (under standard Lean axioms)

`PaperLib.Geometry.Symmetrization.MeanWidthGain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Symmetrization/MeanWidthGain.lean) · 17 public theorems · 3 definitions · 1,100 lines

Flags: 2 formalization caveats

This module proves an unconditional, (under standard Lean axioms) mean-width gain inequality in every positive dimension `d ≥ 1` and for every `ε ≥ 0`, without appealing to the Bokowski–Heil quermassintegral inequality:

- **Explicit unconditional deficit and gain constants**: we define `ConvexBody.unconditionalMeanWidthDeficitConst d` (`∈ (0, 1)` for `d ≥ 2`) and `ConvexBody.unconditionalMeanWidthGainFactor d` (`= 0` for `d = 1`, `∈ (0, 1)` for `d ≥ 2`), built purely from the symmetric-Beta spherical cap mass and the unit-ball volume ratio `vol(B^{d-1}(0, 1)) / vol(B^d(0, 1))`.
- **Normalized deficit inequality for sub-unit bodies**: for every `d ≥ 2` and every convex body `M ≤ closedBall 0 zero_le_one` in `EuclideanSpace ℝ (Fin d)`, `unconditionalMeanWidthDeficitConst d * (vol(B(0, 1) \ M) / vol(B(0, 1))) ≤ 1 - M.meanRadius`. When `0 ∉ M`, strict Hahn–Banach separation yields a macroscopic spherical cap of radius `1 / 2` where `1 - h_M ≥ 1 / 2`. When `0 ∈ M`, each outward normal `u ∈ S^{d-1}` with `δ(u) := 1 - h_M(u) > 0` forces `1 - h_M ≥ δ(u) / 4` on the spherical cap of radius `√(δ(u)) / 2`; extracting a Vitali disjoint subcollection of such caps on `S^{d-1}` simultaneously lower-bounds `1 - M.meanRadius` by `∑' u_i, δ(u_i)^((d+1)/2)` and covers `B(0, 1) \ M` by Euclidean spherical caps of height `10 * δ(u_i)` whose combined volume is bounded by the same `((d + 1) / 2)`-power sum.
- **Unconditional mean-width gain and two-scale iterated Steiner gain**: rescaling any unit-volume convex body `K ≤ closedBall 0 (1 + ε)` by `(1 + ε)⁻¹` yields `K.meanRadius - 1 ≤ unconditionalMeanWidthGainFactor d * ε` for all `d ≥ 1` and `ε ≥ 0`, and applying this at scale `n + m` yields the unconditional two-scale iterated Steiner mean-width gain inequality `meanRadius_iteratedSteinerSymmetral_add_sub_one_le_unconditional` in Lean with standard axioms with zero external axioms.

**Main declarations**

- `ConvexBody.sphereCapLowerConst`, `ConvexBody.sphereCapLowerConst_pos`: explicit positive spherical-cap probability mass lower-bound constant for `d ≥ 2`.
- `ConvexBody.unconditionalMeanWidthDeficitConst`, `ConvexBody.unconditionalMeanWidthDeficitConst_pos`, `ConvexBody.unconditionalMeanWidthDeficitConst_lt_one`: explicit positive normalized-deficit constant in `(0, 1)` for `d ≥ 2`.
- `ConvexBody.unconditionalMeanWidthGainFactor`, `ConvexBody.unconditionalMeanWidthGainFactor_one`, `ConvexBody.unconditionalMeanWidthGainFactor_nonneg`, `ConvexBody.unconditionalMeanWidthGainFactor_pos`, `ConvexBody.unconditionalMeanWidthGainFactor_lt_one`: explicit unconditional mean-width gain contraction factor in `[0, 1)`.
- `ConvexBody.one_sub_meanRadius_ge_of_le_unitBall`: normalized volume-deficit vs mean-radius-deficit inequality for all `M ≤ closedBall 0 zero_le_one` in dimension `d ≥ 2`.
- `ConvexBody.meanRadius_sub_one_le_unconditionalMeanWidthGainFactor_mul`: unconditional (Lean with standard axioms) mean-width gain inequality `K.meanRadius - 1 ≤ unconditionalMeanWidthGainFactor d
- ε` for all `d ≥ 1` and `ε ≥ 0`.
- `ConvexBody.meanRadius_iteratedSteinerSymmetral_add_sub_one_le`, `ConvexBody.meanRadius_iteratedSteinerSymmetral_add_sub_one_le_norm`: unconditional two-scale iterated Steiner mean-width gain inequalities (in Hausdorff-distance and centered-support-norm forms) for all `d ≥ 1`.
- `ConvexBody.unconditionalMeanWidthGain_finOne_eq`, `ConvexBody.exists_convexBody_unconditionalMeanWidthGain_witness_finTwo`: `d = 1` equality and nontrivial full-dimensional `d = 2` witness.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Klartag 2004](https://doi.org/10.1007/s00039-004-0493-4), *Rate of convergence of geometric symmetrizations*; [Groemer 1996](https://doi.org/10.1017/cbo9780511530005), *Geometric Applications of Fourier Series and Spherical Harmonics*


### Support-Function Sphere Isometry, Nikodým Metric, and Hausdorff–Nikodým Equivalence

`PaperLib.Geometry.Symmetrization.Nikodym` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Symmetrization/Nikodym.lean) · 30 public theorems · 2 definitions · 1,288 lines

This module develops the metric, measure-theoretic, and topological bridges between the Hausdorff metric, the support-function uniform norm on the unit sphere, and the Nikodým symmetric-difference distance on `ConvexBody E` in finite-dimensional real inner product spaces:

- **Support-function sphere isometry**: restricting `ConvexBody.innerSupportFun` to the unit sphere `Metric.sphere (0 : E) 1` (`ConvexBody.innerSupportFunSphere`) gives an isometry into `C(Metric.sphere (0 : E) 1, ℝ)` (`ConvexBody.dist_eq_sSup_sphere_abs_innerSupportFun_sub`, `ConvexBody.dist_eq_norm_innerSupportFunSphere_sub`, `ConvexBody.isometry_innerSupportFunSphere`).
- **Nikodým distance and Steiner contraction**: `ConvexBody.nikodymDist K L = volume.real ((K : Set E) ∆ L)` is a symmetric, subadditive pseudometric on `ConvexBody E` satisfying nested equality, scaling homogeneity, equal-volume halving, and `1`-Lipschitz contraction under Steiner symmetrization (`ConvexBody.nikodymDist_steinerSymmetral_le`, `ConvexBody.nikodymDist_iteratedSteinerSymmetral_le`).
- **Minkowski coordinate-slab comparison (`d_N ≤ C(d, R) * d_H`)**: telescoping `d` axial segments along `stdOrthonormalBasis ℝ E` via orthogonal-slice Fubini gives an explicit uniform Lipschitz bound `ConvexBody.nikodymDist_le_mul_dist` and Hausdorff continuity of `volume.real` and `nikodymDist`.
- **Dimension-general cap comparison (`d_H ≤ C(d) * d_N^(2/(d+1))`)**: a coordinate-free orthogonal-slice cap volume lower bound works uniformly for every positive dimension `d ≥ 1`, yielding `ConvexBody.dist_closedBall_one_le_mul_nikodymDist_rpow` and its rescaled positive-volume form `ConvexBody.hausdorffDist_closedBall_le_mul_nikodymDist_rpow`.
- **Measurability, separability, and topology equivalence**: canonical `SecondCountableTopology`, `SeparableSpace`, `MeasurableSpace`, and `BorelSpace` instances on `ConvexBody E` (via `ConvexBody.isClosedEmbedding_toNonemptyCompacts`), Hausdorff–Nikodým convergence and topology equivalence on full-dimensional bodies `{K : ConvexBody E // (interior (K : Set E)).Nonempty}`, and `[Nontrivial]` non-vacuity and sharpness witnesses showing that distinct null-volume segments have zero Nikodým distance.

**Main declarations**

- `ConvexBody.innerSupportFunSphere`, `ConvexBody.dist_eq_sSup_sphere_abs_innerSupportFun_sub`, `ConvexBody.dist_eq_norm_innerSupportFunSphere_sub`, `ConvexBody.isometry_innerSupportFunSphere`: support-function isometry on the unit sphere.
- `ConvexBody.nikodymDist`, `ConvexBody.nikodymDist_self`, `ConvexBody.nikodymDist_comm`, `ConvexBody.nikodymDist_triangle`, `ConvexBody.nikodymDist_of_le`, `ConvexBody.nikodymDist_smul`, `ConvexBody.nikodymDist_eq_two_mul_sdiff`, `ConvexBody.nikodymDist_steinerSymmetral_le`, `ConvexBody.nikodymDist_iteratedSteinerSymmetral_le`: Nikodým distance and Steiner contraction.
- `ConvexBody.nikodymDist_le_mul_dist`, `ConvexBody.continuous_volumeReal`, `ConvexBody.continuous_nikodymDist`: Minkowski slab comparison and Hausdorff continuity of volume.
- `ConvexBody.dist_closedBall_one_le_mul_nikodymDist_rpow`, `ConvexBody.hausdorffDist_closedBall_le_mul_nikodymDist_rpow`: dimension-general cap comparison between Hausdorff and Nikodým distances to a centered ball.
- `ConvexBody.instSecondCountableTopology`, `ConvexBody.instSeparableSpace`, `ConvexBody.instMeasurableSpace`, `ConvexBody.instBorelSpace`: hyperspace Borel and second-countability instances.
- `ConvexBody.nikodymDist_eq_zero_iff_of_nonempty_interior`, `ConvexBody.tendsto_iff_tendsto_nikodymDist_of_nonempty_interior`, `ConvexBody.tendsto_subtype_nonempty_interior_iff`, `ConvexBody.exists_fullDim_distinct_nikodymDist_pos_finTwo`, `ConvexBody.exists_distinct_nikodymDist_zero_finTwo`: Hausdorff–Nikodým equivalence on full-dimensional convex bodies and `[Nontrivial]` non-vacuity / sharpness witnesses.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Shephard & Webster 1965](https://doi.org/10.1112/s0025579300005179), *Metrics for sets of convex bodies*; [Groemer 1996](https://doi.org/10.1017/cbo9780511530005), *Geometric Applications of Fourier Series and Spherical Harmonics*


### Symmetric Decreasing Rearrangement, Riesz–Sobolev, and Steiner Symmetrization

`PaperLib.Geometry.Symmetrization.SteinerSchwarzRearrange.RieszSobolevRearrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Symmetrization/SteinerSchwarzRearrange/RieszSobolevRearrangement.lean) · 28 public theorems · 11 definitions · 1,342 lines

Reusable rearrangement and symmetrization inequalities on real normed and Euclidean spaces built on `TauCeti.schwarzRearrangement` and `TauCeti.steinerSymmetrization` under standard Lean axioms: layer-cake equimeasurability, Crandall–Tartar `Lᵖ` nonexpansivity, Lieb–Loss convex contraction, Hardy–Littlewood inequality and centered-ball equality cases, 1D continuous Riesz–Sobolev inequality, and Steiner diameter, parallel-body (`steinerSymmetrization_add_ball_subset`, `volume_steinerSymmetrization_add_ball_le`), and perimeter contraction.

**Public declarations** (extracted from source; the module docstring lists none)

`realSchwarzRearrangement`, `realSchwarzRearrangement_def`, `realSchwarzRearrangement_apply`, `realSchwarzRearrangement_nonneg`, `measurable_realSchwarzRearrangement`, `layerCake_lintegral_schwarzRearrangement`, `layerCake_symmetricRearrangement_equimeasurable`, `integral_realSchwarzRearrangement`, `eLpNorm_realSchwarzRearrangement`, `nonexpansive_lpContraction_rearrangement`, `eLpNorm_sub_realSchwarzRearrangement_le`, `lintegral_hinge_schwarzRearrangement_le`, `lintegral_convex_sub_schwarzRearrangement_le`, `integral_convex_sub_realSchwarzRearrangement_le`, `hardyLittlewood_rearrangement_integral_le`, `hardyLittlewood_real_integral_le`, `hardyLittlewood_ball_indicator_eq_iff_le`, `hardyLittlewood_ball_indicator_eq_iff_ge`, `exists_strict_hardyLittlewood_gap`, `rieszSobolev_set_lintegral_le`, `rieszSobolev_lintegral_le`, `rieszSobolev_real_integral_le`, `exists_strict_rieszSobolev_gap`, `diam_steinerSymmetrization_le`, `steinerSymmetrization_add_ball_subset`, `volume_steinerSymmetrization_add_ball_le`, `minkowskiPerimeter`, `minkowskiPerimeter_def`, `minkowskiPerimeter_steinerSymmetrization_le`, `exists_strict_steiner_diam_and_perimeter_contraction`

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Baernstein 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Brascamp, Lieb & Luttinger 1974](https://doi.org/10.1016/0022-1236(74)90013-5), *A general rearrangement inequality for multiple integrals*; [Crandall & Tartar 1980](https://doi.org/10.1090/s0002-9939-1980-0553381-x), *Some Relations Between Nonexpansive and Order Preserving Mappings*


