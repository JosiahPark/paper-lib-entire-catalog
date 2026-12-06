# Sphere — SphericalEnergy – ZonalIntegral

Area `PaperLib.Geometry.Sphere` of DeepMind's PaperLib: 97 modules, 3,652 public theorems, 567 definitions. This file is part 2 of 2 (18 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SphericalEnergy` | 58 | Discrete Spherical Energies, Regular Simplices, and Nonpositive Inner-Product Decompositions |
| `SphericalHingeRigidity` | 1 | Hinge-Perturbation Rigidity for Symmetric Spherical Isoperimetric Extremals |
| `SphericalPartition/CubeChart` | 57 | Chordal Cap Upper Bounds and Coordinate Cube-Face Radial Charts |
| `SphericalPartition/PeanoBox` | 40 | Triadic Peano Gray-Code Subdivision of Oriented Euclidean Boxes |
| `SphericalPartition/PeanoCurve` | 26 | Chained Cell Families, Measure-Filling Curves, and Prescribed-Measure Partitions |
| `SphericalPartition/PrescribedMeasure` | 6 | Voinov's Prescribed-Measure Spherical Partition Theorem |
| `SphericalPolarization` | 22 | Spherical Polarization and Equimeasurable Closed Spherical Caps |
| `SphericalRearrangement` | 6 | The Baernstein–Taylor Spherical Riesz Rearrangement Inequality |
| `SphericalRearrangementWitness` | 2 | Witnesses for the Baernstein–Taylor Spherical Riesz Rearrangement Inequality |
| `TangentCircle` | 42 | Kinematics of Tangent Circles and Quaternionic Tangent Frames |
| `Triangle` | 41 | Spherical Triangles, Excess, Euler–Cagnoli Formulas, and Gram Realization |
| `TriangleMaxArea` | 14 | Cagnoli's Formula, Spherical Thales Criterion, and Maximum-Area Spherical Triangles |
| `TriangleScaling` | 60 | Spherical Triangle Realizability, Uniform Side Scaling, and Toponogov Angle Comparison |
| `UnitNormalIntegral` | 53 | Unit-Normal Integrals on Spheres, Great Circles, and Hemispheres |
| `VolumetricCovering` | 1 | Dimension-Free Volumetric Covering on Euclidean Unit Spheres |
| `VoronoiComparison` | 67 | Spherical Geodesic Distance, Polar Integration, and Voronoi Comparison |
| `WynerCovering` | 20 | Spherical Cap Covering Numbers and Wyner's Asymptotic Theorem |
| `ZonalIntegral` | 66 | Spherical Cap Measures, Zonal Integration, and Distance Integrals |

### Discrete Spherical Energies, Regular Simplices, and Nonpositive Inner-Product Decompositions

`PaperLib.Geometry.Sphere.SphericalEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalEnergy.lean) · 58 public theorems · 10 definitions · 1,234 lines

In a real inner product space `E`, unit-sphere configurations `x : ι → E` interact via pairwise inner products `⟪x i, x j⟫_ℝ` and chords `‖x i - x j‖ = √(2 * (1 - ⟪x i, x j⟫_ℝ))`. We establish:

1. **Discrete `h`-energy and logarithmic energy** (`sphericalEnergy`, `sphericalLogEnergy`), linear-isometry and reindexing invariance, and the unit-sphere inner-product bridge.
2. **Regular spherical simplices** (`IsRegularSphericalSimplex`): injectivity, vanishing centroid, span dimension `|ι| - 1`, closed-form energies, existence, orthogonal pairs, and `E ≃ₗᵢ[ℝ] E` rigidity.
3. **Logarithmic-energy stationarity** (`IsLogEnergyStationary`): great-circle derivative, vector force balance and `logEnergyForceMatrix`, stationarity of local minima, zero centroid, chord sum `∑_j (1 - ⟪x i, x j⟫_ℝ) = |ι|`, and equidistant inner-product determination.
4. **Rankin–Kuperberg nonpositive inner-product theory** (`nonOrthoGraph`): component orthogonality, strict constant sign of connected-support dependences, Rankin's `2 * finrank` bound, and Kuperberg's orthogonal subspace decomposition.

**Main declarations**

- `InnerProductGeometry.norm_sub_sq_eq_two_mul_one_sub_inner`, `InnerProductGeometry.inner_lt_one_of_ne_of_norm_eq_one`, `InnerProductGeometry.one_sub_inner_pos_of_ne_of_norm_eq_one`
- `InnerProductGeometry.sphericalEnergy`, `InnerProductGeometry.sphericalLogEnergy`, `InnerProductGeometry.sphericalLogEnergy_eq_neg_half_sum_log_one_sub_inner`, `InnerProductGeometry.sphericalLogEnergy_eq_sphericalEnergy`
- `InnerProductGeometry.IsRegularSphericalSimplex`, `InnerProductGeometry.IsRegularSphericalSimplex.sum_eq_zero`, `InnerProductGeometry.IsRegularSphericalSimplex.finrank_span`, `InnerProductGeometry.exists_isRegularSphericalSimplex`, `InnerProductGeometry.exists_orthogonal_pair_isRegularSphericalSimplex`, `InnerProductGeometry.IsRegularSphericalSimplex.exists_linearIsometryEquiv`
- `InnerProductGeometry.IsLogEnergyStationary`, `InnerProductGeometry.logEnergyForceMatrix`, `InnerProductGeometry.hasDerivAt_sphericalLogEnergy_update_greatCircle`, `InnerProductGeometry.isLogEnergyStationary_iff_force_eq`, `InnerProductGeometry.IsLogEnergyStationary.of_isLocalMin`, `InnerProductGeometry.IsLogEnergyStationary.sum_eq_zero`, `InnerProductGeometry.IsLogEnergyStationary.sum_one_sub_inner_eq_card`
- `InnerProductGeometry.nonOrthoGraph`, `InnerProductGeometry.injective_of_norm_eq_one_of_inner_nonpos`, `InnerProductGeometry.strict_sign_of_sum_smul_eq_zero_of_preconnected_nonOrthoGraph`, `InnerProductGeometry.card_le_two_mul_finrank_of_inner_nonpos`, `InnerProductGeometry.exists_orthogonal_subspace_decomp_of_inner_nonpos`

**Literature-linked results**

- *theorem, close match* — Proves orthogonal-subspace decomposition and the 2d cardinality bound for pairwise nonpositive inner-product configurations via non-orthogonality graphs, plus planar triangle stationarity witnesses. (5 declarations; Borodachov, Hardin & Saff 2019; Rankin 1955; Saff & Kuijlaars 1997)

**Sources**: [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Saff & Kuijlaars 1997](https://doi.org/10.1007/bf03024331), *Distributing many points on a sphere*; [Cohn & Kumar 2006](https://doi.org/10.1090/s0894-0347-06-00546-7), *Universally optimal distribution of points on spheres*; [Bilyk & Dai 2018](https://doi.org/10.1090/tran/7711), *Geodesic distance Riesz energy on the sphere*; [Rankin 1955](https://doi.org/10.1017/s2040618500033219), *The Closest Packing of Spherical Caps in n Dimensions*


### Hinge-Perturbation Rigidity for Symmetric Spherical Isoperimetric Extremals

`PaperLib.Geometry.Sphere.SphericalHingeRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalHingeRigidity.lean) · 1 public theorems · 3 definitions · 1,482 lines

This module proves the hinge-perturbation rigidity inequality on the unit `2`-sphere `S² ⊆ EuclideanSpace ℝ (Fin 3)` under standard Lean axioms:

- `PaperLib.InnerProductGeometry.inner_le_of_symmetric_isoperimetric_eq`: a reflection-symmetric open spherically convex isoperimetric extremal domain `D ⊆ S²` with area `< 2π` cannot have a frontier point `R` on one side of its symmetry great circle strictly closer to the symmetry-chord midpoint `Metric.slerp P Q (1 / 2)` than the chord endpoint `P`.

**Public declarations** (extracted from source; the module docstring lists none)

`inner_le_of_symmetric_isoperimetric_eq`

**Literature-linked results**

- *theorem, close match* — Proves that a reflection-symmetric open spherically convex isoperimetric extremal on S^2 with area &lt; 2 pi satisfies the sharp frontier distance inequality from the symmetry-chord midpoint. (1 declaration; Bernstein 1905; Schmidt 1943; Burago & Zalgaller 1988)

**Sources**: [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Bernstein 1905](https://doi.org/10.1007/bf01447496), *Über die isoperimetrische Eigenschaft des Kreises auf der Kugeloberfläche und in der Ebene*; [Schmidt 1943](https://doi.org/10.1007/bf01174192), *Beweis der isoperimetrischen Eigenschaft der Kugel im hyperbolischen und sphärischen Raum jeder Dimensionszahl*


### Chordal Cap Upper Bounds and Coordinate Cube-Face Radial Charts

`PaperLib.Geometry.Sphere.SphericalPartition.CubeChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalPartition/CubeChart.lean) · 57 public theorems · 9 definitions · 1,376 lines

Quantitative chordal cap surface-measure bounds on the unit sphere `Metric.sphere 0 1` of `EuclideanSpace ℝ (Fin d)` equipped with `TauCeti.Probability.uniformSphereMeasure`, together with the bi-Lipschitz, topological, null-overlap, and two-sided Lebesgue measure comparison theory of radial projection from the `2 * (m + 1)` coordinate faces of `[-1, 1]^(m + 1)` onto `S^m`:

1. **Chordal cap measure upper bound and automatic diameter lower bound (`2 ≤ d`)**: comparing the dilated radial cone `(0, 1 + r) • C` with the unit cone `(0, 1) • C` plus the outer ball `ball z (2 * r)` yields the cap upper bound `(uniformSphereMeasure (EuclideanSpace ℝ (Fin d))).real {y | dist y z ≤ r} ≤ 2 ^ d * r ^ (d - 1)` (and the corresponding `< r` estimate) for all `0 ≤ r` without Gamma estimates. Consequently, every subset `V` of the unit sphere with positive outer normalized surface measure satisfies `2 ^ (-d / (d - 1)) * (σ.real V) ^ (1 / (d - 1)) ≤ Metric.diam V`.
2. **Coordinate cube-face radial charts**: for `i : Fin (m + 1)` and `s ∈ {1, -1}`, inserting `s` at coordinate `i` via `PaperLib.MeasureTheory.cubeFaceEmbed` and normalizing radially onto the unit sphere defines `PaperLib.MeasureTheory.cubeFaceSphereMap`, which is globally `(2 * √m)`-Lipschitz, bi-Lipschitz on `PaperLib.MeasureTheory.cubeSet m = [-1, 1]^m` with lower factor `(2 * (m + 1))⁻¹`, injective, and an open topological and Borel measurable embedding onto `{y | 0 < s * y i}`.
3. **Sphere covering, disjoint open interiors, and hyperplane/overlap nullity**: the `2 * (m + 1)` closed face charts cover `Metric.sphere 0 1`, open face interiors `cubeOpen m = (-1, 1)^m` are pairwise disjoint across distinct `(i, s)`, every affine coordinate hyperplane `{w | w j = c}` maps into a proper equator of `uniformSphereMeasure` zero when `1 ≤ m`, and distinct closed faces have `uniformSphereMeasure`-null intersection.
4. **Two-sided radial-cone Lebesgue measure comparison**: sandwiching the open radial cone over `cubeFaceSphereMap i hs '' E` between truncated pyramids of heights `(√(m + 1))⁻¹` and `1` and integrating cross-sections via Fubini gives explicit dimensional constants `0 < cubeFaceMeasureLowerConst m ≤ cubeFaceMeasureUpperConst m` comparing `σ.real` of the spherical image with `volume.real E` for every measurable `E ⊆ cubeSet m`.

**Main declarations**

- `PaperLib.MeasureTheory.uniformSphereMeasure_real_dist_le`, `PaperLib.MeasureTheory.uniformSphereMeasure_real_dist_lt`, `PaperLib.MeasureTheory.diam_ge_of_uniformSphereMeasure_real_pos`: chordal cap upper bounds and automatic diameter lower bound on `Metric.sphere (0 : EuclideanSpace ℝ (Fin d)) 1` for `2 ≤ d`.
- `PaperLib.MeasureTheory.cubeSet`, `PaperLib.MeasureTheory.cubeOpen`, `PaperLib.MeasureTheory.cubeFaceEmbed`, `PaperLib.MeasureTheory.cubeFaceSphereMap`: closed/open unit cubes in `Fin m → ℝ`, coordinate face embedding into `EuclideanSpace ℝ (Fin (m + 1))`, and radial projection chart onto `S^m`.
- `PaperLib.MeasureTheory.one_le_norm_cubeFaceEmbed`, `PaperLib.MeasureTheory.norm_cubeFaceEmbed_le_sqrt`, `PaperLib.MeasureTheory.norm_inv_norm_smul_sub_le_two_mul`, `PaperLib.MeasureTheory.lipschitzWith_cubeFaceSphereMap`, `PaperLib.MeasureTheory.lipschitzOnWith_cubeFaceSphereMap`, `PaperLib.MeasureTheory.antilipschitzWith_domRestrict_cubeFaceSphereMap`, `PaperLib.MeasureTheory.injective_cubeFaceSphereMap`, `PaperLib.MeasureTheory.isOpenEmbedding_cubeFaceSphereMap`, `PaperLib.MeasureTheory.measurableEmbedding_cubeFaceSphereMap`: norm, Lipschitz, bi-Lipschitz, and embedding properties of `cubeFaceSphereMap`.
- `PaperLib.MeasureTheory.iUnion_cubeFaceSphereMap_cubeSet`, `PaperLib.MeasureTheory.cubeFaceSphereMap_cubeOpen_inter_eq_empty`, `PaperLib.MeasureTheory.uniformSphereMeasure_cubeFaceSphereMap_coord_eq`, `PaperLib.MeasureTheory.uniformSphereMeasure_cubeFaceSphereMap_cubeSet_inter_eq_zero`: sphere covering, open-face disjointness, affine hyperplane nullity, and null boundary overlaps.
- `PaperLib.MeasureTheory.cubeFaceMeasureLowerConst`, `PaperLib.MeasureTheory.cubeFaceMeasureUpperConst`, `PaperLib.MeasureTheory.uniformSphereMeasure_real_cubeFaceSphereMap_ge`, `PaperLib.MeasureTheory.uniformSphereMeasure_real_cubeFaceSphereMap_le`, `PaperLib.MeasureTheory.uniformSphereMeasure_real_cubeFaceSphereMap_le_of_subset`, `PaperLib.MeasureTheory.exists_cubeFaceSphereMap_measure_real_bounds`: two-sided Lebesgue measure comparison on `cubeSet m`.
- `PaperLib.MeasureTheory.cubeFaceSphereMap_circle_sanity`, `PaperLib.MeasureTheory.cubeFaceSphereMap_twoSphere_sanity`: concrete benchmark checks on `S¹` and `S²`.

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Roşca & Plonka 2011](https://doi.org/10.1016/j.cam.2011.07.009), *Uniform spherical grids via equal area projection from the cube to the sphere*; [Feige & Schechtman 2002](https://doi.org/10.1002/rsa.10036), *On the optimality of the random hyperplane rounding technique for MAX CUT*; [Gigante & Leopardi 2016](https://doi.org/10.1007/s00454-016-9834-y), *Diameter Bounded Equal Measure Partitions of Ahlfors Regular Metric Measure Spaces*


### Triadic Peano Gray-Code Subdivision of Oriented Euclidean Boxes

`PaperLib.Geometry.Sphere.SphericalPartition.PeanoBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalPartition/PeanoBox.lean) · 40 public theorems · 4 definitions · 738 lines

Foundational geometric and measure-theoretic API for oriented axis-aligned boxes in `Fin m → ℝ` and their recursive $3^m$-fold triadic Gray-code Peano subdivision:

1. **Oriented boxes (`orientedBoxSet`, `orientedBoxOpen`)**: Compactness, closedness, openness, corner membership, swap invariance, exact Lebesgue volume `volume_orientedBoxSet`, null boundary `volume_orientedBoxSet_diff_open_eq_zero`, $\ell^\infty$ diameter bounds (`diam_orientedBoxSet_le`, `diam_orientedBoxSet_eq`), and coordinate-hyperplane containment of intersections of boxes with disjoint open interiors (`orientedBoxSet_inter_subset_hyperplane`).
2. **Triadic Peano Gray-code subdivision (`liftPeanoSlice`, `peanoSubdivide`)**: Length $3^m$, opposite-corner preservation (`head_fst_peanoSubdivide`, `getLast_snd_peanoSubdivide`), corner chaining (`peanoSubdivide_corner_chain`), exact $1/3$ side-length scaling (`abs_sub_mem_peanoSubdivide`), volume and diameter scaling, exact covering (`biUnion_orientedBoxSet_peanoSubdivide`), pairwise disjoint open interiors (`disjoint_orientedBoxOpen_peanoSubdivide`), pairwise null closed intersections (`volume_inter_peanoSubdivide_eq_zero`), and coordinate-hyperplane containment (`peanoSubdivide_inter_subset_hyperplane`).
3. **Concrete 1D and 2D benchmarks**: Explicit sanity checks on `Fin 1 → ℝ` (`peanoSubdivide_unitInterval_sanity`) and `Fin 2 → ℝ` (`peanoSubdivide_unitSquare_sanity`).

**Main declarations**

- `PaperLib.MeasureTheory.orientedBoxSet`, `PaperLib.MeasureTheory.orientedBoxOpen`, `PaperLib.MeasureTheory.orientedBoxOpen_subset_orientedBoxSet`, `PaperLib.MeasureTheory.isCompact_orientedBoxSet`, `PaperLib.MeasureTheory.isClosed_orientedBoxSet`, `PaperLib.MeasureTheory.isOpen_orientedBoxOpen`, `PaperLib.MeasureTheory.fst_mem_orientedBoxSet`, `PaperLib.MeasureTheory.snd_mem_orientedBoxSet`, `PaperLib.MeasureTheory.orientedBoxSet_swap`, `PaperLib.MeasureTheory.orientedBoxOpen_swap`, `PaperLib.MeasureTheory.volume_orientedBoxSet`, `PaperLib.MeasureTheory.volume_orientedBoxOpen`, `PaperLib.MeasureTheory.volume_orientedBoxSet_diff_open_eq_zero`, `PaperLib.MeasureTheory.diam_orientedBoxSet_le`, `PaperLib.MeasureTheory.diam_orientedBoxSet_eq`, `PaperLib.MeasureTheory.orientedBoxSet_inter_subset_hyperplane`.
- `PaperLib.MeasureTheory.liftPeanoSlice`, `PaperLib.MeasureTheory.peanoSubdivide`, `PaperLib.MeasureTheory.length_peanoSubdivide`, `PaperLib.MeasureTheory.peanoSubdivide_ne_nil`, `PaperLib.MeasureTheory.getElem_zero_fst_peanoSubdivide`, `PaperLib.MeasureTheory.getElem_last_snd_peanoSubdivide`, `PaperLib.MeasureTheory.head_fst_peanoSubdivide`, `PaperLib.MeasureTheory.getLast_snd_peanoSubdivide`, `PaperLib.MeasureTheory.peanoSubdivide_corner_chain`, `PaperLib.MeasureTheory.abs_sub_mem_peanoSubdivide`, `PaperLib.MeasureTheory.volume_orientedBoxSet_of_mem_peanoSubdivide`, `PaperLib.MeasureTheory.diam_orientedBoxSet_of_mem_peanoSubdivide`, `PaperLib.MeasureTheory.biUnion_orientedBoxSet_peanoSubdivide`, `PaperLib.MeasureTheory.iUnion_orientedBoxSet_peanoSubdivide`, `PaperLib.MeasureTheory.disjoint_orientedBoxOpen_peanoSubdivide`, `PaperLib.MeasureTheory.volume_inter_peanoSubdivide_eq_zero`, `PaperLib.MeasureTheory.peanoSubdivide_inter_subset_hyperplane`.
- `PaperLib.MeasureTheory.peanoSubdivide_unitInterval_sanity`, `PaperLib.MeasureTheory.peanoSubdivide_unitSquare_sanity`.

**Sources**: [Sagan 1994](https://doi.org/10.1007/978-1-4612-0871-6), *Space-Filling Curves*; [Bader 2013](https://doi.org/10.1007/978-3-642-31046-1), *Space-Filling Curves*; [Cole 1985](https://doi.org/10.1080/00207168508803475), *A note on peano polygons and gray codes*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Chained Cell Families, Measure-Filling Curves, and Prescribed-Measure Partitions

`PaperLib.Geometry.Sphere.SphericalPartition.PeanoCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalPartition/PeanoCurve.lean) · 26 public theorems · 8 definitions · 1,213 lines

General metric measure-theoretic construction of $1/m$-Hölder measure-filling curves and prescribed-measure partitions with optimal $O(\ell_k^{1/m})$ diameter bounds from a nested, corner-chained, $3^m$-refining cell family on a complete metric probability space:

1. **Chained cell families (`IsChainedCellFamily`)**: Axiomatizes a level-indexed sequence of compact cell lists `(C, a, b)` with geometric diameter decay $D_0 / 3^k$, two-sided measure bounds $c_0 / (3^m)^k \le \mu_{\mathbb{R}}(C) \le C_0 / (3^m)^k$, $3^m$-fold corner-preserving refinement, corner chaining across adjacent cells, and pairwise null overlaps.
2. **Breakpoints, approximants, and the $1/m$-Hölder curve**: Cumulative breakpoints `chainedCellBreakpoint` ($t_{k, 0} = 0$, $t_{k, N_k} = 1$, strict monotonicity, refinement invariance $t_{k + 1, i \cdot 3^m} = t_{k, i}$), uniformly Cauchy approximants `chainedCellApproximant` converging on $[0, 1]$ to a continuous surjective $1/m$-Hölder map `chainedCellCurve` with explicit constant `chainedCellHolderConst` depending only on `(m, D₀, c₀)`, exact cell images `image_Icc_breakpoint`, and exact prefix measure `measureReal_image_Icc_zero` ($\mu_{\mathbb{R}}(h([0, a])) = a$).
3. **Prescribed-measure partitions & unit-interval benchmarks**: `IsChainedCellFamily.exists_prescribed_measure_partition` and `exists_prescribed_measure_partition_of_chainedCellFamily`, plus two concrete instantiations on the canonical unit interval `unitInterval` (`isChainedCellFamily_unitInterval` and `exists_prescribed_measure_partition_unitInterval`).

**Main declarations**

- `PaperLib.MeasureTheory.IsChainedCellFamily`, `PaperLib.MeasureTheory.chainedCellHolderConst`, `PaperLib.MeasureTheory.chainedCellHolderConst_pos`, `PaperLib.MeasureTheory.chainedCellBreakpoint`, `PaperLib.MeasureTheory.chainedCellIndex`, `PaperLib.MeasureTheory.chainedCellApproximant`, `PaperLib.MeasureTheory.chainedCellCurve`.
- `PaperLib.MeasureTheory.IsChainedCellFamily.chainedCellBreakpoint_length`, `PaperLib.MeasureTheory.IsChainedCellFamily.chainedCellBreakpoint_strictMono`, `PaperLib.MeasureTheory.IsChainedCellFamily.chainedCellBreakpoint_mono`, `PaperLib.MeasureTheory.IsChainedCellFamily.chainedCellBreakpoint_refine`, `PaperLib.MeasureTheory.IsChainedCellFamily.chainedCellBreakpoint_refine_iter`, `PaperLib.MeasureTheory.IsChainedCellFamily.dist_approximant_le`, `PaperLib.MeasureTheory.IsChainedCellFamily.tendstoUniformlyOn_chainedCellCurve`, `PaperLib.MeasureTheory.IsChainedCellFamily.tendsto_chainedCellCurve`, `PaperLib.MeasureTheory.IsChainedCellFamily.chainedCellCurve_mem_cell`, `PaperLib.MeasureTheory.IsChainedCellFamily.dist_chainedCellCurve_le`, `PaperLib.MeasureTheory.IsChainedCellFamily.continuousOn_chainedCellCurve`, `PaperLib.MeasureTheory.IsChainedCellFamily.image_Icc_breakpoint`, `PaperLib.MeasureTheory.IsChainedCellFamily.image_Icc_zero_one`, `PaperLib.MeasureTheory.IsChainedCellFamily.measureReal_image_Icc_zero`, `PaperLib.MeasureTheory.IsChainedCellFamily.exists_holder_measure_filling_curve`, `PaperLib.MeasureTheory.IsChainedCellFamily.exists_prescribed_measure_partition`, `PaperLib.MeasureTheory.exists_prescribed_measure_partition_of_chainedCellFamily`.
- `PaperLib.MeasureTheory.unitIntervalTriadicCells`, `PaperLib.MeasureTheory.isChainedCellFamily_unitInterval`, `PaperLib.MeasureTheory.exists_prescribed_measure_partition_unitInterval`.

**Sources**: [Sagan 1994](https://doi.org/10.1007/978-1-4612-0871-6), *Space-Filling Curves*; [Bader 2013](https://doi.org/10.1007/978-3-642-31046-1), *Space-Filling Curves*; [Gigante & Leopardi 2016](https://doi.org/10.1007/s00454-016-9834-y), *Diameter Bounded Equal Measure Partitions of Ahlfors Regular Metric Measure Spaces*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Feige & Schechtman 2002](https://doi.org/10.1002/rsa.10036), *On the optimality of the random hyperplane rounding technique for MAX CUT*


### Voinov's Prescribed-Measure Spherical Partition Theorem

`PaperLib.Geometry.Sphere.SphericalPartition.PrescribedMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalPartition/PrescribedMeasure.lean) · 6 public theorems · 8 definitions · 1,260 lines

Constructs an explicit cyclic corner-to-corner chain of `4 * (m + 1)` congruent oriented half-face boxes on `[-1, 1]^(m + 1)` projecting radially onto the unit sphere `Metric.sphere (0 : EuclideanSpace ℝ (Fin (m + 1))) 1` equipped with `TauCeti.Probability.uniformSphereMeasure (EuclideanSpace ℝ (Fin (m + 1)))`, refines each box via the recursive $3^m$-fold triadic Gray-code Peano subdivision `peanoSubdivide`, instantiates `PaperLib.MeasureTheory.IsChainedCellFamily`, and proves Voinov's two-sided optimal diameter theorem for prescribed-measure partitions of $\mathbb{S}^{d-1}$ ($d \ge 2$).

**Main declarations**

- `PaperLib.MeasureTheory.spherePeanoCells`: level-`k` Peano subdivision cell list of length `4 * (m + 1) * (3 ^ m) ^ k` on `Metric.sphere (0 : EuclideanSpace ℝ (Fin (m + 1))) 1`.
- `PaperLib.MeasureTheory.isChainedCellFamily_spherePeanoCells`: for `1 ≤ m`, `spherePeanoCells m` satisfies `IsChainedCellFamily` with `D₀ = 4 * Real.sqrt m`, `c₀ = cubeFaceMeasureLowerConst m * (2 : ℝ) ^ (m - 1)`, and `C₀ = cubeFaceMeasureUpperConst m * (2 : ℝ) ^ (m - 1)`.
- `PaperLib.MeasureTheory.exists_prescribed_measure_spherical_partition`: for every `2 ≤ d`, there exist dimensional constants `0 < c ≤ C` such that every positive probability vector `ℓ : Fin n → ℝ` (`1 ≤ n`, `∑ k, ℓ k = 1`) admits a measurable pairwise disjoint partition `V : Fin n → Set S^{d-1}` with `σ.real (V k) = ℓ k` and `c * (ℓ k) ^ (1 / (d - 1)) ≤ Metric.diam (V k) ≤ C * (ℓ k) ^ (1 / (d - 1))`.
- `PaperLib.MeasureTheory.exists_prescribed_measure_spherical_partition_upper`: upper-bound form of Voinov's prescribed-measure spherical partition theorem.
- `PaperLib.MeasureTheory.exists_equal_measure_spherical_partition`: specialization to equal-measure partitions (`ℓ k = 1 / n`).
- `PaperLib.MeasureTheory.sphericalPartition_circle_sanity`, `PaperLib.MeasureTheory.sphericalPartition_twoSphere_sanity`: concrete non-vacuity benchmarks on `S¹` and `S²`.

**Sources**: [Sagan 1994](https://doi.org/10.1007/978-1-4612-0871-6), *Space-Filling Curves*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Gigante & Leopardi 2016](https://doi.org/10.1007/s00454-016-9834-y), *Diameter Bounded Equal Measure Partitions of Ahlfors Regular Metric Measure Spaces*; [Roşca & Plonka 2011](https://doi.org/10.1016/j.cam.2011.07.009), *Uniform spherical grids via equal area projection from the cube to the sphere*; [Feige & Schechtman 2002](https://doi.org/10.1002/rsa.10036), *On the optimality of the random hyperplane rounding technique for MAX CUT*


### Spherical Polarization and Equimeasurable Closed Spherical Caps

`PaperLib.Geometry.Sphere.SphericalPolarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalPolarization.lean) · 22 public theorems · 2 definitions · 852 lines

In a real inner product space `E`, orthogonal hyperplane reflection across `(ℝ ∙ a)ᗮ` induces the two-point polarization `Metric.spherePolarize a f` on `Metric.sphere (0 : E) 1`, placing `max (f x) (f (ρ_a x))` on `{x | 0 ≤ ⟪a, x⟫_ℝ}` and `min (f x) (f (ρ_a x))` on `{x | ⟪a, x⟫_ℝ < 0}`. Polarization preserves pointwise range bounds, continuity, Borel measurability, `LipschitzWith` regularity, and exact superlevel measures under `TauCeti.Probability.uniformSphereMeasure E`, increases monotone-kernel Riesz double integrals, and increases the linear alignment functional `∫ x, u x * ⟪e, x⟫_ℝ` whenever `0 < ⟪e, a⟫_ℝ` with equality iff `u (ρ_a x) ≤ u x` on `{x | 0 < ⟪a, x⟫_ℝ}`. For `2 ≤ Module.finrank ℝ E`, closed spherical cap measure is continuous in the threshold, yielding equimeasurable closed spherical caps for every subset of `sphere (0 : E) 1`.

**Main declarations**

- `Metric.spherePolarize`, `Metric.spherePolarize_def`, `Metric.spherePolarize_zero`, `Metric.spherePolarize_of_inner_nonneg`, `Metric.spherePolarize_of_inner_neg`, `Metric.spherePolarize_of_inner_eq_zero`, `Metric.spherePolarize_of_inner_nonpos`, `Metric.le_spherePolarize`, `Metric.spherePolarize_le`, `Continuous.spherePolarize`, `Measurable.spherePolarize`, `LipschitzWith.spherePolarize`.
- `Metric.uniformSphereMeasure_lt_spherePolarize`, `Metric.uniformSphereMeasure_le_spherePolarize`, `Metric.integral_mul_kernel_le_spherePolarize`, `Metric.integral_spherePolarize_mul_inner_ge`, `Metric.integral_spherePolarize_mul_inner_eq_iff`.
- `Metric.continuous_uniformSphereMeasure_real_closedSphericalCap`, `Metric.exists_closedSphericalCap_uniformSphereMeasure_eq`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity of increasing-kernel Riesz pair integrals under spherical polarization, dipole-moment growth with equality condition, and existence of equimeasurable closed spherical caps. (5 declarations; Baernstein & Taylor 1976; Brock & Solynin 1999; Baernstein 2019)

**Sources**: [Baernstein 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Baernstein & Taylor 1976](https://doi.org/10.1215/s0012-7094-76-04322-2), *Spherical rearrangements, subharmonic functions, and ∗-functions in n-space*; [Brock & Solynin 1999](https://doi.org/10.1090/s0002-9947-99-02558-1), *An approach to symmetrization via polarization*


### The Baernstein–Taylor Spherical Riesz Rearrangement Inequality

`PaperLib.Geometry.Sphere.SphericalRearrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalRearrangement.lean) · 6 public theorems · 1 definitions · 1,064 lines

For any finite-dimensional real inner product space `E`, Borel-measurable sets `A, B ⊆ Metric.sphere (0 : E) 1`, unit vector `e ∈ Metric.sphere (0 : E) 1`, and thresholds `tA, tB : ℝ` giving equimeasurable closed spherical caps `Metric.closedSphericalCap (e : E) tA` and `Metric.closedSphericalCap (e : E) tB` under `TauCeti.Probability.uniformSphereMeasure E`, this file proves the unconditional Baernstein–Taylor spherical Riesz rearrangement inequality for every monotone kernel `K : ℝ → ℝ` and derives the two-set and single-set closed spherical cap convolution inequalities in both real-valued and `ℝ≥0∞`-valued integral forms.

**Main declarations**

- `Metric.integral_indicator_mul_kernel_le_closedSphericalCap`: monotone-kernel spherical Riesz rearrangement inequality for indicator functions in every finite dimension.
- `Metric.integral_indicator_spherical_riesz_le_closedSphericalCap`, `Metric.lintegral_closedSphericalCap_inter_le`, `Metric.integral_uniformSphereMeasure_closedSphericalCap_inter_le`, `Metric.lintegral_uniformSphereMeasure_closedSphericalCap_inter_le`: two-set and single-set closed spherical cap convolution inequalities (`ℝ` and `ℝ≥0∞` integral forms).

**Literature-linked results**

- *theorem, exact match* — Proves the Baernstein-Taylor spherical Riesz rearrangement inequality maximizing pair-kernel integrals and cap-intersection convolutions at concentric equimeasurable spherical caps. (5 declarations; Baernstein & Taylor 1976; Brock & Solynin 1999; Baernstein 2019)

**Sources**: [Baernstein 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Baernstein & Taylor 1976](https://doi.org/10.1215/s0012-7094-76-04322-2), *Spherical rearrangements, subharmonic functions, and ∗-functions in n-space*; [Brock & Solynin 1999](https://doi.org/10.1090/s0002-9947-99-02558-1), *An approach to symmetrization via polarization*


### Witnesses for the Baernstein–Taylor Spherical Riesz Rearrangement Inequality

`PaperLib.Geometry.Sphere.SphericalRearrangementWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/SphericalRearrangementWitness.lean) · 2 public theorems · 0 definitions · 513 lines

Concrete positive equality and strict-inequality witnesses on the circle `Metric.sphere (0 : EuclideanSpace ℝ (Fin 2)) 1` for the Baernstein–Taylor spherical cap convolution inequality (`Metric.integral_uniformSphereMeasure_closedSphericalCap_inter_le`).

**Main declarations**

- `Metric.exists_pos_eq_spherical_riesz_euclideanFinTwo`: antipodal opposite closed hemisphere witness achieving positive exact equality in the single-set spherical cap convolution inequality.
- `Metric.exists_strict_lt_spherical_riesz_euclideanFinTwo`: two-antipodal-cap union witness achieving strict positive inequality against its equimeasurable single closed spherical cap.

**Literature-linked results**

- *theorem, close match* — Constructs explicit antipodal-hemisphere equality and disjoint-arc strict-inequality witnesses on S^1 for spherical cap convolution rearrangement. (2 declarations; Baernstein & Taylor 1976; Baernstein 2019)

**Sources**: [Baernstein 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Baernstein & Taylor 1976](https://doi.org/10.1215/s0012-7094-76-04322-2), *Spherical rearrangements, subharmonic functions, and ∗-functions in n-space*


### Kinematics of Tangent Circles and Quaternionic Tangent Frames

`PaperLib.Geometry.Sphere.TangentCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/TangentCircle.lean) · 42 public theorems · 3 definitions · 610 lines

This module develops, unconditionally under standard Lean axioms, the symmetry, differential kinematics, constant speed, curvature acceleration, and sphere tangency of the parametrized tangent circles `TauCeti.tangentCircle` in a real inner product space, together with the algebraic equivariance, linear independence, augmented four-frame, imaginary quaternion span, and unit `3`-sphere orthonormal basis properties of the quaternionic tangent frame `TauCeti.quaternionFrame`.

**Main definitions**

- `PaperLib.Geometry.Sphere.quaternionAugmentedFrame`: the augmented quaternionic four-frame `(x, x <• i, x <• j, x <• k)` obtained by prepending `x` to `TauCeti.quaternionFrame x`.
- `PaperLib.Geometry.Sphere.quaternionAugmentedOrthonormalBasis`: the orthonormal basis of `ℍ` over `ℝ` associated with a unit quaternion `x : ℍ`.

**Main results**

- `PaperLib.Geometry.Sphere.tangentCircle_eq_midpoint_add`, `PaperLib.Geometry.Sphere.tangentCircle_sub_midpoint`, `PaperLib.Geometry.Sphere.tangentCircle_sub_mem_span`, `PaperLib.Geometry.Sphere.norm_tangentCircle_sub_midpoint`: midpoint decomposition, affine plane containment, and constant radius `‖q - p‖ / 2` of `TauCeti.tangentCircle`.
- `PaperLib.Geometry.Sphere.tangentCircle_neg_angle`, `PaperLib.Geometry.Sphere.tangentCircle_two_pi_sub`, `PaperLib.Geometry.Sphere.tangentCircle_add_pi`: angle reflection and half-period shift symmetries of `TauCeti.tangentCircle`.
- `PaperLib.Geometry.Sphere.contDiff_tangentCircle_angle`, `PaperLib.Geometry.Sphere.hasDerivAt_tangentCircle`, `PaperLib.Geometry.Sphere.deriv_tangentCircle`, `PaperLib.Geometry.Sphere.hasDerivAt_deriv_tangentCircle`, `PaperLib.Geometry.Sphere.deriv_deriv_tangentCircle`, `PaperLib.Geometry.Sphere.iteratedDeriv_two_tangentCircle`, `PaperLib.Geometry.Sphere.deriv_deriv_tangentCircle_eq_midpoint_sub`: smoothness, velocity, and centripetal acceleration of `TauCeti.tangentCircle`.
- `PaperLib.Geometry.Sphere.norm_deriv_tangentCircle`, `PaperLib.Geometry.Sphere.inner_deriv_tangentCircle_sub_midpoint`, `PaperLib.Geometry.Sphere.inner_deriv_tangentCircle_self`: constant speed `‖q - p‖ / 2`, orthogonality to the radial vector from the midpoint, and tangency to the unit sphere.
- `PaperLib.Geometry.Sphere.map_quaternionFrame`, `PaperLib.Geometry.Sphere.norm_quaternionFrame`, `PaperLib.Geometry.Sphere.quaternionFrame_zero_vec`, `PaperLib.Geometry.Sphere.quaternionFrame_neg`, `PaperLib.Geometry.Sphere.quaternionFrame_smul`: norm, linearity, and `ℍᵐᵒᵖ`-equivariance of `TauCeti.quaternionFrame`.
- `PaperLib.Geometry.Sphere.inner_quaternionFrame_eq_zero_of_ne`, `PaperLib.Geometry.Sphere.linearIndependent_quaternionFrame`, `PaperLib.Geometry.Sphere.orthonormal_quaternionAugmentedFrame`, `PaperLib.Geometry.Sphere.linearIndependent_quaternionAugmentedFrame`: pairwise orthogonality, orthonormality, and `ℝ`-linear independence of `TauCeti.quaternionFrame` and `PaperLib.Geometry.Sphere.quaternionAugmentedFrame`.
- `PaperLib.Geometry.Sphere.span_range_quaternionFrame`, `PaperLib.Geometry.Sphere.span_quaternionFrame_eq_orthogonal`: identification of the `ℝ`-span of `TauCeti.quaternionFrame x` with the purely imaginary quaternion orbit and, on the unit `3`-sphere in `ℍ`, with the tangent hyperplane `(ℝ ∙ x)ᗮ`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Gallier 2011](https://doi.org/10.1007/978-1-4419-9961-0), *Geometric Methods and Applications for Computer Science and Engineering*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Spherical Triangles, Excess, Euler–Cagnoli Formulas, and Gram Realization

`PaperLib.Geometry.Sphere.Triangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/Triangle.lean) · 41 public theorems · 4 definitions · 1,141 lines

This module develops Euclidean 3D cross-product and scalar triple-product infrastructure on `EuclideanSpace ℝ (Fin 3)` together with intrinsic spherical triangle geometry on the unit $2$-sphere `Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1`:

- **3D Euclidean cross and triple products**: `EuclideanSpace.cross` and `EuclideanSpace.tripleProd`, equipped with antisymmetry, bilinearity, orthogonality, the Lagrange/Binet–Cauchy inner-product identity, BAC–CAB vector triple product identities, determinant and Gram-determinant formulas, and linear-independence equivalences.
- **Gram matrix realization and rigidity on $S^2$**: the polynomial identity linking $2(1+p)(1+q)(1+r) - (1+p+q+r)^2$ to the Gram determinant $1 + 2pqr - p^2 - q^2 - r^2$, explicit realization of any admissible triple $(p, q, r) \in (-1, 1)^3$ by unit vectors on $S^2$ with positive orientation (`InnerProductGeometry.exists_unit_vectors_inner_eq`), and uniqueness up to a linear isometric equivalence of $\mathbb{R}^3$ (`InnerProductGeometry.exists_linearIsometryEquiv_of_inner_eq`).
- **Spherical excess and Euler–Cagnoli / van Oosterom–Strackee formulas**: the spherical excess `InnerProductGeometry.sphericalExcess` on the unit sphere of any real inner product space, Girard's strict excess bounds $0 < \Omega < 2\pi$, Euler's half-area cosine formula, Cagnoli's half-area sine formula, the van Oosterom–Strackee complex identity and argument formula, and the $\tan(\Omega / 2)$ / $\alpha = 0$ specializations.
- **Napier's rules and spherical circumcenter**: the three right-spherical-triangle identities (`InnerProductGeometry.napier_right_triangle_rules`), the circumcenter central-angle identity, and existence and uniqueness of the spherical circumcenter of any nondegenerate spherical triangle on $S^2$, accompanied by concrete positive and negative witnesses.

**Main declarations**

- `EuclideanSpace.cross`, `EuclideanSpace.tripleProd`, `EuclideanSpace.inner_cross_cross`, `EuclideanSpace.cross_cross_right`, `EuclideanSpace.cross_cross_left`, `EuclideanSpace.cross_ne_zero_iff_linearIndependent`, `EuclideanSpace.tripleProd_sq`, `EuclideanSpace.tripleProd_sq_of_norm_one`, `EuclideanSpace.tripleProd_ne_zero_iff_linearIndependent`, `EuclideanSpace.cross_cross_eq_tripleProd_smul`: 3D Euclidean cross and scalar triple products.
- `InnerProductGeometry.two_mul_one_add_prod_sub_sq`, `InnerProductGeometry.exists_unit_vectors_inner_eq`, `InnerProductGeometry.exists_linearIsometryEquiv_of_inner_eq`: Gram realization and congruence rigidity on $S^2$.
- `InnerProductGeometry.sphericalExcess`, `InnerProductGeometry.sphericalExcess_pos`, `InnerProductGeometry.sphericalExcess_lt_two_pi`, `InnerProductGeometry.cos_sphericalExcess_div_two`, `InnerProductGeometry.sin_sphericalExcess_div_two`, `InnerProductGeometry.vanOosterom_strackee_complex`, `InnerProductGeometry.arg_vanOosterom_strackee`, `InnerProductGeometry.tan_sphericalExcess_div_two`, `InnerProductGeometry.sphericalExcess_eq_pi_of_sum_eq_zero`: spherical excess bounds and Euler–Cagnoli / van Oosterom–Strackee formulas.
- `InnerProductGeometry.napier_right_triangle_rules`, `InnerProductGeometry.sphericalAngle_eq_angle_sub_smul`, `InnerProductGeometry.existsUnique_sphericalCircumcenter`: Napier's rules and spherical circumcenter existence and uniqueness.
- `InnerProductGeometry.sphericalExcess_octant_witness`, `InnerProductGeometry.sphericalExcess_pi_witness`, `EuclideanSpace.exists_tripleProd_eq_zero_witness`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the van Oosterom-Strackee solid-angle formula, Euler's half-excess tangent formula, Napier's rules for right spherical triangles, and unique circumcenter existence on S^2. (5 declarations; Van Oosterom & Strackee 1983; Berger 1987; Ratcliffe 2006)

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93816-3), *Geometry II*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Van Oosterom & Strackee 1983](https://doi.org/10.1109/tbme.1983.325207), *The Solid Angle of a Plane Triangle*


### Cagnoli's Formula, Spherical Thales Criterion, and Maximum-Area Spherical Triangles

`PaperLib.Geometry.Sphere.TriangleMaxArea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/TriangleMaxArea.lean) · 14 public theorems · 0 definitions · 885 lines

This module develops Cagnoli's half-excess formula, the spherical Thales midpoint criterion, and the monotonicity and maximization of spherical triangle area (excess) as a function of the included angle at fixed adjacent side lengths on the unit $2$-sphere `Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1`:

- **Cagnoli's cotangent half-excess formula**: for any nondegenerate spherical triangle $PQR$ on $S^2$ with adjacent sides $a = \angle(P, R)$, $b = \angle(R, Q)$, included spherical angle $\gamma = \angle_R(P, Q)$, and spherical excess $E$, $$\cot(E / 2) = \frac{1 + \tan(a/2)\tan(b/2)\cos\gamma}{\tan(a/2)\tan(b/2)\sin\gamma}.$$
- **Spherical Thales criterion**: on the unit sphere of any real inner product space, the sign of $\tan(a/2)\tan(b/2) + \cos\gamma$ is determined by comparing the inner products of $P$ and $R$ with the geodesic midpoint `Metric.slerp P Q (1 / 2)`.
- **Monotonicity and unique maximization at fixed adjacent sides**: for fixed side lengths $a, b \in (0, \pi)$, the spherical excess $E$ is strictly increasing in $\gamma \in (0, \pi)$ whenever $a + b \ge \pi$. When $a + b < \pi$, $E$ is strictly increasing on $(0, \gamma_*]$ and strictly decreasing on $[\gamma_*, \pi)$, attaining its unique global maximum $2 \arccos(-\tan(a/2)\tan(b/2)) - \pi$ at the critical angle $\gamma_* = \arccos(-\tan(a/2)\tan(b/2))$.

**Main declarations**

- `PaperLib.InnerProductGeometry.sphericalTriangleExcess_eq_sphericalExcess`
- `PaperLib.InnerProductGeometry.abs_tripleProd_eq_sin_mul_sin_mul_sin_sphericalAngle`
- `PaperLib.InnerProductGeometry.cot_half_sphericalTriangleExcess_eq`
- `PaperLib.InnerProductGeometry.one_add_inner_sub_inner_eq_mul_tan_add_cos`
- `PaperLib.InnerProductGeometry.inner_slerp_half_gt_iff_cos_sphericalAngle_lt`
- `PaperLib.InnerProductGeometry.angle_add_lt_pi_of_inner_slerp_half_lt`
- `PaperLib.InnerProductGeometry.continuousAt_sphericalTriangleExcess`
- `PaperLib.InnerProductGeometry.sphericalTriangleExcess_lt_of_sphericalAngle_lt_of_cos_ge`
- `PaperLib.InnerProductGeometry.sphericalTriangleExcess_lt_of_sphericalAngle_lt_of_angle_add_ge_pi`
- `PaperLib.InnerProductGeometry.sphericalTriangleExcess_gt_of_sphericalAngle_lt_of_cos_le`
- `PaperLib.InnerProductGeometry.sphericalTriangleExcess_le_max_of_angle_add_lt_pi`
- `PaperLib.InnerProductGeometry.sphericalTriangleExcess_eq_max_iff_of_angle_add_lt_pi`
- `PaperLib.InnerProductGeometry.exists_sphericalTriangle_of_sides_and_angle`
- `PaperLib.InnerProductGeometry.exists_max_sphericalTriangleExcess`
- All proofs depend only on standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves Cagnoli's cotangent half-excess formula, the spherical midpoint/Thales angle criterion, and monotonicity and unique maximization of spherical triangle excess at fixed adjacent side lengths. (9 declarations; Berger 1987; Burago & Zalgaller 1988; Fejes Tóth 1972)

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93816-3), *Geometry II*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*


### Spherical Triangle Realizability, Uniform Side Scaling, and Toponogov Angle Comparison

`PaperLib.Geometry.Sphere.TriangleScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/TriangleScaling.lean) · 60 public theorems · 5 definitions · 884 lines

Spherical triangle side-length realizability on $S^2$, concavity of `Real.mulCot` ($x \mapsto x \cot x$), strict monotonicity of spherical angles under uniform side scaling (strengthening Prosanov's weak monotonicity lemma), spherical Toponogov angle comparison, spherical projection deficit positivity, and perimeter-threshold sharpness witnesses.

**Main declarations**

- `InnerProductGeometry.IsSphericalTriangleSides`, `InnerProductGeometry.isSphericalTriangleSides_iff_exists_sphere_triangle`, `InnerProductGeometry.gram_det_cos_eq_four_mul_sin`: admissible side triples and realizability.
- `InnerProductGeometry.sphericalTriangleAngle`, `InnerProductGeometry.euclideanTriangleAngle`, `InnerProductGeometry.tan_sphericalTriangleAngle_div_two_sq`, `InnerProductGeometry.tan_euclideanTriangleAngle_div_two_sq`: intrinsic angles and half-angles.
- `Real.mulCot`, `Real.mulCot_eq_cos_div_sinc`, `Real.strictAntiOn_mulCot`, `Real.strictConcaveOn_mulCot`, `Real.mulCot_add_gt_mulCot_add_of_pos`: concavity of $x \cot x$.
- `InnerProductGeometry.hasDerivAt_log_tan_sphericalTriangleAngle_scale_sq`, `InnerProductGeometry.strictMonoOn_sphericalTriangleAngle_scale`, `InnerProductGeometry.sphericalTriangleAngle_lt_exp_scale`, `InnerProductGeometry.tendsto_sphericalTriangleAngle_scale_zero`, `InnerProductGeometry.euclideanTriangleAngle_lt_sphericalTriangleAngle`, `InnerProductGeometry.spherical_projection_deficit_pos`: scaling, Toponogov, projection deficit.
- `InnerProductGeometry.sphericalTriangleAngle_pi_div_three_lt_pi_div_two`, `InnerProductGeometry.not_isSphericalTriangleSides_three_pi_div_four`, `InnerProductGeometry.exists_exp_scale_lt_pi_not_isSphericalTriangleSides`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Proves strict concavity of x cot x, strict monotonicity of spherical triangle angles under uniform side scaling, Toponogov comparison with Euclidean angles, and projection-deficit positivity. (5 declarations; Prosanov 2020; Luo 2014; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Chavel 2006](https://doi.org/10.1017/cbo9780511616822), *Riemannian Geometry*; [Prosanov 2020](https://doi.org/10.1007/s10711-019-00480-y), *Ideal polyhedral surfaces in Fuchsian manifolds*; [Luo 2014](https://doi.org/10.4310/jdg/1393424919), *Rigidity of polyhedral surfaces, I*


### Unit-Normal Integrals on Spheres, Great Circles, and Hemispheres

`PaperLib.Geometry.Sphere.UnitNormalIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/UnitNormalIntegral.lean) · 53 public theorems · 2 definitions · 1,083 lines

Exact Bochner unit-normal (position-vector) integrals on unit spheres, great circles, great half-circles, and 2-sphere hemispheres in finite-dimensional real inner product spaces:

1. **Antipodal vanishing on full spheres and symmetric subspheres**: the full-sphere integral of the unit normal vanishes under both Mathlib's `Measure.toSphere volume` and the ambient normalized Euclidean Hausdorff measure `μHE[d]` on spheres `Metric.sphere (0 : E) r`, linear subspace sections, and great circles.
2. **1D great-circle and half-circle `μHE[1]` unit-normal integrals**: for orthonormal unit vectors `p, q`, the great-circle parametrization `θ ↦ (TauCeti.greatCircle p q hpq θ : E)` is `1`-Lipschitz, injective on `[-π / 2, π / 2]`, and maps `[-π / 2, π / 2]` onto `Metric.greatHalfCircle p q`. Applying the 1D curve area formula identifies `(μHE[1]).restrict (Metric.greatHalfCircle p q)` with the pushforward of Lebesgue measure on `[-π / 2, π / 2]`, yielding length `π` and exact vector integral `2 • p` (and `2 • L p` under any continuous linear map `L`), together with 3D orthogonal-complement and 2D unit-circle specializations.
3. **2-sphere (`dim E = 3`) hemisphere unit-normal integrals**: reflection symmetry across the axis `ℝ ∙ v` annihilates the orthogonal component `(ℝ ∙ v)ᗮ` of the open-hemisphere integral, while the uniform-sphere height distribution (`Beta(1, 1) = Uniform(0, 1)`) and total surface area `4π` determine the axial component `π`, yielding `π • v` on both `Metric.openHemisphere v` and `Metric.closedHemisphere v` under `Measure.toSphere volume` and `μHE[2]`, as well as `π • L v` under any continuous linear map `L`.
4. **Concrete witnesses**: positive and negative evaluations on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)` witnessing non-vanishing, antipodal vanishing, and `2 ≠ π / 2`.

**Main declarations**

- `Metric.greatHalfCircle`, `Metric.openGreatHalfCircle`, `Metric.greatHalfCircle_def`, `Metric.mem_greatHalfCircle`, `Metric.openGreatHalfCircle_def`, `Metric.mem_openGreatHalfCircle`, `Metric.greatHalfCircle_sdiff_openGreatHalfCircle_eq`.
- `Metric.lipschitzWith_coe_greatCircle`, `Metric.injOn_coe_greatCircle_Icc`, `Metric.image_coe_greatCircle_Icc`.
- `InnerProductGeometry.integral_coe_toSphere_volume`, `InnerProductGeometry.setIntegral_sphere_euclideanHausdorffMeasure`, `InnerProductGeometry.setIntegral_greatCircle_euclideanHausdorffMeasure`, `InnerProductGeometry.setIntegral_sphere_ortho_euclideanHausdorffMeasure`.
- `InnerProductGeometry.euclideanHausdorffMeasure_one_restrict_greatHalfCircle`, `InnerProductGeometry.euclideanHausdorffMeasure_one_greatHalfCircle`, `InnerProductGeometry.setIntegral_greatHalfCircle`, `InnerProductGeometry.setIntegral_openGreatHalfCircle`, `InnerProductGeometry.setIntegral_clm_greatHalfCircle`, `InnerProductGeometry.setIntegral_setOf_inner_zero_nonneg_euclideanHausdorffMeasure`, `InnerProductGeometry.setIntegral_setOf_inner_nonneg_euclideanFinTwo`.
- `InnerProductGeometry.setIntegral_openHemisphere_inner_uniformSphereMeasure`, `InnerProductGeometry.setIntegral_openHemisphere_toSphere_volume`, `InnerProductGeometry.setIntegral_closedHemisphere_toSphere_volume`, `InnerProductGeometry.setIntegral_setOf_inner_nonneg_euclideanHausdorffMeasure_two`, `InnerProductGeometry.setIntegral_setOf_inner_pos_euclideanHausdorffMeasure_two`, `InnerProductGeometry.setIntegral_clm_setOf_inner_nonneg_euclideanHausdorffMeasure_two`.
- `InnerProductGeometry.unitNormalIntegral_euclideanFinTwo_witness`, `InnerProductGeometry.unitNormalIntegral_euclideanFinThree_witness`.

**Literature-linked results**

- *theorem, close match* — Proves antipodal vanishing of full-sphere unit-normal integrals and evaluates exact nonzero hemisphere centroid integrals under Measure.toSphere and muHE[2]. (5 declarations; Mattila 1995; Federer 1996; Schneider & Weil 2008)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Berger 1987](https://doi.org/10.1007/978-3-540-93816-3), *Geometry II*


### Dimension-Free Volumetric Covering on Euclidean Unit Spheres

`PaperLib.Geometry.Sphere.VolumetricCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/VolumetricCovering.lean) · 1 public theorems · 0 definitions · 231 lines

On the unit sphere `Metric.sphere (0 : EuclideanSpace ℝ (Fin d)) 1` in `d`-dimensional Euclidean space, any subset admits an internal finite `ρ`-cover (`ρ > 0`) of cardinality at most `(1 + 2 / ρ) ^ d`, proved unconditionally under standard Lean axioms.

**Main results**

- `Metric.exists_finset_sphere_cover_volumetric`: internal finite `ρ`-cover of any subset of `Metric.sphere (0 : EuclideanSpace ℝ (Fin d)) 1` with cardinality at most `(1 + 2 / ρ) ^ d`.

**Literature-linked results**

- *theorem, exact match* — Proves that every subset of the unit sphere in R^d admits an internal finite rho-net of cardinality at most (1 + 2 / rho)^d via a volumetric ball-packing argument. (1 declaration; Vershynin 2018; Milman & Schechtman 1986; Verger-Gaugry 2005)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Milman & Schechtman 1986](https://doi.org/10.1007/bfb0075912), *Asymptotic Theory of Finite Dimensional Normed Spaces*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Verger-Gaugry 2005](https://doi.org/10.1007/s00454-004-2916-2), *Covering a Ball with Smaller Equal Balls in R^n*


### Spherical Geodesic Distance, Polar Integration, and Voronoi Comparison

`PaperLib.Geometry.Sphere.VoronoiComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/VoronoiComparison.lean) · 67 public theorems · 12 definitions · 1,436 lines

Flags: 1 formalization caveat

In a real inner product space `E`, `Metric.sphericalDist x y = Real.arccos ⟪(x : E), (y : E)⟫` is the geodesic distance on `Metric.sphere (0 : E) 1`, `Metric.sphereSetDist T ω` is the minimum distance from `ω` to a finite set `T` (`π` if `T = ∅`), `Metric.antipodalDist e ω` is the distance to `Metric.antipodalPair e`, and `Metric.sphereNbhd T ε = {ω | sphereSetDist T ω ≤ ε}`.

**Main declarations**

- `Metric.sphericalDist`, `Metric.sphereSetDist`, `Metric.antipodalPair`, `Metric.antipodalDist`, `Metric.sphereNbhd`, `Metric.polarSphere`, `Metric.polarMeasure`, `Metric.measurePreserving_polarSphere`, `Metric.lintegral_toSphere_eq_lintegral_polar`, `Metric.integral_toSphere_eq_integral_polar`, `Metric.integral_antipodalDist_eq`, `Metric.sphericalVoronoiCell`, `Metric.voronoiRadius`, `Metric.integral_sphereSetDist_le_antipodalDist`, `Metric.eq_antipodal_pair_of_integral_sphereSetDist_eq`, `Metric.measure_setOf_sphereSetDist_gt_le`, `Metric.measure_antipodalNbhd_le_sphereNbhd`, `Metric.measureReal_antipodalNbhd_le_sphereNbhd`.

**Literature-linked results**

- *theorem, close match* — Proves that among 2-point subsets of S^(d-1), antipodal pairs uniquely maximize mean geodesic distance and minimize epsilon-neighborhood measure, with planar sharpness witnesses. (5 declarations; Fejes Tóth 1972; Böröczky, Jr 2004; Du, Gunzburger & Ju 2003)

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Du, Gunzburger & Ju 2003](https://doi.org/10.1016/s0045-7825(03)00394-3), *Voronoi-based finite volume methods, optimal Voronoi meshes, and PDEs on the sphere*; [Augenbaum & Peskin 1985](https://doi.org/10.1016/0021-9991(85)90140-8), *On the construction of the Voronoi mesh on a sphere*


### Spherical Cap Covering Numbers and Wyner's Asymptotic Theorem

`PaperLib.Geometry.Sphere.WynerCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/WynerCovering.lean) · 20 public theorems · 3 definitions · 1,222 lines

For a dimension `n : ℕ` and angular radius `θ : ℝ`, the spherical cap covering number `InnerProductGeometry.sphericalCapCoveringNumber n θ` (`M_c(n, θ)`) is the minimum cardinality of a finite subset `C` of the unit sphere `Metric.sphere (0 : EuclideanSpace ℝ (Fin n)) 1` whose closed spherical caps `Metric.closedSphericalCap (c : EuclideanSpace ℝ (Fin n)) (Real.cos θ)` cover the entire unit sphere.

**Main definitions**

- `InnerProductGeometry.sphericalCapCoveringNumber`: minimum size of a closed spherical cap cover of angular radius `θ` on `Metric.sphere (0 : EuclideanSpace ℝ (Fin n)) 1`.
- `InnerProductGeometry.signedBasisCodeFinThree`: six-point signed coordinate basis covering code `{±e₀, ±e₁, ±e₂}` on `EuclideanSpace ℝ (Fin 3)`.

**Main results**

- `InnerProductGeometry.sphericalCapCoveringNumber_def`, `InnerProductGeometry.exists_finset_closedSphericalCap_cover_card_eq`, `InnerProductGeometry.sphericalCapCoveringNumber_pos`, `InnerProductGeometry.sphericalCapCoveringNumber_le`, `InnerProductGeometry.optSphericalCovRad_le_of_sphericalCapCoveringNumber_le`: basic properties and covering-radius comparison for `sphericalCapCoveringNumber`.
- `InnerProductGeometry.uniformSphereMeasure_closedSphericalCap_eq_ofReal_capVolume`, `InnerProductGeometry.uniformSphereMeasure_closedSphericalCap_const`, `InnerProductGeometry.uniformSphereMeasure_closedSphericalCap_toReal_eq_capVolume`, `InnerProductGeometry.uniformSphereMeasure_closedSphericalCap_toReal_ge`, `InnerProductGeometry.uniformSphereMeasure_closedSphericalCap_toReal_le`, `InnerProductGeometry.uniformSphereMeasure_closedSphericalCap_toReal_asymp`: exact Beta/slice cap measure identity, center independence, and two-sided uniform asymptotics for `n ≥ 3`.
- `InnerProductGeometry.tendsto_log_sphericalCapCoveringNumber_div`, `InnerProductGeometry.isLittleO_log_sphericalCapCoveringNumber_add`, `InnerProductGeometry.wyner_sphericalCapCoveringNumber`, `InnerProductGeometry.optSphericalCovRad_nat_floor_pow_le`, `InnerProductGeometry.optSphericalCovRad_pow_le`: Wyner's asymptotic cap covering theorem and exponential upper bounds on `optSphericalCovRad`.
- `InnerProductGeometry.signedBasisCodeFinThree_def`, `InnerProductGeometry.signedBasisCodeFinThree_card_le`, `InnerProductGeometry.sphericalCapCoveringNumber_three_arccos_inv_sqrt_three_le`, `InnerProductGeometry.one_le_sphericalCapCoveringNumber_three_arccos_inv_sqrt_three`: concrete octahedral covering witness on `EuclideanSpace ℝ (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Proves Wyner's exponential asymptotic theorem for spherical cap covering numbers, polynomial-size optimal covering-radius bounds, and the 3D octahedral covering witness. (5 declarations; Rogers 1963; Böröczky & Wintsche 2003; Dumer 2007; Gilbert 1965)

**Sources**: [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Ericson & Zinoviev 2001](https://doi.org/10.1016/s0924-6509(01)x8044-6), *Codes on Euclidean Spheres*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Rogers 1963](https://doi.org/10.1112/s0025579300004083), *Covering a sphere with spheres*; [Böröczky & Wintsche 2003](https://doi.org/10.1007/978-3-642-55566-4_10), *Covering the Sphere by Equal Spherical Balls*; [Dumer 2007](https://doi.org/10.1007/s00454-007-9000-7), *Covering Spheres with Spheres*; [Gilbert 1965](https://doi.org/10.1093/biomet/52.3-4.323), *The probability of covering a sphere with N circular caps*


### Spherical Cap Measures, Zonal Integration, and Distance Integrals

`PaperLib.Geometry.Sphere.ZonalIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Sphere/ZonalIntegral.lean) · 66 public theorems · 4 definitions · 1,296 lines

In a finite-dimensional real inner product space `E` of dimension `d + 1 ≥ 2` equipped with the normalized uniform sphere probability measure `TauCeti.Probability.uniformSphereMeasure E`, this module develops exact formulas, dimension-uniform estimates, and distance/moment evaluations on `Metric.sphere (0 : E) 1`:

1. **Zonal integration and Stolarsky constants**: the zonal normalizing factor `Metric.sphericalZonalDensityConst d = Γ((d + 1) / 2) / (√π * Γ(d / 2))`, the Stolarsky constant `Metric.stolarskyChordConst d = sphericalZonalDensityConst d / d` with strict Gautschi bounds, the general height-coordinate zonal integration formula on `Metric.sphere (0 : E) 1`, and the exact first absolute moment `∫ y, |⟪v, (y : E)⟫| dσ = 2 * C_d * ‖v‖`.
2. **Spherical cap measure**: `Metric.sphericalCapMeasure d t` via the symmetric regularized incomplete Beta function, equality with `uniformSphereMeasure E` on both `Metric.closedSphericalCap` and `Metric.openSphericalCap` (for every `t : ℝ`), exact height-integral and low-dimensional (`d = 1`, `d = 2`) formulas, reflection symmetry, strict antitonicity, derivative, and the non-asymptotic two-sided cap-measure estimates via integration by parts.
3. **Distance and moment integrals**: the closed-form Gamma formula for the expected chordal distance `Metric.sphericalChordIntegral d`, the exact expectation `1 / 2` for the normalized geodesic distance `Metric.sphericalDist 1 x y / π` (for all `Nontrivial E`), and even/odd inner-product moment integrals.

**Main declarations**

- `Metric.sphericalZonalDensityConst`, `Metric.stolarskyChordConst`, `Metric.stolarskyChordConst_bounds`, `Metric.integral_zonal_uniformSphereMeasure_height`, `Metric.integral_abs_inner_uniformSphereMeasure`.
- `Metric.sphericalCapMeasure`, `Metric.uniformSphereMeasure_real_closedSphericalCap`, `Metric.uniformSphereMeasure_real_openSphericalCap`, `Metric.sphericalCapMeasure_eq_integral`, `Metric.sphericalCapMeasure_neg`, `Metric.sphericalCapMeasure_zero`, `Metric.sphericalCapMeasure_strictAntiOn`, `Metric.hasDerivAt_sphericalCapMeasure`, `Metric.sphericalCapMeasure_one_dim`, `Metric.sphericalCapMeasure_two_dim`, `Metric.sphericalCapMeasure_bounds_stolarskyChordConst`, `Metric.sphericalCapMeasure_bounds`.
- `Metric.sphericalChordIntegral`, `Metric.integral_dist_uniformSphereMeasure`, `Metric.integral_integral_dist_uniformSphereMeasure`, `Metric.integral_sphericalDist_div_pi_uniformSphereMeasure`, `Metric.integral_integral_sphericalDist_div_pi_uniformSphereMeasure`, `Metric.integral_inner_pow_two_mul_uniformSphereMeasure`, `Metric.integral_inner_pow_two_mul_add_one_uniformSphereMeasure`.

**Literature-linked results**

- *theorem, close match* — Proves zonal height-integration formulas, Stolarsky constant bounds and cap-measure links, double factorial even inner-product moments, and exact mean chordal distances on S^1 and S^2. (6 declarations; Stolarsky 1973; Stolarsky 1972; Brauchart & Grabner 2015; Dai & Xu 2013)

**Sources**: [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Stolarsky 1973](https://doi.org/10.1090/s0002-9939-1973-0333995-9), *Sums of distances between points on a sphere. II*; [Stolarsky 1972](https://doi.org/10.1090/s0002-9939-1972-0303418-3), *Sums of distances between points on a sphere*; [Brauchart & Grabner 2015](https://doi.org/10.1016/j.jco.2015.02.003), *Distributing many points on spheres: Minimal energy and designs*


