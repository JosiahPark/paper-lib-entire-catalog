# Metric Space — ScaleStabilizer – WilsonSemimetric

Area `PaperLib.Topology.MetricSpace` of DeepMind's PaperLib: 271 modules, 12,192 public theorems, 1,923 definitions. This file is part 4 of 4 (36 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ScaleStabilizer` | 42 | Scaled Metric Spaces, Scale Stabilizers, and Realization Gromov–Hausdorff Bridges |
| `SemimetricDimension` | 26 | Semimetric Hausdorff Measure, Minkowski Dimensions, Strong Regularity, and Geometric Doubling |
| `SemimetricPacking` | 44 | Semimetric Ball Packings and Near-Optimality Dimension |
| `SeparatedSet` | 34 | Separated Sets, Uniformly Separated Sets, and Maximal Nets |
| `SequenceDistance` | 26 | Sequence Product Distance and Premetric Product Topology |
| `SetDist` | 48 | Infimal Set Distance Extensions and Finite-Horizon Tube Distance |
| `ShortcutMetric` | 65 | One-Point Shortcut Metric Spaces |
| `SphericalCompleteness` | 25 | Spherical Completeness, Ultrametric Principles, and Open-Set Ball Decompositions |
| `StarMetric` | 49 | $t$-Definers and $\star$-Metric Spaces |
| `SuperMetric` | 32 | Super-Metric Spaces, Sequential Convergence, and Picard Operators |
| `Suprametric` | 51 | Suprametric Spaces, Berzig Transformations, Induced Metrics, and Completeness |
| `SuprametricSpace/Basic` | 130 | Suprametric Spaces, Generalized Distance Hierarchy, and Separating Witnesses |
| `SuprametricSpace/Contraction` | 62 | Contractions and Matkowski Fixed-Point Theorems on $b$-Suprametric Spaces |
| `SuprametricSpace/Topology` | 37 | Sequential Continuity, Short-Step Chains, and Induced Topology on $b$-Suprametric Spaces |
| `TakahashiConvex` | 72 | Takahashi Convex Metric Spaces and Non-Normable Geodesic Witness |
| `TameMetric/GrowthExponent` | 26 | Tame Covering Growth and the Covering-Growth Exponent |
| `TameMetric/HilbertCube` | 24 | Metric Geometry and Finite Covering Estimates on the Hilbert Cube |
| `TameMetric/ProductSpanning` | 26 | Averaged $\ell^p$ Product Metrics and Sparse-Coordinate Covering Bounds |
| `TameMetric/Spanning` | 27 | Open Spanning Sets and Open Spanning Numbers |
| `ThompsonCone` | 46 | The Positive Orthant and Thompson Part Metric |
| `ThompsonContraction/Basic` | 21 | Iterative Convergence, Eventually-Invariant Contractions, and Product Orthant Boxes |
| `ThompsonContraction/FractionalLinear` | 16 | Williams–Lau Contraction Factor and Positive Reciprocal-Linear Operators |
| `ThompsonNormBound` | 6 | Norm Comparison Bounds via the Thompson Part Metric on the Positive Orthant |
| `TruncatedMetric` | 20 | Standard Truncated Bounded Metric $d^*(x, y) = \min(d(x, y), 1)$ |
| `UniformPerfect` | 56 | Uniformly Perfect Metric Spaces |
| `UniformPorosity` | 21 | Uniform Metric Porosity and the Luukkainen--Fraser Assouad Characterization |
| `UniformlyProper` | 43 | Uniformly Proper Maps, Equivariant Lipschitz Homotopies, and FUPD Isometric Actions |
| `Urysohn/Basic` | 19 | Finite Metric Extension Properties and the Rational Urysohn Space |
| `Urysohn/Uniqueness` | 17 | The Urysohn Universal Metric Space: Completion, Universality, and Uniqueness |
| `UrysohnSpace/Basic` | 16 | The Universal Urysohn Metric Space and Katětov's Extension Theorem |
| `UrysohnSpace/Katetov` | 54 | Katětov's Rational Construction of the Urysohn Space |
| `WeakMetric` | 144 | Weak Metrics, Symmetrization, Topologies, and Log-Supremum Ratios |
| `WeakPrecompact` | 23 | Precompactness, Hereditary Precompactness, and Left K-Cauchy Sequences in Weak Metric Spaces |
| `WeakTangent` | 35 | Tricot Product Bounds, Homotheties, and Weak Tangents for Assouad Dimension |
| `WellContained` | 83 | Metric Complements and Well-Contained Sets in Pseudometric Spaces |
| `WilsonSemimetric` | 45 | Wilson Semimetrics and the Condition II Semimetric Metrization Theorem |

### Scaled Metric Spaces, Scale Stabilizers, and Realization Gromov–Hausdorff Bridges

`PaperLib.Topology.MetricSpace.ScaleStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/ScaleStabilizer.lean) · 42 public theorems · 7 definitions · 590 lines

Building on `PaperLib.Metric.setEDist` from `PaperLib.Geometry.Metric.FermatSteiner.Basic` and `Metric.realizationEGHDist` from `PaperLib.Geometry.Metric.GromovHausdorffCloud.Basic`, this module develops real infimum characterizations of extended set-to-set distance, universe-polymorphic subset realization bounds and pseudometric/compact bridges for realization Gromov–Hausdorff distance, and positive-unit rescaled pseudometric spaces `Metric.Scaled c X` alongside the multiplicative scale stabilizer subgroup `Metric.scaleStabilizer X ≤ ℝ≥0ˣ`.

**Main declarations**

- `Metric.setEDist_singleton`, `Metric.setEDist_image`, `Metric.ofReal_le_setEDist_iff`, `Metric.forall_lt_dist_of_ofReal_lt_setEDist`, `Metric.setEDist_eq_ofReal_sInf`, `Metric.ofReal_lt_setEDist_iff_sInf`: singleton evaluation, isometric invariance, and real `sInf` characterizations of `PaperLib.Metric.setEDist`.
- `Metric.IsMetricRealization`, `Metric.realizationEGHDist_le_of_isMetricRealization`, `Metric.realizationEGHDist_subtype_le_hausdorffEDist`, `Metric.realizationEGHDist_self`, `Metric.realizationEGHDist_comm`, `Metric.realizationEGHDist_triangle`, `GromovHausdorff.realizationEGHDist_eq_ofReal_ghDist`, `GromovHausdorff.ghDist_eq_toReal_realizationEGHDist`: subset-pair metric realizations in arbitrary ambient universes, extended pseudometric laws, and compatibility with `GromovHausdorff.ghDist` on nonempty compact metric spaces.
- `Metric.Scaled`, `Metric.scaleStabilizer`: rescaled pseudometric space $cX$ for $c \in \mathbb{R}_{\ge 0}^\times$ and the multiplicative scale stabilizer subgroup $\mathrm{St}(X) \le \mathbb{R}_{\ge 0}^\times$, together with similarity scaling laws for extended diameter and set-to-set distance and benchmark computations on real seminormed spaces, nontrivial bounded metric spaces, and $\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Real-infimum set distance characterization and triangle/realization bounds for extended Gromov-Hausdorff distance. (5 declarations; Burago, Burago & Ivanov 2001)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov, Lafontaine & Pansu 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*


### Semimetric Hausdorff Measure, Minkowski Dimensions, Strong Regularity, and Geometric Doubling

`PaperLib.Topology.MetricSpace.SemimetricDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SemimetricDimension.lean) · 26 public theorems · 10 definitions · 1,081 lines

This module develops geometric measure theory and metric-type regularity on semimetric spaces:

- Strong regularity (`Metric.IsStronglyRegularSemimetric`) via linear small-scale control of the two-step triangle modulus $\Phi_c(r, r) \le \mathrm{ofReal}(C r)$ and its $\limsup$ characterization, plus permanence for quasi-metric ($b$-metric) spaces.
- Geometric doubling (`Metric.IsSemimetricDoubling`) for open semimetric balls and iterated dyadic ball-covering bounds.
- Semimetric Hausdorff premeasure and outer measure (`Metric.semimetricHausdorffPremeasure`, `Metric.semimetricHausdorffMeasure`), open-cover Hausdorff premeasure and outer measure (`Metric.semimetricOpenHausdorffPremeasure`, `Metric.semimetricOpenHausdorffMeasure`), agreement with `MeasureTheory.Measure.hausdorffMeasure` on pseudometric spaces, Carathéodory measurability of Borel sets in `Metric.semimetricTopology c`, similitude scaling, and exponent monotonicity.
- Semimetric Hausdorff dimension (`Metric.semimetricHausdorffDim`) and lower/upper Minkowski (box-counting) dimensions (`Metric.semimetricLowerMinkowskiDim`, `Metric.semimetricUpperMinkowskiDim`), together with the fundamental dimension inequality $\dim_{\mathrm{H}}(A) \le \underline{\dim}_{\mathrm{M}}(A) \le \overline{\dim}_{\mathrm{M}}(A)$.

**Main declarations**

- `Metric.IsStronglyRegularSemimetric`, `Metric.IsStronglyRegularSemimetric.isRegularSemimetric`, `Metric.isStronglyRegularSemimetric_iff_limsup`, `Metric.isNormalSemimetric_of_quasiMetric`, `Metric.isStronglyRegularSemimetric_of_quasiMetric`: strong regularity, $\limsup$ equivalence, and quasi-metric ($b$-metric) permanence.
- `Metric.IsSemimetricDoubling`, `Metric.exists_ball_cover_pow_of_doubling`: geometric doubling and multi-scale dyadic covering bounds.
- `Metric.semimetricHausdorffPremeasure`, `Metric.semimetricHausdorffMeasure`, `Metric.semimetricOpenHausdorffPremeasure`, `Metric.semimetricOpenHausdorffMeasure`, `Metric.semimetricHausdorffMeasure_le_semimetricOpenHausdorffMeasure`, `Metric.semimetricHausdorffMeasure_dist`, `Metric.borel_le_caratheodory_semimetricHausdorff`, `Metric.borel_le_caratheodory_semimetricOpenHausdorff`, `Metric.semimetricHausdorffMeasure_image_of_similitude`, `Metric.semimetricOpenHausdorffMeasure_image_of_similitude`, `Metric.semimetricHausdorffMeasure_eq_zero_of_lt`: semimetric Hausdorff outer measures, Borel Carathéodory measurability, similitude scaling, and zero-measure above finite-measure exponents.
- `Metric.semimetricHausdorffDim`, `Metric.semimetricHausdorffDim_eq_of_pos_of_lt_top`, `Metric.semimetricCoveringNumber`, `Metric.semimetricLowerMinkowskiDim`, `Metric.semimetricUpperMinkowskiDim`, `Metric.semimetricLowerMinkowskiDim_le_semimetricUpperMinkowskiDim`, `Metric.semimetricHausdorffDim_le_semimetricLowerMinkowskiDim`: Hausdorff and Minkowski dimensions and their ordering.

**Literature-linked results**

- *theorem, close match* — Borel measurability via Caratheodory criterion, similitude scaling, and Hausdorff &lt;= lower Minkowski &lt;= upper Minkowski dimension inequalities on semimetric spaces. (7 declarations; Mattila 1995)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Bubeck, Munos, Stoltz & Szepesvári 2011](https://doi.org/10.5555/1953048.2021053), *X-Armed Bandits*


### Semimetric Ball Packings and Near-Optimality Dimension

`PaperLib.Topology.MetricSpace.SemimetricPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SemimetricPacking.lean) · 44 public theorems · 9 definitions · 909 lines

This module develops open semimetric balls (`Metric.semimetricBall`), extended-real semimetric diameters (`Metric.semimetricEDiam`), interior semimetric ball packings (`Metric.IsSemimetricBallPacking`), packing numbers (`Metric.semimetricPackingNumber`), $\varepsilon$-near-optimal level sets (`Metric.nearOptSet`), near-optimality dimension power-law bounds (`Metric.HasNearOptDimensionBound`), and the near-optimality dimension (`Metric.nearOptDim`) for arbitrary real-valued payoffs and bivariate dissimilarities on a type $X$.

**Main declarations**

- `Metric.semimetricBall`, `Metric.semimetricBall_def`, `Metric.mem_semimetricBall`, `Metric.semimetricBall_mono`, `Metric.IsSemimetric.self_mem_semimetricBall`, `Metric.semimetricBall_dist`: open semimetric balls, monotonicity, diagonal membership, and coincidence with `Metric.ball`.
- `Metric.semimetricEDiam`, `Metric.semimetricEDiam_def`, `Metric.semimetricEDiam_empty`, `Metric.semimetricEDiam_mono`, `Metric.le_semimetricEDiam`, `Metric.semimetricEDiam_le_of_forall`, `Metric.semimetricEDiam_le_ofReal_iff`: extended-real semimetric diameter and characterization of finite real upper bounds.
- `Metric.IsSemimetricBallPacking`, `Metric.isSemimetricBallPacking_def`, `Metric.isSemimetricBallPacking_iff`, `Metric.isSemimetricBallPacking_empty`, `Metric.IsSemimetricBallPacking.subset`, `Metric.IsSemimetricBallPacking.mono_set`, `Metric.IsSemimetricBallPacking.anti_radius`: interior disjoint semimetric ball packings.
- `Metric.semimetricPackingNumber`, `Metric.semimetricPackingNumber_def`, `Metric.semimetricPackingNumber_empty`, `Metric.IsSemimetricBallPacking.card_le_semimetricPackingNumber`, `Metric.semimetricPackingNumber_mono_set`, `Metric.semimetricPackingNumber_anti_radius`, `Metric.semimetricPackingNumber_le_of_forall_card_le`, `Metric.semimetricPackingNumber_ne_top_of_forall_card_le`: packing number in $\mathbb{N}_\infty$.
- `Metric.nearOptSet`, `Metric.nearOptSet_def`, `Metric.mem_nearOptSet`, `Metric.nearOptSet_mono`, `Metric.self_mem_nearOptSet`, `Metric.HasNearOptDimensionBound`, `Metric.hasNearOptDimensionBound_def`, `Metric.hasNearOptDimensionBound_iff`, `Metric.HasNearOptDimensionBound.ne_top`, `Metric.HasNearOptDimensionBound.toNat_le`, `Metric.HasNearOptDimensionBound.mono_const`, `Metric.HasNearOptDimensionBound.mono_dim`, `Metric.nearOptDim`, `Metric.nearOptDim_def`, `Metric.nearOptDim_le_of_hasNearOptDimensionBound`, `Metric.exists_hasNearOptDimensionBound_of_nearOptDim_lt`: near-optimal sets, power-law packing bounds, and near-optimality dimension.
- `Metric.exists_nearOptDim_zero_attained_Icc`, `Metric.nonOptLogPayoff`, `Metric.nonOptLogPayoff_def`, `Metric.nonOptLogPayoff_mem_Icc`, `Metric.abs_nonOptLogPayoff_sub_le`, `Metric.nearOptDim_nonOptLogPayoff_eq_zero`, `Metric.not_exists_hasNearOptDimensionBound_zero_nonOptLogPayoff`: attained and non-attained dimension-zero $1$-Lipschitz payoff witnesses on $[0, 1]$.

**Literature-linked results**

- *theorem, exact match* — Monotonicity and anti-monotonicity in radius of semimetric ball packings, packing numbers, and near-optimal level sets. (5 declarations; Bubeck, Munos, Stoltz & Szepesvári 2011)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Bubeck, Munos, Stoltz & Szepesvári 2011](https://doi.org/10.5555/1953048.2021053), *X-Armed Bandits*; [Kleinberg, Slivkins & Upfal 2008](https://doi.org/10.1145/1374376.1374475), *Multi-armed bandits in metric spaces*


### Separated Sets, Uniformly Separated Sets, and Maximal Nets

`PaperLib.Topology.MetricSpace.SeparatedSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SeparatedSet.lean) · 34 public theorems · 2 definitions · 436 lines

This module develops the theory of non-strict `s`-separated sets (`Metric.IsSeparatedBy`) and uniformly separated sets (`Metric.IsUniformlySeparated`) in pseudometric spaces, bridges them to Mathlib's strict separation (`Metric.IsSeparated`) and infimum separation (`Set.infsep`, `Set.einfsep`), proves Zorn's maximal `s`-separated extension theorem yielding relatively dense open-ball `s`-nets and monotone dense exhaustions of ascending covers, and provides nontrivial positive and negative witnesses on `ℝ`.

**Main declarations**

- `Metric.IsSeparatedBy`, `Metric.isSeparatedBy_def`, `Metric.isSeparatedBy_iff`: non-strict `s`-separation predicate `Γ.Pairwise fun x y ↦ s ≤ dist x y` on a pseudometric space.
- `Metric.IsUniformlySeparated`, `Metric.isUniformlySeparated_def`, `Metric.isUniformlySeparated_iff`: existence of a positive separation threshold `0 < s`.
- `Metric.IsSeparatedBy.disjoint_ball`, `Metric.IsSeparatedBy.eq_of_mem_ball`: disjointness of open balls of radius `r` with `2 * r ≤ s` around distinct points of an `s`-separated set.
- `Metric.IsSeparated.isSeparatedBy`, `Metric.IsSeparatedBy.isSeparated_of_lt`, `Metric.isUniformlySeparated_iff_exists_isSeparated`: bridges with Mathlib's strict `Metric.IsSeparated`.
- `Metric.isSeparatedBy_iff_le_sInf_dist`, `Metric.isUniformlySeparated_iff_sInf_dist_pos`, `Metric.isSeparatedBy_iff_le_infsep`, `Metric.isUniformlySeparated_iff_infsep_pos`, `Metric.isUniformlySeparated_iff_einfsep_pos`: exact infimum characterizations.
- `Metric.exists_superset_maximal_isSeparatedBy`, `Metric.exists_maximal_isSeparatedBy`: Zorn maximal `s`-separated extension and existence of relatively dense `s`-nets.
- `Metric.exists_monotone_isSeparatedBy_exhaustion`: nested `δ k`-separated net exhaustion of a monotone cover `C : ℕ → Set X` whose union is dense in `⋃ k, C k`.
- `Metric.isSeparatedBy_one_range_intCast`, `Metric.isUniformlySeparated_range_intCast`, `Metric.not_isUniformlySeparated_Ioo`, `Metric.not_isUniformlySeparated_Ioo_zero_one`: nontrivial positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Half-radius ball disjointness, infimum-separation characterizations, and Zorn existence of maximal s-separated nets. (6 declarations; Burago, Burago & Ivanov 2001)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Sequence Product Distance and Premetric Product Topology

`PaperLib.Topology.MetricSpace.SequenceDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SequenceDistance.lean) · 26 public theorems · 3 definitions · 449 lines

Given a real-valued binary function $d : X \to X \to \mathbb{R}$, this module constructs the dyadic first-discrepancy distance on sequences $x, y : \mathbb{N} \to X$, `Metric.sequenceMinDist d x y`, defined to be $2^{-t}$ at the least coordinate $t \in \mathbb{N}$ with $d(x_t, y_t) > 0$, and $0$ if $d(x_t, y_t) \le 0$ for all $t \in \mathbb{N}$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Metric.sequenceMinDist`: dyadic first-discrepancy distance on $\mathbb{N} \to X$, with definitional and pointwise unfolding lemmas (`Metric.sequenceMinDist_def`, `Metric.sequenceMinDist_apply`), level-set characterizations (`Metric.sequenceMinDist_eq_zero_iff`, `Metric.sequenceMinDist_pos_iff`), and dyadic ball bounds (`Metric.sequenceMinDist_le_one`, `Metric.sequenceMinDist_lt_inv_two_pow_iff`).

**Main results**

- `Metric.isPremetric_sequenceMinDist`, `Metric.sequenceMinDist_symm`, `Metric.sequenceMinDist_ultrametric`, `Metric.sequenceMinDist_triangle_of_zero_trans`, `Metric.isQuasiPseudometric_sequenceMinDist`, `Metric.isPseudometric_sequenceMinDist`, `Metric.isMetricDist_sequenceMinDist`: inheritance of premetric, symmetry, ultrametric, quasi-pseudometric, pseudometric, and metric properties.
- `Metric.weakMetricTopology_sequenceMinDist_le_pi`, `Metric.pi_le_weakMetricTopology_sequenceMinDist`, `Metric.weakMetricTopology_sequenceMinDist_eq_pi`: for any $\{0, 1\}$-valued function $d$ vanishing on the diagonal (without symmetry or the triangle inequality), the forward open-ball topology `Metric.weakMetricTopology (Metric.sequenceMinDist d)` coincides with the countable product topology `Pi.topologicalSpace` of `Metric.weakMetricTopology d`.
- `Metric.isMetricDist_sequenceMinDist_bool`, `Metric.weakMetricTopology_sequenceMinDist_bool_eq_pi`, `Metric.exists_zero_one_not_triangle_sequenceMinDist_fin3`: non-vacuity and sharpness witnesses on `Bool` and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Ultrametric inequality and equality of the induced topology with the product topology on N -> X. (5 declarations; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*


### Infimal Set Distance Extensions and Finite-Horizon Tube Distance

`PaperLib.Topology.MetricSpace.SetDist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SetDist.lean) · 48 public theorems · 1 definitions · 553 lines

This module extends the pseudometric theory of the canonical infimal set distance `Metric.setInfDist A B = (⨅ x ∈ A, ⨅ y ∈ B, edist x y).toReal` (`PaperLib.MeasureTheory.Geometric.SelfSimilarCovering`) between subsets of a pseudometric space `X` and develops the associated finite-horizon discrete-time tube distance `Metric.tubeDist T Y₁ Y₂ = ∑ t ∈ Finset.range (T + 1), setInfDist (Y₁ t) (Y₂ t)` between set-valued trajectories `Y₁ Y₂ : ℕ → Set X`.

**Main declarations**

- `Metric.setInfDist_eq_sInf_dist`, `Metric.setInfDist_eq_zero_of_not_disjoint`, `Metric.setInfDist_self_of_nonempty`: real `sInf` bridge, intersection vanishing, and nonempty self-distance identities for `Metric.setInfDist` (extending `Metric.setInfDist_self` from `PaperLib.Topology.FixedPoint.BestProximity`).
- `Metric.setInfDist_le_infDist_of_mem`, `Metric.le_setInfDist_iff_infDist`, `Metric.setInfDist_eq_sInf_infDist`, `Metric.setInfDist_closure_left`, `Metric.setInfDist_closure_right`, `Metric.setInfDist_closure`, `Metric.setInfDist_singleton_singleton`, `Metric.setInfDist_mono_left`, `Metric.setInfDist_mono_right`, `Metric.setInfDist_mono`, `Metric.setInfDist_le_hausdorffDist`, `Metric.setInfDist_isometry_image`: iterated-infimum bridge to `Metric.infDist`, closure invariance, singleton reduction, inclusion antitonicity, Hausdorff comparison, and isometry invariance.
- `Metric.sub_le_setInfDist_of_forall_dist_le`, `Metric.max_zero_sub_le_setInfDist_of_forall_dist_le`, `Metric.dist_sub_sSup_le_setInfDist`, `Metric.sub_sSup_le_setInfDist`, `Metric.sub_sSup_le_setInfDist_of_isBounded`, `Metric.sub_le_setInfDist_closedBall`, `Metric.max_zero_sub_le_setInfDist_closedBall`: four-point triangle-inequality center--radius lower bounds on `Metric.setInfDist`.
- `Metric.setInfDist_pos_of_isCompact_isClosed_disjoint`, `Metric.setInfDist_pos_of_isClosed_isCompact_disjoint`, `Metric.setInfDist_eq_zero_iff_not_disjoint_of_isCompact_isClosed`: strict separation and vanishing equivalence for disjoint compact and closed subsets.
- `Metric.tubeDist`, `Metric.tubeDist_def`, `Metric.tubeDist_zero`, `Metric.tubeDist_succ`, `Metric.tubeDist_nonneg`, `Metric.tubeDist_comm`, `Metric.tubeDist_self`, `Metric.tubeDist_self_of_nonempty`, `Metric.setInfDist_le_tubeDist`, `Metric.tubeDist_mono_horizon`, `Metric.tubeDist_pos_of_exists_le`, `Metric.tubeDist_pos_iff`, `Metric.tubeDist_ge_sum_of_forall_le`, `Metric.sum_max_zero_sub_le_tubeDist`, `Metric.sum_max_zero_sub_sSup_le_tubeDist`, `Metric.tubeDist_isometry_image`: finite-horizon discrete-time tube distance, positivity criteria, summed center--radius lower bounds, and isometry invariance.
- `Metric.setInfDist_closedBall_zero_one_four_one`, `Metric.setInfDist_closedBall_zero_one_four_one_pos`, `Metric.setInfDist_closedBall_zero_two_three_two`, `Metric.setInfDist_closedBall_zero_two_three_two_lt_sub_abs`, `Metric.setInfDist_empty_singleton_witness`, `Metric.setInfDist_closedBall_planar_zero_one_three_four_one`, `Metric.tubeDist_planar_closedBall_eq`, `Metric.tubeDist_planar_closedBall_pos`: concrete separation, overlapping-ball counterexample, empty-set boundary sharpness, and planar Euclidean witnesses on `ℝ` and `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Closure invariance, comparison with Hausdorff distance, isometric invariance, and strict positivity of gap distance between disjoint compact and closed sets. (6 declarations; Burago, Burago & Ivanov 2001)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*


### One-Point Shortcut Metric Spaces

`PaperLib.Topology.MetricSpace.ShortcutMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/ShortcutMetric.lean) · 65 public theorems · 10 definitions · 1,108 lines

Given a pseudometric space $(X, d)$ and a subset $\Omega \subseteq X$, the *one-point shortcut extension* $\Omega^* = \Omega \sqcup \{\partial\}$ (`Metric.ShortcutSpace Ω`) adjoins a single boundary point $\partial$ (`Metric.ShortcutSpace.boundary`) representing the complement $X \setminus \Omega$, equipped with the *shortcut distance* `Metric.shortcutDist`: $$ \delta(x, y) := \min\bigl(d(x, y),\; \mathrm{infDist}(x, \Omega^c) + \mathrm{infDist}(y, \Omega^c)\bigr), \qquad \delta(x, \partial) = \delta(\partial, x) := \mathrm{infDist}(x, \Omega^c), \qquad \delta(\partial, \partial) := 0. $$ For arbitrary $\Omega \subseteq X$, `Metric.shortcutDist` defines a `PseudoMetricSpace` structure on `Metric.ShortcutSpace Ω`, and whenever $X$ is a metric space, $\Omega$ is open, and $\Omega^c$ is nonempty, $(\Omega^*, \delta)$ is a genuine `MetricSpace` whose canonical inclusion `ofMem : Ω → ShortcutSpace Ω` is $1$-Lipschitz, locally isometric on every ball $B(x_0, \mathrm{infDist}(x_0, \Omega^c)/3)$, and an open topological and Borel-measurable embedding onto $\{\partial\}^c$. Moreover, `ShortcutSpace Ω` inherits separability and Cauchy completeness from $X$ (hence `PolishSpace` and `StandardBorelSpace` for open proper subsets of separable complete metric spaces).

**Main definitions**

- `Metric.ShortcutSpace`: one-point shortcut carrier $\Omega^* = \Omega \sqcup \{\partial\}$, with inclusion `Metric.ShortcutSpace.ofMem`, boundary point `Metric.ShortcutSpace.boundary`, eliminators `Metric.ShortcutSpace.cases` and `Metric.ShortcutSpace.elim`, and ambient extraction `Metric.ShortcutSpace.valOr`.
- `Metric.shortcutDist`, `Metric.ShortcutSpace.instPseudoMetricSpace`: unconditional shortcut pseudometric on `Metric.ShortcutSpace Ω`.
- `Metric.ShortcutSpace.metricSpace`, `Metric.ShortcutSpace.instMetricSpace`: `MetricSpace` structure when $X$ is a metric space, $\Omega$ is open, and $\Omega^c$ is nonempty.
- `Metric.ShortcutSpace.instMeasurableSpace`, `Metric.ShortcutSpace.instBorelSpace`: canonical Borel measurable space structure on `Metric.ShortcutSpace Ω`.
- `Metric.ShortcutSpace.puncturedEquiv`, `Metric.ShortcutSpace.puncturedEuclideanEquiv`: isometric identifications $(X \setminus \{x_0\})^* \simeq_{\mathrm{i}} X$ and $(\mathbb{R}^n \setminus \{0\})^* \simeq_{\mathrm{i}} \mathbb{R}^n$.

**Main results**

- `Metric.ShortcutSpace.lipschitzWith_ofMem`, `Metric.ShortcutSpace.dist_ofMem_eq_of_mem_ball`, `Metric.ShortcutSpace.isOpenEmbedding_ofMem`: $1$-Lipschitzness, local isometry on balls of radius $\frac{1}{3}\mathrm{infDist}(x_0, \Omega^c)$, and open topological embedding of $\Omega \hookrightarrow \Omega^*$.
- `Metric.ShortcutSpace.instSeparableSpace`, `Metric.ShortcutSpace.instCompleteSpace`, `Metric.ShortcutSpace.denseRange_ofMem`: separability, completeness, and density of $\Omega$ in $\Omega^*$ for proper nonempty subsets of preconnected spaces.
- `Metric.ShortcutSpace.polishSpace`, `Metric.ShortcutSpace.standardBorelSpace`, `Metric.ShortcutSpace.measurableEmbedding_ofMem`, `Metric.ShortcutSpace.isClosed_eq_dist_set`, `Metric.ShortcutSpace.measurableSet_eq_dist_set`, `Metric.ShortcutSpace.measurableSet_image_eq_dist_set`: Polish and standard Borel structure and closedness/measurability of the metric-equality locus $E$.
- `Metric.exists_measurable_approx_nearest_compl`: Borel measurable approximate nearest-complement selector with countable range on separable spaces.
- `Metric.infDist_Ioo_compl`, `Metric.infDist_Ioo_neg_one_one_compl`, `Metric.ShortcutSpace.dist_ofMem_zero_boundary_Ioo`, `Metric.ShortcutSpace.dist_ofMem_neg_three_quarters_three_quarters_Ioo`, `Metric.ShortcutSpace.mem_eq_dist_set_Ioo_neg_quarter_quarter`: exact shortcut computations and strict-shortcut vs. metric-equality witnesses on $(-1, 1) \subset \mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Metric-space axioms (symmetry, nonnegativity, triangle inequality) for the one-point shortcut distance. (4 declarations; Burago, Burago & Ivanov 2001)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*


### Spherical Completeness, Ultrametric Principles, and Open-Set Ball Decompositions

`PaperLib.Topology.MetricSpace.SphericalCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SphericalCompleteness.lean) · 25 public theorems · 3 definitions · 1,108 lines

This module develops the foundational analytic and topological structure of ultrametric spaces and non-archimedean normed groups:

1. **Spherical completeness**: `Metric.SphericallyCompleteSpace` requiring every antitone sequence of nonempty closed balls to have nonempty intersection, equivalence with positive-radius closed balls and (in ultrametric spaces) positive-radius open balls, implication of `CompleteSpace`, and automatic satisfaction on `ProperSpace`.
2. **Basic principles of ultrametric analysis**: field characterization `‖(1 + 1 : K)‖ ≤ ‖(1 : K)‖ ↔ IsUltrametricDist K`, Strongest Wins, isosceles Equilibrium, finite and infinite Competition principles, summability via term decay `a n → 0`, series rearrangement and countable-partition grouping, double-series Fubini interchange, norm stationarity, and a `ℚ_[p]` witness of conditional ultrametric convergence without real absolute convergence.
3. **Open-set ball decompositions and ball-radius multiplicity**: general pairwise-disjoint open- and closed-ball decompositions of open sets in arbitrary ultrametric spaces, countable ball decompositions in separable ultrametric spaces, finite clopen ball decompositions in compact ultrametric spaces, an uncountable discrete ultrametric counterexample refuting countability without separability (`IsUltrametricDist.not_forall_countable_ball_union`), infinite radius sets under distance gaps (including `ℚ_[p]`), and radius uniqueness under dense norm sets.

**Main declarations**

- `Metric.SphericallyCompleteSpace`, `Metric.sphericallyCompleteSpace_iff_pos_closedBall`, `IsUltrametricDist.sphericallyCompleteSpace_iff_openBall`, `Metric.SphericallyCompleteSpace.completeSpace`, `Metric.sphericallyCompleteSpace_of_properSpace`.
- `IsUltrametricDist.norm_one_add_one_le_one_iff`, `IsUltrametricDist.norm_add_eq_left_of_gt`, `IsUltrametricDist.norm_eq_of_add_three_eq_zero_of_lt`, `IsUltrametricDist.exists_pair_norm_eq_sup_of_sum_eq_zero`, `IsUltrametricDist.summable_nat_iff_tendsto_zero`, `IsUltrametricDist.exists_pair_norm_eq_iSup_of_hasSum_zero`, `IsUltrametricDist.hasSum_comp_equiv`, `IsUltrametricDist.hasSum_partition`, `IsUltrametricDist.summable_prod_and_tsum_comm`.
- `IsUltrametricDist.exists_disjoint_openBall_decomposition`, `IsUltrametricDist.exists_disjoint_closedBall_decomposition`, `IsUltrametricDist.exists_countable_disjoint_openBall_decomposition`, `IsUltrametricDist.exists_countable_disjoint_closedBall_decomposition`, `IsUltrametricDist.exists_finite_disjoint_closedBall_of_isClopen`, `IsUltrametricDist.not_forall_countable_ball_union`, `IsUltrametricDist.infinite_closedBall_radii_of_gap`, `IsUltrametricDist.infinite_closedBall_radii_padic`, `IsUltrametricDist.unique_closedBall_radius_of_dense_norm`.

**Literature-linked results**

- *theorem, exact match* — Completeness of spherically complete spaces, properness sufficiency, non-archimedean series criterion (sum a_n converges iff a_n -> 0), and disjoint ball decompositions of open sets. (8 declarations; Schikhof 1985)

**Sources**: [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### $t$-Definers and $\star$-Metric Spaces

`PaperLib.Topology.MetricSpace.StarMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/StarMetric.lean) · 49 public theorems · 11 definitions · 676 lines

This module formalizes $t$-definers on $\mathbb{R}_{\ge 0}$, $\star$-metric spaces $(X, d^\star)$, open $\star$-balls, the induced topology $\mathscr{T}_{d^\star}$, canonical examples (including the Łukasiewicz $t$-definer, the maximum $t$-definer, and the non-metric square-root $t$-definer $a \star b = (\sqrt{a} + \sqrt{b})^2$), and the metrizability theorem showing that $(X, \mathscr{T}_{d^\star})$ is metrizable for every $\star$-metric space.

**Main declarations**

- `StarMetric.IsTDefiner`: predicate asserting that $\star : \mathbb{R}_{\ge 0} \times \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ is commutative, associative, monotone, has $0$ as a neutral element, and is continuous in its first argument.
- `StarMetric.IsTDefiner.exists_mul_lt`: continuity of $\star$ at $(0, 0)$ in neighborhood form.
- `StarMetric.lukasiewiczTDefiner`, `StarMetric.maxTDefiner`, `StarMetric.sqrtSqTDefiner`: standard examples of $t$-definers.
- `StarMetric.IsStarMetric`: predicate asserting that $d^\star : X \times X \to \mathbb{R}_{\ge 0}$ separates points, is symmetric, and satisfies the $\star$-triangle inequality $d^\star(x, y) \le d^\star(x, z) \star d^\star(z, y)$.
- `StarMetric.sqrtSqDist`: the non-metric $\star$-metric $d^\star(a, b) = (\sqrt{a} - \sqrt{b})^2$ on $\mathbb{R}_{\ge 0}$.
- `StarMetric.ball`: open $\star$-balls $B_{d^\star}(x, r) = \{y \in X : d^\star(x, y) < r\}$.
- `StarMetric.inducedTopology`: the topology $\mathscr{T}_{d^\star}$ generated by open $\star$-balls.
- `StarMetric.coverUniformity`: the cover uniformity generated by the countable family of covers $\mathscr{B}_{1/(n+1)} = \{B_{d^\star}(x, 1/(n+1)) : x \in X\}$.
- `StarMetric.IsStarMetric.metrizableSpace`: every $\star$-metric space is metrizable in its induced topology.

**Literature-linked results**

- *theorem, exact match* — t-definer verification for canonical examples and fundamental iterative smallness and symmetry lemmas for *-metrics. (6 declarations; He, Xie & Yan 2022)

**Sources**: Engelking 1989, *General Topology*; [He, Xie & Yan 2022](https://doi.org/10.2298/fil2218173h), *On *-metric spaces*


### Super-Metric Spaces, Sequential Convergence, and Picard Operators

`PaperLib.Topology.MetricSpace.SuperMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SuperMetric.lean) · 32 public theorems · 9 definitions · 745 lines

This module develops the foundational theory of Karapınar–Khojasteh super-metric spaces $(X, d, s)$ with scaling constant $s \ge 1$, uniform super-metrics, sequential convergence, Cauchy sequences, completeness, Picard operators, metric and power-rescaled metric bridges, and the canonical Karapınar–Khojasteh non-metric super-metric space on $[0, 1]$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.SuperMetric.IsSuperMetric`, `PaperLib.SuperMetric.IsUniformSuperMetric`, `PaperLib.SuperMetric.SuperMetricSpace`: super-metrics with scaling constant $s \ge 1$, uniform super-metrics (allowing a moving target sequence), and bundled super-metric spaces.
- `PaperLib.SuperMetric.ConvergesTo`, `PaperLib.SuperMetric.IsCauchySeq`, `PaperLib.SuperMetric.IsComplete`, `PaperLib.SuperMetric.IsPicardOperator`: sequential convergence, tail-supremum Cauchy sequences, completeness, and Picard operators with respect to a distance function $d$.
- `PaperLib.SuperMetric.rpowDist`: power-rescaled metric distance $d_p(x, y) = \mathrm{dist}(x, y)^p$.
- `PaperLib.SuperMetric.karapinarKhojastehDist`: Karapınar–Khojasteh's non-metric super-metric distance on $[0, 1]$ ($s = 4$).

**Main results**

- `PaperLib.SuperMetric.IsSuperMetric.mono_const`, `PaperLib.SuperMetric.IsSuperMetric.tendsto_right_of_tendsto_zero`, `PaperLib.SuperMetric.IsUniformSuperMetric.tendsto_zero_of_tendsto_zero`: monotonicity in $s$ and asymptotic limit transfer.
- `PaperLib.SuperMetric.ConvergesTo.shift`, `PaperLib.SuperMetric.IsSuperMetric.convergesTo_const`, `PaperLib.SuperMetric.IsSuperMetric.convergesTo_unique`, `PaperLib.SuperMetric.IsSuperMetric.isCauchySeq_iff_forall_lt`, `PaperLib.SuperMetric.IsSuperMetric.isCauchySeq_of_triangle_bound`: shift invariance, uniqueness of sequential limits, and Cauchy criteria.
- `PaperLib.SuperMetric.isUniformSuperMetric_dist`, `PaperLib.SuperMetric.convergesTo_dist_iff`, `PaperLib.SuperMetric.isCauchySeq_dist_iff`, `PaperLib.SuperMetric.isComplete_dist_iff`, `PaperLib.SuperMetric.isUniformSuperMetric_rpowDist`, `PaperLib.SuperMetric.isComplete_rpowDist`: bridges from metric spaces ($s = 1$) and power-rescaled metrics ($p \ge 1$, $s = 2^{p - 1}$).
- `PaperLib.SuperMetric.isSuperMetric_karapinarKhojastehDist`, `PaperLib.SuperMetric.not_triangle_karapinarKhojastehDist`: proof that Karapınar–Khojasteh's distance on $[0, 1]$ is a super-metric with $s = 4$ violating the triangle inequality.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of sequential limits, Cauchy sequence characterizations, and embedding of standard metric spaces as uniform super-metrics. (5 declarations; Karapınar & Khojasteh 2022)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Karapınar & Khojasteh 2022](https://doi.org/10.2298/fil2210545k), *Super metric spaces*


### Suprametric Spaces, Berzig Transformations, Induced Metrics, and Completeness

`PaperLib.Topology.MetricSpace.Suprametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/Suprametric.lean) · 51 public theorems · 11 definitions · 808 lines

This module develops the foundational theory of Berzig suprametric spaces $(X, d)$ with relaxed multiplicative triangle constant $\rho \ge 0$, where distances satisfy $d(x, y) \le d(x, z) + d(z, y) + \rho \, d(x, z) \, d(z, y)$:

1. **Suprametric axioms and metric comparison**: `Suprametric.IsSuprametric`, monotonicity in $\rho$, equivalence at $\rho = 0$ with ordinary metric distance axioms, and Berzig's polynomial and exponential transformations `Suprametric.mulAddDist` and `Suprametric.expSubOneDist`.
2. **Sequential convergence, Cauchy sequences, and completeness**: `Suprametric.ConvergesTo`, `Suprametric.IsCauchySeq`, `Suprametric.IsComplete`, uniqueness of limits, Cauchyness of convergent sequences, and completeness preservation under Berzig's transformations.
3. **Canonical induced metric and contraction principle**: `Suprametric.inducedMetricDist`, `Suprametric.InducedMetric` carrying a canonical `MetricSpace` (and `CompleteSpace`) instance, uniform sequential equivalence with $d$, and Berzig's Banach contraction principle `Suprametric.IsSuprametric.existsUnique_fixedPoint_of_contraction`.

**Main declarations**

- `Suprametric.IsSuprametric`, `Suprametric.isSuprametric_def`, `Suprametric.isSuprametric_iff`, `Suprametric.isSuprametric_dist`, `Suprametric.isSuprametric_zero_iff`.
- `Suprametric.mulAddDist`, `Suprametric.isSuprametric_mulAddDist`, `Suprametric.isSuprametric_mulAddDist_of_one_le`, `Suprametric.expSubOneDist`, `Suprametric.isSuprametric_expSubOneDist`.
- `Suprametric.ConvergesTo`, `Suprametric.IsCauchySeq`, `Suprametric.IsComplete`, `Suprametric.IsSuprametric.convergesTo_unique`, `Suprametric.IsSuprametric.isCauchySeq_of_convergesTo`.
- `Suprametric.inducedMetricDist`, `Suprametric.InducedMetric`, `Suprametric.toInducedMetric`, `Suprametric.ofInducedMetric`, `Suprametric.IsSuprametric.isComplete_inducedMetricDist_iff`, `Suprametric.IsSuprametric.existsUnique_fixedPoint_of_contraction`.

**Literature-linked results**

- *theorem, exact match* — Specialization to standard metrics at rho = 0, Berzig product/exponential constructions, uniqueness of limits, and Cauchyness of convergent sequences. (5 declarations; Berzig 2022)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Berzig 2022](https://doi.org/10.1007/s00009-022-02148-6), *First Results in Suprametric Spaces with Applications*


### Suprametric Spaces, Generalized Distance Hierarchy, and Separating Witnesses

`PaperLib.Topology.MetricSpace.SuprametricSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SuprametricSpace/Basic.lean) · 130 public theorems · 9 definitions · 1,009 lines

Building on `PaperLib.Topology.BMetricSpace.Basic`, this module develops the Berzig–Berinde–Păcurar suprametric and $b$-suprametric hierarchy of generalized distance spaces $(X, d)$, its embeddings and boundary equivalences, the weighted AM-GM reduction of interpolative metrics to $b$-metrics, and canonical complete exponential separating witnesses on $\mathbb{R}$:

1. **Generalized distance hierarchy**: `PaperLib.BMetric.IsSemiMetric`, `PaperLib.BMetric.IsStrongBMetric`, `PaperLib.BMetric.IsBSuprametric`, `PaperLib.BMetric.IsSuprametric`, `PaperLib.BMetric.IsStrongBSuprametric`, `PaperLib.BMetric.IsInterpolativeMetric`, and `PaperLib.BMetric.IsNonnegInterpolativeMetric`.
2. **Embeddings, monotonicity, and boundary equivalences**: parameter monotonicity, boundary identifications at $c = 0$, $s = 1$, and $\alpha = 0$, and inclusions of metric spaces into every class in the hierarchy.
3. **Interpolative metrics are $b$-metrics**: weighted AM-GM reduction `PaperLib.BMetric.IsNonnegInterpolativeMetric.isBMetric` and `PaperLib.BMetric.IsInterpolativeMetric.isBMetric` with constant $\max(1 + c\alpha, 1 + c(1 - \alpha))$, together with the squared Euclidean witness `PaperLib.BMetric.isInterpolativeMetric_sqDist` for upstream `_root_.BMetric.sqDist`.
4. **Canonical suprametric and $b$-suprametric separating witnesses**: `PaperLib.BMetric.expSuprametric` ($d(x, y) = e^{|x - y|} - 1$, a complete $1$-suprametric failing `_root_.BMetric.IsBMetric s` for every $s \in \mathbb{R}$) and `PaperLib.BMetric.sqExpBSuprametric` ($d(x, y) = (e^{|x - y|} - 1)^2$, a complete $(4, 2)$-$b$-suprametric failing both `_root_.BMetric.IsBMetric s` for all $s$ and `PaperLib.BMetric.IsSuprametric c` for all $c$).

**Main definitions**

- `PaperLib.BMetric.IsSemiMetric`, `PaperLib.BMetric.IsStrongBMetric`, `PaperLib.BMetric.IsBSuprametric`, `PaperLib.BMetric.IsSuprametric`, `PaperLib.BMetric.IsStrongBSuprametric`, `PaperLib.BMetric.IsInterpolativeMetric`, `PaperLib.BMetric.IsNonnegInterpolativeMetric`.
- `PaperLib.BMetric.expSuprametric`, `PaperLib.BMetric.sqExpBSuprametric`.

**Main results**

- `PaperLib.BMetric.isBMetric_iff_isSemiMetric`, `PaperLib.BMetric.isBSuprametric_zero_iff`, `PaperLib.BMetric.isStrongBSuprametric_zero_iff`, `PaperLib.BMetric.isBSuprametric_one_iff`, `PaperLib.BMetric.isStrongBSuprametric_one_iff`, `PaperLib.BMetric.isStrongBMetric_one_iff`, `PaperLib.BMetric.isSuprametric_zero_iff`, `PaperLib.BMetric.isNonnegInterpolativeMetric_zero_iff`.
- `PaperLib.BMetric.IsNonnegInterpolativeMetric.isBMetric`, `PaperLib.BMetric.IsInterpolativeMetric.isBMetric`, `PaperLib.BMetric.IsInterpolativeMetric.exists_isBMetric`, `PaperLib.BMetric.isInterpolativeMetric_sqDist`.
- `PaperLib.BMetric.isSuprametric_one_expSuprametric`, `PaperLib.BMetric.not_isBMetric_expSuprametric`, `PaperLib.BMetric.isComplete_expSuprametric`.
- `PaperLib.BMetric.isBSuprametric_four_two_sqExpBSuprametric`, `PaperLib.BMetric.not_isBMetric_sqExpBSuprametric`, `PaperLib.BMetric.not_isSuprametric_sqExpBSuprametric`, `PaperLib.BMetric.isComplete_sqExpBSuprametric`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Deza & Deza 2014](https://doi.org/10.1007/978-3-662-44342-2), *Encyclopedia of Distances*; [Berzig 2022](https://doi.org/10.1007/s00009-022-02148-6), *First Results in Suprametric Spaces with Applications*; [Berzig 2024](https://doi.org/10.1007/s41478-024-00732-5), *Nonlinear contraction in b-suprametric spaces*; [Czerwik 1998](https://openalex.org/W2913670109), *Nonlinear set-valued contraction mappings in b-metric spaces*; [Karapınar, Agarwal & Aydi 2018](https://doi.org/10.3390/math6110256), *Interpolative Reich-Rus-Ćirić Type Contractions on Partial Metric Spaces*


### Contractions and Matkowski Fixed-Point Theorems on $b$-Suprametric Spaces

`PaperLib.Topology.MetricSpace.SuprametricSpace.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SuprametricSpace/Contraction.lean) · 62 public theorems · 8 definitions · 1,190 lines

Building on `PaperLib.Topology.MetricSpace.SuprametricSpace.Topology` and `PaperLib.Topology.FixedPoint.ComparisonFunction`, this module develops Picard orbits, bounded-orbit predicates, Berzig's Matkowski fixed-point theorem, and Ćirić–Matkowski generalized contractions on complete $b$-suprametric spaces:

1. **Picard orbits and boundedness**: `PaperLib.BMetric.picardOrbit`, `PaperLib.BMetric.HasBoundedOrbit`, `PaperLib.BMetric.HasBoundedOrbits`, shift stability along iterates, and automatic orbit boundedness for Cauchy Picard sequences in $b$-suprametric spaces.
2. **Berzig's Matkowski fixed-point theorem**: `PaperLib.BMetric.IsBSuprametricMatkowskiContraction`, automatic sequential and $\tau_d$-topological continuity, Picard orbit Cauchyness via the short-step chain inequality without assuming bounded orbits, unique fixed-point existence `PaperLib.BMetric.IsBSuprametricMatkowskiContraction.existsUnique_fixedPt` on nonempty complete $b$-suprametric spaces, and specializations to suprametric and $b$-metric spaces.
3. **Ćirić–Matkowski generalized contractions**: `PaperLib.BMetric.ciricMax`, `PaperLib.BMetric.IsCiricMatkowskiContraction`, step decay, shift-distance convergence, Picard orbit Cauchyness under bounded orbits, unique fixed-point existence under either $\tau_d$-continuity of $T$ or sequential separate continuity of $d$, and specializations to strong $b$-suprametric, suprametric, $b$-metric, and interpolative metric spaces.
4. **Non-vacuity and separating witnesses**: contraction witnesses on the complete exponential suprametric space $(\mathbb{R}, \mathrm{expSuprametric})$ (which is not a $b$-metric space for any constant $s$).

**Main definitions**

- `PaperLib.BMetric.picardOrbit`, `PaperLib.BMetric.HasBoundedOrbit`, `PaperLib.BMetric.HasBoundedOrbits`: Picard orbits and bounded-orbit predicates.
- `PaperLib.BMetric.IsBSuprametricMatkowskiContraction`, `PaperLib.BMetric.IsBSuprametricMatkowskiContraction.fixedPoint`: Matkowski contractions on $b$-suprametric spaces and their canonical fixed points.
- `PaperLib.BMetric.ciricMax`, `PaperLib.BMetric.IsCiricMatkowskiContraction`, `PaperLib.BMetric.IsCiricMatkowskiContraction.fixedPoint`: the Ćirić three-term maximum, Ćirić–Matkowski generalized contractions, and their canonical fixed points.

**Main results**

- `PaperLib.BMetric.IsBSuprametric.hasBoundedOrbit_of_isCauchySeq_iterate`: Cauchy Picard sequences in $b$-suprametric spaces automatically have bounded orbits.
- `PaperLib.BMetric.IsBSuprametricMatkowskiContraction.continuous_inducedTopology`, `PaperLib.BMetric.IsBSuprametricMatkowskiContraction.isCauchySeq_iterate`, `PaperLib.BMetric.IsBSuprametricMatkowskiContraction.existsUnique_fixedPt`, `PaperLib.BMetric.IsBSuprametricMatkowskiContraction.tendsto_iterate`: Berzig's Matkowski fixed-point theorem and Picard convergence on complete $b$-suprametric spaces.
- `PaperLib.BMetric.IsCiricMatkowskiContraction.isCauchySeq_iterate`, `PaperLib.BMetric.IsCiricMatkowskiContraction.existsUnique_fixedPt`, `PaperLib.BMetric.IsCiricMatkowskiContraction.tendsto_iterate`: Ćirić–Matkowski fixed-point theorem and Picard convergence under bounded orbits and continuity hypotheses.
- `PaperLib.BMetric.isBSuprametricMatkowskiContraction_expSuprametric_half`, `PaperLib.BMetric.exists_complete_suprametric_not_isBMetric_contraction`: separating contraction witnesses on $(\mathbb{R}, \mathrm{expSuprametric})$.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Berzig 2024](https://doi.org/10.1007/s41478-024-00732-5), *Nonlinear contraction in b-suprametric spaces*; [Matkowski 1975](https://openalex.org/W1551198685), *Integrable solutions of functional equations*; [Ćirić 1974](https://doi.org/10.1090/s0002-9939-1974-0356011-2), *A generalization of Banach’s contraction principle*; [Berzig 2022](https://doi.org/10.1007/s00009-022-02148-6), *First Results in Suprametric Spaces with Applications*


### Sequential Continuity, Short-Step Chains, and Induced Topology on $b$-Suprametric Spaces

`PaperLib.Topology.MetricSpace.SuprametricSpace.Topology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/SuprametricSpace/Topology.lean) · 37 public theorems · 2 definitions · 874 lines

Building on `PaperLib.Topology.MetricSpace.SuprametricSpace.Basic` and `PaperLib.Topology.BMetricSpace.InducedTopology`, this module develops sequential continuity of generalized distances, sequential limits and the ball-generated topology $\tau_d$ (`BMetric.inducedTopology`) on $b$-suprametric spaces, and automatic sequential joint continuity across strong $b$-suprametrics and interpolative metrics:

1. **Sequential separate and joint continuity**: Cobzaș–Czerwik sequential separate continuity (`PaperLib.BMetric.IsSeqSeparatelyContinuous`) and sequential joint continuity (`PaperLib.BMetric.IsSeqJointlyContinuous`) of distance functions, symmetric left-variable convergence, and reduction of separate continuity to joint continuity via constant sequences.
2. **Sequential limits, short-step chains, and induced topology on $b$-suprametrics**: shift invariance of convergence, semimetric convergence helpers, uniqueness of sequential limits, Cauchyness of convergent sequences, boundedness of Cauchy ranges, the short-step iterated chain bound `PaperLib.BMetric.IsBSuprametric.dist_le_sum_pow_succ_mul_of_step_le_one`, open-ball neighborhood membership `PaperLib.BMetric.IsBSuprametric.bBall_mem_nhds_inducedTopology`, and sequential characterizations of $\tau_d$-convergence, $\tau_d$-closed sets, and $\tau_d$-continuous mappings into $X$ and $\mathbb{R}$.
3. **Automatic sequential joint continuity vs. discontinuous $b$-metrics**: automatic sequential joint and separate continuity for strong $b$-suprametrics, suprametrics, strong $b$-metrics, nonnegative interpolative metrics, and interpolative metrics, contrasted against failure of sequential separate continuity for `BMetric.discontBMetric`.

**Main definitions**

- `PaperLib.BMetric.IsSeqSeparatelyContinuous`: Cobzaș–Czerwik sequential separate continuity of a distance function.
- `PaperLib.BMetric.IsSeqJointlyContinuous`: Cobzaș–Czerwik sequential joint continuity of a distance function.

**Main results**

- `PaperLib.BMetric.IsSemiMetric.isSeqSeparatelyContinuous_of_isSeqJointlyContinuous`, `PaperLib.BMetric.convergesTo_add_iff`, `PaperLib.BMetric.IsBSuprametric.convergesTo_unique`, `PaperLib.BMetric.IsBSuprametric.isCauchySeq_of_convergesTo`, `PaperLib.BMetric.IsBSuprametric.isBoundedSet_range_of_isCauchySeq`.
- `PaperLib.BMetric.IsBSuprametric.dist_le_sum_pow_succ_mul_of_step_le_one`, `PaperLib.BMetric.IsBSuprametric.bBall_mem_nhds_inducedTopology`, `PaperLib.BMetric.IsBSuprametric.tendsto_inducedTopology_iff_convergesTo`, `PaperLib.BMetric.IsBSuprametric.isClosed_inducedTopology_iff_seq`, `PaperLib.BMetric.IsBSuprametric.continuous_inducedTopology_iff_seq`, `PaperLib.BMetric.IsBSuprametric.continuous_real_inducedTopology_iff_seq`, `PaperLib.BMetric.IsBSuprametric.isSeqSeparatelyContinuous_iff_continuous_inducedTopology`, `PaperLib.BMetric.IsBSuprametric.isOpen_bBall_of_isSeqSeparatelyContinuous`.
- `PaperLib.BMetric.IsStrongBSuprametric.isSeqJointlyContinuous`, `PaperLib.BMetric.IsSuprametric.isSeqJointlyContinuous`, `PaperLib.BMetric.IsStrongBMetric.isSeqJointlyContinuous`, `PaperLib.BMetric.IsNonnegInterpolativeMetric.isSeqJointlyContinuous`, `PaperLib.BMetric.IsInterpolativeMetric.isSeqJointlyContinuous`, `PaperLib.BMetric.not_isSeqSeparatelyContinuous_discontBMetric`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; Engelking 1989, *General Topology*; [Czerwik 1998](https://openalex.org/W2913670109), *Nonlinear set-valued contraction mappings in b-metric spaces*; [Berzig 2022](https://doi.org/10.1007/s00009-022-02148-6), *First Results in Suprametric Spaces with Applications*; [Berzig 2024](https://doi.org/10.1007/s41478-024-00732-5), *Nonlinear contraction in b-suprametric spaces*


### Takahashi Convex Metric Spaces and Non-Normable Geodesic Witness

`PaperLib.Topology.MetricSpace.TakahashiConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/TakahashiConvex.lean) · 72 public theorems · 13 definitions · 901 lines

A *Takahashi convex structure* on a pseudometric space $(X, d)$ is a continuous map $W : X \times X \times [0, 1] \to X$ satisfying $d(u, W(x, y; t)) \le t\,d(u, x) + (1 - t)\,d(u, y)$ for all $u, x, y \in X$ and $t \in [0, 1]$ (Takahashi, 1970). It generalizes real normed spaces and their convex subsets to non-linear geodesic and tree-like metric spaces.

**Main declarations**

- `Metric.TakahashiConvexStructure`: bundled continuous convex structure (`@[ext]` on `combo`), with `dist_left_combo_le`, `dist_right_combo_le`, `dist_left_combo_eq`, `dist_right_combo_eq`, `dist_combo_self_eq_zero`, `continuous_combo_param`, `combo_zero`, `combo_one`, `combo_self`, and `injective_combo_param`.
- `Metric.takahashiAvg`: averaged operator $x \mapsto W(x, T(x); t)$, with `takahashiAvg_def`, `takahashiAvg_apply`, `takahashiAvg_zero`, `takahashiAvg_one`, `dist_self_takahashiAvg_eq`, `dist_apply_takahashiAvg_eq`, `continuous_takahashiAvg`, `isFixedPt_takahashiAvg_of_isFixedPt`, `isFixedPt_takahashiAvg_iff`, and `fixedPoints_takahashiAvg`.
- `Metric.TakahashiConvexStructure.contractingWith_takahashiAvg`, `fixedPoint`, `fixedPoint_def`, `isFixedPt_fixedPoint`, `eq_fixedPoint_of_isFixedPt`, `fixedPoints_eq_singleton`, `existsUnique_fixedPt`, `tendsto_iterate_takahashiAvg`, `tendsto_of_succ_eq_combo`, `dist_iterate_add_sub_one_takahashiAvg_le`, `dist_sub_one_le_of_succ_eq_combo`, `apriori_dist_iterate_takahashiAvg_le`, `apriori_dist_iterate_takahashiAvg_le_mul`, `aposteriori_dist_iterate_takahashiAvg_le`: fixed-point theorem, convergence, and error bounds reusing `ContractingWith.dist_iterate_add_sub_one_fixedPoint_le`.
- `Metric.TakahashiConvexStructure.ofNormedSpace`, `ofConvex`: canonical affine structures on real seminormed spaces and convex subsets.
- `Metric.nonempty_takahashiConvexStructure_real`, `isEmpty_takahashiConvexStructure_of_finite`, `isEmpty_takahashiConvexStructure_bool`, `exists_metricSpace_bool_dist_one_and_isEmpty`, `isEmpty_takahashiConvexStructure_int`: nontrivial positive and negative witnesses.
- `Metric.MetricTripod`: complete nontrivial 3-ray metric tripod (`MetricSpace`, `CompleteSpace`, `Nontrivial`), with `radius`, `mkRay`, `toVec`, `tripodDist`, `tripodDist_eq_sum_toVec`, `geodesicCombo`, `takahashiConvexStructure`, `combo_ray_ray_half_of_ne`, `rotateRay`, `isometry_rotateRay`, `isFixedPt_rotateRay_origin`, `fixedPoints_rotateRay_eq_singleton`, `not_exists_dist_rotateRay_le`, `not_contractingWith_rotateRay`, `combo_rotateRay_half`, `dist_combo_rotateRay_half_le`, and `not_exists_injective_map_combo`.

**Literature-linked results**

- *theorem, exact match* — Exact distance interpolation identities, contractivity of averaged mappings, and unique fixed-point convergence theorem in complete Takahashi convex metric spaces. (6 declarations; Takahashi 1970)

**Sources**: [Papadopoulos 2014](https://doi.org/10.4171/132), *Metric Spaces, Convexity and Nonpositive Curvature*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Takahashi 1970](https://doi.org/10.2996/kmj/1138846111), *A convexity in metric space and nonexpansive mappings. I.*


### Tame Covering Growth and the Covering-Growth Exponent

`PaperLib.Topology.MetricSpace.TameMetric.GrowthExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/TameMetric/GrowthExponent.lean) · 26 public theorems · 5 definitions · 981 lines

Flags: 3 formalization caveats

This module formalizes tame covering growth (`PaperLib.Metric.HasTameCoveringGrowth`) and the covering-growth exponent $\beta(X, \rho) \in [0, \infty]$ (`PaperLib.Metric.coveringGrowthExponent`) for pseudometric spaces, establishes the basic properties of $\beta(X, \rho)$ (including the characterization $\beta(X, \rho) = 0$ if and only if $(X, \rho)$ has tame growth of covering numbers and monotonicity under pointwise distance domination), proves that every Hilbert-cube induced metric on a compact nonempty space has tame covering growth, derives the dominated tame-metric minorant lemma for compact metrizable spaces, and constructs compatible metrics on the Cantor cube $\mathbb{N} \to \mathrm{Bool}$ realizing every prescribed positive covering-growth exponent $b > 0$.

**Main definitions**

- `PaperLib.Metric.HasTameCoveringGrowth`: tame covering growth predicate for pseudometric spaces.
- `PaperLib.Metric.coveringGrowthExponent`: covering-growth exponent $\beta(X, \rho) \in [0, \infty]$.
- `PaperLib.Metric.firstDiffNat`: first differing coordinate between two sequences `ℕ → Bool`.
- `PaperLib.Metric.cantorGrowthDist`: prescribed-exponent ultrametric distance on `ℕ → Bool`.
- `PaperLib.Metric.cantorGrowthMetricSpace`: explicit non-instance `MetricSpace` structure on `ℕ → Bool` with prescribed covering-growth exponent $b > 0$.

**Main results**

- `PaperLib.Metric.hasTameCoveringGrowth_def`, `PaperLib.Metric.hasTameCoveringGrowth_iff`, `PaperLib.Metric.HasTameCoveringGrowth.nonempty`, `PaperLib.Metric.HasTameCoveringGrowth.totallyBounded`, `PaperLib.Metric.HasTameCoveringGrowth.tendsto`, `PaperLib.Metric.HasTameCoveringGrowth.of_dist_le`: API and downward transfer for tame covering growth.
- `PaperLib.Metric.coveringGrowthExponent_def`, `PaperLib.Metric.tendsto_rpow_mul_log_openSpanNumber_of_gt_coveringGrowthExponent`, `PaperLib.Metric.coveringGrowthExponent_eq_zero_iff_hasTameCoveringGrowth`, `PaperLib.Metric.coveringGrowthExponent_le_of_tendsto`, `PaperLib.Metric.coveringGrowthExponent_le_of_dist_le`: fundamental properties of the covering-growth exponent $\beta(X, \rho)$.
- `PaperLib.Metric.hilbertCubeInducedMetricSpace_hasTameCoveringGrowth`, `PaperLib.Metric.exists_compatible_metric_hasTameCoveringGrowth_le`: tame covering growth of Hilbert-cube metrics and dominated tame minorant on compact metrizable spaces.
- `PaperLib.Metric.cantorGrowthDist_of_ne`, `PaperLib.Metric.cantorGrowthDist_self`, `PaperLib.Metric.cantorGrowthDist_nonneg`, `PaperLib.Metric.cantorGrowthDist_comm`, `PaperLib.Metric.cantorGrowthDist_le_max`, `PaperLib.Metric.cantorGrowthDist_triangle`, `PaperLib.Metric.eqOn_range_iff_cantorGrowthDist_le`, `PaperLib.Metric.eqOn_range_iff_cantorGrowthDist_lt_of_Ioc`, `PaperLib.Metric.cantorGrowthMetricSpace_topology_eq`, `PaperLib.Metric.openSpanNumber_cantorGrowthMetricSpace`, `PaperLib.Metric.coveringGrowthExponent_cantorGrowthMetricSpace`: compatible metrics on $\mathbb{N} \to \mathrm{Bool}$ with prescribed growth exponent $\beta = b > 0$.
- `PaperLib.Metric.hasTameCoveringGrowth_Icc_zero_one`, `PaperLib.Metric.not_hasTameCoveringGrowth_real`: positive and negative tame-growth witnesses.

**Literature-linked results**

- *theorem, close match* — Tame covering-growth predicate `Metric.HasTameCoveringGrowth`, covering-growth exponent `Metric.coveringGrowthExponent`, and prescribed-exponent Cantor ultrametric `cantorGrowthDist` / `cantorGrowthMetricSpace`. (5 declarations; Lindenstrauss 1999; Lindenstrauss & Weiss 2000; Kolmogorov & Tikhomirov 1961)
- *theorem, close match* — Equivalence `coveringGrowthExponent X = 0 ↔ HasTameCoveringGrowth X`, Lindenstrauss's lemma that every compact metrizable space admits a dominated compatible metric with tame covering growth (via the Hilbert cube), and exact realization `coveringGrowthExponent = b` on `ℕ → Bool` for every `b > 0`. (26 declarations; Lindenstrauss 1999; Lindenstrauss & Weiss 2000; Kolmogorov & Tikhomirov 1961)

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Lindenstrauss 1999](https://doi.org/10.1007/bf02698858), *Mean dimension, small entropy factors and an embedding theorem*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*; [Kolmogorov & Tikhomirov 1961](https://doi.org/10.1090/trans2/017/10), *𝜀-entropy and 𝜀-capacity of sets in functional spaces*


### Metric Geometry and Finite Covering Estimates on the Hilbert Cube

`PaperLib.Topology.MetricSpace.TameMetric.HilbertCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/TameMetric/HilbertCube.lean) · 24 public theorems · 4 definitions · 587 lines

This module equips the Hilbert cube `TopologicalSpace.HilbertCube` ($[0, 1]^{\mathbb{N}}$) with its canonical weighted $\ell^1$ metric `PaperLib.TopologicalSpace.hilbertCubeDist`, shows that this metric is jointly continuous and generates the product topology on `TopologicalSpace.HilbertCube`, and proves geometric tail truncation bounds. It also develops the metric `PaperLib.Metric.hilbertCubeInducedDist` induced on a topological space $X$ by a sequence of continuous maps $X \to [0, 1]$, finite $\varepsilon$-spanning cell-covering bounds in `PaperLib.Metric.exists_finset_openSpan_hilbertCubeInducedDist`, and dominated Hilbert-cube metrics on compact metrizable spaces.

**Main definitions**

- `PaperLib.TopologicalSpace.hilbertCubeDist`: the weighted Hilbert-cube metric $d(u, v) = \sum_{n=0}^{\infty} 2^{-(n+1)} |u_n - v_n|$ on `TopologicalSpace.HilbertCube`.
- `PaperLib.TopologicalSpace.hilbertCubeMetricSpace`: explicit non-instance `MetricSpace` structure on `TopologicalSpace.HilbertCube` induced by `PaperLib.TopologicalSpace.hilbertCubeDist`.
- `PaperLib.Metric.hilbertCubeInducedDist`: pullback Hilbert-cube distance induced on $X$ by a sequence $f : \mathbb{N} \to C(X, [0, 1])$.
- `PaperLib.Metric.hilbertCubeInducedMetricSpace`: explicit non-instance `MetricSpace` structure on $X$ induced by a point-separating sequence $f : \mathbb{N} \to C(X, [0, 1])$.

**Main results**

- `PaperLib.TopologicalSpace.hilbertCubeDist_def`, `PaperLib.TopologicalSpace.hilbertCubeDist_summable`, `PaperLib.TopologicalSpace.hilbertCubeDist_nonneg`, `PaperLib.TopologicalSpace.hilbertCubeDist_le_one`, `PaperLib.TopologicalSpace.hilbertCubeDist_self`, `PaperLib.TopologicalSpace.hilbertCubeDist_comm`, `PaperLib.TopologicalSpace.hilbertCubeDist_triangle`, `PaperLib.TopologicalSpace.hilbertCubeDist_eq_zero_iff`: summability and metric axioms for `PaperLib.TopologicalSpace.hilbertCubeDist`.
- `PaperLib.TopologicalSpace.continuous_hilbertCubeDist`, `PaperLib.TopologicalSpace.hilbertCubeMetricSpace_dist`, `PaperLib.TopologicalSpace.hilbertCubeMetricSpace_topology_eq`, `PaperLib.TopologicalSpace.hilbertCubeDist_tail_bound`: joint continuity, compatibility with the product topology, and geometric tail truncation bounds.
- `PaperLib.Metric.hilbertCubeInducedDist_def`, `PaperLib.Metric.hilbertCubeInducedDist_nonneg`, `PaperLib.Metric.hilbertCubeInducedDist_self`, `PaperLib.Metric.hilbertCubeInducedDist_comm`, `PaperLib.Metric.hilbertCubeInducedDist_triangle`, `PaperLib.Metric.hilbertCubeInducedDist_le_one`, `PaperLib.Metric.continuous_hilbertCubeInducedDist`, `PaperLib.Metric.hilbertCubeInducedMetricSpace_dist`, `PaperLib.Metric.hilbertCubeInducedMetricSpace_topology_eq`: pseudometric/metric properties, joint continuity, and topology agreement on compact spaces.
- `PaperLib.Metric.exists_finset_openSpan_hilbertCubeInducedDist`, `PaperLib.Metric.exists_hilbertCubeInducedMetricSpace_le`, `PaperLib.Metric.hilbertCubeDist_zero_one_eq_one`: finite $\varepsilon$-spanning cell bounds $(1 + 4/\varepsilon)^N$, dominated Hilbert-cube metrics on compact metrizable spaces, and explicit witness evaluating $d(0, 1) = 1$.

**Literature-linked results**

- *theorem, exact match* — Canonical weighted `ℓ^1` distance `hilbertCubeDist` (`∑_n 2^{-(n+1)} |x_n - y_n|`) on `[0, 1]^ℕ` and pullback metric `hilbertCubeInducedDist` along sequences `X → [0, 1]`. (4 declarations; Engelking 1989; Bessaga & Pełczyński 1975; Chapman 1976; Anderson 1967)
- *theorem, close match* — Compatibility of `hilbertCubeDist` with the product topology on `[0, 1]^ℕ`, geometric tail truncation bounds, explicit finite open-spanning cell bounds for `hilbertCubeInducedDist`, and existence of dominated Hilbert-cube metrics on compact metrizable spaces. (24 declarations; Lindenstrauss 1999; Kolmogorov & Tikhomirov 1961; Engelking 1989; Bessaga & Pełczyński 1975)

**Sources**: Engelking 1989, *General Topology*; [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; Munkres 2000, *Topology*; [Chapman 1976](https://doi.org/10.1090/cbms/028), *Lectures on Hilbert Cube Manifolds*; [Anderson 1967](https://doi.org/10.1090/s0002-9947-1967-0205212-3), *Topological Properties of the Hilbert Cube and the Infinite Product of Open Intervals*; [Lindenstrauss 1999](https://doi.org/10.1007/bf02698858), *Mean dimension, small entropy factors and an embedding theorem*; [Kolmogorov & Tikhomirov 1961](https://doi.org/10.1090/trans2/017/10), *𝜀-entropy and 𝜀-capacity of sets in functional spaces*


### Averaged $\ell^p$ Product Metrics and Sparse-Coordinate Covering Bounds

`PaperLib.Topology.MetricSpace.TameMetric.ProductSpanning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/TameMetric/ProductSpanning.lean) · 26 public theorems · 3 definitions · 982 lines

Flags: 1 formalization caveat

This module defines the normalized $\ell^p$ product distance `PaperLib.Metric.lpAvgDist` and pseudometric space structure `PaperLib.Metric.lpAvgPseudoMetricSpace` on `Fin d → X` for $1 \le p \le \infty$ (`p : ℝ≥0∞`), proves the metric axioms, exponent monotonicity $\rho_1 \le \rho_p \le \rho_q \le \rho_\infty$, permutation invariance, and $\ell^2$ comparison estimates on bounded spaces, and establishes the combinatorial sparse-coordinate $\ell^1$-to-$\ell^\infty$ open-spanning bound `PaperLib.Metric.openSpanNumber_lpAvg_top_le_sparse` together with the binary-entropy binomial estimate `PaperLib.Nat.choose_le_exp_mul_binEntropy`.

**Main definitions**

- `PaperLib.Metric.lpAvgDist`: normalized $\ell^p$ product distance on `Fin d → X` for $1 \le p \le \infty$.
- `PaperLib.Metric.lpAvgPseudoMetricSpace`, `PaperLib.Metric.lpAvgMetricSpace`: explicit non-instance `PseudoMetricSpace` and `MetricSpace` structures on `Fin d → X`.

**Main results**

- `PaperLib.Metric.lpAvgDist_def`, `PaperLib.Metric.lpAvgDist_top`, `PaperLib.Metric.lpAvgDist_of_one_le_ne_top`, `PaperLib.Metric.lpAvgDist_one`, `PaperLib.Metric.lpAvgDist_zero_dim`: evaluation identities for `PaperLib.Metric.lpAvgDist`.
- `PaperLib.Metric.dist_le_lpAvgDist_top`, `PaperLib.Metric.lpAvgDist_top_lt_iff`, `PaperLib.Metric.lpAvgDist_nonneg`, `PaperLib.Metric.lpAvgDist_self`, `PaperLib.Metric.lpAvgDist_comm`, `PaperLib.Metric.lpAvgDist_triangle`, `PaperLib.Metric.lpAvgPseudoMetricSpace_dist`, `PaperLib.Metric.lpAvgDist_eq_zero_iff`: pseudometric and metric axioms.
- `PaperLib.Metric.lpAvgDist_le_of_le`, `PaperLib.Metric.lpAvgDist_one_le`, `PaperLib.Metric.lpAvgDist_le_top`, `PaperLib.Metric.lpAvgDist_le_of_dist_le`, `PaperLib.Metric.lpAvgDist_le_add_of_dist_le_add`, `PaperLib.Metric.lpAvgDist_le_add_const`, `PaperLib.Metric.lpAvgDist_comp_perm`, `PaperLib.Metric.lpAvgDist_le_two_of_le_two`, `PaperLib.Metric.lpAvgDist_le_rpow_two_of_bounded`: exponent monotonicity, pointwise metric monotonicity and sum/shift bounds, permutation invariance, and $\ell^2$ comparisons.
- `PaperLib.Nat.choose_le_exp_mul_binEntropy`, `PaperLib.Metric.sum_choose_mul_pow_le_of_binEntropy`: binary-entropy upper bounds for binomial coefficients and partial binomial sums.
- `PaperLib.Metric.openSpanNumber_lpAvg_top_le_sparse`: sparse-coordinate $\ell^1$-to-$\ell^\infty$ open-spanning bound on `Fin m → X`.
- `PaperLib.Metric.lpAvgDist_real_eq_one_half`: explicit benchmark evaluation on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, exact match* — Normalized `ℓ^p` product metric `Metric.lpAvgDist` (`(d⁻¹ ∑_v d(φ_v, ψ_v)^p)^{1/p}` for `1 ≤ p < ∞`, `max_v` for `p = ∞`) and `lpAvgPseudoMetricSpace` / `lpAvgMetricSpace`. (3 declarations; Lindenstrauss & Weiss 2000; Coornaert 2015)
- *theorem, close match* — Metric axioms and power-mean monotonicity `ρ_1 ≤ ρ_p ≤ ρ_q ≤ ρ_∞`, binary-entropy binomial upper bound `C(d, k) ≤ exp(d H(k/d))`, and sparse-coordinate `ℓ^1`-ball covering bound in `ℓ^∞` product distance. (26 declarations; Lindenstrauss 1999; Lindenstrauss & Weiss 2000; Coornaert 2015)

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; Engelking 1989, *General Topology*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*; [Lindenstrauss 1999](https://doi.org/10.1007/bf02698858), *Mean dimension, small entropy factors and an embedding theorem*


### Open Spanning Sets and Open Spanning Numbers

`PaperLib.Topology.MetricSpace.TameMetric.Spanning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/TameMetric/Spanning.lean) · 27 public theorems · 2 definitions · 389 lines

Flags: 1 formalization caveat

This module develops open spanning sets (`PaperLib.Metric.IsOpenSpanning`) and internal open spanning numbers (`PaperLib.Metric.openSpanNumber`) in arbitrary pseudometric spaces, together with their basic API, radius and subset monotonicity, comparison under pointwise distance domination between two pseudometrics, bridges with Mathlib's closed-ball covering numbers (`Metric.coveringNumber`), finiteness and `Finset` attainment on totally bounded sets, and concrete witnesses on `ℝ`.

**Main definitions**

- `PaperLib.Metric.IsOpenSpanning`: open $\varepsilon$-spanning predicate for subsets of a pseudometric space.
- `PaperLib.Metric.openSpanNumber`: internal open $\varepsilon$-spanning number in `ℕ∞`.

**Main results**

- `PaperLib.Metric.isOpenSpanning_def`, `PaperLib.Metric.isOpenSpanning_iff`, `PaperLib.Metric.IsOpenSpanning.empty`, `PaperLib.Metric.isOpenSpanning_empty_right`, `PaperLib.Metric.IsOpenSpanning.refl`, `PaperLib.Metric.IsOpenSpanning.mono`, `PaperLib.Metric.IsOpenSpanning.anti`, `PaperLib.Metric.IsOpenSpanning.mono_radius`: basic API for open $\varepsilon$-spanning sets.
- `PaperLib.Metric.openSpanNumber_def`, `PaperLib.Metric.openSpanNumber_empty`, `PaperLib.Metric.openSpanNumber_eq_zero_iff`, `PaperLib.Metric.one_le_openSpanNumber`, `PaperLib.Metric.IsOpenSpanning.openSpanNumber_le_encard`, `PaperLib.Metric.openSpanNumber_le_encard_self`, `PaperLib.Metric.openSpanNumber_anti_radius`, `PaperLib.Metric.openSpanNumber_singleton`, `PaperLib.Metric.openSpanNumber_eq_one_of_diam_lt`, `PaperLib.Metric.openSpanNumber_subset_two_mul_le`: basic properties and subset monotonicity of internal open $\varepsilon$-spanning numbers.
- `PaperLib.Metric.openSpanNumber_le_of_dist_le`, `PaperLib.Metric.openSpanNumber_two_mul_le_of_subset_of_dist_le`: monotonicity under pointwise pseudometric domination and subset inclusion.
- `PaperLib.Metric.coveringNumber_le_openSpanNumber`, `PaperLib.Metric.openSpanNumber_le_coveringNumber_half`: two-sided comparison bridges with `Metric.coveringNumber`.
- `PaperLib.Metric.openSpanNumber_ne_top_of_totallyBounded`, `PaperLib.Metric.exists_finset_encard_eq_openSpanNumber`, `PaperLib.Metric.exists_finset_card_eq_toNat_openSpanNumber_of_totallyBounded`: finiteness on totally bounded subsets and finite attainment by `Finset X`.
- `PaperLib.Metric.openSpanNumber_Icc_zero_one_half_le`, `PaperLib.Metric.openSpanNumber_univ_real_eq_top`: positive and negative benchmark evaluations on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Open `ε`-spanning predicate `PaperLib.Metric.IsOpenSpanning` (`s ⊆ ⋃_{x ∈ E} ball x ε`) and internal open `ε`-spanning number `PaperLib.Metric.openSpanNumber` in `ℕ∞`. (2 declarations; Bowen 1971; Kolmogorov & Tikhomirov 1961; Coornaert 2015)
- *theorem, close match* — Radius/subset/metric-domination monotonicity, factor-of-2 doubling inequality for subsets, sandwich comparison with closed-ball `Metric.coveringNumber`, and finiteness/attainment on totally bounded sets. (27 declarations; Kolmogorov & Tikhomirov 1961; Bowen 1971; Beer & Levi 2009; Coornaert 2015)

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0274707-x), *Entropy for Group Endomorphisms and Homogeneous Spaces*; [Kolmogorov & Tikhomirov 1961](https://doi.org/10.1090/trans2/017/10), *𝜀-entropy and 𝜀-capacity of sets in functional spaces*; [Beer & Levi 2009](https://doi.org/10.1016/j.topol.2008.12.030), *Total boundedness and bornologies*


### The Positive Orthant and Thompson Part Metric

`PaperLib.Topology.MetricSpace.ThompsonCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/ThompsonCone.lean) · 46 public theorems · 3 definitions · 768 lines

This module develops the open positive orthant `Metric.PosOrthant`, its identification with the interior Birkhoff–Thompson part of `PointedCone.positive ℝ (ι → ℝ)`, the Thompson part distance `Metric.thompsonDist` built directly on `Metric.symLogSupRatio`, its logarithmic isometry with the supremum norm on `ι → ℝ`, compactness of closed Thompson balls `Metric.closedThompsonBall`, topological equivalence with the ambient `Pi` norm topology, and the Banach contraction principle in the Thompson metric.

**Main declarations**

- `Metric.PosOrthant`, `Metric.posOrthant_def`, `Metric.mem_posOrthant_iff`: the open positive orthant $\{x : \iota \to \mathbb{R} \mid \forall i,\; 0 < x_i\}$, together with `Metric.one_mem_posOrthant`, `Metric.convex_posOrthant`, `Metric.isOpen_posOrthant`, `Metric.PosOrthant.smul_mem`, `Metric.PosOrthant.add_mem`, `Metric.exp_mem_posOrthant`, `Metric.exists_ball_subset_posOrthant`, `Metric.mem_posOrthant_iff_samePart_one`, and `Metric.PosOrthant.samePart`.
- `Metric.thompsonDist`, `Metric.thompsonDist_def`, `Metric.thompsonDist_comm`, `Metric.thompsonDist_self`, `Metric.thompsonDist_smul_left_right`: Thompson part distance $\max(\log\sup_i (x_i/z_i), \log\sup_i (z_i/x_i))$.
- `Metric.thompsonDist_eq_norm_log_div`, `Metric.thompsonDist_eq_norm_log_sub`, `Metric.thompsonDist_eq_dist_log`, `Metric.thompsonDist_eq_sup'_abs_log`, `Metric.thompsonDist_exp_eq_norm_sub`: finite-dimensional logarithmic isometry with the `Pi` supremum norm.
- `Metric.thompsonDist_nonneg`, `Metric.thompsonDist_triangle`, `Metric.thompsonDist_eq_zero_iff`, `Metric.thompsonDist_pos_iff`, `Metric.thompsonDist_le_iff`, `Metric.thompsonDist_lt_iff`, `Metric.thompsonDist_le_iff_exp_mul`, `Metric.thompsonDist_lt_iff_exp_mul`: guarded metric axioms and multiplicative exponential characterizations on `PosOrthant ι`.
- `Metric.closedThompsonBall`, `Metric.closedThompsonBall_def`, `Metric.mem_closedThompsonBall_iff`, `Metric.self_mem_closedThompsonBall`, `Metric.mem_closedThompsonBall_iff_exp_bounds`, `Metric.closedThompsonBall_eq_pi_Icc`, `Metric.isClosed_closedThompsonBall`, `Metric.isCompact_closedThompsonBall`, `Metric.continuousOn_thompsonDist_right`, `Metric.continuousOn_thompsonDist_left`: closed Thompson balls, compactness, and continuity of `thompsonDist`.
- `Metric.exists_thompsonDist_lt_of_dist_lt`, `Metric.exists_dist_lt_of_thompsonDist_lt`, `Metric.tendsto_thompsonDist_zero_iff`: equivalence between the Thompson metric and the ambient `Pi` norm topology on `PosOrthant ι`.
- `Metric.eq_of_isFixedPt_thompson_strictContraction`, `Metric.existsUnique_isFixedPt_of_thompson_contraction`, `Metric.existsUnique_isFixedPt_of_thompson_contraction_posOrthant`: fixed-point uniqueness for strict Thompson contractions and the Banach contraction principle in the Thompson metric.
- `Metric.thompsonDist_one_exp_one_finTwo`, `Metric.zero_notMem_posOrthant_and_thompsonDist_eq_zero_finTwo`, `Metric.existsUnique_isFixedPt_sqrt_mul_finTwo`: nontrivial positive and negative witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Identification with the Birkhoff-Thompson part of the positive cone, logarithmic isometry with the supremum norm, scale invariance, and metric axioms. (7 declarations; Lemmens & Nussbaum 2012)

**Sources**: [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Thompson 1963](https://doi.org/10.1090/s0002-9939-1963-0149237-7), *On Certain Contraction Mappings in a Partially Ordered Vector Space*


### Iterative Convergence, Eventually-Invariant Contractions, and Product Orthant Boxes

`PaperLib.Topology.MetricSpace.ThompsonContraction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/ThompsonContraction/Basic.lean) · 21 public theorems · 3 definitions · 735 lines

This module extends the Thompson part-metric fixed-point theory from `PaperLib.Topology.MetricSpace.ThompsonCone` with:

1. Closed coordinate orthant boxes `Metric.piIccBox`, their nonemptiness, closedness, compactness, inclusion in `Metric.PosOrthant`, and logarithmic Thompson-diameter bound `Metric.thompsonDist_le_log_div_of_mem_piIccBox`.
2. Iterative geometric convergence `Metric.tendsto_iterate_isFixedPt_of_thompson_contraction` and global convergence for eventually-invariant (finite-step absorbing) contractions `Metric.existsUnique_isFixedPt_of_thompson_eventually_contraction`.
3. Product orthant geometry on disjoint sums $\iota_1 \oplus \iota_2$: `Metric.sumElim_mem_posOrthant_iff`, `Metric.thompsonDist_sumElim_eq_max`, `Metric.sumElimBox`, and coupled alternating contraction convergence `Metric.existsUnique_isFixedPt_sumElim_alternating`.

**Main declarations**

- `Metric.piIccBox`, `Metric.piIccBox_def`, `Metric.mem_piIccBox_iff`, `Metric.nonempty_piIccBox`, `Metric.isClosed_piIccBox`, `Metric.isCompact_piIccBox`, `Metric.piIccBox_subset_posOrthant`, `Metric.thompsonDist_le_log_div_of_mem_piIccBox`: closed coordinate intervals $[L, U]^\iota$ in $\mathbb{R}^\iota$ and their Thompson-metric diameter bound $\log(U / L)$.
- `Metric.tendsto_iterate_isFixedPt_of_thompson_contraction`: geometric convergence $P^n(x_0) \to x^*$ in both the ambient product topology and `Metric.thompsonDist` for contractions on a nonempty closed subset $K \subseteq \mathrm{PosOrthant}(\iota)$.
- `Metric.existsUnique_isFixedPt_of_thompson_eventually_contraction`: global uniqueness and convergence on all of `Metric.PosOrthant ι` when $P^m(\mathrm{PosOrthant}(\iota)) \subseteq K$ for some $m \in \mathbb{N}$.
- `Metric.sumElim_mem_posOrthant_iff`, `Metric.thompsonDist_sumElim_eq_max`, `Metric.sumElimBox`, `Metric.sumElimBox_def`, `Metric.mem_sumElimBox_iff`, `Metric.sumElim_mem_sumElimBox_iff`, `Metric.nonempty_sumElimBox`, `Metric.isClosed_sumElimBox`, `Metric.sumElimBox_subset_posOrthant`, `Metric.existsUnique_isFixedPt_sumElim_alternating`: product-orthant decomposition on $\iota_1 \oplus \iota_2$ and coupled alternating contraction convergence.
- `Metric.existsUnique_isFixedPt_eventually_contraction_finTwo`, `Metric.not_global_thompson_contraction_finTwo`, `Metric.thompsonDist_sumElim_finTwo_witness`: positive and negative witnesses on `Fin 2`.

**Sources**: [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Krause 2015](https://doi.org/10.1515/9783110365696), *Positive Dynamical Systems in Discrete Time*; [Thompson 1963](https://doi.org/10.1090/s0002-9939-1963-0149237-7), *On Certain Contraction Mappings in a Partially Ordered Vector Space*; [Nussbaum 1988](https://doi.org/10.1090/memo/0391), *Hilbert's projective metric and iterated nonlinear maps*


### Williams–Lau Contraction Factor and Positive Reciprocal-Linear Operators

`PaperLib.Topology.MetricSpace.ThompsonContraction.FractionalLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/ThompsonContraction/FractionalLinear.lean) · 16 public theorems · 2 definitions · 565 lines

Flags: 2 formalization caveats

This module develops the Williams–Lau logarithmic contraction factor `Real.mobiusLogFactor` and proves Thompson-metric contraction and global convergence theorems for positive reciprocal-linear operators `Metric.reciprocalLinearMap` on closed coordinate orthant boxes `Metric.piIccBox`, verified under standard Lean axioms.

**Main definitions**

- `Real.mobiusLogFactor`: the Williams–Lau contraction factor $\alpha(L, c) = \frac{\log((1 + c L) / (1 + c))}{\log L}$.
- `Metric.reciprocalLinearMap`: positive reciprocal-linear operator $T_{a, W}(x)_i = \frac{1}{a_i + \sum_k W_{i,k} x_k}$.

**Main results**

- `Real.mobiusLogFactor_nonneg`, `Real.mobiusLogFactor_pos`, `Real.mobiusLogFactor_lt_one`, `Real.strictMonoOn_mobiusLogFactor_left`, `Real.strictMonoOn_mobiusLogFactor_right`: boundary values, positivity, sub-unit bound $\alpha(L, c) < 1$, and strict monotonicity in both arguments.
- `Real.log_one_add_mul_exp_div_le`: convexity secant inequality $\log\frac{1 + c e^\delta}{1 + c} \le \alpha(L, c)\, \delta$ for $L > 1$, $c \ge 0$, and $0 \le \delta \le \log L$.
- `Metric.reciprocalLinearMap_mem_posOrthant`: positivity preservation on `Metric.PosOrthant`.
- `Metric.thompsonDist_reciprocalLinearMap_le`: Thompson-metric contraction bound on `Metric.piIccBox κ L U` with factor `Real.mobiusLogFactor (U / L) C`.
- `Metric.existsUnique_isFixedPt_reciprocalLinearMap`: global fixed-point uniqueness and convergence on `Metric.PosOrthant ι` via two-step box absorption.
- `Metric.reciprocalLinearMap_finTwo_witness`, `Metric.mobiusLogFactor_one_left_secant_counterexample`: positive and negative witnesses on `Fin 2` and $\mathbb{R}$.

**Sources**: [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Krause 2015](https://doi.org/10.1515/9783110365696), *Positive Dynamical Systems in Discrete Time*; [Thompson 1963](https://doi.org/10.1090/s0002-9939-1963-0149237-7), *On Certain Contraction Mappings in a Partially Ordered Vector Space*; [Gaubert & Qu 2014](https://doi.org/10.1016/j.jde.2014.01.024), *The contraction rate in Thompson's part metric of order-preserving flows on a cone*


### Norm Comparison Bounds via the Thompson Part Metric on the Positive Orthant

`PaperLib.Topology.MetricSpace.ThompsonNormBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/ThompsonNormBound.lean) · 6 public theorems · 0 definitions · 211 lines

Upper bounds for coordinatewise, $\ell^1$, supremum, and Euclidean (`PiLp 2`) differences of positive vectors $x, y \in \mathrm{PosOrthant}(\iota)$ in terms of the Thompson part distance `Metric.thompsonDist x y` and the maximum norm $\max(\|x\|, \|y\|)$. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `Metric.abs_sub_le_max_mul_thompsonDist`: coordinatewise inequality $|x_i - y_i| \le \max(x_i, y_i) \, d_T(x, y)$ on `Metric.PosOrthant ι`.
- `Metric.norm_sub_le_max_norm_mul_thompsonDist`: supremum-norm inequality $\|x - y\| \le \max(\|x\|, \|y\|) \, d_T(x, y)$ on `Metric.PosOrthant ι`.
- `Metric.sum_abs_sub_le_card_mul_max_norm_mul_thompsonDist`: $\ell^1$ inequality $\sum_i |x_i - y_i| \le \max(\|x\|, \|y\|) \, |\iota| \, d_T(x, y)$.
- `Metric.euclid_norm_sub_le_card_mul_max_norm_mul_thompsonDist`: Euclidean `EuclideanSpace ℝ ι` inequality $\|x - y\|_2 \le \max(\|x\|_2, \|y\|_2) \, |\iota| \, d_T(x.\mathrm{ofLp}, y.\mathrm{ofLp})$.
- `Metric.thompsonDist_norm_bound_witness_finTwo`, `Metric.not_norm_sub_le_thompsonDist_without_scale`: concrete bound and scale-necessity witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Coordinatewise, supremum, l^1, and Euclidean difference bounds controlled by Thompson distance times max norm, with sharpness witness. (5 declarations; Lemmens & Nussbaum 2012)

**Sources**: [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Thompson 1963](https://doi.org/10.1090/s0002-9939-1963-0149237-7), *On Certain Contraction Mappings in a Partially Ordered Vector Space*


### Standard Truncated Bounded Metric $d^*(x, y) = \min(d(x, y), 1)$

`PaperLib.Topology.MetricSpace.TruncatedMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/TruncatedMetric.lean) · 20 public theorems · 4 definitions · 300 lines

This module defines the canonical type wrapper `Metric.TruncatedMetric Y` equipping any pseudometric or metric space $(Y, d)$ with the standard truncated metric $$d^*(x, y) = \min(d(x, y), 1),$$ together with its extended metric $ed^*(x, y) = \min(\mathrm{edist}(x, y), 1)$. All results are proved under standard Lean axioms.

**Main definitions**

- `Metric.TruncatedMetric` (`ofVal`, `val`, `equiv`): wrapper type around `Y` carrying the truncated metric.
- `Metric.TruncatedMetric.instPseudoEMetricSpace`, `Metric.TruncatedMetric.instPseudoMetricSpace`, `Metric.TruncatedMetric.instMetricSpace`, `Metric.TruncatedMetric.instBoundedSpace`: metric and boundedness instances.
- `Metric.TruncatedMetric.uniformEquiv`, `Metric.TruncatedMetric.toHomeomorph`: canonical uniform equivalence `TruncatedMetric Y ≃ᵤ Y` and homeomorphism `TruncatedMetric Y ≃ₜ Y`.

**Main results**

- `Metric.TruncatedMetric.dist_lt_iff`, `Metric.TruncatedMetric.ediam_lt_iff`, `Metric.TruncatedMetric.ediam_le_iff`: small-scale distance and extended-diameter preservation for thresholds $\varepsilon \le 1/2$.
- `Metric.TruncatedMetric.instCompleteSpace`, `Metric.TruncatedMetric.instSeparableSpace`, `Metric.TruncatedMetric.instSecondCountableTopology`, `Metric.TruncatedMetric.instPolishSpace`: invariance of completeness, separability, second-countability, and Polishness.

**Literature-linked results**

- *theorem, exact match* — Unit bound on distance/diameter, 1-Lipschitz continuity, and uniform equivalence of the truncated metric. (6 declarations; Munkres 2000)

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*


### Uniformly Perfect Metric Spaces

`PaperLib.Topology.MetricSpace.UniformPerfect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/UniformPerfect.lean) · 56 public theorems · 4 definitions · 794 lines

This module formalizes pointwise, thresholded, large-scale, and global uniform perfectness on pseudometric spaces (`Metric.IsUniformlyPerfectAtFrom`, `Metric.IsUniformlyPerfectAt`, `Metric.IsUniformlyPerfectAtLargeScales`, `Metric.IsUniformlyPerfect`).

**Main declarations**

- `Metric.IsUniformlyPerfectAtFrom`, `Metric.isUniformlyPerfectAtFrom_def`, `Metric.isUniformlyPerfectAtFrom_iff`, `Metric.IsUniformlyPerfectAtFrom.one_lt`, `Metric.IsUniformlyPerfectAtFrom.pos`, `Metric.IsUniformlyPerfectAtFrom.nonempty_sdiff`, `Metric.IsUniformlyPerfectAtFrom.mono_kappa`, `Metric.IsUniformlyPerfectAtFrom.mono_scale`: uniform perfectness at a point $x$ for radii $r \ge m_0$ with constant $\kappa > 1$.
- `Metric.IsUniformlyPerfectAt`, `Metric.isUniformlyPerfectAt_def`, `Metric.isUniformlyPerfectAt_iff`, `Metric.isUniformlyPerfectAtFrom_zero_iff`, `Metric.isUniformlyPerfectAtFrom_of_nonpos_iff`, `Metric.IsUniformlyPerfectAt.one_lt`, `Metric.IsUniformlyPerfectAt.pos`, `Metric.IsUniformlyPerfectAt.nonempty_sdiff`, `Metric.IsUniformlyPerfectAt.mono_kappa`, `Metric.IsUniformlyPerfectAt.isUniformlyPerfectAtFrom`, `Metric.IsUniformlyPerfectAt.isUniformlyPerfectAtLargeScales`: pointwise uniform perfectness at all positive scales.
- `Metric.IsUniformlyPerfectAtLargeScales`, `Metric.isUniformlyPerfectAtLargeScales_def`, `Metric.isUniformlyPerfectAtLargeScales_iff`, `Metric.isUniformlyPerfectAtLargeScales_iff_from`, `Metric.IsUniformlyPerfectAtLargeScales.not_isBounded_univ`, `Metric.IsUniformlyPerfectAtLargeScales.isUniformlyPerfectAtFrom`, `Metric.IsUniformlyPerfectAtLargeScales.one_lt`, `Metric.IsUniformlyPerfectAtLargeScales.pos`, `Metric.IsUniformlyPerfectAtLargeScales.nonempty_sdiff`, `Metric.IsUniformlyPerfectAtLargeScales.mono_kappa`, `Metric.not_isUniformlyPerfectAtLargeScales_of_isBounded`: uniform perfectness at large scales (unboundedness and uniform perfectness for radii $r \ge 1$).
- `Metric.IsUniformlyPerfect`, `Metric.isUniformlyPerfect_def`, `Metric.isUniformlyPerfect_iff`, `Metric.isUniformlyPerfect_iff_forall_at`, `Metric.IsUniformlyPerfect.one_lt`, `Metric.IsUniformlyPerfect.pos`, `Metric.IsUniformlyPerfect.isUniformlyPerfectAt`, `Metric.IsUniformlyPerfect.mono_kappa`: global uniform perfectness with a uniform constant $\kappa > 1$.
- `IsometryEquiv.isUniformlyPerfectAtFrom_iff`, `IsometryEquiv.isUniformlyPerfectAt_iff`, `IsometryEquiv.isUniformlyPerfectAtLargeScales_iff`, `Metric.isUniformlyPerfect_iff_of_isometryEquiv`: invariance of all four uniform perfectness predicates under isometric equivalences.
- `Metric.isUniformlyPerfectAtFrom_iff_ball_mul_ne_univ`, `Metric.isUniformlyPerfectAt_iff_ball_mul_ne_univ`, `Metric.IsUniformlyPerfectAtFrom.of_scale_pos`, `Metric.exists_isUniformlyPerfectAtFrom_iff_pos`, `Metric.isUniformlyPerfectAtLargeScales_iff_scale_pos`, `Metric.isUniformlyPerfectAt_of_isPreconnected`, `Metric.isUniformlyPerfect_of_connectedSpace`: outer-ball equivalence, positive-scale rescaling, and connectedness criterion.
- `Metric.IsUniformlyPerfectAtFrom.exists_dist_mem_Ico`, `Metric.IsUniformlyPerfectAtFrom.exists_seq_ge`, `Metric.IsUniformlyPerfectAt.exists_seq_lt`, `Metric.IsUniformlyPerfectAt.exists_seq_tendsto_zero`, `Metric.IsUniformlyPerfectAtFrom.exists_chain_between`: geometric shell extraction, inward and outward sequences, and finite radial chains.
- `Metric.isUniformlyPerfect_real`, `Metric.isUniformlyPerfectAtLargeScales_real`, `Metric.not_isUniformlyPerfectAt_int`, `Metric.not_isUniformlyPerfect_int`, `Metric.isUniformlyPerfectAtLargeScales_int`, `Metric.not_isUniformlyPerfectAtLargeScales_Icc_zero_one`: nontrivial positive and negative witnesses on $\mathbb{R}$, $\mathbb{Z}$, and $[0, 1]$.

**Literature-linked results**

- *theorem, exact match* — Annular nonemptiness, monotonicity in the aspect ratio kappa, unboundedness of large-scale uniformly perfect spaces, and isometric invariance. (5 declarations; Pommerenke 1979)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [David & Semmes 1997](https://doi.org/10.1093/oso/9780198501664.001.0001), *Fractured Fractals and Broken Dreams*; [Pommerenke 1979](https://doi.org/10.1007/bf01238490), *Uniformly perfect sets and the Poincaré metric*


### Uniform Metric Porosity and the Luukkainen--Fraser Assouad Characterization

`PaperLib.Topology.MetricSpace.UniformPorosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/UniformPorosity.lean) · 21 public theorems · 2 definitions · 935 lines

This module formalizes uniform (all-scale) metric porosity (`Metric.IsUniformlyPorous`) for subsets of arbitrary pseudometric spaces and establishes the Luukkainen--Fraser characterization of uniform porosity via Assouad dimension (`Metric.assouadDim`) on nontrivial finite-dimensional real inner product spaces: $$\text{`IsUniformlyPorous A`} \iff \dim_{\mathrm{A}}(A) &lt; \dim_{\mathbb{R}}(E).$$

**Main declarations**

- `Metric.IsUniformlyPorous`, `Metric.isUniformlyPorous_def`, `Metric.isUniformlyPorous_iff`, `Metric.isUniformlyPorous_iff_exists_pos`: uniform all-scale porosity predicate and its unclamped $\alpha > 0$ characterization.
- `Metric.IsUniformlyPorous.subset`, `Metric.isUniformlyPorous_closure_iff`, `Metric.isUniformlyPorous_empty`, `Metric.not_isUniformlyPorous_univ`, `Metric.IsUniformlyPorous.isPorous`: subset heredity, closure invariance, boundary cases, and implication to upper small-scale porosity.
- `Set.Finite.isUniformlyPorous`, `Metric.isUniformlyPorous_singleton`: uniform porosity of finite subsets and singletons in nontrivial real normed spaces.
- `BiLipschitzWith.isUniformlyPorous_image`, `BiLipschitzWith.isUniformlyPorous_image_iff`: pushforward of uniform porosity along bi-Lipschitz maps and equivalence under surjective bi-Lipschitz maps.
- `Metric.isUniformlyPorous_iff_assouadDim_lt_finrank`: Luukkainen--Fraser characterization `IsUniformlyPorous A ↔ assouadDim A < Module.finrank ℝ E` on nontrivial finite-dimensional real inner product spaces.
- `Metric.assouadDim_univ_finrank`, `Submodule.isUniformlyPorous_iff`, `Metric.isUniformlyPorous_iff_assouadDim_lt_euclideanSpace`, `Metric.assouadDim_univ_euclideanSpace`, `Metric.isUniformlyPorous_iff_assouadDim_lt_real`: global dimension $\dim_{\mathrm{A}}(E) = \dim_{\mathbb{R}}(E)$, proper-subspace characterization, and specializations to `EuclideanSpace ℝ (Fin d)` and `ℝ`.
- `Metric.isUniformlyPorous_singleton_real`, `Metric.isUniformlyPorous_zero_one_pair`, `Metric.not_isUniformlyPorous_Icc_zero_one`: concrete positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Closure and bi-Lipschitz invariance of uniform porosity and the Luukkainen-Fraser equivalence IsUniformlyPorous A iff assouadDim A &lt; finrank. (6 declarations; Luukkainen 1998)

**Sources**: [Fraser 2020](https://doi.org/10.1017/9781108778459), *Assouad Dimension and Fractal Geometry*; [Luukkainen 1998](https://openalex.org/W831287996), *Assouad dimension: antifractal metrization, porous sets, and homogeneous measures*


### Uniformly Proper Maps, Equivariant Lipschitz Homotopies, and FUPD Isometric Actions

`PaperLib.Topology.MetricSpace.UniformlyProper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/UniformlyProper.lean) · 43 public theorems · 8 definitions · 724 lines

This module develops the general metric-coarse theory of globally Lipschitz maps (`Metric.IsLipschitzMap`), metrically uniformly proper maps (`Metric.IsUniformlyProper`), equivariant Lipschitz homotopies (`Metric.IsEquivLipschitzHomotopy`, `Metric.IsEquivLipschitzHomotopic`), equivariant Lipschitz-homotopy equivalences (`Metric.IsEquivLipschitzHomotopyEquiv`), and free uniformly properly discontinuous isometric group actions (`Metric.IsFreeUniformlyProperlyDiscontinuous`).

**Main declarations**

- `Metric.IsLipschitzMap`, `Metric.isLipschitzMap_def`, `Metric.isLipschitzMap_iff`, `LipschitzWith.isLipschitzMap`, `Metric.IsLipschitzMap.id`, `Metric.IsLipschitzMap.const`, `Metric.IsLipschitzMap.comp`, `Metric.IsLipschitzMap.prodMap`, `Metric.IsLipschitzMap.continuous`, `Metric.IsLipschitzMap.uniformContinuous`, `Metric.IsLipschitzMap.isBornologous`.
- `Metric.IsUniformlyProper`, `Metric.isUniformlyProper_def`, `Metric.IsUniformlyProper.isBounded_preimage`, `Metric.IsUniformlyProper.id`, `Metric.IsUniformlyProper.comp`, `Metric.IsUniformlyProper.of_isometry`, `Metric.IsUniformlyProper.isCoarselyProper`, `Metric.IsLipschitzMap.isCoarseMap_of_isUniformlyProper`.
- `Metric.IsEquivLipschitzHomotopy`, `Metric.IsEquivLipschitzHomotopic`, `Metric.IsEquivLipschitzHomotopic.refl`, `Metric.IsEquivLipschitzHomotopic.symm`, `Metric.IsEquivLipschitzHomotopic.trans`, `Metric.IsEquivLipschitzHomotopic.exists_dist_le`, `Metric.IsEquivLipschitzHomotopic.isCoarselyClose`, `Metric.IsUniformlyProper.of_isEquivLipschitzHomotopy`, `Metric.IsEquivLipschitzHomotopic.isUniformlyProper_iff`.
- `Metric.IsEquivLipschitzHomotopyEquiv`, `Metric.IsEquivLipschitzHomotopyEquiv.id`, `Metric.IsEquivLipschitzHomotopyEquiv.symm`, `Metric.IsEquivLipschitzHomotopyEquiv.comp`, `Metric.IsEquivLipschitzHomotopyEquiv.isUniformlyProper`, `Metric.IsEquivLipschitzHomotopyEquiv.isCoarseEquiv`, `Metric.IsEquivLipschitzHomotopyEquiv.isCoarseMap`.
- `Metric.IsFreeUniformlyProperlyDiscontinuous`, `Metric.IsFreeUniformlyProperlyDiscontinuous.eq_one_of_smul_eq`, `Metric.IsFreeUniformlyProperlyDiscontinuous.disjoint_ball_smul`, `Metric.isFreeUniformlyProperlyDiscontinuous_multiplicativeInt_real`, `Metric.not_isUniformlyProper_const_real`.

**Literature-linked results**

- *theorem, close match* — Bornologicity of Lipschitz maps, coarse properness of uniformly proper maps, coarse map implication, and equivalence-relation properties of equivariant Lipschitz homotopy. (7 declarations; Roe 2003)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Finite Metric Extension Properties and the Rational Urysohn Space

`PaperLib.Topology.MetricSpace.Urysohn.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/Urysohn/Basic.lean) · 19 public theorems · 15 definitions · 848 lines

This module formalizes Katětov's one-point metric extension predicate, Urysohn's finite metric and rational metric extension properties, and the explicit inductive construction of the countable rational Urysohn metric space $\mathbb{U}_0$ (`Metric.RationalUrysohn`).

**Main declarations**

- `Metric.IsRationalMetric`: predicate asserting that all distances in a pseudometric space lie in the image of $\mathbb{Q}$ in $\mathbb{R}$.
- `Metric.IsOnePointMetricExt`: predicate asserting that a positive real-valued function on a metric space defines a valid one-point metric extension (a Katětov function).
- `Metric.HasFiniteMetricExtension`: Urysohn's finite metric extension property `(U)`, together with universe-polymorphic elimination `Metric.HasFiniteMetricExtension.exists_isometry_extend`.
- `Metric.HasFiniteRatMetricExtension`: the finite rational metric extension property, together with universe-polymorphic elimination `Metric.HasFiniteRatMetricExtension.exists_isometry_extend`.
- `Metric.hasFiniteMetricExtension_of_onePoint`, `Metric.hasFiniteRatMetricExtension_of_onePoint`: reduction of finite metric extensions to one-point Katětov extensions on finite subsets.
- `Metric.RationalUrysohn`: the countable rational Urysohn metric space $\mathbb{U}_0$ constructed on $\mathbb{N}$ by enumerating all finite rational Katětov extension tasks.
- `Metric.RationalUrysohn.isRationalMetric`, `Metric.RationalUrysohn.exists_onePoint_rat_ext`, `Metric.RationalUrysohn.hasFiniteRatMetricExtension`: rationality and finite rational extension properties of $\mathbb{U}_0$.

**Sources**: [Gromov, Lafontaine & Pansu 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Urysohn 1927](https://zbmath.org/?q=an:2582889), *Sur un espace métrique universel. I, II.*; [Katětov 1988](https://zbmath.org/?q=an:4046655), *On universal metric spaces*; [Vershik 1998](https://doi.org/10.1070/rm1998v053n05abeh000069), *The universal Urysohn space, Gromov metric triples and random metrics on the natural numbers*


### The Urysohn Universal Metric Space: Completion, Universality, and Uniqueness

`PaperLib.Topology.MetricSpace.Urysohn.Uniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/Urysohn/Uniqueness.lean) · 17 public theorems · 5 definitions · 806 lines

This module defines the Urysohn universal metric space $\mathbb{U}$ (`Metric.CompleteUrysohn`) as the metric completion of the countable rational Urysohn space $\mathbb{U}_0$ (`Metric.RationalUrysohn`), and establishes—unconditionally under standard Lean axioms—Urysohn's finite metric extension property `(U)`, ultrahomogeneity, isometric universality for all separable metric spaces, unboundedness, and uniqueness up to surjective isometry among nonempty complete separable metric spaces satisfying `(U)`.

**Main definitions**

- `Metric.CompleteUrysohn`: the Urysohn universal metric space $\mathbb{U}$, defined as `UniformSpace.Completion Metric.RationalUrysohn`.
- `Metric.CompleteUrysohn.coeRat`: the canonical isometric embedding $\mathbb{U}_0 \hookrightarrow \mathbb{U}$.
- `Metric.CompleteUrysohn.rationalSubset`: the countable dense image $\iota(\mathbb{U}_0)$ inside `Metric.CompleteUrysohn`.

**Main results**

- `Metric.CompleteUrysohn.isometry_coeRat`, `Metric.CompleteUrysohn.denseRange_coeRat`, `Metric.CompleteUrysohn.instNonempty`, `Metric.CompleteUrysohn.instSeparableSpace`, `Metric.CompleteUrysohn.instPolishSpace`: Polish metric space structure on $\mathbb{U}$.
- `Metric.CompleteUrysohn.exists_onePoint_ext`, `Metric.CompleteUrysohn.hasFiniteMetricExtension`: exact one-point Katětov extensions and Urysohn's finite metric extension property `(U)` in $\mathbb{U}$.
- `Metric.CompleteUrysohn.exists_isometry_of_separable`: isometric universality of $\mathbb{U}$ for all separable metric spaces in any universe.
- `Metric.CompleteUrysohn.exists_dist_gt`, `Metric.CompleteUrysohn.not_isBounded_univ`: unboundedness of $\mathbb{U}$.
- `Metric.CompleteUrysohn.exists_isometry_extend_of_finite`: ultrahomogeneity of $\mathbb{U}$: every isometry between finite subsets of $\mathbb{U}$ extends to a surjective autoisometry `CompleteUrysohn ≃ᵢ CompleteUrysohn`.
- `Metric.exists_isometryEquiv_completeUrysohn_of_hasFiniteMetricExtension`: Urysohn's uniqueness theorem: every nonempty complete separable metric space (in any universe) with the finite metric extension property is isometrically isomorphic to `Metric.CompleteUrysohn`.

**Sources**: [Gromov, Lafontaine & Pansu 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Urysohn 1927](https://zbmath.org/?q=an:2582889), *Sur un espace métrique universel. I, II.*; [Katětov 1988](https://zbmath.org/?q=an:4046655), *On universal metric spaces*; [Vershik 1998](https://doi.org/10.1070/rm1998v053n05abeh000069), *The universal Urysohn space, Gromov metric triples and random metrics on the natural numbers*


### The Universal Urysohn Metric Space and Katětov's Extension Theorem

`PaperLib.Topology.MetricSpace.UrysohnSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/UrysohnSpace/Basic.lean) · 16 public theorems · 4 definitions · 854 lines

This module constructs the complete separable universal Urysohn metric space `Metric.UrysohnSpace` as the metric completion `UniformSpace.Completion Metric.UrysohnSpaceQ` of Katětov's countable rational Urysohn space, and establishes its fundamental extension and universality properties:

1. **Real Katětov functions (`Metric.IsKatetov`)**: one-point metric extensions `f : A → ℝ` on a pseudometric space `(A, d)` satisfying `|f x - f y| ≤ dist x y` and `dist x y ≤ f x + f y` for all `x, y : A`.
2. **Complete separable Urysohn space (`Metric.UrysohnSpace`)**: defined as `UniformSpace.Completion Metric.UrysohnSpaceQ` with `MetricSpace`, `CompleteSpace`, `SeparableSpace`, `Nonempty`, and `Infinite` instances, together with the dense isometric embedding `Metric.urysohnSpaceQToUrysohn : UrysohnSpaceQ → UrysohnSpace`.
3. **Real one-point Katětov extension (`Metric.exists_katetov_extension_urysohnSpace`)**: every function `g : UrysohnSpace → ℝ` satisfying the Katětov inequalities on a finite subset `S : Finset UrysohnSpace` is realized as exact distances `dist u s = g s` (`s ∈ S`) by a point `u : UrysohnSpace`, proved by iterated rational Katětov approximation in `UrysohnSpaceQ` and completeness of `UrysohnSpace`.
4. **Isometric universality for all separable metric spaces**: every separable metric space `X : Type u` embeds isometrically into `UrysohnSpace` (`Metric.exists_isometry_urysohnSpace`), and any prescribed basepoint `b : X` may be sent to any prescribed point `u₀ : UrysohnSpace` (`Metric.exists_isometry_urysohnSpace_pointed`).
5. **Non-vacuity and sharpness witnesses**: realization of every nonnegative real distance in `UrysohnSpace`, triangle-violation obstructions, and positive/negative `Metric.IsKatetov` witnesses on `ℝ`.

**Main declarations**

- `Metric.IsKatetov`, `Metric.isKatetov_def`, `Metric.isKatetov_iff`, `Metric.IsKatetov.nonneg`, `Metric.IsKatetov.abs_sub_le`, `Metric.IsKatetov.dist_le_add`, `Metric.IsKatetov.le_add_dist`.
- `Metric.UrysohnSpace`, `Metric.urysohnSpaceQToUrysohn`, `Metric.isometry_urysohnSpaceQToUrysohn`, `Metric.dist_urysohnSpaceQToUrysohn`, `Metric.denseRange_urysohnSpaceQToUrysohn`, `Metric.instSeparableSpaceUrysohnSpace`, `Metric.instNonemptyUrysohnSpace`, `Metric.instInfiniteUrysohnSpace`.
- `Metric.exists_katetov_extension_urysohnSpace`.
- `Metric.exists_isometry_urysohnSpace_pointed`, `Metric.exists_isometry_urysohnSpace`.
- `Metric.exists_two_points_dist_urysohnSpace`, `Metric.not_exists_katetov_extension_of_triangle_gt`, `Metric.exists_triangle_obstruction_urysohnSpace`, `Metric.katetov_witnesses_on_real`.

**Sources**: [Gromov, Lafontaine & Pansu 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Urysohn 1927](https://zbmath.org/?q=an:2582889), *Sur un espace métrique universel. I, II.*; [Katětov 1988](https://zbmath.org/?q=an:4046655), *On universal metric spaces*


### Katětov's Rational Construction of the Urysohn Space

`PaperLib.Topology.MetricSpace.UrysohnSpace.Katetov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/UrysohnSpace/Katetov.lean) · 54 public theorems · 24 definitions · 1,015 lines

This module constructs Katětov's countable rational Urysohn space `Metric.UrysohnSpaceQ` via countable iteration of finitely supported rational Katětov extensions starting from `PEmpty`:

1. **Rational metric spaces (`Metric.RatMetricSpace`)**: a universe-polymorphic structure recording a `ℚ`-valued metric (`dist_self`, `dist_comm`, `dist_triangle`, `eq_of_dist_eq_zero`), with induced real `MetricSpace` via coercion `(· : ℝ)` (`Metric.RatMetricSpace.toMetricSpace`) and initial empty space `Metric.ratMetricSpacePEmpty`.
2. **Rational Katětov functions (`Metric.IsRatKatetov`, `Metric.IsFinRatKatetov`, `Metric.FinRatKatetov`)**: one-point metric extensions `f : A → ℚ` satisfying `|f x - f y| ≤ M.dist x y` and `M.dist x y ≤ f x + f y`, together with finite support `∃ S : Finset A, ∀ x : A, ∃ s ∈ S, f x = f s + M.dist x s`. We construct `Metric.FinRatKatetov.extend`, the support-independent supremum metric `Metric.FinRatKatetov.ratMetricSpace`, the isometric embedding `Metric.FinRatKatetov.emb`, the exact distance identity `dist f (emb M a) = f.1 a`, countability, and nonemptiness.
3. **Countable rational Urysohn space (`Metric.UrysohnSpaceQ`)**: iterated extension tower `Metric.USeq : ℕ → Type` from `USeq 0 = PEmpty` with isometric transition maps `Metric.USeqEmb` and direct-limit quotient `Metric.UrysohnSpaceQ`, equipped with `Metric.ratMetricSpaceUrysohnSpaceQ`, `MetricSpace`, `Countable`, and `Nonempty` instances, and satisfying `Metric.exists_rat_katetov_extension_urysohnSpaceQ`, `Metric.exists_rat_katetov_extension_urysohnSpaceQ_rat`, finite rational isometric universality, two-point rational realization, infiniteness, and triangle-violation obstructions.

**Main declarations**

- `Metric.RatMetricSpace`, `Metric.RatMetricSpace.dist_nonneg`, `Metric.RatMetricSpace.toMetricSpace`, `Metric.ratMetricSpacePEmpty`, `Metric.ratMetricSpaceRat`.
- `Metric.IsRatKatetov`, `Metric.isRatKatetov_def`, `Metric.isRatKatetov_iff`, `Metric.IsRatKatetov.nonneg`.
- `Metric.IsFinRatKatetov`, `Metric.isFinRatKatetov_def`, `Metric.isFinRatKatetov_iff`, `Metric.FinRatKatetov`.
- `Metric.FinRatKatetov.extend`, `Metric.FinRatKatetov.extend_apply`, `Metric.FinRatKatetov.ratMetricSpace`, `Metric.FinRatKatetov.dist_eq_fold`, `Metric.FinRatKatetov.emb`, `Metric.FinRatKatetov.dist_emb_right`, `Metric.FinRatKatetov.dist_emb_emb`, `Metric.FinRatKatetov.countable`, `Metric.FinRatKatetov.nonempty`.
- `Metric.USeq`, `Metric.USeqRatMetric`, `Metric.USeqEmb`, `Metric.USeqSetoid`, `Metric.UrysohnSpaceQ`, `Metric.ratMetricSpaceUrysohnSpaceQ`, `Metric.instMetricSpaceUrysohnSpaceQ`, `Metric.instCountableUrysohnSpaceQ`, `Metric.instNonemptyUrysohnSpaceQ`.
- `Metric.exists_rat_katetov_extension_urysohnSpaceQ_rat`, `Metric.exists_rat_katetov_extension_urysohnSpaceQ`, `Metric.exists_rat_isometry_on_finset_urysohnSpaceQ`, `Metric.exists_two_points_dist_urysohnSpaceQ`, `Metric.infinite_urysohnSpaceQ`, `Metric.not_exists_rat_katetov_extension_of_triangle_gt`.

**Sources**: [Gromov, Lafontaine & Pansu 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Katětov 1988](https://zbmath.org/?q=an:4046655), *On universal metric spaces*; [Urysohn 1927](https://zbmath.org/?q=an:2582889), *Sur un espace métrique universel. I, II.*


### Weak Metrics, Symmetrization, Topologies, and Log-Supremum Ratios

`PaperLib.Topology.MetricSpace.WeakMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/WeakMetric.lean) · 144 public theorems · 18 definitions · 1,400 lines

This module develops asymmetric weak metrics (`Metric.IsWeakMetric`, `Metric.IsAsymmetricWeakMetric`) on top of `QuasiUniformity.IsQuasiPseudometric`, their symmetrization `Metric.symmetrizeDist` and canonical `MetricSpace` (`Metric.symmetrizeMetricSpace`), the induced quasi-uniformity (`Metric.weakMetricUniformity`) and forward open-ball topology (`Metric.weakMetricTopology`), weak Cauchy sequences and weak completeness (`Metric.IsWeakCauchy`, `Metric.IsWeakComplete`), pairwise quasi-isometries and subset-localized rough equivalence (`Metric.ArePairwiseQuasiIsometricWith`, `Metric.ArePairwiseQuasiIsometric`, `Metric.AreRoughlyEquivalentOn`), and guarded logarithmic supremum ratio calculus (`Metric.ratioSet`, `Metric.supRatio`, `Metric.logSupRatio`, `Metric.symLogSupRatio`).

**Main declarations**

- `Metric.IsWeakMetric`, `Metric.IsAsymmetricWeakMetric`: asymmetric point-separating quasi-pseudometrics and strictly asymmetric weak metrics.
- `Metric.symmetrizeDist`, `Metric.symmetrizeMetricSpace`: symmetrized distance $\max(\delta(x, y), \delta(y, x))$ and its canonical `MetricSpace` structure.
- `Metric.weakMetricEntourageBase`, `Metric.weakMetricUniformity`, `Metric.weakMetricTopology`, `Metric.HaveEquivalentSmallBalls`: bridge from quasi-pseudometrics to `QuasiUniformity.preUniformityOfBase`, openness and convergence characterizations for `weakMetricTopology`, and equality of induced topologies under small-ball equivalence.
- `Metric.IsWeakCauchy`, `Metric.IsWeakComplete`: forward Cauchy sequences and weak completeness, equivalence with convergence in `weakMetricTopology`, and transfer under comparison bounds.
- `Metric.ArePairwiseQuasiIsometricWith`, `Metric.ArePairwiseQuasiIsometric`, `Metric.AreRoughlyEquivalentOn`: pairwise quasi-isometric equivalence, unbounded separation obstruction, and thick-set rough equivalence preserving divergence to infinity.
- `Metric.ratioSet`, `Metric.supRatio`, `Metric.logSupRatio`, `Metric.symLogSupRatio`: guarded supremum-ratio and logarithmic supremum-ratio calculus, submultiplicativity, triangle inequality, approximation and sequential-limit evaluation, scaling invariance, square-exponent halving, and multiplicative perturbation bounds.
- `Metric.asymmetricLinearWeakMetric`: concrete asymmetric weak metric witness on $\mathbb{R}$, complemented by positive and negative witnesses for weak metrics, completeness, and pairwise quasi-isometry.

**Literature-linked results**

- *theorem, exact match* — Quasi-pseudometric structure, dual premetric, and symmetrization symmetry/weak-metric properties. (6 declarations; Wilson 1931)

**Sources**: [Cobzaş 2012](https://doi.org/10.1007/978-3-0348-0478-3), *Functional Analysis in Asymmetric Normed Spaces*; [Wilson 1931](https://doi.org/10.2307/2371174), *On Quasi-Metric Spaces*


### Precompactness, Hereditary Precompactness, and Left K-Cauchy Sequences in Weak Metric Spaces

`PaperLib.Topology.MetricSpace.WeakPrecompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/WeakPrecompact.lean) · 23 public theorems · 5 definitions · 541 lines

This module develops precompactness (`Metric.IsWeakPrecompact`) and hereditary precompactness (`Metric.IsHereditarilyWeakPrecompact`) for binary distance functions and weak metrics (`Metric.IsWeakMetric`), the sum-symmetrized metric (`Metric.symmetrizeSumDist`, `Metric.symmetrizeSumMetricSpace`), and the Künzi--Mršević--Reilly--Vamanamurthy (1993) characterization of hereditary precompactness via left K-Cauchy subsequences (`Metric.isHereditarilyWeakPrecompact_iff_forall_seq_exists_isWeakCauchy`), all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Metric.IsWeakPrecompact`, `Metric.IsHereditarilyWeakPrecompact`: forward-ball precompactness and subspace-hereditary forward-ball precompactness for $\delta : X \to X \to \mathbb{R}$.
- `Metric.symmetrizeSumDist`, `Metric.symmetrizeSumMetricSpace`: sum symmetrization $\delta_s(x, y) = \delta(x, y) + \delta(y, x)$ and its canonical `MetricSpace` structure.

**Main results**

- `Metric.isWeakPrecompact_dist_iff_totallyBounded`, `Metric.isHereditarilyWeakPrecompact_dist_iff_totallyBounded`: equivalence with `TotallyBounded` for pseudometric spaces.
- `Metric.symmetrizeDist_le_symmetrizeSumDist`, `Metric.symmetrizeSumDist_le_two_mul_symmetrizeDist`: uniform equivalence of `symmetrizeSumDist` and `symmetrizeDist`.
- `Metric.IsHereditarilyWeakPrecompact.exists_subseq_isWeakCauchy`, `Metric.isHereditarilyWeakPrecompact_of_forall_seq_exists_isWeakCauchy`, `Metric.isHereditarilyWeakPrecompact_iff_forall_seq_exists_isWeakCauchy`: Künzi--Mršević--Reilly--Vamanamurthy Theorem 3: a premetric space is hereditarily weak-precompact iff every sequence admits a forward weak-Cauchy (left K-Cauchy) subsequence.
- `Metric.totallyBounded_symmetrizeSumMetricSpace`: if both $\delta$ and its dual $\delta^*$ are hereditarily weak-precompact, then $(X, \delta_s)$ is totally bounded.
- `Metric.IsHereditarilyWeakPrecompact.dual_of_forall_lt_imp_lt`, `Metric.IsHereditarilyWeakPrecompact.dual_of_le_mul`: sufficient symmetry conditions transferring hereditary weak precompactness from $\delta$ to its dual $\delta^*$.
- `Metric.isHereditarilyWeakPrecompact_Icc_real`, `Metric.exists_weakPrecompact_not_isHereditarilyWeakPrecompact`: non-vacuity on $[0, 1]$ and separation witness showing precompactness is not hereditary in general weak metric spaces.

**Sources**: Engelking 1989, *General Topology*


### Tricot Product Bounds, Homotheties, and Weak Tangents for Assouad Dimension

`PaperLib.Topology.MetricSpace.WeakTangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/WeakTangent.lean) · 35 public theorems · 6 definitions · 949 lines

This module proves Tricot's Hausdorff--upper-box product dimension inequality on metric spaces, develops homotheties (`Metric.IsHomothetyWith`, `Metric.IsHomothety`) and weak tangents (`Metric.IsWeakTangent`) on real normed spaces, and establishes the Furstenberg--K\"aenm\"aki--Ojala--Rossi--Mackay--Tyson variational characterization of Assouad dimension for nonempty compact subsets of finite-dimensional real normed spaces, all in Lean under standard Lean axioms.

**Main declarations**

- `Metric.dimH_prod_le_add_upperBoxDim`, `Metric.dimH_prod_Icc_le`.
- `Metric.IsHomothetyWith`, `Metric.IsHomothety`, `Metric.isHomothetyWith_def`, `Metric.isHomothetyWith_iff`, `Metric.isHomothety_def`, `Metric.isHomothety_iff`, `Metric.IsHomothety.id`, `Metric.IsHomothety.comp`, `Metric.IsHomothetyWith.exists_inv`, `Metric.IsHomothety.exists_inv`, `Metric.IsHomothetyWith.dist_eq`, `Metric.IsHomothety.dimH_image`, `Metric.IsHomothety.assouadDim_image`, `Metric.IsHomothety.isAssouadHomogeneous_image`.
- `Metric.IsWeakTangent`, `Metric.isWeakTangent_def`, `Metric.isWeakTangent_iff`, `Metric.IsWeakTangent.isCompact`, `Metric.IsWeakTangent.assouadDim_le`, `Metric.IsWeakTangent.dimH_le_assouadDim`.
- `Metric.isDoubling_of_finiteDimensional`, `Metric.exists_isWeakTangent_dimH_eq`, `Metric.assouadDim_eq_iSup_dimH_nonempty_weakTangent`, `Metric.assouadDim_eq_iSup_dimH_weakTangent`.
- `Metric.upperBoxDim_Icc`, `Metric.dimH_Icc_prod_Icc`, `Metric.not_isHomothety_neg_real`, `Metric.isWeakTangent_Icc_zero_one_closedBall`, `Metric.not_isWeakTangent_singleton_closedBall_real`.

**Literature-linked results**

- *theorem, exact match* — Tricot Hausdorff-upper-box product dimension inequality on metric spaces. (1 declaration; Tricot 1982)
- *theorem, exact match* — Upper bound dim_H(T) &lt;= dim_A(F) for every weak tangent, existence of an attaining weak tangent, and supremum characterization of Assouad dimension. (5 declarations; Käenmäki, Ojala & Rossi 2017)

**Sources**: [Fraser 2020](https://doi.org/10.1017/9781108778459), *Assouad Dimension and Fractal Geometry*; [Mackay & Tyson 2010](https://doi.org/10.1090/ulect/054), *Conformal Dimension*; [Tricot 1982](https://doi.org/10.1017/s0305004100059119), *Two definitions of fractional dimension*; [Käenmäki, Ojala & Rossi 2017](https://doi.org/10.1093/imrn/rnw336), *Rigidity of Quasisymmetric Mappings on Self-affine Carpets*


### Metric Complements and Well-Contained Sets in Pseudometric Spaces

`PaperLib.Topology.MetricSpace.WellContained` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/WellContained.lean) · 83 public theorems · 4 definitions · 783 lines

For a subset $S$ of a pseudometric space $(X, d)$, the *metric complement* (`Metric.metricCompl`) $$-S := \{x \in X \mid \exists \alpha > 0,\ \forall y \in S,\ \alpha \le d(x, y)\}$$ isolates the points separated from $S$ by a strictly positive uniform distance margin. Formulating $-S$ directly with an existential margin avoids any nonemptiness precondition on $S$ (giving $-\emptyset = X$), while agreeing with $\{x \in X \mid 0 < \mathrm{infDist}(x, S)\}$ whenever $S$ is nonempty. Classically, $-S = (\overline{S})^c = \mathrm{int}(S^c)$, so double complementation $-(-S) = \mathrm{int}(\overline{S})$ extracts the regular-open core of $\overline{S}$, triple complementation stabilizes on open sets ($-(-(-S)) = -S$), quadruple complementation stabilizes on all subsets ($-(-(-(-S))) = -(-S)$), and convexity restores exact involutivity $-(-S) = S$ for open convex subsets of real seminormed spaces.

**Main declarations**

- `Metric.metricCompl`, `Metric.metricCompl_def`, `Metric.mem_metricCompl_iff`, `Metric.metricCompl_eq_compl_closure`, `Metric.metricCompl_eq_interior_compl`, `Metric.mem_metricCompl_iff_exists_ball_subset_compl`, `Metric.mem_metricCompl_iff_exists_closedBall_subset_compl`, `Metric.mem_metricCompl_iff_infDist_pos`: metric complement $-S$ and topological, ball, and nonempty infimal-distance characterizations.
- `Metric.metricCompl_empty`, `Metric.metricCompl_univ`, `Metric.metricCompl_closure`, `Metric.metricCompl_anti`, `Metric.metricCompl_union`, `Metric.union_metricCompl_subset`, `Metric.dense_union_metricCompl`, `Metric.metricCompl_metricCompl_eq_interior_closure`, `IsOpen.metricCompl_metricCompl_metricCompl`, `Metric.metricCompl_metricCompl_metricCompl_metricCompl`: Boolean calculus, classical density of $S \cup (-S)$, and Kuratowski stabilization of iterated metric complements.
- `Metric.mem_metricCompl_iff_norm`, `Convex.metricCompl_metricCompl_eq_self`, `Bornology.IsBounded.metricCompl_nonempty`, `Metric.metricCompl_metricCompl_metricCompl_singleton_zero_ne`, `Metric.metricCompl_metricCompl_compl_singleton_zero_ne`, `Metric.union_metricCompl_ssubset_metricCompl_inter_real`: seminormed and normed space exactness, exterior witnesses for bounded sets, and sharpness counterexamples on $\mathbb{R}$.
- `Metric.IsWellContained`, `Metric.isWellContained_def`, `Metric.isWellContained_iff_exists_thickening_subset`, `Metric.isWellContained_iff_exists_forall_ball_subset`, `Metric.isWellContained_iff_exists_forall_closedBall_subset`, `Metric.isWellContained_iff_exists_cthickening_subset`, `Metric.isWellContained_iff_exists_infDist_le_subset`, `Metric.isWellContained_iff_compl_separation`: well-containedness $K \Subset S$ and uniform neighborhood and separation characterizations.
- `Metric.IsWellContained.closure_subset_interior`, `Metric.isWellContained_closure_left`, `Metric.isWellContained_interior_right`, `Metric.union_isWellContained_iff`, `Metric.isWellContained_inter_iff`, `Set.Finite.biUnion_isWellContained_iff`, `Set.Finite.isWellContained_biInter_iff`, `IsCompact.isWellContained_of_subset_open`, `IsCompact.isWellContained_iff_subset_interior`, `Metric.closedBall_isWellContained_ball`, `Metric.ball_isWellContained_ball`, `LipschitzWith.isWellContained_preimage`: permanence laws, compactness equivalence, concentric ball inclusions, and Lipschitz pullbacks.
- `Metric.closedBall_zero_one_isWellContained_ball_two_lp_two`, `Metric.not_isCompact_closedBall_zero_one_lp_two`, `Metric.planarHorizontalAxis`, `Metric.planarHyperbolicStrip`, `Metric.closure_planarHorizontalAxis_subset_interior_planarHyperbolicStrip`, `Metric.not_isWellContained_planarHorizontalAxis_planarHyperbolicStrip`: infinite-dimensional Hilbert-space positive non-compact witness in $\ell^2(\mathbb{N}, \mathbb{R})$ and planar Euclidean closed-axis-in-hyperbolic-strip negative witness in $\mathbb{R}^2$.

**Literature-linked results**

- *theorem, exact match* — Identification of the metric complement with (closure S)^c and interior(S^c), openness, infDist > 0 criterion, and double/triple complement identities. (6 declarations; Bishop & Bridges 1985)

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*


### Wilson Semimetrics and the Condition II Semimetric Metrization Theorem

`PaperLib.Topology.MetricSpace.WilsonSemimetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricSpace/WilsonSemimetric.lean) · 45 public theorems · 4 definitions · 690 lines

This module develops W. A. Wilson's (1931) Condition II semimetrics (`PaperLib.Metric.IsWilsonSemimetric`), the pointwise-regularity equivalence (`PaperLib.Metric.isWilsonSemimetric_iff_pointwise`), bridges from regular semimetrics (`PaperLib.Metric.IsRegularSemimetric.isWilsonSemimetric`) and uniform equivalence (`PaperLib.Metric.AreUniformlyEquiv.isWilsonSemimetric`), the open-ball interior operator (`PaperLib.Metric.ballInterior`) and its exact identification with the topological interior in `Metric.semimetricTopology` (`PaperLib.Metric.IsWilsonSemimetric.ballInterior_eq_interior`), the canonical strong development (`PaperLib.Metric.wilsonCover`, `PaperLib.Metric.IsWilsonSemimetric.isStrongDevelopment_wilsonCover`), Wilson's semimetric metrization theorem (`PaperLib.Metric.IsWilsonSemimetric.metrizableSpace_semimetricTopology`, `PaperLib.Metric.IsWilsonSemimetric.exists_metricSpace_homeomorph`), and concrete positive and sharpness witnesses on `ℝ` (`PaperLib.Metric.isWilsonSemimetric_hubSemimetric`, `PaperLib.Metric.nonWilsonSemimetric`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Metric.IsWilsonSemimetric`: Wilson's Condition II semimetric predicate.
- `PaperLib.Metric.ballInterior`: open-ball interior operator $\mathrm{int}_c(S)$.
- `PaperLib.Metric.wilsonCover`: the $n$-th canonical Wilson open cover $\mathcal{U}_n^{(c)}$ of $(X, \sigma_c)$.
- `PaperLib.Metric.nonWilsonSemimetric`: explicit semimetric on `ℝ` failing Wilson's Condition II.

**Main results**

- `PaperLib.Metric.isWilsonSemimetric_iff_pointwise`: pointwise-triangle characterization of Wilson semimetrics.
- `PaperLib.Metric.IsRegularSemimetric.isWilsonSemimetric`, `PaperLib.Metric.isWilsonSemimetric_dist`, `PaperLib.Metric.AreUniformlyEquiv.isWilsonSemimetric`, `PaperLib.Metric.AreUniformlyEquiv.isWilsonSemimetric_iff`, `PaperLib.Metric.IsWilsonSemimetric.scale`, `PaperLib.Metric.IsWilsonSemimetric.rpow`: regular-semimetric bridge, uniform-equivalence invariance, and algebraic closure.
- `PaperLib.Metric.IsSemimetric.t1Space_semimetricTopology`, `PaperLib.Metric.IsWilsonSemimetric.isOpen_ballInterior`, `PaperLib.Metric.IsWilsonSemimetric.ballInterior_eq_interior`, `PaperLib.Metric.mem_nhds_semimetricTopology_iff_of_isWilsonSemimetric`, `PaperLib.Metric.tendsto_semimetricTopology_iff_of_isWilsonSemimetric`, `PaperLib.Metric.IsWilsonSemimetric.t2Space_semimetricTopology`: open-ball interior exactness, neighborhood basis, filter convergence, and $T_1$/$T_2$ separation in `Metric.semimetricTopology`.
- `PaperLib.Metric.IsWilsonSemimetric.isOpenCover_wilsonCover`, `PaperLib.Metric.IsWilsonSemimetric.isStrongDevelopment_wilsonCover`, `PaperLib.Metric.IsWilsonSemimetric.t3Space_semimetricTopology`, `PaperLib.Metric.IsWilsonSemimetric.normalSpace_semimetricTopology`, `PaperLib.Metric.IsWilsonSemimetric.metrizableSpace_semimetricTopology`, `PaperLib.Metric.IsWilsonSemimetric.exists_metricSpace_topologicalSpace_eq`, `PaperLib.Metric.IsWilsonSemimetric.exists_metricSpace_homeomorph`: canonical strong development and Wilson's Condition II semimetric metrization theorem.
- `PaperLib.Metric.isWilsonSemimetric_hubSemimetric`, `PaperLib.Metric.t2Space_semimetricTopology_hubSemimetric`, `PaperLib.Metric.metrizableSpace_semimetricTopology_hubSemimetric`, `PaperLib.Metric.isSemimetric_nonWilsonSemimetric`, `PaperLib.Metric.t1Space_semimetricTopology_nonWilsonSemimetric`, `PaperLib.Metric.not_isWilsonSemimetric_nonWilsonSemimetric`, `PaperLib.Metric.not_t2Space_semimetricTopology_nonWilsonSemimetric`, `PaperLib.Metric.not_metrizableSpace_semimetricTopology_nonWilsonSemimetric`: strict separation of `PaperLib.Metric.IsWilsonSemimetric` from `Metric.IsRegularSemimetric` and from `Metric.IsSemimetric` on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Pointwise-regularity equivalence, implication from regular semimetrics, open-ball neighborhood basis, T2 separation, and strong development theorem. (7 declarations; Wilson 1931)

**Sources**: Engelking 1989, *General Topology*; [Wilson 1931](https://doi.org/10.2307/2370790), *On Semi-Metric Spaces*


