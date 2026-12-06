# Convex — VenkovMcMullenFdn – ZonotopeVolume

Area `PaperLib.Geometry.Convex` of DeepMind's PaperLib: 481 modules, 14,891 public theorems, 2,325 definitions. This file is part 7 of 7 (20 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `VenkovMcMullenFdn/SymmetryBelts` | 16 | Symmetry Belts |
| `VolumeProduct` | 24 | Mahler Volume Product, Projective-Polarity Shifts, and Polar Continuity |
| `VolumeProductExt` | 16 | The Mahler–Santaló Volume Product and Planar Blaschke–Santaló Witnesses |
| `VolumeRatio` | 32 | Volume Ratio and Outer Volume Ratio of Convex Bodies |
| `WeakEpsilonNet` | 8 | Bárány's Selection Lemma, Weak $\varepsilon$-Nets, and Quantitative Ellipsoid/Diameter Variants |
| `ZeroOnePolytope` | 20 | Zero-One Polytopes and Linear Inequality Systems |
| `ZhangEquality` | 13 | Equality Characterizations in Zhang's Inequality |
| `Zonoid/AffineZonoid` | 76 | Bundled Affine Segments, General Zonotopes, and Affine Zonoids |
| `Zonoid/Basic` | 46 | Origin-Symmetric Zonotopes, Zonoids, and Hlawka's Inequality |
| `Zonoid/CosineTransform` | 41 | Spherical Cosine Transforms, Random Zonoids, and Isometric $L_1$ Embeddings |
| `Zonoid/EllipsoidSandwich` | 40 | Origin-Centered Ellipsoids, Geometric Banach–Mazur Distance, and Subgroup Ellipsoid Averaging |
| `Zonoid/IntersectionBody` | 52 | Lutwak and Gardner–Zhang Intersection Bodies and Koldobsky's Theorem |
| `Zonoid/KoldobskyIntersection` | 12 | Koldobsky's Fourier Characterization of Intersection Bodies |
| `Zonoid/LowDimIntersection` | 6 | Intersection Bodies in Low Dimensions and Ellipsoids |
| `Zonoid/MixedVolume` | 22 | Mixed Volumes of Segments and the Shephard–McMullen Zonotope Volume Formula |
| `Zonoid/SphereAverage` | 25 | Uniform Sphere Cosine Transform and Support-Function Ball Inclusion Bounds |
| `Zonoid/Volume` | 14 | Volumes of Zonotopes and Curve Zonoids |
| `Zonotope` | 86 | Polytopes, Zonotopes, and Exposed Faces |
| `ZonotopeVertex` | 21 | Extreme-Point and Supporting-Hyperplane Characterizations of Zonotopes |
| `ZonotopeVolume` | 5 | Lebesgue Volume of Zonotopes |

### Symmetry Belts

`PaperLib.Geometry.Convex.VenkovMcMullenFdn.SymmetryBelts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/VenkovMcMullenFdn/SymmetryBelts.lean) · 16 public theorems · 14 definitions · 955 lines

**Public declarations** (extracted from source; the module docstring lists none)

`reflectPoint`, `IsConvexPolytope`, `IsFullDimPolytope`, `IsConvexPolytope.isCompact`, `IsConvexPolytope.convex`, `IsCentrallySymmetricAt`, `IsCentrallySymmetric`, `existsUnique_isCentrallySymmetricAt`, `isCentrallySymmetricAt_mem_interior`, `IsSupportingHyperplane`, `exposedFace`, `IsProperExposedFace`, `IsFacet`, `IsRidge`, `IsProperExposedFace.isConvexPolytope`, `IsProperExposedFace.disjoint_interior`, `IsFacet.vectorSpan_eq_orthogonal`, `IsFacet.reflect`, `IsFacet.reflect_ne_self`, `finite_properExposedFaces`, `parallelBelt`, `HasCentrallySymmetricFacets`, `SatisfiesBeltCondition`, `SatisfiesVenkovMcMullenConditions`, `IsRidge.exists_two_nonparallel_facets`, `parallelBelt_finite`, `parallelBelt_ncard_even_ge_four`, `parallelBelt_ncard_eq_four_or_six_iff`, `parallelBelt_eq_facets_of_finrank_two`, `satisfiesVenkovMcMullenConditions_translate`

**Literature-linked results**

- *theorem, exact match* — Wave-C textbook foundation module (SymmetryBelts): Convex Polytopes, Centrally Symmetric Facets, and 4/6-Edge Belts (954 lines, 16 verified public declarations, standard Lean axioms only). (16 declarations; source)

**Sources**: source


### Mahler Volume Product, Projective-Polarity Shifts, and Polar Continuity

`PaperLib.Geometry.Convex.VolumeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/VolumeProduct.lean) · 24 public theorems · 2 definitions · 754 lines

This module develops foundational convex-geometric infrastructure for the Mahler volume product, the projective-polarity shift map and its exact Jacobian/integral formula, and Hausdorff-metric continuity of translation and polarity on origin-interior convex bodies:

- **Polar volume product (`Convex.polarVolumeProduct`)**: on a finite-dimensional real inner product space $E$ with canonical Lebesgue measure, $P(K) = |K| \cdot |K^\circ|$. We establish nonnegativity, strict positivity for origin-interior convex bodies, polarity invariance $P(K^\circ) = P(K)$, adjoint equivariance of one-sided polars under invertible linear maps $(T(S))^\circ = (T^{-1})^*(S^\circ)$, full $\mathrm{GL}(E)$-invariance $P(T(K)) = P(K)$, nonzero dilation invariance, and reflection invariance.
- **Projective-polarity shift map (`Convex.polarShiftMap`)**: $\Phi_v(z) = (1 + \langle v, z\rangle)^{-1} z$. For an origin-interior convex body $A$ and $-v \in \mathrm{int}(A)$, we prove the interior positivity characterization $-v \in \mathrm{int}(A) \iff \forall z \in A^\circ,\; 1 + \langle v, z\rangle > 0$, exact image identities $\Phi_v(A^\circ) = (v + A)^\circ$ and $\Phi_\xi(K) = (\xi + K^\circ)^\circ$, injectivity on $\{z \mid 1 + \langle v, z\rangle > 0\}$, the exact Fréchet derivative and Jacobian determinant $\det D\Phi_v(z) = (1 + \langle v, z\rangle)^{-(\dim E + 1)}$ (valid in all finite dimensions, including $\dim E = 0$), and the exact translated polar volume integral formula $|(v + A)^\circ| = \int_{A^\circ} (1 + \langle v, z\rangle)^{-(\dim E + 1)}\,\mathrm{d}z$.
- **Hausdorff-metric continuity**: continuity of translation $x \mapsto x + K$, openness of the locus $\{K \mid 0 \in \mathrm{int}(K)\}$ in `ConvexBody E`, and continuity of polarity $K \mapsto K^\circ$ on this open subtype.
- **Concrete non-vacuity witnesses**: exact computation on $\mathbb{R}$ showing $P(\overline{B}(0, 1)) = 4$.

**Main declarations**

- `Convex.polarVolumeProduct`, `Convex.polarVolumeProduct_def`, `Convex.polarVolumeProduct_nonneg`, `Convex.volumeReal_pos_of_zero_mem_interior`, `Convex.polarVolumeProduct_pos_of_zero_mem_interior`, `Convex.polarVolumeProduct_oneSidedPolar`, `InnerProductSpace.oneSidedPolar_image_linearEquiv`, `Convex.polarVolumeProduct_image_linearEquiv`, `Convex.polarVolumeProduct_smul`, `Convex.polarVolumeProduct_neg`
- `Convex.polarShiftMap`, `Convex.polarShiftMap_def`, `Convex.neg_mem_interior_iff_forall_one_add_inner_pos`, `Convex.zero_mem_interior_vadd_iff`, `Convex.polarShiftMap_image_oneSidedPolar`, `Convex.polarShiftMap_image_coe`, `Convex.injOn_polarShiftMap`, `Convex.hasFDerivAt_polarShiftMap`, `Convex.det_fderiv_polarShiftMap`, `Convex.volumeReal_oneSidedPolar_vadd_eq_integral`
- `ConvexBody.continuous_vadd_left`, `ConvexBody.isOpen_zero_mem_interior`, `ConvexBody.continuous_polarBody_subtype`
- `Convex.polarVolumeProduct_closedBall_real_one`

**Sources**: [Meyer & Pajor 1990](https://doi.org/10.1007/bf01199119), *On the Blaschke-Santaló inequality*; [Bourgain & Milman 1987](https://doi.org/10.1007/bf01388911), *New volume ratio properties for convex symmetric bodies in R^n*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*


### The Mahler–Santaló Volume Product and Planar Blaschke–Santaló Witnesses

`PaperLib.Geometry.Convex.VolumeProductExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/VolumeProductExt.lean) · 16 public theorems · 1 definitions · 444 lines

This module defines the **Mahler–Santaló volume product** $\mathcal{P}(K) = \mathrm{vol}(K) \cdot \mathrm{vol}(K^\circ)$ for convex bodies $K \subseteq E$ with $0 \in \mathrm{int}(K)$ in a finite-dimensional real inner product space $E$, develops its $\mathrm{GL}(E)$-invariance and Steiner monotonicity API on top of `PaperLib.Geometry.AffineIsoperimetric.BlaschkeSantalo`, and packages the dimension-$n$ and planar (`π ^ 2`) Blaschke–Santaló inequalities together with positive equality witnesses and a sharpness counterexample showing that origin symmetry cannot be omitted. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ConvexBody.volumeProduct`: the Mahler–Santaló volume product $\mathcal{P}(K) = \mathrm{vol}(K) \cdot \mathrm{vol}(K^\circ)$ of a convex body $K$ containing $0$ in its interior.

**Main results**

- `ConvexBody.volumeProduct_def`, `ConvexBody.volumeProduct_nonneg`, `ConvexBody.volumeProduct_pos`, `ConvexBody.volumeProduct_polarBody`, `ConvexBody.volumeProduct_closedBall`, `ConvexBody.volumeProduct_map_linearEquiv`, `ConvexBody.volumeProduct_map_continuousLinearEquiv`, `ConvexBody.volumeProduct_centeredEllipsoid`: positivity, polar duality, centered-ball invariance, full $\mathrm{GL}(E)$-invariance, and constant value on centered ellipsoids.
- `ConvexBody.volumeProduct_le_volumeProduct_steinerSymmetral`, `ConvexBody.volumeProduct_le_volumeProduct_iteratedSteinerSymmetral`: Steiner symmetrization monotonicity for origin-symmetric convex bodies.
- `ConvexBody.volumeProduct_le_volume_unitBall_sq`, `ConvexBody.volumeProduct_le_volume_unitBall_sq_fin`, `ConvexBody.volumeProduct_le_pi_sq_finTwo`: general, $n$-dimensional, and planar (`π ^ 2`) Blaschke–Santaló inequalities.
- `ConvexBody.volumeProduct_unitBall_finTwo`, `ConvexBody.exists_centeredEllipsoid_volumeProduct_eq_pi_sq_finTwo`, `ConvexBody.exists_not_isOriginSymmetric_pi_sq_lt_volumeProduct_finTwo`: planar equality witnesses (unit disk and non-circular ellipse) and a shifted-disk sharpness counterexample showing that origin symmetry cannot be omitted.

**Sources**: [Meyer & Pajor 1990](https://doi.org/10.1007/bf01199119), *On the Blaschke-Santaló inequality*; [Lutwak & Zhang 1997](https://doi.org/10.4310/jdg/1214460036), *Blaschke-Santaló inequalities*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*


### Volume Ratio and Outer Volume Ratio of Convex Bodies

`PaperLib.Geometry.Convex.VolumeRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/VolumeRatio.lean) · 32 public theorems · 5 definitions · 707 lines

Flags: 3 formalization caveats

This module defines the **volume ratio** (`ConvexBody.volumeRatio`, $\mathrm{vr}(K)$) and **outer volume ratio** (`ConvexBody.outerVolumeRatio`, $\mathrm{ovr}(K)$) of convex bodies $K \subset \mathbb{R}^n$ (`ConvexBody (EuclideanSpace ℝ (Fin n))`), via the supremum volume of inscribed ellipsoids (`ConvexBody.johnEllipsoidVolume`) and the infimum volume of circumscribed ellipsoids (`ConvexBody.lownerEllipsoidVolume`).

**Main declarations**

- `ConvexBody.johnEllipsoidVolume`, `ConvexBody.johnEllipsoidVolume_def`, `ConvexBody.johnEllipsoidVolume_eq_of_isJohnEllipsoid`, `ConvexBody.johnEllipsoidVolume_pos`, `ConvexBody.johnEllipsoidVolume_le_volumeReal`.
- `ConvexBody.lownerEllipsoidVolume`, `ConvexBody.lownerEllipsoidVolume_def`, `ConvexBody.lownerEllipsoidVolume_eq_of_isLownerEllipsoid`, `ConvexBody.lownerEllipsoidVolume_pos`, `ConvexBody.lownerEllipsoidVolume_le_of_le`, `ConvexBody.volumeReal_le_lownerEllipsoidVolume`.
- `ConvexBody.volumeRatio`, `ConvexBody.volumeRatio_def`, `ConvexBody.volumeRatio_eq_of_isJohnEllipsoid`, `ConvexBody.volumeRatio_nonneg`, `ConvexBody.one_le_volumeRatio`, `ConvexBody.volumeRatio_le_of_le`, `ConvexBody.volumeRatio_ellipsoid_eq_one`, `ConvexBody.volumeRatio_closedBall`, `ConvexBody.volumeRatio_mapAffine`.
- `ConvexBody.outerVolumeRatio`, `ConvexBody.outerVolumeRatio_def`, `ConvexBody.outerVolumeRatio_eq_of_isLownerEllipsoid`, `ConvexBody.outerVolumeRatio_nonneg`, `ConvexBody.one_le_outerVolumeRatio`, `ConvexBody.outerVolumeRatio_le_of_le`, `ConvexBody.outerVolumeRatio_ellipsoid_eq_one`, `ConvexBody.outerVolumeRatio_closedBall`, `ConvexBody.outerVolumeRatio_mapAffine`.
- `ConvexBody.volumeRatio_le_outerVolumeRatio_polarBody`: Blaschke--Santaló comparison $\mathrm{vr}(K) \le \mathrm{ovr}(K^\circ)$ for origin-symmetric bodies with $0 \in \mathrm{int}(K)$.
- Non-vacuity and strictness witnesses: `ConvexBody.exists_one_lt_volumeRatio_fin_two`.

**Sources**: [Ball 1991](https://doi.org/10.1112/jlms/s2-44.2.351), *Volume Ratios and a Reverse Isoperimetric Inequality*; [Ball 1997](https://doi.org/10.1017/9781009701853.002), *An Elementary Introduction to Modern Convex Geometry*; [John 2014](https://doi.org/10.1007/978-3-0348-0439-4_9), *Extremum Problems with Inequalities as Subsidiary Conditions*; [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Milman & Pajor 2006](https://doi.org/10.1007/bfb0090049), *Isotropic position and inertia ellipsoids and zonoids of the unit ball of a normed n-dimensional space*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*


### Bárány's Selection Lemma, Weak $\varepsilon$-Nets, and Quantitative Ellipsoid/Diameter Variants

`PaperLib.Geometry.Convex.WeakEpsilonNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/WeakEpsilonNet.lean) · 8 public theorems · 0 definitions · 1,220 lines

This module formalizes Bárány's first selection lemma, the Alon–Bárány–Füredi–Kleitman (1992) weak $\varepsilon$-net theorem for convex sets, the positive-definite parametrization of Euclidean ellipsoids with Minkowski's determinant concavity, and the quantitative weak $\varepsilon$-net theorems for ellipsoids of prescribed volume (Jung–Naszódi 2022) and convex sets of prescribed diameter (Soberón 2016).

**Main declarations**

- **Bárány's first selection lemma**: `Convex.barany_first_selection` proves that every finite family `p : Fin m → E` (`1 ≤ m`) in a `D`-dimensional real vector space has a point `q ∈ convexHull ℝ (Set.range p)` lying in the convex hulls of at least `((m - 1) / (D + 1) + 1).choose (D + 1)` index `(D + 1)`-subsets.
- **Classical weak $\varepsilon$-net theorem for points**: `Convex.exists_weak_eps_net_points` constructs a transversal `T` of size bounded solely by `D` and `ε` inside `convexHull ℝ P` meeting every convex set of total weight at least `ε`.
- **Positive-definite ellipsoid parametrization and Minkowski determinant concavity**: `Convex.det_posDef_convexCombo_ge` establishes that convex combinations of real positive-definite `d × d` matrices (`1 ≤ d`) of determinant at least `c > 0` remain positive definite with determinant at least `c`; `Convex.isEllipsoid_iff_exists_posDef` characterizes Euclidean ellipsoids as translates of positive-definite linear images of the unit closed ball together with the exact volume formula `volume E = ENNReal.ofReal Q.det * volume (Metric.closedBall 0 1)`.
- **Quantitative weak $\varepsilon$-net theorem for ellipsoids**: `Convex.exists_weak_eps_net_ellipsoid` constructs a finite family of volume-`v` ellipsoids of cardinality bounded solely by `d` and `ε` piercing (by inclusion) every convex set in a finite family containing weight at least `ε` of volume-`v` ellipsoids.
- **Quantitative weak $\varepsilon$-net theorem for diameter**: `Convex.exists_weak_eps_net_diameter` constructs a finite family of convex sets (segments) of diameter at least `v / (2 * √d)` piercing (by inclusion) every convex set in a finite family containing weight at least `ε` of convex sets of diameter at least `v`.
- **Concrete witnesses**: `Convex.exists_weak_eps_net_points_real_witness` and `Convex.det_posDef_convexCombo_ge_finTwo_witness` certify intended-domain inhabitation.

**Sources**: [Alon, Bárány, Füredi & Kleitman 1992](https://doi.org/10.1017/s0963548300000225), *Point Selections and Weak ε-Nets for Convex Hulls*; [Bárány 1982](https://doi.org/10.1016/0012-365x(82)90115-7), *A generalization of Carathéodory's theorem*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*


### Zero-One Polytopes and Linear Inequality Systems

`PaperLib.Geometry.Convex.ZeroOnePolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/ZeroOnePolytope.lean) · 20 public theorems · 5 definitions · 310 lines

A compact convex polytope $P \subseteq \mathbb{R}^\iota$ is a **0/1 polytope** if every extreme point of $P$ has all coordinates in $\{0, 1\}$. Every 0/1 polytope is contained in the unit hypercube $[0, 1]^\iota$, and conversely every binary vector lying in a subset of $[0, 1]^\iota$ is an extreme point of that subset. Consequently, the extreme points of a 0/1 polytope $P$ are precisely its binary points $P \cap \{0, 1\}^\iota$, in bijection with Boolean vectors $b : \iota \to \mathrm{Bool}$ whose 0/1 embedding belongs to $P$.

**Main definitions**

- `PaperLib.IsZeroOneVec`: vectors in $\mathbb{R}^\iota$ with every coordinate equal to $0$ or $1$.
- `PaperLib.zeroOnePoint`: embedding $(\iota \to \mathrm{Bool}) \to (\iota \to \mathbb{R})$ mapping `false` to $0$ and `true` to $1$.
- `PaperLib.unitCube`: the unit hypercube $[0, 1]^\iota \subseteq \mathbb{R}^\iota$.
- `PaperLib.IsZeroOnePolytope`: a compact convex polytope (`Cslib.Polyhedra.IsPolytope`) all of whose extreme points satisfy `IsZeroOneVec`.
- `PaperLib.linearPolyhedron`: the solution set $\{x \in \mathbb{R}^n \mid A x \le b\}$ of a rational linear inequality system.

**Main results**

- `PaperLib.mem_extremePoints_of_subset_unitCube`: every 0/1 point in a subset of $[0, 1]^\iota$ is an extreme point of that subset.
- `PaperLib.IsZeroOnePolytope.subset_unitCube`: every 0/1 polytope is contained in $[0, 1]^\iota$.
- `PaperLib.IsZeroOnePolytope.extremePoints_eq`: for a 0/1 polytope $P$, `P.extremePoints ℝ = {x ∈ P | IsZeroOneVec x}`.
- `PaperLib.IsZeroOnePolytope.ncard_extremePoints_eq_card_filter`: the number of vertices `Nat.card (P.extremePoints ℝ)` of a 0/1 polytope equals the number of Boolean vectors whose `zeroOnePoint` lies in $P$.
- `PaperLib.isPolytope_linearPolyhedron_of_isBounded`: every bounded rational linear polyhedron in $\mathbb{R}^n$ is a compact convex polytope (`Cslib.Polyhedra.IsPolytope`).

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*


### Equality Characterizations in Zhang's Inequality

`PaperLib.Geometry.Convex.ZhangEquality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/ZhangEquality.lean) · 13 public theorems · 1 definitions · 1,472 lines

Equality characterizations for Zhang's projection-volume inequality (1991) and its planar two-chord determinant bound, together with concrete benchmarks and sharpness witnesses:

- **Planar four-point determinant equality** (`Convex.eq_convexHull_and_triangle_or_quad_of_volumeReal_eq_half_areaForm`, `Convex.eq_diagonal_sub_of_quad_volumeReal_eq`): when a planar full-dimensional convex body `K` attains `volume.real K = 2⁻¹ * |o.areaForm (p₃ - p₁) (p₄ - p₂)|` on `p₁, p₂, p₃, p₄ ∈ K`, `K = convexHull ℝ {p₁, p₂, p₃, p₄}` is either a triangle (`IsSimplex K`) or a convex quadrilateral with intersecting open diagonals `[p₁, p₃]` and `[p₂, p₄]` and extreme points `{p₁, p₂, p₃, p₄}`.
- **General-dimension Steiner bipyramid and polytope vertex-count characterization** (`Convex.steinerSymmetral_eq_bipyramid_of_zhang_eq`, `Convex.subsingleton_fiber_of_steinerSymmetral_eq_bipyramid`, `Convex.isPolytope_and_ncard_extremePoints_le_add_two_of_zhang_eq`): equality in `Convex.zhang_inequality_sub` forces `Set.steinerSymmetral (a - b) K` to equal the symmetric bipyramid over `PaperLib.Convex.hyperplaneProj (a - b) K`; whenever `orthShadow (a - b) K` is a polytope with `m` extreme points, `K` is a polytope with at most `m + 2` extreme points (in particular `≤ 5` over a triangle and `≤ 6` over a quadrilateral).
- **Concrete benchmarks and sharpness witnesses**: exact equality on `TauCeti.fullSimplex 2`, `Convex.symmUnitCube 2`, and `TauCeti.fullSimplex 3`; strict inequality on `Metric.closedBall 0 1` in `ℝ²`; necessity of `u ∈ K - K` and nonempty interior.

**Main declarations**

- `Convex.eq_convexHull_and_triangle_or_quad_of_volumeReal_eq_half_areaForm`, `Convex.eq_diagonal_sub_of_quad_volumeReal_eq`.
- `Convex.steinerSymmetral_eq_bipyramid_of_zhang_eq`, `Convex.subsingleton_fiber_of_steinerSymmetral_eq_bipyramid`, `Convex.isPolytope_and_ncard_extremePoints_le_add_two_of_zhang_eq`, `Convex.isPolytope_and_ncard_extremePoints_le_five_of_zhang_eq_triangle`, `Convex.isPolytope_and_ncard_extremePoints_le_six_of_zhang_eq_quad`.
- `Convex.two_inv_mul_abs_areaForm_eq_volumeReal_fullSimplex_two`, `Convex.two_inv_mul_abs_areaForm_eq_volumeReal_symmUnitCube_two`, `Convex.zhang_inequality_sub_eq_fullSimplex_three`, `Convex.zhang_inequality_strict_closedBall_two`, `Convex.exists_not_mem_sub_violating_zhang_inequality`, `Convex.exists_empty_interior_eq_not_isSimplex_not_diag`.

**Sources**: [Zhang 1991](https://doi.org/10.1007/bf00182294), *Restricted chord projection and affine inequalities*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*


### Bundled Affine Segments, General Zonotopes, and Affine Zonoids

`PaperLib.Geometry.Convex.Zonoid.AffineZonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/AffineZonoid.lean) · 76 public theorems · 11 definitions · 984 lines

This module develops the convex-body theory of closed line segments, origin-anchored bundled zonotopes, general affine zonotopes (finite Minkowski sums of line segments), and affine zonoids (Hausdorff limits of sequences of general zonotopes) in real topological and normed vector spaces, bridging to the origin-symmetric zonoid theory in `PaperLib.Geometry.Convex.Zonoid.Basic`:

- **Bundled segments and zonotopes** (`ConvexBody.segment`, `ConvexBody.zonotope`): algebraic, translation, dilation, negation, continuous-linear-map, and support-function calculus in real topological vector spaces, bridging `Convex.zonotope` with finite Minkowski sums of origin segments `∑ i ∈ s, segment 0 (v i)`.
- **Zonotope predicates** (`ConvexBody.IsZonotope`, `Convex.IsZonotope`): equivalence between set-level and body-level Minkowski sums of segments, characterization as translates `t +ᵥ zonotope Finset.univ a`, polytope property (`Convex.IsPolytope`), permanence under Minkowski sums, arbitrary real scalar multiplication, negation, translation, and continuous linear maps, central symmetry, and inclusion of `ConvexBody.originSegment` and `ConvexBody.symmZonotope`.
- **Affine zonoid predicates** (`ConvexBody.IsAffineZonoid`, `Convex.IsAffineZonoid`): equivalence with Hausdorff topological closure of zonotopes, closedness of the affine zonoid cone, inclusion of origin-symmetric zonoids (`ConvexBody.IsZonoid.isAffineZonoid`), Hausdorff continuity of continuous linear maps (`ConvexBody.continuous_map`, using `ConvexBody.dist_map_le`), permanence under Minkowski operations and continuous linear maps, and central symmetry in finite-dimensional real normed spaces.
- **Low-dimensional classification and separation witnesses**: every convex body in `EuclideanSpace ℝ (Fin 1)` is a segment and hence a zonotope (`ConvexBody.isZonotope_of_fin_one`); in `EuclideanSpace ℝ (Fin 2)`, the standard right triangle `ConvexBody.stdTriangleFinTwo` is a convex polytope that is neither an affine zonoid nor a zonotope, whereas the closed Euclidean unit disk `ConvexBody.unitBall 2` is an affine zonoid (`ConvexBody.isAffineZonoid_unitBall_two`) that is neither a convex polytope nor a zonotope (`ConvexBody.not_isZonotope_unitBall_two`).

**Main declarations**

- `ConvexBody.segment`, `ConvexBody.zonotope`: bundled line-segment and origin-anchored zonotope convex bodies, with `ConvexBody.supportFun_segment`, `ConvexBody.zonotope_eq_sum_segment`, and `ConvexBody.supportFun_zonotope`.
- `ConvexBody.IsZonotope`, `Convex.IsZonotope`, `ConvexBody.isZonotope_coe_iff`, `ConvexBody.isZonotope_iff_exists_vadd_zonotope`: zonotope predicates, carrier bridge, and translate-of-origin-zonotope decomposition.
- `ConvexBody.originSegment_eq_segment`, `ConvexBody.isZonotope_originSegment`, `ConvexBody.isZonotope_symmZonotope`, `ConvexBody.IsZonoid.isAffineZonoid`: bridges from origin-symmetric segments, centrally symmetric zonotopes, and origin-symmetric zonoids.
- `ConvexBody.IsZonotope.isPolytope`, `ConvexBody.IsZonotope.exists_center_symmetric`: polytope structure and central symmetry of zonotopes.
- `ConvexBody.IsAffineZonoid`, `Convex.IsAffineZonoid`, `ConvexBody.isAffineZonoid_iff_mem_closure`, `ConvexBody.isClosed_setOf_isAffineZonoid`: affine zonoid predicates and Hausdorff-closure characterization.
- `ConvexBody.continuous_map`, `ConvexBody.IsAffineZonoid.map`, `ConvexBody.IsAffineZonoid.exists_center_symmetric`: Hausdorff continuity of linear maps and finite-dimensional central symmetry of affine zonoids.
- `ConvexBody.isZonotope_of_fin_one`, `ConvexBody.stdTriangleFinTwo`, `ConvexBody.not_isAffineZonoid_stdTriangleFinTwo`, `ConvexBody.isAffineZonoid_unitBall_two`, `ConvexBody.not_isZonotope_unitBall_two`: one-dimensional characterization and planar separation witnesses.

**Literature-linked results**

- *theorem, close match* — Characterizes affine zonoids via Hausdorff limits of translates of symmetric zonotopes and separates triangles (non-zonoids) from the Euclidean unit disk (zonoid, non-zonotope). (5 declarations; Bolker 1969; Goodey & Weil 1993; Schneider 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Bolker 1969](https://doi.org/10.1090/s0002-9947-1969-0256265-x), *A class of convex bodies*; [Goodey & Weil 1993](https://doi.org/10.1016/b978-0-444-89597-4.50020-2), *Zonoids and Generalisations*


### Origin-Symmetric Zonotopes, Zonoids, and Hlawka's Inequality

`PaperLib.Geometry.Convex.Zonoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/Basic.lean) · 46 public theorems · 5 definitions · 881 lines

This module develops the foundational theory of origin-symmetric line segments, centrally symmetric zonotopes, zonoids (as Hausdorff limits of centrally symmetric zonotopes), Hlawka's support-function inequality, and the unit-cube and three-dimensional cross-polytope benchmarks over `Mathlib`, `TauCeti`, and `PaperLib.Geometry.Convex`:

- **Origin-symmetric segments** (`ConvexBody.originSegment`): the convex body $[-v, v]$ with carrier `segment ℝ (-v) v`, together with zero, negation, scalar-dilation, origin-symmetry, continuous linear image, and dual/inner-product support-function identities (`|f v|` and `|⟪v, u⟫_ℝ|`).
- **Centrally symmetric zonotopes** (`ConvexBody.symmZonotope`): finite Minkowski sums $\sum_{i \in s} [-v_i, v_i]$ in `ConvexBody E`, their Finset calculus, origin symmetry, functoriality under continuous linear maps, support functions $\sum_{i \in s} |f(v_i)|$ and $\sum_{i \in s} |\langle v_i, u \rangle|$, and the finite-dimensional full-dimensionality criterion $0 \in \mathrm{int}(P) \iff \mathrm{span}_{\mathbb{R}}\{v_i \mid i \in s\} = E$ (`ConvexBody.zero_mem_interior_symmZonotope_iff`).
- **Zonoids** (`ConvexBody.IsZonoid`): convex bodies in the Hausdorff closure of centrally symmetric zonotopes, with Hausdorff closedness, limit stability (`ConvexBody.IsZonoid.of_tendsto`), inclusion of arbitrary Finset zonotopes (`ConvexBody.isZonoid_symmZonotope`), closure under Minkowski addition, nonnegative dilation, and continuous linear maps (`ConvexBody.IsZonoid.map`), origin symmetry (`ConvexBody.IsZonoid.neg_mem`), and even nonnegativity of `innerSupportFun`.
- **Hlawka's inequality, the unit cube, and the 3D cross-polytope**: `ConvexBody.IsZonoid.hlawka_innerSupportFun`, the $n$-dimensional unit cube `ConvexBody.unitCubeBody` (a full-dimensional zonoid with $\ell_1$ support function), and its polar body `ConvexBody.euclideanCrossPolytope` together with the theorem `ConvexBody.not_isZonoid_euclideanCrossPolytope_fin_three` proving that the 3D cross-polytope is not a zonoid.

**Main declarations**

- `ConvexBody.originSegment`, `ConvexBody.supportFun_originSegment`, `ConvexBody.innerSupportFun_originSegment`: origin-symmetric line segments and their support functions.
- `ConvexBody.symmZonotope`, `ConvexBody.supportFun_symmZonotope`, `ConvexBody.innerSupportFun_symmZonotope`, `ConvexBody.zero_mem_interior_symmZonotope_iff`: centrally symmetric zonotopes, support-function sums, and generator-span characterization of $0 \in \mathrm{int}(P)$.
- `ConvexBody.IsZonoid`, `ConvexBody.isClosed_setOf_isZonoid`, `ConvexBody.IsZonoid.of_tendsto`, `ConvexBody.isZonoid_symmZonotope`, `ConvexBody.IsZonoid.add`, `ConvexBody.IsZonoid.smul_of_nonneg`, `ConvexBody.IsZonoid.map`, `ConvexBody.IsZonoid.neg_mem`, `ConvexBody.IsZonoid.innerSupportFun_neg`, `ConvexBody.IsZonoid.innerSupportFun_nonneg`: Hausdorff-closure definition and structural permanence of zonoids.
- `ConvexBody.IsZonoid.hlawka_innerSupportFun`, `ConvexBody.unitCubeBody`, `ConvexBody.isZonoid_unitCubeBody`, `ConvexBody.innerSupportFun_unitCubeBody`, `ConvexBody.zero_mem_interior_unitCubeBody`, `ConvexBody.euclideanCrossPolytope`, `ConvexBody.not_isZonoid_euclideanCrossPolytope_fin_three`: Hlawka's inequality and positive/negative Euclidean witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Hlawka's quadrilateral inequality for zonoid support functions, shows unit cubes are zonoids, and proves the 3D cross-polytope (octahedron) is not a zonoid. (4 declarations; Bolker 1969; Goodey & Weil 1993; Schneider 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Bolker 1969](https://doi.org/10.1090/s0002-9947-1969-0256265-x), *A class of convex bodies*; [Goodey & Weil 1993](https://doi.org/10.1016/b978-0-444-89597-4.50020-2), *Zonoids and Generalisations*


### Spherical Cosine Transforms, Random Zonoids, and Isometric $L_1$ Embeddings

`PaperLib.Geometry.Convex.Zonoid.CosineTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/CosineTransform.lean) · 41 public theorems · 6 definitions · 1,136 lines

Measure-theoretic representation and functional-analytic characterization of zonoids in finite-dimensional real inner product spaces:

- Even spherical Borel measures (`ConvexBody.IsEvenSphereMeasure`) and spherical cosine transforms (`ConvexBody.sphereCosineTransform`).
- Spherical cosine representation (`ConvexBody.cosineZonoid`, `ConvexBody.isZonoid_iff_exists_even_measure_sphere`, `ConvexBody.isZonoid_closedBall`).
- Random-segment / Minkowski expectation zonoids (`ConvexBody.randomZonoid`, `ConvexBody.zero_mem_interior_randomZonoid_iff`).
- Lévy–Bolker isometric $L_1$ embedding theorem (`ConvexBody.isZonoid_of_linearIsometry_Lp_one`, `ConvexBody.isZonoid_iff_exists_linearIsometry_Lp_one`, `ConvexBody.isZonoid_iff_nonempty_linearIsometry_Lp_one_unitInterval`) and duals.

**Main declarations**

- `ConvexBody.IsEvenSphereMeasure`, `ConvexBody.isEvenSphereMeasure_symmetrization`, `ConvexBody.isEvenSphereMeasure_iff_forall_continuousMap`, `ConvexBody.sphereCosineTransform`, `ConvexBody.abs_sphereCosineTransform_sub_le`.
- `ConvexBody.cosineZonoid`, `ConvexBody.isZonoid_cosineZonoid`, `ConvexBody.innerSupportFun_cosineZonoid`, `ConvexBody.existsUnique_isZonoid_innerSupportFun_eq_sphereCosineTransform`, `ConvexBody.isZonoid_iff_exists_even_measure_sphere`, `ConvexBody.isZonoid_closedBall`.
- `ConvexBody.randomZonoid`, `ConvexBody.isZonoid_randomZonoid`, `ConvexBody.innerSupportFun_randomZonoid`, `ConvexBody.existsUnique_isZonoid_innerSupportFun_eq_integral`, `ConvexBody.zero_mem_interior_randomZonoid_iff`, `ConvexBody.zero_mem_interior_randomZonoid_iff_measure_submodule_lt_one`.
- `ConvexBody.isCenteredSymmetricConvexBody_polarBody`, `ConvexBody.isZonoid_of_linearIsometry_Lp_one`, `ConvexBody.isZonoid_iff_exists_linearIsometry_Lp_one`, `ConvexBody.isZonoid_iff_nonempty_linearIsometry_Lp_one_unitInterval`, `ConvexBody.isZonoid_polarBody_iff_exists_linearIsometry_Lp_one`, `ConvexBody.isZonoid_polarBody_iff_nonempty_linearIsometry_Lp_one_unitInterval`, `ConvexBody.not_nonempty_linearIsometry_Lp_one_unitCubeBody_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Proves the spherical cosine representation theorem for zonoids, Bolker's isometric L_1-embedding equivalence for polar zonoids, and non-embeddability of l_infty^3 into L_1. (5 declarations; Bolker 1969; Goodey & Weil 1993; Schneider 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Bolker 1969](https://doi.org/10.1090/s0002-9947-1969-0256265-x), *A class of convex bodies*; [Goodey & Weil 1993](https://doi.org/10.1016/b978-0-444-89597-4.50020-2), *Zonoids and Generalisations*


### Origin-Centered Ellipsoids, Geometric Banach–Mazur Distance, and Subgroup Ellipsoid Averaging

`PaperLib.Geometry.Convex.Zonoid.EllipsoidSandwich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/EllipsoidSandwich.lean) · 40 public theorems · 8 definitions · 980 lines

This module develops origin-centered ellipsoids, the geometric Banach–Mazur distance between convex bodies, equivalence with `TauCeti.banachMazurDist` on `Convex.MinkowskiNormedSpace`, polarity invariance, ellipsoid sandwich characterizations, and Haar averaging over closed orthogonal subgroups:

- **Origin-centered ellipsoids (`ConvexBody.IsOriginEllipsoid`)**: images of the Euclidean closed unit ball under continuous linear equivalences on finite-dimensional real inner product spaces, closed balls of positive radius, interiority of `0`, central symmetry, closure under positive dilations, continuous linear equivalences, and polarity, and the self-adjoint positive-definite quadratic-form characterization (`ConvexBody.isOriginEllipsoid_iff_exists_isSelfAdjoint_innerSupportFun`).
- **Geometric Banach–Mazur distance (`ConvexBody.banachMazurDist`)**: infimal sandwich factor $a \ge 1$ over $T \in \mathrm{GL}(E)$ with $L \subseteq T(K) \subseteq a L$, reflexivity, symmetry, multiplicative triangle inequality, equality with `TauCeti.banachMazurDist` (`ConvexBody.banachMazurDist_eq_tauCeti`), polarity invariance (`ConvexBody.banachMazurDist_polarBody`), ellipsoid sandwich formula (`ConvexBody.banachMazurDist_closedBall_eq_sInf_ellipsoid`), ellipsoid characterization at distance `1`, and John's $\sqrt{\dim E}$ bound.
- **Orthogonal subgroup ellipsoid averaging (`ConvexBody.exists_groupInvariant_ellipsoid_sandwich`)**: Haar averaging of the quadratic form replaces any sandwich $\mathcal{E} \le K \le a \mathcal{E}$ ($a > 0$) of a $G$-invariant body $K$ over a closed subgroup $G \le O(E)$ by a $G$-invariant ellipsoid $\overline{\mathcal{E}}$.
- **Planar witnesses**: $d_{\mathrm{BM}}(B_2^2, B_2^2) = 1$, $d_{\mathrm{BM}}([-1, 1]^2, B_2^2) = \sqrt{2} > 1$, and non-ellipsoidality of $[-1, 1]^2$.

**Main declarations**

- `ConvexBody.IsOriginEllipsoid`, `ConvexBody.isOriginEllipsoid_closedBall`, `ConvexBody.IsOriginEllipsoid.zero_mem_interior`, `ConvexBody.IsOriginEllipsoid.isCenteredSymmetricConvexBody`, `ConvexBody.IsOriginEllipsoid.smul_pos`, `ConvexBody.IsOriginEllipsoid.map_equiv`, `ConvexBody.IsOriginEllipsoid.polarBody`, `ConvexBody.exists_isOriginEllipsoid_innerSupportFun_eq_sqrt`, `ConvexBody.isOriginEllipsoid_iff_exists_isSelfAdjoint_innerSupportFun`.
- `ConvexBody.banachMazurSet`, `ConvexBody.banachMazurDist`, `ConvexBody.bddBelow_banachMazurSet`, `ConvexBody.nonempty_banachMazurSet`, `ConvexBody.one_le_banachMazurDist`, `ConvexBody.banachMazurDist_self`, `ConvexBody.banachMazurDist_comm`, `ConvexBody.banachMazurDist_le_of_sandwich`, `ConvexBody.le_banachMazurDist_iff`, `ConvexBody.banachMazurDist_triangle`, `ConvexBody.banachMazurDist_eq_tauCeti`, `ConvexBody.banachMazurDist_polarBody`, `ConvexBody.banachMazurDist_closedBall_eq_sInf_ellipsoid`, `ConvexBody.banachMazurDist_closedBall_eq_one_iff_isOriginEllipsoid`, `ConvexBody.banachMazurDist_closedBall_le_sqrt_finrank`.
- `ConvexBody.exists_groupInvariant_ellipsoid_sandwich`, `ConvexBody.banachMazurDist_closedBall_eq_sInf_groupInvariant_ellipsoid`.
- `ConvexBody.banachMazurDist_unitBall_euclideanFinTwo_self`, `ConvexBody.isCenteredSymmetricConvexBody_unitSquareEuclideanFinTwo`, `ConvexBody.banachMazurDist_unitSquareEuclideanFinTwo_closedBall`, `ConvexBody.one_lt_banachMazurDist_unitSquareEuclideanFinTwo_closedBall`, `ConvexBody.not_isOriginEllipsoid_unitSquareEuclideanFinTwo`.

**Literature-linked results**

- *theorem, close match* — Proves ellipsoid-sandwich characterization of Banach-Mazur distance to the Euclidean ball, John's sqrt(n) bound, subgroup-invariant ellipsoid averaging, and the exact distance for the unit square. (5 declarations; Pisier 1989; John 2014; Ball 1997)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [John 2014](https://doi.org/10.1007/978-3-0348-0439-4_9), *Extremum Problems with Inequalities as Subsidiary Conditions*; [Ball 1997](https://doi.org/10.1017/9781009701853.002), *An Elementary Introduction to Modern Convex Geometry*


### Lutwak and Gardner–Zhang Intersection Bodies and Koldobsky's Theorem

`PaperLib.Geometry.Convex.Zonoid.IntersectionBody` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/IntersectionBody.lean) · 52 public theorems · 14 definitions · 1,485 lines

This module develops the radial metric on star bodies, origin-symmetric star bodies, Lutwak's intersection body operator, Gardner–Zhang intersection bodies, and Koldobsky's theorem showing that the polar body of every full-dimensional zonoid in dimension `n ≥ 2` is an intersection body:

- **Radial metric & symmetry**: `StarBody.radialDist`, `StarBody.IsOriginSymmetric`, `ConvexBody.toStarBody`.
- **Lutwak's intersection body (`StarBody.lutwakIntersectionBody`)**: the origin-symmetric star body with radial function $\mathrm{vol}_{n - 1}(L \cap \xi^\perp)$ via `Convex.funkTransform`, with symmetrization invariance, orthogonal equivariance, dilation homogeneity, and evaluation on closed balls.
- **Gardner–Zhang intersection bodies (`StarBody.IsIntersectionBody`, `ConvexBody.IsIntersectionBody`)**: radial-metric closure of Lutwak intersection bodies, sequential characterizations, `StarBody.IsIntersectionBody.of_tendsto_radialDist`, and ball witnesses.
- **Koldobsky's theorem (`ConvexBody.IsZonoid.isIntersectionBody_polarBody`)**: every polar body `Z°` of a full-dimensional zonoid `Z` (`n ≥ 2`) is an intersection body, illustrated on `ConvexBody.euclideanCrossPolytope`.

**Main declarations**

- `StarBody.radialDist`, `StarBody.radialDist_nonneg`, `StarBody.radialDist_self`, `StarBody.radialDist_comm`, `StarBody.radialDist_triangle`, `StarBody.abs_radialFun_sub_le_radialDist`, `StarBody.radialDist_eq_zero_iff`, `StarBody.IsOriginSymmetric`, `StarBody.isOriginSymmetric_iff`, `StarBody.IsOriginSymmetric.radialFun_neg`, `ConvexBody.toStarBody`, `Convex.IsStarBody.smul_pos`.
- `StarBody.lutwakIntersectionBody`, `StarBody.radialFun_lutwakIntersectionBody_sphere`, `StarBody.radialFun_lutwakIntersectionBody_eq_inv_mul_funkTransform`, `StarBody.isOriginSymmetric_lutwakIntersectionBody`, `StarBody.lutwakIntersectionBody_symmetrize`, `StarBody.lutwakIntersectionBody_image_linearIsometryEquiv`, `StarBody.lutwakIntersectionBody_smul_pos`, `StarBody.lutwakIntersectionBody_closedBall`.
- `StarBody.IsIntersectionBody`, `StarBody.isIntersectionBody_iff_exists_seq`, `StarBody.isIntersectionBody_lutwakIntersectionBody`, `StarBody.IsIntersectionBody.of_tendsto_radialDist`, `ConvexBody.IsIntersectionBody`, `ConvexBody.isIntersectionBody_closedBall`, `ConvexBody.not_isIntersectionBody_shiftedClosedBall`, `ConvexBody.IsZonoid.isIntersectionBody_polarBody`, `ConvexBody.isIntersectionBody_euclideanCrossPolytope`.

**Literature-linked results**

- *theorem, close match* — Proves radial-limit closure of intersection bodies, Koldobsky's theorem that the polar of every full-dimensional zonoid is an intersection body, and intersection-body status of cross-polytopes. (6 declarations; Lutwak 1988; Gardner & Zhang 1998; Koldobsky 1998)

**Sources**: [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Lutwak 1988](https://doi.org/10.1016/0001-8708(88)90077-1), *Intersection bodies and dual mixed volumes*; [Gardner & Zhang 1998](https://doi.org/10.1353/ajm.1998.0021), *Affine inequalities and radial mean bodies*; [Koldobsky 1998](https://doi.org/10.1353/ajm.1998.0030), *Intersection bodies, positive definite distributions, and the Busemann-Petty problem*


### Koldobsky's Fourier Characterization of Intersection Bodies

`PaperLib.Geometry.Convex.Zonoid.KoldobskyIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/KoldobskyIntersection.lean) · 12 public theorems · 4 definitions · 1,057 lines

This module establishes Koldobsky's Fourier-analytic characterization of Gardner--Zhang intersection bodies in finite-dimensional real inner product spaces of dimension $n \ge 2$ (A. Koldobsky, *Intersection bodies, positive definite distributions, and the Busemann--Petty problem*, Amer. J. Math. 120 (1998), Theorem 1; *Fourier Analysis in Convex Geometry*, AMS, 2005, Theorem 4.1), proved under standard Lean axioms:

- **Hausdorff--radial comparison**: `StarBody.hausdorffDist_le_radialDist`.
- **Radial tempered distribution**: `StarBody.radialTemperedDistribution` ($E_{-1}(\rho_K)$, coinciding with $\|x\|_K^{-1}$ for origin-symmetric $K$).
- **Forward direction**: `StarBody.isPositiveDefinite_lutwakIntersectionBody` and `StarBody.IsIntersectionBody.isPositiveDefinite`.
- **Origin symmetry and converse**: `StarBody.isOriginSymmetric_of_isPositiveDefinite_radialTemperedDistribution`, `StarBody.isIntersectionBody_of_isPositiveDefinite`, `StarBody.isIntersectionBody_iff_isPositiveDefinite`, and `ConvexBody.isIntersectionBody_iff_isPositiveDefinite`.
- **Three-dimensional benchmarks**: `StarBody.isPositiveDefinite_radialTemperedDistribution_closedBall_fin_three`, `StarBody.not_isPositiveDefinite_radialTemperedDistribution_of_prolate_fin_three`, and `StarBody.exists_isOriginSymmetric_not_isPositiveDefinite_fin_three`.

**Main declarations**

- `StarBody.hausdorffDist_le_radialDist`
- `StarBody.radialTemperedDistribution`, `StarBody.radialTemperedDistribution_def`, `StarBody.radialTemperedDistribution_apply`
- `StarBody.isPositiveDefinite_lutwakIntersectionBody`, `StarBody.IsIntersectionBody.isPositiveDefinite`
- `StarBody.isOriginSymmetric_of_isPositiveDefinite_radialTemperedDistribution`, `StarBody.isIntersectionBody_of_isPositiveDefinite`, `StarBody.isIntersectionBody_iff_isPositiveDefinite`, `ConvexBody.isIntersectionBody_iff_isPositiveDefinite`
- `StarBody.isPositiveDefinite_radialTemperedDistribution_closedBall_fin_three`, `StarBody.not_isPositiveDefinite_radialTemperedDistribution_of_prolate_fin_three`, `StarBody.exists_isOriginSymmetric_not_isPositiveDefinite_fin_three`

**Literature-linked results**

- *theorem, exact match* — Proves Koldobsky's theorem: an origin-symmetric star or convex body in dimension n >= 2 is an intersection body iff its degree-(-1) radial distribution is positive definite. (6 declarations; Koldobsky 1998; Koldobsky 2005)

**Sources**: [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators. I: Distribution Theory and Fourier Analysis*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Koldobsky 1998](https://doi.org/10.1353/ajm.1998.0030), *Intersection bodies, positive definite distributions, and the Busemann-Petty problem*


### Intersection Bodies in Low Dimensions and Ellipsoids

`PaperLib.Geometry.Convex.Zonoid.LowDimIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/LowDimIntersection.lean) · 6 public theorems · 2 definitions · 1,191 lines

This module proves three classical structural theorems and two non-tautology sharpness benchmarks in the theory of Gardner–Zhang intersection bodies, all strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Dimension `2`**: every origin-symmetric star body and convex body (`0 ∈ int(K)`) is an intersection body, realized as Lutwak's intersection body of a half-scale $90^\circ$-rotated copy.
- **Origin-centered ellipsoids (`dim ≥ 2`)**: every origin-centered ellipsoid is an intersection body, via linear change of variables in the Fourier transform and Koldobsky's characterization.
- **Dimension `2 ≤ dim ≤ 4`**: every origin-symmetric convex body with `0 ∈ int(K)` is an intersection body (Gardner 1994; Koldobsky 1998b; GKS 1999; Koldobsky 2005, Cor. 4.14), proved via damped Laplace–Fourier inversion, Brunn's concavity principle, layer-cake slicing, and explicit Laplace–sine integrals for $n \in \{3, 4\}$.
- **Three-dimensional benchmarks**: $\overline{B}(e_0, 2) \subseteq \mathbb{R}^3$ (`0 ∈ int`, non-symmetric) and a smooth origin-symmetric star body in $\mathbb{R}^3$ fail to be intersection bodies.

**Main declarations**

- `StarBody.isIntersectionBody_of_finrank_eq_two`
- `ConvexBody.isIntersectionBody_of_finrank_eq_two`
- `ConvexBody.IsOriginEllipsoid.isIntersectionBody`
- `ConvexBody.isIntersectionBody_of_finrank_le_four`
- `ConvexBody.not_isIntersectionBody_shiftedClosedBall_fin_three`
- `StarBody.exists_isOriginSymmetric_not_isIntersectionBody_fin_three`

**Literature-linked results**

- *theorem, close match* — Proves that every origin-symmetric star body in R^2, every centered ellipsoid, and every origin-symmetric convex body in dimensions &lt;= 4 is an intersection body, with a non-convex 3D counterexample. (5 declarations; Gardner 1994; Zhang 1999; Busemann & Petty 1956; Koldobsky 1998)

**Sources**: [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Koldobsky 2005](https://doi.org/10.1090/surv/116), *Fourier Analysis in Convex Geometry*; [Gardner 1994](https://doi.org/10.2307/2118606), *A Positive Answer to the Busemann-Petty Problem in Three Dimensions*; [Zhang 1999](https://doi.org/10.2307/120974), *A Positive Solution to the Busemann-Petty Problem in R^4*; [Busemann & Petty 1956](https://doi.org/10.7146/math.scand.a-10457), *Problems on convex bodies*; [Koldobsky 1998](https://doi.org/10.1353/ajm.1998.0030), *Intersection bodies, positive definite distributions, and the Busemann-Petty problem*


### Mixed Volumes of Segments and the Shephard–McMullen Zonotope Volume Formula

`PaperLib.Geometry.Convex.Zonoid.MixedVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/MixedVolume.lean) · 22 public theorems · 1 definitions · 802 lines

This module develops the mixed-volume and Lebesgue-volume calculus of bundled line segments and zonotopes in `EuclideanSpace ℝ (Fin n)`:

- **Linear-map determinant equivariance** (`ConvexBody.mixedVolume_map`, `ConvexBody.mixedVolume_map_linearMap`): simultaneous pushforward of `n` convex bodies under any linear endomorphism scales `ConvexBody.mixedVolume` by `|det T|`.
- **Origin-segment and general-segment determinant formulas** (`ConvexBody.colMatrix`, `ConvexBody.mixedVolume_segment_origin`, `ConvexBody.mixedVolume_segment`): $$V([p_1, q_1], \dots, [p_n, q_n]) = \frac{1}{n!} |\det(q_1 - p_1, \dots, q_n - p_n)|.$$
- **Cauchy–Shephard multilinearity expansion** (`ConvexBody.mixedVolume_zonotope`, `ConvexBody.mixedVolume_vadd_zonotope`): expansion of the mixed volume of `n` zonotopes as `(n!)⁻¹` times the sum of absolute determinants over the Cartesian product of index sets.
- **Parallel-segment degeneracy** (`ConvexBody.mixedVolume_eq_zero_of_parallel_segments`): mixed volume vanishes whenever two distinct slots hold parallel line segments.
- **Shephard–McMullen zonotope volume formula and concrete evaluations** (`ConvexBody.volume_zonotope_fin`, `ConvexBody.volume_zonotope`, `ConvexBody.volume_zonotope_fin_two`, `ConvexBody.volume_zonotope_fin_three`, `ConvexBody.volume_zonotope_eq_zero_of_card_lt`, `ConvexBody.volume_zonotope_fin_self`, `ConvexBody.volume_parallelogram_fin_two`, `ConvexBody.volume_regularHexagon_zonotope`, `ConvexBody.volume_parallelepiped_fin_three`, `ConvexBody.volume_fourGeneratorZonohedron_fin_three`): expression of zonotope volume as the sum of absolute Plücker maximal minors (`TauCeti.plucker`) and ordered $2 \times 2$ / $3 \times 3$ determinants, together with degenerate, parallelotope, planar, and spatial evaluations.

**Main declarations**

- `ConvexBody.mixedVolume_map`, `ConvexBody.mixedVolume_map_linearMap`: determinant equivariance of `ConvexBody.mixedVolume` under continuous and bare linear endomorphisms.
- `ConvexBody.colMatrix`, `ConvexBody.mixedVolume_segment_origin`, `ConvexBody.mixedVolume_segment`: column matrix of `n` vectors and determinant formula for mixed volumes of line segments.
- `ConvexBody.mixedVolume_zonotope`, `ConvexBody.mixedVolume_vadd_zonotope`: Cauchy–Shephard multilinearity expansion for mixed volumes of zonotopes and translated zonotopes.
- `ConvexBody.mixedVolume_eq_zero_of_parallel_segments`: vanishing of mixed volume when two distinct slots are parallel segments.
- `ConvexBody.plucker_eq_det_colMatrix`, `ConvexBody.volume_zonotope_fin`, `ConvexBody.volume_vadd_zonotope_fin`, `ConvexBody.volume_zonotope`, `ConvexBody.volume_vadd_zonotope`, `ConvexBody.volume_zonotope_fin_two`, `ConvexBody.volume_zonotope_fin_three`, `ConvexBody.volume_zonotope_eq_zero_of_card_lt`, `ConvexBody.volume_zonotope_fin_self`: Shephard–McMullen zonotope volume formulas and corollaries.
- `ConvexBody.volume_parallelogram_fin_two`, `ConvexBody.volume_regularHexagon_zonotope`, `ConvexBody.volume_parallelepiped_fin_three`, `ConvexBody.volume_fourGeneratorZonohedron_fin_three`: low-dimensional volume evaluations.

**Literature-linked results**

- *theorem, close match* — Proves the Shephard-McMullen formula expressing the volume of a zonotope as the sum of |det| over n-subsets of its generators, with hexagon and zonohedron evaluations. (6 declarations; Shephard 1974; McMullen 1984; Schneider 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Shephard 1974](https://doi.org/10.4153/cjm-1974-032-5), *Combinatorial Properties of Associated Zonotopes*; [McMullen 1984](https://doi.org/10.1112/blms/16.3.278), *Volumes of Projections of unit Cubes*


### Uniform Sphere Cosine Transform and Support-Function Ball Inclusion Bounds

`PaperLib.Geometry.Convex.Zonoid.SphereAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/SphereAverage.lean) · 25 public theorems · 2 definitions · 485 lines

Exact evaluation of the spherical cosine transform of the normalized uniform probability measure on the unit sphere $\mathbb{S}(E)$ of a finite-dimensional real inner product space $E$, together with complete inner-product support-function characterization of ball inclusions and linear images of convex bodies:

- **Spherical average projection constant (`PaperLib.ConvexBody.sphereAbsProjConst`)**: the dimension-dependent constant $c_r = \Gamma(r / 2) / (\sqrt{\pi}\,\Gamma((r + 1) / 2))$ ($r \ge 1$, with $c_0 = 0$), satisfying $c_1 = 1$, $c_2 = 2 / \pi$, $c_3 = 1 / 2$, the two-step recurrence $c_{r + 2} = \frac{r}{r + 1} c_r$, positivity for $r \ge 1$, and $c_r \le 1$ (with $c_r < 1$ for $r \ge 2$).
- **Uniform sphere cosine transform (`PaperLib.ConvexBody.uniformSphereCosineTransform_eq_mul_norm`)**: orthogonal invariance (`PaperLib.ConvexBody.uniformSphereCosineTransform_linearIsometryEquiv`, `PaperLib.ConvexBody.uniformSphereCosineTransform_eq_of_norm_eq`), exact evaluation $T_{\sigma_E}(u) = c_{\dim E} \|u\|$, and identification of the associated cosine zonoid `ConvexBody.cosineZonoid (TauCeti.Probability.uniformSphereMeasure E)` as a closed Euclidean ball (`PaperLib.ConvexBody.cosineZonoid_uniformSphereMeasure`), illustrated in dimensions `2` and `3`.
- **Support-function ball bounds and linear images**: complementing `ConvexBody.le_iff_forall_innerSupportFun_le`, `ConvexBody.innerSupportFun_mono`, `ConvexBody.innerSupportFun_closedBall`, and `ConvexBody.innerSupportFun_smul_of_nonneg`, we record `PaperLib.ConvexBody.innerSupportFun_closedBall_zero`, `PaperLib.ConvexBody.innerSupportFun_closedBall_center`, `PaperLib.ConvexBody.closedBall_le_iff_forall_innerSupportFun`, `PaperLib.ConvexBody.le_closedBall_iff_forall_innerSupportFun`, their unit-sphere restrictions, and functoriality `PaperLib.ConvexBody.innerSupportFun_map` via `ContinuousLinearMap.adjoint`.

**Main definitions**

- `PaperLib.ConvexBody.sphereAbsProjConst`: the dimension-dependent spherical absolute-projection constant $c_r$.

**Main results**

- `PaperLib.ConvexBody.sphereAbsProjConst_def`, `PaperLib.ConvexBody.sphereAbsProjConst_zero`, `PaperLib.ConvexBody.sphereAbsProjConst_one`, `PaperLib.ConvexBody.sphereAbsProjConst_two`, `PaperLib.ConvexBody.sphereAbsProjConst_three`, `PaperLib.ConvexBody.sphereAbsProjConst_add_two`, `PaperLib.ConvexBody.sphereAbsProjConst_pos`, `PaperLib.ConvexBody.sphereAbsProjConst_nonneg`, `PaperLib.ConvexBody.sphereAbsProjConst_le_one`, `PaperLib.ConvexBody.sphereAbsProjConst_lt_one`: exact values, recurrence, positivity, and unit bounds for $c_r$.
- `PaperLib.ConvexBody.uniformSphereCosineTransform_linearIsometryEquiv`, `PaperLib.ConvexBody.uniformSphereCosineTransform_eq_of_norm_eq`, `PaperLib.ConvexBody.uniformSphereCosineTransform_eq_mul_norm`, `PaperLib.ConvexBody.cosineZonoid_uniformSphereMeasure`: orthogonal invariance, exact evaluation, and cosine-zonoid identification for the uniform sphere measure.
- `PaperLib.ConvexBody.innerSupportFun_closedBall_zero`, `PaperLib.ConvexBody.innerSupportFun_closedBall_center`, `PaperLib.ConvexBody.closedBall_le_iff_forall_innerSupportFun`, `PaperLib.ConvexBody.le_closedBall_iff_forall_innerSupportFun`, `PaperLib.ConvexBody.closedBall_le_iff_forall_sphere_innerSupportFun`, `PaperLib.ConvexBody.le_closedBall_iff_forall_sphere_innerSupportFun`, `PaperLib.ConvexBody.innerSupportFun_map`: support-function ball characterizations and adjoint functoriality.
- `PaperLib.ConvexBody.uniformSphereCosineTransform_euclideanFinTwo`, `PaperLib.ConvexBody.uniformSphereCosineTransform_euclideanFinThree`, `PaperLib.ConvexBody.cosineZonoid_uniformSphereMeasure_euclideanFinTwo`, `PaperLib.ConvexBody.cosineZonoid_uniformSphereMeasure_euclideanFinThree`: explicit evaluations on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)`.

**Literature-linked results**

- *theorem, close match* — Characterizes ball inclusions via support functions and evaluates the uniform spherical cosine transform explicitly in dimensions 2 and 3. (6 declarations; Schneider 2014; Gardner 2006; Goodey & Weil 1993)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Goodey & Weil 1993](https://doi.org/10.1016/b978-0-444-89597-4.50020-2), *Zonoids and Generalisations*


### Volumes of Zonotopes and Curve Zonoids

`PaperLib.Geometry.Convex.Zonoid.Volume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonoid/Volume.lean) · 14 public theorems · 1 definitions · 1,411 lines

This module establishes volume formulas for discrete symmetric zonotopes (`ConvexBody.symmZonotope`) and continuous curve zonoids (`ConvexBody.curveZonoid`) in `EuclideanSpace ℝ (Fin n)`:

- **Euclidean unit cube volume and mixed volume of segments**: `ConvexBody.volume_real_unitCubeBody` computes $\mathrm{vol}_n([-1, 1]^n) = 2^n$, and `ConvexBody.mixedVolume_originSegment_eq` evaluates the mixed volume of $n$ origin-symmetric segments $[-v_1, v_1], \dots, [-v_n, v_n]$ as $\frac{2^n}{n!} |\det(v_1, \dots, v_n)|$.
- **Discrete symmetric zonotope volume**: `ConvexBody.volume_real_symmZonotope_eq_sum_abs_det` and its ordered-tuple refinement `ConvexBody.volume_real_symmZonotope_eq_sum_strictMono_abs_det` express the volume of a finite Minkowski sum $\sum_{j=1}^m [-v_j, v_j]$ as a sum of $2^n |\det(v_{j_1}, \dots, v_{j_n})|$ over $n$-element subsets of generators.
- **Curve zonoids**: `ConvexBody.curveZonoid` bundles the Minkowski expectation zonoid of a curve $\gamma \colon [a, b] \to \mathbb{R}^n$, together with `ConvexBody.innerSupportFun_curveZonoid` and the measurable control-integral characterization `ConvexBody.mem_curveZonoid_iff_exists_measurable_abs_le_one`.
- **Hausdorff approximations and integral volume formulas**: Riemann and trapezoidal zonotope approximations converge in the Hausdorff metric to `ConvexBody.curveZonoid` (`ConvexBody.tendsto_symmZonotope_riemann_curveZonoid`, `ConvexBody.tendsto_symmZonotope_trapezoidal_curveZonoid`), yielding the $n$-cube integral formula `ConvexBody.volume_real_curveZonoid_eq_cube_integral`, the ordered-simplex integral formula `ConvexBody.volume_real_curveZonoid_eq_simplex_integral`, and the infinite-horizon extension `ConvexBody.volume_real_randomZonoid_Ici_eq_simplex_integral`.

**Main declarations**

- `ConvexBody.volume_real_unitCubeBody`, `ConvexBody.mixedVolume_originSegment_eq`
- `ConvexBody.volume_real_symmZonotope_eq_sum_abs_det`, `ConvexBody.volume_real_symmZonotope_eq_sum_strictMono_abs_det`
- `ConvexBody.curveZonoid`, `ConvexBody.curveZonoid_def`, `ConvexBody.isZonoid_curveZonoid`, `ConvexBody.innerSupportFun_curveZonoid`, `ConvexBody.mem_curveZonoid_iff_exists_measurable_abs_le_one`
- `ConvexBody.tendsto_symmZonotope_riemann_curveZonoid`, `ConvexBody.tendsto_symmZonotope_trapezoidal_curveZonoid`
- `ConvexBody.volume_real_curveZonoid_eq_cube_integral`, `ConvexBody.volume_real_curveZonoid_eq_simplex_integral`, `ConvexBody.tendsto_curveZonoid_randomZonoid_Ici`, `ConvexBody.volume_real_randomZonoid_Ici_eq_simplex_integral`

**Literature-linked results**

- *theorem, close match* — Proves exact determinant-sum volumes for symmetric zonotopes, Riemann approximation of curve zonoids, and cube/simplex multiple-integral volume formulas. (6 declarations; Shephard 1974; Goodey & Weil 1993; Schneider 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Bolker 1969](https://doi.org/10.1090/s0002-9947-1969-0256265-x), *A class of convex bodies*; [Goodey & Weil 1993](https://doi.org/10.1016/b978-0-444-89597-4.50020-2), *Zonoids and Generalisations*; [Shephard 1974](https://doi.org/10.4153/cjm-1974-032-5), *Combinatorial Properties of Associated Zonotopes*


### Polytopes, Zonotopes, and Exposed Faces

`PaperLib.Geometry.Convex.Zonotope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/Zonotope.lean) · 86 public theorems · 8 definitions · 956 lines

This module develops the convex-geometric and subgroup-intersection theory of convex polytopes, zonotopes, and zero–one subset sums in real vector spaces:

- **Convex polytopes** (`Convex.IsPolytope`): subsets of a real vector space `E` arising as the convex hull of a `Finset`, permanence under linear maps, translations, and Minkowski sums, compactness and boundedness, non-polytopality of `Set.univ` in nontrivial normed spaces, and nontrivial positive and negative witnesses on `Fin 2 → ℝ`.
- **Zero–one subset sums and zonotopes** (`Convex.subsetSums`, `Convex.zonotope`): functorial calculus, central symmetry `(∑ i ∈ s, v i) - x ∈ zonotope s v ↔ x ∈ zonotope s v`, disjoint Minkowski decomposition `zonotope (s₁ ∪ s₂) v = zonotope s₁ v + zonotope s₂ v`, and the convex-hull theorem `zonotope s v = convexHull ℝ (subsetSums s v)`.
- **Exposed faces and subset-sum face reduction** (`Convex.zonotopeZeroIndices`, `Convex.zonotopePosIndices`, `Convex.zonotopeNegIndices`, `Convex.zonotopeMaxFace`): support-maximum attainment, translation decomposition onto the zero-index subzonotope, bridges to `IsExposed ℝ` and `ContinuousLinearMap.toExposed`, and zero–one subset-sum reduction along faces.
- **Generator subgroups and polytope–lattice intersections** (`Convex.generatorSubgroup`, `Convex.tfae_subsetSums_eq_polytope_inter_lattice`): equivalence between `zonotope s v ∩ generatorSubgroup s v ⊆ subsetSums s v` and representing `subsetSums s v` as `P ∩ L` for convex/polytope `P` and additive/discrete subgroup `L`, face obstruction lifting, and concrete positive and negative witnesses on `Fin 2 → ℝ` and `ℝ`.

**Main declarations**

- `Convex.IsPolytope`: convex polytopes as convex hulls of finite point sets.
- `Convex.subsetSums`, `Convex.zonotope`: zero–one subset sums and `[0, 1]`-weighted zonotopes.
- `Convex.zonotope_eq_convexHull_subsetSums`, `Convex.isPolytope_zonotope`: every zonotope equals the convex hull of its zero–one subset sums and is a convex polytope.
- `Convex.zonotopeZeroIndices`, `Convex.zonotopePosIndices`, `Convex.zonotopeNegIndices`, `Convex.zonotopeMaxFace`: sign partition of generator indices and maximizing faces of a zonotope.
- `Convex.zonotopeMaxFace_eq_translate`, `Convex.exists_eq_translate_zonotope_of_isExposed`, `Convex.add_sum_zonotopePosIndices_mem_subsetSums_iff`: translation decomposition and zero–one subset-sum reduction for maximizing and nonempty exposed faces.
- `Convex.generatorSubgroup`, `Convex.exists_convex_inter_addSubgroup_eq_subsetSums_iff`, `Convex.exists_isPolytope_inter_addSubgroup_eq_subsetSums_iff`, `Convex.exists_isPolytope_inter_discrete_addSubgroup_eq_subsetSums_iff`, `Convex.tfae_subsetSums_eq_polytope_inter_lattice`: generator subgroup and four-way polytope–subgroup / polytope–lattice intersection characterizations.

**Sources**: [Shephard 1974](https://doi.org/10.4153/cjm-1974-032-5), *Combinatorial Properties of Associated Zonotopes*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Greene & Zaslavsky 1983](https://doi.org/10.1090/s0002-9947-1983-0712251-1), *On the Interpretation of Whitney Numbers Through Arrangements of Hyperplanes, Zonotopes, Non-Radon Partitions, and Orientations of Graphs*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*


### Extreme-Point and Supporting-Hyperplane Characterizations of Zonotopes

`PaperLib.Geometry.Convex.ZonotopeVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/ZonotopeVertex.lean) · 21 public theorems · 2 definitions · 649 lines

This module develops the Minkowski segment-sum decomposition and the extreme-point and strict-supporting-hyperplane vertex characterizations of convex polytopes and zonotopes in real inner product spaces under standard Lean axioms:

- **Minkowski segment-sum decomposition** (`Convex.zonotope_eq_sum_convexHull_pair`, `Convex.zonotope_eq_sum_segment`): `zonotope s v = ∑ i ∈ s, convexHull ℝ ({0, v i} : Set E)`.
- **Strict supporting normals and polytope extreme points** (`Convex.isStrictSupportingNormal`, `Convex.isStrictSupportingNormal_iff_mem_extremePoints_of_isPolytope`, `Convex.isExposed_singleton_iff_mem_extremePoints_of_isPolytope`): in a finite-dimensional real inner product space, `x ∈ P` is an extreme point of a polytope `P` iff `P` admits a strict supporting normal at `x` (equivalently, `{x}` is an exposed face of `P`).
- **Zonotope vertex characterization** (`Convex.extremePoints_zonotope_subset_subsetSums`, `Convex.isStrictSupportingNormal_zonotope_sum_iff`, `Convex.sum_filter_isStrictSupportingNormal_zonotope_iff`, `Convex.sum_filter_mem_extremePoints_zonotope_iff`, `Convex.mem_extremePoints_zonotope_iff`, `Convex.zero_mem_extremePoints_zonotope_iff`, `Convex.sum_mem_extremePoints_zonotope_iff`): for nonzero generators `(v i)_{i ∈ s}`, a subset sum `∑ i ∈ t, v i` (`t ⊆ s`) is an extreme point of `zonotope s v` iff some `w ∈ E` satisfies `0 < ⟪w, v i⟫` on `t` and `⟪w, v i⟫ < 0` on `s \ t`.
- **Planar hexagon and zero-generator witnesses** (`Convex.hexagonGenerators`, `Convex.mem_extremePoints_zonotope_hexagonGenerators_iff`, `Convex.hexagon_zonotope_witness`, `Convex.zonotope_zero_generator_sharpness_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`zonotope_eq_sum_convexHull_pair`, `zonotope_eq_sum_segment`, `isStrictSupportingNormal`, `isStrictSupportingNormal_def`, `isStrictSupportingNormal_iff`, `isStrictSupportingNormal.isExposed_singleton`, `isStrictSupportingNormal.mem_extremePoints`, `isStrictSupportingNormal_iff_mem_extremePoints_of_isPolytope`, `isExposed_singleton_iff_mem_extremePoints_of_isPolytope`, `extremePoints_zonotope_subset_subsetSums`, `isStrictSupportingNormal_zonotope_sum_iff`, `sum_filter_isStrictSupportingNormal_zonotope_iff`, `sum_filter_mem_extremePoints_zonotope_iff`, `mem_extremePoints_zonotope_iff`, `zero_mem_extremePoints_zonotope_iff`, `sum_mem_extremePoints_zonotope_iff`, `hexagonGenerators`, `hexagonGenerators_def`, `hexagonGenerators_apply`, `hexagonGenerators_ne_zero`, `mem_extremePoints_zonotope_hexagonGenerators_iff`, `hexagon_zonotope_witness`, `zonotope_zero_generator_sharpness_witness`

**Sources**: [Shephard 1974](https://doi.org/10.4153/cjm-1974-032-5), *Combinatorial Properties of Associated Zonotopes*; [Fukuda 2004](https://doi.org/10.1016/j.jsc.2003.08.007), *From the zonotope construction to the Minkowski addition of convex polytopes*; [Avis & Fukuda 1991](https://doi.org/10.1145/109648.109659), *A pivoting algorithm for convex hulls and vertex enumeration of arrangements and polyhedra*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*


### Lebesgue Volume of Zonotopes

`PaperLib.Geometry.Convex.ZonotopeVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Convex/ZonotopeVolume.lean) · 5 public theorems · 2 definitions · 718 lines

This module proves the exact $n$-dimensional Lebesgue volume formula for a zonotope in `Fin n → ℝ` generated by the columns of an $n \times m$ real matrix `Z`:

**Main declarations**

- `Convex.volume_zonotope`: extended nonnegative Lebesgue measure of a matrix zonotope as the sum of absolute values of its $n \times n$ order-preserving column minors.
- `Convex.toReal_volume_zonotope`: real-valued Lebesgue volume of a matrix zonotope.
- `Convex.volume_zonotope_zero_of_lt`: vanishing of the $n$-dimensional Lebesgue volume when `m < n`.
- `Convex.volume_zonotope_square`: specialization to a square $n \times n$ matrix (`|Z.det|`).
- `Convex.volume_zonotope_fin_two_three_witness`: explicit non-vacuity witness on a $2 \times 3$ matrix with volume `3`.

**Sources**: [Shephard 1974](https://doi.org/10.4153/cjm-1974-032-5), *Combinatorial Properties of Associated Zonotopes*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*


