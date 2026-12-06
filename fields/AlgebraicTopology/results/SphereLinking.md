# Sphere Linking

Area `PaperLib.AlgebraicTopology.SphereLinking` of DeepMind's PaperLib: 12 modules, 235 public theorems, 107 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BorsukOddDegree` | 36 | Smith Transfer Exactness and Borsuk's Antipodal Odd-Degree Theorem |
| `GenericImmersion` | 12 | Double-Point Counts and Transversal Linking-Number Parity for Generic PL Immersions |
| `JoinDeletedSphere` | 24 | Deleted-Join Sphere Model and Odd Test Map for `[3]^{*(n+1)}` |
| `JoinDoublePoint` | 24 | Explicit Affine Single-Double-Point Model of `[3]^{*(n+1)}` |
| `JoinVanKampen` | 3 | The Van Kampen--Flores Theorem for `[3]^{*(n+1)}` |
| `LinkingNumber` | 20 | Mod-2 Euclidean Linking Number of Disjoint Spheres |
| `OddZeroParity` | 13 | Antipodal Zero-Pair Parity for Continuous Odd Maps on Spheres |
| `RadialCone` | 34 | Radial Cones, Sphere Subspaces, and Proper Linking Cone Maps |
| `SimplexDeletedSphere` | 24 | Deleted-Product Sphere and Odd Double-Point Map for `Δ^{2n + 2}` |
| `SimplexDoublePoint` | 24 | Explicit Affine Single-Double-Point Model of the `n`-Skeleton of `Δ^{2n+2}` |
| `SimplexVanKampen` | 3 | The Van Kampen--Flores Theorem for the `n`-Skeleton of the `(2n + 2)`-Simplex |
| `SimplicialApproximation` | 18 | Finite Linear Subdivisions, General Position, and Generic PL Approximation |

### Smith Transfer Exactness and Borsuk's Antipodal Odd-Degree Theorem

`PaperLib.AlgebraicTopology.SphereLinking.BorsukOddDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/BorsukOddDegree.lean) · 36 public theorems · 21 definitions · 1,446 lines

This module establishes P. A. Smith's two-sheeted covering chain short exact sequence over `ZMod 2` for the antipodal quotient covering `S^m → ℝP^m`, proves that every continuous odd self-map of `S^m` (`m ≥ 1`) induces isomorphisms on `ZMod 2`-singular homology of `ℝP^m` up to degree `m` and on `H_m(S^m; ZMod 2)`, and deduces **Borsuk's Antipodal Odd-Degree Theorem** on unit spheres of arbitrary nontrivial finite-dimensional real normed spaces (across arbitrary universes), together with radially normalized odd maps, the companion even-map even-degree theorem, the Borsuk–Ulam theorem, and sharpness benchmarks.

**Main declarations**

- `ContinuousLinearEquiv.unitSphereHomeomorph`: odd radial-normalization homeomorphism `Metric.sphere (0 : E) 1 ≃ₜ Metric.sphere (0 : F) 1` induced by `e : E ≃L[ℝ] F`.
- `ContinuousMap.normalizeToSphere`: radially normalized continuous self-map `x ↦ ⟨‖e (g x)‖⁻¹ • e (g x), ...⟩` of `Metric.sphere (0 : E) 1` associated to `e : F ≃L[ℝ] E` and a continuous nowhere-vanishing map `g : Metric.sphere (0 : E) 1 → F`.
- `AlgebraicTopology.descendOddMap`, `AlgebraicTopology.smithTransferChainMap`, `AlgebraicTopology.smithProjChainMap`, `AlgebraicTopology.smithShortComplex`, `AlgebraicTopology.shortExact_smithShortComplex`: Smith two-sheeted covering chain short exact sequence `0 ⟶ C_•(ℝP^m; ZMod 2) ⟶ C_•(S^m; ZMod 2) ⟶ C_•(ℝP^m; ZMod 2) ⟶ 0` and equivariant transfer naturality under odd self-maps.
- `AlgebraicTopology.isIso_smithShortComplex_δ`, `AlgebraicTopology.isIso_homologyMap_smithTransferChainMap_top`, `AlgebraicTopology.isIso_singularHomologyMap_descendOddMap`, `AlgebraicTopology.isIso_singularHomologyMap_of_map_neg`: connecting-homomorphism, top-transfer, projective-homology, and sphere-top-homology `ZMod 2`-isomorphisms.
- `ContinuousMap.odd_sphereDegree_of_map_neg`, `ContinuousMap.sphereDegree_zmod2_eq_one_of_map_neg`, `ContinuousMap.sphereDegree_ne_zero_of_map_neg`, `ContinuousMap.surjective_unitSphere_of_map_neg`, `ContinuousMap.not_nullhomotopic_unitSphere_of_map_neg`: Borsuk's antipodal odd-degree theorem and its surjectivity and non-nullhomotopy corollaries on arbitrary nontrivial finite-dimensional real normed spaces.
- `ContinuousMap.odd_sphereDegree_normalizeToSphere`, `ContinuousMap.sphereDegree_normalizeToSphere_zmod2_eq_one`: odd mapping degree of radially normalized continuous nowhere-vanishing odd maps.
- `ContinuousMap.even_sphereDegree_of_map_neg_eq`, `ContinuousMap.sphereDegree_zmod2_eq_zero_of_map_neg_eq`: companion parity law showing every continuous even self-map `f (-x) = f x` of `Metric.sphere (0 : E) 1` has even mapping degree.
- `ContinuousMap.exists_apply_eq_zero_of_map_neg_of_finrank_lt`, `ContinuousMap.exists_apply_eq_apply_neg_of_finrank_lt`: the Borsuk–Ulam theorem for continuous maps from `Metric.sphere (0 : E) 1` into lower-dimensional real normed spaces.
- `ContinuousMap.circleSquaringMap`, `ContinuousMap.even_sphereDegree_circleSquaringMap`, `ContinuousMap.sphereDegree_circleSquaringMap_ne_zero`: the even squaring map `z ↦ z^2` on `Metric.sphere (0 : ℂ) 1` with nonzero even mapping degree, witnessing sharpness of the oddness hypothesis.

**Sources**: Hatcher 2002, *Algebraic topology*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Double-Point Counts and Transversal Linking-Number Parity for Generic PL Immersions

`PaperLib.AlgebraicTopology.SphereLinking.GenericImmersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/GenericImmersion.lean) · 12 public theorems · 5 definitions · 1,481 lines

This module develops the double-point locus (`doublePointSet`, `doublePointCount`), finiteness and open-interior localization of transverse double points (`finite_doublePointSet_of_isGenericPLImmersion`), the van Kampen double-point sum (`disjointNSimplexPairs`, `vanKampenDoublePointSum`), and the transversal linking-number parity theorem (`zmod2LinkingNumber_eq_sum_doublePointCount_of_homotopy`, `zmod2LinkingNumber_eq_sum_doublePointCount`, `zmod2LinkingNumber_eq_sum_doublePointCount_of_dist_lt`) relating `AlgebraicTopology.zmod2LinkingNumber` to the mod-`2` double-point count of a generic PL immersion.

**Main declarations**

- `AlgebraicTopology.doublePointSet`, `AlgebraicTopology.doublePointSet_def`, `AlgebraicTopology.mem_doublePointSet`, `AlgebraicTopology.doublePointCount`, `AlgebraicTopology.doublePointCount_def`, `AlgebraicTopology.doublePointCount_comm`, `AlgebraicTopology.support_eq_of_mem_doublePointSet_of_isGenericPLImmersion`, `AlgebraicTopology.finite_doublePointSet_of_isGenericPLImmersion`, `AlgebraicTopology.disjointNSimplexPairs`, `AlgebraicTopology.disjointNSimplexPairs_def`, `AlgebraicTopology.mem_disjointNSimplexPairs_mk`, `AlgebraicTopology.vanKampenDoublePointSum`, `AlgebraicTopology.vanKampenDoublePointSum_def`: double-point sets, finiteness and open-interior property for generic PL immersions, and the van Kampen double-point sum over disjoint `n`-simplex pairs.
- `AlgebraicTopology.zmod2LinkingNumber_eq_sum_doublePointCount_of_homotopy`, `AlgebraicTopology.zmod2LinkingNumber_eq_sum_doublePointCount`, `AlgebraicTopology.zmod2LinkingNumber_eq_sum_doublePointCount_of_dist_lt`: transversal linking-number parity identifying `zmod2LinkingNumber (n - 1) n` on a simplex boundary and a disjoint `n`-sphere subcomplex with the mod-`2` sum of interior double points.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [van Kampen 1933](https://doi.org/10.1007/bf02940628), *Komplexe in euklidischen Räumen*; [Shapiro 1957](https://doi.org/10.2307/1969998), *Obstructions to the Imbedding of a Complex in a Euclidean Space.: I. The First Obstruction*


### Deleted-Join Sphere Model and Odd Test Map for `[3]^{*(n+1)}`

`PaperLib.AlgebraicTopology.SphereLinking.JoinDeletedSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/JoinDeletedSphere.lean) · 24 public theorems · 16 definitions · 745 lines

This module constructs the coordinate deleted-join sphere `deletedJoinThreeSphere n` for the `(n + 1)`-fold join `[3]^{*(n+1)}`, its explicit antipode-preserving homeomorphism `deletedJoinThreeHomeomorphSphereModel n` onto `SphereModel (2 * n + 1)`, the positive/negative barycentric decomposition (`joinPosWeight`, `joinNegWeight`, `joinPosRealization`, `joinNegRealization`), the inverse mixing construction `mixToDeletedJoin`, and the continuous odd double-point test map `joinTestMap` for any continuous map `|[3]^{*(n+1)}| → ℝ^{2n}`.

**Main declarations**

- `AlgebraicTopology.deletedJoinThreeSphere`, `AlgebraicTopology.deletedJoinThreeAntipode`, `AlgebraicTopology.deletedJoinThreeHomeomorphSphereModel`, `AlgebraicTopology.deletedJoinThreeHomeomorphSphereModel_neg`: deleted-join sphere model and its odd homeomorphism with `SphereModel (2 * n + 1)`.
- `AlgebraicTopology.joinPosWeight`, `AlgebraicTopology.joinNegWeight`, `AlgebraicTopology.joinPosRealization`, `AlgebraicTopology.joinNegRealization`, `AlgebraicTopology.mixToDeletedJoin`: positive/negative barycentric coordinates and mixing map.
- `AlgebraicTopology.joinTestMap`, `AlgebraicTopology.continuous_joinTestMap`, `AlgebraicTopology.joinTestMap_antipode`, `AlgebraicTopology.joinTestMap_eq_zero_iff`: continuous odd test map and characterization of its zeros.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Volovikov 1996](https://doi.org/10.1007/bf02308813), *On the van Kampen-Flores theorem*


### Explicit Affine Single-Double-Point Model of `[3]^{*(n+1)}`

`PaperLib.AlgebraicTopology.SphereLinking.JoinDoublePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/JoinDoublePoint.lean) · 24 public theorems · 9 definitions · 1,482 lines

This module constructs a recursive simplex-wise affine map from the geometric realization of the `(n + 1)`-fold join `TauCeti.indexedJoin (fun _ : Fin (n + 1) ↦ Fin 3)` of a `3`-point discrete space into `EuclideanSpace ℝ (Fin (2 * n))` (`n ≥ 1`), having a unique transverse double point located in the open interiors of a prescribed pair of disjoint `n`-simplices.

**Main declarations**

- `AlgebraicTopology.joinSingleDoublePointCenter`, `AlgebraicTopology.joinSingleDoublePointVertex`, `AlgebraicTopology.joinSingleDoublePointMap`, `AlgebraicTopology.joinSingleDoublePointMap_def`, `AlgebraicTopology.continuous_joinSingleDoublePointMap`, `AlgebraicTopology.joinModelFace0`, `AlgebraicTopology.joinModelFace1`: recursive vertex placement, double-point image, continuous simplex-wise affine map on `[3]^{*(n+1)}`, and its two intersecting `n`-faces.
- `AlgebraicTopology.exists_unique_doublePoint_joinSingleDoublePointMap`, `AlgebraicTopology.exists_affine_singleDoublePoint_joinComplex`, `AlgebraicTopology.exists_affine_isEmbedding_of_lt_joinComplex`, `AlgebraicTopology.exists_isEmbedding_of_lt_joinComplex`: uniqueness, affine independence on every simplex, and transversality of the double-point pair, relabeling to any pair of disjoint `n`-simplices, and affine embeddability of every proper subcomplex into `ℝ^{2n}`.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [van Kampen 1933](https://doi.org/10.1007/bf02940628), *Komplexe in euklidischen Räumen*


### The Van Kampen--Flores Theorem for `[3]^{*(n+1)}`

`PaperLib.AlgebraicTopology.SphereLinking.JoinVanKampen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/JoinVanKampen.lean) · 3 public theorems · 3 definitions · 1,036 lines

This module proves the van Kampen--Flores double-point parity theorem and topological non-embeddability for the `(n + 1)`-fold join `TauCeti.indexedJoin (fun _ : Fin (n + 1) ↦ Fin 3)` (`n ≥ 1`) in `EuclideanSpace ℝ (Fin (2 * n))`, building on the deleted-join sphere and odd test map from `PaperLib.AlgebraicTopology.SphereLinking.JoinDeletedSphere`.

**Main declarations**

- `AlgebraicTopology.vanKampenDoublePointSum_indexedJoinThree_zmod2`: for `1 ≤ n` and every generic PL immersion `φ : |[3]^{*(n+1)}| → ℝ^{2n}`, `(vanKampenDoublePointSum n _ φ : ZMod 2) = 1`.
- `AlgebraicTopology.odd_vanKampenDoublePointSum_indexedJoinThree`: `Odd` refinement of `vanKampenDoublePointSum_indexedJoinThree_zmod2`.
- `AlgebraicTopology.not_exists_isEmbedding_indexedJoinThree`: for `1 ≤ n`, `[3]^{*(n+1)}` admits no topological embedding into `EuclideanSpace ℝ (Fin (2 * n))`.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Flores 1933](https://zbmath.org/?q=an%3A0007.36803), *Über die Existenz n-dimensionaler Komplexe, die nicht in den R_{2n} topologisch einbettbar sind*; [van Kampen 1933](https://doi.org/10.1007/bf02940628), *Komplexe in euklidischen Räumen*


### Mod-2 Euclidean Linking Number of Disjoint Spheres

`PaperLib.AlgebraicTopology.SphereLinking.LinkingNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/LinkingNumber.lean) · 20 public theorems · 9 definitions · 1,203 lines

Flags: 1 formalization caveat

This module defines the topological mod-`2` linking number `AlgebraicTopology.zmod2LinkingNumber p q A B : ZMod 2` for disjoint embedded `p`- and `q`-spheres `A, B ⊆ EuclideanSpace ℝ (Fin m)` in complementary Euclidean codimension `p + q + 1 = m`, via the proper homological mapping degree (`TauCeti.HomologicalOrientation.degree`) of `AlgebraicTopology.linkingConeMap` reduced modulo `2`, and establishes its invariance, symmetry, disk-bounding and convex-separation vanishing, transversal intersection parity, and concrete positive (`lk₂ = 1`) and negative (`lk₂ = 0`) Euclidean sphere witnesses.

**Main declarations**

- `AlgebraicTopology.zmod2LinkingNumber`, `AlgebraicTopology.zmod2LinkingNumber_def`, `AlgebraicTopology.zmod2LinkingNumber_of_add_ne`, `AlgebraicTopology.zmod2LinkingNumber_of_not_disjoint`: mod-`2` linking number of disjoint Euclidean spheres and out-of-domain vanishing.
- `AlgebraicTopology.zmod2LinkingNumber_eq_degree_linkingConeMap`, `AlgebraicTopology.zmod2LinkingNumber_comm`, `AlgebraicTopology.zmod2LinkingNumber_eq_of_linkHomotopy`, `AlgebraicTopology.zmod2LinkingNumber_eq_of_homotopy`, `AlgebraicTopology.zmod2LinkingNumber_eq_zero_of_disk_disjoint`, `AlgebraicTopology.zmod2LinkingNumber_eq_zero_of_disjoint_convexHull`: independence of orientation, parameterization, and interior disk extension, symmetry, Milnor link-homotopy and ambient-isotopy invariance, and disk-bounding / convex-separation vanishing.
- `AlgebraicTopology.zmod2LinkingNumber_eq_ncard_of_isLocalHomeomorph`, `AlgebraicTopology.zmod2LinkingNumber_eq_ncard_of_affine_transverse`: mod-`2` cardinality formula at local-homeomorphism and affine-transverse `(0, 0)`-fibers.
- `AlgebraicTopology.standardLinkedSphereA`, `AlgebraicTopology.standardLinkedSphereB`, `AlgebraicTopology.zmod2LinkingNumber_standardLinkedSphere`, `AlgebraicTopology.unlinkedSphereB`, `AlgebraicTopology.zmod2LinkingNumber_unlinkedSphere`: canonical linked (`lk₂ = 1`) and separated (`lk₂ = 0`) sphere pairs in `ℝ^{p+q+1}` for all `p, q : ℕ`.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; Hatcher 2002, *Algebraic topology*


### Antipodal Zero-Pair Parity for Continuous Odd Maps on Spheres

`PaperLib.AlgebraicTopology.SphereLinking.OddZeroParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/OddZeroParity.lean) · 13 public theorems · 6 definitions · 1,446 lines

This module establishes the antipodal zero-pair parity theorems for continuous odd maps `G : Σ → ℝ^m` defined on a topological space `Σ` equipped with an involution `ι` equivariantly homeomorphic to `SphereModel m` (`Θ (ι z) = -Θ z`), whose zero set splits into antipodal pairs `Z₀ ⊔ ι '' Z₀`:

1. **Radial-cone degree bridge**: for every continuous `g : C(SphereModel m, SphereModel m)`, the homogeneous radial cone `radialCone (Subtype.val ∘ g) : ℝ^{m+1} → ℝ^{m+1}` is proper and its homological mapping degree equals `g.sphereDegree`.
2. **Local-homeomorphism zero-pair parity**: if `G` is a local homeomorphism at every point of `Z₀`, then `(Z₀.card : ZMod 2) = 1` and `Odd Z₀.card`.
3. **Local-linear-homotopy zero-pair parity**: if around every `z₀ ∈ Z₀`, `G` in a local chart is zero-free-punctured homotopic on a ball to an invertible linear map `M : ℝ^m ≃L[ℝ] ℝ^m`, then `(Z₀.card : ZMod 2) = 1` and `Odd Z₀.card`.
4. **Non-vacuity and sharpness benchmarks**: an explicit `m = 1` linear coordinate projection witnessing joint satisfiability (`Z₀.card = 1`), and an even circle map `x₀² - 1 / 2` with `2` antipodal zero pairs (`Even 2`) showing oddness of `G` is essential.

**Main declarations**

- `AlgebraicTopology.norm_radialCone_sphereModel`, `AlgebraicTopology.isProperMap_radialCone_sphereModel`, `AlgebraicTopology.degree_radialCone_sphereModel`: norm preservation, properness, and homological degree equality `o.degree o hE (radialCone g) = g.sphereDegree`.
- `AlgebraicTopology.card_antipodalZeroPairs_zmod2_eq_one_of_isLocalHomeomorph`, `AlgebraicTopology.odd_card_antipodalZeroPairs_of_isLocalHomeomorph`: antipodal zero-pair parity under the local-homeomorphism hypothesis.
- `AlgebraicTopology.card_antipodalZeroPairs_zmod2_eq_one_of_localLinearHomotopy`, `AlgebraicTopology.odd_card_antipodalZeroPairs_of_localLinearHomotopy`: antipodal zero-pair parity under local homotopies to invertible linear maps.
- `AlgebraicTopology.circleCoordZeroMap`, `AlgebraicTopology.circleCoordZeroMap_def`, `AlgebraicTopology.circleCoordZeroMap_apply`, `AlgebraicTopology.circleCoordZero_witness`: non-vacuity witness on `S¹`.
- `AlgebraicTopology.circleEvenZeroMap`, `AlgebraicTopology.circleEvenZeroMap_def`, `AlgebraicTopology.circleEvenZeroMap_apply`, `AlgebraicTopology.circleEvenZero_counterexample`: sharpness counterexample on `S¹`.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Outerelo & Ruiz 2009](https://doi.org/10.1090/gsm/108), *Mapping Degree Theory*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Radial Cones, Sphere Subspaces, and Proper Linking Cone Maps

`PaperLib.AlgebraicTopology.SphereLinking.RadialCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/RadialCone.lean) · 34 public theorems · 7 definitions · 840 lines

This module develops the topological sphere-subspace predicates, homogeneous radial-cone and closed disk extensions, the bundled radial-cone difference map `AlgebraicTopology.linkingConeMap`, uniform homotopy properness, and local affine transversality in Euclidean spaces. These constructions form the analytical and proper-map foundation for the mod-`2` Euclidean linking number `AlgebraicTopology.zmod2LinkingNumber` in `PaperLib.AlgebraicTopology.SphereLinking.LinkingNumber`.

**Main declarations**

- `AlgebraicTopology.SphereModel`, `AlgebraicTopology.IsSphereSubspace`, `AlgebraicTopology.isSphereSubspace_iff`, `AlgebraicTopology.IsSphereSubspace.isCompact`, `AlgebraicTopology.IsSphereSubspace.nonempty`, `Topology.IsEmbedding.isSphereSubspace_image`: standard Euclidean `d`-sphere model `S^d ⊆ ℝ^{d+1}` and topological `d`-sphere subspaces.
- `AlgebraicTopology.radialCone`, `AlgebraicTopology.continuous_radialCone`, `AlgebraicTopology.radialCone_apply_sphere`, `AlgebraicTopology.radialCone_smul_nonneg`, `AlgebraicTopology.radialHomeomorph`, `AlgebraicTopology.radialDiskExtension`: continuous `1`-homogeneous radial-cone extensions, sphere homeomorphism extensions, and closed disk radial extensions.
- `AlgebraicTopology.linkingConeMap`, `AlgebraicTopology.isProperMap_linkingConeMap`, `AlgebraicTopology.linkingConeMap_preimage_zero`, `AlgebraicTopology.linkingConeMapZeroFiberEquiv`: proper radial-cone difference map and characterization of its `(0, 0)`-fiber as interior disk-sphere intersections.
- `AlgebraicTopology.exists_isOpen_isLocalHomeomorphOn_linkingConeMap_of_affine`, `AlgebraicTopology.isLocalHomeomorphOn_linkingConeMap_of_affine`: local affine transversality criterion ensuring `linkingConeMap` is a local homeomorphism at transverse disk-sphere intersections.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Outerelo & Ruiz 2009](https://doi.org/10.1090/gsm/108), *Mapping Degree Theory*


### Deleted-Product Sphere and Odd Double-Point Map for `Δ^{2n + 2}`

`PaperLib.AlgebraicTopology.SphereLinking.SimplexDeletedSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/SimplexDeletedSphere.lean) · 24 public theorems · 15 definitions · 584 lines

This module develops the zero-sum `ℓ¹`-unit sphere `Σ_{2n + 1}` inside `ℝ^{2n + 3}`, its odd radial homeomorphism with `SphereModel (2 * n + 1)`, the canonical positive/negative barycentric decomposition `(posBary, negBary)` onto `|Δ^{2n + 2}|`, the continuous skeleton-excess functional `skelExcess`, Tietze extension from the `n`-skeleton `σ_{2n + 2}^n` to `|Δ^{2n + 2}|`, and the associated odd test map `oddDoublePointMap`.

**Main declarations**

- `AlgebraicTopology.zeroSumHyperplane`, `AlgebraicTopology.l1ZeroSphere`, `AlgebraicTopology.l1ZeroSphereInv`, `AlgebraicTopology.l1ZeroSphereHomeomorphSphere`, `AlgebraicTopology.l1ZeroSphereHomeomorphSphere_odd`: the zero-sum hyperplane, its `ℓ¹`-unit sphere with antipodal involution, and its odd homeomorphism to `SphereModel (2 * n + 1)`.
- `AlgebraicTopology.posBary`, `AlgebraicTopology.negBary`, `AlgebraicTopology.disjoint_support_posBary_negBary`, `AlgebraicTopology.l1ZeroSphere_of_disjoint_bary`: continuous barycentric decomposition on the `(2n + 2)`-simplex and its bijection with disjoint-support pairs.
- `AlgebraicTopology.skelExcess`, `AlgebraicTopology.skelExcess_eq_zero_iff`, `AlgebraicTopology.exists_tietze_extension_simplexSkeleton`: skeleton-excess functional and Tietze extension for the `n`-skeleton of `Δ^{2n + 2}`.
- `AlgebraicTopology.splitProdEquiv`, `AlgebraicTopology.splitTripleEquiv`, `AlgebraicTopology.oddDoublePointMap`, `AlgebraicTopology.oddDoublePointMap_eq_zero_iff`: Euclidean coordinate splittings and the continuous odd test map whose zeros characterize double points on the `n`-skeleton.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Volovikov 1996](https://doi.org/10.1007/bf02308813), *On the van Kampen-Flores theorem*


### Explicit Affine Single-Double-Point Model of the `n`-Skeleton of `Δ^{2n+2}`

`PaperLib.AlgebraicTopology.SphereLinking.SimplexDoublePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/SimplexDoublePoint.lean) · 24 public theorems · 4 definitions · 1,235 lines

This module constructs an explicit simplex-wise affine map from the geometric realization of the `n`-skeleton `((⊤ : AbstractSimplicialComplex (Fin (2 * n + 3))).skeleton n)` of the `(2 * n + 2)`-simplex into `EuclideanSpace ℝ (Fin (2 * n))` (`n ≥ 1`), having a unique transverse double point located in the open interiors of a prescribed pair of disjoint `n`-simplices.

**Main declarations**

- `AlgebraicTopology.simplexSingleDoublePointVertex`, `AlgebraicTopology.simplexSingleDoublePointVertex_def`, `AlgebraicTopology.simplexSingleDoublePointMap`, `AlgebraicTopology.simplexSingleDoublePointMap_def`, `AlgebraicTopology.continuous_simplexSingleDoublePointMap`, `AlgebraicTopology.simplexModelPosFace`, `AlgebraicTopology.simplexModelNegFace`: explicit vertex placement and continuous simplex-wise affine map on the `n`-skeleton of `Δ^{2n+2}` together with its two intersecting `n`-faces.
- `AlgebraicTopology.affineIndependent_simplexSingleDoublePointVertex_of_card_le`, `AlgebraicTopology.exists_unique_doublePoint_simplexSingleDoublePointMap`, `AlgebraicTopology.exists_affine_singleDoublePoint_simplexSkeleton`, `AlgebraicTopology.exists_affine_isEmbedding_of_lt_simplexSkeleton`, `AlgebraicTopology.exists_isEmbedding_of_lt_simplexSkeleton`: general-position affine independence of every subset of at most `2 * n + 1` vertices, uniqueness and transversality of the double-point pair, relabeling to any pair of disjoint `n`-simplices, and affine embeddability of every proper subcomplex into `ℝ^{2n}`.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [van Kampen 1933](https://doi.org/10.1007/bf02940628), *Komplexe in euklidischen Räumen*


### The Van Kampen--Flores Theorem for the `n`-Skeleton of the `(2n + 2)`-Simplex

`PaperLib.AlgebraicTopology.SphereLinking.SimplexVanKampen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/SimplexVanKampen.lean) · 3 public theorems · 4 definitions · 1,377 lines

This module proves the van Kampen--Flores non-embeddability theorem and its mod-`2` double-point parity refinement for the `n`-skeleton of the `(2 * n + 2)`-simplex `((⊤ : AbstractSimplicialComplex (Fin (2 * n + 3))).skeleton n)` (`n ≥ 1`):

1. **Mod-`2` van Kampen double-point parity**: for every generic PL immersion `φ : ((⊤ : AbstractSimplicialComplex (Fin (2 * n + 3))).skeleton n).Realization → EuclideanSpace ℝ (Fin (2 * n))` (`1 ≤ n`), the van Kampen double-point sum `vanKampenDoublePointSum n ((⊤ : AbstractSimplicialComplex (Fin (2 * n + 3))).skeleton n) φ` is odd (equivalently, equals `1` in `ZMod 2`).
2. **Topological non-embeddability**: for every `n ≥ 1`, there is no topological embedding `((⊤ : AbstractSimplicialComplex (Fin (2 * n + 3))).skeleton n).Realization → EuclideanSpace ℝ (Fin (2 * n))`.

**Main declarations**

- `AlgebraicTopology.vanKampenDoublePointSum_simplexSkeleton_zmod2`: for `1 ≤ n` and any generic PL immersion `φ` of the `n`-skeleton of `Δ^{2n + 2}` into `ℝ^{2n}`, `(vanKampenDoublePointSum n _ φ : ZMod 2) = 1`.
- `AlgebraicTopology.odd_vanKampenDoublePointSum_simplexSkeleton`: `Odd` refinement of `vanKampenDoublePointSum_simplexSkeleton_zmod2`.
- `AlgebraicTopology.not_exists_isEmbedding_simplexSkeleton`: for `1 ≤ n`, the `n`-skeleton of `Δ^{2n + 2}` admits no topological embedding into `EuclideanSpace ℝ (Fin (2 * n))`.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [van Kampen 1933](https://doi.org/10.1007/bf02940628), *Komplexe in euklidischen Räumen*; [Flores 1933](https://zbmath.org/?q=an%3A0007.36803), *Über die Existenz n-dimensionaler Komplexe, die nicht in den R_{2n} topologisch einbettbar sind*


### Finite Linear Subdivisions, General Position, and Generic PL Approximation

`PaperLib.AlgebraicTopology.SphereLinking.SimplicialApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SphereLinking/SimplicialApproximation.lean) · 18 public theorems · 8 definitions · 1,477 lines

This module develops finite linear simplicial subdivisions (`SimplicialSubdivision`), generic piecewise-linear immersions (`IsGenericPLImmersion`) into `EuclideanSpace ℝ (Fin (2 * n))`, Euclidean general-position vertex perturbations (`IsInGeneralPosition`, `exists_isInGeneralPosition_near`), and uniform generic PL approximation (`exists_isGenericPLImmersion_near`) via edgewise subdivision.

**Main declarations**

- `AlgebraicTopology.SimplicialSubdivision`, `AlgebraicTopology.SimplicialSubdivision.trivial`, `AlgebraicTopology.SimplicialSubdivision.edgewise`, `AlgebraicTopology.SimplicialSubdivision.affineMap`: finite linear subdivisions of an abstract simplicial complex and continuous simplex-wise affine maps on its geometric realization.
- `AlgebraicTopology.IsGenericPLImmersion`, `AlgebraicTopology.isGenericPLImmersion_def`, `AlgebraicTopology.isGenericPLImmersion_iff`, `AlgebraicTopology.IsGenericPLImmersion.continuous`, `AlgebraicTopology.isGenericPLImmersion_of_affine`: generic piecewise-linear immersions in complementary codimension `2 * n`.
- `AlgebraicTopology.IsInGeneralPosition`, `AlgebraicTopology.isInGeneralPosition_def`, `AlgebraicTopology.isInGeneralPosition_iff`, `AlgebraicTopology.exists_isInGeneralPosition_near`, `AlgebraicTopology.isGenericPLImmersion_affineMap_of_generalPosition`, `AlgebraicTopology.exists_isGenericPLImmersion_near`: general-position vertex perturbations avoiding `(2 * n + 1)`-dependencies and triple `n`-simplex intersections, and uniform generic PL approximation of continuous maps.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Zeeman 1964](https://doi.org/10.1017/s0305004100037415), *Relative simplicial approximation*


