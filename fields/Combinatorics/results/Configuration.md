# Configuration

Area `PaperLib.Combinatorics.Configuration` of DeepMind's PaperLib: 45 modules, 1,424 public theorems, 394 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineDilatation` | 32 | Affine Dilatations, Translations, and Coordinatization Algebra |
| `AffinePlane` | 99 | Combinatorial Affine Planes, Parallelism, and Projective Completion |
| `BezoutLines` | 12 | Affine Lines on Real Algebraic Curves and Surfaces |
| `BlockDesign` | 91 | Block Designs, Incidence Matrices, Fisher's Inequality, and Symmetric Designs |
| `BorsukUlam` | 1 | Ky Fan's Lemma, Tucker's Lemma, and the Borsuk–Ulam Theorem |
| `ChamberIncidence` | 29 | Chamber Complex Incidence Realizations in Affine Planes |
| `CyclicPlane` | 49 | Cyclic Projective Planes, Polarities, and Singer's Planar Difference Set Theorem |
| `Desargues` | 62 | Collinearity, Projective Collineations, and Desargues' Theorem |
| `DesarguesCoordinatization` | 18 | Desarguesian Coordinatization and Pappian Commutativity |
| `DesarguesHomothety` | 2 | Homotheties in Desarguesian Affine Planes |
| `DesarguesPlane` | 26 | Desarguesian and Pappian Affine Planes, Geometric Line Operations, and Skew-Field Axioms |
| `DesarguesTranslation` | 2 | Translations in Desarguesian Affine Planes |
| `DesignMatrixRank` | 5 | Design-Matrix Rank Bounds, Line-Triple Packings, and Complex Embeddings |
| `DistinctDistances` | 38 | Planar Distinct Distances and the Guth–Katz Theorem |
| `ElekesSharir` | 18 | The Elekes–Sharir Reduction for Planar Distinct Distances |
| `EllipticSemiplane` | 25 | Elliptic Semiplanes via Flagless Point–Line Deletion from Projective Planes |
| `FlecnodeJets` | 24 | Surface Jets, Analytic Implicit Graphs, and the Flat-Point Lemma |
| `GeneralizedHexagon` | 57 | Generalized Hexagons, Distance-Six Counting, and Thin Realization |
| `HermitianUnital` | 65 | O'Nan Configurations, $s$-Fans, and Classical Hermitian Unitals |
| `HermitianUnitalResolvable` | 26 | Parallel-Class Resolutions of Classical Hermitian Unitals |
| `IncidenceStructure` | 75 | Incidence Types, Incidence-Free Pairs, Maximal Arcs, and Polarity Graphs |
| `LeftAffinePlane` | 12 | Left-Affine Coordinate Planes over Arbitrary Division Rings |
| `LeviGraph` | 67 | Levi Incidence Graphs, Bipartite Girth, Moore Bound, and Tutte's Cage Characterization |
| `LineIncidences3D` | 1 | Guth–Katz 3D Line-Incidence Bound (`k`-Rich Points Theorem) |
| `LocallyCorrectableRank` | 2 | Characteristic-Zero Rank Bounds for Locally Correctable Code Configurations |
| `MOLS` | 78 | Projective Completion–Deletion Equivalences and Mutually Orthogonal Latin Squares |
| `MoultonPlane` | 12 | The Moulton Non-Desarguesian Affine Plane |
| `Net` | 67 | Combinatorial `k`-Nets, MOLS Equivalence, Binary Incidence Rank, and `4`-Net Relations |
| `Oval` | 43 | Ovals (Arcs), Tangent and Secant Lines, and the Bose–Qvist Bound |
| `Polarity` | 42 | Baer Polarity Theory for Finite Projective Planes |
| `PolynomialPartitioning` | 6 | Discrete & Polynomial Ham Sandwich, Polynomial Partitioning, and Line–Cell Bounds |
| `PrimePowerConjecture` | 16 | The Prime Power Conjecture for Finite Projective Planes |
| `ProjectiveArcExtension` | 3 | Extension of `p`-Arcs and Parabola Characterization of Line Families in `PG(2, p)` |
| `ProjectivePolarity` | 29 | Projective Polarity Graphs and Higher-Dimensional Vinh Point–Hyperplane Incidence Bounds |
| `ProjectiveQuadric` | 24 | Projective Conics and Line-Intersection Multiplicities |
| `ProjectiveRealization` | 39 | Self-Dual Configurations and Projective Plane Realizations over Fields |
| `QuadricRulings` | 3 | Classification and Ruling Families of Doubly-Ruled Quadric Surfaces in `ℝ³` |
| `SegreConic` | 12 | Projective Arcs, Segre's Lemma of Tangents, and Segre's Theorem in `PG(2, p)` |
| `SurfaceDecomposition` | 9 | Square-Free Irreducible Surface Decomposition and Line Distribution in `ℝ³` |
| `SurfaceLines` | 1 | Double-Flecnode Surfaces of Degree at Least 3 |
| `SylvesterGallai` | 16 | Robust Linear Sylvester–Gallai and Locally Correctable Code Configurations |
| `SylvesterGallaiRank` | 3 | Characteristic-Zero Rank Bounds for Linear Sylvester–Gallai Configurations |
| `Syntheme` | 47 | Sylvester's Duads, Synthemes, Totals, Cremona--Richmond Polarity, and Tutte's 8-Cage |
| `SzemerediTrotter` | 2 | Szemerédi–Trotter `k`-Rich Points Bound in 2D and 3D |
| `Tactical` | 134 | Partial Linear Configurations, Morphisms, Polarities, and Tactical Regularity |

### Affine Dilatations, Translations, and Coordinatization Algebra

`PaperLib.Combinatorics.Configuration.AffineDilatation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/AffineDilatation.lean) · 32 public theorems · 5 definitions · 691 lines

Develops the group of dilatations of a combinatorial affine plane (`Configuration.AffineDilatation`), its normal subgroup of translations (`Configuration.AffineDilatation.translationSubgroup`), the trace-direction theorem, commutativity of translations under transitivity, rigidity of trace-preserving endomorphisms, and the algebraic deduction of the skew-field axioms (`Configuration.IsSkewFieldOps`) for geometric line arithmetic (`Configuration.AffinePlane.lineAdd` and `Configuration.AffinePlane.lineMul`) from existence of translations and homotheties, under standard Lean axioms.

**Main declarations**

- `Configuration.AffineDilatation`: bijections of an affine plane mapping every joining line to a parallel line, equipped with `EquivLike` and `Group` instances.
- `Configuration.AffineDilatation.mem_parallelThrough_apply`, `Configuration.AffineDilatation.mem_line_of_fix`, `Configuration.AffineDilatation.eq_one_of_fix_two`, `Configuration.AffineDilatation.eq_of_apply_eq_of_ne`: incidence preservation and two-point rigidity for dilatations.
- `Configuration.AffineDilatation.IsTranslation`, `Configuration.AffineDilatation.HasTraceDir`, `Configuration.AffineDilatation.hasTraceDir_of_isTranslation_ne`, `Configuration.AffineDilatation.exists_hasTraceDir_of_isTranslation`: translations and the trace theorem.
- `Configuration.AffineDilatation.translationSubgroup`, `Configuration.AffineDilatation.translationSubgroup_normal`, `Configuration.AffineDilatation.translation_eq_of_apply_eq`, `Configuration.AffineDilatation.translation_comm_of_ne_dir`, `Configuration.AffineDilatation.translation_comm_of_transitive`: normal subgroup structure and commutativity of translations.
- `Configuration.AffineDilatation.IsTracePreserving`, `Configuration.AffineDilatation.isTracePreserving_eq_of_apply_eq`: rigidity of trace-preserving endomorphisms of the translation group.
- `Configuration.AffineDilatation.translation_apply_eq_lineAdd`, `Configuration.AffineDilatation.homothety_apply_eq_lineMul`, `Configuration.AffineDilatation.isSkewFieldOps_of_exists_translation_homothety`: bridges to geometric line arithmetic and deduction of `Configuration.IsSkewFieldOps`.

**Literature-linked results**

- *theorem, exact match* — Proves group structure of dilatations, normality and fixed-point freedom of translations, and uniqueness of dilatations from two-point action. (32 declarations; Hall 1943; Baer 1946)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*


### Combinatorial Affine Planes, Parallelism, and Projective Completion

`PaperLib.Combinatorics.Configuration.AffinePlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/AffinePlane.lean) · 99 public theorems · 29 definitions · 1,330 lines

Combinatorial parallelism, Playfair's axiom, parallel classes (directions), equinumerosity of lines, finite affine order and tactical/Steiner parameters, residual affine planes via projective deletion, projective completion, and coordinate affine planes `(K × K, AffinePlaneLine K)` over fields.

**Main declarations**

- `Configuration.Parallel`, `Configuration.AffinePlane`: parallelism, affine planes, `Configuration.AffinePlane.of_nonempty`, `Configuration.AffinePlane.of_playfair`, `Configuration.AffinePlane.exists_pair_mem_line`, and `Configuration.AffinePlane.lineSet_injective`.
- `Configuration.Direction`, `Configuration.directionOf`, `Configuration.parallelThrough`, `Configuration.linesThroughEquivDirection`, `Configuration.AffinePlane.interPoint`, `Configuration.parallelProjEquiv`, `Configuration.AffinePlane.pointsOnEquiv`, `Configuration.AffinePlane.parallelClassEquivPointsOn`, `Configuration.AffinePlane.pointEquivProd`, `Configuration.AffinePlane.order`, `Configuration.AffinePlane.card_parallelClass_eq`, `Configuration.AffinePlane.order_eq_pointCount`, `Configuration.AffinePlane.instIsSteinerTwoDesign`: directions, transversal and grid coordinatization bijections, equinumerosity of lines, finiteness propagation, and finite affine order (`n ^ 2` points, `n * (n + 1)` lines, Steiner `2`-design `S(2, n, n ^ 2)`).
- `Configuration.ResidualPoint`, `Configuration.ResidualLine`, `Configuration.CompletionPoint`, `Configuration.CompletionLine`, `Configuration.AffinePlaneLine`, `Configuration.residualCoordPlaneIso`, `ProjectivePlane.exists_three_lines_mem`, `card_points_coord_zmodTwo`: projective deletion, completion, and `K × K` over fields.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of parallelism, uniform line and pencil cardinalities n and n + 1, and point count n^2 for finite affine planes of order n. (99 declarations; Hall 1943; Bruck 1951; Bose 1939)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Bruck 1951](https://doi.org/10.4153/cjm-1951-012-7), *Finite Nets, I. Numerical Invariants*; [Bose 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02219.x), *On the Construction of Balanced Incomplete Block Designs*


### Affine Lines on Real Algebraic Curves and Surfaces

`PaperLib.Combinatorics.Configuration.BezoutLines` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/BezoutLines.lean) · 12 public theorems · 7 definitions · 1,341 lines

Establishes the basic algebra and geometry of affine lines in `ℝ^d`, linear and affine coordinate changes on multivariate real polynomials, a 2D line-counting bound for real algebraic curves, a 3D line-counting Bézout theorem via the Sylvester resultant, and an open-patch divisibility criterion for irreducible polynomials in `ℝ[X₀, X₁, X₂]`.

**Main definitions**

- `PaperLib.Configuration.IsAffineLine`: predicate asserting that a subset of `Fin d → ℝ` is a 1-dimensional affine line `{p + t • v | t : ℝ}` with `v ≠ 0`.
- `PaperLib.Configuration.affineCompAlgEquiv`: invertible affine change of coordinates on `MvPolynomial (Fin d) ℝ`.

**Main results**

- `PaperLib.Configuration.IsAffineLine.card_inter_le_one`: two distinct affine lines intersect in at most one point.
- `PaperLib.Configuration.IsAffineLine.card_filter_zeroSet_le_totalDegree`: an affine line not contained in the zero set of a polynomial `F` meets `Z(F)` in at most `F.totalDegree` points.
- `PaperLib.Configuration.card_lines_in_zeroSet_2d_le_totalDegree`: a nonzero polynomial in `ℝ[X₀, X₁]` contains at most `F.totalDegree` affine lines in its zero set.
- `PaperLib.Configuration.card_common_lines_le_mul_totalDegree`: two coprime nonzero polynomials `F, G ∈ ℝ[X₀, X₁, X₂]` share at most `F.totalDegree * G.totalDegree` affine lines in their common zero set.
- `PaperLib.Configuration.dvd_of_vanish_on_graph_ball`: an irreducible polynomial `f ∈ ℝ[X₀, X₁, X₂]` with `∂₂ f ≠ 0` divides any `Q` vanishing together with `f` on a graph `z = φ(x, y)` over a nonempty open ball in `ℝ²`.

**Literature-linked results**

- *theorem, close match* — Proves affine line intersection bounds, affine coordinate invariance, 2D line count, 3D line-counting Bézout theorem, and open-patch divisibility via Sylvester resultants. (12 declarations; Guth & Katz 2015; Guth 2016)

**Sources**: [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Block Designs, Incidence Matrices, Fisher's Inequality, and Symmetric Designs

`PaperLib.Combinatorics.Configuration.BlockDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/BlockDesign.lean) · 91 public theorems · 12 definitions · 1,059 lines

Flags: 1 formalization caveat

Pairwise balanced configurations, `(k, m)`-block designs, Steiner `2`-designs, `0`-`1` incidence matrices, Gram and rank-one perturbation determinants, Fisher's inequality, Ryser's dual design theorem, and Schützenberger's even-`v` theorem on `(P, L)` with `[Membership P L]`.

**Main declarations**

- `Configuration.pairLineCount`, `Configuration.blockInterCount`, `Configuration.IsBlockDesign`, `Configuration.IsPairwiseBalanced`, `Configuration.IsSteinerTwoDesign`, `Configuration.replicationNumber`: design classes, `PartialLinear` bridges, and divisibility.
- `Configuration.incidenceMatrix`, `Configuration.det_smul_one_add_smul_ones`, `Configuration.det_incidenceMatrix_mul_transpose`: incidence matrix, Gram matrix, and determinant.
- `Configuration.IsBlockDesign.card_points_le_card_lines`, `Configuration.instIsSteinerTwoDesignFinsetCardTwo`: Fisher's inequality and `S(2, 2, 4)`.
- `Configuration.IsBlockDesign.dual_of_card_eq`, `Configuration.IsBlockDesign.isSquare_sub_of_even_card`, `Configuration.not_isBlockDesign_twentyTwo_seven_two`, `Configuration.ProjectivePlane.instIsSteinerTwoDesign`, `Configuration.FanoComplLine`: Ryser's and Schützenberger's theorems, `(22, 7, 2)` nonexistence, projective plane and `(7, 4, 2)` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves standard parameter identities vr = bk and r(k - 1) = lambda(v - 1), incidence-matrix Gram equations, and Fisher's inequality b >= v. (91 declarations; Bose 1939; Wilson 1990; Bruck & Ryser 1949)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Anderson 1997](https://doi.org/10.1093/oso/9780198500292.001.0001), *Combinatorial Designs and Tournaments*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Bose 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02219.x), *On the Construction of Balanced Incomplete Block Designs*; [Wilson 1990](https://doi.org/10.1016/s0195-6698(13)80046-7), *A Diagonal Form for the Incidence Matrices of t-Subsets vs. k-Subsets*; [Bruck & Ryser 1949](https://doi.org/10.4153/cjm-1949-009-2), *The Nonexistence of Certain Finite Projective Planes*


### Ky Fan's Lemma, Tucker's Lemma, and the Borsuk–Ulam Theorem

`PaperLib.Combinatorics.Configuration.BorsukUlam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/BorsukUlam.lean) · 1 public theorems · 16 definitions · 1,498 lines

Constructs the Kuhn–octahedral triangulation of $\partial [-m, m]^{n+1}$, proves the exact pseudomanifold pivoting count ($1$ on the equator, $2$ off the equator) on the upper hemisphere, proves Ky Fan's lemma by induction on $n$ via double counting mod $2$, deduces Tucker's lemma, and proves the Borsuk–Ulam theorem on the $\ell^\infty$ unit sphere under standard Lean axioms.

**Main definitions**

- No new public definitions are introduced; `PaperLib.Configuration.borsuk_ulam` uses standard Mathlib terms (`Continuous`, `Norm`, `Fin`, `ℝ`).

**Main results**

- `PaperLib.Configuration.borsuk_ulam`: every continuous map $f : \mathbb{R}^{n+1} \to \mathbb{R}^n$ that is odd on the $\ell^\infty$ unit sphere $\{x : \|x\| = 1\}$ has a zero on that sphere.

**Literature-linked results**

- *theorem, exact match* — Proves the Borsuk-Ulam theorem in all dimensions n >= 0 under standard Lean axioms via Ky Fan's lemma and Tucker's lemma. (1 declaration; Borsuk 1933; Fan 1952)

**Sources**: [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*; [Fan 1952](https://doi.org/10.2307/1969651), *A generalization of Tucker's combinatorial lemma with topological applications*


### Chamber Complex Incidence Realizations in Affine Planes

`PaperLib.Combinatorics.Configuration.ChamberIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/ChamberIncidence.lean) · 29 public theorems · 3 definitions · 403 lines

Flags: 1 formalization caveat

This module associates geometric edge lines in a combinatorial affine plane (`Configuration.AffinePlane`) to 2-dimensional Delaney–Dress chamber complexes (`ChamberComplex`) equipped with a vertex assignment `v : D → P`.

**Main definitions**

- `PaperLib.Combinatorics.Configuration.chamberEdgeLine`: the affine line `Configuration.lineOf L (hv d)` joining `v d` and `v (C.s₀ d)` (unfolded by `chamberEdgeLine_def`).
- `PaperLib.Combinatorics.Configuration.polyVertex`: canonical vertex map `ZMod n × Bool → P` along a closed polygon `γ : ZMod n → P` (unfolded by `polyVertex_def`, `polyVertex_true`, `polyVertex_false`).
- `PaperLib.Combinatorics.Configuration.pentagonCoord`: a convex coordinate pentagon in `ℚ × ℚ` (unfolded by `pentagonCoord_def`).

**Main results**

- **Incidence and involution invariance**: `mem_chamberEdgeLine_self`, `mem_chamberEdgeLine_s₀`, `eq_chamberEdgeLine`, `chamberEdgeLine_eq_iff`, `chamberEdgeLine_s₀`, `chamberEdgeLine_s₁_s₁`, `chamberEdgeLine_s₂_s₂`, `chamberEdgeLine_s₂`, `chamberEdgeLine_s₀_s₂`, `chamberEdgeLine_const_on_edgeOrbit`, and `mem_chamberEdgeLine_of_mem_edgeOrbit`.
- **Non-parallel corners and functoriality**: `chamberEdgeLine_not_parallel_of_s₁_triangle`, `notMem_chamberEdgeLine_of_noncollinear`, `interPoint_chamberEdgeLine_s₁`, `chamberEdgeLine_iso`, and `chamberEdgeLine_chamberEquiv`.
- **Polygonal realizations and coordinate pentagon**: `polyVertex_polyS₁`, `polyVertex_ne_polyS₀`, `chamberEdgeLine_polygonChamberComplex_false`, `chamberEdgeLine_polygonChamberComplex_true`, `chamberEdgeLine_mirrorPolygonChamberComplex_const_on_edgeOrbit`, `pentagonCoord_ne_succ`, `pentagonCoord_triple_noncollinear`, and `pentagonCoord_interPoint_s₁`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.Combinatorics.Configuration.ChamberIncidence`: Incidence-plane edge lines of 2-dimensional chamber complexes, orbit constancy across chamber involutions, isomorphism equivariance, and noncollinear realizations of polygonal and pentagonal complexes. (29 declarations; Hartshorne 2000; Buekenhout & Cohen 2013; Dress & Huson 1987)

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Buekenhout & Cohen 2013](https://doi.org/10.1007/978-3-642-34453-4), *Diagram Geometry: Related to Classical Groups and Buildings*; [Dress & Huson 1987](https://doi.org/10.1007/bf00181602), *On tilings of the plane*


### Cyclic Projective Planes, Polarities, and Singer's Planar Difference Set Theorem

`PaperLib.Combinatorics.Configuration.CyclicPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/CyclicPlane.lean) · 49 public theorems · 11 definitions · 1,004 lines

Cyclic projective planes over `ZMod v`, their equivalence with planar `(q ^ 2 + q + 1, q + 1, 1)` difference sets and isomorphism with right-translate developments, the canonical involutive polarity `p ↦ ⟨-p⟩` and its `(q + 1)`-element absolute locus, the Hall–Singer third-order linear recurrence over finite fields, and Singer's planar difference set and cyclic projective plane theorems for prime-power orders `q`.

**Main declarations**

- `Configuration.CyclicLine.projectivePlaneOfIsDifferenceSet`, `Configuration.CyclicLine.order_eq_of_isDifferenceSet`, `Configuration.CyclicLine.isDifferenceSet_of_projectivePlane`, `Configuration.CyclicLine.nonempty_projectivePlane_iff`: cyclic projective plane equivalence with planar `(q ^ 2 + q + 1, q + 1, 1)`-difference sets (`2 ≤ q`).
- `Configuration.CyclicLine.isoDifferenceSetDevelopment`, `Finset.IsDifferenceSet.projectivePlaneDifferenceSetDevelopment`, `Finset.IsDifferenceSet.order_differenceSetDevelopment_eq`: isomorphism with `D.differenceSetDevelopment` and transported `ProjectivePlane` of order `q`.
- `Configuration.cyclicPolarity`, `Configuration.isPolarity_cyclicPolarity`, `Configuration.isAbsolutePoint_cyclicPolarity_iff`, `Configuration.isAbsoluteLine_cyclicPolarity_iff`, `Configuration.cyclicPolarityAbsolutePointEquiv`, `Configuration.card_absolutePoints_cyclicPolarity`, `Configuration.card_absolutePoints_cyclicPolarity_of_projectivePlane`: canonical involutive polarity on `(ZMod n, CyclicLine n D)` and absolute-point bijection with `D` for odd `n`.
- `FiniteField.singerRecurrence`, `FiniteField.singerRecurrence_eq_apply_pow`, `FiniteField.exists_irreducible_monic_cubic`, `FiniteField.exists_singerRecurrence_isDifferenceSet`: Hall–Singer third-order recurrence, irreducible monic cubics over finite fields, and periodic recurrence zero-set difference sets.
- `Finset.exists_isDifferenceSet_planar_of_isPrimePow`, `Finset.exists_isDifferenceSet_planar_zero`, `Finset.exists_isDifferenceSet_planar_one`, `Configuration.exists_cyclicProjectivePlane_of_isPrimePow`, `Configuration.singerThirteenDiffSet`, `Configuration.not_isDifferenceSet_zero_one_two_three_zmod_thirteen`: Singer's planar difference set theorem, prime-power cyclic projective planes, `q = 0, 1`, and `ZMod 13` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Singer's correspondence between planar (q^2 + q + 1, q + 1, 1)-difference sets and finite projective planes of order q with regular cyclic collineation groups. (49 declarations; Singer 1938; Hall 1943; Bruck & Ryser 1949)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Singer 1938](https://doi.org/10.1090/s0002-9947-1938-1501951-4), *A theorem in finite projective geometry and some applications to number theory*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Bruck & Ryser 1949](https://doi.org/10.4153/cjm-1949-009-2), *The Nonexistence of Certain Finite Projective Planes*


### Collinearity, Projective Collineations, and Desargues' Theorem

`PaperLib.Combinatorics.Configuration.Desargues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/Desargues.lean) · 62 public theorems · 15 definitions · 1,029 lines

This module develops collinearity, triangles, and triangle perspectivity for abstract point-line configurations `(P, L)` with `[Membership P L]`, and establishes matrix collineations, finite order and point/line counts, the determinant criterion for collinearity, equivalence with `Projectivization.IsCollinear`, and Desargues' theorem in the coordinate projective plane `PG₂(K) = (ℙ K (Fin 3 → K), ℙ K (Fin 3 → K))` over any field `K`.

**Main declarations**

- `Configuration.CollinearTriple`, `Configuration.IsTriangle`, `Configuration.InPerspectiveFromPoint`, `Configuration.InPerspective`: abstract collinearity, triangles, and perspectivity from a point, with `_def`/`_iff` APIs, symmetry lemmas, and `Configuration.Iso` transfer.
- `Configuration.ofField.collineationOfMatrix`: projective collineation induced by `GL (Fin 3) K` acting contragrediently on lines via `(A⁻¹)ᵀ`.
- `Configuration.ofField.order_eq_card`, `Configuration.ofField.card_points_eq`, `Configuration.ofField.lineCount_eq`, `Configuration.ofField.pointCount_eq`: finite projective order `|K|`, point count `|K|² + |K| + 1`, and point/line degrees `|K| + 1` on `PG₂(K)`.
- `Configuration.ofField.collinearTriple_mk_iff_det_eq_zero`, `Configuration.ofField.collinearTriple_iff_det_rep_eq_zero`, `Configuration.ofField.isTriangle_mk_iff_det_ne_zero`, `Configuration.ofField.collinearTriple_iff_projectivization_isCollinear`: determinant and projective subspace characterizations of collinearity and triangles in `PG₂(K)`.
- `Configuration.ofField.desargues`, `Configuration.ofField.desargues_exists`, `Configuration.ofField.desargues_mkPoint`: Desargues' theorem in `PG₂(K)` over an arbitrary field `K`, together with `Configuration.ofField.desargues_witness_of_two_ne_zero`, `Configuration.ofField.desargues_witness_rat`, and `Configuration.ofField.isTriangle_stdBasis`.

**Literature-linked results**

- *theorem, exact match* — Proves duality of Desargues's theorem, satisfaction in projective planes PG(2, K) over division rings, and equivalence of central and axial perspectivity. (62 declarations; Hall 1943; Coxeter 1950; Moulton 1902)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Coxeter 1950](https://doi.org/10.1090/s0002-9904-1950-09407-5), *Self-dual configurations and regular graphs*; [Moulton 1902](https://doi.org/10.1090/s0002-9947-1902-1500595-3), *A Simple Non-Desarguesian Plane Geometry*


### Desarguesian Coordinatization and Pappian Commutativity

`PaperLib.Combinatorics.Configuration.DesarguesCoordinatization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/DesarguesCoordinatization.lean) · 18 public theorems · 2 definitions · 552 lines

Establishes the algebraic structure of geometric addition and multiplication on a line `ℓ^{OI}` in combinatorial Desarguesian and Pappian affine planes (`Configuration.AffinePlane`), together with standard Lean axioms base cases and hypothesis-sharpness witnesses.

**Main declarations**

- `Configuration.AffinePlane.lineAdd_zero_left`, `Configuration.AffinePlane.lineAdd_zero_right`, `Configuration.AffinePlane.lineMul_zero_left`, `Configuration.AffinePlane.lineMul_zero_right`, `Configuration.AffinePlane.lineMul_one_left`, `Configuration.AffinePlane.lineMul_one_right`: unit and absorbing laws for geometric line arithmetic in any affine plane.
- `Configuration.pappus_lineMul_comm`: standard Lean axioms proof from Pappus's axiom (`Configuration.IsPappian`) that geometric line multiplication `lineMul` is commutative.
- `Configuration.desargues_lineIsSkewFieldOps`: standard Lean axioms theorem stating that in any Desarguesian affine plane (`Configuration.IsDesarguesian`), `(lineZero, lineOne, lineAdd, lineMul)` on `AffinePlane.LinePoint (lineOf L hOI)` satisfies `Configuration.IsSkewFieldOps`.
- `Configuration.desarguesDivisionRing`, `Configuration.pappusField`: `DivisionRing` and `Field` structures on `AffinePlane.LinePoint (lineOf L hOI)`.
- `Configuration.quaternion_noncomm_desargues_line`, `Configuration.not_isSkewFieldOps_without_desargues`: standard Lean axioms noncommutative base case over `Quaternion ℝ` (non-Pappian Desarguesian plane) and hypothesis-sharpness witness from the Moulton plane (`Configuration.MoultonLine`).

**Literature-linked results**

- *theorem, exact match* — Proves the fundamental coordinatization theorem identifying every Desarguesian projective/affine plane with the plane over a skew field (division ring). (18 declarations; Hall 1943; Baer 1946)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*


### Homotheties in Desarguesian Affine Planes

`PaperLib.Combinatorics.Configuration.DesarguesHomothety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/DesarguesHomothety.lean) · 2 public theorems · 3 definitions · 580 lines

Proves the existence and uniqueness of homotheties (dilatations fixing a center `O` and sending a point `p ≠ O` to a prescribed collinear point `q ≠ O`) in any Desarguesian combinatorial affine plane (`Configuration.IsDesarguesian`), following Artin's geometric construction, under standard Lean axioms.

**Main declarations**

- `Configuration.exists_homothety`: in a Desarguesian affine plane, given distinct points `O ≠ p` and `O ≠ q` with `q ∈ lineOf L hOp`, there exists an affine dilatation `δ` with `δ O = O` and `δ p = q`.
- `Configuration.existsUnique_homothety`: uniqueness of such a homothety, combining `Configuration.exists_homothety` with two-point rigidity (`Configuration.AffineDilatation.eq_of_apply_eq_of_ne`).

**Literature-linked results**

- *theorem, exact match* — Proves transitive existence of central homotheties on collinear triples in Desarguesian affine planes. (2 declarations; Hall 1943; Baer 1946)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*


### Desarguesian and Pappian Affine Planes, Geometric Line Operations, and Skew-Field Axioms

`PaperLib.Combinatorics.Configuration.DesarguesPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/DesarguesPlane.lean) · 26 public theorems · 12 definitions · 526 lines

Defines Desargues' axiom (`Configuration.IsDesarguesian`) and Pappus's axiom (`Configuration.IsPappian`) on combinatorial affine planes (`Configuration.AffinePlane`), the geometric point-addition and point-multiplication constructions (`Configuration.AffinePlane.lineAdd` and `Configuration.AffinePlane.lineMul`) on a distinguished line `ℓ^{OI}`, and the skew-field axioms predicate `Configuration.IsSkewFieldOps` together with constructors for `DivisionRing` and `Field`.

**Main declarations**

- `Configuration.lineOf`, `Configuration.mem_lineOf_left`, `Configuration.mem_lineOf_right`, `Configuration.eq_lineOf`, `Configuration.not_parallel_of_mem_of_notMem`: joining lines and non-parallelism helpers for `Configuration.AffinePlane`.
- `Configuration.IsDesarguesConfig`, `Configuration.IsDesarguesian`, `Configuration.IsPappian`: affine Desargues configuration, Desargues' axiom (parallel and concurrent forms), and affine Pappus's axiom.
- `Configuration.AffinePlane.LinePoint`, `Configuration.AffinePlane.lineZero`, `Configuration.AffinePlane.lineOne`, `Configuration.AffinePlane.lineAdd`, `Configuration.AffinePlane.lineMul`: points on a line and geometric line addition and multiplication.
- `Configuration.IsSkewFieldOps`, `Configuration.IsSkewFieldOps.toDivisionRing`, `Configuration.IsSkewFieldOps.toField`: division-ring axioms on `(α, zero, one, add, mul)` and induced `DivisionRing` / `Field` instances.

**Literature-linked results**

- *theorem, exact match* — Establishes the equivalence between projective Desarguesianity and transitivity of affine translations and homotheties. (26 declarations; Hall 1943; Baer 1946)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*


### Translations in Desarguesian Affine Planes

`PaperLib.Combinatorics.Configuration.DesarguesTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/DesarguesTranslation.lean) · 2 public theorems · 3 definitions · 557 lines

Proves the existence and uniqueness of translations sending any point `p` to any point `q` in a Desarguesian combinatorial affine plane (`Configuration.AffinePlane`, `Configuration.IsDesarguesian`), following Artin's geometric construction, under standard Lean axioms.

**Main declarations**

- `Configuration.exists_translation`: in a Desarguesian affine plane, for any two points `p` and `q` there exists a translation `τ : AffineDilatation P L` sending `p` to `q`.
- `Configuration.existsUnique_translation`: in a Desarguesian affine plane, for any two points `p` and `q` there exists a unique translation `τ : AffineDilatation P L` sending `p` to `q`.

**Literature-linked results**

- *theorem, exact match* — Proves transitivity and commutativity of the translation group in affine planes satisfying the Desarguesian translation axiom. (2 declarations; Hall 1943; Baer 1946)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*


### Design-Matrix Rank Bounds, Line-Triple Packings, and Complex Embeddings

`PaperLib.Combinatorics.Configuration.DesignMatrixRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/DesignMatrixRank.lean) · 5 public theorems · 0 definitions · 1,075 lines

This module proves the characteristic-zero design-matrix rank bound of Dvir, Saraf, and Wigderson (2014) in both its general non-uniform scaling-weight form and its classical `(q, k, t)`-design matrix form, together with two supporting tools used for linear Sylvester–Gallai and locally correctable code rank bounds:

- an explicit low-codegree triple system on any finite set of size `ℓ ≥ 3` with pair codegree at most `2` and vertex degrees at least `max ((ℓ - 1) / 2, ℓ / 3)`; and
- a Lefschetz-type embedding showing that every finite subset of a field of characteristic zero lies inside a subfield admitting a ring homomorphism into `ℂ`.

**Main results**

- `PaperLib.Configuration.card_sub_rank_le_of_scaling_weights`: for a complex matrix `A` and a support-matched nonnegative column-stochastic matrix `Q` with row sparsity `≤ q` and column-pair codegree `≤ t`, `card κ - A.rank ≤ t * ((q - 1) / q) * ∑ i, (∑ j, Q i j) ^ 2`.
- `PaperLib.Configuration.card_sub_rank_le_four_mul_sum_sq_of_three_sparse`: specialized `q = 3, t = 2` bound `card κ - A.rank ≤ 4 * ∑ j, ∑ i, Q i j ^ 2`.
- `PaperLib.Configuration.rank_ge_of_designMatrix`: Dvir–Saraf–Wigderson linear rank bound `card κ - (q - 1) * t * card κ / k ≤ A.rank` for `(q, k, t)`-design matrices over `ℂ`.
- `PaperLib.Configuration.exists_lineTriples_of_three_le`: explicit triple system on any finite set of size `ℓ ≥ 3` with pair codegree `≤ 2` and vertex degree `≥ max ((ℓ - 1) / 2, ℓ / 3)`.
- `PaperLib.Configuration.exists_subfield_ringHom_complex`: every finite subset of a field of characteristic zero lies in a subfield embedding into `ℂ`.

**Sources**: [Faou, Gauckler & Lubich 2014](https://doi.org/10.1017/fms.2014.4), *PLANE WAVE STABILITY OF THE SPLIT-STEP FOURIER METHOD FOR THE NONLINEAR SCHRÖDINGER EQUATION*; [Barak, Dvir, Yehudayoff & Wigderson 2011](https://doi.org/10.1145/1993636.1993705), *Rank bounds for design matrices with applications to combinatorial geometry and locally correctable codes*


### Planar Distinct Distances and the Guth–Katz Theorem

`PaperLib.Combinatorics.Configuration.DistinctDistances` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/DistinctDistances.lean) · 38 public theorems · 2 definitions · 740 lines

Establishes the pairwise distance set `PaperLib.Configuration.distSet` and off-diagonal distinct distance set `PaperLib.Configuration.distinctDistances` on any `[Dist α]`, develops their combinatorial, metric, and isometry invariance API, proves exact and linear lower bounds for base cases and collinear point configurations together with singleton and pseudometric sharpness counterexamples, and proves the Guth–Katz planar distinct distances theorem (2015) `PaperLib.Configuration.guth_katz_distinctDistances` together with its corollaries under standard Lean axioms via the Elekes–Sharir reduction and the 3D `k`-rich points bound.

**Main definitions**

- `PaperLib.Configuration.distSet`: full pairwise distance set $\{d(x, y) : x, y \in P\}$.
- `PaperLib.Configuration.distinctDistances`: off-diagonal distinct distance set $\{d(x, y) : x, y \in P,\, x \neq y\}$.

**Main results**

- **Combinatorial, metric, and isometry API**: `PaperLib.Configuration.distSet_def`, `PaperLib.Configuration.distinctDistances_def`, `PaperLib.Configuration.mem_distSet_iff`, `PaperLib.Configuration.mem_distinctDistances_iff`, `PaperLib.Configuration.dist_mem_distSet`, `PaperLib.Configuration.dist_mem_distinctDistances`, `PaperLib.Configuration.distSet_empty`, `PaperLib.Configuration.distinctDistances_empty`, `PaperLib.Configuration.distinctDistances_singleton`, `PaperLib.Configuration.distSet_singleton`, `PaperLib.Configuration.distinctDistances_subset_distSet`, `PaperLib.Configuration.distSet_mono`, `PaperLib.Configuration.distinctDistances_mono`, `PaperLib.Configuration.one_le_card_distinctDistances`, `PaperLib.Configuration.distSet_eq_insert_zero`, `PaperLib.Configuration.distinctDistances_pair`, `PaperLib.Configuration.card_distinctDistances_pair`, `PaperLib.Configuration.card_distinctDistances_le_choose_two`, `PaperLib.Configuration.distSet_map_isometry`, `PaperLib.Configuration.distinctDistances_map_isometry`, `PaperLib.Configuration.distSet_image_isometry`, `PaperLib.Configuration.zero_notMem_distinctDistances`, `PaperLib.Configuration.pos_of_mem_distinctDistances`, `PaperLib.Configuration.card_distSet_eq_card_distinctDistances_add_one`, `PaperLib.Configuration.distinctDistances_image_isometry`.
- **Collinear linear and exact bounds**: `PaperLib.Configuration.sub_one_le_card_distinctDistances_real`, `PaperLib.Configuration.card_distinctDistances_range_cast`, `PaperLib.Configuration.distinctDistances_image_add_smul`, `PaperLib.Configuration.sub_one_le_card_distinctDistances_add_smul`, `PaperLib.Configuration.sub_one_le_card_distinctDistances_affineLine`, `PaperLib.Configuration.mul_div_log_le_card_distinctDistances_affineLine`.
- **Sharpness counterexamples**: `PaperLib.Configuration.not_exists_pos_distinctDistances_at_singleton`, `PaperLib.Configuration.exists_pseudoMetricSpace_distinctDistances_le_one`, `PaperLib.Configuration.not_exists_pos_distinctDistances_pseudoMetricSpace`.
- **Guth–Katz planar distinct distances theorem and corollaries**: `PaperLib.Configuration.guth_katz_distinctDistances`, `PaperLib.Configuration.guth_katz_distSet`, `PaperLib.Configuration.guth_katz_distSet_nonempty`, `PaperLib.Configuration.guth_katz_distinctDistances_of_isometry`.

**Literature-linked results**

- *theorem, exact match* — Proves the Guth–Katz near-linear lower bound on the number of distinct pairwise Euclidean distances determined by a finite planar point set under standard Lean axioms. (1 declaration; Guth & Katz 2015; Székely 1997)
- *theorem, close match* — Proves metric and isometry invariance, exact collinear distance bounds, sharpness witnesses, and corollaries of the Guth–Katz distinct distances theorem. (37 declarations; Guth & Katz 2015; Székely 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Székely 1997](https://doi.org/10.1017/s0963548397002976), *Crossing Numbers and Hard Erdős Problems in Discrete Geometry*


### The Elekes–Sharir Reduction for Planar Distinct Distances

`PaperLib.Combinatorics.Configuration.ElekesSharir` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/ElekesSharir.lean) · 18 public theorems · 6 definitions · 1,200 lines

Develops the Elekes–Sharir correspondence between planar distance quadruples in `EuclideanSpace ℝ (Fin 2)` and pairwise intersections of lines in `ℝ³` (`Fin 3 → ℝ`), together with the Guth–Katz non-clustering bounds showing that no point, plane, or ruling family of a doubly-ruled quadric contains too many Elekes–Sharir lines.

**Main definitions**

- `PaperLib.Configuration.elekesSharirLine`: the affine line $L_{p, q} \subset \mathbb{R}^3$ parameterizing all non-translation orientation-preserving planar rigid motions mapping $p$ to $q$.
- `PaperLib.Configuration.elekesSharirPoint`: the parameterized point $\gamma_{p, q}(z)$ on $L_{p, q}$.
- `PaperLib.Configuration.elekesSharirLines`: the `Finset` of all lines $L_{p, q}$ for $p, q \in P$.
- `PaperLib.Configuration.lineMultiplicity`: the number of lines in a finite family passing through a point in $\mathbb{R}^3$.
- `PaperLib.Configuration.distanceQuadruples`: the `Finset` of off-diagonal equal-distance quadruples $((p_1, p_2), (q_1, q_2))$ in $P$.
- `PaperLib.Configuration.richPoints3D`: the `Finset` of $k$-rich points of a finite line family in $\mathbb{R}^3$.

**Main results**

- `PaperLib.Configuration.elekesSharirLine_injective`: distinct pairs $(p, q)$ give distinct lines $L_{p, q}$, so $|\mathcal{L}_P| = |P|^2$.
- `PaperLib.Configuration.card_elekesSharirLines_through_le`: every point in $\mathbb{R}^3$ lies on at most $|P|$ lines of $\mathcal{L}_P$.
- `PaperLib.Configuration.card_elekesSharirLines_in_plane_le`: every plane in $\mathbb{R}^3$ contains at most $|P|$ lines of $\mathcal{L}_P$.
- `PaperLib.Configuration.card_elekesSharirLines_transversal_le`: any subset of $\mathcal{L}_P$ meeting all but finitely many lines of an infinite family of affine lines in $\mathbb{R}^3$ has cardinality at most $2 |P|$.
- `PaperLib.Configuration.card_distanceQuadruples_le`: the Elekes–Sharir quadruple bound relating $|Q(P)|$ to the sum of $\mu(x)(\mu(x) - 1)$ over $2$-rich intersection points of $\mathcal{L}_P$.
- `PaperLib.Configuration.card_distinctDistances_mul_quadruples`: Cauchy–Schwarz lower bound $(|P|(|P| - 1))^2 \le |\Delta^*(P)| \cdot |Q(P)|$.
- `PaperLib.Configuration.distinctDistances_lower_of_richPoints3D_bound`: dyadic summation converting a $O(|P|^3 / k^2)$ upper bound on $k$-rich points of $\mathcal{L}_P$ into the Guth–Katz lower bound $\Omega(|P| / \log |P|)$ on off-diagonal distinct distances.

**Literature-linked results**

- *theorem, close match* — Proves injectivity, point/plane/ruling non-clustering bounds, Cauchy–Schwarz inequality, Elekes–Sharir quadruple bound, and dyadic reduction to planar distinct distances. (16 declarations; Guth & Katz 2015; Guth 2016)

**Sources**: [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Elliptic Semiplanes via Flagless Point–Line Deletion from Projective Planes

`PaperLib.Combinatorics.Configuration.EllipticSemiplane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/EllipticSemiplane.lean) · 25 public theorems · 10 definitions · 602 lines

Deleting a non-incident line–point pair `(l₀, p₀)` (`p₀ ∉ l₀`) together with all points on `l₀` and all lines through `p₀` from a projective plane `(P, L)` yields a symmetric partial linear configuration called an *elliptic semiplane* (a Dembowski type-II semiplane with `q^2 - 1` points and lines).

**Main definitions**

- `Configuration.EllipticSemiplanePoint`, `Configuration.EllipticSemiplaneLine`: point and line subtypes of `(P, L)` avoiding `(l₀, p₀)`.
- `Configuration.instMembershipEllipticSemiplane`, `Configuration.instDecidableMemEllipticSemiplane`, `Configuration.instPartialLinearEllipticSemiplane`: restricted incidence, decidability, and inherited partial linearity.
- `Configuration.instIsSymmetricConfigEllipticSemiplane`: symmetric `q`-configuration structure when `(P, L)` is a finite projective plane of order `q`.
- `Configuration.ellipticSemiplaneGraph`, `Configuration.instDecidableRelEllipticSemiplaneGraphAdj`, `Configuration.locallyFiniteEllipticSemiplaneGraph`, `Configuration.ellipticSemiplaneGraphIsoInduce`: the Levi incidence graph of an elliptic semiplane and its canonical isomorphism onto the induced subgraph of `leviGraph P L`.

**Main results**

- `Configuration.mem_ellipticSemiplane_iff`: characterization of restricted incidence.
- `Configuration.fintypeCard_ellipticSemiplanePoint`, `Configuration.fintypeCard_ellipticSemiplanePoint_eq_mul`, `Configuration.fintypeCard_ellipticSemiplaneLine`, `Configuration.fintypeCard_ellipticSemiplaneLine_eq_mul`, `Configuration.natCard_ellipticSemiplanePoint`, `Configuration.natCard_ellipticSemiplaneLine`, `Configuration.pointCount_ellipticSemiplaneLine`, `Configuration.lineCount_ellipticSemiplanePoint`: finite point/line cardinalities `q^2 - 1 = (q - 1)(q + 1)` and uniform point/line degree `q`.
- `Configuration.ellipticSemiplaneGraph_adj_inl_inr`, `Configuration.ellipticSemiplaneGraph_adj_inr_inl`, `Configuration.not_ellipticSemiplaneGraph_adj_inl_inl`, `Configuration.not_ellipticSemiplaneGraph_adj_inr_inr`, `Configuration.fintypeCard_ellipticSemiplaneGraph_verts`, `Configuration.fintypeCard_ellipticSemiplaneGraph_verts_eq_two_mul_sq_sub_two`, `Configuration.isRegularOfDegree_ellipticSemiplaneGraph`, `Configuration.egirth_ellipticSemiplaneGraph`, `Configuration.girth_ellipticSemiplaneGraph`: vertex count `2(q^2 - 1)`, `q`-regularity, and girth `6` of the Levi graph of an elliptic semiplane.
- `Configuration.fanoEllipticSemiplane_isSymmetric_and_girth`: concrete `(3_2)` Fano elliptic semiplane specialization (`C_6` Levi graph, `2`-regular on `6` vertices of girth `6`).

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Surface Jets, Analytic Implicit Graphs, and the Flat-Point Lemma

`PaperLib.Combinatorics.Configuration.FlecnodeJets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/FlecnodeJets.lean) · 24 public theorems · 13 definitions · 1,160 lines

Constructs the tangent frame `(frameE1, frameE2)`, second-fundamental-form polynomials `(polyA, polyB, polyC)`, third-order jet polynomials `(polyP0, polyP1, polyP2, polyP3)`, and the two `3 × 3` Sylvester-type minors `(polyG1, polyG4)` for a real algebraic surface `Z(f) ⊆ ℝ³`. Establishes curve chain rules, the real-analytic local graph representation `z = φ(x, y)` near a point with `∂₂ f ≠ 0`, the Flat-Point Lemma for irreducible surfaces of degree `≥ 2`, and a 10-monomial linear-algebraic lemma constructing a nonzero degree `≤ 2` polynomial through 9 points.

**Main definitions**

- `PaperLib.Configuration.frameE1`, `PaperLib.Configuration.frameE2`: polynomial tangent frame `(f_z, 0, -f_x)` and `(0, f_z, -f_y)`.
- `PaperLib.Configuration.polyA`, `PaperLib.Configuration.polyB`, `PaperLib.Configuration.polyC`: second-fundamental-form polynomials in `ℝ[X₀, X₁, X₂]`.
- `PaperLib.Configuration.polyP0`, `PaperLib.Configuration.polyP1`, `PaperLib.Configuration.polyP2`, `PaperLib.Configuration.polyP3`: third-order jet polynomials.
- `PaperLib.Configuration.polyG1`, `PaperLib.Configuration.polyG4`: two `3 × 3` minors encoding divisibility of the third-order cubic form by the second-order quadratic form.

**Main results**

- `PaperLib.Configuration.hasDerivAt_eval_comp`: chain rule for `t ↦ MvPolynomial.eval (γ t) P`.
- `PaperLib.Configuration.twoRich_coord2_properties`: at any regular two-rich point with `∂₂ f ≠ 0`, `polyG1 f` and `polyG4 f` vanish, and at non-flat points `B² - A C > 0`.
- `PaperLib.Configuration.exists_analytic_graph_ball`: local real-analytic graph `z = φ(x, y)` with uniqueness near `x₀ ∈ Z(f)` with `∂₂ f(x₀) ≠ 0`.
- `PaperLib.Configuration.not_dvd_all_flat_of_two_le`: an irreducible surface of degree `≥ 2` cannot have `f` dividing all three of `polyA f, polyB f, polyC f` if `Z(f)` has a point with `∂₂ f ≠ 0`.
- `PaperLib.Configuration.exists_nonzero_deg_le_two_vanish_nine`: existence of a nonzero polynomial of total degree `≤ 2` vanishing at any 9 points in `ℝ³`.

**Literature-linked results**

- *theorem, exact match* — Proves jet degree bounds, real-analytic implicit graph existence, the Flat-Point Lemma, and the 9-point quadric lemma. (24 declarations; Guth & Katz 2015; Guth 2016)

**Sources**: [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Generalized Hexagons, Distance-Six Counting, and Thin Realization

`PaperLib.Combinatorics.Configuration.GeneralizedHexagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/GeneralizedHexagon.lean) · 57 public theorems · 6 definitions · 1,053 lines

This module develops generalized hexagons (`Configuration.IsMetricGeneralizedHexagon`) and finite-order generalized hexagons of order `(s, t)` (`Configuration.IsMetricGeneralizedHexagonOfOrder`) as incidence configurations `(P, L)` (`[Membership P L]`) whose bipartite Levi incidence graph `Configuration.leviGraph P L` is connected with extended diameter `6` and extended girth `12`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Definitions, bridges, and invariance**: `Configuration.IsMetricGeneralizedHexagon` and `Configuration.IsMetricGeneralizedHexagonOfOrder`, together with bridges from thick generalized hexagons (`Configuration.IsGeneralizedHexagon` and `Configuration.HasPolygonOrder`) and invariance under incidence isomorphism (`Configuration.Iso`) and duality (`Configuration.Dual`).
2. **Structural properties**: partial linearity (`Configuration.PartialLinear`), flag existence, nonemptiness of points and lines, short-cycle exclusion (`length < 12`), and unique geodesics at extended Levi distance at most `5`.
3. **Levi distance spheres and finite order counts**: unique predecessors up to distance `5`, finiteness of distance spheres, point set, and line set, exact sphere cardinalities for radii `1` through `6`, Feit–Higman-type point and line count polynomials, symmetric `(q, q)` specialization, and `(q + 1)`-regularity of `Configuration.leviGraph`.
4. **Thin `(1, 1)` realization and cyclic Fano non-example**: explicit realization on `(ZMod 6, Configuration.ThinHexagonLine)` with `leviGraph ≃g SimpleGraph.cycleGraph 12`, and a nontrivial non-example on `(ZMod 7, Configuration.FanoCyclicLine)`.

**Main definitions**

- `Configuration.IsMetricGeneralizedHexagon`: predicate requiring `Configuration.leviGraph P L` to be connected with extended diameter `6` and extended girth `12`.
- `Configuration.IsMetricGeneralizedHexagonOfOrder`: finite-order refinement with `1 ≤ s`, `1 ≤ t`, `(s + 1)`-line regularity, and `(t + 1)`-point regularity.
- `Configuration.thinHexagonDiffSet`, `Configuration.ThinHexagonLine`, `Configuration.thinHexagonLeviGraphIso`: cyclic `{0, 1}` difference set on `ZMod 6`, line type, and explicit isomorphism `leviGraph (ZMod 6) ThinHexagonLine ≃g SimpleGraph.cycleGraph 12`.

**Main results**

- `Configuration.IsGeneralizedHexagon.isMetricGeneralizedHexagon`, `Configuration.IsGeneralizedHexagon.isMetricGeneralizedHexagonOfOrder`: bridges from thick generalized hexagons and polygon order.
- `Configuration.Iso.isMetricGeneralizedHexagon_iff`, `Configuration.Iso.isMetricGeneralizedHexagonOfOrder_iff`, `Configuration.Dual.isMetricGeneralizedHexagon_iff`, `Configuration.Dual.isMetricGeneralizedHexagonOfOrder_iff`: isomorphism and duality invariance.
- `Configuration.IsMetricGeneralizedHexagon.partialLinear`, `Configuration.IsMetricGeneralizedHexagon.exists_flag`, `Configuration.IsMetricGeneralizedHexagon.nonempty_points`, `Configuration.IsMetricGeneralizedHexagon.nonempty_lines`, `Configuration.IsMetricGeneralizedHexagon.not_isCycle_of_length_lt_twelve`, `Configuration.IsMetricGeneralizedHexagon.unique_geodesic_of_edist_le_five`: structural properties of metric generalized hexagons.
- `Configuration.IsMetricGeneralizedHexagon.existsUnique_pred_hexLeviSphere`, `Configuration.IsMetricGeneralizedHexagonOfOrder.finite_leviSphere`, `Configuration.IsMetricGeneralizedHexagonOfOrder.finite_points`, `Configuration.IsMetricGeneralizedHexagonOfOrder.finite_lines`, `Configuration.IsMetricGeneralizedHexagonOfOrder.ncard_leviSphere_one`, `Configuration.IsMetricGeneralizedHexagonOfOrder.ncard_leviSphere_two`, `Configuration.IsMetricGeneralizedHexagonOfOrder.ncard_leviSphere_three`, `Configuration.IsMetricGeneralizedHexagonOfOrder.ncard_leviSphere_four`, `Configuration.IsMetricGeneralizedHexagonOfOrder.ncard_leviSphere_five`, `Configuration.IsMetricGeneralizedHexagonOfOrder.ncard_leviSphere_six`, `Configuration.IsMetricGeneralizedHexagonOfOrder.natCard_points_eq`, `Configuration.IsMetricGeneralizedHexagonOfOrder.natCard_lines_eq`, `Configuration.IsMetricGeneralizedHexagonOfOrder.card_points_eq`, `Configuration.IsMetricGeneralizedHexagonOfOrder.card_lines_eq`, `Configuration.IsMetricGeneralizedHexagonOfOrder.card_points_eq_of_symmetric`, `Configuration.IsMetricGeneralizedHexagonOfOrder.card_lines_eq_of_symmetric`, `Configuration.IsMetricGeneralizedHexagonOfOrder.isRegularOfDegree_leviGraph`: distance-sphere cardinalities, closed point/line counts, and symmetric `(q, q)` regularity.
- `Configuration.isMetricGeneralizedHexagon_thinHexagon`, `Configuration.isMetricGeneralizedHexagonOfOrder_thinHexagon`, `Configuration.exists_isMetricGeneralizedHexagonOfOrder_one_one`, `Configuration.not_isMetricGeneralizedHexagon_fanoCyclic`, `Configuration.not_isMetricGeneralizedHexagonOfOrder_fanoCyclic`, `Configuration.exists_not_isMetricGeneralizedHexagon`: thin `(1, 1)` realization and cyclic Fano non-examples.

**Literature-linked results**

- *theorem, exact match* — Establishes duality, regularity parameters (s, t), thin hexagon isomorphism with the 12-cycle, and Feit-Higman-type order relations. (57 declarations; Feit & Higman 1964; Tutte 1947; Coxeter 1950)

**Sources**: [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Feit & Higman 1964](https://doi.org/10.1016/0021-8693(64)90028-6), *The nonexistence of certain generalized polygons*; [Tutte 1947](https://doi.org/10.1017/s0305004100023720), *A family of cubical graphs*; [Coxeter 1950](https://doi.org/10.1090/s0002-9904-1950-09407-5), *Self-dual configurations and regular graphs*


### O'Nan Configurations, $s$-Fans, and Classical Hermitian Unitals

`PaperLib.Combinatorics.Configuration.HermitianUnital` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/HermitianUnital.lean) · 65 public theorems · 8 definitions · 1,489 lines

This module develops general O'Nan configurations, $s$-fans, subconfiguration and trace-line restrictions in combinatorial incidence geometry, together with the classical Hermitian polarity, classical Hermitian unitals $\mathcal{H}_q$ in $\mathrm{PG}(2, q^2)$, exact Steiner $2$-design parameters, O'Nan's theorem via the $3 \times 3$ Hermitian Gram determinant, prime-power existence, and concrete positive and negative witnesses.

**Main declarations**

- `Configuration.IsONanConfig`, `Configuration.IsFan`, `Configuration.IsFan.existsUnique_center`, `Configuration.concurrent_or_isFan_of_not_isONanConfig`: O'Nan configurations, $s$-fans, unique fan centers ($s \ge 4$), and the concurrent-or-fan dichotomy.
- `Configuration.PartialLinear.of_injective`, `Configuration.not_isONanConfig_of_injective`, `Configuration.Subconfig.partialLinear_subtype`, `Configuration.Subconfig.not_isONanConfig_subtype`, `Configuration.traceLine`, `Configuration.traceLine_injOn`, `Configuration.Subconfig.partialLinear_trace`, `Configuration.Subconfig.not_isONanConfig_trace`, `Configuration.Subconfig.partialLinear_image_traceLine`, `Configuration.Subconfig.not_isONanConfig_image_traceLine`: subconfiguration and `Finset P` trace-line restrictions.
- `Configuration.hermitianForm`, `Configuration.hermitianPolarity`, `Configuration.isPolarity_hermitianPolarity`, `Configuration.HermitianUnitalPoint`, `Configuration.HermitianUnitalSecant`, `Configuration.partialLinear_hermitianUnital`, `Configuration.pointCount_hermitianUnitalSecant`, `Configuration.pointCount_hermitianUnitalTangent`, `Configuration.natCard_hermitianUnitalPoint`, `Configuration.natCard_hermitianUnitalSecant`, `Configuration.lineCount_hermitianUnitalPoint`, `Configuration.instIsSteinerTwoDesignHermitianUnital`: Hermitian polarity and $\mathcal{H}_q$ Steiner $2$-design parameters.
- `Configuration.not_isONanConfig_hermitianUnital`, `Configuration.hermitianUnital_concurrent_or_isFan`, `Configuration.exists_quadraticInvolution_of_isPrimePow`, `Configuration.exists_hermitianUnital_of_isPrimePow`, `Configuration.hermitianUnital_galoisField_two_two_witness`, `Configuration.exists_partialLinear_isONanConfig_fin_four`, `Configuration.not_existsUnique_center_isFan_three`: O'Nan's theorem, prime-power existence, and concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves that non-tangent secant lines of a nondegenerate Hermitian form in PG(2, q^2) form a 2-(q^3 + 1, q + 1, 1) unital block design. (65 declarations; O'Nan 1972; Baer 1946; Segre 1955)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [O'Nan 1972](https://doi.org/10.1016/0021-8693(72)90070-1), *Automorphisms of unitary block designs*; [Bose 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02219.x), *On the Construction of Balanced Incomplete Block Designs*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*; [Segre 1955](https://doi.org/10.4153/cjm-1955-045-x), *Ovals in a Finite Projective Plane*


### Parallel-Class Resolutions of Classical Hermitian Unitals

`PaperLib.Combinatorics.Configuration.HermitianUnitalResolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/HermitianUnitalResolvable.lean) · 26 public theorems · 4 definitions · 529 lines

This module constructs an explicit `1`-resolution (parallelism partition) of the classical Hermitian unital $\mathcal{H}_q$ over any finite field $E$ with quadratic involution $\sigma$, showing that $\mathcal{H}_q$ is a resolvable Steiner $2$-design $S(2, q + 1, q^3 + 1)$ whose $q^2(q^2 - q + 1)$ secants partition into $q^2$ parallel classes of $q^2 - q + 1$ pairwise disjoint secants indexed by the non-absolute points on a fixed tangent line.

**Main declarations**

- `Configuration.hermitianTangentLine`: the unique absolute tangent line through a base point `p₀ : HermitianUnitalPoint σ`.
- `Configuration.hermitianPolarSecant`: the polar secant of a non-absolute point on `hermitianTangentLine σ p₀`.
- `Configuration.hermitianParallelClass`: the parallel class of secants indexed by a non-absolute point on `hermitianTangentLine σ p₀`.
- `Configuration.isResolutionClass_hermitianParallelClass`, `Configuration.card_hermitianParallelClass`: every parallel class is a `1`-resolution class of size `q ^ 2 - q + 1`.
- `Configuration.hermitianUnitalResolution`, `Configuration.card_parts_hermitianUnitalResolution`, `Configuration.isAlphaResolution_hermitianUnitalResolution`, `Configuration.isResolvable_hermitianUnital`: explicit `Finpartition` into `q ^ 2` parallel classes, `1`-resolution certificate, and resolvability of $\mathcal{H}_q$.
- `Configuration.exists_resolvable_hermitianUnital_of_isPrimePow`, `Configuration.hermitianUnital_galoisField_two_two_resolvable`: prime-power existence of resolvable Hermitian unitals and concrete `q = 2` witness on `GaloisField 2 2`.

**Literature-linked results**

- *theorem, exact match* — Proves resolvability of the classical Hermitian unital via pencils of secant lines orthogonal to points off the Hermitian curve. (26 declarations; O'Nan 1972; Bose 1939; Baer 1946)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [O'Nan 1972](https://doi.org/10.1016/0021-8693(72)90070-1), *Automorphisms of unitary block designs*; [Bose 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02219.x), *On the Construction of Balanced Incomplete Block Designs*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*


### Incidence Types, Incidence-Free Pairs, Maximal Arcs, and Polarity Graphs

`PaperLib.Combinatorics.Configuration.IncidenceStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/IncidenceStructure.lean) · 75 public theorems · 15 definitions · 1,255 lines

Flags: 1 formalization caveat

This module develops four reusable combinatorial-geometry primitives on point-line configurations `(P, L)` with `[Membership P L]`, building on `Configuration.Tactical`, `Configuration.BlockDesign`, and `Configuration.LeviGraph`:

1. Incidence structures of type `(v, b, k, r, lam)` and symmetric incidence structures (SIS), generalizing tactical configurations and symmetric block designs via upper bounds on pair-line and block-intersection counts.
2. Incidence-free pairs `(X, Y)` of point and line sets, equinumerous incidence-free pairs, their maximum size `Configuration.maxEquinumerousIncidenceFree`, and intersecting-block sets `Configuration.blocksIntersecting`.
3. Maximal `n`-arcs `Configuration.IsMaximalArc` and their exterior line sets `Configuration.dualArc`, together with double-counting identities in finite `(k, lam)`-block designs and the dual maximal-arc construction.
4. Polarity adjacency `Configuration.polarityAdj`, the polarity graph `Configuration.polarityGraph`, polarity cocliques `Configuration.IsPolarityCoclique`, and their bridge to equinumerous incidence-free pairs.

**Main declarations**

- `Configuration.IsIncidenceType`, `Configuration.IsSymmetricIncidenceType`: `Configuration.IsIncidenceType.card_points_mul_eq`, `Configuration.IsIncidenceType.r_mul_pred_le`, `Configuration.IsSymmetricIncidenceType.dual`, `Configuration.IsBlockDesign.isIncidenceType`, `Configuration.IsBlockDesign.isSymmetricIncidenceType`, `Configuration.Iso.isIncidenceType_iff`, `Configuration.Iso.isSymmetricIncidenceType_iff`.
- `Configuration.IsIncidenceFree`, `Configuration.IsEquinumerousIncidenceFree`, `Configuration.maxEquinumerousIncidenceFree`, `Configuration.blocksIntersecting`: duality, isomorphism invariance, attainment, cardinality bounds, and disjointness criteria.
- `Configuration.IsMaximalArc`, `Configuration.dualArc`: `Configuration.IsMaximalArc.card_sub_one_mul_eq`, `Configuration.IsMaximalArc.secantLineCount_of_notMem`, `Configuration.IsMaximalArc.dualArc_lineCount_of_notMem`, `Configuration.IsMaximalArc.dualArc_isMaximalArc`, `Configuration.IsMaximalArc.card_blocksIntersecting_mul`.
- `Configuration.polarityAdj`, `Configuration.polarityGraph`, `Configuration.IsPolarityCoclique`: `Configuration.isPolarityCoclique_iff_isIndepSet_and_not_isAbsolutePoint`, `Configuration.isEquinumerousIncidenceFree_of_isPolarityCoclique`, `Configuration.card_le_maxEquinumerousIncidenceFree_of_isPolarityCoclique`.
- Concrete `[Nontrivial]` positive and negative witnesses on the cyclic Fano plane `(ZMod 7, FanoCyclicLine)` with `fanoPolarity` and on `(ZMod 4, ZModFourCycleLine)`.

**Literature-linked results**

- *theorem, close match* — Establishes double-counting flag identities, duality involutions, and extremal bounds on incidence-free point-line pairs. (75 declarations; Coxeter 1950; Wilson 1990; Hall 1943)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Coxeter 1950](https://doi.org/10.1090/s0002-9904-1950-09407-5), *Self-dual configurations and regular graphs*; [Wilson 1990](https://doi.org/10.1016/s0195-6698(13)80046-7), *A Diagonal Form for the Incidence Matrices of t-Subsets vs. k-Subsets*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*


### Left-Affine Coordinate Planes over Arbitrary Division Rings

`PaperLib.Combinatorics.Configuration.LeftAffinePlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/LeftAffinePlane.lean) · 12 public theorems · 7 definitions · 1,030 lines

Constructs the combinatorial affine plane `(D × D, LeftAffineLine D)` over an arbitrary (not necessarily commutative) division ring `D` (`Configuration.LeftAffineLine`), proves it is a Desarguesian affine plane (`Configuration.isDesarguesian_leftAffine`), proves it is Pappian when `D` is a field (`Configuration.isPappian_leftAffine`, plus an incidence isomorphism with `Configuration.AffinePlaneLine D`), and proves that geometric line addition and multiplication on the `x`-axis `(0, 0)–(1, 0)` coincide with `D`'s `+` and `*` for every off-axis auxiliary point `B₁`.

**Main declarations**

- `Configuration.LeftAffineLine`, `Configuration.LeftAffineLine.mkDir`, `Configuration.instAffinePlaneLeftAffine`: left-affine coordinate plane `(D × D, LeftAffineLine D)` for any division ring `D`.
- `Configuration.isDesarguesian_leftAffine`, `Configuration.isPappian_leftAffine`, `Configuration.leftAffineIsoCoord`, `Configuration.isDesarguesian_coord`, `Configuration.isPappian_coord`: Desarguesianity over division rings and Pappianity / isomorphism with `Configuration.AffinePlaneLine` over fields.
- `Configuration.LeftAffineLine.xAxisPoint`, `Configuration.LeftAffineLine.xAxisEquiv`, `Configuration.LeftAffineLine.lineAdd_xAxis`, `Configuration.LeftAffineLine.lineMul_xAxis`, `Configuration.LeftAffineLine.isSkewFieldOps_xAxis`: identification of geometric line arithmetic with `(D, +, *)` independently of `B₁`.

**Literature-linked results**

- *theorem, exact match* — Proves that the left coordinate plane over any division ring satisfies all axioms of a Desarguesian affine plane. (12 declarations; Hall 1943; Baer 1946)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Moulton 1902](https://doi.org/10.1090/s0002-9947-1902-1500595-3), *A Simple Non-Desarguesian Plane Geometry*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*


### Levi Incidence Graphs, Bipartite Girth, Moore Bound, and Tutte's Cage Characterization

`PaperLib.Combinatorics.Configuration.LeviGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/LeviGraph.lean) · 67 public theorems · 11 definitions · 1,026 lines

This module associates to any point-line configuration `(P, L)` (`[Membership P L]`) its bipartite Levi incidence graph `Configuration.leviGraph P L` on `P ⊕ L`, relates partial linearity, symmetric regularity, and projective-plane axioms to cycle-length and metric invariants of `leviGraph P L`, and proves the girth-six Moore bound with sharp equality for finite projective planes (including the 14-vertex Heawood graph).

**Main declarations**

- `ENat.three_le_card_iff`: `3 ≤ ENat.card α` iff `α` has three pairwise distinct elements.
- `Configuration.leviGraph`, `Configuration.leviGraphColoring`, `Configuration.isBipartite_leviGraph`, `Configuration.Iso.leviGraphIso`, `Configuration.leviGraphDualIso`, `Configuration.leviGraphNeighborInlEquiv`, `Configuration.leviGraphNeighborInrEquiv`, `Configuration.isRegularOfDegree_leviGraph_iff`: Levi incidence graph on `P ⊕ L`, `Bool`-bicoloring, functoriality, self-duality, neighbor-set equivalences, and `k`-regularity iff `Configuration.IsSymmetricConfig P L k`.
- `Configuration.even_length_walk_leviGraph_inl_inl`, `Configuration.odd_length_walk_leviGraph_inl_inr`, `Configuration.four_le_egirth_leviGraph`, `Configuration.six_le_egirth_leviGraph_iff_partialLinear`, `Configuration.egirth_leviGraph_eq_four_iff_not_partialLinear`: walk parity, `4 ≤ egirth`, and `6 ≤ (leviGraph P L).egirth ↔ PartialLinear P L`.
- `Configuration.ProjectivePlane.perspectivityEquiv`, `Configuration.ProjectivePlane.connected_leviGraph`, `Configuration.ProjectivePlane.egirth_leviGraph`, `Configuration.ProjectivePlane.ediam_leviGraph`, `Configuration.projectivePlaneOfLeviGraph`, `Configuration.nonempty_projectivePlane_iff_leviGraph`, `Configuration.nonempty_projectivePlane_iff_leviGraph_eq`: perspectivity bijections and Tutte's generalized-triangle characterization of arbitrary projective planes.
- `SimpleGraph.moore_bound_of_six_le_egirth`, `SimpleGraph.natCard_moore_bound_of_six_le_egirth`, `Configuration.ProjectivePlane.fintypeCard_leviGraph_eq_mooreBound`, `Configuration.ProjectivePlane.natCard_leviGraph_eq_mooreBound`, `Configuration.instProjectivePlaneFanoCyclic`, `Configuration.heawoodGraph_isRegular_and_mooreBound`, `Configuration.zmodFourCycle_leviGraph_gt_mooreBound`, `Configuration.egirth_leviGraph_zmodFourTriple`: girth-six Moore bound `2 * (k ^ 2 - k + 1) ≤ |V|`, projective-plane cage equality, Heawood `(3, 6)`-cage witness, strict Moore inequality witness, and girth-`4` witness.

**Literature-linked results**

- *theorem, exact match* — Proves bipartiteness, degree-flag correspondence, girth >= 6 for partial linear spaces, and diameter 3 / girth 6 characterization of projective planes. (67 declarations; Tutte 1947; Coxeter 1950; Feit & Higman 1964)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Tutte 1947](https://doi.org/10.1017/s0305004100023720), *A family of cubical graphs*; [Coxeter 1950](https://doi.org/10.1090/s0002-9904-1950-09407-5), *Self-dual configurations and regular graphs*; [Feit & Higman 1964](https://doi.org/10.1016/0021-8693(64)90028-6), *The nonexistence of certain generalized polygons*


### Guth–Katz 3D Line-Incidence Bound (`k`-Rich Points Theorem)

`PaperLib.Combinatorics.Configuration.LineIncidences3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/LineIncidences3D.lean) · 1 public theorems · 0 definitions · 1,363 lines

Proves the Guth–Katz 3D `k`-rich points theorem for finite families of affine lines in `ℝ³` with at most `B` lines in any affine plane or doubly-ruled quadric surface: `|richPoints3D L k| ≤ 10^16 * (|L| * √|L| / k² + |L| * B / k³ + |L| / k)` for all `k ≥ 2`.

**Main definitions**

- No new public definitions are introduced; the theorem is stated in terms of `richPoints3D`, `IsAffineLine`, and `IsDoublyRuledQuadric`.

**Main results**

- `PaperLib.Configuration.card_richPoints3D_le_of_plane_quadric_bound`: for any finite family `L` of affine lines in `ℝ³` with at most `B` lines in any plane or doubly-ruled quadric, and any `k ≥ 2`, `|(richPoints3D L k)| ≤ 10^16 * (|L| * √|L| / k² + |L| * B / k³ + |L| / k)`.

**Literature-linked results**

- *theorem, exact match* — Proves Theorem 2.10 of Guth-Katz (2015): |richPoints3D L k| &lt;= 10^16 * (|L| * sqrt(|L|) / k^2 + |L| * B / k^3 + |L| / k) for lines in R^3 with at most B lines in any plane or doubly-ruled quadric. (1 declaration; Guth & Katz 2015; Guth 2016)

**Sources**: [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Characteristic-Zero Rank Bounds for Locally Correctable Code Configurations

`PaperLib.Combinatorics.Configuration.LocallyCorrectableRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/LocallyCorrectableRank.lean) · 2 public theorems · 0 definitions · 1,122 lines

This module proves unconditionally under standard Lean axioms the characteristic-zero vector-space dimension bound for `δ`-locally correctable code (`δ`-LCC) configurations due to Barak, Dvir, Yehudayoff, and Wigderson (2011/2013), obtaining the sharp quadratic bound `56 / δ ^ 2` (and hence `56 / δ ^ 9` for `0 < δ ≤ 1`).

**Main results**

- `PaperLib.Configuration.barak_dvir_wigderson_yehudayoff_lcc_finrank_le_sq`: every `δ`-LCC configuration `x : Fin m → E` (`0 < δ ≤ 1`) over a field `K` of characteristic zero spans a subspace of dimension at most `56 / δ ^ 2`.
- `PaperLib.Configuration.barak_dvir_wigderson_yehudayoff_lcc_finrank_le`: there exists an absolute constant `C > 0` such that every `δ`-LCC configuration over a field of characteristic zero (`0 < δ ≤ 1`) spans a subspace of dimension at most `C / δ ^ 9`.

**Sources**: [Faou, Gauckler & Lubich 2014](https://doi.org/10.1017/fms.2014.4), *PLANE WAVE STABILITY OF THE SPLIT-STEP FOURIER METHOD FOR THE NONLINEAR SCHRÖDINGER EQUATION*; [Barak, Dvir, Yehudayoff & Wigderson 2011](https://doi.org/10.1145/1993636.1993705), *Rank bounds for design matrices with applications to combinatorial geometry and locally correctable codes*


### Projective Completion–Deletion Equivalences and Mutually Orthogonal Latin Squares

`PaperLib.Combinatorics.Configuration.MOLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/MOLS.lean) · 78 public theorems · 17 definitions · 1,043 lines

Canonical completion–deletion isomorphisms for arbitrary (finite or infinite) affine and projective planes, the two-way constructive bridge between finite affine planes of order `n ≥ 2` and complete sets of `n - 1` mutually orthogonal Latin squares (`LatinSquare.AreMutuallyOrthogonal`), the three-way `List.TFAE` existence equivalence, prime-power constructions via finite fields, and `[Nontrivial]` positive, negative, and sharpness witnesses.

**Main declarations**

- `LatinSquare.congr`, `LatinSquare.ExistsCompleteMOLS`, `LatinSquare.existsCompleteMOLS_of_card_eq`, `LatinSquare.existsCompleteMOLS_of_card_field`, `LatinSquare.existsCompleteMOLS_of_prime`, `LatinSquare.existsCompleteMOLS_of_prime_pow`: equivalence transport and complete-MOLS existence predicate and finite-field constructions.
- `Configuration.Iso.directionEquiv`, `Configuration.Iso.completionIso`, `Configuration.Iso.residualIso`, `Configuration.residualDirectionEquivPointsOn`, `Configuration.completionResidualIso`, `Configuration.residualCompletionIso`, `Configuration.isoOfResidualIso`, `Configuration.nonempty_iso_of_residual_iso`: canonical projective completion and affine deletion isomorphisms on arbitrary planes.
- `Configuration.MOLSLine`, `Configuration.instAffinePlaneMOLS`, `Configuration.affineOrder_mols`, `Configuration.AffinePlane.exists_completeMOLS`, `Configuration.AffinePlane.completeMOLS`, `Configuration.AffinePlane.areMutuallyOrthogonal_completeMOLS`: two-way constructive bridge between finite affine planes of order `n ≥ 2` and complete sets of `n - 1` MOLS.
- `Configuration.ExistsFiniteAffinePlane`, `Configuration.ExistsFiniteProjectivePlane`, `Configuration.existsFiniteAffinePlane_iff_existsFiniteProjectivePlane`, `Configuration.existsFiniteAffinePlane_iff_existsCompleteMOLS`, `Configuration.tfae_exists_finiteAffinePlane_finiteProjectivePlane_completeMOLS`, `Configuration.existsFiniteAffinePlane_of_card_field`, `Configuration.existsFiniteProjectivePlane_of_card_field`, `Configuration.existsFiniteAffinePlane_of_prime`, `Configuration.existsFiniteProjectivePlane_of_prime`, `Configuration.existsFiniteAffinePlane_of_prime_pow`, `Configuration.existsFiniteProjectivePlane_of_prime_pow`: order-`n` existence predicates, three-way `List.TFAE`, prime-power constructions, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the sharp upper bound N(n) &lt;= n - 1 on MOLS of order n (n >= 2), prime-power constructions of n - 1 MOLS, and equivalence between complete MOLS families and affine planes of order n. (78 declarations; Bose, Shrikhande & Parker 1960; Bruck 1951; Bruck 1963)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Anderson 1997](https://doi.org/10.1093/oso/9780198500292.001.0001), *Combinatorial Designs and Tournaments*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Bose, Shrikhande & Parker 1960](https://doi.org/10.4153/cjm-1960-016-5), *Further Results on the Construction of Mutually Orthogonal Latin Squares and the Falsity of Euler's Conjecture*; [Bruck 1951](https://doi.org/10.4153/cjm-1951-012-7), *Finite Nets, I. Numerical Invariants*; [Bruck 1963](https://doi.org/10.2140/pjm.1963.13.421), *Finite nets. II. Uniqueness and imbedding*


### The Moulton Non-Desarguesian Affine Plane

`PaperLib.Combinatorics.Configuration.MoultonPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/MoultonPlane.lean) · 12 public theorems · 6 definitions · 766 lines

Constructs the Moulton plane `(ℝ × ℝ, MoultonLine)` over `ℝ`, where lines of negative slope `m < 0` bend at the `x`-axis (`y < 0` has slope `2 * m`), proves it satisfies the combinatorial affine plane axioms (`Configuration.instAffinePlaneMoulton`), proves it violates Desargues' axiom (`Configuration.MoultonLine.not_isDesarguesian`), and computes geometric addition and multiplication on the `x`-axis explicitly, showing failure of right distributivity and skew-field axioms (`Configuration.MoultonLine.not_right_distrib`, `Configuration.MoultonLine.not_isSkewFieldOps`).

**Main declarations**

- `Configuration.MoultonLine`, `Configuration.instAffinePlaneMoulton`: the Moulton affine plane on `ℝ × ℝ`.
- `Configuration.MoultonLine.not_isDesarguesian`: explicit Desargues configuration counterexample showing `(ℝ × ℝ, MoultonLine)` is non-Desarguesian.
- `Configuration.MoultonLine.xAxisEquiv`, `Configuration.MoultonLine.lineAdd_xAxis`, `Configuration.MoultonLine.lineMul_xAxis`, `Configuration.MoultonLine.not_right_distrib`, `Configuration.MoultonLine.not_isSkewFieldOps`: failure of right distributivity `(1 + (-2)) * (-1)` vs `1 * (-1) + (-2) * (-1)` on the `x`-axis.

**Literature-linked results**

- *theorem, exact match* — Proves that the Moulton plane satisfies all affine-plane axioms while refuting Desargues's theorem. (12 declarations; Moulton 1902; Hall 1943)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Moulton 1902](https://doi.org/10.1090/s0002-9947-1902-1500595-3), *A Simple Non-Desarguesian Plane Geometry*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*


### Combinatorial `k`-Nets, MOLS Equivalence, Binary Incidence Rank, and `4`-Net Relations

`PaperLib.Combinatorics.Configuration.Net` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/Net.lean) · 67 public theorems · 18 definitions · 1,473 lines

Combinatorial `k`-nets of order `n` (Bruck nets), their constructive correspondence with `(k - 2)`-tuples of mutually orthogonal Latin squares (`ExistsMOLS`), their incidence Gram matrix identity, binary (`ZMod 2`) line relations and trivial parallel-class relations, the sharp `ZMod 2` incidence-rank bound `k * n - k + 1`, parallel-class complementation, and Howard's uniform-type theorem for binary relations in `4`-nets of order `n ≡ 2 (mod 4)`.

**Main declarations**

- `Configuration.IsNet`, `Configuration.isNet_iff`, `Configuration.IsNet.partialLinear`, `Configuration.IsNet.equivalence_parallel`, `Configuration.IsNet.isTactical`, `Configuration.parallel_iff_disjoint_of_ne`, `Configuration.IsNet.parallelClass`, `Configuration.IsNet.existsUnique_mem_of_class`, `Configuration.Iso.isNet_iff`.
- `Configuration.MOLSLine.isNet`, `Configuration.IsNet.exists_mutuallyOrthogonal`, `Configuration.ExistsNet`, `Configuration.ExistsMOLS`, `Configuration.existsNet_iff_existsMOLS`.
- `Configuration.IsNet.incidenceMatrix_transpose_mul_apply`: Gram identity over `ℤ`.
- `Configuration.IsBinaryRelation`, `Configuration.mulVec_indicator_eq_zero_iff`, `Configuration.trivialRelationSubmodule`, `Configuration.classConstantEvenSubmodule`, `Configuration.IsTrivialRelation`, `Configuration.IsNontrivialRelation`, `Configuration.IsNet.rank_incidenceMatrix_zmodTwo_le`, `Configuration.IsNet.exists_add_mem_trivialRelationSubmodule_card_gt_half_le_one`, `Configuration.IsNet.exists_eq_type_of_isBinaryRelation_four`.
- `Configuration.zmodThreeMOLS`, `Configuration.isNet_zmodThreeMOLS`, `Configuration.rank_incidenceMatrix_zmodThreeMOLS_le`, `Configuration.not_isNet_finset_four_one`.

**Literature-linked results**

- *theorem, exact match* — Proves point-count n^2, k &lt;= n + 1, equivalence of (n + 1, n)-nets with affine planes of order n, and correspondence with k - 2 mutually orthogonal Latin squares. (67 declarations; Bruck 1951; Bruck 1963; Bose, Shrikhande & Parker 1960)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Bruck 1951](https://doi.org/10.4153/cjm-1951-012-7), *Finite Nets, I. Numerical Invariants*; [Bruck 1963](https://doi.org/10.2140/pjm.1963.13.421), *Finite nets. II. Uniqueness and imbedding*; [Bose, Shrikhande & Parker 1960](https://doi.org/10.4153/cjm-1960-016-5), *Further Results on the Construction of Mutually Orthogonal Latin Squares and the Falsity of Euler's Conjecture*


### Ovals (Arcs), Tangent and Secant Lines, and the Bose–Qvist Bound

`PaperLib.Combinatorics.Configuration.Oval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/Oval.lean) · 43 public theorems · 7 definitions · 787 lines

This module develops ovals (also called arcs — point sets with no three collinear points), tangent, secant, and exterior lines, complete ovals, and the Bose–Qvist cardinality bound and tangent-counting theory in finite projective planes on canonical `Configuration` carriers `(P, L)` with `[Membership P L]` and `[ProjectivePlane P L]`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Configuration.IsOval`: point set containing no three distinct collinear points.
- `Configuration.IsTangentLine`, `Configuration.IsSecantLine`, `Configuration.IsExteriorLine`: line incidence classifications relative to a point set `O`.
- `Configuration.IsCompleteOval`: oval that is maximal under inclusion.
- `Configuration.stdFrameOval`: standard projective frame `{[1:0:0], [0:1:0], [0:0:1], [1:1:1]}` in `ℙ K (Fin 3 → K)`.

**Main results**

- `Configuration.isOval_iff_ncard_inter_le_two`: finite characterization `|O ∩ l| ≤ 2`.
- `Configuration.isExteriorLine_or_isTangentLine_or_isSecantLine`, `Configuration.IsOval.existsUnique_mem_ne_of_isSecantLine`, `Configuration.Iso.isOval_iff`, `Configuration.Iso.isCompleteOval_iff`: line trichotomy, secant uniqueness, and incidence isomorphism invariance.
- `Configuration.ProjectivePlane.ncard_tangentLines_through_point`: in a finite projective plane of order `q`, the number of tangent lines to an oval `O` through `p ∈ O` equals `q + 2 - O.ncard`.
- `Configuration.ProjectivePlane.ncard_le_order_add_two_of_isOval`, `Configuration.ProjectivePlane.isSecantLine_of_isOval_ncard_eq_add_two`, `Configuration.ProjectivePlane.even_order_of_isOval_ncard_eq_add_two`, `Configuration.ProjectivePlane.ncard_le_order_add_one_of_isOval_of_odd`, `Configuration.ProjectivePlane.ncard_le_of_isOval`: Bose–Qvist oval size bounds (`≤ q + 2` for even `q`, `≤ q + 1` for odd `q`) and parity obstruction for hyperovals (`O.ncard = q + 2`).
- `Configuration.ProjectivePlane.isCompleteOval_of_isOval_ncard_eq_add_one_of_odd`, `Configuration.ProjectivePlane.isCompleteOval_of_isOval_ncard_eq_add_two`, `Configuration.ProjectivePlane.existsUnique_tangentLine_of_isOval_ncard_eq_add_one`, `Configuration.ProjectivePlane.existsUnique_secant_point_of_ne_tangent`: completeness at the Bose–Qvist bounds and unique tangent / unique second-intersection properties for `(q + 1)`-ovals.
- `Configuration.order_ofField_eq_card`, `Configuration.stdFrameOval_zmodTwo`, `Configuration.stdFrameOval_zmodThree`, `Configuration.not_isOval_stdLineAtInfinity_zmodTwo`: order of `PG₂(K)` and concrete sharpness / negative witnesses in `PG₂(ZMod 2)` and `PG₂(ZMod 3)`.

**Literature-linked results**

- *theorem, exact match* — Proves the upper bound k &lt;= q + 2 (and k &lt;= q + 1 for odd order q) together with Qvist's theorem that tangents to an oval meet at a unique nucleus when q is even and at 0 or 2 tangents per point when q is odd. (43 declarations; Segre 1955; Hall 1943)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Segre 1955](https://doi.org/10.4153/cjm-1955-045-x), *Ovals in a Finite Projective Plane*; [Bose 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02219.x), *On the Construction of Balanced Incomplete Block Designs*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*


### Baer Polarity Theory for Finite Projective Planes

`PaperLib.Combinatorics.Configuration.Polarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/Polarity.lean) · 42 public theorems · 5 definitions · 805 lines

This module develops fixed-point parity for involutions on finite types together with Reinhold Baer's 1946 theorems governing absolute points and absolute lines of polarities on finite projective planes of odd and even order.

**Main declarations**

- `Function.Involutive.even_natCard_iff_even_fixedPoints`, `Function.Involutive.odd_natCard_iff_odd_fixedPoints`, `Function.Involutive.even_natCard_of_forall_ne`, `Function.Involutive.even_fintypeCard_of_forall_ne`: fixed-point parity and fixed-point-free evenness for involutions on finite types.
- `Configuration.IsPolarity.ne_polar_of_not_isAbsoluteLine`, `Configuration.IsPolarity.nonAbsoluteLineInvolution`, `Configuration.IsPolarity.involutive_nonAbsoluteLineInvolution`, `Configuration.IsPolarity.nonAbsoluteLineInvolution_eq_self_iff`, `Configuration.IsPolarity.nonAbsolutePointsInvolution`, `Configuration.card_absolutePoints_add_card_nonAbsolutePoints_on_line`, `Configuration.IsPolarity.even_card_nonAbsolutePoints_on_line`: Baer's involution on any non-absolute line of a projective plane and evenness of the number of non-absolute points on that line.
- `Configuration.IsPolarity.isAbsoluteLine_iff_card_absolutePoints_eq_one`, `Configuration.IsPolarity.isAbsoluteLine_iff_existsUnique_absolutePoint_mem`, `Configuration.IsPolarity.card_absolutePoints_on_line_le_two`, `Configuration.IsPolarity.not_three_collinear_absolutePoints`: Baer's odd-order polarity characterization and `(q + 1)`-oval non-collinearity theorem.
- `Configuration.IsPolarity.odd_card_absolutePoints_on_line`, `Configuration.IsPolarity.exists_absolutePoint_mem`, `Configuration.IsPolarity.order_add_one_le_card_absolutePoints`, `Configuration.IsPolarity.mem_iff_isAbsolutePoint_of_two_mem`, `Configuration.IsPolarity.existsUnique_line_isAbsolutePoint_iff_mem`, `Configuration.IsPolarity.exists_line_forall_isAbsolutePoint_imp_mem`: Baer's even-order line parity, `q + 1` lower bound, and unique collinearity line at equality.
- `Configuration.isAbsolutePoint_fanoPolarity_iff`, `Configuration.card_absolutePoints_fanoPolarity`, `Configuration.BaerThirteenLine`, `Configuration.instProjectivePlaneBaerThirteen`, `Configuration.baerThirteenPolarity`, `Configuration.not_exists_line_forall_isAbsolutePoint_baerThirteenPolarity`: `[Nontrivial]` even-order (`q = 2`) and odd-order (`q = 3`) cyclic polarity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Baer's theorem that every polarity of a finite projective plane of order q possesses at least q + 1 absolute points. (42 declarations; Baer 1946; O'Nan 1972)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [O'Nan 1972](https://doi.org/10.1016/0021-8693(72)90070-1), *Automorphisms of unitary block designs*


### Discrete & Polynomial Ham Sandwich, Polynomial Partitioning, and Line–Cell Bounds

`PaperLib.Combinatorics.Configuration.PolynomialPartitioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/PolynomialPartitioning.lean) · 6 public theorems · 3 definitions · 742 lines

Derives the discrete Stone–Tukey ham sandwich theorem from the Borsuk–Ulam theorem (`PaperLib.Configuration.borsuk_ulam`) via continuous odd ramp approximations, proves the polynomial ham sandwich theorem via the Veronese embedding, establishes the Guth–Katz iterated polynomial partitioning theorems in 2D and 3D, and proves the line–cell crossing bound in arbitrary dimension $d$. All results are proved under standard Lean axioms.

**Main definitions**

- No new public definitions are introduced; all public declarations are theorems formulated in standard Mathlib terms (`MvPolynomial`, `Finset`, `Fin`, `ℝ`).

**Main results**

- `PaperLib.Configuration.discrete_ham_sandwich`: the discrete Stone–Tukey ham sandwich theorem for $M$ finite point sets in $\mathbb{R}^M$.
- `PaperLib.Configuration.polynomial_ham_sandwich`: the polynomial ham sandwich theorem for $k$ finite point sets in $\mathbb{R}^d$ whenever $k + 1 \le \binom{D + d}{d}$.
- `PaperLib.Configuration.polynomial_partitioning_2d`: iterated polynomial partitioning in $\mathbb{R}^2$ into $2^r$ sign cells with total degree $\le 8 \cdot (2^r)^{1/2}$.
- `PaperLib.Configuration.polynomial_partitioning_3d`: iterated polynomial partitioning in $\mathbb{R}^3$ into $2^r$ sign cells with total degree $\le 16 \cdot (2^r)^{1/3}$.
- `PaperLib.Configuration.card_roots_on_line_le_totalDegree`: a multivariate polynomial not vanishing identically along a line has at most $\deg f$ roots on that line.
- `PaperLib.Configuration.card_signCells_met_by_line_le`: a line not contained in any zero locus $Z(f_i)$ meets at most $(\sum_i \deg f_i) + 1$ sign cells.

**Literature-linked results**

- *theorem, exact match* — Proves the discrete and polynomial Ham Sandwich theorems, 2D and 3D polynomial partitioning, and the line sign-cell crossing bound. (6 declarations; Guth & Katz 2015; Guth 2016)

**Sources**: [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### The Prime Power Conjecture for Finite Projective Planes

`PaperLib.Combinatorics.Configuration.PrimePowerConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/PrimePowerConjecture.lean) · 16 public theorems · 1 definitions · 398 lines

This module defines the open-conjecture predicate `Configuration.PrimePowerConjecture` asserting that every finite combinatorial projective plane has prime-power order (`IsPrimePow q`), proves its equivalence with the affine-plane, complete-MOLS, and Steiner `2`-design `S(2, q + 1, q ^ 2 + q + 1)` (`2 ≤ q`) formulations, records conditional prime-power corollaries, and proves unconditional prime-power constructions, concrete `q = 2` (Fano) and `q = 3` (`PG(2, 3)`) witnesses, and the `q = 1` sharpness obstruction `S(2, 2, 3)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Configuration.PrimePowerConjecture`: canonical open-conjecture `Prop` asserting that every finite projective plane order is a prime power.

**Main results**

- `Configuration.primePowerConjecture_def`, `Configuration.primePowerConjecture_iff`: definitional unfolding and logical characterization.
- `Configuration.PrimePowerConjecture.isPrimePow_of_projectivePlane`, `Configuration.PrimePowerConjecture.isPrimePow_of_affinePlane`, `Configuration.primePowerConjecture_iff_existsFiniteAffinePlane`, `Configuration.primePowerConjecture_iff_existsCompleteMOLS`: conditional prime-power consequences and affine-plane / complete-MOLS equivalences.
- `Configuration.ProjectivePlane.lineSet_injective`, `Configuration.existsFiniteProjectivePlane_iff_exists_isTDesign`, `Configuration.primePowerConjecture_iff_isTDesign`, `Configuration.PrimePowerConjecture.isPrimePow_of_isTDesign`: projective-plane line-set injectivity and the Steiner `2`-design equivalence for `2 ≤ q`.
- `Configuration.existsFiniteProjectivePlane_of_isPrimePow`, `Configuration.exists_isTDesign_of_isPrimePow`, `Configuration.fanoBlocks_isTDesign_and_isPrimePow`, `Configuration.exists_isTDesign_three_and_isPrimePow`, `Configuration.powersetCard_two_fin_three_isTDesign_and_not_plane`, `Configuration.not_forall_isTDesign_imp_isPrimePow`: unconditional prime-power constructions, low-order witnesses (`q = 2, 3`), and `q = 1` sharpness obstruction.

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*


### Extension of `p`-Arcs and Parabola Characterization of Line Families in `PG(2, p)`

`PaperLib.Combinatorics.Configuration.ProjectiveArcExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/ProjectiveArcExtension.lean) · 3 public theorems · 20 definitions · 1,487 lines

Every `p`-arc in `PG(2, p)` for a prime `p ≥ 5` extends to a `(p + 1)`-arc via a homogeneous quartic envelope and double counting built on Segre's Lemma of Tangents. Dually, any family of `p` or `p - 1` affine lines over `ZMod p` with distinct slopes and no three concurrent has `y`-intercepts given by a quadratic polynomial (or, for `p - 1` lines on `(ZMod p)ˣ`, either a quadratic parabola or a hyperbola `y₀ - m * x₀ + A₀ * m⁻¹`). All theorems are proved under standard Lean axioms.

**Main declarations**

- `Configuration.exists_extend_isProjectiveArc_card`
- `Configuration.exists_quadratic_of_no_three_concurrent_lines_all`
- `Configuration.exists_parabola_of_no_three_concurrent_lines_units`

**Literature-linked results**

- *theorem, exact match* — Proves that in a finite projective plane of even order q, adjoining the nucleus to any oval ((q + 1)-arc) yields a (q + 2)-arc (hyperoval). (3 declarations; Segre 1955; Hall 1943)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Segre 1955](https://doi.org/10.4153/cjm-1955-045-x), *Ovals in a Finite Projective Plane*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*


### Projective Polarity Graphs and Higher-Dimensional Vinh Point–Hyperplane Incidence Bounds

`PaperLib.Combinatorics.Configuration.ProjectivePolarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/ProjectivePolarity.lean) · 29 public theorems · 7 definitions · 1,009 lines

This module constructs the orthogonal polarity graph `G_{q, d}` on `ℙ F (Fin (d + 1) → F)` for arbitrary finite fields `F` (of both odd and even characteristic) and dimensions `d ≥ 1`, proves its exact vertex, degree, common-neighbor, and planar self-loop counts together with its squared adjacency identity `A ^ 2 = σ_q(d - 1) • J + q ^ (d - 1) • 1`, and deduces Vinh's sharp projective and higher-dimensional affine point–hyperplane discrepancy and incidence bounds on genuine codimension-one `AffineSubspace F (Fin d → F)` hyperplanes. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Projectivization.projGeomSum`: finite geometric sum `σ_q(n) = ∑_{i < n} q ^ i`.
- `PaperLib.Projectivization.polarityDigraph`: projective orthogonal polarity graph `G(F, m)` on `ℙ F (m → F)`.
- `PaperLib.Projectivization.AffineHyperplane`: genuine nonempty codimension-one affine hyperplanes in `Fin d → F`.
- `PaperLib.Projectivization.affineHyperplaneEmbed`: injective projective representation `AffineHyperplane F d ↪ ℙ F (Fin (d + 1) → F)`.
- `PaperLib.Projectivization.affineHyperplaneIncidences`: affine point–hyperplane incidence count.

**Main results**

- `PaperLib.Projectivization.projGeomSum_def`, `PaperLib.Projectivization.projGeomSum_zero`, `PaperLib.Projectivization.projGeomSum_one`, `PaperLib.Projectivization.projGeomSum_succ`, `PaperLib.Projectivization.projGeomSum_two`, `PaperLib.Projectivization.projGeomSum_three`, `PaperLib.Projectivization.projGeomSum_pos`, `PaperLib.Projectivization.mul_sub_one_projGeomSum`, `PaperLib.Projectivization.projGeomSum_div_lt_inv`.
- `PaperLib.Projectivization.polarityDigraph_def`, `PaperLib.Projectivization.polarityDigraph_adj`, `PaperLib.Projectivization.isSymmetric_polarityDigraph`, `PaperLib.Projectivization.card_interedges_polarityDigraph`, `PaperLib.Projectivization.fintypeCard_proj_fin`, `PaperLib.Projectivization.isRegularOfDegree_polarityDigraph`, `PaperLib.Projectivization.adjMatrix_sq_polarityDigraph`, `PaperLib.Projectivization.isSpectralExpander_polarityDigraph`.
- `PaperLib.Projectivization.card_isotropic_fin_three_ne_zero`, `PaperLib.Projectivization.ncard_self_orthogonal_fin_three`.
- `PaperLib.Projectivization.abs_hyperplaneIncidences_sub_le_vinh`, `PaperLib.Projectivization.hyperplaneIncidences_le_vinh`.
- `PaperLib.Projectivization.instNontrivialAffineHyperplane`, `PaperLib.Projectivization.exists_proj_orthogonal_iff_mem_affineHyperplane`, `PaperLib.Projectivization.affineHyperplaneEmbed_def`, `PaperLib.Projectivization.orthogonal_affineChartEmbedding_affineHyperplaneEmbed_iff`, `PaperLib.Projectivization.affineHyperplaneIncidences_eq_card_filter`, `PaperLib.Projectivization.affineHyperplaneIncidences_eq_hyperplaneIncidences`, `PaperLib.Projectivization.abs_affineHyperplaneIncidences_sub_le_vinh`, `PaperLib.Projectivization.affineHyperplaneIncidences_le_vinh`, `PaperLib.Projectivization.affineSubspaceHyperplane_incidences_le_vinh`.

**Literature-linked results**

- *theorem, exact match* — Regularity and A^2 spectral identity for projective polarity graphs over arbitrary finite fields and Vinh's point-hyperplane incidence bounds in projective and affine spaces. (30 declarations; Vinh 2011; Hoory, Linial & Wigderson 2006)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Vinh 2011](https://doi.org/10.1016/j.ejc.2011.06.008), *The Szemerédi–Trotter type theorem and the sum-product estimate in finite fields*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Projective Conics and Line-Intersection Multiplicities

`PaperLib.Combinatorics.Configuration.ProjectiveQuadric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/ProjectiveQuadric.lean) · 24 public theorems · 6 definitions · 1,091 lines

This module develops non-degenerate projective conics in the Desarguesian coordinate projective plane `PG₂(K) = (ℙ K (Fin 3 → K), ℙ K (Fin 3 → K))` over an arbitrary field `K` (including characteristic `2`), reusing the canonical projective quadric locus `Projectivization.projectiveQuadric` from `PaperLib.LinearAlgebra.Projectivization.Quadric`. It proves the secant bound of at most two conic points per line, establishes existence of a rational point and the cardinality `|K| + 1` over every finite field `K`, computes the line-intersection multiplicity distribution (external, tangent, and secant lines), and verifies concrete witnesses for the standard conic `x₀ x₂ - x₁²` over `ZMod 2` and `ZMod 3`. All results use only standard Lean axioms.

**Main declarations**

- `Configuration.IsNondegenerateConic`: non-degeneracy of a ternary quadratic form `Q` over any field `K`, with `isNondegenerateConic_def`, `isNondegenerateConic_iff`, `isNondegenerateConic_iff_polarBilin_nondegenerate` (for `(2 : K) ≠ 0`), and `isNondegenerateConic_comp_linearEquiv`.
- `Configuration.conicFinset`: finite projective zero locus of a ternary quadratic form over `[Finite K]` wrapping `Projectivization.projectiveQuadric Q`, with `conicFinset_def`, `mem_conicFinset_iff`, and `mk_mem_conicFinset_iff`.
- `Configuration.not_three_mem_projectiveQuadric_and_line`, `Configuration.card_conicFinset_inter_line_le_two`: no line meets a non-degenerate conic in three or more distinct points (valid in every characteristic).
- `Configuration.nonempty_projectiveQuadric_of_finite`, `Configuration.card_conicFinset_eq`: every non-degenerate conic over a finite field `K` has a rational point and exact cardinality `Fintype.card K + 1`.
- `Configuration.conicLineInterSize`, `Configuration.conicLineMultiplicity`, `Configuration.conicLineMultiplicity_eq_card_filter`, `Configuration.conicLineInterSize_mem_zero_one_two`, `Configuration.conicLineMultiplicity_zero`, `Configuration.conicLineMultiplicity_one`, `Configuration.conicLineMultiplicity_two`: every line meets a non-degenerate conic in `0`, `1`, or `2` points, with `(q² - q) / 2` external lines, `q + 1` tangent lines, and `(q² + q) / 2` secant lines.
- `Configuration.stdConic`, `Configuration.isNondegenerateConic_stdConic`, `Configuration.stdConic_zmod_two_witness`, `Configuration.stdConic_zmod_three_witness`: canonical non-degenerate conic `v 0 * v 2 - v 1 ^ 2` across all characteristics and concrete finite-field witnesses over `ZMod 2` and `ZMod 3`.

**Literature-linked results**

- *theorem, exact match* — Proves that every nondegenerate conic in PG(2, F_q) has q + 1 points and no three collinear points, forming an oval in PG(2, F_q). (24 declarations; Segre 1955; Baer 1946)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Segre 1955](https://doi.org/10.4153/cjm-1955-045-x), *Ovals in a Finite Projective Plane*; [Baer 1946](https://doi.org/10.1090/s0002-9904-1946-08506-7), *Polarities in finite projective planes*


### Self-Dual Configurations and Projective Plane Realizations over Fields

`PaperLib.Combinatorics.Configuration.ProjectiveRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/ProjectiveRealization.lean) · 39 public theorems · 18 definitions · 590 lines

This module develops abstract self-duality for incidence configurations `(P, L)` alongside linear realizations in `ℙ K (Fin 3 → K)` over an arbitrary field `K` under standard Lean axioms. Every `ProjectivePlaneRealization K P L` embeds points and lines injectively into `ℙ K (Fin 3 → K)` via `Projectivization.orthogonal`, implying partial linearity and Levi girth at least `6`, and admits duality, isomorphism pullback, scalar extension along `K →+* F`, and characteristic-zero integer coordinate construction. Benchmark witnesses realize the `{3_2}` triangle over every field and prove Fano's `(2 : K) = 0` obstruction on `(ZMod 7, FanoCyclicLine)` alongside its `ZMod 2` realization.

**Main declarations**

- `Configuration.IsSelfDual`, `Configuration.Iso.isSelfDual_iff`, `Configuration.IsSelfDual.dual`, `Configuration.IsSelfDual.card_points_eq_card_lines`, `Configuration.IsSelfDual.isSymmetricConfig_of_isPointRegular`, `Configuration.IsSelfDual.isSymmetricConfig_of_isLineRegular`: self-duality, invariance, equicardinality, and upgrade of one-sided regularity to `IsSymmetricConfig`.
- `Configuration.ProjectivePlaneRealization`, `Configuration.intCastVec`, `Configuration.ProjectivePlaneRealization.partialLinear`, `Configuration.ProjectivePlaneRealization.six_le_egirth_leviGraph`, `Configuration.ProjectivePlaneRealization.dual`, `Configuration.ProjectivePlaneRealization.compIso`, `Configuration.ProjectivePlaneRealization.mapRingHom`, `Configuration.ProjectivePlaneRealization.ofIntCoords`: projective-plane realizations over `K`, partial linearity, Levi girth `≥ 6`, functoriality, and integer-coordinate construction.
- `Configuration.TriangleConfigLine`, `Configuration.triangleRealization`, `Configuration.fanoRealizationZModTwo`, `Configuration.two_eq_zero_of_fano_realization`, `Configuration.not_nonempty_projectivePlaneRealization_fano_of_charZero`: `{3_2}` triangle realization over any field, `ZMod 2` Fano realization, and characteristic-two obstruction.

**Literature-linked results**

- *theorem, close match* — Establishes projective realizability of Desarguesian configurations and obstructions to field realization from non-Pappian/non-Desarguesian subconfigurations. (39 declarations; Coxeter 1950; Hall 1943; Moulton 1902)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Coxeter 1950](https://doi.org/10.1090/s0002-9904-1950-09407-5), *Self-dual configurations and regular graphs*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*; [Moulton 1902](https://doi.org/10.1090/s0002-9947-1902-1500595-3), *A Simple Non-Desarguesian Plane Geometry*


### Classification and Ruling Families of Doubly-Ruled Quadric Surfaces in `ℝ³`

`PaperLib.Combinatorics.Configuration.QuadricRulings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/QuadricRulings.lean) · 3 public theorems · 6 definitions · 995 lines

Develops the affine classification of irreducible real quadric surfaces containing two distinct affine lines through a regular point, reducing them via an explicit invertible affine coordinate change to the canonical normal form $u v = w (\alpha w + \beta)$ ($\beta \ne 0$) and decomposing all affine lines on the surface into two infinite transversal ruling families.

**Main definitions**

- `PaperLib.Configuration.IsDoublyRuledQuadric`: an irreducible degree-$2$ polynomial $f \in \mathbb{R}[X_0, X_1, X_2]$ whose zero set contains two distinct affine lines meeting at a regular point of $Z(f)$.

**Main results**

- `PaperLib.Configuration.isDoublyRuledQuadric_of_regular_twoRich`: characterization of `IsDoublyRuledQuadric` from a regular $2$-rich point on an irreducible quadric.
- `PaperLib.Configuration.doublyRuledQuadric_rulings`: every doubly-ruled quadric admits two infinite families $\mathcal{R}_1, \mathcal{R}_2$ of affine lines contained in $Z(f)$ whose union covers all affine lines in $Z(f)$ and such that every line in either family misses at most one line of the opposite family.

**Literature-linked results**

- *theorem, exact match* — Proves that every doubly-ruled quadric decomposes its affine lines into two infinite transversal ruling families. (3 declarations; Guth & Katz 2015; Guth 2016)

**Sources**: [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Projective Arcs, Segre's Lemma of Tangents, and Segre's Theorem in `PG(2, p)`

`PaperLib.Combinatorics.Configuration.SegreConic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/SegreConic.lean) · 12 public theorems · 15 definitions · 1,366 lines

This module develops projective arcs in `PG(2, p)` for odd primes `p` (bridged to the canonical `PaperLib.Projectivization.IsProjectiveArc` predicate), proves Segre's Lemma of Tangents for both `(p + 1)`-arcs and `p`-arcs, proves Segre's theorem characterizing every `(p + 1)`-arc as a smooth conic, and proves that every `5`-arc in `PG(2, p)` (`p ≥ 5`) extends to a `6`-arc. All theorems are proved under standard Lean axioms.

**Main declarations**

- `Configuration.IsProjectiveArc`, `Configuration.isProjectiveArc_iff_projectivization`, `Configuration.IsArcTangentLine`, `Configuration.tangents`, `Configuration.card_tangents_of_isProjectiveArc`.
- `Configuration.segre_lemma_of_tangents_card_add_one`, `Configuration.segre_lemma_of_tangents_card`.
- `Configuration.exists_smooth_conic_eq_of_isProjectiveArc_card_add_one`.
- `Configuration.exists_extend_isProjectiveArc_of_card_five`, `Configuration.exists_extend_isProjectiveArc_five`.

**Literature-linked results**

- *theorem, exact match* — Proves Segre's theorem (1955): in PG(2, F_q) for odd prime power q, every oval ((q + 1)-arc) is the point set of a nondegenerate projective conic. (12 declarations; Segre 1955; Hall 1943)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Segre 1955](https://doi.org/10.4153/cjm-1955-045-x), *Ovals in a Finite Projective Plane*; [Hall 1943](https://doi.org/10.1090/s0002-9947-1943-0008892-4), *Projective Planes*


### Square-Free Irreducible Surface Decomposition and Line Distribution in `ℝ³`

`PaperLib.Combinatorics.Configuration.SurfaceDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/SurfaceDecomposition.lean) · 9 public theorems · 1 definitions · 832 lines

Develops the algebraic decomposition of nonzero real polynomials $f \in \mathbb{R}[X_0, X_1, X_2]$ into pairwise non-associate irreducible factors via unique factorization, establishing degree additivity, linear plane-coefficient extraction, regular-point component uniqueness, and quadratic Bézout bounds on critical lines and multi-component line incidence counts.

**Main definitions**

- No new public definitions are introduced; all public declarations are theorems formulated in standard Mathlib and `PaperLib.Configuration` terms.

**Main results**

- `PaperLib.Configuration.exists_plane_coeffs_of_totalDegree_eq_one`: any degree-$1$ polynomial in $\mathbb{R}[X_0, X_1, X_2]$ is an affine-linear form $a x_0 + b x_1 + c x_2 + d$ with $(a, b, c) \ne 0$.
- `PaperLib.Configuration.exists_pderiv_ne_zero_of_totalDegree_pos`: every polynomial of positive total degree over $\mathbb{R}$ has a nonzero partial derivative of strictly smaller total degree.
- `PaperLib.Configuration.not_dvd_of_totalDegree_lt`: a nonzero polynomial of strictly smaller total degree cannot be divisible by $f$.
- `PaperLib.Configuration.exists_squareFree_factors`: square-free irreducible factorization of any nonzero $f \in \mathbb{R}[X_0, X_1, X_2]$ preserving the real zero locus $Z(f)$.
- `PaperLib.Configuration.exists_mem_zeroSet_of_line_subset_prod`: every affine line contained in $Z(\prod_i g_i)$ is contained in $Z(g_i)$ for some factor $g_i$.
- `PaperLib.Configuration.unique_factor_of_regular_prod`: every regular point of $Z(\prod_i g_i)$ belongs to a unique irreducible factor $Z(g_i)$, is regular on $Z(g_i)$, and forces every line of $Z(\prod_i g_i)$ through it to lie in $Z(g_i)$.
- `PaperLib.Configuration.card_crit_lines_prod_le`: a square-free surface of degree $D$ contains at most $D^2$ lines along which $\nabla f \equiv 0$.
- `PaperLib.Configuration.sum_card_factor_lines_le`: summing the number of lines of $\mathcal{L}$ contained in each irreducible factor $Z(g_i)$ yields at most $|\mathcal{L}| + D^2$.

**Literature-linked results**

- *theorem, exact match* — Proves square-free irreducible decomposition, regular-point component uniqueness, and quadratic degree bounds on critical lines and component line counts. (9 declarations; Guth & Katz 2015; Guth 2016)

**Sources**: [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Double-Flecnode Surfaces of Degree at Least 3

`PaperLib.Combinatorics.Configuration.SurfaceLines` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/SurfaceLines.lean) · 1 public theorems · 0 definitions · 1,164 lines

Proves that for any irreducible real polynomial `f ∈ ℝ[X₀, X₁, X₂]` of total degree `d ≥ 3`, there exists a polynomial `K ∈ ℝ[X₀, X₁, X₂]` not divisible by `f` of total degree at most `40 d` that vanishes at every regular point of `Z(f)` lying on at least two distinct affine lines contained in `Z(f)`.

**Main results**

- `PaperLib.Configuration.exists_poly_vanishing_on_regular_twoRich_of_irred_three_le`: for irreducible `f ∈ ℝ[X₀, X₁, X₂]` with `3 ≤ f.totalDegree`, produces `K` with `¬ f ∣ K` and `K.totalDegree ≤ 40 * f.totalDegree` vanishing at every regular point of `Z(f)` lying on two distinct affine lines in `Z(f)`.

**Literature-linked results**

- *theorem, exact match* — Proves that every regular two-rich point of an irreducible surface Z(f) of degree d >= 3 lies on Z(K) for some K not divisible by f with deg K &lt;= 40 d. (1 declaration; Guth & Katz 2015; Guth 2016)

**Sources**: [Guth & Katz 2015](https://doi.org/10.4007/annals.2015.181.1.2), *On the Erdős distinct distances problem in the plane*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Robust Linear Sylvester–Gallai and Locally Correctable Code Configurations

`PaperLib.Combinatorics.Configuration.SylvesterGallai` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/SylvesterGallai.lean) · 16 public theorems · 3 definitions · 785 lines

This module defines robust linear Sylvester–Gallai (`δ`-SG) configurations and `δ`-locally correctable code (`δ`-LCC) vector configurations over an arbitrary field `K`, and proves basic monotonicity, small-configuration dimension bounds, structural equivalences, and positive characteristic sharpness theorems under standard Lean axioms.

**Main definitions**

- `PaperLib.Configuration.IsDeltaLinearSGConfig`: predicate for a finite set `F : Finset E` to form a `δ`-linear Sylvester–Gallai configuration over `K`.
- `PaperLib.Configuration.IsDeltaLCCConfig`: predicate for an indexed family `x : Fin m → E` to form a `δ`-locally correctable code configuration over `K`.

**Main results**

- `PaperLib.Configuration.IsDeltaLinearSGConfig.mono`: monotonicity of `IsDeltaLinearSGConfig` as `δ` decreases.
- `PaperLib.Configuration.IsDeltaLinearSGConfig.card_ne_two`: no `δ`-linear Sylvester–Gallai configuration with `0 < δ` has cardinality `2`.
- `PaperLib.Configuration.IsDeltaLinearSGConfig.finrank_span_le_two_of_card_le_three`: any `δ`-linear Sylvester–Gallai configuration of size at most `3` with `0 < δ` spans a subspace of dimension at most `2`.
- `PaperLib.Configuration.isDeltaLCCConfig_iff_collinear_or_indep`: equivalence between the span formulation of `IsDeltaLCCConfig` and the disjunction into collinear pairs and pairwise independent spanning triples.
- `PaperLib.Configuration.IsDeltaLCCConfig.finrank_span_le_one_of_sub_one_le`: when `m - 1 ≤ δ * m`, any `δ`-LCC configuration spans a subspace of dimension at most `1`.
- `PaperLib.Configuration.exists_isDeltaLinearSGConfig_zmod_three`: over `ZMod 3`, projective spaces yield `1`-linear Sylvester–Gallai configurations of exact dimension `d` for every `d : ℕ`.
- `PaperLib.Configuration.exists_isDeltaLCCConfig_zmod_three`: over `ZMod 3`, nonzero vectors yield `(1 / 2)`-LCC configurations of exact dimension `d` for every `d : ℕ`.

**Sources**: [Faou, Gauckler & Lubich 2014](https://doi.org/10.1017/fms.2014.4), *PLANE WAVE STABILITY OF THE SPLIT-STEP FOURIER METHOD FOR THE NONLINEAR SCHRÖDINGER EQUATION*; [Barak, Dvir, Yehudayoff & Wigderson 2011](https://doi.org/10.1145/1993636.1993705), *Rank bounds for design matrices with applications to combinatorial geometry and locally correctable codes*


### Characteristic-Zero Rank Bounds for Linear Sylvester–Gallai Configurations

`PaperLib.Combinatorics.Configuration.SylvesterGallaiRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/SylvesterGallaiRank.lean) · 3 public theorems · 0 definitions · 970 lines

This module proves unconditionally under standard Lean axioms the characteristic-zero vector-space dimension bound for `δ`-linear Sylvester–Gallai (`δ`-SG) configurations due to Dvir, Saraf, and Wigderson (2014), together with a shared weighted-line design-matrix rank bound over `ℂ` and a spanning-subset corollary.

**Main results**

- `PaperLib.Configuration.finrank_le_of_weighted_lines`: weighted-line design-matrix rank bound over `ℂ` for pairwise non-collinear finite configurations covered by `≥ 3`-point lines.
- `PaperLib.Configuration.dvir_saraf_wigderson_linear_sg_finrank_le`: every `δ`-linear Sylvester–Gallai configuration `F` (`0 < δ ≤ 1`) over a field `K` of characteristic zero spans a subspace of dimension at most `13 / δ`.
- `PaperLib.Configuration.exists_finset_subset_span_of_isDeltaLinearSGConfig`: every `δ`-linear Sylvester–Gallai configuration `F` (`0 < δ ≤ 1`) over a field of characteristic zero contains a spanning subset `B ⊆ F` of cardinality at most `13 / δ`.

**Sources**: [Faou, Gauckler & Lubich 2014](https://doi.org/10.1017/fms.2014.4), *PLANE WAVE STABILITY OF THE SPLIT-STEP FOURIER METHOD FOR THE NONLINEAR SCHRÖDINGER EQUATION*


### Sylvester's Duads, Synthemes, Totals, Cremona--Richmond Polarity, and Tutte's 8-Cage

`PaperLib.Combinatorics.Configuration.Syntheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/Syntheme.lean) · 47 public theorems · 25 definitions · 878 lines

This module develops Sylvester's combinatorial hierarchy of *duads*, *synthemes*, and *syntheme totals* on an arbitrary type `α`, constructs the symmetric partial linear `{15_3}` Cremona--Richmond configuration together with its canonical total-pair duality and polarity when `Fintype.card α = 6`, and proves that its Levi incidence graph is Tutte's `(3, 8)`-cage (connected, `3`-regular on `30` vertices and `45` edges, of girth `8`), under standard Lean axioms.

**Main declarations**

- `Configuration.Duad`, `Configuration.Syntheme`, `Configuration.SynthemeTotal`, `Configuration.Duad.mkOfNe`, `Configuration.Duad.mapEquiv`, `Configuration.Syntheme.mapEquiv`, `Configuration.duadSynthemeIso`, `Configuration.SynthemeTotal.mapEquiv`, `Configuration.card_duad`, `Configuration.fintypeCard_duad`.
- `Configuration.natCard_duad_of_card_eq_six`, `Configuration.natCard_syntheme_of_card_eq_six`, `Configuration.every_elem_mem_unique_duad_of_syntheme`, `Configuration.partialLinear_duad_syntheme_of_card_eq_six`, `Configuration.isSymmetricConfig_duad_syntheme_of_card_eq_six`, `Configuration.every_duad_mem_unique_syntheme_of_total`, `Configuration.natCard_synthemeTotal_of_card_eq_six`, `Configuration.existsUnique_mem_inter_of_ne`, `Configuration.duadSynthemeTotalEquiv`, `Configuration.synthemeTotalConfigIso`, `Configuration.cremonaRichmondPolarityFinSix`, `Configuration.isPolarity_cremonaRichmondPolarityFinSix`, `Configuration.exists_polarity_duad_syntheme`.
- `Configuration.isRegularOfDegree_leviGraph_duad_syntheme`, `Configuration.card_edgeFinset_leviGraph_duad_syntheme`, `Configuration.connected_leviGraph_duad_syntheme`, `Configuration.egirth_leviGraph_duad_syntheme`, `Configuration.girth_leviGraph_duad_syntheme`, `Configuration.not_partialLinear_duad_syntheme_finEight`, `Configuration.egirth_leviGraph_duad_syntheme_finEight`.

**Literature-linked results**

- *theorem, exact match* — Proves the counts of 15 duads, 15 synthemes, and 6 totals, self-duality of the duad-syntheme (15_3) configuration, and realization of Tutte's 8-cage as its Levi graph. (47 declarations; Tutte 1947; Coxeter 1950)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Van Maldeghem 1998](https://doi.org/10.1007/978-3-0348-0271-0), *Generalized Polygons*; [Tutte 1947](https://doi.org/10.1017/s0305004100023720), *A family of cubical graphs*; [Coxeter 1950](https://doi.org/10.1090/s0002-9904-1950-09407-5), *Self-dual configurations and regular graphs*


### Szemerédi–Trotter `k`-Rich Points Bound in 2D and 3D

`PaperLib.Combinatorics.Configuration.SzemerediTrotter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/SzemerediTrotter.lean) · 2 public theorems · 1 definitions · 941 lines

Proves the Szemerédi–Trotter upper bound on the number of `k`-rich points determined by a finite family of affine lines in `ℝ²` and (via a generic quadratic projection `π_t : ℝ³ → ℝ²`) in `ℝ³`, directly from 2D polynomial partitioning and Bézout line bounds under standard Lean axioms.

**Main definitions**

- No new public definitions are introduced; theorems are stated directly for finite point sets and affine line families (`PaperLib.Configuration.IsAffineLine`).

**Main results**

- `PaperLib.Configuration.card_richPoints2D_le`: for `2 ≤ k`, any finite set `S ⊆ ℝ²` of points each incident to at least `k` lines of a finite family `L` of affine lines in `ℝ²` satisfies `|S| ≤ 2000000 * (|L|² / k³ + |L| / k)`.
- `PaperLib.Configuration.card_richPoints3D_st`: the same upper bound for finite point sets and affine line families in `ℝ³`, proved by generic quadratic projection to `ℝ²`.

**Literature-linked results**

- *theorem, exact match* — Proves the Szemeredi-Trotter O(|L|^2 / k^3 + |L| / k) upper bound on k-rich points in R^2 and R^3. (2 declarations; Szemerédi & Trotter 1983; Guth 2016)

**Sources**: [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Partial Linear Configurations, Morphisms, Polarities, and Tactical Regularity

`PaperLib.Combinatorics.Configuration.Tactical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Configuration/Tactical.lean) · 134 public theorems · 35 definitions · 1,200 lines

This module develops partial linear configurations, bundled incidence isomorphisms, collineation groups, correlations and polarities, and tactical/symmetric degree regularity on `(P, L)` with `[Membership P L]`, extending `Mathlib.Combinatorics.Configuration`.

**Main declarations**

- `Configuration.PartialLinear`: partial linear incidence axiom (`eq_or_eq`) and `Dual` symmetry.
- `Configuration.Iso`, `Configuration.Collineation`: bundled incidence isomorphisms, flag subtype equivalences, structure transport (`ProjectivePlane`, `order_eq`), and automorphism `Group`.
- `Configuration.IsPolarity`, `Configuration.IsAbsolutePoint`, `Configuration.IsAbsoluteLine`: polarities, `IsPolarity.absoluteEquiv`, and unique absolute flags under `PartialLinear`.
- `Configuration.IsPointRegular`, `Configuration.IsLineRegular`, `Configuration.IsTactical`, `Configuration.IsSymmetricConfig`: double-counting, point lower bound `IsTactical.card_points_ge`, sharp equality `IsTactical.card_points_eq_iff`, and `ProjectivePlane.instIsSymmetricConfig`.
- `Configuration.CyclicLine`, `Configuration.fanoPolarity`: cyclic difference configurations and concrete `[Nontrivial]` witnesses on `ZMod 4`, `ZMod 7`, and `Fin 3` / `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Proves the fundamental tactical balance identity vr = bk, duality between (v_r, b_k) and (b_k, v_r), and biregularity of Levi graphs. (134 declarations; Coxeter 1950; Bose 1939; Tutte 1947)

**Sources**: [Dembowski 1968](https://doi.org/10.1007/978-3-642-62012-6), *Finite Geometries*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Coxeter 1950](https://doi.org/10.1090/s0002-9904-1950-09407-5), *Self-dual configurations and regular graphs*; [Bose 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02219.x), *On the Construction of Balanced Incomplete Block Designs*; [Tutte 1947](https://doi.org/10.1017/s0305004100023720), *A family of cubical graphs*


