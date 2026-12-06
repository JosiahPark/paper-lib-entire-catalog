# Packing

Area `PaperLib.Geometry.Packing` of DeepMind's PaperLib: 28 modules, 898 public theorems, 144 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssouadDoublingDimension/AssouadBoxDimension` | 28 | Assouad, Box, and Hausdorff Dimensions, Metric Doubling, and Strict Separation |
| `BlichfeldtMinkowskiHlawka/BlichfeldtRankinPacking` | 38 | Blichfeldt, Minkowski-Gilbert-Varshamov, Classical Lattices, Construction A, and Delsarte Bounds |
| `CirclePackingInterstices` | 7 | Interstice Component Structure and Full Triangulation Disk Packing Realization |
| `CirclePackingUnivalence` | 8 | Global Univalence and Disk Circle Packing Realization |
| `DelsarteGegenbauerCohnElk/DelsarteKissingBound` | 55 | Delsarte Spherical-Code LP Bound, Schoenberg PSD, and Kissing Numbers in Dimensions 8 and 24 |
| `DevelopingCirclePacking` | 10 | Developing Circle Packings and Möbius Invariance of Planar Map Orientation |
| `DevelopingPackingExistence` | 1 | Existence of Developing Circle Packings |
| `HyperbolicDiskGeometry` | 29 | Hyperbolic Disk Parameters, Möbius Pair Rigidity, and Tangent Triples |
| `HyperbolicPackingAngles` | 25 | Hyperbolic Triangle Angles and Exact Half-Angle Identities |
| `KissingSixteen` | 6 | Dimension-16 Kissing Number SDP Upper Bound (Machado--de Oliveira Filho) |
| `OrientedPackingRigidity` | 9 | Rigidity and Möbius Uniqueness of Oriented Triangulation Disk Packings |
| `PackingAngleGeometry` | 13 | Euclidean Angle and Cyclic Permutation Helpers for Circle Packings |
| `PackingBoundaryWinding` | 3 | Boundary Winding and Orientation of Developing Circle Packings |
| `PackingCoverBase` | 11 | Base Point and Local Segment Tools for Developing Packing Covering Multiplicity |
| `PackingCoverCount` | 3 | Global Unit-Disk Covering Multiplicity for Developing Circle Packings |
| `PackingRegionCovering` | 51 | Regions and Local Boundary Behavior of Developing Circle Packings |
| `PackingStarRegion` | 22 | Global Univalence and Disk Circle Packing Realization |
| `PerronPackingRadii` | 3 | Perron's Method for Hyperbolic Circle Packing Radii |
| `RectanglePacking/Basic` | 76 | Axis-Parallel Rectangle Packings |
| `RectanglePacking/Regions` | 37 | Shifted Box Packings, Region Compositions, and Uniform Grids |
| `RectanglePacking/Shelves` | 38 | Horizontal Shelves, Row Stacking, Measurable Area Bounds, and L-Shaped Containers |
| `SpherePackingBounds/BlichfeldtCohnElkiesDelsarte` | 77 | Metric Packing-Covering Duality and Blichfeldt, Cohn–Elkies, and Delsarte Packing Bounds |
| `SquarePacking/Basic` | 76 | Axis-Parallel Square Packings and the Optimal Square-Packing Function |
| `SquarePacking/Cornering` | 25 | Windowpane Cornering, Forced Core Relations, Column Bound, and Corner Frames |
| `SquarePacking/Oriented` | 90 | Arbitrarily-Oriented Planar Squares and Packings |
| `SquarePacking/SmallFormulas` | 25 | Exact Optimal Side Formulas for Six and Seven Squares |
| `SquarePacking/Strategies` | 131 | Packing Strategies, Chain Bounds, and Linear-Form Strategy Certificates |
| `TriangulationFaceBound` | 1 | Combinatorial Euler Face-Counting Bound for Triangulations with Boundary |

### Assouad, Box, and Hausdorff Dimensions, Metric Doubling, and Strict Separation

`PaperLib.Geometry.Packing.AssouadDoublingDimension.AssouadBoxDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/AssouadDoublingDimension/AssouadBoxDimension.lean) · 28 public theorems · 2 definitions · 846 lines

Unified metric-geometric theory built directly on the canonical `Metric` dimension API (`Metric.assouadDim`, `Metric.lowerBoxDim`, `Metric.upperBoxDim`) and `dimH`: quantitative Assouad dimension bound from metric doubling, the bounded-set dimension inequality chain $\dim_{\mathrm{H}} \le \underline{\dim}_{\mathrm{B}} \le \overline{\dim}_{\mathrm{B}} \le \dim_{\mathrm{A}}$, finite-union stability for Assouad and upper box dimensions, and sharp compact separation sets together with the unit-interval evaluation.

**Main definitions**

- `PaperLib.Metric.harmonicSet`: the compact harmonic set $\{0\} \cup \{1 / (n + 1) \mid n \in \mathbb{N}\} \subseteq \mathbb{R}$.
- `PaperLib.Metric.superExpBlockSet`: the compact super-exponential arithmetic block set in $[0, 1] \subseteq \mathbb{R}$.

**Main results**

- `PaperLib.Metric.assouadDim_univ_le_of_isDoublingWith`: quantitative Assouad dimension bound for a metric doubling space.
- `PaperLib.Metric.hausdorff_le_upperBox_le_assouadDim`, `PaperLib.Metric.dimensionChain_of_isBounded`: four-term dimension inequality chain on bounded subsets of metric spaces.
- `PaperLib.Metric.assouadDim_union`, `PaperLib.Metric.assouadDim_biUnion_finset`, `PaperLib.Metric.upperBoxDim_biUnion_finset_eq_sup`: finite-union stability for Assouad and upper box-counting dimensions.
- `PaperLib.Metric.harmonicSet_strict_dimension_separation`: strict separation $\dim_{\mathrm{H}} = 0 < \underline{\dim}_{\mathrm{B}} = \overline{\dim}_{\mathrm{B}} = 1/2 < \dim_{\mathrm{A}} = 1$ on `PaperLib.Metric.harmonicSet`.
- `PaperLib.Metric.superExpBlockSet_strict_dimension_separation`: strict separation $\dim_{\mathrm{H}} = \underline{\dim}_{\mathrm{B}} = \overline{\dim}_{\mathrm{B}} = 0 < \dim_{\mathrm{A}} = 1$ on `PaperLib.Metric.superExpBlockSet`.
- `PaperLib.Metric.unitInterval_dimension_chain_eq_one`: coincidence of all four dimensions at $1$ on $[0, 1] \subseteq \mathbb{R}$.

**Sources**: [Assouad 1983](https://doi.org/10.5802/aif.938), *Densité et dimension*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Blichfeldt, Minkowski-Gilbert-Varshamov, Classical Lattices, Construction A, and Delsarte Bounds

`PaperLib.Geometry.Packing.BlichfeldtMinkowskiHlawka.BlichfeldtRankinPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/BlichfeldtMinkowskiHlawka/BlichfeldtRankinPacking.lean) · 38 public theorems · 11 definitions · 1,428 lines

This module proves classical upper and lower bounds for Euclidean sphere packing, spherical codes, kissing numbers, and binary Construction A lattices under standard Lean axioms:

1. **Blichfeldt Overlap & Packing Upper Bound** (`blichfeldt_overlap_exists_fin`, `blichfeldt_densityOverlap_packingUpperBound`): lattice-point overlap principle, finite-region `IsSpherePacking` overlap bound, and `latticePackingDensity d ≤ ((d + 2) / 2) * 2 ^ (-d / 2)`.
2. **Minkowski-Gilbert-Varshamov Lower Bound** (`exists_maximal_saturated_spherePacking`, `minkowskiGilbert_spherePacking_expLowerBound`): Zorn existence of maximal `2r`-saturated sphere packings, `2 ^ (-d)` volume doubling bound, and ball-contained packings tending to `2 ^ (-d)`.
3. **Exact `D₄`, `E₈`, Leech (`Λ₂₄`), and Binary Construction A Lattices** (`e8EuclideanLattice`, `constructionALattice`, `extendedHamming8Code`, `leechE8_kissingLattice_densityCompute`): exact covolumes, minimal norms, center/packing densities (`1/8`, `1/16`, `1`; `π²/16`, `π⁴/384`, `π¹²/12!`), contact/kissing numbers (`24`, `240`, `196560`), and extended Hamming `[8, 4, 4]`.
4. **Rankin Bounds, Delsarte LP PSD Bound, and Unconditional `τ₈ = 240`** (`rankin_first_bound`, `rankin_orthoplex_bound`, `delsarte_lp_sphericalCode_featureMap_bound`, `delsarte_lp_sphericalCode_gegenbauer_bound`, `odlyzkoSloanePoly8`, `kissingNumber_eight_eq_240`).

**Public declarations** (extracted from source; the module docstring lists none)

`blichfeldt_overlap_exists_fin`, `blichfeldt_packing_density_upperBound`, `blichfeldt_latticePackingDensity_upperBound`, `blichfeldt_densityOverlap_packingUpperBound`, `exists_maximal_saturated_spherePacking`, `exists_univ_saturated_spherePacking`, `saturated_packing_volume_doubling_lowerBound`, `exists_ball_contained_packing_tendsto_two_pow_neg`, `minkowskiGilbert_spherePacking_expLowerBound`, `e8EuclideanLattice`, `e8EuclideanLattice_def`, `mem_e8EuclideanLattice_iff`, `covolume_e8EuclideanLattice`, `minNorm_e8EuclideanLattice`, `isSpherePacking_e8EuclideanLattice`, `volume_real_unitBall_eight`, `canonicalPackingDensity_e8EuclideanLattice`, `d4Lattice_centerDensity_and_kissing`, `contactDegree_e8EuclideanLattice_and_le_kissing`, `leechLattice_centerDensity_and_kissing`, `constructionALattice`, `constructionALattice_def`, `mem_constructionALattice_iff`, `covolume_constructionALattice`, `constructionALattice_minNorm_and_density`, `extendedHamming8Code`, `extendedHamming8Code_def`, `mem_extendedHamming8Code_iff`, `constructionALattice_extendedHamming8Code`, `rankin_first_bound`, `rankin_orthoplex_bound`, `delsarte_lp_sphericalCode_featureMap_bound`, `delsarte_lp_sphericalCode_gegenbauer_bound`, `odlyzkoSloanePoly8`, `odlyzkoSloanePoly8_def`, `odlyzkoSloanePoly8_eval`, `odlyzkoSloanePoly8_eval_nonpos`, `odlyzkoSloanePoly8_eval_one`, `odlyzkoSloaneCoeffs8`, `odlyzkoSloaneCoeffs8_def` …

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Odlyzko & Sloane 1979](https://doi.org/10.1016/0097-3165(79)90074-8), *New bounds on the number of unit spheres that can touch a unit sphere in n dimensions*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*


### Interstice Component Structure and Full Triangulation Disk Packing Realization

`PaperLib.Geometry.Packing.CirclePackingInterstices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/CirclePackingInterstices.lean) · 7 public theorems · 0 definitions · 1,327 lines

Completes the realization of a developing circle packing `(c, r)` (satisfying `hs_outer` and `hs_sum`) as:

1. `isOrientedTriangulationDiskPacking_of_isDevelopingPacking`: proves `interstice_adj`, `interstice_boundary`, and combines with `diskCirclePacking_of_isDevelopingPacking` and `respectsPlanarMapOrientation_of_isDevelopingPacking`.
2. `isRootedTriangulationPacking_of_isDevelopingPacking`: when `¬ onOuter M d_out ρ` and `c ρ = 0`, proves the half-plane interstice separation property `interstice_halfPlane` and assembles `IsRootedTriangulationPacking` (and `IsOrientedRootedTriangulationPacking`).

**Public declarations** (extracted from source; the module docstring lists none)

`isOrientedTriangulationDiskPacking_of_isDevelopingPacking`, `isRootedTriangulationPacking_of_isDevelopingPacking`

**Literature-linked results**

- *theorem, close match* — Characterization of connected components of the interstice complement inside unique open inner triangles or boundary caps, yielding IsOrientedTriangulationDiskPacking and IsRootedTriangulationPacking. (7 declarations; Stephenson 2005; Thurston 1979; Rodin & Sullivan 1987)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Rodin & Sullivan 1987](https://doi.org/10.4310/jdg/1214441375), *The convergence of circle packings to the Riemann mapping*


### Global Univalence and Disk Circle Packing Realization

`PaperLib.Geometry.Packing.CirclePackingUnivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/CirclePackingUnivalence.lean) · 8 public theorems · 0 definitions · 725 lines

Proves openness and frontier containment of `starRegion`, deduces that every open packing disk `Metric.ball (c v) (r v)` lies inside its own `starRegion`, and concludes that every developing circle packing satisfying the boundary and `2π` interior angle-sum conditions forms a genuine `DiskCirclePacking`.

**Public declarations** (extracted from source; the module docstring lists none)

`ball_subset_starRegion`, `disjoint_ball_of_isDevelopingPacking`, `adj_of_dist_eq_add_r`, `diskCirclePacking_of_isDevelopingPacking`

**Literature-linked results**

- *theorem, close match* — Openness and frontier containment of starRegion, inclusion of each packing disk in its star region, pairwise disjointness, exact edge-tangency characterization, and DiskCirclePacking realization. (8 declarations; Stephenson 2005; Thurston 1979; Rodin & Sullivan 1987)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Rodin & Sullivan 1987](https://doi.org/10.4310/jdg/1214441375), *The convergence of circle packings to the Riemann mapping*


### Delsarte Spherical-Code LP Bound, Schoenberg PSD, and Kissing Numbers in Dimensions 8 and 24

`PaperLib.Geometry.Packing.DelsarteGegenbauerCohnElk.DelsarteKissingBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/DelsarteGegenbauerCohnElk/DelsarteKissingBound.lean) · 55 public theorems · 9 definitions · 1,392 lines

Flags: 2 formalization caveats

Develops the Delsarte–Goethals–Seidel linear programming framework for Euclidean spherical codes and the exact kissing numbers $\tau(8) = 240$ and $\tau(24) = 196560$ under standard Lean axioms.

**Main declarations**

- `gegenbauerPoly`, `sphericalGegenbauerPoly`, `sphericalGegenbauerPoly_ode`, `normalizedTraceFreePoly_eq_sphericalGegenbauerPoly`: classical and normalized spherical Gegenbauer polynomials, bridging directly to the canonical compiling carrier `EuclideanGeometry.normalizedTraceFreePoly` (`PaperLib.Geometry.SpherePacking.DelsarteBound`).
- `gegenbauerPoly_positiveDefinite_schoenberg`: Schoenberg positive-semidefiniteness of Gegenbauer kernel matrices on unit spheres in $\mathbb{R}^n$ ($n \ge 2$).
- `delsarteGoethalsSeidel_sphericalCode_lpBound`, `rankin_simplex_bound`, `rankin_orthoplex_bound`: Delsarte–Goethals–Seidel LP bound and sharp Rankin simplex and orthoplex bounds with witnesses.
- `odlyzkoSloaneEightPoly_certificate`, `odlyzkoSloaneLeechPoly_certificate`, `delsarteKissing_e8Is240_leechIs196560_exact`: Odlyzko–Sloane / Levenshtein LP certificates and exact kissing numbers $\tau(8) = 240$ ($E_8$ root shell) and $\tau(24) = 196560$ (Leech lattice).

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Odlyzko & Sloane 1979](https://doi.org/10.1016/0097-3165(79)90074-8), *New bounds on the number of unit spheres that can touch a unit sphere in n dimensions*


### Developing Circle Packings and Möbius Invariance of Planar Map Orientation

`PaperLib.Geometry.Packing.DevelopingCirclePacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/DevelopingCirclePacking.lean) · 10 public theorems · 1 definitions · 1,140 lines

This module establishes:

1. **Möbius invariance of counterclockwise planar map orientation**: `respectsPlanarMapOrientation_diskMobius`, via the exact characterization of strict cyclic order on a Euclidean circle by `IsPosOrientedTriple` and homotopy invariance under `diskMobius`.
2. **Developing circle packings**: `IsDevelopingPacking M d_out s c r`, its `diskMobius` invariance, its uniqueness up to a unique `diskMobius` automorphism (`isDevelopingPacking_unique_mobius`), and the `3`-vertex base case (`exists_isDevelopingPacking_card_three`).

**Main declarations**

- `PaperLib.CirclePacking.respectsPlanarMapOrientation_diskMobius`: `diskMobius` preserves `PlanarPacking.RespectsPlanarMapOrientation`.
- `PaperLib.CirclePacking.IsDevelopingPacking`: developing map of hyperbolic circle packing disks.
- `PaperLib.CirclePacking.isDevelopingPacking_unique_mobius`: uniqueness of developing packings up to a unique `diskMobius` automorphism.
- `PaperLib.CirclePacking.exists_isDevelopingPacking_card_three`: `3`-vertex base case for developing circle packings.

**Literature-linked results**

- *theorem, close match* — Möbius invariance of planar-map orientation, uniqueness of developing packings up to disk Möbius automorphisms, and the three-vertex base case. (10 declarations; Stephenson 2005; Thurston 1979; Beardon 1983)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*


### Existence of Developing Circle Packings

`PaperLib.Geometry.Packing.DevelopingPackingExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/DevelopingPackingExistence.lean) · 1 public theorems · 0 definitions · 1,388 lines

This module proves `exists_isDevelopingPacking`: for every finite combinatorial triangulation with boundary `(M, d_out)` and every hyperbolic radius assignment `s : V → [0, 1)` satisfying `vertexAngleSum M s v = 2 * π` at every interior vertex, there exists a developing circle packing `IsDevelopingPacking M d_out s c r`.

**Main results**

- `PaperLib.CirclePacking.exists_isDevelopingPacking`: existence of a developing circle packing.

**Literature-linked results**

- *theorem, close match* — Inductive existence of a developing circle packing for any finite triangulation with boundary and interior-2π hyperbolic radius assignment. (1 declaration; Stephenson 2005; Thurston 1979; Andreev 1970)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Andreev 1970](https://doi.org/10.1070/sm1970v010n03abeh001677), *On convex polyhedra in Lobačevskiĭ spaces*


### Hyperbolic Disk Parameters, Möbius Pair Rigidity, and Tangent Triples

`PaperLib.Geometry.Packing.HyperbolicDiskGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/HyperbolicDiskGeometry.lean) · 29 public theorems · 3 definitions · 1,203 lines

Flags: 2 formalization caveats

Establishes the hyperbolic geometry of mutually externally tangent disks in the Poincaré disk $\mathbb{D}$:

1. **Hyperbolic disk parameter (`PaperLib.CirclePacking.diskParam`)**: assigns to each disk $B(a, r) \subseteq \mathbb{D}$ its Möbius-invariant parameter $s(a, r) = ((1 - r)^2 - \|a\|^2) / ((1 + r)^2 - \|a\|^2) \in [0, 1)$, vanishing iff the disk is a horocycle ($\|a\| + r = 1$).
2. **Group laws and orientation preservation**: composition and inverse laws for `diskMobius`, preservation of external tangency, and preservation of positive triple orientation (`PaperLib.CirclePacking.IsPosOrientedTriple`) via a homotopy-IVT argument.
3. **Uniform tangency-at-origin normalization and unique oriented third disk**: every externally tangent pair $(C_0, C_1)$ in $\overline{\mathbb{D}}$ (interior or horocycle, without case splits) is carried by a unique `diskMobius` automorphism to the canonical pair touching at $0$, yielding both Möbius pair rigidity (`PaperLib.CirclePacking.exists_diskMobius_of_tangent_pair`) and the unique positively oriented third tangent disk (`PaperLib.CirclePacking.existsUnique_third_disk`).
4. **Origin angle formula (`PaperLib.CirclePacking.ccwAngle_eq_hypAngle_of_origin`)**: when $C_0$ is centered at $0$, the counterclockwise angle from $C_1$ to $C_2$ equals `hypAngle (diskParam 0 r₀) (diskParam c₁ r₁) (diskParam c₂ r₂)`.

**Main definitions**

- `PaperLib.CirclePacking.diskParam`: Möbius-invariant hyperbolic radius parameter of a disk in $\overline{\mathbb{D}}$.
- `PaperLib.CirclePacking.IsPosOrientedTriple`: strict counterclockwise orientation predicate for three centers in $\mathbb{C}$.

**Main results**

- `PaperLib.CirclePacking.diskParam_diskMobius`: Möbius invariance of `diskParam`.
- `PaperLib.CirclePacking.diskMobius_preserves_isPosOrientedTriple`: every `diskMobius` preserves the orientation of mutually externally tangent triples.
- `PaperLib.CirclePacking.exists_diskMobius_of_tangent_pair`, `PaperLib.CirclePacking.eq_of_diskMobius_eq_on_tangent_pair`: transitivity and rigidity of `diskMobius` on externally tangent pairs.
- `PaperLib.CirclePacking.existsUnique_third_disk`: existence and uniqueness of the positively oriented third mutually tangent disk with prescribed parameter `s₂ ∈ [0, 1)`.
- `PaperLib.CirclePacking.ccwAngle_eq_hypAngle_of_origin`: exact identification of `ccwAngle` with `hypAngle` at the origin.

**Literature-linked results**

- *theorem, close match* — Möbius invariance of diskParam, simple transitivity of diskMobius on ordered tangent pairs, unique positively oriented third disk, and Euclidean-hyperbolic angle identification at the origin. (29 declarations; Beardon 1983; Stephenson 2005)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Hyperbolic Triangle Angles and Exact Half-Angle Identities

`PaperLib.Geometry.Packing.HyperbolicPackingAngles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/HyperbolicPackingAngles.lean) · 25 public theorems · 2 definitions · 792 lines

Flags: 2 formalization caveats

Develops the hyperbolic angle calculus for the Koebe--Andreev--Thurston circle packing theorem on finite combinatorial triangulations with boundary:

**Main definitions**

- `PaperLib.CirclePacking.hypAngle`: hyperbolic angle at vertex $0$ of a mutually tangent triple with parameters $(s_0, s_1, s_2) \in [0, 1)^3$.
- `PaperLib.CirclePacking.hypAngleSum`: sum of the three interior hyperbolic angles of a triangle.

**Main results**

- `PaperLib.CirclePacking.hypAngle_strictMono_left`, `PaperLib.CirclePacking.hypAngle_strictAnti_mid`, `PaperLib.CirclePacking.hypAngle_strictAnti_right`: strict monotonicity of hyperbolic angles.
- `PaperLib.CirclePacking.cos_hypAngleSum_div_two`, `PaperLib.CirclePacking.hypAngleSum_lt_pi`, `PaperLib.CirclePacking.hypAngleSum_strictMono_left`: hyperbolic area monotonicity via the exact half-sum cosine factorization.
- `PaperLib.CirclePacking.cos_hypAngle_div_two_le`, `PaperLib.CirclePacking.cos_hypAngle_add_div_two_le`, `PaperLib.CirclePacking.cos_hypAngleSum_div_two_le`: uniform degeneration bounds as $s \to 1^-$.

**Literature-linked results**

- *theorem, exact match* — Positivity, continuity, strict monotonicity, exact half-angle formulas, area monotonicity, and degeneration bounds for hyperbolic packing angles. (25 declarations; Stephenson 2005; Thurston 1979)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


### Dimension-16 Kissing Number SDP Upper Bound (Machado--de Oliveira Filho)

`PaperLib.Geometry.Packing.KissingSixteen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/KissingSixteen.lean) · 6 public theorems · 0 definitions · 134 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

Pillar module recording the Machado--de Oliveira Filho (2018) symmetry-reduced three-point semidefinite programming upper bound `kissingNumber 16 ≤ 7332` via `megatheorem`, its `@[megatheorem_corollary]` Solymosi--Wong closed-ball consequences (`m ≤ 7333` and `m ≤ 7332`), and unmarked (under standard Lean axioms) positivity (via the Barnes--Wall lower bound) and hypothesis-sharpness witnesses in `EuclideanSpace ℝ (Fin 16)`.

**Megatheorems (literature results taken as axioms)**

- `machadoOliveiraFilho_kissingNumber_sixteen_le` — Machado--de Oliveira Filho (2018) dimension-16 kissing number upper bound [Caluza Machado & de Oliveira Filho 2018]

**Main results**

- `PaperLib.Geometry.Packing.machadoOliveiraFilho_kissingNumber_sixteen_le`: canonical `megatheorem` asserting `kissingNumber 16 ≤ 7332` (Machado--de Oliveira Filho 2018).
- `PaperLib.Geometry.Packing.card_closedBalls_le_7333_dim16`, `PaperLib.Geometry.Packing.card_closedBalls_le_7333_dim16_of_pairwise_ne`, `PaperLib.Geometry.Packing.card_closedBalls_le_7332_dim16_of_ne`: `@[megatheorem_corollary]` closed-ball cardinality bounds in `EuclideanSpace ℝ (Fin 16)`.
- `PaperLib.Geometry.Packing.kissingNumber_sixteen_pos`, `PaperLib.Geometry.Packing.exists_closedBalls_gt_7333_dim16_of_not_injective`, `PaperLib.Geometry.Packing.exists_closedBalls_gt_7333_dim16_of_ball_mem`: unmarked positivity and hypothesis-sharpness witnesses under standard Lean axioms in `EuclideanSpace ℝ (Fin 16)`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized Machado–de Oliveira Filho (2018) dimension-16 kissing number upper bound (kissingNumber 16 ≤ 7332) obtained via symmetry-reduced Bachoc–Vallentin three-point semidefinite programming and verified rational positive-semidefinite block certificates. (1 declaration; Caluza Machado & de Oliveira Filho 2018)
- *theorem, close match* — Solymosi–Wong closed-ball kissing cardinality corollaries and hypothesis-sharpness counterexamples in dimension 16 derived from the Machado–de Oliveira Filho upper bound. (5 declarations; Caluza Machado & de Oliveira Filho 2018; Solymosi & Wong 2018)
- *theorem, close match* — Positivity of kissingNumber 16 deduced under standard Lean axioms from the Barnes–Wall lower bound (4320 ≤ kissingNumber 16). (1 declaration; Barnes & Wall 1959)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Bezdek 2013](https://doi.org/10.1007/978-1-4614-8118-8), *Lectures on Sphere Arrangements – the Discrete Geometric Side*; [Bachoc & Vallentin 2008](https://doi.org/10.1090/s0894-0347-07-00589-9), *New upper bounds for kissing numbers from semidefinite programming*; [Caluza Machado & de Oliveira Filho 2018](https://doi.org/10.1080/10586458.2017.1286273), *Improving the Semidefinite Programming Bound for the Kissing Number by Exploiting Polynomial Symmetry*; [Solymosi & Wong 2018](https://doi.org/10.1007/s10474-018-0831-x), *An application of kissing number in sum-product estimates*; [Barnes & Wall 1959](https://doi.org/10.1017/s1446788700025064), *Some extreme forms defined in terms of Abelian groups*


### Rigidity and Möbius Uniqueness of Oriented Triangulation Disk Packings

`PaperLib.Geometry.Packing.OrientedPackingRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/OrientedPackingRigidity.lean) · 9 public theorems · 0 definitions · 1,253 lines

This module proves that every oriented triangulation disk packing `IsOrientedTriangulationDiskPacking M d_out c r` of a finite triangulation with boundary `(M, d_out)` is a developing circle packing (`IsDevelopingPacking`) whose hyperbolic radii `s v = diskParam (c v) (r v)` satisfy `vertexAngleSum M s v = 2 * π` at every interior vertex. Combining this with uniqueness of Perron hyperbolic packing radii (`hyperbolicPackingRadii_unique`) and Möbius uniqueness of developing packings (`isDevelopingPacking_unique_mobius`) yields the Möbius uniqueness part of the Koebe–Andreev–Thurston circle packing theorem.

**Main results**

- `PaperLib.CirclePacking.ccwAngle_eq_of_exp_eq`: characterizing `ccwAngle` via exponentials.
- `PaperLib.CirclePacking.sum_ccwAngle_cycle_eq_two_pi`: monotonicity and `2π` angle sum for strictly cyclic CCW configurations of nonzero vectors.
- `PaperLib.CirclePacking.isOrientedTriangulationDiskPacking_to_isDevelopingPacking`: every oriented triangulation disk packing is a developing packing with interior angle sum `2π`.
- `PaperLib.CirclePacking.koebe_andreev_thurston_mobius_unique`: any two oriented triangulation disk packings of `(M, d_out)` differ by a disk Möbius automorphism `diskMobius θ w`.

**Literature-linked results**

- *theorem, close match* — Conversion of any oriented triangulation disk packing into a developing packing with interior angle sum 2π and global Möbius uniqueness for the Koebe-Andreev-Thurston theorem. (9 declarations; Stephenson 2005; Thurston 1979; Andreev 1970; Rodin & Sullivan 1987)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Rodin & Sullivan 1987](https://doi.org/10.4310/jdg/1214441375), *The convergence of circle packings to the Riemann mapping*; [Andreev 1970](https://doi.org/10.1070/sm1970v010n03abeh001677), *On convex polyhedra in Lobačevskiĭ spaces*


### Euclidean Angle and Cyclic Permutation Helpers for Circle Packings

`PaperLib.Geometry.Packing.PackingAngleGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/PackingAngleGeometry.lean) · 13 public theorems · 1 definitions · 710 lines

This module collects elementary complex-plane angle identities and finite permutation cycle equivalences used to establish boundary winding and univalence of developing circle packings:

1. `permCycleEquiv`: bijection between `Fin (Function.minimalPeriod σ x)` and the `σ`-cycle of `x`.
2. `sum_ccwAngle_triangle_eq_pi`: interior CCW angles of a positively oriented triangle sum to `π`.
3. `horocycle_pair_turning_angle`: turning-angle identity for two externally tangent horocycles.
4. `ccwAngle_outer_inner_dart_lt`: strict radial ordering of inner neighbor rays at a boundary horocycle relative to its outward boundary tangency direction.
5. `sum_ccwAngle_cycle_converse`: a cyclic sequence of nonzero rays with positive consecutive CCW angles summing to `2π` is strictly cyclically CCW-ordered.

**Public declarations** (extracted from source; the module docstring lists none)

`permCycleEquiv`

**Literature-linked results**

- *theorem, close match* — Triangle angle sums, horocycle pair turning angles, outer-inner ray angle bounds, and converse cyclic ordering criteria for rays summing to 2π. (13 declarations; Stephenson 2005; Beardon 1983)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


### Boundary Winding and Orientation of Developing Circle Packings

`PaperLib.Geometry.Packing.PackingBoundaryWinding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/PackingBoundaryWinding.lean) · 3 public theorems · 1 definitions · 1,070 lines

This module proves that every developing circle packing `(c, r)` of a finite combinatorial triangulation with boundary `(M, d_out)` satisfying `s v = 0` on the outer face and `vertexAngleSum M s v = 2 * π` at all interior vertices respects the planar-map orientation (`RespectsPlanarMapOrientation M d_out c`), has nonzero outer centers, and has pairwise distinct outward boundary tangency directions `unitDir (c d.fst)` winding once counterclockwise around `∂𝔻`.

**Public declarations** (extracted from source; the module docstring lists none)

`respectsPlanarMapOrientation_of_isDevelopingPacking`

**Literature-linked results**

- *theorem, close match* — Proof that every developing circle packing with outer horocycles and interior 2π angle sums respects planar-map orientation and has boundary tangency directions winding once around ∂𝔻. (3 declarations; Stephenson 2005; Thurston 1979)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*


### Base Point and Local Segment Tools for Developing Packing Covering Multiplicity

`PaperLib.Geometry.Packing.PackingCoverBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/PackingCoverBase.lean) · 11 public theorems · 0 definitions · 858 lines

Constructs a base point `z₀ ∈ unitDisk \ packingSkeleton M d_out c` with `coverCount M d_out c z₀ = 1` for any developing circle packing `(c, r)` of a finite triangulation with boundary `(M, d_out)`, and establishes the 1D local constancy lemma, generic parabola line-avoidance lemma, and open-segment boundary disjointness lemmas used in `PackingCoverCount`.

**Literature-linked results**

- *theorem, close match* — Existence of a base point off the 1-skeleton with covering multiplicity 1, 1D local constancy away from finite jump sets, and boundary-cap open-segment disjointness. (11 declarations; Stephenson 2005; Thurston 1979)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*


### Global Unit-Disk Covering Multiplicity for Developing Circle Packings

`PaperLib.Geometry.Packing.PackingCoverCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/PackingCoverCount.lean) · 3 public theorems · 0 definitions · 854 lines

Proves `coverCount_eq_one` and `mem_unique_region_of_mem_unitDisk_diff_skeleton`: for any developing circle packing `(c, r)` of a finite triangulation with boundary `(M, d_out)` satisfying `s v = 0` on the outer face and `vertexAngleSum M s v = 2 * π` at every interior vertex, every point `z ∈ unitDisk \ packingSkeleton M d_out c` lies in a unique open inner triangle or open boundary cap.

**Public declarations** (extracted from source; the module docstring lists none)

`coverCount_eq_one`, `mem_unique_region_of_mem_unitDisk_diff_skeleton`

**Literature-linked results**

- *theorem, close match* — Invariance of coverCount along generic transverse segments and conclusion that every point of 𝔻 off the 1-skeleton belongs to a unique inner triangle or boundary cap. (3 declarations; Stephenson 2005; Thurston 1979)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*


### Regions and Local Boundary Behavior of Developing Circle Packings

`PaperLib.Geometry.Packing.PackingRegionCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/PackingRegionCovering.lean) · 51 public theorems · 6 definitions · 1,004 lines

Flags: 3 formalization caveats

This module defines the open inner triangles (`openTriOfDart`, `openTri`), open boundary caps (`openCap`), 1-skeleton (`packingSkeleton`), and region covering count (`coverCount`) associated with a developing circle packing of a combinatorial triangulation with boundary `(M, d_out)`, and establishes local boundary and side-flip lemmas for these regions.

**Main definitions**

- `cross2`: 2D signed area / cross product of complex numbers.
- `openTriOfDart`, `openTri`: open inner triangles indexed by darts and face orbits.
- `openCap`: open boundary cap in `unitDisk` associated to an outer dart.
- `packingSkeleton`: union of all closed edge segments and outer radial segments.
- `coverCount`: number of open inner triangles and open boundary caps containing a point `z : ℂ`.

**Main results**

- `barycentric_sum`, `barycentric_combo`, `norm_le_max_of_mem_openTri`: barycentric identities and norm bound for points in an open positively oriented triangle.
- `openTri_eq_openTriOfDart`, `isOpen_openTri`, `isOpen_openCap`, `openCap_subset_unitDisk`: basic topological properties and well-definedness of the regions.
- `coverCount_eq_card_add_card`: unfolding `coverCount` as a sum of filtered cardinalities.
- `mem_tri_boundary_of_closure_diff`, `eventually_mem_openTriOfDart_const`, `eventually_mem_openTriOfDart_openSegment`: boundary characterization, local constancy, and side-flip across open edge segments for inner triangles.
- `eventually_mem_openCap_openSegment_edge`, `eventually_mem_openCap_openSegment_u0`, `eventually_mem_openCap_openSegment_u1`, `mem_cap_boundary_of_closure_diff`, `eventually_mem_openCap_const`: local side-flip, boundary characterization, and local constancy for open boundary caps in `unitDisk`.

**Literature-linked results**

- *theorem, close match* — Openness, boundary-closure characterization, and local segment crossing behavior of inner triangles and outer boundary caps. (51 declarations; Stephenson 2005; Thurston 1979)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*


### Global Univalence and Disk Circle Packing Realization

`PaperLib.Geometry.Packing.PackingStarRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/PackingStarRegion.lean) · 22 public theorems · 4 definitions · 1,123 lines

Derives the global `DiskCirclePacking` structure (pairwise disjoint open disks, exact tangency iff graph adjacency, boundary tangency to `∂𝔻`, and strict interior containment) for any developing circle packing satisfying the boundary and `2π` interior angle-sum conditions.

**Public declarations** (extracted from source; the module docstring lists none)

`isTriIncident`, `isCapIncident`, `starOpen`, `starRegion`

**Literature-linked results**

- *theorem, close match* — Containment of the packing 1-skeleton in closed packing disks, center containment in starRegion, and small-ball inclusion preliminaries. (22 declarations; Stephenson 2005; Thurston 1979)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*


### Perron's Method for Hyperbolic Circle Packing Radii

`PaperLib.Geometry.Packing.PerronPackingRadii` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/PerronPackingRadii.lean) · 3 public theorems · 1 definitions · 903 lines

Flags: 1 formalization caveat

Constructs and proves uniqueness of the interior hyperbolic radius parameters $s : V \to [0, 1)$ for a finite combinatorial triangulation with boundary `(M, d_out)` satisfying $s(v) = 0$ on the outer boundary (`onOuter M d_out`) and total angle $\Theta_v(s) = 2\pi$ at every interior vertex.

**Main definitions**

- `PaperLib.CirclePacking.vertexAngleSum`: total hyperbolic angle around a vertex `v` in a planar map `M`.

**Main results**

- `PaperLib.CirclePacking.hyperbolicPackingRadii_unique`: uniqueness of interior hyperbolic packing radii with prescribed boundary parameters.
- `PaperLib.CirclePacking.exists_hyperbolicPackingRadii`: existence of hyperbolic packing radii vanishing on the outer boundary via Perron's method.

**Literature-linked results**

- *theorem, exact match* — Uniqueness and existence of interior hyperbolic circle packing radii vanishing on the outer boundary and summing to 2π at every interior vertex. (3 declarations; Thurston 1979; Stephenson 2005; Collins & Stephenson 2003)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Collins & Stephenson 2003](https://doi.org/10.1016/s0925-7721(02)00099-8), *A circle packing algorithm*


### Axis-Parallel Rectangle Packings

`PaperLib.Geometry.Packing.RectanglePacking.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/RectanglePacking/Basic.lean) · 76 public theorems · 5 definitions · 1,000 lines

Foundational geometry and measure theory of fixed-orientation and rotatable axis-parallel rectangle packings in `[0, W] × [0, H]`, including open-interior disjointness characterizations, the exact bridge to axis-parallel square packings, geometric and combinatorial invariances, Lebesgue area lower bounds and summability, and concrete non-vacuity, rotation-essential, and area-obstruction witnesses.

**Main declarations**

- `IsAxisParallelRectPacking`, `HasAxisParallelRectPacking`, `IsAxisParallelRotatableRectPacking`, `HasAxisParallelRotatableRectPacking`
- `isAxisParallelRectPacking_iff_Icc_disjoint_Ioo`, `isAxisParallelRotatableRectPacking_iff_Icc_disjoint_Ioo`
- `isAxisParallelRectPacking_self_iff_square`, `hasAxisParallelRectPacking_self_iff_square`, `isAxisParallelRotatableRectPacking_self_iff_square`, `hasAxisParallelRotatableRectPacking_self_iff_square`
- `IsAxisParallelRectPacking.mono_box`, `IsAxisParallelRectPacking.mono_dims`, `IsAxisParallelRectPacking.smul_prod`, `IsAxisParallelRectPacking.smul`, `IsAxisParallelRectPacking.reflect_x`, `IsAxisParallelRectPacking.reflect_y`, `IsAxisParallelRectPacking.swap_axes`, `IsAxisParallelRectPacking.comp_injective`, `HasAxisParallelRectPacking.of_pos_support_equiv`, `HasAxisParallelRotatableRectPacking.of_pos_support_equiv_or_swap`, `HasAxisParallelRectPacking.of_zero_outside`, `hasAxisParallelRectPacking_zero` (and corresponding rotatable variants)
- `sum_mul_le_mul_of_isAxisParallelRectPacking`, `sum_mul_le_mul_of_isAxisParallelRotatableRectPacking`, `summable_mul_and_tsum_le_of_hasAxisParallelRectPacking`, `summable_mul_and_tsum_le_of_hasAxisParallelRotatableRectPacking`

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Moon & Moser 1967](https://doi.org/10.4064/cm-17-1-103-110), *Some packing and covering theorems*; [Huang & Korf 2013](https://doi.org/10.1613/jair.3735), *Optimal Rectangle Packing: An Absolute Placement Approach*; [Jansen & Solis-Oba 2009](https://doi.org/10.1016/j.disopt.2009.04.001), *Rectangle packing with one-dimensional resource augmentation*


### Shifted Box Packings, Region Compositions, and Uniform Grids

`PaperLib.Geometry.Packing.RectanglePacking.Regions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/RectanglePacking/Regions.lean) · 37 public theorems · 4 definitions · 754 lines

Shifted-box rectangle packings, translation equivalences, sub-box monotonicity, empty-box replacement, disjoint-box two-region composition, and uniform grid packings for fixed-orientation and rotatable axis-parallel rectangles.

**Main declarations**

- Shifted box packings: `IsAxisParallelRectPackingInBox`, `HasAxisParallelRectPackingInBox`, `IsAxisParallelRotatableRectPackingInBox`, `HasAxisParallelRotatableRectPackingInBox`, `isAxisParallelRectPackingInBox_zero`, `isAxisParallelRectPackingInBox_iff_shift`, `isAxisParallelRectPackingInBox_add_iff`, `hasAxisParallelRectPackingInBox_iff`, `isAxisParallelRotatableRectPackingInBox_zero`, `isAxisParallelRotatableRectPackingInBox_iff_shift`, `isAxisParallelRotatableRectPackingInBox_add_iff`, `hasAxisParallelRotatableRectPackingInBox_iff`, `isAxisParallelRectPackingInBox_iff_Icc_disjoint_Ioo`, `isAxisParallelRotatableRectPackingInBox_iff_Icc_disjoint_Ioo`, `IsAxisParallelRectPackingInBox.mono_subbox`, `HasAxisParallelRectPackingInBox.mono_subbox`, `IsAxisParallelRotatableRectPackingInBox.mono_subbox`, `HasAxisParallelRotatableRectPackingInBox.mono_subbox`
- Two-region composition and empty-box replacement: `isAxisParallelRectPacking_emptyBox_replace`, `hasAxisParallelRectPacking_emptyBox_replace`, `isAxisParallelRotatableRectPacking_emptyBox_replace`, `hasAxisParallelRotatableRectPacking_emptyBox_replace`, `isAxisParallelRectPacking_sum_of_disjoint_boxes`, `hasAxisParallelRectPacking_sum_of_disjoint_boxes`, `isAxisParallelRotatableRectPacking_sum_of_disjoint_boxes`, `hasAxisParallelRotatableRectPacking_sum_of_disjoint_boxes`
- Uniform grid packing: `isAxisParallelRectPacking_grid`, `hasAxisParallelRectPacking_of_card_le_grid`, `hasAxisParallelRotatableRectPacking_of_card_le_grid`

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Moon & Moser 1967](https://doi.org/10.4064/cm-17-1-103-110), *Some packing and covering theorems*; [Huang & Korf 2013](https://doi.org/10.1613/jair.3735), *Optimal Rectangle Packing: An Absolute Placement Approach*; [Jansen & Solis-Oba 2009](https://doi.org/10.1016/j.disopt.2009.04.001), *Rectangle packing with one-dimensional resource augmentation*


### Horizontal Shelves, Row Stacking, Measurable Area Bounds, and L-Shaped Containers

`PaperLib.Geometry.Packing.RectanglePacking.Shelves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/RectanglePacking/Shelves.lean) · 38 public theorems · 2 definitions · 992 lines

Horizontal shelf placements, finite and countable vertical row stacking, measurable-region Lebesgue area bounds, exact Lebesgue measure and packing containment for $L$-shaped containers, and concrete grid and $L$-shaped packing witnesses.

**Main declarations**

- Shelves & rows: `isAxisParallelRectPacking_shelf_fin`, `isAxisParallelRectPacking_shelf_nat`, `isAxisParallelRectPacking_shelf_nat_of_sum_range_le`, `exists_isAxisParallelRectPacking_stack_rows_fin`, `hasAxisParallelRectPacking_stack_rows_fin`, `exists_isAxisParallelRotatableRectPacking_stack_rows_fin`, `hasAxisParallelRotatableRectPacking_stack_rows_fin`, `exists_isAxisParallelRectPacking_stack_rows_nat`, `hasAxisParallelRectPacking_stack_rows_nat`, `exists_isAxisParallelRectPacking_stack_rows_nat_of_sum_range_le`, `hasAxisParallelRectPacking_stack_rows_nat_of_sum_range_le`, `exists_isAxisParallelRotatableRectPacking_stack_rows_nat`, `hasAxisParallelRotatableRectPacking_stack_rows_nat`, `exists_isAxisParallelRotatableRectPacking_stack_rows_nat_of_sum_range_le`, `hasAxisParallelRotatableRectPacking_stack_rows_nat_of_sum_range_le`, `hasAxisParallelRectPacking_shelves_fin`, `hasAxisParallelRotatableRectPacking_shelves_fin`, `hasAxisParallelRectPacking_shelves_nat`, `hasAxisParallelRotatableRectPacking_shelves_nat`
- Area & $L$-shape: `rectClosedRegion`, `lShapedContainer`, `sum_mul_pos_le_volume_of_subset_measurable`, `sum_mul_le_volume_of_subset_measurable`, `tsum_mul_pos_le_volume_of_subset_measurable`, `tsum_mul_le_volume_of_subset_measurable`, `sum_mul_le_volume_of_isAxisParallelRectPacking`, `tsum_mul_le_volume_of_isAxisParallelRectPacking`, `sum_mul_le_volume_of_isAxisParallelRotatableRectPacking`, `tsum_mul_le_volume_of_isAxisParallelRotatableRectPacking`, `isCompact_lShapedContainer`, `measurableSet_lShapedContainer`, `lShapedContainer_subset_square`, `volume_lShapedContainer`, `exists_lShaped_packing_of_three`, `exists_lShaped_rotatable_packing_of_three`, `tsum_mul_le_of_lShaped_rotatable_packing`

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Moon & Moser 1967](https://doi.org/10.4064/cm-17-1-103-110), *Some packing and covering theorems*; [Coffman, Flajolet, Flatto & Hofri 1998](https://doi.org/10.1017/s0269964800005258), *The Maximum of a Random Walk and Its Application to Rectangle Packing*; [Jansen & Solis-Oba 2009](https://doi.org/10.1016/j.disopt.2009.04.001), *Rectangle packing with one-dimensional resource augmentation*


### Metric Packing-Covering Duality and Blichfeldt, Cohn–Elkies, and Delsarte Packing Bounds

`PaperLib.Geometry.Packing.SpherePackingBounds.BlichfeldtCohnElkiesDelsarte` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/SpherePackingBounds/BlichfeldtCohnElkiesDelsarte.lean) · 77 public theorems · 6 definitions · 1,446 lines

Flags: 1 formalization caveat

Unified treatment of classical sphere-packing and code-packing bounds across metric, measure-theoretic, Euclidean, Fourier-analytic, and positive-definite kernel settings:

1. **Metric packings, coverings, and two-radius duality**: `IsMetricPacking`, `IsMetricCovering`, `metricPackingNumber`, `metricCoveringNumber`, bridges to `Metric.coveringNumber`, `Metric.packingNumber`, and `EuclideanGeometry.IsSpherePacking`, finiteness on totally bounded and compact sets, two-radius packing-covering duality (`packingCovering_duality_twoRadius`), and reverse two-radius duality (`metricPackingNumber_le_metricCoveringNumber_of_lt`).
2. **Gilbert–Varshamov greedy packing and Minkowski lower density bound**: measure-theoretic greedy packing lower bound (`gilbertVarshamov_greedy_packing_ge`), finite-set counting specialization (`gilbertVarshamov_finset_card_ge`), Euclidean Minkowski `2 ^ (-d)` lower density bound (`minkowski_two_pow_neg_lower_density_bound`), and ball-contained packing density bound (`exists_ball_contained_packing_minkowski_density`).
3. **Blichfeldt's mass-transport overlap and upper density bound**: parabolic overlap weight `blichfeldtWeight`, pointwise overlap bound (`sum_blichfeldtWeight_le_one`), layercake integral evaluation (`integral_blichfeldtWeight_eq`), bounded-domain overlap density bound (`blichfeldt_overlap_density_le`), and Euclidean lattice packing upper bound (`latticePackingDensity_le_blichfeldt`).
4. **Cohn–Elkies periodic Fourier LP bound and Delsarte kernel LP bound**: periodic packing predicate `IsPeriodicPacking`, Poisson summation upper bound (`cohnElkies_poisson_upperBound`), volume-density corollary (`cohnElkies_periodic_density_le`) with Gaussian witness, and finite positive-definite kernel LP bound (`delsarte_lp_packing_card_le`) with Walsh–Hadamard witness.

**Public declarations** (extracted from source; the module docstring lists none)

`IsMetricPacking`, `isMetricPacking_def`, `isMetricPacking_iff`, `IsMetricPacking.subset`, `IsMetricPacking.pairwise`, `IsMetricPacking.dist_le`, `IsMetricPacking.disjoint_ball`, `IsMetricPacking.pairwiseDisjoint_ball`, `IsMetricPacking.mono_set`, `IsMetricPacking.subset_mono`, `IsMetricPacking.anti_radius`, `isMetricPacking_empty`, `isMetricPacking_empty_left_iff`, `isMetricPacking_singleton_iff`, `isMetricPacking_univ_iff_isSpherePacking`, `IsMetricPacking.isSpherePacking`, `isMetricPacking_of_isSpherePacking`, `IsMetricCovering`, `isMetricCovering_def`, `isMetricCovering_iff`, `IsMetricCovering.subset`, `IsMetricCovering.exists_dist_le`, `IsMetricCovering.subset_iUnion_closedBall`, `isMetricCovering_iff_subset_iUnion_closedBall`, `IsMetricCovering.mono_radius`, `IsMetricCovering.mono_cover`, `isMetricCovering_empty_left`, `isMetricCovering_empty_right_iff`, `isMetricCovering_singleton_self`, `isMetricCovering_self`, `isMetricCovering_coe_iff_isCover`, `metricPackingNumber`, `metricPackingNumber_def`, `metricCoveringNumber`, `metricCoveringNumber_def`, `IsMetricPacking.encard_le_metricPackingNumber`, `IsMetricCovering.metricCoveringNumber_le_encard`, `metricPackingNumber_empty`, `metricCoveringNumber_empty`, `metricPackingNumber_mono_set` …

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*


### Axis-Parallel Square Packings and the Optimal Square-Packing Function

`PaperLib.Geometry.Packing.SquarePacking.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/SquarePacking/Basic.lean) · 76 public theorems · 9 definitions · 1,469 lines

Flags: 1 formalization caveat

Foundational geometry and analysis of axis-parallel square packings in `[0, L]^2`, the Moon–Moser shelf-packing theorem, the optimal square-packing side function `optSquareSide`, truncation limits, and the closed convex cone `ell2DecCone` of nonincreasing nonnegative sequences in `ℓ²(ℕ, ℝ)`.

**Main declarations**

- `IsAxisParallelSquarePacking`, `HasAxisParallelSquarePacking`, `isAxisParallelSquarePacking_iff_Icc_disjoint_Ioo`, `IsAxisParallelSquarePacking.mono_side`, `IsAxisParallelSquarePacking.mono_sides`, `IsAxisParallelSquarePacking.smul`, `IsAxisParallelSquarePacking.reflect_x`, `IsAxisParallelSquarePacking.reflect_y`, `IsAxisParallelSquarePacking.swap_axes`, `IsAxisParallelSquarePacking.comp_injective`, `HasAxisParallelSquarePacking.of_zero_outside`, `hasAxisParallelSquarePacking_iff_of_pos_support_equiv`, `sum_sq_le_sq_of_isAxisParallelSquarePacking`
- `exists_isAxisParallelSquarePacking_moonMoser_antitone`, `exists_isAxisParallelSquarePacking_moonMoser`, `exists_isAxisParallelSquarePacking_moonMoser_fin`
- `optSquareSide`, `truncateSeq`, `ell2DecCone`, `convex_ell2DecCone`, `isClosed_ell2DecCone`, `exists_hasAxisParallelSquarePacking_iff_summable_sq`, `exists_hasAxisParallelSquarePacking_iff_memℓp`, `hasAxisParallelSquarePacking_optSquareSide_of_exists`, `hasAxisParallelSquarePacking_optSquareSide_finite`, `hasAxisParallelSquarePacking_optSquareSide`, `optSquareSide_truncateSeq_eq_fin`, `monotone_optSquareSide_truncateSeq`, `optSquareSide_eq_iSup_truncateSeq`, `tendsto_optSquareSide_truncateSeq`, `optSquareSide_le_iff`, `optSquareSide_le_iff_of_finite`, `optSquareSide_zero`, `optSquareSide_mono`, `optSquareSide_mono_of_finite`, `optSquareSide_smul_nonneg`, `optSquareSide_smul_nonneg_of_finite`, `sqrt_tsum_sq_le_optSquareSide`, `optSquareSide_le_sqrt_two_mul`, `norm_le_optSquareSide`, `optSquareSide_le_sqrt_two_mul_norm`, `optSquareSide_sub_truncateSeq_nonneg`, `optSquareSide_sub_truncateSeq_le`
- Examples for `ell2DecCone`: `single_zero_mem_ell2DecCone`, `single_one_notMem_ell2DecCone`, `single_zero_neg_notMem_ell2DecCone`

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Moon & Moser 1967](https://doi.org/10.4064/cm-17-1-103-110), *Some packing and covering theorems*; [Meir & Moser 1968](https://doi.org/10.1016/s0021-9800(68)80047-x), *On packing of squares and cubes*; [Hougardy 2011](https://doi.org/10.1016/j.comgeo.2011.05.001), *On packing squares into a rectangle*


### Windowpane Cornering, Forced Core Relations, Column Bound, and Corner Frames

`PaperLib.Geometry.Packing.SquarePacking.Cornering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/SquarePacking/Cornering.lean) · 25 public theorems · 2 definitions · 1,369 lines

Combinatorial-geometric obstruction theory for axis-parallel square packings in `[0, L]^2` below a clearing threshold `L < thresh`: single-square wall translations in the absence of directional blockers, clearing chain exclusions, the four-square windowpane structure and fixed-other-squares cornering translation, forced core relations from four large squares, the general column lower bound for `n ≥ 6`, and the corner-frame decomposition into perpendicular arms.

**Main declarations**

- Single-square wall translations and clearing exclusions: `slide_y_to_zero`, `slide_y_to_top`, `slide_x_to_zero`, `slide_x_to_top`, `not_triple_xDisjoint`, `not_triple_yDisjoint`, `not_triple_xOverlap`, `not_triple_yOverlap`, `not_quad_xDisjoint`, `not_quad_yDisjoint`
- Windowpane structure and cornering: `windowpane_of_four_clearing`, `exists_corner_translation_of_windowpane`, `exists_cornered_packing_of_windowpane`
- Forced core relations from four large squares: `forced_relations_of_cornered`
- Column lower bound for `n ≥ 6`: `column_bound_optSquareSide`, `column_bound_optSideN`, `column_bound_optSideStar`
- Corner frames: `rightArm`, `rightArm_def`, `mem_rightArm_iff`, `upperArm`, `upperArm_def`, `mem_upperArm_iff`, `frame_of_already_cornered`, `exists_reflected_frame_of_corner`, `exists_corner_translation_of_prefix_clearing`, `exists_cornered_frame_of_clearing`

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Moon & Moser 1967](https://doi.org/10.4064/cm-17-1-103-110), *Some packing and covering theorems*; [Hougardy 2011](https://doi.org/10.1016/j.comgeo.2011.05.001), *On packing squares into a rectangle*; [Paulhus 1998](https://doi.org/10.1006/jcta.1997.2836), *An Algorithm for Packing Squares*


### Arbitrarily-Oriented Planar Squares and Packings

`PaperLib.Geometry.Packing.SquarePacking.Oriented` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/SquarePacking/Oriented.lean) · 90 public theorems · 14 definitions · 1,455 lines

Flags: 2 formalization caveats

Geometry, topology, Lebesgue and Hausdorff measure formulas, dihedral symmetries, and compactness attainment for arbitrarily-oriented squares and square packings in `EuclideanSpace ℝ (Fin 2)`, together with the minimum container side `minSquarePackingSide` for packing `N` unit squares and the maximum unit-square packing number `maxRectUnitSquarePacking` in open-margin rectangles.

**Main declarations**

- `horizLineMap`, `vertLineMap`, `isometry_horizLineMap`, `isometry_vertLineMap`, `hausdorffMeasure_one_image_horizLineMap`, `hausdorffMeasure_one_image_vertLineMap`, `hausdorffMeasure_one_inter_horizSegment`, `hausdorffMeasure_one_inter_vertSegment`
- `rectBox`, `isClosed_rectBox`, `isCompact_rectBox`, `measurableSet_rectBox`, `convex_rectBox`, `rectBox_mono`, `volume_rectBox`, `volume_real_rectBox`
- `orientedSquare`, `orientedSquareOpen`, `orientedSquareCorner`, `IsOrientedSquare`, `interior_orientedSquare`, `closure_orientedSquareOpen`, `volume_orientedSquare`, `volume_real_orientedSquare`, `volume_orientedSquareOpen`, `volume_real_orientedSquareOpen`, `orientedSquare_eq_convexHull_corners`, `orientedSquare_add_pi_div_two`, `orientedSquare_add_zsmul_pi_div_two`, `orientedSquare_reflect_x`, `orientedSquareOpen_reflect_x`, `orientedSquare_center_eq`, `orientedSquare_center_mem_of_subset`, `IsOrientedSquare.exists_center_angle_Icc_pi_div_two`
- `IsOrientedSquarePackingIn`, `HasOrientedSquarePackingIn`, `IsOrientedSquarePackingIn.mono_set`, `IsOrientedSquarePackingIn.mono_sides`, `IsOrientedSquarePackingIn.smul_rectBox`, `IsOrientedSquarePackingIn.comp_injective`, `HasOrientedSquarePackingIn.of_hasAxisParallelSquarePacking`, `sum_sq_le_volume_real_of_isOrientedSquarePackingIn`, `card_unit_le_mul_of_hasOrientedSquarePackingIn_rectBox`
- `minSquarePackingSide`, `maxRectUnitSquarePacking`, `hasOrientedSquarePackingIn_minSquarePackingSide`, `hasOrientedSquarePackingIn_rectBox_iff_minSquarePackingSide_le`, `sqrt_le_minSquarePackingSide`, `minSquarePackingSide_le_ceil_sqrt`, `minSquarePackingSide_sq`, `exists_hasOrientedSquarePackingIn_maxRectUnitSquarePacking`, `maxRectUnitSquarePacking_lt_iff`, `maxRectUnitSquarePacking_swap`
- Exact evaluations: `hasOrientedSquarePackingIn_two_unit_rectBox_two`, `not_hasOrientedSquarePackingIn_two_unit_rectBox_lt_two`, `minSquarePackingSide_two`, `minSquarePackingSide_three`

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Erdős & Graham 1975](https://doi.org/10.1016/0097-3165(75)90099-0), *On packing squares with equal squares*; [Friedman 2009](https://doi.org/10.37236/28), *Packing Unit Squares in Squares: A Survey and New Results*; [Meir & Moser 1968](https://doi.org/10.1016/s0021-9800(68)80047-x), *On packing of squares and cubes*


### Exact Optimal Side Formulas for Six and Seven Squares

`PaperLib.Geometry.Packing.SquarePacking.SmallFormulas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/SquarePacking/SmallFormulas.lean) · 25 public theorems · 26 definitions · 1,172 lines

Piecewise-linear container side expressions, linear-coordinate packing strategies, corner-frame perpendicular chain coverings, three seven-square obstruction lower bounds, and the exact optimal container side formulas and complete strategy families for six and seven squares on `decNonnegCone` and `ell2DecCone`.

**Main declarations**

- Six- and seven-square formula expressions: `sixSquareSideExpr`, `sixSquareSideExpr_def`, `sixSquareSideExpr_apply`, `continuous_sixSquareSideExpr`, `sixSquareSideExpr_smul_nonneg`, `sixSquareSideExpr_add_le`, `convexOn_sixSquareSideExpr`, `sevenSquareSideExpr`, `sevenSquareSideExpr_def`, `sevenSquareSideExpr_apply`, `sevenSquareSideExpr_eq_min`, `continuous_sevenSquareSideExpr`, `sevenSquareSideExpr_smul_nonneg`
- Six-square strategy and exact optimal side: `sixSquareStrategy`, `strategyCost_sixSquareStrategy`, `optSquareSide_six_eq`, `optSideN_six_eq`, `isCompleteStrategyFamily_sixSquareStrategy`
- Seven-square strategies, corner-frame covering chains, lower bounds, and exact optimal side: `sevenStrategyTop`, `sevenStrategyCenter`, `sevenStrategyRight`, `strategyCost_sevenStrategyTop`, `strategyCost_sevenStrategyCenter`, `strategyCost_sevenStrategyRight`, `exists_covering_chains_of_corner_frame`, `exists_four_chain_of_seven_corner_frame`, `seven_three_lower_bounds_optSquareSide`, `seven_three_lower_bounds_optSideN`, `optSquareSide_seven_eq`, `optSideN_seven_eq`, `isCompleteStrategyFamily_sevenStrategies`

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Moon & Moser 1967](https://doi.org/10.4064/cm-17-1-103-110), *Some packing and covering theorems*; [Paulhus 1998](https://doi.org/10.1006/jcta.1997.2836), *An Algorithm for Packing Squares*; [Hougardy 2011](https://doi.org/10.1016/j.comgeo.2011.05.001), *On packing squares into a rectangle*; [Meir & Moser 1968](https://doi.org/10.1016/s0021-9800(68)80047-x), *On packing of squares and cubes*


### Packing Strategies, Chain Bounds, and Linear-Form Strategy Certificates

`PaperLib.Geometry.Packing.SquarePacking.Strategies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/SquarePacking/Strategies.lean) · 131 public theorems · 35 definitions · 1,450 lines

Combinatorial and convex-analytic theory of axis-parallel square packing strategies on finite tuples and on `ell2DecCone`, together with axis-separation/overlap predicates, chain bounds, strategy deletion, continuity, positive-side reduction, Abel's prefix-sum criterion, and a decidable linear-coordinate certificate engine for uniform packing strategies.

**Main declarations**

- Cones and `ℓ²` bridges: `decNonnegCone`, `convex_decNonnegCone`, `isClosed_decNonnegCone`, `zero_mem_decNonnegCone`, `decNonnegCone_add_mem`, `decNonnegCone_smul_mem`, `strictDecPosCone`, `strictDecPosCone_subset_decNonnegCone`, `isOpen_strictDecPosCone`, `closure_strictDecPosCone_eq`, `prefixVec`, `zeroPadSeq`, `zeroPadLp`, `zeroPadLp_mem_ell2DecCone`, `optSquareSide_zeroPadLp`, `optSideStar`, `optSideN`, `optSideN_eq_optSquareSide_prefixVec`, `optSideN_mono_n`, `optSideN_le_optSideStar`, `optSideN_smul_nonneg`
- Axis separation, overlap, and chain bounds: `IsXDisjoint`, `IsXOverlap`, `IsYDisjoint`, `IsYOverlap`, `isXOverlap_iff_not_isXDisjoint`, `isYOverlap_iff_not_isYDisjoint`, `isXDisjoint_of_not_isXOverlap`, `isYDisjoint_of_not_isYOverlap`, `isYDisjoint_of_isXOverlap`, `isXDisjoint_of_isYOverlap`, `sum_le_of_xDisjoint`, `sum_le_of_yDisjoint`, `add_le_optSquareSide_two`, `add_le_optSideN_two`, `add_le_optSideStar_two`
- Strategies, deletion, representation, and positive-side reduction: `IsStrictOrderBool`, `IsPackingStrategyRel`, `PackingStrategy`, `IsStrategyChain`, `strategyChains`, `strategyCost`, `convexOn_strategyCost`, `convexOn_strategyCost_ell2DecCone`, `continuous_strategyCost`, `strategyCost_smul_nonneg`, `strategyCost_add_le`, `IsCompleteStrategyFamily`, `isCompleteStrategyFamily_iff_inf'`, `FollowsStrategy`, `PackingStrategy.deleteLast`, `strategyCost_deleteLast`, `packingStrategyOfPacking`, `isStrategyChain_packingStrategyOfPacking_iff`, `hasPacking_following_iff_strategyCost_le`, `optSquareSide_eq_inf_strategyCost`, `optSideN_eq_inf_strategyCost`, `continuousOn_optSquareSide_nonneg`, `le_optSquareSide_of_pos`, `eq_optSquareSide_of_pos`, `le_optSideN_of_pos`, `eq_optSideN_of_pos`
- Abel prefix-sum test and linear-coordinate certificates: `sum_mul_eq_prefixSum_mul_sub`, `sum_mul_nonneg_of_antitone`, `exists_strategy_of_uniform_coords`, `exists_strategy_cost_eq_of_uniform_coords`, `LinCoord`, `LinCoord.eval`, `prefixSumsNonneg`, `certifiesNonneg`, `eval_nonneg_of_certifiesNonneg`, `uniformRelH`, `verifyUniformCoords`, `verifyChainSubset`, `isAxisParallelSquarePacking_of_verifyUniformCoords`, `exists_strategy_of_verifyUniformCoords`

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Meir & Moser 1968](https://doi.org/10.1016/s0021-9800(68)80047-x), *On packing of squares and cubes*; [Paulhus 1998](https://doi.org/10.1006/jcta.1997.2836), *An Algorithm for Packing Squares*; [Hougardy 2011](https://doi.org/10.1016/j.comgeo.2011.05.001), *On packing squares into a rectangle*; [Moon & Moser 1967](https://doi.org/10.4064/cm-17-1-103-110), *Some packing and covering theorems*


### Combinatorial Euler Face-Counting Bound for Triangulations with Boundary

`PaperLib.Geometry.Packing.TriangulationFaceBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Packing/TriangulationFaceBound.lean) · 1 public theorems · 0 definitions · 1,091 lines

Proves the combinatorial Euler face-counting lower bound required by Thurston's hyperbolic circle packing theorem: in any finite combinatorial triangulation with boundary `(M, d_out)`, every nonempty set $A$ of interior vertices touches at least $2|A| + 1$ inner triangular faces.

**Main results**

- `PaperLib.CirclePacking.innerFaceCount_touching_ge`: for any nonempty finset `A` of interior vertices in a finite triangulation with boundary `(M, d_out)`, the number of inner faces touching `A` is at least `2 * A.card + 1`.

**Literature-linked results**

- *theorem, exact match* — Combinatorial Euler lower bound showing every nonempty finset A of interior vertices in a finite triangulation with boundary touches at least 2|A| + 1 inner triangular faces. (1 declaration; Thurston 1979; Stephenson 2005)

**Sources**: [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*


