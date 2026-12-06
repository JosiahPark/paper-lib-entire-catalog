# Sphere Packing

Area `PaperLib.Geometry.SpherePacking` of DeepMind's PaperLib: 33 modules, 1,117 public theorems, 178 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallEllipsoid` | 39 | Ball's Ellipsoids, Primitive Vectors, and Exact Sphere-Packing Integrals |
| `BlichfeldtCounting` | 19 | Blichfeldt Lattice Averaging and Covolume Density Bounds |
| `ClosePackingLattice` | 55 | Close-Packing Lattices and Discrete Octahedra |
| `ClosedBallKissing` | 10 | Solymosi--Wong Closed-Ball Kissing Bound and Unit-Sphere Kissing Reductions |
| `ComplexEquiangular` | 101 | Complex Equiangular Lines, Welch–Gerzon Bounds, Projective `2`-Designs, and Zauner's Conjecture |
| `ConstructiveFrames` | 57 | Mutually Unbiased Bases, Realification Dictionaries, and DeVore Sparse Polynomial Frames |
| `ContactNumber` | 82 | Sphere Packings, Contact Graphs, and Maximal Contact Numbers |
| `DelsarteBound` | 16 | Delsarte Trace-Free Symmetric Tensors and Linear Programming Bound |
| `DensestLattice` | 79 | Lattice Packing Density, Lattice Similarity, and the Euclidean Leech Lattice |
| `FlatTorusDrawing` | 25 | Flat Square Torus Area Bounds and Geodesic Graph Drawings |
| `FourDimOptimality` | 20 | Four-Dimensional Lattice Sphere-Packing Optimality and the $D_4$ Root Lattice |
| `GegenbauerDelsarte` | 33 | Delsarte's Linear Programming Bound and Kabatyanskii–Levenshtein Spherical Code Bounds |
| `GreedyPacking` | 50 | Greedy Sphere Packing Sequences and List Contact Counting |
| `HarborthBound` | 3 | Harborth's Edge Bound for Planar Penny Graphs |
| `HexagonalBall` | 9 | Hexagonal-Ball Penny Graphs and Exact Attainment of Harborth's Bound |
| `IntegralLatticeDensity` | 15 | Center Density of Euclidean Realizations of Integral Lattices |
| `InterstitialHole` | 53 | Interstitial Holes and Planar Arc Tangency in Sphere Packings |
| `KabatyanskiiLevenshtein` | 9 | Asymptotic Kabatyanskii–Levenshtein Kissing Number Bounds |
| `KissingLattice` | 5 | Exact Kissing Numbers in Dimensions 2 and 8 and Barnes--Wall Bound in Dimension 16 |
| `KissingNumber` | 31 | Euclidean Kissing Numbers, Spherical Codes, and Orthogonal Stabilizer Bounds |
| `LagrangeTwo` | 25 | Two-Dimensional Gauss Lattice Reduction and Planar Lattice Packing Density |
| `LatticeDensity` | 5 | Keith Ball's Lattice Sphere-Packing Density Lower Bound |
| `LeechOptimality` | 15 | Optimality and Uniqueness of the Leech Lattice Among $24$-Dimensional Lattices |
| `LowDimOptimality` | 40 | Low-Dimensional Lattice Sphere-Packing Optimality and Hermite Bounds ($n = 2, 3$) |
| `OdlyzkoSloaneSixteen` | 50 | Odlyzko--Sloane Dimension-16 Delsarte Kissing Bound |
| `PennyGraph` | 28 | Penny Graphs in Metric Spaces, Euclidean Plane, and Flat Torus |
| `PlanarHexCovering` | 73 | Covering Radius, Quotient Torus, and Subdivisions of the Planar Hexagonal Lattice |
| `RectangleDensity` | 9 | Equal-Disk Packing Density Bounds in Axis-Aligned Rectangles |
| `ThreePointZonal` | 77 | Bachoc--Vallentin Three-Point Positive-Semidefinite Zonal Bound |
| `ThueCylinder` | 11 | Ollerenshaw's Cylinder Critical Determinant |
| `TruncatedVoronoi` | 8 | Truncated Planar Voronoi Cells and Thue's Lattice Packing Bound |
| `VolumetricBounds` | 11 | Volumetric Bounds for Euclidean Sphere Packings |
| `WelchRankin` | 54 | Welch–Gerzon Frame Bounds, Rankin's Obtuse Code Bounds, and Antipodal Cap Packings |

### Ball's Ellipsoids, Primitive Vectors, and Exact Sphere-Packing Integrals

`PaperLib.Geometry.SpherePacking.BallEllipsoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/BallEllipsoid.lean) · 39 public theorems · 12 definitions · 1,039 lines

Primitive integer vectors, Keith Ball's Bang-lemma ellipsoids, Möbius inversion for Ball's directional half-sums, and exact evaluation of the unit-ball integral in dimension `n ≥ 2`.

**Main declarations**

- **Primitive integer vectors and Bang ellipsoids**: `EuclideanGeometry.IsPrimitiveIntVec`, `EuclideanGeometry.exists_primitive_smul_eq`, `EuclideanGeometry.intToEuclid`, `EuclideanGeometry.ballEllipsoid`, `EuclideanGeometry.ellipsoidTransform`, `EuclideanGeometry.ellipsoidTransform_norm_sq`, `EuclideanGeometry.det_ellipsoidTransform`, `EuclideanGeometry.volume_ballEllipsoid`, `EuclideanGeometry.nonzeroLatticeBall`, `EuclideanGeometry.primitiveLatticeBall`, `EuclideanGeometry.exists_admissible_primitive_ballEllipsoid`.
- **Möbius inversion and exact ball integral**: `EuclideanGeometry.ballHalfSumWeight`, `EuclideanGeometry.ballAllSum`, `EuclideanGeometry.ballPrimSum`, `EuclideanGeometry.ballAllSum_eq_sum_ballPrimSum`, `EuclideanGeometry.ballPrimSum_eq_sum_moebius_ballAllSum`, `EuclideanGeometry.ballIntegrand`, `EuclideanGeometry.setIntegral_ballIntegrand_unitBall`.
- **Nontriviality witnesses**: `EuclideanGeometry.isPrimitiveIntVec_stdBasis`, `EuclideanGeometry.not_isPrimitiveIntVec_two_smul`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Bang 1951](https://doi.org/10.1090/s0002-9939-1951-0046672-4), *A solution of the “plank problem.”*; [Rogers 1958](https://doi.org/10.1112/plms/s3-8.4.609), *The Packing of Equal Spheres*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Blichfeldt Lattice Averaging and Covolume Density Bounds

`PaperLib.Geometry.SpherePacking.BlichfeldtCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/BlichfeldtCounting.lean) · 19 public theorems · 2 definitions · 583 lines

Flags: 1 formalization caveat

General Blichfeldt averaging over an additive fundamental domain, specialization to Euclidean `ZSpan` lattices and homothetic basis dilations, planar hexagonal lattice point-counting bounds, and lattice sphere-packing covolume density bounds.

**Main declarations**

- **Blichfeldt averaging (`MeasureTheory`)**: `MeasureTheory.IsAddFundamentalDomain.lintegral_encard_inter_add`, `MeasureTheory.IsAddFundamentalDomain.exists_mem_finite_and_div_le_ncard`.
- **Euclidean `ZSpan` lattice counting (`EuclideanGeometry`)**: `EuclideanGeometry.volume_pos_zspan_fundamentalDomain`, `EuclideanGeometry.volume_lt_top_zspan_fundamentalDomain`, `EuclideanGeometry.isAddFundamentalDomain_zspan`, `EuclideanGeometry.exists_zspan_shift_ncard_ge`, `EuclideanGeometry.volume_real_zspan_fundamentalDomain_smul`, `EuclideanGeometry.exists_separated_points_in_of_zspan`.
- **Planar hexagonal lattice specialization**: `EuclideanGeometry.exists_scaledPlanarHexLattice_shift_ncard_ge`, `EuclideanGeometry.exists_separated_points_planar`.
- **Lattice sphere-packing density bounds and witnesses**: `EuclideanGeometry.volume_unitBall_le_volume_zspan_fundamentalDomain`, `EuclideanGeometry.latticePackingDensity`, `EuclideanGeometry.latticePackingDensity_def`, `EuclideanGeometry.unitBall_div_fundamentalDomain_le_latticePackingDensity`, `EuclideanGeometry.latticePackingDensity_le_one`, `EuclideanGeometry.latticePackingDensity_pos`, `EuclideanGeometry.isSpherePacking_span_int_range_planarHexBasis`, `EuclideanGeometry.pi_div_two_mul_sqrt_three_le_latticePackingDensity_two`, `EuclideanGeometry.exists_not_isSpherePacking_zspan_fin_two`, `EuclideanGeometry.volume_zspan_fundamentalDomain_basisFun_lt_unitBall`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel & Chandrasekharan 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Blichfeldt 1914](https://doi.org/10.1090/s0002-9947-1914-1500976-6), *A new principle in the geometry of numbers, with some applications*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Blichfeldt 1929](https://doi.org/10.1007/bf01454863), *The minimum value of quadratic forms, and the closest packing of spheres*


### Close-Packing Lattices and Discrete Octahedra

`PaperLib.Geometry.SpherePacking.ClosePackingLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/ClosePackingLattice.lean) · 55 public theorems · 16 definitions · 984 lines

Euclidean matrix lattices bridged to `Matrix.colLattice`, the planar hexagonal close-packing lattice $A_2$ with its $60^\circ$ rotational symmetry, the three-dimensional octahedral and face-centered cubic close-packing lattices with their explicit orthogonal equivalence, and Bezdek's discrete octahedron family realizing the cubic-order lower bound on three-dimensional unit-sphere contact numbers.

**Main declarations**

- **General Euclidean matrix lattices**: `euclideanLatticePoint`, `euclideanLatticePoint_injective`, `euclideanLatticeOfMatrix`, `mem_euclideanLatticeOfMatrix_iff_mem_colLattice`, `zero_mem_euclideanLatticeOfMatrix`, `add_mem_euclideanLatticeOfMatrix`, `neg_mem_euclideanLatticeOfMatrix`, `sub_mem_euclideanLatticeOfMatrix`.
- **Planar hexagonal close-packing lattice**: `planarHexMatrix`, `det_planarHexMatrix_ne_zero`, `planarHexLattice`, `isSpherePacking_planarHexLattice`, `ncard_contactNeighbors_planarHexLattice`, `planarRot60`, `image_planarRot60_planarHexLattice`.
- **Octahedral and FCC close-packing lattices**: `octahedralPackingMatrix`, `det_octahedralPackingMatrix_ne_zero`, `octahedralPackingLattice`, `euclideanLatticePoint_octahedralPackingMatrix_mem`, `isSpherePacking_octahedralPackingLattice`, `ncard_contactNeighbors_octahedralPackingLattice`, `subsetMaxContactNumber_octahedralPackingLattice_le_six_mul`, `fccHexMatrix`, `det_fccHexMatrix_ne_zero`, `fccHexLattice`, `isSpherePacking_fccHexLattice`, `fccToOctahedralEquiv`, `image_fccToOctahedralEquiv_fccHexLattice`, `image_fccToOctahedralEquiv_symm_octahedral`, `subsetMaxContactNumber_fccHexLattice_eq_octahedral`.
- **Discrete octahedra**: `discreteOctahedronCoords`, `discreteOctahedron`, `subset_octahedralPackingLattice_discreteOctahedron`, `three_mul_card_discreteOctahedron`, `card_discreteOctahedron`, `ncard_contacts_discreteOctahedron`, `contactNumber_discreteOctahedron`, `discreteOctahedron_contact_le_subsetMax_octahedral`, `discreteOctahedron_contact_le_subsetMax_fccHex`, `discreteOctahedron_contact_le_euclideanMaxContactNumber`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Fejes Tóth 1942](https://doi.org/10.1007/bf01180035), *Über die dichteste Kugellagerung*


### Solymosi--Wong Closed-Ball Kissing Bound and Unit-Sphere Kissing Reductions

`PaperLib.Geometry.SpherePacking.ClosedBallKissing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/ClosedBallKissing.lean) · 10 public theorems · 0 definitions · 239 lines

Develops `Fintype`/`Finset` unit-sphere upper and lower bound interfaces for `EuclideanGeometry.kissingNumber` (`le_kissingNumber_of_unitSphere`, `kissingNumber_le_of_unitSphere`), finiteness of kissing configurations (`IsKissingConfiguration.finite`), and the Solymosi--Wong closed-ball kissing lemma (`card_closedBalls_le_kissingNumber_of_ne`, `card_closedBalls_le_kissingNumber_add_one`, `card_closedBalls_le_kissingNumber_add_one_of_pairwise_ne`) together with sharpness witnesses.

**Main declarations**

- **Unit-sphere reductions and finiteness**: `IsKissingConfiguration.finite`, `mem_unitSphere_dist_ge_one_iff_inner_le_half`, `le_kissingNumber_of_unitSphere`, `kissingNumber_le_of_unitSphere`.
- **Solymosi--Wong closed-ball kissing lemma**: `card_closedBalls_le_kissingNumber_of_ne`, `card_closedBalls_le_kissingNumber_add_one`, `card_closedBalls_le_kissingNumber_add_one_of_pairwise_ne`, `exists_closedBalls_eq_kissingNumber_add_one`, `exists_closedBalls_gt_kissingNumber_add_one_of_not_injective`, `exists_closedBalls_gt_kissingNumber_add_one_of_ball_mem`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Bezdek 2013](https://doi.org/10.1007/978-1-4614-8118-8), *Lectures on Sphere Arrangements – the Discrete Geometric Side*; [Solymosi & Wong 2018](https://doi.org/10.1007/s10474-018-0831-x), *An application of kissing number in sum-product estimates*; [Bezdek & Reid 2013](https://doi.org/10.1007/s00022-013-0156-4), *Contact graphs of unit sphere packings revisited*


### Complex Equiangular Lines, Welch–Gerzon Bounds, Projective `2`-Designs, and Zauner's Conjecture

`PaperLib.Geometry.SpherePacking.ComplexEquiangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/ComplexEquiangular.lean) · 101 public theorems · 19 definitions · 1,354 lines

Flags: states conjecture(s)

Scale-invariant Fubini–Study cosine, chordal distance, and geodesic distance on complex projective spaces `ℙ ℂ E`; complex equiangular line families (`Projectivization.IsEquiangularWith`, `Projectivization.IsEquiangular`) and unit-vector configurations (`Projectivization.IsComplexEquiangularConfiguration`); the first and second Welch bounds; Gerzon's `N ≤ n^2` bound, the forced overlap `α = 1 / √(n + 1)` at `N = n^2`, and `N = n^2 + 1` nonexistence; complex projective `1`- and `2`-designs and the characterization of `n^2`-element equiangular families as equidistant projective `2`-designs; and Zauner's conjecture (`Projectivization.ZaunerConjectureFor`, `Projectivization.ZaunerConjecture`) with unconditional realizations in dimensions `n = 1, 2, 3` (including the `9`-line Hesse SIC in `ℙ ℂ (ℂ^3)`).

**Main declarations**

- **Fubini–Study geometry (`Projectivization`)**:
- `Projectivization.fubiniStudyCos`, `Projectivization.fubiniStudyChordalDist`, `Projectivization.fubiniStudyDist`, `Projectivization.unitRep`: scale-invariant overlap cosine, chordal distance, geodesic distance, and canonical unit-norm lift on `ℙ ℂ E`.
- **Equiangular complex line families & Welch–Gerzon bounds (`Projectivization`)**:
- `Projectivization.IsEquiangularWith`, `Projectivization.IsEquiangular`, `Projectivization.isEquiangular_iff_exists_fubiniStudyChordalDist_eq`, `Projectivization.isEquiangular_iff_exists_fubiniStudyDist_eq`, `Projectivization.IsComplexEquiangularConfiguration`.
- `Projectivization.welch_first_bound`, `Projectivization.welch_second_bound`, `Projectivization.welch_first_bound_finset`, `Projectivization.welch_second_bound_finset`: first and second Welch bounds for unit-vector tuples and finite projective subsets.
- `Projectivization.IsComplexEquiangularConfiguration.card_le_sq_of_lt_one`, `Projectivization.IsComplexEquiangularConfiguration.eq_one_div_add_one_of_lt_one`, `Projectivization.IsEquiangular.card_le_sq`, `Projectivization.IsEquiangularWith.eq_one_div_sqrt_add_one`, `Projectivization.not_exists_isEquiangular_of_sq_lt`, `Projectivization.not_exists_isEquiangular_card_sq_add_one`: Gerzon's `N ≤ n^2` upper bound, forced common cosine `1 / √(n + 1)` at `N = n^2`, and `n^2 + 1` sharpness counterexample.
- **Complex projective `1`- and `2`-designs (`Projectivization`)**:
- `Projectivization.IsProjectiveOneDesign`, `Projectivization.IsProjectiveTwoDesign`, `Projectivization.IsComplexProjectiveOneDesign`, `Projectivization.IsComplexProjectiveTwoDesign`, `Projectivization.isEquiangular_and_isProjectiveTwoDesign_iff_card_eq_sq`, `Projectivization.IsComplexEquiangularConfiguration.isComplexProjectiveTwoDesign_iff`.
- **Zauner's conjecture & low-dimensional SIC realizations (`Projectivization`)**:
- `Projectivization.ZaunerConjectureFor`, `Projectivization.zaunerConjectureFor_def`, `Projectivization.zaunerConjectureFor_iff`, `Projectivization.ZaunerConjecture`, `Projectivization.zaunerConjecture_def`, `Projectivization.zaunerConjecture_iff`, `Projectivization.zaunerConjectureFor_iff_exists_unitVectors`, `Projectivization.zaunerConjectureFor_iff_exists_isProjectiveTwoDesign`, `Projectivization.zaunerConjecture_iff_forall_exists_isProjectiveTwoDesign`.
- `Projectivization.zaunerConfigOne`, `Projectivization.zaunerConfigTwo`, `Projectivization.hesseSicVec`, `Projectivization.zaunerConfigThree`, `Projectivization.hesseSicSet`, `Projectivization.zaunerConjectureFor_zero`, `Projectivization.zaunerConjectureFor_one`, `Projectivization.zaunerConjectureFor_two`, `Projectivization.zaunerConjectureFor_three`, `Projectivization.not_isProjectiveTwoDesign_singleton_of_two_le`.

**Literature-linked results**

- *conjecture, exact match* — Dimension-indexed Zauner conjecture predicate asserting the existence of an equiangular family of n² complex lines in ℙℂⁿ (open for general large n; unconditionally settled for small n elsewhere in this module). (1 declaration; Renes, Blume-Kohout, Scott & Caves 2004; Scott & Grassl 2010; Appleby, Flammia, McConnell & Yard 2020)
- *conjecture, exact match* — Open Zauner conjecture asserting that for every dimension n ≥ 1 there exists an equiangular family of n² complex lines in ℙℂⁿ (a symmetric informationally complete POVM). (1 declaration; Renes, Blume-Kohout, Scott & Caves 2004; Scott & Grassl 2010; Appleby, Flammia, McConnell & Yard 2020)

**Sources**: [Casazza & Kutyniok 2013](https://doi.org/10.1007/978-0-8176-8373-3), *Finite Frames*; [Christensen 2008](https://doi.org/10.1007/978-0-8176-4678-3), *Frames and Bases*; [Renes, Blume-Kohout, Scott & Caves 2004](https://doi.org/10.1063/1.1737053), *Symmetric informationally complete quantum measurements*; [Scott & Grassl 2010](https://doi.org/10.1063/1.3374022), *Symmetric informationally complete positive-operator-valued measures: A new computer study*; [Appleby, Flammia, McConnell & Yard 2020](https://doi.org/10.4064/aa180508-21-6), *Generating ray class fields of real quadratic fields via complex equiangular lines*; [Roy & Scott 2007](https://doi.org/10.1063/1.2748617), *Weighted complex projective 2-designs from bases: Optimal state determination by orthogonal measurements*; [Sustik, Tropp, Dhillon & Heath 2007](https://doi.org/10.1016/j.laa.2007.05.043), *On the existence of equiangular tight frames*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals*


### Mutually Unbiased Bases, Realification Dictionaries, and DeVore Sparse Polynomial Frames

`PaperLib.Geometry.SpherePacking.ConstructiveFrames` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/ConstructiveFrames.lean) · 57 public theorems · 9 definitions · 1,298 lines

Mutually unbiased bases (`InnerProductGeometry.IsMutuallyUnbiased`) on complex inner product spaces and their flattened unit-vector dictionaries (`InnerProductGeometry.mubFlatten`); unconditional construction of complete families of `s + 1` mutually unbiased bases in `ℂˢ` for every prime power `s` (`InnerProductGeometry.exists_complete_mub_of_isPrimePow`) via quadratic trace characters in odd characteristic and `ZMod 4`-lifted quadratic trace forms in characteristic `2` (Wootters & Fields, 1989; Bandyopadhyay, Boykin, Roychowdhury & Vatan, 2002); the real-linear Euclidean realification isometry `ℂˢ ≃ₗᵢ[ℝ] ℝ^{2s}` (`InnerProductGeometry.complexToRealEuclidean`) and induced real `s(s + 1)`-vector low-coherence dictionaries (`InnerProductGeometry.exists_mub_real_dictionary_of_isPrimePow`); and DeVore's deterministic nonnegative `s`-sparse polynomial dictionaries of size `s^{r + 1}` in `ℝ^{s²}` with coherence at most `r / s` (`InnerProductGeometry.devoreDictionary`, `InnerProductGeometry.exists_devore_dictionary_of_isPrimePow`; DeVore, 2007).

**Main declarations**

- **Mutually unbiased bases (`InnerProductGeometry`)**:
- `InnerProductGeometry.IsMutuallyUnbiased`, `InnerProductGeometry.isMutuallyUnbiased_def`, `InnerProductGeometry.isMutuallyUnbiased_iff`, `InnerProductGeometry.mubFlatten`: orthonormal basis families with uniform inter-basis overlap `1 / √s` and their flattened `m * s`-vector unit frames.
- **Complete prime-power MUBs (`InnerProductGeometry`)**:
- `InnerProductGeometry.exists_complete_mub_of_isPrimePow`: existence of `s + 1` mutually unbiased bases in `EuclideanSpace ℂ (Fin s)` for every prime power `s`.
- **Realification & real MUB dictionaries (`InnerProductGeometry`)**:
- `InnerProductGeometry.complexToRealEuclidean`, `InnerProductGeometry.mubRealDictionary`, `InnerProductGeometry.exists_mub_real_dictionary_of_isPrimePow`: realification linear isometry equivalence `ℂˢ ≃ₗᵢ[ℝ] ℝ^{2s}` and `s(s + 1)`-element unit dictionaries in `ℝ^{2s}` with pairwise coherence `≤ 1 / √s = √(2 / (2s))`.
- **DeVore sparse polynomial dictionaries (`InnerProductGeometry`)**:
- `InnerProductGeometry.devorePoly`, `InnerProductGeometry.devoreFieldDictionary`, `InnerProductGeometry.devoreDictionary`, `InnerProductGeometry.exists_devore_dictionary_of_isPrimePow`: deterministic `s`-sparse `{0, 1 / √s}`-valued unit dictionaries of cardinality `s^{r + 1}` in `ℝ^{s²}` with pairwise inner products in `[0, r / s]`.

**Sources**: [Casazza & Kutyniok 2013](https://doi.org/10.1007/978-0-8176-8373-3), *Finite Frames*; [Christensen 2008](https://doi.org/10.1007/978-0-8176-4678-3), *Frames and Bases*; [Bandyopadhyay, Boykin, Roychowdhury & Vatan 2002](https://doi.org/10.1007/s00453-002-0980-7), *A New Proof for the Existence of Mutually Unbiased Bases*; [DeVore 2007](https://doi.org/10.1016/j.jco.2007.04.002), *Deterministic constructions of compressed sensing matrices*; [Donoho & Elad 2003](https://doi.org/10.1073/pnas.0437847100), *Optimally sparse representation in general (nonorthogonal) dictionaries via ℓ1 minimization*


### Sphere Packings, Contact Graphs, and Maximal Contact Numbers

`PaperLib.Geometry.SpherePacking.ContactNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/ContactNumber.lean) · 82 public theorems · 12 definitions · 1,017 lines

Flags: 1 formalization caveat

Metric, combinatorial, and Euclidean theory of equal-radius sphere packings, kissing configurations, contact graphs, tangential contact points, and maximal contact numbers.

**Main declarations**

- `IsSpherePacking`, `IsKissingConfiguration`, `sphereContactGraph`, `sphereContactGraph_half_le_unitDistGraph`, `contactNeighbors`, `contactDegree`, `contactPairs`, `contactNumber`, `two_mul_contactNumber_eq_sum_contactDegree`, `contactNumber_le_of_forall_contactDegree_le`
- `contactPointSet`, `inter_closedBall_eq_singleton_of_dist_eq_two_mul`, `IsSpherePacking.inter_closedBall_subsingleton`, `IsSpherePacking.contactPairsEquivContactPointSet`, `IsSpherePacking.ncard_contactPointSet_eq_contactNumber`
- `subsetMaxContactNumber`, `euclideanMaxContactNumber`, `subsetMaxContactNumber_univ_eq_euclideanMaxContactNumber`, `euclideanMaxContactNumber_le_euclideanMaxUnitDistances`, `euclideanMaxContactNumber_eq_choose_two`, `euclideanMaxContactNumber_add_two_le`, `euclideanMaxContactNumber_five_three`, `euclideanMaxContactNumber_six_three`

**Sources**: [Bezdek 2013](https://doi.org/10.1007/978-1-4614-8118-8), *Lectures on Sphere Arrangements – the Discrete Geometric Side*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Bezdek & Reid 2013](https://doi.org/10.1007/s00022-013-0156-4), *Contact graphs of unit sphere packings revisited*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*


### Delsarte Trace-Free Symmetric Tensors and Linear Programming Bound

`PaperLib.Geometry.SpherePacking.DelsarteBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/DelsarteBound.lean) · 16 public theorems · 7 definitions · 1,300 lines

Develops Delsarte's trace-free symmetric `k`-tensor projection on `EuclideanSpace ℝ (Fin d)`, partial matchings `partialMatchings` and their double-counting cardinality formula `mul_card_partialMatchings`, trace-freeness (`sum_traceFreeTensor_update_eq_zero`), the orthogonal Gegenbauer polynomial inner-product identity (`sum_traceFreeTensor_mul_traceFreeTensor`), the Delsarte--Schoenberg positive semidefiniteness theorem (`sum_traceFreePoly_nonneg`, `sum_normalizedTraceFreePoly_nonneg`), and the general Delsarte linear programming upper bound for spherical codes with inner products at most `1 / 2` (`card_le_of_delsarte_poly`).

**Main declarations**

- **Partial matchings and tensor coefficients**: `partialMatchings`, `partialMatchings_def`, `mem_partialMatchings_iff`, `partialMatchings_zero`, `mul_card_partialMatchings`, `traceFreeCoeff`, `traceFreeCoeff_def`, `traceFreeCoeff_zero`.
- **Trace-free symmetric tensors and Gegenbauer polynomials**: `traceFreeTensor`, `traceFreeTensor_def`, `traceFreeTensor_comp_perm`, `traceFreePoly`, `traceFreePoly_def`, `normalizedTraceFreePoly`, `normalizedTraceFreePoly_def`.
- **Trace-freeness, PSD theorem, and LP upper bound**: `sum_traceFreeTensor_update_eq_zero`, `sum_traceFreeTensor_mul_traceFreeTensor`, `sum_traceFreePoly_nonneg`, `traceFreePoly_eval_one_pos`, `sum_normalizedTraceFreePoly_nonneg`, `card_le_of_delsarte_poly`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Odlyzko & Sloane 1979](https://doi.org/10.1016/0097-3165(79)90074-8), *New bounds on the number of unit spheres that can touch a unit sphere in n dimensions*


### Lattice Packing Density, Lattice Similarity, and the Euclidean Leech Lattice

`PaperLib.Geometry.SpherePacking.DensestLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/DensestLattice.lean) · 79 public theorems · 9 definitions · 913 lines

Flags: 2 formalization caveats

This module develops standard Lean axioms for optimal Euclidean lattice sphere packings and canonically realizes the $24$-dimensional Leech lattice in `EuclideanSpace ℝ (Fin 24)`: minimal nonzero lattice norm `ZLattice.minNorm` and attained vector `ZLattice.minVector`, lattice packing densities `ZLattice.packingDensity` and `ZLattice.canonicalPackingDensity`, lattice similarity `ZLattice.AreSimilar` and similarity invariance of canonical packing density, densest/unique-densest predicates `ZLattice.IsDensestLattice` and `ZLattice.IsUniqueDensestLattice` with $1$-dimensional uniqueness of $\mathbb{Z}$, and the canonical realization `TauCeti.euclideanLeechLattice` (even, unimodular, covolume $1$, minimal norm $2$, canonical density $\pi^{12} / 12!$, kissing number $196560$).

**Main declarations**

- `ZLattice.minNorm`, `ZLattice.minVector`, `ZLattice.norm_minVector`, `ZLattice.minNorm_pos`, `ZLattice.minNorm_span_orthonormalBasis`, `ZLattice.isSpherePacking_iff_le_minNorm_div_two`, `ZLattice.contactNeighbors_minNorm_div_two_zero`, `ZLattice.contactDegree_minNorm_div_two_zero`.
- `ZLattice.packingDensity`, `ZLattice.packingDensity_le_one`, `ZLattice.canonicalPackingDensity`, `ZLattice.packingDensity_le_canonicalPackingDensity`, `ZLattice.canonicalPackingDensity_eq_mul_volume_unitBall`.
- `ZLattice.AreSimilar`, `ZLattice.AreSimilar.canonicalPackingDensity_eq`, `ZLattice.IsDensestLattice`, `ZLattice.IsUniqueDensestLattice`, `ZLattice.isUniqueDensestLattice_span_basisFun_one`.
- `TauCeti.euclideanLeechEmbedding`, `TauCeti.euclideanLeechLattice`, `TauCeti.isEven_euclideanLeechLattice`, `TauCeti.covolume_euclideanLeechLattice`, `TauCeti.isUnimodular_euclideanLeechLattice`, `TauCeti.minNorm_euclideanLeechLattice`, `TauCeti.isSpherePacking_euclideanLeechLattice`, `TauCeti.canonicalPackingDensity_euclideanLeechLattice`, `TauCeti.contactDegree_euclideanLeechLattice_zero`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Cohn & Kumar 2009](https://doi.org/10.4007/annals.2009.170.1003), *Optimality and uniqueness of the Leech lattice among lattices*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Flat Square Torus Area Bounds and Geodesic Graph Drawings

`PaperLib.Geometry.SpherePacking.FlatTorusDrawing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/FlatTorusDrawing.lean) · 25 public theorems · 5 definitions · 639 lines

Pushforward Lebesgue area measure on the two-dimensional flat square torus `Dynamics.EuclideanTorus 2` (`ℝ² / ℤ²`), exact open-ball area for radius `τ ≤ 1 / 4`, the packing-area inequality `(S.ncard : ℝ) * Real.pi * (min r (1 / 4)) ^ 2 ≤ 1`, and crossing-free straight-line geodesic graph drawings on `Dynamics.EuclideanTorus 2`.

**Main declarations**

- **Flat square torus measure & packing bounds**: `EuclideanGeometry.euclideanTorusFundamentalDomain`, `EuclideanGeometry.euclideanTorusMeasure`, `EuclideanGeometry.euclideanTorusMeasure_univ`, `EuclideanGeometry.euclideanTorusMeasure_image_eq_volume`, `EuclideanGeometry.euclideanTorusMeasure_ball`, `EuclideanGeometry.IsSpherePacking.ncard_mul_pi_le_one_euclideanTorus`, `EuclideanGeometry.IsSpherePacking.lt_quarter_of_six_le_ncard_euclideanTorus`, `EuclideanGeometry.IsSpherePacking.diameter_sq_le_two_div_three_pi_of_six_le`.
- **Geodesic graph drawings on `EuclideanTorus 2`**: `EuclideanGeometry.torusSegmentPath`, `EuclideanGeometry.IsTorusGeodesicDrawing`, `EuclideanGeometry.IsToroidalGeodesicEmbeddable`, `EuclideanGeometry.IsTorusGeodesicDrawing.mono`, `EuclideanGeometry.IsTorusGeodesicDrawing.comap_copy`, `EuclideanGeometry.IsTorusGeodesicDrawing.isGeodesic_of_lifts`, `EuclideanGeometry.exists_nontrivial_isToroidalGeodesicEmbeddable`, `EuclideanGeometry.exists_not_isTorusGeodesicDrawing`.

**Sources**: [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Musin & Nikitenko 2016](https://doi.org/10.1007/s00454-015-9742-6), *Optimal Packings of Congruent Circles on a Square Flat Torus*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Four-Dimensional Lattice Sphere-Packing Optimality and the $D_4$ Root Lattice

`PaperLib.Geometry.SpherePacking.FourDimOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/FourDimOptimality.lean) · 20 public theorems · 7 definitions · 1,495 lines

This module constructs the four-dimensional checkerboard root lattice $D_4 \le \mathbb{R}^4$, computes its covolume ($2$), minimal nonzero norm ($\sqrt{2}$), and canonical sphere-packing density ($\pi^2 / 16$), proves the sharp Hermite inequalities in dimensions $2$ (Gauss), $3$ (Seeber), and $4$ (Korkine--Zolotareff) via Mordell's hyperplane-section inequality, and deduces the optimality of $D_4$ among all four-dimensional lattices.

**Main declarations**

- **Checkerboard lattice $D_4$** (`\label{def:sp-d4-lattice}`, `\label{prop:sp-d4-invariants}`): `PaperLib.ZLattice.d4Lattice`, `PaperLib.ZLattice.mem_d4Lattice_iff`, `PaperLib.ZLattice.instDiscreteTopologyD4Lattice`, `PaperLib.ZLattice.instIsZLatticeD4Lattice`, `PaperLib.ZLattice.isEven_d4Lattice`, `PaperLib.ZLattice.isIntegral_d4Lattice`, `PaperLib.ZLattice.covolume_d4Lattice`, `PaperLib.ZLattice.minNorm_d4Lattice`, `PaperLib.ZLattice.isSpherePacking_d4Lattice`, `PaperLib.ZLattice.canonicalPackingDensity_d4Lattice`.
- **Hermite, Seeber, Mordell, and Korkine--Zolotareff bounds** (`\label{thm:sp-hermite-two}`, `\label{thm:sp-hermite-three}`, `\label{thm:sp-mordell-inequality}`, `\label{thm:sp-hermite-four}`): `PaperLib.ZLattice.hermite_bound_two`, `PaperLib.ZLattice.hermite_bound_three`, `PaperLib.ZLattice.mordell_inequality`, `PaperLib.ZLattice.hermite_bound_four`, `PaperLib.ZLattice.minNorm_le_sqrt_two_of_covolume_eq_one`.
- **Four-dimensional optimality** (`\label{thm:sp-d4-optimality}`, `\label{prop:sp-d4-comparison-witnesses}`): `PaperLib.ZLattice.canonicalPackingDensity_le_pi_sq_div_sixteen`, `PaperLib.ZLattice.packingDensity_le_pi_sq_div_sixteen`, `PaperLib.ZLattice.isDensestLattice_d4Lattice`, `PaperLib.ZLattice.canonicalPackingDensity_span_basisFun_four`, `PaperLib.ZLattice.canonicalPackingDensity_span_basisFun_four_lt_d4`, `PaperLib.ZLattice.not_isDensestLattice_span_basisFun_four`, `PaperLib.ZLattice.not_areSimilar_span_basisFun_four_d4`, `PaperLib.ZLattice.exists_isZLattice_four_not_minNorm_le_sqrt_two`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Korkine & Zolotareff 1872](https://doi.org/10.1007/bf01442912), *Sur les formes quadratiques positives quaternaires*; [Korkine & Zolotareff 1877](https://doi.org/10.1007/bf01442667), *Sur les formes quadratiques positives*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Delsarte's Linear Programming Bound and Kabatyanskii–Levenshtein Spherical Code Bounds

`PaperLib.Geometry.SpherePacking.GegenbauerDelsarte` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/GegenbauerDelsarte.lean) · 33 public theorems · 4 definitions · 1,477 lines

Flags: 1 formalization caveat

Orthonormal spherical Gegenbauer polynomials, symmetric three-term recurrences, the Christoffel–Darboux kernel identity, Sturm root-interlacing and Jacobi tridiagonal Rayleigh bounds for the largest Gegenbauer root, Delsarte's general linear programming upper bound for spherical codes (with Rankin's sharp orthoplex specialization), and the Kabatyanskii–Levenshtein asymptotic exponential upper bound on spherical codes with maximum inner product `c₀ = 5 / 11`.

**Main declarations**

- `Polynomial.orthonormalSphericalGegenbauer` (`_def`, `_zero`, `_one`, `eval_orthonormalSphericalGegenbauer`, `eval_one_orthonormalSphericalGegenbauer`, `eval_one_orthonormalSphericalGegenbauer_pos`, `natDegree_orthonormalSphericalGegenbauer`), `Polynomial.sphericalGegenbauerRecB` (`_def`, `_zero`, `_of_pos`, `_pos`, `_le_half`, `_le_one_third`), `Polynomial.X_mul_orthonormalSphericalGegenbauer_zero`, `Polynomial.X_mul_orthonormalSphericalGegenbauer_succ`, `Polynomial.christoffelDarboux_orthonormalSphericalGegenbauer`.
- `Polynomial.sphericalGegenbauerLargestRoot` (`_def`, `_zero`, `_one`, `_mem_Ioo`, `eval_sphericalGegenbauerLargestRoot`, `strictMono_sphericalGegenbauerLargestRoot`, `eval_sphericalGegenbauerPoly_pos_of_gt_largestRoot`, `rayleigh_le_sphericalGegenbauerLargestRoot`, `sphericalGegenbauerLargestRoot_le_two_mul_max`).
- `EuclideanGeometry.sum_orthonormalSphericalGegenbauer_mul_nonneg`, `EuclideanGeometry.card_sq_le_sum_orthonormalSphericalGegenbauer_sq`, `EuclideanGeometry.delsarte_spherical_code_ncard_le`, `EuclideanGeometry.spherical_code_ncard_le_two_mul_of_inner_nonpos`, `EuclideanGeometry.exists_spherical_code_ncard_eq_two_mul`, `EuclideanGeometry.kabatyanskii_levenshtein_ncard_le_of_root_bounds`, `EuclideanGeometry.exists_spherical_code_ncard_le_five_elevenths`, `EuclideanGeometry.eventually_spherical_code_ncard_le_five_elevenths`.

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Boyvalenkov, Dragnev, Hardin et al. 2021](https://doi.org/10.1090/mcom/3621), *Bounds for spherical codes: The Levenshtein framework lifted*; [Odlyzko & Sloane 1979](https://doi.org/10.1016/0097-3165(79)90074-8), *New bounds on the number of unit spheres that can touch a unit sphere in n dimensions*


### Greedy Sphere Packing Sequences and List Contact Counting

`PaperLib.Geometry.SpherePacking.GreedyPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/GreedyPacking.lean) · 50 public theorems · 4 definitions · 704 lines

Metric and combinatorial foundations for greedy contact-maximizing sphere packing sequences on ambient candidate sets, their invariance under isometries, and a computable contact-counting bridge for injectively encoded coordinate lists.

**Main declarations**

- `IsGreedyContactStep`, `isGreedyContactStep_def`, `isGreedyContactStep_iff`, `IsGreedyContactStep.mem_grid`, `IsGreedyContactStep.notMem_placed`, `IsGreedyContactStep.contactDegree_le`, `isGreedyContactStep_empty_iff`, `isGreedyContactStep_image_isometryEquiv_iff`, `IsGreedyContactStep.image_isometryEquiv`, `isGreedyContactStep_image_linearIsometryEquiv_iff`, `IsGreedyContactStep.image_linearIsometryEquiv`, `exists_isGreedyContactStep`, `exists_not_isGreedyContactStep`
- `IsGreedyPackingSeq`, `isGreedyPackingSeq_def`, `isGreedyPackingSeq_iff`, `isGreedyPackingSeq_nil`, `isGreedyPackingSeq_singleton`, `isGreedyPackingSeq_append_singleton`, `IsGreedyPackingSeq.take`, `IsGreedyPackingSeq.nodup`, `IsGreedyPackingSeq.nodup_take`, `IsGreedyPackingSeq.setOf_mem_subset`, `IsGreedyPackingSeq.setOf_mem_take_subset`, `IsGreedyPackingSeq.finite_setOf_mem`, `IsGreedyPackingSeq.finite_setOf_mem_take`, `IsGreedyPackingSeq.ncard_setOf_mem`, `IsGreedyPackingSeq.ncard_setOf_mem_take`, `IsGreedyPackingSeq.isSpherePacking_setOf_mem`, `IsGreedyPackingSeq.isSpherePacking_setOf_mem_take`, `IsGreedyPackingSeq.contactNumber_le_subsetMaxContactNumber`, `IsGreedyPackingSeq.contactNumber_take_le_subsetMaxContactNumber`, `isGreedyPackingSeq_map_isometryEquiv_iff`, `IsGreedyPackingSeq.map_isometryEquiv`, `isGreedyPackingSeq_map_linearIsometryEquiv_iff`, `IsGreedyPackingSeq.map_linearIsometryEquiv`, `exists_isGreedyPackingSeq`, `exists_not_isGreedyPackingSeq`
- `listContactDegree`, `listContactDegree_def`, `listContactDegree_nil`, `listContactDegree_cons`, `listContactDegree_append`, `listContactDegree_append_singleton`, `listContactCount`, `listContactCount_def`, `listContactCount_nil`, `listContactCount_cons`, `listContactCount_append_singleton`, `contactDegree_image_setOf_mem_nodup`, `contactDegree_setOf_mem_map_nodup`, `contactNumber_image_setOf_mem_nodup`, `contactNumber_setOf_mem_map_nodup`, `isGreedyPackingSeq_map_iff`

**Sources**: [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Bezdek 2013](https://doi.org/10.1007/978-1-4614-8118-8), *Lectures on Sphere Arrangements – the Discrete Geometric Side*; [Bezdek & Reid 2013](https://doi.org/10.1007/s00022-013-0156-4), *Contact graphs of unit sphere packings revisited*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Harborth's Edge Bound for Planar Penny Graphs

`PaperLib.Geometry.SpherePacking.HarborthBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/HarborthBound.lean) · 3 public theorems · 0 definitions · 1,267 lines

Harborth's theorem (1974): every nonempty finite planar penny graph `G` on `n ≥ 1` vertices has at most `3n - √(12n - 3)` edges, hence at most `⌊3n - √(12n - 3)⌋₊` edges (and `|E(G)| ≤ 3n` with `12n - 3 ≤ (3n - |E(G)|)²`). Exact attainment on hexagonal-ball penny graphs is established in `PaperLib.Geometry.SpherePacking.HexagonalBall`.

**Main declarations**

- **Harborth's upper bound**: `EuclideanGeometry.IsPlanarPennyGraph.edgeSet_ncard_le_real`, `EuclideanGeometry.IsPlanarPennyGraph.edgeSet_ncard_le_nat_floor`, `EuclideanGeometry.IsPlanarPennyGraph.harborth_sq_bound`.

**Sources**: [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Bezdek & Reid 2013](https://doi.org/10.1007/s00022-013-0156-4), *Contact graphs of unit sphere packings revisited*; [Eppstein 2018](https://doi.org/10.7155/jgaa.00463), *Edge Bounds and Degeneracy of Triangle-Free Penny Graphs and Squaregraphs*; [Cerioli, Faria, Ferreira & Protti 2004](https://doi.org/10.1016/j.endm.2004.06.012), *On minimum clique partition and maximum independent set on unit disk graphs and penny graphs: complexity and approximation*


### Hexagonal-Ball Penny Graphs and Exact Attainment of Harborth's Bound

`PaperLib.Geometry.SpherePacking.HexagonalBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/HexagonalBall.lean) · 9 public theorems · 2 definitions · 473 lines

Constructs the radius-`k` hexagonal-ball penny graph `hexBallGraph k` on the planar hexagonal close-packing lattice `planarHexLattice`, proves that it is a planar penny graph with `3k² + 3k + 1` vertices and `9k² + 3k` edges, and verifies exact equality in Harborth's bound together with strict-inequality and equality witnesses.

**Main declarations**

- **Hexagonal ball penny graphs**: `EuclideanGeometry.hexBallCoords`, `EuclideanGeometry.mem_hexBallCoords_iff`, `EuclideanGeometry.hexBallGraph`, `EuclideanGeometry.isPlanarPennyGraph_hexBallGraph`, `EuclideanGeometry.card_hexBallCoords`, `EuclideanGeometry.ncard_edgeSet_hexBallGraph`, `EuclideanGeometry.harborth_attained_hexBallGraph`.
- **Witnesses**: `EuclideanGeometry.exists_harborth_strict_lt`, `EuclideanGeometry.exists_harborth_equality`.

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Bezdek & Reid 2013](https://doi.org/10.1007/s00022-013-0156-4), *Contact graphs of unit sphere packings revisited*; [Cerioli, Faria, Ferreira & Protti 2004](https://doi.org/10.1016/j.endm.2004.06.012), *On minimum clique partition and maximum independent set on unit disk graphs and penny graphs: complexity and approximation*; [Eppstein 2018](https://doi.org/10.7155/jgaa.00463), *Edge Bounds and Degeneracy of Triangle-Free Penny Graphs and Squaregraphs*


### Center Density of Euclidean Realizations of Integral Lattices

`PaperLib.Geometry.SpherePacking.IntegralLatticeDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/IntegralLatticeDensity.lean) · 15 public theorems · 0 definitions · 364 lines

This module bridges the abstract integral-lattice API (`TauCeti.IntegralLattice`) with Euclidean sphere-packing center density (`ZLattice.centerDensity` from `PaperLib.Geometry.SpherePacking.LowDimOptimality`):

1. **Euclidean scaling invariance**: `ZLattice.minNorm_smul` (`minNorm (c • L) = |c| * minNorm L`) and `ZLattice.centerDensity_smul_eq` (`centerDensity (c • L) = centerDensity L` for all `c ≠ 0` on discrete full-rank lattices `L ≤ EuclideanSpace ℝ (Fin n)`).
2. **Minimum norm and center density of realized integral lattices**: for any positive semidefinite nondegenerate `L : IntegralLattice V` realized in `EuclideanSpace ℝ (Fin n)` by `φ : L →ₗ[ℤ] EuclideanSpace ℝ (Fin n)` with `⟪φ x, φ y⟫_ℝ = L.integralForm x y` and `span ℝ (range φ) = ⊤`:
- `ZLattice.minNorm_range_eq_sqrt_minimum`: `minNorm (range φ) = √(L.minimum : ℝ)`,
- `ZLattice.centerDensity_range_eq`: `centerDensity (range φ) = (√(L.minimum : ℝ) / 2) ^ n / √(L.discriminant : ℝ)`,
- `ZLattice.centerDensity_range_sq_eq`: `centerDensity (range φ) ^ 2 = ((L.minimum : ℝ) / 4) ^ n / (L.discriminant : ℝ)`.
3. **Discriminant lower bounds from center-density bounds**:
- `TauCeti.IntegralLattice.IsPosDef.pow_le_discriminant_mul_of_centerDensity_le` and `..._of_forall_centerDensity_le`: if `centerDensity ≤ δ`, then `((L.minimum : ℝ) / 4) ^ n ≤ δ ^ 2 * L.discriminant`.
- `TauCeti.IntegralLattice.IsPosDef.one_le_discriminant_mul_of_not_hasRoot` and `TauCeti.IntegralLattice.IsPosDef.inv_sq_le_discriminant_of_not_hasRoot`: for nontrivial even positive definite lattices with no roots (`4 ≤ L.minimum`), `1 ≤ δ ^ 2 * L.discriminant` and `(1 / δ) ^ 2 ≤ L.discriminant` (for `0 < δ`).
4. **Concrete witnesses**: `unitLattice (Fin 1)` (center density `1 / 2`), `typeE₈RootLattice` (center density `1 / 16`), `leechLattice` (center density `1`), and the `c = 0` failure of `centerDensity_smul_eq`.

**Main declarations**

- `ZLattice.minNorm_smul`, `ZLattice.centerDensity_smul_eq`.
- `ZLattice.minNorm_range_eq_sqrt_minimum`, `ZLattice.minNorm_range_sq_eq_minimum`, `ZLattice.centerDensity_range_eq`, `ZLattice.centerDensity_range_sq_eq`.
- `TauCeti.IntegralLattice.IsPosDef.pow_le_discriminant_mul_of_centerDensity_le`, `TauCeti.IntegralLattice.IsPosDef.pow_le_discriminant_mul_of_forall_centerDensity_le`, `TauCeti.IntegralLattice.IsPosDef.one_le_discriminant_mul_of_not_hasRoot`, `TauCeti.IntegralLattice.IsPosDef.inv_sq_le_discriminant_of_not_hasRoot`.
- `TauCeti.IntegralLattice.minimum_unitLattice_fin_one`, `TauCeti.IntegralLattice.centerDensity_unitLattice_fin_one`, `TauCeti.IntegralLattice.centerDensity_realization_typeE₈`, `TauCeti.IntegralLattice.centerDensity_realization_leech`, `ZLattice.not_centerDensity_zero_smul_eq`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Cohn & Kumar 2009](https://doi.org/10.4007/annals.2009.170.1003), *Optimality and uniqueness of the Leech lattice among lattices*


### Interstitial Holes and Planar Arc Tangency in Sphere Packings

`PaperLib.Geometry.SpherePacking.InterstitialHole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/InterstitialHole.lean) · 53 public theorems · 4 definitions · 763 lines

Theory of interstitial holes in equal-radius sphere packings: the planar interstitial hole radius $r_{\mathrm{hole}}(R) = (2 / \sqrt{3} - 1) R$, dimension-independent three-sphere rigidity in real inner product spaces, planar circles, closed circular arcs, and $90^\circ$ rotation in `EuclideanSpace ℝ (Fin 2)`, an open-interval exclusion lemma on `ℝ`, and the planar arc interstitial-hole theorem together with its sharpness counterexample.

**Main declarations**

- **Interstitial hole radius**: `interstitialHoleRadius`, `interstitialHoleRadius_pos`, `interstitialHoleRadius_nonneg`, `add_interstitialHoleRadius`, `sqrt_three_mul_interstitialHoleRadius`, `interstitialHoleRadius_mul`.
- **Three-sphere interstitial rigidity**: `norm_add_three_sq_add_pairwise_sub_sq`, `not_dist_lt_interstitial_triple`, `IsSpherePacking.not_dist_lt_interstitial_of_triple`.
- **Planar circles, closed arcs, and rotation**: `planarCirclePoint`, `dist_planarCirclePoint_center`, `dist_planarCirclePoint_center_of_nonneg`, `planarCirclePoint_mem_sphere`, `planarCirclePoint_add_two_pi`, `planarCirclePoint_eq_add_smul`, `dist_planarCirclePoint_radial`, `dist_planarCirclePoint_sq`, `planarClosedArc`, `planarClosedArc_subset_sphere`, `planarRot90`, `planarRot90_inner_self`, `planarRot90_comp_planarRot90`, `planarRot90_planarCirclePoint_zero`, `exists_equilateral_interstitial_equality`.
- **Open-interval exclusion on `ℝ`**: `exists_mem_Icc_notMem_iUnion_Ioo_of_pairwiseDisjoint`, `exists_pairwiseDisjoint_Ioo_cover_Icc_of_lt`.
- **Planar arc interstitial-hole theorem and sharpness**: `IsSpherePacking.exists_interstitialHole_tangent_on_planarClosedArc`, `IsSpherePacking.exists_interstitialHole_tangent`, `isSpherePacking_twoUnitDisks`, `dist_planarCirclePoint_two_zero_lt_interstitial`, `not_exists_interstitialHole_twoUnitDisks_of_subset_Ioo`, `exists_isSpherePacking_no_interstitialHole_of_arc_lt`.

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Kershner 1939](https://doi.org/10.2307/2371320), *The Number of Circles Covering a Set*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*


### Asymptotic Kabatyanskii–Levenshtein Kissing Number Bounds

`PaperLib.Geometry.SpherePacking.KabatyanskiiLevenshtein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/KabatyanskiiLevenshtein.lean) · 9 public theorems · 0 definitions · 347 lines

Asymptotic exponential upper bounds on the maximum unit spherical code cardinality `A(n, 5 / 11)` and the Euclidean kissing number `τ_d`, combining Delsarte's Gegenbauer linear programming bound at threshold `c₀ = 5 / 11`, the spherical cap-lift inequality at height `t = 1 / √12`, and dimension-uniform Euclidean cap-volume asymptotics.

**Main declarations**

- `EuclideanGeometry.eventually_sphericalCodeMaxCard_five_elevenths_le`: eventually `A(n, 5 / 11) ≤ 2 ^ (0.33825 * n)`.
- `EuclideanGeometry.kissingNumber_mul_capVolume_inv_sqrt_twelve_le`: for `d ≥ 1`, `τ_d * C_d(1 / √12) ≤ A(d + 1, 5 / 11)`.
- `EuclideanGeometry.eventually_logb_two_kissingNumber_le`, `EuclideanGeometry.eventually_logb_two_kissingNumber_le_of_le`: eventually `log₂ τ_d ≤ 0.40105 * d` (and `≤ c * d` for every `c ≥ 0.40105`, in particular `0.4011 * d`).
- `EuclideanGeometry.eventually_kissingNumber_le_rpow`, `EuclideanGeometry.eventually_kissingNumber_le_two_pow`, `EuclideanGeometry.exists_kissingNumber_le_pow_and_lt_two_rpow`: eventually `τ_d ≤ 1.3205 ^ d < 2 ^ (0.4011 * d)`.
- `EuclideanGeometry.exists_tendsto_zero_logb_two_kissingNumber_le`, `EuclideanGeometry.exists_tendsto_zero_kissingNumber_le`: uniform `1 + o(1)` upper bounds valid for every dimension `d ≥ 1`, `log₂ τ_d ≤ 0.4011 * d * (1 + ε_d)`, `τ_d ≤ 2 ^ (0.4011 * d * (1 + ε_d))`, and `τ_d ≤ 1.3205 ^ (d * (1 + ε_d))` with `ε_d ≥ 0` and `ε_d → 0`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Boyvalenkov, Dragnev, Hardin et al. 2021](https://doi.org/10.1090/mcom/3621), *Bounds for spherical codes: The Levenshtein framework lifted*; [Jenssen, Joos & Perkins 2018](https://doi.org/10.1016/j.aim.2018.07.001), *On kissing numbers and spherical codes in high dimensions*


### Exact Kissing Numbers in Dimensions 2 and 8 and Barnes--Wall Bound in Dimension 16

`PaperLib.Geometry.SpherePacking.KissingLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/KissingLattice.lean) · 5 public theorems · 3 definitions · 629 lines

Applies `card_le_of_delsarte_poly` from `DelsarteBound` and explicit root-system / Reed--Muller constructions to establish exact kissing numbers in dimensions `2` and `8` and the Barnes--Wall lower bound in dimension `16`:

- `kissingNumber 2 = 6` via the degree-4 Delsarte polynomial and `planarHexLattice`.
- `kissingNumber 8 = 240` via the degree-6 Levenshtein polynomial and the `240` minimal vectors of `E_8`.
- `4320 ≤ kissingNumber 16` via the `480` Type-A and `3840` Type-B minimal vectors of the Barnes--Wall lattice `BW_{16}` constructed from affine hyperplanes in `𝔽₂⁴` and even-weight codes.

**Main declarations**

- **Exact dimensions 2 and 8**: `kissingNumber_two`, `kissingNumber_eight_le`, `le_kissingNumber_eight`, `kissingNumber_eight`.
- **Barnes--Wall 4320 bound in dimension 16**: `le_kissingNumber_sixteen`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Odlyzko & Sloane 1979](https://doi.org/10.1016/0097-3165(79)90074-8), *New bounds on the number of unit spheres that can touch a unit sphere in n dimensions*; [Barnes & Wall 1959](https://doi.org/10.1017/s1446788700025064), *Some extreme forms defined in terms of Abelian groups*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Viazovska 2017](https://doi.org/10.4007/annals.2017.185.3.7), *The sphere packing problem in dimension 8*


### Euclidean Kissing Numbers, Spherical Codes, and Orthogonal Stabilizer Bounds

`PaperLib.Geometry.SpherePacking.KissingNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/KissingNumber.lean) · 31 public theorems · 4 definitions · 932 lines

Flags: 2 formalization caveats

Theory of Euclidean kissing numbers `τ_d`, unit spherical codes `A(d, c)`, codimension-`k` sphere-section kissing bounds, stabilizer product bounds for full-dimensional kissing configurations, and the spherical cap-lift reduction from `τ_d` to `A(d + 1, (1/2 - t²)/(1 - t²))`.

**Main declarations**

- `kissingNumber`, `kissingNumber_def`, `IsKissingConfiguration.finite_and_ncard_le_three_pow`, `IsKissingConfiguration.ncard_le_kissingNumber`, `kissingNumber_le_three_pow`, `exists_isKissingConfiguration_ncard_eq_kissingNumber`, `kissingNumber_zero`, `kissingNumber_one`, `kissingNumber_mono`, `two_le_kissingNumber`, `kissingNumber_pos`
- `IsSphericalCode`, `isSphericalCode_def`, `isSphericalCode_iff`, `isSphericalCode_empty`, `IsSphericalCode.mono`, `IsSphericalCode.mono_bound`, `isKissingConfiguration_one_zero_iff_isSphericalCode_half`, `IsSphericalCode.finite`, `sphericalCodeMaxCard`, `sphericalCodeMaxCard_def`, `sphericalCodeMaxCard_zero`, `IsSphericalCode.ncard_le_sphericalCodeMaxCard`, `sphericalCodeMaxCard_mono_right`, `exists_isSphericalCode_ncard_eq_sphericalCodeMaxCard`, `kissingNumber_eq_sphericalCodeMaxCard_half`
- `IsKissingConfiguration.ncard_subset_orthogonal_le_kissingNumber`, `IsKissingConfiguration.ncard_filter_inner_eq_le_kissingNumber`, `finite_stabilizer_kissingConfiguration`, `natCard_stabilizer_kissingConfiguration_le_prod`, `prod_Icc_kissingNumber_le_pow`, `natCard_stabilizer_kissingConfiguration_le_pow`
- `kissingNumber_mul_capVolume_le_sphericalCodeMaxCard`, `sphericalCodeMaxCard_half_le_mul_inv_capVolume`

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Bezdek 2013](https://doi.org/10.1007/978-1-4614-8118-8), *Lectures on Sphere Arrangements – the Discrete Geometric Side*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Odlyzko & Sloane 1979](https://doi.org/10.1016/0097-3165(79)90074-8), *New bounds on the number of unit spheres that can touch a unit sphere in n dimensions*; [Musin 2008](https://doi.org/10.4007/annals.2008.168.1), *The kissing number in four dimensions*


### Two-Dimensional Gauss Lattice Reduction and Planar Lattice Packing Density

`PaperLib.Geometry.SpherePacking.LagrangeTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/LagrangeTwo.lean) · 25 public theorems · 7 definitions · 745 lines

Lagrange's two-dimensional Gauss lattice reduction in `ℝ²`, determinant and Gram formulas for the fundamental-domain covolume of a two-dimensional `ZSpan` lattice, existence of a Gauss-reduced `ℤ`-basis preserving both the lattice and its covolume, optimality of the first Gauss-reduced basis vector as a shortest nonzero lattice vector, Hermite's constant `γ₂ = 2 / √3`, sphere-packing and disjoint-ball covolume lower bounds in `ℝ²`, and the exact evaluation `latticePackingDensity 2 = π / (2 * √3)`, together with sharpness, strictness, and hypothesis-necessity witnesses.

**Main declarations**

- **Two-dimensional `ZSpan` covolume and Gram determinant (`EuclideanGeometry`)**: `EuclideanGeometry.volume_zspan_fundamentalDomain_fin_two`, `EuclideanGeometry.volume_real_zspan_fundamentalDomain_fin_two`, `EuclideanGeometry.sq_volume_real_zspan_fundamentalDomain_fin_two`.
- **Two-dimensional Gauss lattice reduction**: `EuclideanGeometry.IsGaussReducedBasis2`, `EuclideanGeometry.isGaussReducedBasis2_def`, `EuclideanGeometry.isGaussReducedBasis2_iff`, `EuclideanGeometry.IsGaussReducedBasis2.norm_le`, `EuclideanGeometry.IsGaussReducedBasis2.abs_inner_le`, `EuclideanGeometry.three_div_four_mul_norm_pow_four_le_sq_covolume`, `EuclideanGeometry.norm_sq_le_two_div_sqrt_three_mul_covolume`, `EuclideanGeometry.IsGaussReducedBasis2.norm_le_of_mem_zspan`, `EuclideanGeometry.exists_gaussReducedBasis2`.
- **Hermite's constant in dimension `2`**: `EuclideanGeometry.exists_mem_zspan_ne_zero_norm_sq_le`, `EuclideanGeometry.exists_int_pair_ne_zero_norm_sq_le`, `EuclideanGeometry.exists_int_pair_ne_zero_norm_sq_le_of_linearIndependent`.
- **Planar sphere-packing covolume bounds and exact lattice packing density**: `EuclideanGeometry.two_mul_sqrt_three_mul_sq_le_covolume_of_le_norm`, `EuclideanGeometry.two_mul_sqrt_three_mul_sq_le_volume_zspan_fundamentalDomain`, `EuclideanGeometry.two_mul_sqrt_three_mul_sq_le_covolume_of_disjoint_ball`, `EuclideanGeometry.latticePackingDensity_two_le`, `EuclideanGeometry.latticePackingDensity_two`.
- **Sharpness, strictness, and hypothesis-necessity witnesses**: `EuclideanGeometry.isGaussReducedBasis2_planarHexBasis`, `EuclideanGeometry.norm_sq_planarHexBasis_zero_eq_two_div_sqrt_three_mul_covolume`, `EuclideanGeometry.isGaussReducedBasis2_basisFun`, `EuclideanGeometry.norm_sq_basisFun_zero_lt_two_div_sqrt_three_mul_covolume`, `EuclideanGeometry.exists_not_isGaussReducedBasis2`, `EuclideanGeometry.exists_det_eq_zero_not_exists_int_pair_norm_sq_le`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Siegel & Chandrasekharan 1989](https://doi.org/10.1007/978-3-662-08287-4), *Lectures on the Geometry of Numbers*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Korkine & Zolotareff 1877](https://doi.org/10.1007/bf01442667), *Sur les formes quadratiques positives*


### Keith Ball's Lattice Sphere-Packing Density Lower Bound

`PaperLib.Geometry.SpherePacking.LatticeDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/LatticeDensity.lean) · 5 public theorems · 2 definitions · 1,148 lines

Formalization of Keith Ball's 1992 lower bound on lattice sphere-packing density in dimension `n ≥ 2`: there exists a unimodular lattice `Λ = g ℤⁿ` (`g ∈ SL(n, ℝ) / SL(n, ℤ)`) and radius `r > 0` such that `Λ` is a radius-`r` sphere packing of density `volume.real (closedBall 0 r) ≥ 2 * (n - 1) * 2 ^ (-n) * ζ(n)`.

**Main declarations**

- **Uniform Riemann-sum convergence and large Bang ellipsoids**: `EuclideanGeometry.tendsto_ballAllSum_div_volume_uniform`, `EuclideanGeometry.exists_admissible_ballEllipsoid_volume_ge`.
- **Mahler compactness and Ball's sphere-packing theorem**: `EuclideanGeometry.exists_unimodularLattice_systole_ge_of_admissible_ballEllipsoid`, `EuclideanGeometry.exists_unimodularLattice_spherePacking_ball_density`.
- **Dimension-`2` nontriviality witness**: `EuclideanGeometry.exists_unimodularLattice_spherePacking_two`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Rogers 1958](https://doi.org/10.1112/plms/s3-8.4.609), *The Packing of Equal Spheres*; [Bang 1951](https://doi.org/10.1090/s0002-9939-1951-0046672-4), *A solution of the “plank problem.”*; [Torquato & Stillinger 2006](https://doi.org/10.1080/10586458.2006.10128964), *New Conjectural Lower Bounds on the Optimal Density of Sphere Packings*


### Optimality and Uniqueness of the Leech Lattice Among $24$-Dimensional Lattices

`PaperLib.Geometry.SpherePacking.LeechOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/LeechOptimality.lean) · 15 public theorems · 3 definitions · 1,129 lines

Flags: 9 results depend on megatheorems

This module derives the Cohn–Kumar theorem (2009) on the optimality and uniqueness of `TauCeti.euclideanLeechLattice` among $24$-dimensional Euclidean lattices from the canonical universal optimality pillar `ZLattice.ckmrv_leech_universally_optimal` (`PaperLib.NumberTheory.EpsteinZeta.UniversalOptimality`, Cohn–Kumar–Miller–Radchenko–Viazovska 2022), records its density, uniqueness, Hermite-constant ($\gamma_{24} = 4$), and unimodular systole corollaries, and provides $24$-dimensional strict-suboptimality and non-similarity witnesses under standard Lean axioms separating $\mathbb{Z}^{24}$ from $\Lambda_{24}$.

**Main declarations**

- **Leech lattice optimality and uniqueness (`@[megatheorem_corollary]`)**:
- `ZLattice.ckmr_leech_unique_densest_lattice`: `TauCeti.euclideanLeechLattice` is the unique densest discrete full-rank $\mathbb{Z}$-lattice in `EuclideanSpace ℝ (Fin 24)` up to positive scaling and linear isometries.
- `ZLattice.isDensestLattice_euclideanLeechLattice`: `TauCeti.euclideanLeechLattice` is a densest lattice in $\mathbb{R}^{24}$.
- `ZLattice.canonicalPackingDensity_le_leech`, `ZLattice.packingDensity_le_leech`: sharp $\pi^{12} / 12!$ upper bound for every $24$-dimensional lattice sphere packing.
- `ZLattice.canonicalPackingDensity_eq_leech_iff`, `ZLattice.isDensestLattice_twentyFour_iff_areSimilar_leech`: equality and optimality characterizations up to `ZLattice.AreSimilar`.
- `ZLattice.minNorm_le_two_of_covolume_eq_one`, `ZLattice.minNorm_eq_two_iff_image_linearIsometryEquiv_leech`, `ZLattice.IsUnimodular.minNorm_le_two`: Hermite-constant bound $\gamma_{24} = 4$ ($\mathrm{minNorm}(L) \le 2$ at covolume $1$, in particular for every unimodular lattice in $\mathbb{R}^{24}$) with isometric uniqueness at equality.
- **$24$-dimensional comparison and sharpness witnesses (under standard Lean axioms)**:
- `ZLattice.canonicalPackingDensity_span_basisFun_twentyFour`, `ZLattice.canonicalPackingDensity_span_basisFun_twentyFour_lt_leech`, `ZLattice.not_isDensestLattice_span_basisFun_twentyFour`, `ZLattice.not_areSimilar_span_basisFun_twentyFour_leech`, `ZLattice.minNorm_three_smul_span_basisFun_twentyFour`, `ZLattice.exists_isZLattice_twentyFour_not_minNorm_le_two`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Cohn & Kumar 2009](https://doi.org/10.4007/annals.2009.170.1003), *Optimality and uniqueness of the Leech lattice among lattices*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*


### Low-Dimensional Lattice Sphere-Packing Optimality and Hermite Bounds ($n = 2, 3$)

`PaperLib.Geometry.SpherePacking.LowDimOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/LowDimOptimality.lean) · 40 public theorems · 2 definitions · 1,323 lines

Flags: 1 formalization caveat

This module defines the lattice center density `ZLattice.centerDensity` in `EuclideanSpace ℝ (Fin n)` and establishes unconditional lattice sphere-packing optimality and sharp Hermite bounds in dimensions $2$ and $3$ (Thue's planar theorem via `EuclideanGeometry.latticePackingDensity_two_eq` and Gauss's three-dimensional theorem via Lagrange–Gauss two-dimensional reduction on an adapted triangular lattice basis), together with exact density and `ZLattice.IsDensestLattice` evaluations for the planar hexagonal lattice $A_2$ and the three-dimensional octahedral / face-centered cubic lattices and strict-suboptimality witnesses for $\mathbb{Z}^2$ and $\mathbb{Z}^3$.

**Main declarations**

- **Center density**: `ZLattice.centerDensity`, `ZLattice.centerDensity_def`, `ZLattice.centerDensity_bot_of_pos`, `ZLattice.centerDensity_bot_succ`, `ZLattice.centerDensity_nonneg`, `ZLattice.centerDensity_pos`, `ZLattice.canonicalPackingDensity_eq_centerDensity_mul`, `ZLattice.AreSimilar.centerDensity_eq`, `ZLattice.canonicalPackingDensity_le_iff_centerDensity_le`, `ZLattice.isDensestLattice_iff_forall_centerDensity_le`.
- **Two-dimensional optimality (Thue)**: `ZLattice.hermite_two_le`, `ZLattice.centerDensity_le_fin_two`, `ZLattice.canonicalPackingDensity_le_fin_two`, `EuclideanGeometry.planarHexColLattice_coe`, `ZLattice.minNorm_planarHexColLattice`, `ZLattice.covolume_planarHexColLattice`, `ZLattice.centerDensity_planarHexColLattice`, `ZLattice.canonicalPackingDensity_planarHexColLattice`, `ZLattice.isDensestLattice_planarHexColLattice`, `ZLattice.isDensestLattice_fin_two_iff`, `ZLattice.centerDensity_span_basisFun_two`, `ZLattice.not_isDensestLattice_span_basisFun_two`.
- **Three-dimensional optimality (Gauss)**: `ZLattice.hermite_three_le`, `ZLattice.centerDensity_le_fin_three`, `ZLattice.canonicalPackingDensity_le_fin_three`, `EuclideanGeometry.octahedralPackingColLattice_coe`, `EuclideanGeometry.fccHexColLattice_coe`, `ZLattice.minNorm_octahedralPackingColLattice`, `ZLattice.covolume_octahedralPackingColLattice`, `ZLattice.centerDensity_octahedralPackingColLattice`, `ZLattice.canonicalPackingDensity_octahedralPackingColLattice`, `ZLattice.isDensestLattice_octahedralPackingColLattice`, `ZLattice.areSimilar_fccHexColLattice_octahedral`, `ZLattice.minNorm_fccHexColLattice`, `ZLattice.covolume_fccHexColLattice`, `ZLattice.centerDensity_fccHexColLattice`, `ZLattice.canonicalPackingDensity_fccHexColLattice`, `ZLattice.isDensestLattice_fccHexColLattice`, `ZLattice.isDensestLattice_fin_three_iff`, `ZLattice.centerDensity_span_basisFun_three`, `ZLattice.not_isDensestLattice_span_basisFun_three`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Korkine & Zolotareff 1877](https://doi.org/10.1007/bf01442667), *Sur les formes quadratiques positives*; [Minkowski 1905](https://doi.org/10.1515/crll.1905.129.220), *Diskontinuitätsbereich für arithmetische Äquivalenz*; [Hales 2005](https://doi.org/10.4007/annals.2005.162.1065), *A proof of the Kepler conjecture*


### Odlyzko--Sloane Dimension-16 Delsarte Kissing Bound

`PaperLib.Geometry.SpherePacking.OdlyzkoSloaneSixteen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/OdlyzkoSloaneSixteen.lean) · 50 public theorems · 2 definitions · 697 lines

Establishes the Odlyzko--Sloane (1979) linear programming upper bound `kissingNumber 16 ≤ 8313` in `EuclideanSpace ℝ (Fin 16)` via an explicit rational sum-of-squares factored degree-`13` Delsarte certificate polynomial `odlyzkoSloanePoly16` and its exact nonnegative expansion in the normalized `16`-dimensional trace-free Gegenbauer basis `normalizedTraceFreePoly 16 k` (`0 ≤ k ≤ 13`).

**Main declarations**

- **Factored degree-13 certificate polynomial and sign locus**: `odlyzkoSloanePoly16`, `odlyzkoSloanePoly16_def`, `odlyzkoSloanePoly16_eval_half`, `odlyzkoSloanePoly16_eval_neg_487_div_500`, `odlyzkoSloanePoly16_eval_neg_14_div_25`, `odlyzkoSloanePoly16_eval_neg_109_div_250`, `odlyzkoSloanePoly16_eval_neg_3_div_20`, `odlyzkoSloanePoly16_eval_177_div_1000`, `odlyzkoSloanePoly16_eval_one`, `odlyzkoSloanePoly16_eval_one_pos`, `odlyzkoSloanePoly16_nonpos_of_le_half`, `odlyzkoSloanePoly16_nonpos_on_Icc`, `odlyzkoSloanePoly16_nonneg_of_half_le`, `odlyzkoSloanePoly16_pos_of_half_lt`, `odlyzkoSloanePoly16_eq_zero_iff`.
- **Dimension-16 Gegenbauer expansion, PSD energy bound, and LP ratio**: `odlyzkoSloaneCoeff16`, `odlyzkoSloaneCoeff16_zero`, `odlyzkoSloaneCoeff16_zero_pos`, `odlyzkoSloaneCoeff16_ten_eq_zero`, `odlyzkoSloaneCoeff16_eleven_eq_zero`, `odlyzkoSloaneCoeff16_thirteen_eq`, `odlyzkoSloaneCoeff16_thirteen_pos`, `odlyzkoSloaneCoeff16_nonneg`, `odlyzkoSloaneCoeff16_pos_iff`, `sum_odlyzkoSloaneCoeff16_mul_normalizedTraceFreePoly`, `sum_odlyzkoSloaneCoeff16_eq_eval_one`, `sum_odlyzkoSloanePoly16_inner_ge`, `odlyzkoSloanePoly16_one_div_eq`, `odlyzkoSloanePoly16_one_div_lt_8314`, `lt_odlyzkoSloanePoly16_one_div_8313`, `natFloor_odlyzkoSloanePoly16_one_div`.
- **Dimension-16 kissing bound, spherical codes, sandwich, and contact numbers**: `card_unitSphere_real_le_dim16`, `card_unitSphere_le_8313_dim16`, `fintypeCard_unitSphere_le_8313_dim16`, `odlyzkoSloane_kissingNumber_sixteen_le`, `ncard_le_8313_of_isKissingConfiguration_dim16`, `sphericalCodeMaxCard_sixteen_half_le_8313`, `sphericalCodeMaxCard_sixteen_le_8313_of_le_half`, `ncard_le_8313_of_isSphericalCode_dim16`, `barnesWall_odlyzkoSloane_kissingNumber_sixteen_bounds`, `kissingNumber_le_8313_of_le_sixteen`, `natCard_stabilizer_kissingConfiguration_dim16_le`, `contactDegree_le_8313_dim16`, `two_mul_contactNumber_le_8313_mul_ncard_dim16`, `two_mul_euclideanMaxContactNumber_sixteen_le`.
- **Solymosi--Wong closed-ball kissing corollaries and sharpness in `ℝ¹⁶`**: `card_closedBalls_le_8314_dim16`, `card_closedBalls_le_8314_dim16_of_pairwise_ne`, `card_closedBalls_le_8313_dim16_of_ne`, `exists_closedBalls_eq_kissingNumber_add_one_dim16`, `exists_closedBalls_card_4321_dim16`, `exists_closedBalls_gt_8314_dim16_of_not_injective`, `exists_closedBalls_gt_8314_dim16_of_ball_mem`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Odlyzko & Sloane 1979](https://doi.org/10.1016/0097-3165(79)90074-8), *New bounds on the number of unit spheres that can touch a unit sphere in n dimensions*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*


### Penny Graphs in Metric Spaces, Euclidean Plane, and Flat Torus

`PaperLib.Geometry.SpherePacking.PennyGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/PennyGraph.lean) · 28 public theorems · 5 definitions · 514 lines

Metric penny graph embeddings (`IsPennyEmbedding`), metric and planar/toroidal penny graphs (`IsPennyGraphIn`, `IsPlanarPennyGraph`, `IsToroidalPennyGraph`), invariance under graph isomorphisms, induced subgraphs, metric isometries, and positive dilations, straight-line planarity of every planar penny graph, non-planarity obstructions ($K_4$, $K_5$, $K_{3,3}$), and witnesses.

**Main declarations**

- **Metric penny graphs**: `EuclideanGeometry.IsPennyEmbedding`, `EuclideanGeometry.IsPennyGraphIn`, `EuclideanGeometry.IsPlanarPennyGraph`, `EuclideanGeometry.IsToroidalPennyGraph`, `EuclideanGeometry.IsPennyEmbedding.isSpherePacking`, `EuclideanGeometry.IsPennyEmbedding.sphereContactGraphIso`, `EuclideanGeometry.IsPennyEmbedding.edgeSet_ncard_eq_contactNumber`, `EuclideanGeometry.IsPennyGraphIn.induce`, `EuclideanGeometry.Iso.isPennyGraphIn_iff`, `EuclideanGeometry.IsPennyGraphIn.map_isometry`, `EuclideanGeometry.IsPennyGraphIn.map_smul`, `EuclideanGeometry.isPlanarPennyGraph_iff_complex`.
- **Planarity & obstructions**: `EuclideanGeometry.IsPennyEmbedding.isPlanarDrawing_complex`, `EuclideanGeometry.IsPlanarPennyGraph.isStraightLinePlanar`, `EuclideanGeometry.IsPlanarPennyGraph.isTopologicallyPlanar`, `EuclideanGeometry.not_isPlanarPennyGraph_completeGraph_fin4`, `EuclideanGeometry.not_isPlanarPennyGraph_completeGraph_fin5`, `EuclideanGeometry.not_isPlanarPennyGraph_completeBipartiteGraph_fin3`, `EuclideanGeometry.exists_nontrivial_isPlanarPennyGraph`, `EuclideanGeometry.exists_nontrivial_not_isPlanarPennyGraph`.

**Sources**: [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Cerioli, Faria, Ferreira & Protti 2004](https://doi.org/10.1016/j.endm.2004.06.012), *On minimum clique partition and maximum independent set on unit disk graphs and penny graphs: complexity and approximation*; [Eppstein 2018](https://doi.org/10.7155/jgaa.00463), *Edge Bounds and Degeneracy of Triangle-Free Penny Graphs and Squaregraphs*; [Bezdek & Reid 2013](https://doi.org/10.1007/s00022-013-0156-4), *Contact graphs of unit sphere packings revisited*


### Covering Radius, Quotient Torus, and Subdivisions of the Planar Hexagonal Lattice

`PaperLib.Geometry.SpherePacking.PlanarHexCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/PlanarHexCovering.lean) · 73 public theorems · 11 definitions · 893 lines

Scaled planar hexagonal lattices $A_2(d)$ of minimal vector length $d$, their $\mathbb{Z}$-basis and additive subgroup structure, exact covering radius $d / \sqrt{3}$ with sharp deep-hole witness, the quotient torus $\mathbb{R}^2 / A_2(2)$ equipped with pushforward Lebesgue measure and exact closed-ball torus measures, and homothetic $k$-subdivision coset lattices.

**Main declarations**

- **Scaled planar hexagonal lattice & basis**: `scaledPlanarHexMatrix`, `scaledPlanarHexMatrix_two`, `det_scaledPlanarHexMatrix`, `det_scaledPlanarHexMatrix_ne_zero`, `scaledPlanarHexLattice`, `scaledPlanarHexLattice_two`, `isSpherePacking_scaledPlanarHexLattice`, `planarHexAddSubgroup`, `planarHexBasis`, `span_int_range_planarHexBasis_toAddSubgroup`.
- **Covering radius and deep-hole sharpness**: `planarHexDeepHole`, `exists_mem_scaledPlanarHexLattice_dist_le`, `exists_mem_ball_scaledPlanarHexLattice_of_lt`, `div_sqrt_three_le_dist_planarHexDeepHole`, `dist_planarHexDeepHole_zero`.
- **Quotient torus and pushforward Lebesgue measure**: `PlanarHexTorus`, `planarHexQuotMk`, `planarHexFundamentalDomain`, `isAddFundamentalDomain_planarHexFundamentalDomain`, `volume_planarHexFundamentalDomain`, `planarHexTorusMeasure`, `measurableSet_image_planarHexQuotMk`, `planarHexTorusMeasure_univ`, `planarHexTorusMeasure_preimage_add_left`, `planarHexTorusMeasure_image_eq_volume`, `planarHexTorusMeasure_image_closedBall`, `planarHexTorusMeasure_compl_image_closedBall`.
- **Homothetic $k$-subdivision cosets & witnesses**: `planarHexSubdivVec`, `planarHexQuotMk_comp_planarHexSubdivVec_injective`, `planarHexSubdivCosets`, `card_planarHexSubdivCosets`, `image_planarHexQuotMk_scaledPlanarHexLattice`, `zero_mem_planarHexLattice`, `planarHexDeepHole_two_notMem_planarHexLattice`, `planarHexQuotMk_planarHexDeepHole_two_ne_zero`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Kershner 1939](https://doi.org/10.2307/2371320), *The Number of Circles Covering a Set*; [Cohen, Karpovsky, Mattson & Schatz 1985](https://doi.org/10.1109/tit.1985.1057043), *Covering radius—Survey and recent results*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Equal-Disk Packing Density Bounds in Axis-Aligned Rectangles

`PaperLib.Geometry.SpherePacking.RectangleDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/RectangleDensity.lean) · 9 public theorems · 4 definitions · 535 lines

Definitions and sharp Thue-type density bounds for equal-radius disk packings in axis-aligned rectangles `[0, W] × [0, H]`, proved by nine-tile dihedral reflection of finite `1`-separated point sets into `ℝ²` and truncated Voronoi area comparison.

**Main declarations**

- **Rectangle disk packings**: `EuclideanGeometry.IsDiskPackingInRectangle`, `EuclideanGeometry.isDiskPackingInRectangle_def`, `EuclideanGeometry.isDiskPackingInRectangle_iff`, `EuclideanGeometry.IsDiskPackingInRectangle.inj_centers`, `EuclideanGeometry.isDiskPackingInRectangle_iff_ball`.
- **Separated point counting in rectangles**: `EuclideanGeometry.ncard_le_of_isSeparated_subset_rectangle`.
- **Rectangle disk-packing density bounds**: `EuclideanGeometry.card_mul_sq_le_of_isDiskPackingInRectangle`, `EuclideanGeometry.card_mul_area_le_of_isDiskPackingInRectangle`.
- **Concrete non-vacuity and sharpness witnesses**: `EuclideanGeometry.exists_isDiskPackingInRectangle_four_unit`, `EuclideanGeometry.not_isDiskPackingInRectangle_five_unit`.

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Oler 1961](https://doi.org/10.1007/bf02559533), *An inequality in the geometry of numbers*; [Füredi 1991](https://doi.org/10.1007/bf02574677), *The densest packing of equal circles into a parallel strip*; [Maranas, Floudas & Pardalos 1995](https://doi.org/10.1016/0012-365x(93)e0230-2), *New results in the packing of equal circles in a square*


### Bachoc--Vallentin Three-Point Positive-Semidefinite Zonal Bound

`PaperLib.Geometry.SpherePacking.ThreePointZonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/ThreePointZonal.lean) · 77 public theorems · 10 definitions · 1,337 lines

Develops the Bachoc--Vallentin (2008) three-point positive-semidefinite zonal framework and semidefinite programming upper bound for spherical codes and Euclidean kissing numbers in ambient dimension `3 ≤ d`:

1. The three-point Gram determinant `gramDetThree u v w = 1 + 2 * u * v * w - u^2 - v^2 - w^2`, its `S_3` permutation symmetries and diagonal evaluations, Cauchy--Schwarz nonnegativity on unit-sphere triples (`gramDetThree_inner_nonneg`), and the three-point semialgebraic domain `IsInThreePointDomain` (`isInThreePointDomain_of_unitSphere`, `exists_isInThreePointDomain_half`, `isInThreePointDomain_neg_half_iff`).
2. The square-root-free homogenized orthogonal-slice Gegenbauer polynomial `orthSlicePoly`, homogenized trace-free slice tensor `homogTraceFreeTensor`, orthogonal slice projection `orthComplEquiv` / `orthSliceProj`, and the addition identity `orthSlicePoly_inner_eq_sum_mul` on `x^⊥`.
3. The unsymmetrized and `S_3`-symmetrized three-point zonal kernels `threePointZonal` and `symThreePointZonal`, matrix symmetry `symThreePointZonal_comm`, diagonal evaluations, and the Bachoc--Vallentin three-point positive-semidefiniteness theorem `sum_symThreePointZonal_cholesky_nonneg`.
4. The general Bachoc--Vallentin three-point semidefinite programming upper bounds for spherical codes and kissing numbers (`card_le_of_threePoint_sdp_c`, `card_le_of_threePoint_sdp`, `kissingNumber_le_of_threePoint_sdp`), Delsarte `L = 0` recovery (`card_le_of_twoPoint_via_threePoint_sdp`, `kissingNumber_eight_le_via_threePoint_sdp`), and a pure three-point `L ≠ 0` sharp simplex bound (`card_le_three_of_inner_le_neg_half_via_threePoint_sdp`).

**Main declarations**

- **Three-point Gram determinant and domain**: `gramDetThree`, `gramDetThree_def`, `gramDetThree_eq_mul_sub_sq`, `gramDetThree_one_one_one`, `gramDetThree_zero_zero_zero`, `gramDetThree_diag_right`, `gramDetThree_diag_mid`, `gramDetThree_diag_left`, `gramDetThree_swap12`, `gramDetThree_swap23`, `gramDetThree_swap13`, `gramDetThree_inner_nonneg`, `IsInThreePointDomain`, `isInThreePointDomain_def`, `isInThreePointDomain_iff`, `IsInThreePointDomain.swap12`, `IsInThreePointDomain.swap23`, `IsInThreePointDomain.swap13`, `IsInThreePointDomain.mono`, `isInThreePointDomain_of_inner_le`, `isInThreePointDomain_of_unitSphere`, `isInThreePointDomain_zero`, `exists_isInThreePointDomain_half`, `isInThreePointDomain_neg_half_iff`.
- **Orthogonal-slice Gegenbauer polynomials and homogenized tensors**: `orthSlicePoly`, `orthSlicePoly_def`, `orthSlicePoly_mul_scale`, `orthSlicePoly_sqrt_mul_scale`, `orthSlicePoly_diag`, `orthSlicePoly_zero`, `orthSlicePoly_one`, `orthSlicePoly_zero_zero_of_pos`, `homogTraceFreeTensor`, `homogTraceFreeTensor_def`, `homogTraceFreeTensor_zero`, `homogTraceFreeTensor_zero_vec_of_pos`, `homogTraceFreeTensor_of_norm_eq_one`, `sum_homogTraceFreeTensor_mul`, `finrank_orthogonal_span_unit`, `sub_inner_smul_mem_orthogonal`, `orthComplEquiv`, `orthComplEquiv_def`, `orthSliceProj`, `orthSliceProj_def`, `orthSliceProj_self`, `inner_orthSliceProj`, `norm_sq_orthSliceProj`, `norm_sq_orthSliceProj_of_unit`, `orthSlicePoly_inner_eq_sum_mul`.
- **Three-point zonal kernels and PSD theorem**: `threePointZonal`, `threePointZonal_def`, `threePointZonal_swap12_comm`, `threePointZonal_zero`, `threePointZonal_one`, `threePointZonal_one_one_of_pos`, `symThreePointZonal`, `symThreePointZonal_def`, `symThreePointZonal_swap12`, `symThreePointZonal_swap23`, `symThreePointZonal_swap13`, `symThreePointZonal_comm`, `symThreePointZonal_zero_one`, `symThreePointZonal_pos_one_eq_zero`, `symThreePointZonal_zero_diag_right`, `symThreePointZonal_pos_diag_right`, `sum_triple_symThreePointZonal_eq`, `sum_threePointZonal_cholesky_nonneg`, `sum_symThreePointZonal_cholesky_nonneg`.
- **Three-point SDP upper bounds and specializations**: `twoPointZonalSum`, `twoPointZonalSum_def`, `twoPointZonalSum_zero_deg`, `twoPointZonalSum_eval_one`, `threePointCholeskySum`, `threePointCholeskySum_def`, `threePointCholeskySum_zero_factor`, `threePointCholeskySum_swap12`, `threePointCholeskySum_swap23`, `threePointCholeskySum_swap13`, `threePointCholeskySum_one_one_one_eq`, `threePointCholeskySum_one_one_one_nonneg`, `sum_threePointCholeskySum_nonneg`, `card_le_of_threePoint_sdp_c`, `card_le_of_threePoint_sdp`, `kissingNumber_le_of_threePoint_sdp`, `card_le_of_twoPoint_via_threePoint_sdp`, `kissingNumber_eight_le_via_threePoint_sdp`, `card_le_three_of_inner_le_neg_half_via_threePoint_sdp`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Bachoc & Vallentin 2008](https://doi.org/10.1090/s0894-0347-07-00589-9), *New upper bounds for kissing numbers from semidefinite programming*; [Mittelmann & Vallentin 2010](https://doi.org/10.1080/10586458.2010.10129070), *High-Accuracy Semidefinite Programming Bounds for Kissing Numbers*; [Caluza Machado & de Oliveira Filho 2018](https://doi.org/10.1080/10586458.2017.1286273), *Improving the Semidefinite Programming Bound for the Kissing Number by Exploiting Polynomial Symmetry*


### Ollerenshaw's Cylinder Critical Determinant

`PaperLib.Geometry.SpherePacking.ThueCylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/ThueCylinder.lean) · 11 public theorems · 4 definitions · 659 lines

Determination of the critical determinant `√3 / 2` of the open unit circular cylinder `C₃ = {(u₀, u₁, u₂) ∈ ℝ³ | u₀² + u₁² < 1 ∧ |u₂| < 1}`, together with the rescaled elliptical-cylinder theorem, the extremal `A₂ ⊕ ℤ` witness realizing `|det| = √3 / 2`, and a diagonal non-admissible counterexample.

**Main declarations**

- **Cylinder admissibility**: `EuclideanGeometry.openUnitCylinder3D`, `EuclideanGeometry.openUnitCylinder3D_def`, `EuclideanGeometry.mem_openUnitCylinder3D_iff`, `EuclideanGeometry.AvoidsOpenUnitCylinder3D`, `EuclideanGeometry.avoidsOpenUnitCylinder3D_def`, `EuclideanGeometry.avoidsOpenUnitCylinder3D_iff`.
- **Nonsingularity and critical determinant**: `EuclideanGeometry.det_ne_zero_of_avoidsOpenUnitCylinder3D`, `EuclideanGeometry.sqrt_three_div_two_le_abs_det_of_avoidsOpenUnitCylinder3D`, `EuclideanGeometry.exists_nonzero_mem_ellipticalCylinder_of_det_lt`.
- **Extremal witness and counterexample**: `EuclideanGeometry.cylLatticeMatrix`, `EuclideanGeometry.cylLatticeMatrix_def`, `EuclideanGeometry.abs_det_cylLatticeMatrix`, `EuclideanGeometry.avoidsOpenUnitCylinder3D_cylLatticeMatrix`, `EuclideanGeometry.not_avoidsOpenUnitCylinder3D_halfDiag`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Chalk & Rogers 1948](https://doi.org/10.1112/jlms/s1-23.3.178), *The Critical Determinant of a Convex Cylinder*; [Chalk & Rogers 1949](https://doi.org/10.1112/jlms/s1-24.3.240-s), *The Critical Determinant of a Convex Cylinder*; [Fejes Tóth 1942](https://doi.org/10.1007/bf01180035), *Über die dichteste Kugellagerung*


### Truncated Planar Voronoi Cells and Thue's Lattice Packing Bound

`PaperLib.Geometry.SpherePacking.TruncatedVoronoi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/TruncatedVoronoi.lean) · 8 public theorems · 2 definitions · 1,118 lines

Truncated planar Voronoi cells at circumradius `1 / √3`, Thue's single-cell area lower bound `√3 / 2` via three-sphere interstitial rigidity (`InterstitialHole`) and polar integration, finite box counting for `1`-separated planar point sets, and the exact two-dimensional lattice sphere-packing density `Δ_{\mathrm{lat}}(2) = π / (2√3)`.

**Main declarations**

- **Truncated planar Voronoi cells**: `EuclideanGeometry.truncatedVoronoiCell`, `EuclideanGeometry.truncatedVoronoiCell_def`, `EuclideanGeometry.mem_truncatedVoronoiCell_iff`, `EuclideanGeometry.isOpen_truncatedVoronoiCell`, `EuclideanGeometry.pairwiseDisjoint_truncatedVoronoiCell`, `EuclideanGeometry.truncatedVoronoiCell_subset_box`, `EuclideanGeometry.measure_real_truncatedVoronoiCell_ge`.
- **Planar box counting and lattice density**: `EuclideanGeometry.ncard_le_of_isSeparated_subset_box`, `EuclideanGeometry.latticePackingDensity_two_eq`.

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Fejes Tóth 1942](https://doi.org/10.1007/bf01180035), *Über die dichteste Kugellagerung*; [Oler 1961](https://doi.org/10.1007/bf02559533), *An inequality in the geometry of numbers*


### Volumetric Bounds for Euclidean Sphere Packings

`PaperLib.Geometry.SpherePacking.VolumetricBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/VolumetricBounds.lean) · 11 public theorems · 0 definitions · 436 lines

Volumetric upper and lower bounds for equal-radius sphere packings inside closed metric balls in finite-dimensional real normed spaces equipped with an additive Haar measure (in particular, `EuclideanSpace ℝ (Fin n)`), phrased in terms of `EuclideanGeometry.IsSpherePacking`.

**Main declarations**

- `IsSpherePacking.card_mul_rpow_le`, `IsSpherePacking.finite_of_subset_closedBall`, `IsSpherePacking.ncard_mul_rpow_le`: volumetric upper bound `|S| * r ^ finrank ℝ E ≤ (R + r) ^ finrank ℝ E` for packings inside a closed ball of radius `R`.
- `IsSpherePacking.card_le_two_mul_div`, `IsSpherePacking.ncard_le_two_mul_div`: ratio upper bound `|S| ≤ (2 * R / r) ^ finrank ℝ E` when `r ≤ R`.
- `card_mul_rpow_le_of_pairwise_dist`, `card_le_two_mul_div_of_pairwise_dist`: indexed `Fin N → E` corollaries.
- `exists_spherePacking_closedBall_lower_bound`, `exists_spherePacking_fin_closedBall_lower_bound`: Gilbert–Varshamov-type volumetric lower bound via maximal packings inside a closed ball, yielding `1 ≤ |S|` and `(R_in / (2 * r)) ^ finrank ℝ E ≤ |S|`.
- `exists_spherePacking_closedBall_real_sharp`, `exists_spherePacking_closedBall_fin_two`: explicit non-degenerate witnesses in `ℝ` (sharpness of the `(R + r) ^ d` bound) and `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Rogers 1958](https://doi.org/10.1112/plms/s3-8.4.609), *The Packing of Equal Spheres*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Welch–Gerzon Frame Bounds, Rankin's Obtuse Code Bounds, and Antipodal Cap Packings

`PaperLib.Geometry.SpherePacking.WelchRankin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpherePacking/WelchRankin.lean) · 54 public theorems · 7 definitions · 1,476 lines

Flags: 2 formalization caveats

This module develops mutual coherence, cone-constrained unit-vector interference, and classical packing and covering inequalities on real unit spheres under standard Lean axioms:

1. **Mutual coherence, cone interference, and `ε`-capacity**: junk-free off-diagonal maximum `InnerProductGeometry.mutualCoherence`, unit configurations `InnerProductGeometry.IsUnitConeConfig`, infimal cone coherence `InnerProductGeometry.coneMutualCoherence` with compactness attainment, and `ℕ∞`-valued `ε`-capacity `InnerProductGeometry.coneEpsCapacity`.
2. **Real Welch bound, equiangular tight frames, and Gerzon's bound**: the first Welch sum bound and real Welch bound `InnerProductGeometry.welch_bound_real`, cone coherence and nonnegative-orthant corollaries, inverted Welch ceilings, `InnerProductGeometry.welch_eq_iff_isRealETF` via `InnerProductGeometry.IsRealETF` (`dim E ≥ 2`), and Gerzon's bound `T ≤ d * (d + 1) / 2`.
3. **Rankin's obtuse spherical-code bounds and Lorentz extreme-ray wall**: Rankin's quantitative sum bound `N ≤ 1 + 1 / α`, strict obtuse bound `N ≤ D + 1`, nonpositive bound `N ≤ 2 * D`, and Lorentz extreme-ray cardinality wall `min d (1 + 1 / (1 - 2 * ε))` for `ε < 1 / 2`.
4. **One-sided spherical-cap measure bound and maximal antipodal packing**: Beta-tail comparison `(uniformSphereMeasure E (closedSphericalCap e a)).toReal ≤ (1/2) * (1 - a^2)^((p - 1)/2)` for `p = dim E ≥ 2` and `a ∈ [0, 1]`, plus antipodal codes of size `(1 - ε) ^ (-(p - 1) / 2)`.
5. **Mercedes-Benz frame and sharpness witnesses**: the `3`-vector `120°` frame in `ℝ²` saturating the Welch, ETF, Gerzon, Rankin, and Lorentz bounds, and `dim E = 1` sharpness for Welch equality.

**Public declarations** (extracted from source; the module docstring lists none)

`mutualCoherence`, `mutualCoherence_def`, `mutualCoherence_of_le_one`, `mutualCoherence_nonneg`, `abs_inner_le_mutualCoherence`, `inner_le_mutualCoherence`, `mutualCoherence_le_iff`, `exists_ne_abs_inner_eq_mutualCoherence`, `mutualCoherence_comp_linearIsometry`, `mutualCoherence_comp_injective`, `isSphericalCode_arccos_of_mutualCoherence_le`, `continuous_mutualCoherence`, `IsUnitConeConfig`, `isUnitConeConfig_def`, `isUnitConeConfig_iff`, `IsUnitConeConfig.mem`, `IsUnitConeConfig.norm_eq_one`, `coneMutualCoherence`, `coneMutualCoherence_def`, `coneMutualCoherence_nonneg`, `coneMutualCoherence_le_of_isUnitConeConfig`, `isCompact_setOf_isUnitConeConfig`, `exists_isUnitConeConfig_mutualCoherence_eq`, `exists_isUnitConeConfig_mutualCoherence_le_iff`, `coneEpsCapacity`, `coneEpsCapacity_def`, `bddAbove_isUnitConeConfig_mutualCoherence_le`, `coneEpsCapacity_lt_top`, `coneEpsCapacity_eq_top_of_one_le`, `le_coneEpsCapacity_iff_coneMutualCoherence_le`, `IsRealEquiangular`, `isRealEquiangular_def`, `isRealEquiangular_iff`, `IsRealETF`, `isRealETF_def`, `isRealETF_iff`, `IsRealETF.isRealEquiangular`, `IsRealETF.sum_inner_smul_eq`, `welch_sum_sq_bound_real`, `welch_bound_real` …

**Sources**: [Casazza & Kutyniok 2013](https://doi.org/10.1007/978-0-8176-8373-3), *Finite Frames*; [Christensen 2008](https://doi.org/10.1007/978-0-8176-4678-3), *Frames and Bases*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals*; [Rankin 1955](https://doi.org/10.1017/s2040618500033219), *The Closest Packing of Spherical Caps in n Dimensions*; [Donoho & Elad 2003](https://doi.org/10.1073/pnas.0437847100), *Optimally sparse representation in general (nonorthogonal) dictionaries via ℓ1 minimization*; [Sustik, Tropp, Dhillon & Heath 2007](https://doi.org/10.1016/j.laa.2007.05.043), *On the existence of equiangular tight frames*


