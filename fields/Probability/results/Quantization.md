# Quantization

Area `PaperLib.Probability.Quantization` of DeepMind's PaperLib: 3 modules, 173 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 55 | Foundations of Quantization for Probability Measures |
| `DiscreteNat` | 91 | Quadratic Quantization for Discrete Laws on the Positive Integers |
| `VoronoiCVT` | 27 | Centroidal Voronoi Properties of Optimal Sets of Means |

### Foundations of Quantization for Probability Measures

`PaperLib.Probability.Quantization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantization/Basic.lean) · 55 public theorems · 6 definitions · 1,138 lines

Flags: 3 formalization caveats

This module develops the foundational quadratic quantization theory of probability measures on pseudometric, Banach, and Hilbert spaces, bridged canonically to `MeasureTheory.voronoiCellIn`, `MeasureTheory.voronoiQuantizedMeasure`, `TauCeti.HasFiniteMoment`, `TauCeti.wassersteinEDist`, and `TauCeti.wassersteinQuantizationError`:

1. **Voronoi regions**: for a finite codebook `α : Finset X` and center `a : X` in a pseudometric space `X`, `ProbabilityTheory.voronoiRegion` defines the global closed Voronoi region `{x : X | ∀ b ∈ α, dist x a ≤ dist x b}` as `MeasureTheory.voronoiCellIn Set.univ α a`, together with nearest-point `Finset.inf'` characterization, closedness, Borel measurability, and covering identities.
2. **Distortion error, $n$th quantization error, and quadratic Wasserstein bridge**: `ProbabilityTheory.distortionError` defines the quadratic distortion `∫ x, (α.inf' hα fun a ↦ dist x a) ^ 2 ∂P` (with value `0` on `∅`), and `ProbabilityTheory.quantizationError` defines the $n$th quantization error as the `sInf` of `distortionError P α` over nonempty codebooks of cardinality at most `n`. Under finite second moments (`ProbabilityTheory.hasFiniteMoment_two_iff_integrable_norm_sq`), we equate `distortionError P α` with `(W₂(P, voronoiQuantizedMeasure Set.univ α P))²` and `quantizationError n P` with `(TauCeti.wassersteinQuantizationError 2 n P).toReal ^ 2`.
3. **Optimal sets of $n$-means and Graf--Luschgy existence & exact-cardinality theorem**: `ProbabilityTheory.IsOptimalNMeans` characterizes optimal codebooks of size at most `n`. We prove existence of optimal $n$-means on proper normed spaces (`ProbabilityTheory.exists_isOptimalNMeans`), strict positivity of distortion when `(α.card : ENat) < P.support.encard`, and exact cardinality `α.card = n` whenever `(n : ENat) ≤ P.support.encard` (`ProbabilityTheory.IsOptimalNMeans.card_eq`, without requiring finite-dimensionality or properness).
4. **Pythagorean set-average identity and optimal $1$-mean**: on any separable real Hilbert space, we establish Bochner integrability of the identity under finite second moment, the setwise and global Huygens--Steiner / Pythagorean identities around `⨍ z in S, z ∂P` and global mean `∫ x, x ∂P`, uniqueness `{∫ x, x ∂P}` of the optimal $1$-mean, and the variance formula `quantizationError 1 P = ∫ x, ‖x - ∫ y, y ∂P‖ ^ 2 ∂P`.
5. **Quantization dimension and exponential-decay zero-dimension criterion**: `ProbabilityTheory.HasQuantizationDimension` and `ProbabilityTheory.quantizationDimension` formalize the asymptotic rate `2 log n / (-log Vₙ(P))`, and we prove that eventual geometric decay `0 < Vₙ(P) ≤ C rⁿ` (`0 < r < 1`) forces quantization dimension `0`.
6. **Concrete benchmarks on `ℝ` and `EuclideanSpace ℝ (Fin 2)`**: non-vacuity and sharpness witnesses for discrete mixtures, continuous uniform laws, and multidimensional Euclidean laws.

**Main declarations**

- `ProbabilityTheory.voronoiRegion`, `ProbabilityTheory.voronoiRegion_def`, `ProbabilityTheory.mem_voronoiRegion_iff`, `ProbabilityTheory.mem_voronoiRegion_iff_dist_eq_inf'`, `ProbabilityTheory.self_mem_voronoiRegion`, `ProbabilityTheory.voronoiRegion_singleton`, `ProbabilityTheory.voronoiRegion_subset_of_subset`, `ProbabilityTheory.isClosed_voronoiRegion`, `ProbabilityTheory.measurableSet_voronoiRegion`, `ProbabilityTheory.biUnion_voronoiRegion`.
- `ProbabilityTheory.distortionError`, `ProbabilityTheory.distortionError_def`, `ProbabilityTheory.distortionError_of_nonempty`, `ProbabilityTheory.distortionError_empty`, `ProbabilityTheory.distortionError_singleton`, `ProbabilityTheory.distortionError_nonneg`, `ProbabilityTheory.distortionError_eq_sum_disjointVoronoiCellIn`, `ProbabilityTheory.distortionError_eq_sum_voronoiRegion`, `ProbabilityTheory.distortionError_anti_of_integrable`, `ProbabilityTheory.integrable_inf'_dist_sq`, `ProbabilityTheory.distortionError_anti`, `ProbabilityTheory.hasFiniteMoment_two_iff_integrable_norm_sq`, `ProbabilityTheory.distortionError_eq_wassersteinEDist_voronoiQuantizedMeasure_sq`.
- `ProbabilityTheory.quantizationError`, `ProbabilityTheory.quantizationError_def`, `ProbabilityTheory.quantizationError_zero`, `ProbabilityTheory.quantizationError_nonneg`, `ProbabilityTheory.quantizationError_le_distortionError`, `ProbabilityTheory.le_quantizationError`, `ProbabilityTheory.quantizationError_anti`, `ProbabilityTheory.quantizationError_eq_wassersteinQuantizationError_sq`.
- `ProbabilityTheory.IsOptimalNMeans`, `ProbabilityTheory.isOptimalNMeans_def`, `ProbabilityTheory.isOptimalNMeans_iff`, `ProbabilityTheory.IsOptimalNMeans.nonempty`, `ProbabilityTheory.IsOptimalNMeans.card_le`, `ProbabilityTheory.IsOptimalNMeans.distortionError_le`, `ProbabilityTheory.IsOptimalNMeans.distortionError_eq_quantizationError`, `ProbabilityTheory.isOptimalNMeans_iff_distortionError_eq_quantizationError`, `ProbabilityTheory.exists_isOptimalNMeans`, `ProbabilityTheory.distortionError_pos_of_lt_support_encard`, `ProbabilityTheory.IsOptimalNMeans.card_eq`, `ProbabilityTheory.IsOptimalNMeans.card_eq_of_infinite_support`, `ProbabilityTheory.quantizationError_pos_of_infinite_support`.
- `ProbabilityTheory.integrable_id_of_integrable_norm_sq`, `ProbabilityTheory.setIntegral_norm_sub_sq_eq_setAverage_add`, `ProbabilityTheory.integral_norm_sub_sq_eq_integral_add`, `ProbabilityTheory.isOptimalNMeans_one_iff`, `ProbabilityTheory.quantizationError_one_eq`.
- `ProbabilityTheory.HasQuantizationDimension`, `ProbabilityTheory.hasQuantizationDimension_def`, `ProbabilityTheory.hasQuantizationDimension_iff`, `ProbabilityTheory.quantizationDimension`, `ProbabilityTheory.quantizationDimension_def`, `ProbabilityTheory.HasQuantizationDimension.quantizationDimension_eq`, `ProbabilityTheory.HasQuantizationDimension.unique`, `ProbabilityTheory.hasQuantizationDimension_zero_of_eventually_exp_decay`, `ProbabilityTheory.quantizationDimension_eq_zero_of_eventually_exp_decay`.
- `ProbabilityTheory.exists_twoPoint_real_quantization_witness`, `ProbabilityTheory.exists_uniformIcoTwo_quantization_witness`, `ProbabilityTheory.exists_euclidean_finTwo_quantization_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes monotonicity and Wasserstein-2 representations of distortion and quantization errors, existence and full-cardinality properties of optimal n-means codebooks on Euclidean spaces, Huygens-Steiner variance identities, and vanishing quantization dimension under exponential error decay. (55 declarations; Graf & Luschgy 2000; Zádor 1982; Luschgy & Pagès 2002)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*; [Luschgy & Pagès 2002](https://doi.org/10.1016/s0022-1236(02)00010-1), *Functional quantization of Gaussian processes*


### Quadratic Quantization for Discrete Laws on the Positive Integers

`PaperLib.Probability.Quantization.DiscreteNat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantization/DiscreteNat.lean) · 91 public theorems · 12 definitions · 1,492 lines

Flags: 4 formalization caveats

One-dimensional quadratic quantization theory for strictly positive discrete probability laws `P = ∑' j : ℕ, p j • δ_{j}` on `{1, 2, 3, ...}` with finite second moment (`IsPosNatPMF`, `natPosMeasure`), conditional means and squared-error functionals (`natIntervalAv`, `natTailAv`, `natIntervalEr`, `natTailEr`), 1D Voronoi intervals and distortion lower bounds, the contiguous integer cut-point theorem (`natCutpointMeans`, `natCutpointError`, unique cut-points `1 = c₀ < ... < c_{n-1}`, variational `sInf` formula), dyadic geometric-tail formulas, and non-vacuity/sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.IsPosNatPMF`, `ProbabilityTheory.natPosMeasure`, `ProbabilityTheory.isProbabilityMeasure_natPosMeasure`, `ProbabilityTheory.support_natPosMeasure`, `ProbabilityTheory.integrable_sq_natPosMeasure_iff`.
- `ProbabilityTheory.natIntervalAv`, `ProbabilityTheory.natTailAv`, `ProbabilityTheory.natIntervalEr`, `ProbabilityTheory.natTailEr`, `ProbabilityTheory.isOptimalNMeans_one_natPosMeasure_iff`, `ProbabilityTheory.quantizationError_one_natPosMeasure`.
- `ProbabilityTheory.mem_voronoiRegion_real_fin_iff`, `ProbabilityTheory.voronoiRegion_real_fin_*`, `ProbabilityTheory.sum_natIntervalEr_lt_distortionError`, `ProbabilityTheory.sum_natIntervalEr_add_natTailEr_le_distortionError`.
- `ProbabilityTheory.natCutpointMeans`, `ProbabilityTheory.natCutpointError`, `ProbabilityTheory.distortionError_natCutpointMeans_le`, `ProbabilityTheory.distortionError_natCutpointMeans_eq`, `ProbabilityTheory.exists_cutpoints_of_isOptimalNMeans_natPosMeasure`, `ProbabilityTheory.quantizationError_natPosMeasure_eq_sInf_cutpoints`.
- `ProbabilityTheory.natTailAv_dyadic`, `ProbabilityTheory.natTailEr_dyadic`, `ProbabilityTheory.natIntervalEr_pair_dyadic`, `ProbabilityTheory.natIntervalEr_triple_dyadic`, `ProbabilityTheory.natIntervalEr_quad_dyadic`.
- `ProbabilityTheory.exists_dyadicPosNatPMF_witness`, `ProbabilityTheory.exists_nonpos_tail_zero_er_witness`, `ProbabilityTheory.exists_posNatPMF_infinite_second_moment_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Steiner variance decompositions, contiguous integer-cutpoint characterization of optimal n-means codebooks on positive-integer laws, and closed-form conditional means and quantization errors for dyadic geometric tails. (91 declarations; Zádor 1982; Du, Faber & Gunzburger 1999; Luschgy & Pagès 2002)

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*; [Du, Faber & Gunzburger 1999](https://doi.org/10.1137/s0036144599352836), *Centroidal Voronoi Tessellations: Applications and Algorithms*; [Luschgy & Pagès 2002](https://doi.org/10.1016/s0022-1236(02)00010-1), *Functional quantization of Gaussian processes*


### Centroidal Voronoi Properties of Optimal Sets of Means

`PaperLib.Probability.Quantization.VoronoiCVT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantization/VoronoiCVT.lean) · 27 public theorems · 2 definitions · 1,149 lines

This module establishes the Graf--Luschgy centroidal Voronoi tessellation properties for optimal sets of $n$-means on separable real Hilbert spaces (without finite-dimensionality or properness restrictions), together with open Voronoi cell geometry and sharpness counterexamples:

1. **Open Voronoi cells and half-space boundary geometry**: on any pseudometric space `X`, `ProbabilityTheory.openVoronoiRegion` defines the strict Voronoi cell `{x : X | ∀ b ∈ α, b ≠ a → dist x a < dist x b}`. On any real inner product space `E`, we prove `interior (voronoiRegion α a) = openVoronoiRegion α a`, identify the topological boundary `frontier (voronoiRegion α a)` with `voronoiRegion α a \ openVoronoiRegion α a`, contain it in the union of pairwise bisectors `{x : E | dist x a = dist x b}`, and equate it with `⋃ (b ∈ α) (_ : b ≠ a), voronoiRegion α a ∩ voronoiRegion α b` when `a ∈ α`.
2. **Centroidal Voronoi properties of optimal sets of $n$-means**: on any Borel normed group `E`, if `P` is a probability measure with finite second moment and `(n : ENat) ≤ P.support.encard`, every cell of an optimal set of $n$-means `α` carries strictly positive `P`-mass (`ProbabilityTheory.IsOptimalNMeans.measure_voronoiRegion_pos` and `ProbabilityTheory.IsOptimalNMeans.measure_openVoronoiRegion_pos`). On any separable real Hilbert space `E`, comparing two measurable Voronoi tie-breaking partitions yields:
- conditional-expectation stationarity (`a = ⨍ x in voronoiRegion α a, x ∂P` whenever `0 < P (voronoiRegion α a)`, and unconditionally when `(n : ENat) ≤ P.support.encard`),
- `P`-null pairwise Voronoi overlaps `P (voronoiRegion α a ∩ voronoiRegion α b) = 0` (`a ≠ b`),
- `P`-null Voronoi boundaries `P (frontier (voronoiRegion α a)) = 0`,
- additive cellwise distortion decomposition `distortionError P α = ∑ a ∈ α, ∫ x in voronoiRegion α a, ‖x - a‖ ^ 2 ∂P`, and
- closed convex hull localization `a ∈ closure (convexHull ℝ P.support)`.
3. **Positive benchmark and sharpness counterexamples on `ℝ`**: we verify all centroidal Voronoi properties on `(1 / 2) δ₀ + (1 / 2) δ₂` with `α = {0, 2}`, show that omitting `(n : ENat) ≤ P.support.encard` allows zero-mass cells and centroid failure via `n = 3`, `α = {0, 2, 5}` on `(1 / 2) δ₀ + (1 / 2) δ₂`, and show that omitting optimality allows positive boundary mass, failed centroid stationarity, and failed additive distortion decomposition via `α = {-1, 1}` on `(1 / 3) (δ_{-1} + δ₀ + δ₁)`.

**Main declarations**

- `ProbabilityTheory.openVoronoiRegion`, `ProbabilityTheory.openVoronoiRegion_def`, `ProbabilityTheory.mem_openVoronoiRegion_iff`, `ProbabilityTheory.openVoronoiRegion_singleton`, `ProbabilityTheory.openVoronoiRegion_subset_voronoiRegion`, `ProbabilityTheory.isOpen_openVoronoiRegion`, `ProbabilityTheory.openVoronoiRegion_subset_interior_voronoiRegion`, `ProbabilityTheory.openVoronoiRegion_eq_sdiff_biUnion`, `ProbabilityTheory.measurableSet_openVoronoiRegion`, `ProbabilityTheory.interior_voronoiRegion_eq_openVoronoiRegion`, `ProbabilityTheory.frontier_voronoiRegion_eq_diff_open`, `ProbabilityTheory.frontier_voronoiRegion_subset_bisectors`, `ProbabilityTheory.frontier_voronoiRegion_eq_biUnion_inter`.
- `ProbabilityTheory.IsOptimalNMeans.measure_openVoronoiRegion_pos`, `ProbabilityTheory.IsOptimalNMeans.measure_voronoiRegion_pos`, `ProbabilityTheory.IsOptimalNMeans.eq_setAverage_voronoiRegion_of_pos`, `ProbabilityTheory.IsOptimalNMeans.eq_setAverage_voronoiRegion`, `ProbabilityTheory.IsOptimalNMeans.measure_voronoiRegion_inter_eq_zero`, `ProbabilityTheory.IsOptimalNMeans.measure_frontier_voronoiRegion_eq_zero`, `ProbabilityTheory.IsOptimalNMeans.openVoronoiRegion_ae_eq_voronoiRegion`, `ProbabilityTheory.IsOptimalNMeans.eq_setAverage_openVoronoiRegion_of_pos`, `ProbabilityTheory.IsOptimalNMeans.eq_setAverage_openVoronoiRegion`, `ProbabilityTheory.IsOptimalNMeans.distortionError_eq_sum_voronoiRegion`, `ProbabilityTheory.IsOptimalNMeans.mem_closedConvexHull_support`, `ProbabilityTheory.IsOptimalNMeans.centroidalVoronoi_properties`.
- `ProbabilityTheory.exists_twoPoint_cvt_positive_witness`, `ProbabilityTheory.exists_cvt_support_card_sharpness_witness`, `ProbabilityTheory.exists_cvt_nonoptimal_sharpness_witness`.

**Literature-linked results**

- *theorem, close match* — Proves interior and bisector-frontier identities for Euclidean Voronoi cells and establishes Lloyd centroidal Voronoi tessellation properties, positive cell mass, negligible cell boundaries, and convex-hull containment for optimal n-means codebooks. (27 declarations; Du, Faber & Gunzburger 1999; Zádor 1982)

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Du, Faber & Gunzburger 1999](https://doi.org/10.1137/s0036144599352836), *Centroidal Voronoi Tessellations: Applications and Algorithms*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*


