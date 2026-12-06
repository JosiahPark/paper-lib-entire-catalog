# Dimension

Area `PaperLib.Topology.Dimension` of DeepMind's PaperLib: 38 modules, 1,417 public theorems, 185 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CantorBundleTrivialization` | 4 | Trivialization of Open Cantor Bundles Over Compact Hausdorff Bases |
| `CantorManifold` | 44 | Cantor-Manifold Non-Separation and Frontier Multiplicity |
| `ClosedMapDimension` | 11 | Closed Mappings, Ostrand Decomposition, and Product Dimension |
| `CoverAlgebra` | 51 | Open-Cover Order Algebra, Cover Compatibility, and Nerve Realizations |
| `CoverDegree` | 80 | Cover Degree, Nerve Polyhedra, and Subadditivity |
| `CoveringDimension` | 81 | Lebesgue Covering Dimension |
| `CozeroCoveringDimension` | 50 | Cover Order, Shrinking Equivalence, and Cozero Covering Dimension |
| `CubePartition` | 78 | Topological Partitions, Cubes, Engelking's Partition Theorem, and Cubical Grid Replacement |
| `EuclideanDimension` | 53 | Metric Mesh Criteria, Staggered Coverings, and Lebesgue's Brick Covering Theorem |
| `GeneralPosition` | 27 | The Euclidean Moment Curve and Point Configurations in General Position |
| `HausdorffDimension` | 57 | Szpilrajn's Hausdorff Dimension Inequality and Infinite-Dimensional Cubes |
| `HilbertCube` | 25 | Covering Dimension of the Hilbert Cube and Open Subsets |
| `HurewiczFiniteFiber` | 23 | Hurewicz's Finite-Fiber Mapping Theorem |
| `InductiveDimension` | 65 | Large Inductive Dimension, Ultranormality, and Disjoint Open Unions |
| `InfiniteDimension` | 28 | Strongly Countable-Dimensional and Weakly Infinite-Dimensional Spaces |
| `KrullFibration` | 55 | Topological Krull Dimension, Open-Closed Excision, and Locally Trivial Fibrations |
| `LocalDimension` | 61 | Local Covering Dimension and Non-Compact Interval Products |
| `MetricCompactification` | 44 | Hurewicz's Dimension-Preserving Metric Compactification |
| `MichaelSelection` | 29 | Michael's Zero-Dimensional Selection Theorem and Zero-Dimensional Extensors |
| `MinkowskiVolume` | 32 | Euclidean Minkowski Volume, Thickening Bounds, and Box-Counting Dimension |
| `NobelingPontryagin` | 65 | The Nöbeling–Pontryagin and Finite-Group Mostow Embedding Theorems |
| `NowhereDense` | 57 | Nowhere-Dense Subsets of Euclidean Spaces and Topological Manifolds |
| `OpenNullhomotopy` | 12 | Finite-Multiplicity Lattice Covers, Banach Sphere Extension, and Open Euclidean Nullhomotopy |
| `OstrandColoring` | 12 | Ostrand's Coloring Theorem |
| `ProductDimension` | 22 | Covering Dimension of Finite Products, Base Cases, and Unit-Cube Evaluations |
| `PropertyC` | 18 | Haver's Property C |
| `RetractSpectrum` | 10 | Retract-Admissible Spectral Steps for Zero-Dimensional Retracts of Cantor Cubes |
| `SeparableCoincidence` | 40 | Coincidence of Inductive and Covering Dimensions on Separable Metrizable Spaces |
| `SeparableCoincidenceExt` | 39 | Coincidence of Topological Dimensions on Separable Metrizable Spaces |
| `ShchepinCantorCube` | 2 | Shchepin's Characterization of Cantor Cubes |
| `SimplexSlice` | 51 | Covering Dimension of Simplices and Affine Simplex Slices |
| `SphereExtension` | 20 | The Hurewicz–Wallman Sphere Extension Theorem and Nullhomotopy Persistence |
| `Szpilrajn` | 34 | Addition Theorem, Inductive-to-Covering Inequality, and the Szpilrajn–Marczewski Theorem |
| `SzpilrajnHausdorff` | 11 | Szpilrajn's Theorem Relating Covering Dimension and Hausdorff Dimension |
| `TotallyNormal` | 44 | Metacompact Spaces, Normal Sum Theorems, Open Finite-to-One Maps, and Totally Normal Spaces |
| `WeakInfiniteMap` | 4 | Sum Theorems and Closed Bounded-Fiber Preimage Theorem for Weak Infinite-Dimensionality |
| `WidthDimension` | 34 | Mesh Size, $\varepsilon$-Embeddings, and Gromov Width Dimension |
| `ZeroDimensional` | 44 | Vedenisov's Inequality, Zero-Dimensional Coincidence, and Rational-Coordinate Strata |

### Trivialization of Open Cantor Bundles Over Compact Hausdorff Bases

`PaperLib.Topology.Dimension.CantorBundleTrivialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/CantorBundleTrivialization.lean) · 4 public theorems · 4 definitions · 789 lines

This module proves the parametric Brouwer trivialization theorem for open Cantor bundles over compact Hausdorff bases (L. B. Shapiro, *A reduction of the main problem on compacta of Ščepin*, Dokl. Akad. Nauk SSSR 1976; E. V. Shchepin, *Functors and uncountable powers of compacta*, Uspekhi Mat. Nauk 36 (1981), 3–62): if $Z$ is a compact Hausdorff space, $K \subseteq Z \times (\mathbb{N} \to \mathrm{Bool})$ is a closed subspace whose first-coordinate projection $\pi_1 : K \to Z$ is open and surjective, and every fiber $K(z) = \{c \in \mathbb{N} \to \mathrm{Bool} \mid (z, c) \in K\}$ has no isolated points, then there exists a fiberwise homeomorphism $F : K \simeqₜ Z \times (\mathbb{N} \to \mathrm{Bool})$ satisfying $(F p).1 = p.1.1$ for all $p \in K$.

**Main declarations**

- `TopologicalSpace.exists_fiberwise_cantorBundle_trivialization`: parametric Brouwer trivialization for closed subspaces $K \subseteq Z \times (\mathbb{N} \to \mathrm{Bool})$.
- `TopologicalSpace.exists_fiberwise_cantorBundle_trivialization_of_homeomorph`: variant with fibers homeomorphic to $\mathbb{N} \to \mathrm{Bool}$.
- `TopologicalSpace.exists_fiberwise_cantorBundle_trivialization_of_map`: variant for continuous open surjections $\pi : X \to Z$ admitting a continuous fiber-separating map to $\mathbb{N} \to \mathrm{Bool}$.
- `TopologicalSpace.exists_nontrivial_cantorBundle_trivialization_witness`: non-degenerate Cantor bundle witness on $(\mathbb{N} \to \mathrm{Bool}) \times (\mathbb{N} \to \mathrm{Bool})$ with distinct non-isolated fibers.

**Literature-linked results**

- *theorem, exact match* — Parametric Brouwer trivialization theorem for open surjective projections with compact perfect Cantor fibers over compact Hausdorff bases. (3 declarations; Shchepin 1981)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Shchepin 1981](https://doi.org/10.1070/rm1981v036n03abeh004247), *Functors and uncountable powers of compacta*


### Cantor-Manifold Non-Separation and Frontier Multiplicity

`PaperLib.Topology.Dimension.CantorManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/CantorManifold.lean) · 44 public theorems · 7 definitions · 816 lines

Mazurkiewicz–Urysohn–Hurewicz–Wallman non-separation for $\mathbb{R}^n$, Euclidean balls, and Hausdorff topological $n$-manifolds, plus frontier dichotomy, infinite frontier preimage multiplicity, codimension-one manifold slices, and codimension sharpness witnesses.

**Main declarations**

- `puncturedEuclideanInversion`, `not_hasCoveringDimLT_frontier_of_isBounded_isOpen`, `isPathConnected_compl_of_isClosed_hasCoveringDimLT`, `isPathConnected_ball_diff_of_countable_isClosed`.
- `ChartedSpace.isPathConnected_open_diff_of_countable_isCompact`, `ChartedSpace.isPathConnected_open_diff_of_isClosed_hasCoveringDimLT`, `ChartedSpace.eq_empty_or_diff_closure_eq_empty_of_frontier_subset`, `ChartedSpace.infinite_preimage_frontier`, `ChartedSpace.exists_seq_isCompact_hasCoveringDimLT_of_codim_slices`, `ChartedSpace.exists_seq_isCompact_hasCoveringDimLT_of_codim_one_slices`, `ChartedSpace.isPathConnected_open_diff_of_codim_one_slices`, `ChartedSpace.eq_empty_or_diff_closure_eq_empty_of_codim_one_slices`, `coordLineTwo`, `coordLineThree`, `not_hasCoveringDimLT_unitSquare`.

**Literature-linked results**

- *theorem, close match* — Cantor-manifold frontier dimension lower bound and Urysohn-Mazurkiewicz non-separation of R^n and Euclidean balls by closed subsets of covering dimension &lt;= n - 2. (4 declarations; Urysohn 1925)
- *theorem, close match* — Non-separation of connected open subsets of Hausdorff topological n-manifolds by closed subsets of dimension &lt;= n - 2, frontier dichotomy, and codimension sharpness. (6 declarations; Hurewicz & Wallman 1941)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; Engelking 1989, *General Topology*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Urysohn 1925](https://doi.org/10.4064/fm-7-1-30-137), *Mémoire sur les multiplicités Cantoriennes*


### Closed Mappings, Ostrand Decomposition, and Product Dimension

`PaperLib.Topology.Dimension.ClosedMapDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/ClosedMapDimension.lean) · 11 public theorems · 1 definitions · 1,473 lines

Foundational dimension theory for metrizable and completely normal spaces (Engelking, *Theory of Dimensions*, Theorems 3.1.15, 3.3.10, 4.1.17, and 4.1.21):

1. **Ultraparacompactness and the zero-dimensional Hurewicz theorem**: every open cover of a zero-dimensional metrizable space admits a pairwise disjoint clopen refinement, and any continuous closed map $f : X \to Y$ with finite fibers from a normal space $X$ to a zero-dimensional metrizable space $Y$ forces $\dim X \le 0$.
2. **Finite zero-dimensional union and Ostrand decomposition**: in a completely normal space, a finite union of $n + 1$ zero-dimensional subspaces has covering dimension at most $n$; conversely, every metrizable space $Y$ with $\dim Y \le n$ decomposes into $n + 1$ zero-dimensional subspaces (via Dowker's locally finite order-$\le n$ open refinement theorem on metrizable spaces).
3. **Hurewicz dimension-lowering mapping theorem**: if $f : X \to Y$ is a continuous closed map with finite fibers from a completely normal space $X$ to a metrizable space $Y$, then $\dim X \le \dim Y$.
4. **Metrizable finite product dimension and strong countable-dimensionality**: on metrizable spaces, $\dim(X \times Y) \le \dim X + \dim Y$ and $\dim(X^k) \le k \cdot \dim X$; furthermore, strong countable-dimensionality is preserved by locally finite closed covers and by finite powers of metrizable spaces.

**Main declarations**

- `exists_pairwiseDisjoint_isClopen_refinement_of_metrizable`: every open cover of a zero-dimensional metrizable space admits a pairwise disjoint clopen refinement.
- `HasCoveringDimLE.of_isClosedMap_finite_fibers_zero`: zero-dimensional Hurewicz theorem for closed maps with finite fibers.
- `HasCoveringDimLE.of_fin_iUnion_zero_of_completelyNormal`: finite union of $n + 1$ zero-dimensional subspaces in a completely normal space has covering dimension $\le n$.
- `HasCoveringDimLE.exists_iUnion_hasCoveringDimLE_zero_of_metrizable`: Ostrand's decomposition of a metrizable space of covering dimension $\le n$ into $n + 1$ zero-dimensional subspaces.
- `HasCoveringDimLE.of_isClosedMap_finite_fibers`, `coveringDim_le_of_isClosedMap_finite_fibers`: Hurewicz's dimension-lowering mapping theorem for closed maps with finite fibers.
- `HasCoveringDimLE.prod_of_metrizable`, `HasCoveringDimLE.pi_of_metrizable`, `coveringDim_fun_le_of_metrizable`: finite product and finite power dimension bounds on metrizable spaces.
- `LocallyFinite.isStronglyCountableDim_of_isClosed_cover`, `IsStronglyCountableDim.pi_of_metrizable`: locally finite closed sum theorem and finite power preservation for strong countable-dimensionality.

**Literature-linked results**

- *theorem, exact match* — Ultraparacompactness of zero-dimensional metrizable spaces and Ostrand's characterization of dim Y &lt;= n via decomposition into n + 1 zero-dimensional subspaces. (3 declarations; Ostrand 1965)
- *theorem, close match* — Dimension-lowering theorem dim X &lt;= dim Y for closed continuous maps with finite fibers into metrizable spaces. (3 declarations; Morita 1956)
- *theorem, exact match* — Logarithmic product inequality dim(X x Y) &lt;= dim X + dim Y and preservation of strong countable-dimensionality under locally finite closed covers and finite powers on metrizable spaces. (5 declarations; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Ostrand 1965](https://doi.org/10.1090/s0002-9904-1965-11364-7), *A conjecture of J. Nagata on dimension and metrization*; [Morita 1956](https://doi.org/10.3792/pja/1195525434), *On closed mappings and dimension*


### Open-Cover Order Algebra, Cover Compatibility, and Nerve Realizations

`PaperLib.Topology.Dimension.CoverAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/CoverAlgebra.lean) · 51 public theorems · 9 definitions · 1,251 lines

Flags: 1 formalization caveat

Algebraic operations on finite open covers, reduced cover order $D(\mathcal{U}) = \dim(\mathcal{U}) - 1$, cover compatibility $f \succ \mathcal{U}$, nerve realizations into compact metric simplex skeletons, subadditivity $D(\mathcal{U} \vee \mathcal{V}) \le D(\mathcal{U}) + D(\mathcal{V})$ on normal spaces, binary open-cover refinements, and continuous/Lipschitz coordinate weights on pseudometric spaces.

**Main declarations**

- `Topology.finsetCoverInter`, `Topology.finsetCoverPreimage`, `Topology.finsetCoverInterFin`: binary joins, map preimages, and finite indexed joins of finite covers.
- `Topology.coverMinOrder`, `Topology.coverMinOrder_add_one_eq_coverDim`, `Topology.coverMinOrder_le_iff`, `Topology.coverMinOrder_mono_refinement`, `Topology.coverMinOrder_le_of_hasCoveringDimLE`, `Topology.coveringDim_eq_iSup_coverMinOrder`, `Topology.coverMinOrder_finsetCoverPreimage_le`: reduced cover order $D(\mathcal{U})$.
- `Topology.IsCoverCompatible`, `Topology.isCoverCompatible_iff_subspace`, `Topology.IsCoverCompatible.mono_refinement`, `Topology.IsCoverCompatible.finsetCoverInter`, `Topology.IsCoverCompatible.of_fiber_preimage`, `Topology.not_isCoverCompatible_cofinite_of_not_t2Space`: cover compatibility $f \succ \mathcal{U}$, compact-Hausdorff fiber criterion, and cofinite $T_1$ sharpness.
- `Topology.coverMinOrder_le_of_isCoverCompatible`, `Topology.coverMinOrder_le_iff_exists_isCoverCompatible`, `Topology.not_coverMinOrder_le_of_isCoverCompatible_nonHausdorff`: nerve realization theorem and non-Hausdorff target sharpness.
- `Topology.coverMinOrder_finsetCoverInter_le`, `Topology.coverMinOrder_finsetCoverInterFin_le`, `Topology.not_coverMinOrder_finsetCoverInter_le_zeroPointNat`: join subadditivity on normal spaces and `ZeroPointNat` sharpness.
- `Topology.exists_binary_open_cover_refinement`, `Topology.binaryCoverWeight`, `Topology.binaryCoverWeight_preimage_Iio_one`, `Topology.binaryCoverWeight_preimage_Ioi_zero`, `Topology.continuous_binaryCoverWeight`, `Topology.exists_lipschitzWith_binaryCoverWeight`: binary open-cover refinement and continuous/Lipschitz binary weights.

**Literature-linked results**

- *theorem, close match* — Characterization of minimum refinement order and covering dimension via U-compatible maps into compact metric polyhedra of dimension &lt;= k. (3 declarations; Alexandroff 1928)
- *theorem, close match* — Subadditivity of minimum refinement order under finite joins of open covers on normal spaces, binary open-cover decomposition, and continuity/Lipschitz regularity of binary distance weights. (5 declarations; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Alexandroff 1928](https://doi.org/10.1007/bf01451612), *Über den allgemeinen Dimensionsbegriff und seine Beziehungen zur elementaren geometrischen Anschauung*


### Cover Degree, Nerve Polyhedra, and Subadditivity

`PaperLib.Topology.Dimension.CoverDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/CoverDegree.lean) · 80 public theorems · 12 definitions · 1,153 lines

Flags: 3 formalization caveats

Finite-cover refinement combinatorics, cover order and degree, closed-cover and compatible-map characterizations via simplicial nerve polyhedra, and subadditivity under cover joins:

1. **Refinement, joins, ply, order, and degree**: `TopologicalSpace.Refines`, `coverImage`, `coverPreimage`, `coverJoin`, `finsetCoverJoin`, `coverPly`, `coverOrd`, `coverDeg`.
2. **Closed-cover characterization**: `TopologicalSpace.coverDeg_eq_sInf_isClosed` on normal spaces.
3. **Nerve polyhedra and compatible maps**: `TopologicalSpace.IsCoverCompatible`, `EuclideanSpace.simplexSkeleton`, `coverDeg_le_iff_exists_compactMetric_isCoverCompatible`.
4. **Subadditivity and witnesses**: `coverDeg_coverJoin_le`, `coverDeg_finsetCoverJoin_le_sum`, `coverDeg_bool_pair_eq_zero`, and `coverDeg_unitInterval_pair_eq_one`.

**Main declarations**

- `TopologicalSpace.Refines`, `coverImage`, `coverPreimage`, `coverJoin`, `finsetCoverJoin`, `coverPly`, `coverOrd`, `coverDeg`, `hasCoveringDimLE_iff_forall_coverDeg_le`, `coverDeg_eq_sup_of_pairwiseDisjoint_isOpen`, `coverDeg_eq_sInf_isClosed`.
- `TopologicalSpace.IsCoverCompatible`, `EuclideanSpace.simplexSkeleton`, `hasCoveringDimLE_simplexSkeleton_prod`, `coverDeg_le_iff_exists_compactMetric_isCoverCompatible`, `exists_compactMetric_coveringDim_eq_coverDeg`.
- `TopologicalSpace.coverDeg_coverJoin_le`, `coverDeg_finsetCoverJoin_le_sum`, `coverDeg_bool_pair_eq_zero`, `coverDeg_unitInterval_pair_eq_one`.

**Literature-linked results**

- *theorem, exact match* — Characterization of cover degree on normal spaces via closed refinements and barycentric nerve maps into simplex skeletons, with join subadditivity. (7 declarations; Alexandroff 1928)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Alexandroff 1928](https://doi.org/10.1007/bf01451612), *Über den allgemeinen Dimensionsbegriff und seine Beziehungen zur elementaren geometrischen Anschauung*


### Lebesgue Covering Dimension

`PaperLib.Topology.Dimension.CoveringDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/CoveringDimension.lean) · 81 public theorems · 10 definitions · 914 lines

Flags: 1 formalization caveat

Lebesgue covering dimension for general topological spaces without normality hypotheses:

1. **Core API**: `HasCoveringDimLT`, `HasCoveringDimLE`, `coveringDim`, and `HasFiniteCoveringDim`.
2. **Embeddings, witnesses, and Krull bridge**: closed embeddings, homeomorphisms, discrete/finite $T_1$ and preconnected $T_1$ bounds, `FinThreeWedge`, `ZeroPointNat`, and pure Krull dimension zero on $T_2$ spaces (`topologicalKrullDim_le_zero_of_t2Space`, `TauCeti.isPureDimensional_zero_of_t2Space`).
3. **Refinement order and closed sum theorems**: `HasCoverOrderLE`, open-cover refinements, relative closed shrinking, finite and locally finite closed sum theorems, closed-shell and disjoint open cover bounds, and Čech's open-subspace reduction.

**Main declarations**

- `HasCoveringDimLT`, `HasCoveringDimLE`, `coveringDim`, `HasFiniteCoveringDim`, `coveringDim_le_iff`, `coveringDim_lt_iff`, `coveringDim_eq_bot_iff`, `coveringDim_eq_top_iff`.
- `Topology.IsClosedEmbedding.coveringDim_le`, `Homeomorph.coveringDim_congr`, `Set.subtypeInterHomeomorph`, `Set.subtypePreimageHomeomorph`, `Set.subtypeImageHomeomorph`, `FinThreeWedge`, `ZeroPointNat`, `topologicalKrullDim_le_zero_of_t2Space`, `TauCeti.isPureDimensional_zero_of_t2Space`.
- `HasCoverOrderLE`, `hasCoveringDimLE_iff_forall_isOpenCover_exists_refinement`, `IsClosed.exists_open_shrinking_on_subset`, `LocallyFinite.coveringDim_eq_iSup_of_isClosed_cover`, `hasCoveringDimLT_of_closed_shells`, `forall_set_coveringDim_le_iff_forall_isOpen`.

**Literature-linked results**

- *theorem, close match* — Galois and refinement characterizations of Lebesgue covering dimension, closed-subspace monotonicity, finite and locally finite closed sum theorems, and Cech's open-subspace reduction. (9 declarations; Dowker 1947)
- *theorem, close match* — Vanishing of topological Krull dimension on nonempty Hausdorff spaces because irreducible closed subsets of T_2 spaces are singletons. (2 declarations; Hartshorne 1977)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Dowker 1947](https://doi.org/10.2307/2371848), *Mapping Theorems for Non-Compact Spaces*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Cover Order, Shrinking Equivalence, and Cozero Covering Dimension

`PaperLib.Topology.Dimension.CozeroCoveringDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/CozeroCoveringDimension.lean) · 50 public theorems · 6 definitions · 990 lines

Flags: 2 formalization caveats

This module develops the order of a family of subsets, the open-shrinking characterization of Lebesgue covering dimension across all values in `WithBot ℕ∞` (including `-1 = ⊥`), Katětov–Morita cozero covering dimension (`cozeroCoveringDim`, $\dim_0 X$), normal-space coincidence $\dim_0 X = \dim X$, normality from $\dim X \le 0$, and the Stone–Čech identities $\dim_0 X = \dim_0(\beta X) = \dim(\beta X)$ for arbitrary topological spaces.

**Main definitions**

- `TopologicalSpace.coverOrder`, `TopologicalSpace.setCoverOrder`: the order of an indexed family `F : ι → Set X` or set collection `ℱ : Set (Set X)` in `WithBot ℕ∞`.
- `TopologicalSpace.HasCozeroCoveringDimLT`, `TopologicalSpace.HasCozeroCoveringDimLE`, `TopologicalSpace.cozeroCoveringDim`, `TopologicalSpace.HasFiniteCozeroCoveringDim`: Katětov– Morita cozero covering dimension defined via finite covers by cozero sets.

**Main results**

- `TopologicalSpace.coverOrder_eq_bot_iff`, `TopologicalSpace.coverOrder_le_iff`, `TopologicalSpace.coverOrder_eq_top_iff`, `TopologicalSpace.coverOrder_eq_iff`, `TopologicalSpace.coverOrder_le_iff_forall_ncard_le`, `TopologicalSpace.coverOrder_eq_iff_forall_ncard_le`: exact characterizations of family order at `⊥`, `(n : ℕ)`, and `⊤`, together with pointwise multiplicity equivalences.
- `TopologicalSpace.coveringDim_le_iff_forall_isOpen_cover_exists_shrinking`, `TopologicalSpace.coveringDim_le_iff_forall_isOpen_cover_exists_refinement`, `TopologicalSpace.normalSpace_of_coveringDim_le_zero`, `TopologicalSpace.normalSpace_of_coveringDim_eq_zero`: shrinking and refinement characterizations of `coveringDim` across all `d : WithBot ℕ∞`, and normality at dimension `≤ 0`.
- `TopologicalSpace.hasCozeroCoveringDimLE_iff_forall_cozero_refinement`, `TopologicalSpace.cozeroCoveringDim_le_iff_forall_cozero_refinement`: refinement characterizations of `cozeroCoveringDim`.
- `TopologicalSpace.cozeroCoveringDim_eq_coveringDim_of_normalSpace`: coincidence $\dim_0 X = \dim X$ on normal spaces.
- `TopologicalSpace.cozeroCoveringDim_stoneCech`, `TopologicalSpace.cozeroCoveringDim_eq_coveringDim_stoneCech`, `TopologicalSpace.coveringDim_stoneCech_eq_cozeroCoveringDim`, `TopologicalSpace.cozeroCoveringDim_eq_cozeroCoveringDim_stoneCech_and_coveringDim`: Stone–Čech invariance $\dim_0 X = \dim_0(\beta X) = \dim(\beta X)$ for arbitrary topological spaces.
- `TopologicalSpace.cozeroCoveringDim_zeroPointNat`, `TopologicalSpace.cozeroCoveringDim_bool`, `TopologicalSpace.cozeroCoveringDim_ne_zero_real`: boundary and separation examples showing `cozeroCoveringDim ZeroPointNat = 0` despite `coveringDim ZeroPointNat = ⊤` and non-normality.

**Literature-linked results**

- *theorem, exact match* — Open-shrinking equivalence, coincidence dim_0 X = dim X on normal spaces, and Stone-Cech identities dim_0 X = dim_0(beta X) = dim(beta X) for arbitrary topological spaces. (7 declarations; Morita 1975)

**Sources**: [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Morita 1975](https://doi.org/10.4064/fm-87-1-31-52), *Čech cohomology and covering dimension for topological spaces*


### Topological Partitions, Cubes, Engelking's Partition Theorem, and Cubical Grid Replacement

`PaperLib.Topology.Dimension.CubePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/CubePartition.lean) · 78 public theorems · 11 definitions · 1,171 lines

Reusable theory of topological partitions and $\varepsilon$-partitions on pseudometric spaces, Engelking's cube partition theorem via Brouwer's fixed-point theorem, the iterated $\varepsilon$-partition theorem on $[0, B]^n$, and cubical grid subdivision and partition replacement for codimension-filtered grid complexes in `Fin n → ℝ`.

**Main declarations**

- `IsPartition`, `IsPartitionOn`, `isPartitionOn_univ_iff`, `isPartitionOn_empty`, `isPartitionOn_iff_isPartition_subtype`, `IsPartitionOn.preimage`, `IsPartitionOn.inter_left`.
- `Metric.IsEpsPartition`, `Metric.IsEpsPartitionOn`, `Metric.isScaleDisjointFamily_image_thicken`, `Metric.exists_epsPartitionOn_of_isScaleDisjointFamily`, `Metric.exists_isEpsPartitionOn_of_isScaleDisjointFamily`.
- `cubeSet`, `cubeFaceNeg`, `cubeFacePos`, `isCompact_cubeSet`, `convex_cubeSet`, `le_dist_of_mem_cubeFacePos_of_mem_cubeFaceNeg`.
- `exists_mem_cubeSet_of_forall_isPartitionOn`, `not_isPartitionOn_empty_cubeSet_one`, `Metric.exists_iterated_epsPartitionOn_cubeSet`.
- `cubeGridCell`, `cubeGridCellRelInt`, `cubeGridCellBoundary`, `isCompact_cubeGridCell`, `isConnected_cubeGridCell`, `dist_le_of_mem_cubeGridCell`, `eq_of_mem_cubeGridCellRelInt_of_mem_cubeGridCell`, `exists_isOpen_inter_eq_cubeGridCellRelInt`, `cubeSet_eq_biUnion_cubeGridCell`, `cubeGridCellBoundary_eq_biUnion`, `cubeGridCell_eq_biUnion_subdivide`, `exists_finset_cubeGridCell_cubeSet`, `exists_finset_cubeGridCell_of_biUnion_boundary`, `exists_finset_cubeGridCell_subdivide`, `Metric.exists_isPartitionOn_cubeGridBoundary`.

**Literature-linked results**

- *theorem, exact match* — Lebesgue-Brouwer-Engelking cube partition theorem (nonempty intersection of n partitions between opposite faces of [0, B]^n), iterated epsilon-partitions, and cubical grid boundary replacement. (4 declarations; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Eilenberg & Otto 1938](https://doi.org/10.4064/fm-31-1-149-153), *Quelques propriétés caractéristiques de la dimension*


### Metric Mesh Criteria, Staggered Coverings, and Lebesgue's Brick Covering Theorem

`PaperLib.Topology.Dimension.EuclideanDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/EuclideanDimension.lean) · 53 public theorems · 5 definitions · 738 lines

Flags: 1 formalization caveat

Continuous distance-to-complement partitions of unity and compact metric mesh characterizations of Lebesgue covering dimension on pseudometric spaces, Alexandroff's $\varepsilon$-mapping criterion on compact subsets, staggered interval coverings and the compact pseudometric interval product bound, and Lebesgue's brick covering theorem via the Knaster–Kuratowski–Mazurkiewicz simplex intersection theorem ($\dim([0, 1]^k) = \dim(\mathbb{R}^k) = k$).

**Main declarations**

- `Metric.openIndicatorDist`, `Metric.openCoverPartition`, `Metric.openCoverPartition_pos_iff`, `Metric.sum_openCoverPartition`, `Metric.hasCoveringDimLT_iff_forall_pos_exists_isOpen_cover`, `Metric.hasCoveringDimLT_of_forall_pos_exists_continuous_dist_lt`.
- `staggeredInterval`, `HasCoveringDimLE.prod_Icc`, `hasCoveringDimLE_euclideanSpace`, `not_hasCoveringDimLT_unitCube`, `coveringDim_unitCube`, `coveringDim_euclideanSpace`.

**Literature-linked results**

- *theorem, exact match* — Compact metric mesh characterization of covering dimension and Alexandroff's epsilon-mapping theorem. (5 declarations; Alexandroff 1928)
- *theorem, close match* — Lebesgue's brick covering theorem via staggered cube coverings and the Knaster-Kuratowski-Mazurkiewicz theorem, establishing dim([0, 1]^k) = dim(R^k) = k. (7 declarations; Knaster, Kuratowski & Mazurkiewicz 1929)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; Munkres 2000, *Topology*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Alexandroff 1928](https://doi.org/10.1007/bf01451612), *Über den allgemeinen Dimensionsbegriff und seine Beziehungen zur elementaren geometrischen Anschauung*; [Knaster, Kuratowski & Mazurkiewicz 1929](https://doi.org/10.4064/fm-14-1-132-137), *Ein Beweis des Fixpunktsatzes für n-dimensionale Simplexe*


### The Euclidean Moment Curve and Point Configurations in General Position

`PaperLib.Topology.Dimension.GeneralPosition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/GeneralPosition.lean) · 27 public theorems · 3 definitions · 606 lines

This module defines the real moment curve $t \mapsto (t, t^2, \dots, t^d)$ in finite-dimensional Euclidean space `EuclideanSpace ℝ (Fin d)` (`EuclideanSpace.momentCurve`) and the predicate of affine general position (`EuclideanSpace.InGeneralPosition`) for arbitrary indexed point families in `EuclideanSpace ℝ (Fin d)`.

**Main declarations**

- `EuclideanSpace.momentCurve`, `EuclideanSpace.momentCurve_def`, `EuclideanSpace.momentCurve_apply`, `EuclideanSpace.momentCurve_zero`: the real moment curve $t \mapsto (t, t^2, \dots, t^d)$ in `EuclideanSpace ℝ (Fin d)` and its coordinate API.
- `EuclideanSpace.momentCurve_apply_mem_Icc`, `EuclideanSpace.continuous_momentCurve`, `EuclideanSpace.momentCurve_injective`, `EuclideanSpace.momentCurve_injective_iff`: unit-interval coordinate bounds, continuity, and exact positive-dimension injectivity ($0 < d$) of `EuclideanSpace.momentCurve d`.
- `EuclideanSpace.affineIndependent_momentCurve`, `EuclideanSpace.affineIndependent_momentCurve_of_card_le`: affine independence of distinct points along `EuclideanSpace.momentCurve d` via Vandermonde determinants.
- `EuclideanSpace.InGeneralPosition`, `EuclideanSpace.inGeneralPosition_def`, `EuclideanSpace.inGeneralPosition_iff`, `EuclideanSpace.InGeneralPosition.affineIndependent`, `EuclideanSpace.InGeneralPosition.affineIndependent_of_card_le`: affine general position of indexed point families in `EuclideanSpace ℝ (Fin d)`.
- `EuclideanSpace.InGeneralPosition.comp_injective`, `EuclideanSpace.inGeneralPosition_comp_equiv_iff`, `EuclideanSpace.InGeneralPosition.injective`, `EuclideanSpace.InGeneralPosition.add_smul`, `EuclideanSpace.InGeneralPosition.sub_const`: reindexing invariance, positive-dimension injectivity, and affine-scaling invariance.
- `EuclideanSpace.inGeneralPosition_momentCurve`, `EuclideanSpace.inGeneralPosition_momentCurve_id`, `EuclideanSpace.not_inGeneralPosition_const`, `EuclideanSpace.exists_inGeneralPosition_fin_two`, `EuclideanSpace.exists_not_inGeneralPosition_fin_two`: moment-curve realizations and nontrivial positive and negative general-position witnesses.
- `EuclideanSpace.exists_inGeneralPosition_dist_lt`: arbitrary-$\eta$ perturbation of any finite point configuration in `EuclideanSpace ℝ (Fin d)` into general position.
- `EuclideanSpace.InGeneralPosition.disjoint_affineSpan_of_disjoint`, `EuclideanSpace.InGeneralPosition.disjoint_convexHull_of_disjoint`, `EuclideanSpace.InGeneralPosition.exists_pos_forall_le_norm_sub_convexHull`: disjointness and uniform positive Euclidean separation of $(k + 1)$-simplices in `EuclideanSpace ℝ (Fin (2 * k + 1))`.

**Literature-linked results**

- *theorem, exact match* — Affine independence along the moment curve via Vandermonde determinants, arbitrary-eta general-position perturbation, and disjointness of simplices of dimension &lt;= k in R^{2k+1}. (6 declarations; Matoušek 2002)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; Munkres 2000, *Topology*


### Szpilrajn's Hausdorff Dimension Inequality and Infinite-Dimensional Cubes

`PaperLib.Topology.Dimension.HausdorffDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/HausdorffDimension.lean) · 57 public theorems · 4 definitions · 681 lines

This module establishes Eilenberg's Lipschitz fiber zero-measure lemma and Szpilrajn's theorem bounding large inductive dimension and Lebesgue covering dimension by Hausdorff dimension on arbitrary metric spaces, assembles the five-invariant metric comparison chain $(\dim X)_+ \le (\mathrm{Ind}\,X)_+ \le \dim_{\mathrm{H}}(X) \le \underline{\dim}_{\mathrm{B}}(X) \le \overline{\dim}_{\mathrm{B}}(X)$, proves that infinite cubes $[0, 1]^\iota$ (in particular the Hilbert cube $[0, 1]^{\mathbb{N}}$) and infinite tori $\mathbb{T}^\iota$ have infinite covering dimension, and constructs the rational unit-interval witness $\mathbb{Q} \cap [0, 1]$ exhibiting a strict gap between topological/Hausdorff dimension ($0$) and lower box-counting dimension ($1$). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Topology.finPiIccHomeomorph`: canonical homeomorphism between `Fin k → Set.Icc (0 : ℝ) 1` and `Set.Icc (0 : Fin k → ℝ) 1`.
- `PaperLib.Topology.unitIntervalToAddCircle`, `PaperLib.Topology.piIccToUnitAddTorus`: half-period closed embeddings $[0, 1] \to \mathbb{R}/\mathbb{Z}$ and $[0, 1]^\iota \to \mathbb{T}^\iota$.
- `PaperLib.Topology.ratUnitInterval`: the rational unit interval $\mathbb{Q} \cap [0, 1] \subseteq \mathbb{R}$.

**Main results**

- `PaperLib.MeasureTheory.ae_hausdorffMeasure_fiber_eq_zero_of_lipschitzOnWith`, `PaperLib.MeasureTheory.ae_restrict_Ioo_hausdorffMeasure_fiber_eq_zero`, `PaperLib.MeasureTheory.exists_mem_Ioo_hausdorffMeasure_preimage_eq_zero`: Eilenberg's Lipschitz fiber zero-measure lemma.
- `PaperLib.Topology.hasLargeInductiveDimensionLT_of_hausdorffMeasure_univ_eq_zero`, `PaperLib.Topology.hasCoveringDimLT_of_hausdorffMeasure_univ_eq_zero`, `PaperLib.Topology.hasLargeInductiveDimensionLT_of_dimH_lt`, `PaperLib.Topology.hasCoveringDimLT_of_dimH_lt`, `PaperLib.Topology.hasLargeInductiveDimensionLE_of_dimH_le_nat`, `PaperLib.Topology.hasCoveringDimLE_of_dimH_le_nat`, `PaperLib.Topology.largeInductiveDimension_le_of_dimH_le_nat`, `PaperLib.Topology.coveringDim_le_of_dimH_le_nat`: Szpilrajn's Hausdorff dimension theorem for metric spaces.
- `PaperLib.Topology.toENNReal_unbotD_coveringDim_le_largeInductiveDimension`, `PaperLib.Topology.toENNReal_unbotD_largeInductiveDimension_le_dimH_univ`, `PaperLib.Topology.toENNReal_unbotD_coveringDim_le_dimH_univ`, `PaperLib.Topology.toENNReal_unbotD_coveringDim_le_lowerBoxDim_univ`, `PaperLib.Topology.toENNReal_unbotD_coveringDim_le_upperBoxDim_univ`, `PaperLib.Topology.dimH_univ_eq_top_of_coveringDim_eq_top`, `PaperLib.Topology.lowerBoxDim_univ_eq_top_of_coveringDim_eq_top`, `PaperLib.Topology.upperBoxDim_univ_eq_top_of_coveringDim_eq_top`: five-invariant metric hierarchy and infinite-dimension divergence.
- `PaperLib.Topology.coveringDim_fin_pi_Icc`, `PaperLib.Topology.coveringDim_pi_Icc_of_infinite`, `PaperLib.Topology.coveringDim_hilbertCube`, `PaperLib.Topology.not_hasFiniteCoveringDim_hilbertCube`, `PaperLib.Topology.coveringDim_unitAddTorus_of_infinite`, `PaperLib.Topology.coveringDim_unitAddTorus_nat`, `PaperLib.Topology.not_hasFiniteCoveringDim_unitAddTorus_nat`: infinite covering dimension of infinite cubes and tori.
- `PaperLib.Topology.coveringDim_ratUnitInterval`, `PaperLib.Topology.dimH_ratUnitInterval`, `PaperLib.Topology.lowerBoxDim_ratUnitInterval`, `PaperLib.Topology.upperBoxDim_ratUnitInterval`, `PaperLib.Topology.dimH_lt_lowerBoxDim_ratUnitInterval`, `PaperLib.Topology.toENNReal_unbotD_coveringDim_lt_lowerBoxDim_univ_ratUnitInterval`, `PaperLib.Topology.coveringDim_image_ratCast_Icc`, `PaperLib.Topology.dimH_image_ratCast_Icc`, `PaperLib.Topology.lowerBoxDim_image_ratCast_Icc`: strict-gap witness $\mathbb{Q} \cap [0, 1]$.

**Literature-linked results**

- *theorem, exact match* — Lipschitz fiber zero-measure lemma and Szpilrajn's inequality dim X &lt;= Ind X &lt;= dim_H X &lt;= lowerBoxDim X &lt;= upperBoxDim X on metric spaces. (7 declarations; Szpilrajn 1937)
- *theorem, close match* — Infinite covering dimension of infinite cubes (including the Hilbert cube) and infinite tori, and strict separation 0 = dim = dim_H &lt; 1 = lowerBoxDim on Q cap [0, 1]. (7 declarations; Engelking 1995)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Szpilrajn 1937](https://doi.org/10.4064/fm-28-1-81-89), *La dimension et la mesure*


### Covering Dimension of the Hilbert Cube and Open Subsets

`PaperLib.Topology.Dimension.HilbertCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/HilbertCube.lean) · 25 public theorems · 1 definitions · 349 lines

This module develops scaled Hilbert cube homeomorphisms, Urysohn embeddings of compact metrizable spaces, closed finite-cube embeddings into nonempty open subsets of `TopologicalSpace.HilbertCube`, infinite Lebesgue covering dimension of `TopologicalSpace.HilbertCube` and its nonempty open subsets, and transfer of infinite covering dimension to Hausdorff spaces and subsets containing a topologically embedded copy of the Hilbert cube. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TopologicalSpace.scaledHilbertCubeHomeomorph`: coordinatewise affine homeomorphism $\prod_{n \in \mathbb{N}} [a_n, b_n] \simeq_t [0, 1]^{\mathbb{N}}$ for real sequences `a n < b n`.

**Main results**

- `TopologicalSpace.scaledHilbertCubeHomeomorph_def`, `TopologicalSpace.coe_scaledHilbertCubeHomeomorph_apply`, `TopologicalSpace.coe_scaledHilbertCubeHomeomorph_symm_apply`: definitional formula and real coordinate coercions for `TopologicalSpace.scaledHilbertCubeHomeomorph`.
- `TopologicalSpace.exists_isEmbedding_hilbertCube_of_compact`: every compact metrizable space admits a topological embedding into `TopologicalSpace.HilbertCube`.
- `Topology.IsEmbedding.isClosedEmbedding_of_compact`: every topological embedding from a compact space into a Hausdorff space is a closed topological embedding.
- `IsOpen.exists_isClosedEmbedding_unitCube_pi`, `IsOpen.not_hasCoveringDimLE_hilbertCube`, `IsOpen.not_hasFiniteCoveringDim_hilbertCube`, `IsOpen.coveringDim_eq_top_hilbertCube`: closed embeddings of $[0, 1]^k$ into nonempty open subsets $U \subseteq [0, 1]^{\mathbb{N}}$ and $\dim U = \top$.
- `TopologicalSpace.not_hasCoveringDimLE_hilbertCube`, `TopologicalSpace.not_hasFiniteCoveringDim_hilbertCube`, `TopologicalSpace.coveringDim_hilbertCube`: infinite Lebesgue covering dimension of `TopologicalSpace.HilbertCube` ($\dim([0, 1]^{\mathbb{N}}) = \top$).
- `coveringDim_eq_top_of_exists_isClosedEmbedding_unitCube`, `Topology.IsClosedEmbedding.coveringDim_eq_top_of_hilbertCube`, `Topology.IsEmbedding.coveringDim_eq_top_of_hilbertCube`, `coveringDim_eq_top_of_continuous_injective_hilbertCube`, `coveringDim_eq_top_of_isEmbedding_hilbertCube_subset`, `coveringDim_subtype_eq_top_of_isEmbedding_hilbertCube`, `IsOpen.coveringDim_eq_top_of_inter_hilbertCube`, `IsOpen.coveringDim_eq_top_of_isEmbedding_hilbertCube`, `IsOpen.coveringDim_eq_top_of_hilbertCube_embedding`: infinite covering dimension for Hausdorff spaces and subspaces containing or openly meeting an embedded Hilbert cube.
- `TopologicalSpace.coveringDim_hilbertCube_halfOpen`, `TopologicalSpace.coveringDim_singleton_hilbertCube`, `coveringDim_unitCube_pi_ne_top`, `coveringDim_unitCube_pi_one_ne_top`: nontrivial positive and sharpness examples.

**Literature-linked results**

- *theorem, close match* — Urysohn's embedding of every compact metrizable space as a closed subspace of the Hilbert cube [0, 1]^N. (2 declarations; Urysohn 1925)
- *theorem, exact match* — Closed finite-cube embeddings into every nonempty open subset of the Hilbert cube and infinite covering dimension of the Hilbert cube and its nonempty open subsets. (5 declarations; Engelking 1995)

**Sources**: Engelking 1989, *General Topology*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Chapman 1976](https://doi.org/10.1090/cbms/028), *Lectures on Hilbert Cube Manifolds*; [Urysohn 1925](https://doi.org/10.1007/bf01208661), *Zum Metrisationsproblem*; [Anderson 1967](https://doi.org/10.1090/s0002-9947-1967-0205212-3), *Topological Properties of the Hilbert Cube and the Infinite Product of Open Intervals*


### Hurewicz's Finite-Fiber Mapping Theorem

`PaperLib.Topology.Dimension.HurewiczFiniteFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/HurewiczFiniteFiber.lean) · 23 public theorems · 1 definitions · 492 lines

Hurewicz's theorem on dimension-raising continuous surjections from compact zero-dimensional spaces: if `f : A → M` is a continuous surjection from a compact zero-dimensional space `A` onto a Hausdorff space `M` (automatically compact and hence normal) such that every fiber `f ⁻¹' {y}` is finite of cardinality at most `n`, then `HasCoveringDimLT M n` holds. Equivalently, whenever `¬ HasCoveringDimLT M n` (in particular, whenever `(n : WithBot ℕ∞) ≤ coveringDim M`), there exists a point `y : M` whose fiber contains at least `n + 1` distinct points of `A`.

**Main results**

- `Topology.hasCoveringDimLT_of_zeroDimensionalSpace_of_ncard_preimage_le`, `Topology.hasCoveringDimLE_of_zeroDimensionalSpace_of_ncard_preimage_le`, `Topology.coveringDim_le_of_zeroDimensionalSpace_of_ncard_preimage_le`, `Topology.hasCoveringDimLT_of_totallyDisconnectedSpace_of_ncard_preimage_le`, `Topology.hasCoveringDimLE_of_totallyDisconnectedSpace_of_ncard_preimage_le`, `Topology.coveringDim_le_of_totallyDisconnectedSpace_of_ncard_preimage_le`: contrapositive covering dimension upper bounds from bounded finite fibers.
- `Topology.hurewicz_finite_fiber_of_zeroDimensionalSpace`, `Topology.hurewicz_finite_fiber_of_coveringDim_ge`, `Topology.exists_finset_fiber_of_zeroDimensionalSpace`, `Topology.hurewicz_finite_fiber_of_totallyDisconnectedSpace_of_not_hasCoveringDimLT`, `Topology.hurewicz_finite_fiber_of_totallyDisconnectedSpace`, `Topology.exists_finset_fiber_of_totallyDisconnectedSpace`: Hurewicz's finite-fiber theorem for compact zero-dimensional domains and compact Hausdorff totally disconnected domains.
- `Topology.zeroDimensionalSpace_cantorSet`, `Topology.zeroDimensionalSpace_of_subset_cantorSet`, `Topology.hurewicz_finite_fiber_cantorSet`, `Topology.exists_finset_fiber_cantorSet`: specializations to closed subsets of the ternary Cantor set `cantorSet`.
- `Topology.coveringDim_Icc_zero_one`, `Topology.exists_continuous_surjective_cantorSet_Icc`, `Topology.exists_finite_fiber_cantorSet_Icc`, `Topology.not_hurewicz_finite_fiber_bool`, `Topology.exists_nontrivial_compact_zeroDim_coveringDim_sharp`, `Topology.exists_nontrivial_compact_t2_not_zeroDim_no_two_fiber`, `Topology.exists_nontrivial_noncompact_zeroDim_t2_no_two_fiber`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Hurewicz's finite-fiber theorem: any continuous surjection f : A -> M from a compact zero-dimensional space onto a Hausdorff space with fibers of size &lt;= n forces dim M &lt;= n - 1. (7 declarations; Hurewicz & Wallman 1941)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Large Inductive Dimension, Ultranormality, and Disjoint Open Unions

`PaperLib.Topology.Dimension.InductiveDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/InductiveDimension.lean) · 65 public theorems · 6 definitions · 700 lines

Flags: 1 formalization caveat

Large inductive dimension $\mathrm{Ind}(X)$, ultranormality, separation and Galois criteria for small and large inductive dimensions, $T_1$ comparison, and invariance under disjoint open unions and products with nonempty discrete spaces.

**Main declarations**

- `UltranormalSpace`, `HasLargeInductiveDimensionLT`, `HasLargeInductiveDimensionLE`, `largeInductiveDimension`, `hasLargeInductiveDimensionLT_succ_iff`, `hasSmallInductiveDimensionLT_succ_iff`, `hasLargeInductiveDimensionLE_zero_iff_ultranormalSpace`.
- `largeInductiveDimension_le_iff`, `Topology.IsClosedEmbedding.largeInductiveDimension_le`, `Pi.instZeroDimensionalSpace`, `smallInductiveDimension_le_largeInductiveDimension`, `sigmaFrontierHomeomorph`, `smallInductiveDimension_sigma`, `largeInductiveDimension_sigma`, `coveringDim_sigma`, `prodDiscreteHomeomorphSigma`, `coveringDim_prod_discrete`.

**Literature-linked results**

- *theorem, close match* — Galois and closed-subspace properties of large inductive dimension, comparison ind X &lt;= Ind X on T_1 spaces, and invariance of ind, Ind, and dim under disjoint open unions and products with nonempty discrete spaces. (13 declarations; Dowker 1953)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Dowker 1953](https://doi.org/10.1093/qmath/4.1.267), *Inductive dimension of completely normal spaces*


### Strongly Countable-Dimensional and Weakly Infinite-Dimensional Spaces

`PaperLib.Topology.Dimension.InfiniteDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/InfiniteDimension.lean) · 28 public theorems · 11 definitions · 1,259 lines

Foundational theory of transfinite / infinite-dimensional topological spaces:

1. **Strongly countable-dimensional spaces (`IsStronglyCountableDim`)**: spaces expressible as a countable union of closed subspaces of finite Lebesgue covering dimension, closed-embedding and homeomorphism permanence, and the countable closed sum theorem.
2. **Weakly infinite-dimensional spaces (`IsWeaklyInfiniteDim`)**: Alexandrov–Smirnov weak infinite-dimensionality, compact finite-stage characterization, closed-embedding and homeomorphism permanence, the Eilenberg–Otto closed-subset separator theorem, and the proof that every normal strongly countable-dimensional space and every countable union of zero-dimensional subspaces in a completely normal space is weakly infinite-dimensional.
3. **Transfinite and infinite-dimensional hierarchy separations**: explicit constructions showing that:
- the one-point compactification of $\bigsqcup_{m \in \mathbb{N}} [0, 1]^m$ is compact Hausdorff and strongly countable-dimensional yet fails `HasFiniteCoveringDim`;
- the eventually-irrational Hilbert cube subspace `EventuallyIrrationalCube` is weakly infinite-dimensional yet fails `IsStronglyCountableDim`;
- the full Hilbert cube $[0, 1]^{\mathbb{N}}$ is not weakly infinite-dimensional.

**Main declarations**

- `IsStronglyCountableDim`, `isStronglyCountableDim_def`, `isStronglyCountableDim_iff`, `isStronglyCountableDim_of_hasCoveringDimLE`, `isStronglyCountableDim_of_hasFiniteCoveringDim`, `Topology.IsClosedEmbedding.isStronglyCountableDim`, `IsClosed.isStronglyCountableDim`, `Homeomorph.isStronglyCountableDim_iff`, `Homeomorph.isStronglyCountableDim`, `isStronglyCountableDim_of_countable_isClosed_cover`.
- `IsWeaklyInfiniteDim`, `isWeaklyInfiniteDim_def`, `isWeaklyInfiniteDim_iff`, `isWeaklyInfiniteDim_iff_exists_fin_iInter_eq_empty`, `Topology.IsClosedEmbedding.isWeaklyInfiniteDim`, `IsClosed.isWeaklyInfiniteDim`, `Homeomorph.isWeaklyInfiniteDim_iff`, `Homeomorph.isWeaklyInfiniteDim`, `HasCoveringDimLE.exists_isOpen_partition_iUnion_superset_of_isClosed`, `IsStronglyCountableDim.isWeaklyInfiniteDim`, `HasFiniteCoveringDim.isWeaklyInfiniteDim`, `HasCoveringDimLE.isWeaklyInfiniteDim`, `IsWeaklyInfiniteDim.of_countable_iUnion_hasCoveringDimLE_zero`.
- `DisjointUnitCubeUnion`, `CompactDisjointUnitCubeSum`, `isStronglyCountableDim_compactDisjointUnitCubeSum`, `not_hasFiniteCoveringDim_compactDisjointUnitCubeSum`, `EventuallyIrrationalCube`, `isWeaklyInfiniteDim_eventuallyIrrationalCube`, `not_isStronglyCountableDim_eventuallyIrrationalCube`, `HilbertCube`, `not_isWeaklyInfiniteDim_hilbertCube`.

**Literature-linked results**

- *theorem, close match* — Hierarchy finite covering dimension => strongly countable-dimensional => weakly infinite-dimensional on normal spaces, together with strict separation witnesses and non-weak-infinite-dimensionality of the Hilbert cube. (9 declarations; Pol 1981)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Pol 1981](https://doi.org/10.1090/s0002-9939-1981-0614892-2), *A Weakly Infinite-Dimensional Compactum which is not Countable-Dimensional*


### Topological Krull Dimension, Open-Closed Excision, and Locally Trivial Fibrations

`PaperLib.Topology.Dimension.KrullFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/KrullFibration.lean) · 55 public theorems · 6 definitions · 920 lines

Reusable Layer 3 infrastructure for `topologicalKrullDim` and `TauCeti.IsPureDimensional`:

1. **`WithBot ℕ∞` arithmetic and emptiness API**: `⊥ + d = ⊥`, finite-shift distribution over `max` and arbitrary `⨆` (including empty index types), left-base finite-shift cancellation with `⊥`/`⊤` sharpness witnesses, and `topologicalKrullDim X = ⊥ ↔ IsEmpty X`.
2. **Open-closed excision and pure dimension**: `Topology.IsClosedEmbedding.topologicalKrullDim_le`, `Topology.IsOpenEmbedding.topologicalKrullDim_le`, `HasOpenFullKrullDim` (every nonempty open trace of an irreducible component has full Krull dimension, stable under homeomorphism and open embeddings, automatic on $T_2$ spaces), open-closed excision `topologicalKrullDim X = max (topologicalKrullDim ↥U) (topologicalKrullDim ↥(Uᶜ))`, and exact Krull dimension of nonempty pure-dimensional spaces and their nonempty open subsets.
3. **Locally trivial fibrations and Deligne–Lusztig recurrence**: local-to-global relative Krull dimension over an open cover of the base, locally trivial fiber-bundle dimension and nonemptiness transfer, and combined open-closed excision-fibration bounds.
4. **Finite upper-set Alexandroff spaces**: $T_0$ and quasi-sobriety of finite upper-set posets, the order isomorphism `P ≃o IrreducibleCloseds P` via `a ↦ Set.Iic a`, preservation under products, concrete `[Nontrivial]` `AlexandroffChain n` of arbitrary finite Krull dimension `n` with product additivity `dim (AlexandroffChain m × AlexandroffChain n) = m + n`, and the Sierpiński sharpness counterexample `AlexandroffChain 1` where `HasOpenFullKrullDim` and open-closed excision fail (`0 < 1`).

**Main declarations**

- `WithBot.bot_add_natCast`, `WithBot.max_add_natCast`, `WithBot.iSup_add_natCast`, `WithBot.natCast_add_le_natCast_add_iff`, `WithBot.natCast_add_inj`, `WithBot.top_add_one_eq_top_add_zero`, `WithBot.bot_add_one_eq_bot_add_zero`
- `topologicalKrullDim_eq_bot_iff`, `topologicalKrullDim_eq_bot`, `topologicalKrullDim_ne_bot_iff`, `bot_lt_topologicalKrullDim_iff`, `topologicalKrullDim_nonneg_iff`, `topologicalKrullDim_nonneg`
- `Topology.IsClosedEmbedding.topologicalKrullDim_le`, `Topology.IsOpenEmbedding.topologicalKrullDim_le`
- `HasOpenFullKrullDim`, `HasOpenFullKrullDim.homeomorph`, `HasOpenFullKrullDim.of_isOpenEmbedding`, `hasOpenFullKrullDim_iff_forall_of_isOpenEmbedding`, `HasOpenFullKrullDim.of_t2Space`, `topologicalKrullDim_eq_max_of_isOpen`, `topologicalKrullDim_eq_max_of_isClosed`
- `TauCeti.IsPureDimensional.topologicalKrullDim_eq`, `TauCeti.IsPureDimensional.topologicalKrullDim_isOpen_eq`
- `topologicalKrullDim_eq_add_of_openCover_preimage`, `topologicalKrullDim_le_add_of_openCover_preimage`, `topologicalKrullDim_eq_add_of_localTriv`, `nonempty_iff_of_localTriv`, `topologicalKrullDim_eq_max_add_of_isOpen_partition`, `topologicalKrullDim_le_add_of_isOpen_partition_le`
- `Topology.IsUpperSet.t0Space`, `Topology.IsUpperSet.quasiSober_of_finite`, `Topology.IsUpperSet.orderIsoIrreducibleCloseds`, `Topology.IsUpperSet.topologicalKrullDim_eq_krullDim`, `Topology.IsUpperSet.prod`, `AlexandroffChain`, `topologicalKrullDim_alexandroffChain`, `topologicalKrullDim_alexandroffChain_prod`, `sierpinski_excision_gap`, `not_hasOpenFullKrullDim_alexandroffChain_one`

**Literature-linked results**

- *theorem, close match* — Open-closed excision for topological Krull dimension under HasOpenFullKrullDim, additivity along locally trivial fibrations, poset-chain identification on finite upper-set spaces, and the Sierpinski excision-failure witness. (10 declarations; Grothendieck 1964)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Bourbaki 1989, *Commutative Algebra. Chapters 1–7*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas. (Première partie). Rédigé avec la collaboration de J. Dieudonné*


### Local Covering Dimension and Non-Compact Interval Products

`PaperLib.Topology.Dimension.LocalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/LocalDimension.lean) · 61 public theorems · 8 definitions · 798 lines

Flags: 1 formalization caveat

Dowker's local covering dimension $\mathrm{locdim}\,X$, coincidence $\mathrm{locdim}\,X = \dim X$ on paracompact and metacompact (weakly paracompact) normal spaces, dyadic-ternary unit bricks on $[0, 1]$, countable locally finite open shrinking, interval product bounds $\dim(X \times J) \le \dim X + 1$ for paracompact $R_1$ spaces $X$, and exact dimensions of $\mathbb{R}$, $[a, b]$, and $(a, b)$.

**Main declarations**

- `HasLocalCoveringDimLT`, `HasLocalCoveringDimLE`, `localCoveringDim`, `localCoveringDim_le_iff`, `localCoveringDim_eq_coveringDim_of_paracompact`, `localCoveringDim_eq_coveringDim_of_metacompact_normal`.
- `dyadicTernaryNode`, `closedUnitBrick`, `LocallyFinite.exists_open_shrinking_of_hasCoveringDimLT`, `coveringDim_prod_Icc_le`, `coveringDim_prod_real_le`, `coveringDim_prod_Ioo_le`, `coveringDim_real`, `localCoveringDim_real`, `smallInductiveDimension_real`, `largeInductiveDimension_real`, `coveringDim_Icc_of_lt`, `coveringDim_Ioo_of_lt`.

**Literature-linked results**

- *theorem, exact match* — Coincidence locdim X = dim X on paracompact Hausdorff/R_1 spaces and on metacompact (weakly paracompact) normal spaces. (4 declarations; Dowker 1955)
- *theorem, close match* — Interval product bound dim(X x J) &lt;= dim X + 1 for paracompact spaces and exact evaluation dim R = locdim R = ind R = Ind R = 1. (10 declarations; Morita 1953)

**Sources**: [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; Engelking 1989, *General Topology*; [Dowker 1955](https://doi.org/10.1093/qmath/6.1.101), *Local dimension of normal spaces*; [Morita 1953](https://doi.org/10.2307/2372449), *On the Dimension of Product Spaces*


### Hurewicz's Dimension-Preserving Metric Compactification

`PaperLib.Topology.Dimension.MetricCompactification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/MetricCompactification.lean) · 44 public theorems · 6 definitions · 839 lines

Hurewicz's metric compactification via Baire category on `X →ᵇ hilbertCubeLpSet`:

1. `hilbertCubeToLp` ($z \mapsto (2^{-n} z_n)_n$) embeds $[0, 1]^{\mathbb{N}}$ onto compact convex `hilbertCubeLpSet` $\subseteq \ell^\infty(\mathbb{N})$, making `X →ᵇ hilbertCubeLpSet` Baire.
2. `hurewiczDimDenseSet` ($\mathcal{D}_n$) and `hurewiczSepDenseSet` ($\mathcal{S}_{B_1, B_2}$) are open and dense via moment-curve $k$-skeleton approximations and Urysohn perturbations.
3. Every separable metrizable $X$ with `HasCoveringDimLE X k` embeds densely into a compact metric space $Z$ satisfying `HasCoveringDimLE Z k` and $\dim Z = \dim X$.

**Main declarations**

- `hilbertCubeToLp`, `hilbertCubeLpSet`, `hilbertCubeToLpHomeomorph`, `isCompact_hilbertCubeLpSet`, `convex_hilbertCubeLpSet`, `hurewiczDimDenseSet`, `hurewiczSepDenseSet`, `dense_hurewiczDimDenseSet`, `dense_hurewiczSepDenseSet`, `exists_compactMetric_denseEmbedding_hasCoveringDimLE`, `exists_compactMetric_denseEmbedding_coveringDim_eq`.

**Literature-linked results**

- *theorem, exact match* — Hurewicz's compactification theorem: every separable metrizable space X of finite covering dimension embeds densely into a compact metric space Z with dim Z = dim X. (8 declarations; Hurewicz 1930)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; Engelking 1989, *General Topology*; [Hurewicz 1930](https://doi.org/10.1007/bf01696770), *Über Einbettung separabler Räume in gleichdimensionale kompakte Räume*


### Michael's Zero-Dimensional Selection Theorem and Zero-Dimensional Extensors

`PaperLib.Topology.Dimension.MichaelSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/MichaelSelection.lean) · 29 public theorems · 4 definitions · 696 lines

This module establishes ultraparacompactness (precise pairwise disjoint clopen refinements of open covers) for paracompact Hausdorff spaces of Lebesgue covering dimension at most $0$, develops lower semicontinuous set-valued maps (`TopologicalSpace.IsLowerSemicontinuousSetValued`), proves Ernest Michael's zero-dimensional continuous selection theorem (1956) and its closed-subset selection extension corollary under standard Lean axioms, and develops absolute extensors for compact Hausdorff zero-dimensional spaces (`TopologicalSpace.IsAbsoluteExtensorForCompactZeroDim`) and for spaces of covering dimension at most $0$ (`TopologicalSpace.IsAbsoluteExtensorForZeroDim`), together with non-degenerate Cantor-cube witnesses on $\mathbb{N} \to \mathrm{Bool}$.

**Main declarations**

- `TopologicalSpace.IsLowerSemicontinuousSetValued`, `TopologicalSpace.isLowerSemicontinuousSetValued_def`, `TopologicalSpace.isLowerSemicontinuousSetValued_iff`, `TopologicalSpace.isLowerSemicontinuousSetValued_iff_forall`, `TopologicalSpace.IsLowerSemicontinuousSetValued.comp_continuous`, `TopologicalSpace.isLowerSemicontinuousSetValued_Icc_of_continuous`: lower semicontinuous set-valued maps, pointwise neighborhood characterization, continuous precomposition, and closed-interval examples.
- `TopologicalSpace.exists_disjoint_clopen_refinement_of_coveringDim_zero`, `TopologicalSpace.exists_disjoint_clopen_refinement_of_compact_zeroDimensional`: precise pairwise disjoint clopen refinements of open covers.
- `TopologicalSpace.exists_continuous_selection_of_isLowerSemicontinuousSetValued`, `TopologicalSpace.exists_continuous_selection_of_isCompletelyMetrizableSpace`, `TopologicalSpace.exists_continuous_selection_compact_zeroDimensional`, `TopologicalSpace.exists_continuous_selection_extend`: Michael's zero-dimensional continuous selection theorem and extension of partial continuous selections from closed subsets.
- `TopologicalSpace.IsAbsoluteExtensorForCompactZeroDim`, `TopologicalSpace.isAbsoluteExtensorForCompactZeroDim_def`, `TopologicalSpace.isAbsoluteExtensorForCompactZeroDim_iff`, `TopologicalSpace.IsAbsoluteExtensorForCompactZeroDim.of_homeomorph`, `TopologicalSpace.IsAbsoluteExtensorForCompactZeroDim.prod`, `TopologicalSpace.isAbsoluteExtensorForCompactZeroDim_pi`, `TopologicalSpace.isAbsoluteExtensorForCompactZeroDim_bool`, `TopologicalSpace.isAbsoluteExtensorForCompactZeroDim_pi_bool`, `TopologicalSpace.isAbsoluteExtensorForCompactZeroDim_of_isCompletelyMetrizableSpace`, `TopologicalSpace.isAbsoluteExtensorForCompactZeroDim_of_complete_metric`: absolute extensors for compact Hausdorff zero-dimensional spaces.
- `TopologicalSpace.IsAbsoluteExtensorForZeroDim`, `TopologicalSpace.isAbsoluteExtensorForZeroDim_def`, `TopologicalSpace.isAbsoluteExtensorForZeroDim_iff`, `TopologicalSpace.IsAbsoluteExtensorForZeroDim.to_compact`, `TopologicalSpace.IsAbsoluteExtensorForZeroDim.of_homeomorph`, `TopologicalSpace.isAbsoluteExtensorForZeroDim_pi`, `TopologicalSpace.isAbsoluteExtensorForZeroDim_bool`, `TopologicalSpace.isAbsoluteExtensorForZeroDim_pi_bool`: absolute extensors for spaces of covering dimension at most $0$.
- `TopologicalSpace.exists_nontrivial_clopen_refinement_cantor`, `TopologicalSpace.exists_nontrivial_selection_cantor`: non-vacuity witnesses on $\mathbb{N} \to \mathrm{Bool}$.

**Literature-linked results**

- *theorem, exact match* — Michael's zero-dimensional selection theorem: every lower semicontinuous carrier with nonempty closed values in a completely metrizable space on a paracompact Hausdorff space with dim X &lt;= 0 admits a continuous selection. (5 declarations; Michael 1956)
- *theorem, close match* — Product closure of AE(0) and the AE(0) property for completely metrizable spaces and Cantor cubes. (3 declarations; Shchepin 1981)

**Sources**: Engelking 1989, *General Topology*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Michael 1956](https://doi.org/10.2307/1969615), *Continuous Selections. I*; [Michael 1956](https://doi.org/10.2307/1969603), *Continuous Selections. II*; [Shchepin 1981](https://doi.org/10.1070/rm1981v036n03abeh004247), *Functors and uncountable powers of compacta*


### Euclidean Minkowski Volume, Thickening Bounds, and Box-Counting Dimension

`PaperLib.Topology.Dimension.MinkowskiVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/MinkowskiVolume.lean) · 32 public theorems · 0 definitions · 1,220 lines

This module develops Euclidean $\delta$-thickening geometry, annulus and boundary-shell positivity, two-sided volume-covering / packing bounds, and exact Minkowski volume characterizations of the upper and lower box-counting dimensions (`Metric.upperBoxDim` and `Metric.lowerBoxDim`) on `EuclideanSpace ℝ (Fin n)`.

**Main declarations**

- `PaperLib.Metric.coveringNumber_ne_top_of_isBounded`: finiteness of internal covering numbers for bounded subsets of proper metric spaces.
- `PaperLib.EuclideanSpace.thickening_sdiff_subset_frontier`: for any subset $S$ of a real normed space and $r \in \mathbb{R}$, `Metric.thickening r S \ S ⊆ Metric.thickening r (frontier S)`.
- `PaperLib.EuclideanSpace.volume_thickening_pos`, `PaperLib.EuclideanSpace.volume_thickening_lt_top`: positivity and finiteness of `volume (Metric.thickening r ω)`.
- `PaperLib.EuclideanSpace.volume_thickening_sdiff_thickening_pos`, `PaperLib.EuclideanSpace.volume_thickening_sdiff_pos`, `PaperLib.EuclideanSpace.volume_thickening_sdiff_lt_top`: strict positivity of annulus and shell volumes `volume (Metric.thickening r S \ Metric.thickening ρ S)` ($0 < \rho < r$) and `volume (Metric.thickening r S \ S)` ($0 < r$) for $1 \le n$ and bounded nonempty $S \subseteq \mathbb{R}^n$, together with finiteness.
- `PaperLib.EuclideanSpace.volume_thickening_le_coveringNumber_mul`, `PaperLib.EuclideanSpace.coveringNumber_mul_le_volume_thickening`: two-sided covering/packing bounds between `volume (Metric.thickening r ω)` and `Metric.coveringNumber (Real.toNNReal r) ω`.
- `PaperLib.EuclideanSpace.hasBoxScaling_dim_of_isBounded`, `PaperLib.EuclideanSpace.upperBoxDim_le_dim`, `PaperLib.EuclideanSpace.lowerBoxDim_le_dim`: ambient dimension upper bounds $\underline{\dim}_{\mathrm{B}}(\omega) \le \overline{\dim}_{\mathrm{B}}(\omega) \le n$ for bounded $\omega \subseteq \mathbb{R}^n$.
- `PaperLib.EuclideanSpace.upperBoxDim_eq_ofReal_dim_sub_liminf_log_volume`, `PaperLib.EuclideanSpace.upperBoxDim_eq_dim_sub_liminf_log_volume`, `PaperLib.EuclideanSpace.lowerBoxDim_eq_ofReal_dim_sub_limsup_log_volume`, `PaperLib.EuclideanSpace.lowerBoxDim_eq_dim_sub_limsup_log_volume`: exact Minkowski volume dimension identities for bounded nonempty $\omega \subseteq \mathbb{R}^n$.
- `PaperLib.EuclideanSpace.hasBoxScaling_of_volume_thickening_le`, `PaperLib.EuclideanSpace.upperBoxDim_le_of_finiteDim`, `PaperLib.EuclideanSpace.toReal_upperBoxDim_le_of_finiteDim`, `PaperLib.EuclideanSpace.upperBoxDim_le_of_limsup_volume_div_rpow_lt_top`, `PaperLib.EuclideanSpace.toReal_upperBoxDim_le_of_limsup_volume_div_rpow_lt_top`: finite $k$-dimensional upper Minkowski volume criteria.
- `PaperLib.EuclideanSpace.tendsto_log_volume_thickening_div_log_singleton_fin_one`, `PaperLib.EuclideanSpace.minkowskiVolumeDim_singleton_fin_one`, `PaperLib.EuclideanSpace.volume_thickening_unitInterval_fin_one`, `PaperLib.EuclideanSpace.tendsto_log_volume_thickening_div_log_unitInterval_fin_one`, `PaperLib.EuclideanSpace.upperBoxDim_unitInterval_fin_one`, `PaperLib.EuclideanSpace.lowerBoxDim_unitInterval_fin_one`, `PaperLib.EuclideanSpace.volume_thickening_sdiff_unitInterval_fin_one`, `PaperLib.EuclideanSpace.upperBoxDim_univ_fin_one`, `PaperLib.EuclideanSpace.lowerBoxDim_univ_fin_one`, `PaperLib.EuclideanSpace.volume_thickening_univ_fin_one`, `PaperLib.EuclideanSpace.volume_thickening_sdiff_singleton_fin_zero`: concrete positive, negative, and dimensional sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Establishes two-sided Lebesgue volume bounds for open r-thickenings in Euclidean n-space and proves the Minkowski-Bouligand identities expressing upper and lower box-counting dimensions via log-volume asymptotics. (7 declarations; Mattila 1995; Falconer 2003)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*


### The Nöbeling–Pontryagin and Finite-Group Mostow Embedding Theorems

`PaperLib.Topology.Dimension.NobelingPontryagin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/NobelingPontryagin.lean) · 65 public theorems · 10 definitions · 888 lines

Barycentric open-cover nerve maps, the compact and general Nöbeling–Pontryagin topological embedding theorems into $\mathbb{R}^{2k+1}$, inverse stereographic projection and embeddings into $S^{2k+1}$, exact dimension $\dim(S^k) = k$ and sharpness at $k = 0$, and the finite-group Mostow equivariant embedding and Mostow–Tietze extension theorems via left-regular coinduction:

1. **Nerve maps and $\delta$-injective sets**: `Metric.openCoverNerveMap`, continuity, convex-hull membership, norm bounds, general-position $\delta$-separation, and openness and Baire density of `Metric.deltaInjectiveSet`.
2. **Nöbeling–Pontryagin and sphere embeddings**: $\varepsilon$-approximation of continuous maps on compact metrizable spaces by closed embeddings into `EuclideanSpace ℝ (Fin (2 * k + 1))`, general separable metrizable embeddings, inverse stereographic projection `invStereographic`, sphere embeddings, and $\dim(S^k) = k$.
3. **Finite-group Mostow embedding**: the orthogonal left-regular Hilbert space `MostowRegularSpace G α`, isometric action `mostowRegularActionEquiv`, Tietze extension, orbit coinduction `mostowCoinducedMap`, and equivariant embeddings and ambient continuous extensions.

**Main declarations**

- `Metric.openCoverNerveMap`, `Metric.continuous_openCoverNerveMap`, `Metric.norm_openCoverNerveMap_sub_le`, `Metric.openCoverNerveMap_ne_of_dist_ge`, `Metric.deltaInjectiveSet`, `Metric.isOpen_deltaInjectiveSet`, `Metric.dense_deltaInjectiveSet`.
- `HasCoveringDimLE.exists_isClosedEmbedding_norm_sub_lt`, `HasCoveringDimLE.exists_isClosedEmbedding_euclideanSpace`, `HasCoveringDimLE.exists_isEmbedding_euclideanSpace`.
- `sphereNorthPole`, `invStereographic`, `invStereographicHomeomorph`, `isOpenEmbedding_invStereographic`, `range_invStereographic`, `HasCoveringDimLE.exists_isClosedEmbedding_sphere`, `HasCoveringDimLE.exists_isEmbedding_sphere`, `hasCoveringDimLE_sphere`, `not_hasCoveringDimLT_sphere`, `coveringDim_sphere`, `coveringDim_sphere_zero`, `not_exists_isEmbedding_sphere_zero_euclideanZero`.
- `MostowRegularSpace`, `mostowRegularActionEquiv`, `mostowRegularSpaceEquivEuclidean`, `mostowCoinducedMap`, `mostowCoinducedMap_smul`, `isEmbedding_mostowCoinducedMap`, `isClosedEmbedding_mostowCoinducedMap`, `HasCoveringDimLE.exists_equivariant_isEmbedding`, `HasCoveringDimLE.exists_equivariant_isClosedEmbedding`, `HasCoveringDimLE.exists_continuous_extension_equivariant_isEmbedding`.

**Literature-linked results**

- *theorem, exact match* — The Nobeling-Pontryagin embedding theorem: every separable metrizable space of covering dimension &lt;= k embeds into R^{2k+1} (and S^{2k+1}), together with dim(S^k) = k. (7 declarations; Nöbeling 1931)
- *theorem, close match* — Finite-group Mostow equivariant Euclidean embedding theorem and equivariant Tietze extension. (5 declarations; Mostow 1957)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; Munkres 2000, *Topology*; [Pontrjagin & Tolstowa 1931](https://doi.org/10.1007/bf01455842), *Beweis des Mengerschen Einbettungssatzes*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Nöbeling 1931](https://doi.org/10.1007/bf01457921), *Über eine n-dimensionale Universalmenge im R^{2n+1}*; [Mostow 1957](https://doi.org/10.2307/1970055), *Equivariant Embeddings in Euclidean Space*


### Nowhere-Dense Subsets of Euclidean Spaces and Topological Manifolds

`PaperLib.Topology.Dimension.NowhereDense` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/NowhereDense.lean) · 57 public theorems · 9 definitions · 811 lines

Flags: 2 formalization caveats

Hurewicz–Wallman characterization of closed subsets of covering dimension strictly less than $m$ in $\mathbb{R}^m$ and in second-countable Hausdorff topological $m$-manifolds:

1. **Cubical hole-punching**: coordinate boxes `euclideanBox` and `euclideanOpenBox`, boundary `boxBoundary`, asymmetric $L^\infty$ gauge `boxGauge`, radial hole-punching retraction `boxHolePunch`, and uniform grid corners `cubicalGridLower` and `cubicalGridUpper`.
2. **Euclidean nowhere-dense dimension theorem**: empty-interior necessity on subsets and countable closed unions via Baire category, compactness and $\dim_{< m + 1}$ of `boxBoundary`, continuity and retraction of `boxHolePunch`, and `HasCoveringDimLT F m ↔ interior F = ∅` for closed subsets.
3. **Topological manifolds**: partial homeomorphism restrictions `OpenPartialHomeomorph.restrictPreimageHomeomorph`, empty-interior and compact subset dimension bounds on Hausdorff $m$-manifolds, and normality, $\dim M = m$, and the closed nowhere-dense equivalence on second-countable Hausdorff $m$-manifolds.

**Main declarations**

- `euclideanBox`, `euclideanOpenBox`, `boxBoundary`, `boxGauge`, `boxHolePunch`, `cubicalGridLower`, `cubicalGridUpper`, `isCompact_boxBoundary`, `hasCoveringDimLT_boxBoundary`, `continuousOn_boxHolePunch`, `boxHolePunch_eq_self_of_notMem_openBox`, `boxHolePunch_mem_boxBoundary`.
- `interior_eq_empty_of_hasCoveringDimLT`, `interior_iUnion_eq_empty_of_isClosed_hasCoveringDimLT`, `IsClosed.hasCoveringDimLT_iff_interior_eq_empty`, `IsCompact.hasCoveringDimLT_iff_interior_eq_empty`.
- `OpenPartialHomeomorph.restrictPreimageHomeomorph`, `ChartedSpace.normalSpace`, `ChartedSpace.interior_eq_empty_of_hasCoveringDimLT`, `ChartedSpace.hasCoveringDimLE`, `ChartedSpace.interior_iUnion_eq_empty_of_isCompact_hasCoveringDimLT`, `ChartedSpace.hasCoveringDimLE_of_isCompact`, `ChartedSpace.coveringDim_eq`, `ChartedSpace.hasCoveringDimLT_of_isCompact_of_interior_eq_empty`, `ChartedSpace.hasCoveringDimLT_iff_interior_eq_empty_of_isClosed`, `ChartedSpace.hasCoveringDimLT_compl_of_isOpen_dense`.

**Literature-linked results**

- *theorem, exact match* — Hurewicz-Wallman theorem: a closed subset F of R^m or of a second-countable Hausdorff topological m-manifold satisfies dim F &lt;= m - 1 iff F has empty interior, and dim M = m for nonempty manifolds. (8 declarations; Hurewicz & Wallman 1941)

**Sources**: [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Finite-Multiplicity Lattice Covers, Banach Sphere Extension, and Open Euclidean Nullhomotopy

`PaperLib.Topology.Dimension.OpenNullhomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/OpenNullhomotopy.lean) · 12 public theorems · 20 definitions · 1,489 lines

Reusable topological dimension theory for Euclidean lattice ball covers (`exists_finite_ball_cover_multiplicity_le`), sphere-valued continuous extensions into real normed and Banach spaces (`exists_continuous_sphere_extension_banach`), open and open-in-closed Euclidean nullhomotopy (`IsOpen.nullhomotopic_sphere`, `open_in_closed_euclideanSpace_nullhomotopic_sphere`) via dyadic cubical collapsing, and nontrivial positive and sharpness witnesses.

**Main declarations**

- `latticeCoverMultiplicity`, `latticeCoverMultiplicity_def`, `latticeCoverMultiplicity_cast_le`, `exists_finite_ball_cover_multiplicity_le`
- `exists_continuous_sphere_extension_banach`
- `IsOpen.nullhomotopic_sphere`, `open_in_closed_euclideanSpace_nullhomotopic_sphere`
- `nullhomotopic_sphere_punctured_plane`, `exists_finite_ball_cover_unitInterval_one`, `not_nullhomotopic_id_sphere_circle`, `not_nullhomotopic_radial_punctured_plane_to_circle`

**Literature-linked results**

- *theorem, close match* — Bounded-multiplicity ball covers, sphere extension into normed Banach spaces, and nullhomotopy of maps from open Euclidean subsets in R^n into S^m for n &lt;= m. (5 declarations; Hurewicz & Wallman 1941)

**Sources**: [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*


### Ostrand's Coloring Theorem

`PaperLib.Topology.Dimension.OstrandColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/OstrandColoring.lean) · 12 public theorems · 6 definitions · 977 lines

Ostrand's coloring characterization of Lebesgue covering dimension on compact pseudometric spaces: a compact pseudometric space $X$ satisfies `HasCoveringDimLT X n` (equivalently `coveringDim X < n`) if and only if for every $\varepsilon > 0$ and every $k \in \mathbb{N}$, there exist $n + k$ finite families of pairwise disjoint closed bounded subsets of $X$, each of diameter at most $\varepsilon$, such that every point $x \in X$ belongs to at least $k + 1$ of the families.

**Main declarations**

- `Metric.HasOstrandColoring`, `Metric.hasOstrandColoring_def`, `Metric.hasOstrandColoring_iff`, `Metric.hasOstrandColoring_zero_iff`, `Metric.HasOstrandColoring.mono`.
- `Metric.hasCoveringDimLT_iff_hasOstrandColoring`, `Metric.hasCoveringDimLE_iff_hasOstrandColoring`, `Metric.coveringDim_lt_iff_hasOstrandColoring`, `Metric.coveringDim_le_iff_hasOstrandColoring`.
- `Metric.hasCoveringDimLT_iff_forall_pos_exists_finset_ostrand`, `HasCoveringDimLT.exists_finset_ostrand_diam_lt`.
- `Metric.hasOstrandColoring_unitInterval_two`, `Metric.not_hasOstrandColoring_unitInterval_one`.

**Literature-linked results**

- *theorem, exact match* — Ostrand's coloring theorem characterizing dim X &lt; n on compact pseudometric spaces via (n + k) pairwise-disjoint epsilon-small closed families covering each point >= k + 1 times. (6 declarations; Ostrand 1971)
- *theorem, related* — Colored-cover decomposition perspective on compact metric spaces and exact sharpness on [0, 1]. (2 declarations; Kirchberg & Winter 2004)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*; [Ostrand 1971](https://doi.org/10.1016/0016-660x(71)90093-6), *Covering dimension in general spaces*; [Kirchberg & Winter 2004](https://doi.org/10.1142/s0129167x04002119), *Covering dimension and quasidiagonality*


### Covering Dimension of Finite Products, Base Cases, and Unit-Cube Evaluations

`PaperLib.Topology.Dimension.ProductDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/ProductDimension.lean) · 22 public theorems · 2 definitions · 469 lines

Dimension theory for finite Cartesian products and Cartesian powers of compact metrizable spaces under standard Lean axioms:

1. **Logarithmic subadditivity and slice bounds**: `PaperLib.HasCoveringDimLE.prod_of_compact_metrizable`, `PaperLib.HasFiniteCoveringDim.prod_of_compact_metrizable`, `PaperLib.Topology.coveringDim_prod_le_of_compact_metrizable`, `PaperLib.HasCoveringDimLE.pi_of_compact_metrizable`, `PaperLib.HasFiniteCoveringDim.pi_of_compact_metrizable`, `PaperLib.Topology.coveringDim_pi_le_of_compact_metrizable`, `PaperLib.Topology.coveringDim_fun_le_of_compact_metrizable`, coordinate-slice lower bounds on $T_1$ spaces, and natural-number dimension extraction on nonempty spaces of finite covering dimension.
2. **Base cases and unit-cube evaluations**: zero-dimensional compact metrizable powers (`PaperLib.Topology.hasCoveringDimLE_pi_zero_of_compact_metrizable`, `PaperLib.Topology.coveringDim_pi_zero_of_compact_metrizable`, `PaperLib.Topology.coveringDim_prod_zero_of_compact_metrizable`), exact covering dimensions of the unit interval and finite-dimensional unit cubes (`PaperLib.Topology.coveringDim_unitInterval`, `PaperLib.Topology.coveringDim_pi_unitInterval`, `PaperLib.Topology.coveringDim_pi_pi_unitInterval`, `PaperLib.Topology.coveringDim_prod_self_pi_unitInterval`), and empty-index and empty-space base cases (`PaperLib.Topology.coveringDim_fin_zero_arrow`, `PaperLib.Topology.coveringDim_fin_pos_empty`).

**Main results**

- `PaperLib.HasCoveringDimLE.prod_of_compact_metrizable`, `PaperLib.HasFiniteCoveringDim.prod_of_compact_metrizable`, `PaperLib.Topology.coveringDim_prod_le_of_compact_metrizable`, `PaperLib.HasCoveringDimLE.pi_of_compact_metrizable`, `PaperLib.HasFiniteCoveringDim.pi_of_compact_metrizable`, `PaperLib.Topology.coveringDim_pi_le_of_compact_metrizable`, `PaperLib.Topology.coveringDim_fun_le_of_compact_metrizable`.
- `PaperLib.Topology.coveringDim_le_coveringDim_prod_left`, `PaperLib.Topology.coveringDim_le_coveringDim_prod_right`, `PaperLib.Topology.coveringDim_le_coveringDim_fun`, `PaperLib.Topology.coveringDim_fun_eq_top_of_coveringDim_eq_top`, `PaperLib.HasFiniteCoveringDim.exists_coveringDim_eq_natCast`, `PaperLib.HasFiniteCoveringDim.coe_toNat_unbotD_coveringDim`.
- `PaperLib.Topology.hasCoveringDimLE_pi_zero_of_compact_metrizable`, `PaperLib.Topology.coveringDim_pi_zero_of_compact_metrizable`, `PaperLib.Topology.coveringDim_prod_zero_of_compact_metrizable`, `PaperLib.Topology.coveringDim_pi_unitInterval`, `PaperLib.Topology.coveringDim_unitInterval`, `PaperLib.Topology.coveringDim_pi_pi_unitInterval`, `PaperLib.Topology.coveringDim_prod_self_pi_unitInterval`, `PaperLib.Topology.coveringDim_fin_zero_arrow`, `PaperLib.Topology.coveringDim_fin_pos_empty`.

**Literature-linked results**

- *theorem, close match* — Product inequality dim(X x Y) &lt;= dim X + dim Y and power bound dim(X^n) &lt;= n * dim X for compact metrizable spaces, with exact unit-interval and unit-cube evaluations. (10 declarations; Morita 1953)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Morita 1953](https://doi.org/10.2307/2372449), *On the Dimension of Product Spaces*


### Haver's Property C

`PaperLib.Topology.Dimension.PropertyC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/PropertyC.lean) · 18 public theorems · 1 definitions · 841 lines

This module develops the foundational theory of Haver's property $C$ ($C$-spaces) in dimension theory: inheritance under closed embeddings and homeomorphisms, countable, locally finite, and $\sigma$-locally finite closed sum theorems on metrizable spaces, Hattori–Yamada's closed finite-fiber preservation theorem, ultraparacompactness and property $C$ for metrizable zero-dimensional spaces and their countable unions, and concrete Euclidean witnesses ($\mathbb{R}^n$, $\mathbb{R}$, and $[0, 1]$).

**Main definitions**

- `HasPropertyC`: Haver's property $C$ — every sequence of open covers of `X` admits a sequence of pairwise disjoint open refinements whose total union covers `X`.

**Main results**

- `hasPropertyC_def`, `hasPropertyC_iff`, `HasPropertyC.elim_indexed`: definitional and indexed-cover characterizations of `HasPropertyC`.
- `hasPropertyC_of_isEmpty`, `hasPropertyC_of_countable`, `Topology.IsClosedEmbedding.hasPropertyC`, `IsClosed.hasPropertyC`, `Homeomorph.hasPropertyC_iff`, `Homeomorph.hasPropertyC`: elementary classes and permanence under closed embeddings, closed subspaces, and homeomorphisms.
- `hasPropertyC_of_countable_isClosed_cover`, `LocallyFinite.hasPropertyC_of_isClosed_cover`, `hasPropertyC_of_sigmaLocallyFinite_isClosed_cover`: countable, locally finite, and $\sigma$-locally finite closed sum theorems on metrizable spaces.
- `HasPropertyC.of_isClosedMap_finite_fibers`: Hattori–Yamada's preservation theorem under closed continuous maps with finite fibers from Hausdorff spaces.
- `hasPropertyC_of_hasCoveringDimLE_zero_of_metrizable`, `hasPropertyC_of_countable_iUnion_hasCoveringDimLE_zero`: metrizable zero-dimensional spaces and their countable unions have property $C$.
- `hasPropertyC_euclideanSpace`, `hasPropertyC_real`, `hasPropertyC_unitInterval`: concrete witnesses for $\mathbb{R}^n$, $\mathbb{R}$, and $[0, 1]$.

**Literature-linked results**

- *theorem, exact match* — Closed-subspace permanence, countable and sigma-locally finite closed sum theorems, countable zero-dimensional union criterion, and property C of Euclidean spaces. (8 declarations; Addis & Gresham 1978)
- *theorem, close match* — Preservation of property C under closed continuous mappings with finite fibers into metrizable spaces. (1 declaration; Dranishnikov & Dydak 2000)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; Engelking 1989, *General Topology*; [Haver 1974](https://doi.org/10.1007/bfb0064016), *A covering property for metric spaces*; [Addis & Gresham 1978](https://doi.org/10.4064/fm-101-3-195-205), *A class of infinite-dimensional spaces. Part I: Dimension theory and Alexandrof's problem*; [Dranishnikov & Dydak 2000](https://doi.org/10.1090/s0002-9947-00-02536-8), *Extension theory of separable metrizable spaces with applications to dimension theory*


### Retract-Admissible Spectral Steps for Zero-Dimensional Retracts of Cantor Cubes

`PaperLib.Topology.Dimension.RetractSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/RetractSpectrum.lean) · 10 public theorems · 2 definitions · 1,060 lines

This module develops the spectral building blocks underlying Shchepin's characterization of Cantor cubes (E. V. Shchepin, *Functors and uncountable powers of compacta*, Uspekhi Mat. Nauk 36 (1981), 3–62; see also R. Engelking, *General Topology*, Heldermann Verlag, Berlin, 1989):

1. Closed topological embedding of any compact Hausdorff zero-dimensional space $X$ of infinite weight $\aleph_0 \le w(X)$ into a Cantor cube $A \to \mathrm{Bool}$ with $\#A = w(X)$.
2. $r$-admissible coordinate subsets $B \subseteq A$ for a continuous retraction $r : C(A \to \mathrm{Bool}, P)$ onto a closed subset $P \subseteq (A \to \mathrm{Bool})$ (`TopologicalSpace.IsRetractAdmissible`), closure under arbitrary unions, and countable $r$-admissible envelopes via Mibu's coordinate factorization theorem.
3. Openness of the bonding projections $P_C \to P_B$ between $r$-admissible faces, countable $r$-admissible enlargements $C \supseteq B$ whose fibers have no isolated points, and successor-stage bundle trivialization via `exists_fiberwise_cantorBundle_trivialization`.
4. Non-degenerate witness on an uncountable Cantor cube separating admissible from non-admissible coordinate sets and exercising the successor-stage trivialization.

**Main declarations**

- `TopologicalSpace.exists_closedEmbedding_cantorCube_of_compact_zeroDimensional`: closed embedding into $A \to \mathrm{Bool}$ with $\#A = w(X)$.
- `TopologicalSpace.IsRetractAdmissible`, `TopologicalSpace.isRetractAdmissible_def`, `TopologicalSpace.isRetractAdmissible_iff`, `TopologicalSpace.isRetractAdmissible_empty`, `TopologicalSpace.isRetractAdmissible_iUnion`, `TopologicalSpace.isRetractAdmissible_union`, `TopologicalSpace.exists_countable_isRetractAdmissible`: $r$-admissible coordinate subsets and their closure and countable-envelope properties.
- `TopologicalSpace.exists_countable_no_isolated_retract_step`: countable $r$-admissible enlargements with non-isolated fibers.
- `TopologicalSpace.exists_succ_retract_homeomorph`: successor-stage fiberwise homeomorphism $(C.\mathrm{domRestrict}''\,P) \simeqₜ (B.\mathrm{domRestrict}''\,P) \times ((C \setminus B) \to \mathrm{Bool})$.
- `TopologicalSpace.exists_nontrivial_retractSpectrum_witness`: non-degenerate retract-spectrum witness on an uncountable Cantor cube.

**Literature-linked results**

- *theorem, exact match* — Closed embedding into a Cantor cube of weight w(X), union closure and countable Mibu-Shchepin envelopes of r-admissible coordinate sets, and successor-stage Cantor-bundle trivialization. (5 declarations; Shchepin 1981)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Shchepin 1981](https://doi.org/10.1070/rm1981v036n03abeh004247), *Functors and uncountable powers of compacta*


### Coincidence of Inductive and Covering Dimensions on Separable Metrizable Spaces

`PaperLib.Topology.Dimension.SeparableCoincidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/SeparableCoincidence.lean) · 40 public theorems · 0 definitions · 825 lines

Coincidence of the three classical dimension functions $\mathrm{ind}(X)$, $\mathrm{Ind}(X)$, and $\dim X$ on separable metrizable spaces, together with isolated-complement permanence on completely normal spaces:

1. **Baire level-set cuts and Smirnov subtraction**: compact metric reduction via Hurewicz's dimension-preserving compactification, Baire-category level-set cuts of open-cover partition maps (`dim < m → ind < m`), and Smirnov's countable open subtraction (`ind < m → Ind < m`).
2. **Urysohn–Tumarkin–Hurewicz dimension coincidence**: mutual equivalence of `HasCoveringDimLT`, `HasSmallInductiveDimensionLT`, and `HasLargeInductiveDimensionLT` (and `LE` counterparts), equality $\mathrm{ind}(X) = \mathrm{Ind}(X) = \dim X$ across all universes on separable metrizable spaces, and exact evaluations on $\mathbb{R}^n$, `Fin n → ℝ`, and $[0, 1]^n$.
3. **Isolated-complement permanence**: `hasLargeInductiveDimensionLE_of_isClosed_isDiscrete_compl` on completely normal spaces, automatic $T_1$ separation on totally normal spaces with closed $T_1$ core and discrete complement, and the formulas $\mathrm{ind}(Y) = \mathrm{Ind}(Y) = \dim Y = \max(0, \dim A)$ (and $= \dim A$ when $A$ is nonempty).

**Main declarations**

- `hasCoveringDimLT_separable_metrizable_tfae`, `hasCoveringDimLT_iff_hasSmallInductiveDimensionLT`, `hasCoveringDimLT_iff_hasLargeInductiveDimensionLT`, `hasSmallInductiveDimensionLT_iff_hasLargeInductiveDimensionLT`.
- `smallInductiveDimension_eq_coveringDim`, `largeInductiveDimension_eq_coveringDim`, `smallInductiveDimension_eq_largeInductiveDimension`, `smallInductiveDimension_euclideanSpace`, `largeInductiveDimension_euclideanSpace`, `smallInductiveDimension_unitCube`, `largeInductiveDimension_unitCube`.
- `hasLargeInductiveDimensionLE_of_isClosed_isDiscrete_compl`, `largeInductiveDimension_le_max_zero_of_isClosed_isDiscrete_compl`, `smallInductiveDimension_eq_max_zero_of_isClosed_isDiscrete_compl`, `largeInductiveDimension_eq_max_zero_of_isClosed_isDiscrete_compl`, `coveringDim_eq_max_zero_of_isClosed_isDiscrete_compl`.

**Literature-linked results**

- *theorem, close match* — Coincidence ind X = Ind X = dim X on separable metrizable spaces and exact evaluation ind(R^n) = Ind(R^n) = ind([0, 1]^n) = Ind([0, 1]^n) = n. (11 declarations; Urysohn 1926)
- *theorem, close match* — Permanence of Ind, dim, and ind under adjoining an open discrete complement to a closed subspace in completely/totally normal spaces. (4 declarations; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Urysohn 1926](https://doi.org/10.4064/fm-8-1-225-351), *Mémoire sur les multiplicités Cantoriennes (suite)*


### Coincidence of Topological Dimensions on Separable Metrizable Spaces

`PaperLib.Topology.Dimension.SeparableCoincidenceExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/SeparableCoincidenceExt.lean) · 39 public theorems · 2 definitions · 798 lines

On every separable metrizable space $X$, the small inductive dimension $\mathrm{ind}(X)$, the large inductive dimension $\mathrm{Ind}(X)$, and the Lebesgue covering dimension $\dim X$ coincide. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ostrand separator theorem** on compact pseudometric spaces: $\dim X < m \implies \mathrm{Ind}(X) < m$, and hence $\mathrm{Ind}(X) = \dim X$.
2. **Separable metrizable coincidence**: $\dim < m \implies \mathrm{ind} < m$ via Hurewicz's dimension-preserving metric compactification, $\mathrm{ind} < m \implies \mathrm{Ind} < m$ via Lindelöf countable covers and Kuratowski–Sierpiński open subtraction, together with all six `LT`/`LE` equivalences and all three `WithBot ℕ∞` dimension equalities.
3. **Countable closed sum theorems** for `HasSmallInductiveDimensionLT`/`LE`, `HasLargeInductiveDimensionLT`/`LE`, `smallInductiveDimension`, and `largeInductiveDimension`.
4. **Dimension evaluations on standard metric spaces**: compact intervals $[a, b]$ ($a < b$), Cantor space $\mathbb{N} \to \mathrm{Bool}$, unit $k$-cubes $[0, 1]^k$, and failure of zero-dimensionality on $[0, 1]^2$.

**Main results**

- `HasCoveringDimLT.hasLargeInductiveDimensionLT_of_compactSpace`, `Topology.largeInductiveDimension_eq_coveringDim_of_compactSpace`: Ostrand's separator theorem and $\mathrm{Ind}(X) = \dim X$ on compact pseudometric spaces.
- `HasCoveringDimLT.hasSmallInductiveDimensionLT_of_separable_metrizable`, `HasSmallInductiveDimensionLT.hasLargeInductiveDimensionLT_of_separable_metrizable`: the two nontrivial implications closing $\mathrm{ind} \le \mathrm{Ind} \le \dim \le \mathrm{ind}$ on separable metrizable spaces.
- `Topology.smallInductiveDimension_eq_largeInductiveDimension`, `Topology.largeInductiveDimension_eq_coveringDim`, `Topology.smallInductiveDimension_eq_coveringDim`: full equality $\mathrm{ind}(X) = \mathrm{Ind}(X) = \dim X$ in `WithBot ℕ∞`.
- `Topology.smallInductiveDimension_eq_iSup_of_countable_isClosed_cover`, `Topology.largeInductiveDimension_eq_iSup_of_countable_isClosed_cover`: countable closed sum theorems for small and large inductive dimensions.

**Literature-linked results**

- *theorem, close match* — Compact pseudometric equality Ind X = dim X via Ostrand's colored separator construction. (2 declarations; Ostrand 1971)
- *theorem, exact match* — Coincidence ind X = Ind X = dim X and countable closed sum theorems for small and large inductive dimensions on separable metrizable spaces. (9 declarations; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; [Ostrand 1971](https://doi.org/10.1016/0016-660x(71)90093-6), *Covering dimension in general spaces*


### Shchepin's Characterization of Cantor Cubes

`PaperLib.Topology.Dimension.ShchepinCantorCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/ShchepinCantorCube.lean) · 2 public theorems · 4 definitions · 653 lines

This module proves Shchepin's internal topological characterization of Cantor cubes (E. V. Shchepin, *Functors and uncountable powers of compacta*, Uspekhi Mat. Nauk 36 (1981), 3–62, Theorem 1): every compact Hausdorff zero-dimensional space $X$ of infinite topological weight $\aleph_0 \le w(X)$ that is an absolute extensor for zero-dimensional compacta and satisfies $\chi(x, X) = w(X)$ for every $x \in X$ is homeomorphic to a Cantor cube $I \to \mathrm{Bool}$ with $\#I = w(X)$.

**Main declarations**

- `TopologicalSpace.exists_homeomorph_cantorCube_of_isAbsoluteExtensorForCompactZeroDim`: Shchepin's characterization of Cantor cubes for `IsAbsoluteExtensorForCompactZeroDim`.
- `TopologicalSpace.exists_homeomorph_cantorCube_of_isAbsoluteExtensorForZeroDim`: corollary for `IsAbsoluteExtensorForZeroDim`.

**Literature-linked results**

- *theorem, exact match* — Shchepin's internal characterization of Cantor cubes: a zero-dimensional compact Hausdorff AE(0) space of infinite weight w(X) with uniform point character chi(x, X) = w(X) is homeomorphic to {0, 1}^{w(X)}. (2 declarations; Shchepin 1981)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Shchepin 1981](https://doi.org/10.1070/rm1981v036n03abeh004247), *Functors and uncountable powers of compacta*


### Covering Dimension of Simplices and Affine Simplex Slices

`PaperLib.Topology.Dimension.SimplexSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/SimplexSlice.lean) · 51 public theorems · 7 definitions · 817 lines

Lebesgue covering dimension of standard simplices `Convexity.StdSimplex ℝ ι`, finite-dimensional real normed spaces, convex subspaces, and affine slices of standard simplices:

1. **Standard simplex sets, facets, and zero-sum differences**: `stdSimplexSet`, `stdSimplexHomeomorphSet`, `stdSimplexInterior`, `stdSimplexCodimOneFacet`, and `sub_mem_zeroSum` (landing in `Submodule.zeroSum ℝ ℝ ι`).
2. **Finite-dimensional spaces and convex sets**: `coveringDim_normedSpace_finiteDimensional`, `coveringDim_submodule`, `Convex.coveringDim_eq_zero_iff_subsingleton`, `coveringDim_eq_zero_iff_subsingleton_of_convex`, and closedness/convexity of affine slices.
3. **Affine simplex slice bounds and exact formula**: unconditional upper bound `coveringDim_vadd_inter_stdSimplexSet_le` and exact equality `coveringDim_vadd_inter_stdSimplexSet_eq` when `p ∈ stdSimplexSet ι`, `W ≤ Submodule.zeroSum ℝ ℝ ι`, and `{i : ι | p i = 0}.Subsingleton`, specialized to interior points, codimension-one facet points, `Convexity.StdSimplex`, and the full simplex `coveringDim_stdSimplex`.
4. **Nontrivial and sharpness witnesses**: $\dim \Delta^2 = 2$, $1$-dimensional interior and open codimension-$1$ facet slices of $\Delta^3$, and a codimension-$2$ singleton sharpness witness with $\dim = 0 < 1 = \dim W$.

**Main declarations**

- `TopologicalSpace.stdSimplexSet`, `TopologicalSpace.stdSimplexHomeomorphSet`, `TopologicalSpace.stdSimplexInterior`, `TopologicalSpace.stdSimplexCodimOneFacet`, `TopologicalSpace.sub_mem_zeroSum`.
- `TopologicalSpace.coveringDim_normedSpace_finiteDimensional`, `TopologicalSpace.coveringDim_submodule`, `Convex.coveringDim_eq_zero_iff_subsingleton`, `TopologicalSpace.coveringDim_eq_zero_iff_subsingleton_of_convex`.
- `TopologicalSpace.coveringDim_vadd_inter_stdSimplexSet_le`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplex_le`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplexSet_eq`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplex_eq`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplexSet_eq_of_interior`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplexSet_eq_of_codimOneFacet`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplex_eq_of_interior`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplex_eq_of_codimOneFacet`, `TopologicalSpace.coveringDim_stdSimplexSet`, `TopologicalSpace.coveringDim_stdSimplex`.
- `TopologicalSpace.coveringDim_stdSimplex_fin_three`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplexSet_fin_four_interior`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplexSet_fin_four_codimOneFacet`, `TopologicalSpace.vadd_inter_stdSimplexSet_fin_four_codimTwo_eq_singleton`, `TopologicalSpace.coveringDim_vadd_inter_stdSimplexSet_fin_four_codimTwo_lt`.

**Literature-linked results**

- *theorem, close match* — Exact Lebesgue covering dimension of finite-dimensional real normed spaces, linear subspaces, standard simplices, and interior/codimension-one affine simplex slices. (8 declarations; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; Munkres 2000, *Topology*


### The Hurewicz–Wallman Sphere Extension Theorem and Nullhomotopy Persistence

`PaperLib.Topology.Dimension.SphereExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/SphereExtension.lean) · 20 public theorems · 0 definitions · 450 lines

1. **Hurewicz–Wallman sphere extension**: on normal $X$ with `HasCoveringDimLT X r` ($S^{-1} = \emptyset$ at $r = 0$), every continuous $f : s \to S^{r-1}$ on closed $s \subseteq X$ extends continuously to $X \to S^{r-1}$, with `ContinuousMap`, `ContinuousOn`, and countable-closed-cover forms.

**Main declarations**

- `HasCoveringDimLT.exists_continuous_sphere_extension`, `HasCoveringDimLT.prod_Icc`, `HasCoveringDimLT.nullhomotopic_sphere`, `coveringDim_closedBall_euclideanSpace`, `not_exists_continuous_retraction_closedBall_sphere`.

**Literature-linked results**

- *theorem, exact match* — Hurewicz-Wallman sphere extension theorem: on normal spaces X with dim X &lt;= r - 1, every continuous map from a closed subset into S^{r-1} extends continuously to X, and every map X -> S^{r-1} on compact pseudometric X with dim X &lt; r is nullhomotopic. (5 declarations; Hurewicz & Wallman 1941)
- *theorem, close match* — Brouwer's no-retraction theorem for the closed Euclidean unit ball onto its boundary sphere, non-nullhomotopy of id_{S^{r-1}}, and exact covering dimension of the closed ball. (3 declarations; Brouwer 1911)

**Sources**: [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Addition Theorem, Inductive-to-Covering Inequality, and the Szpilrajn–Marczewski Theorem

`PaperLib.Topology.Dimension.Szpilrajn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/Szpilrajn.lean) · 34 public theorems · 0 definitions · 592 lines

Dimension theory for second-countable totally normal spaces and metric spaces with vanishing Hausdorff measure, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Addition theorem**: if a second-countable totally normal space `X = Z ∪ B` decomposes into a zero-dimensional set `Z` and a set `B` with `HasCoveringDimLT B n`, then `HasCoveringDimLT X (n + 1)`.
2. **Inductive-to-covering dimension inequality**: `coveringDim X ≤ smallInductiveDimension X` on every second-countable totally normal space `X`.
3. **Szpilrajn–Marczewski theorem**: on any metric space `X`, `μH[(m : ℝ)] (Set.univ : Set X) = 0` implies `HasSmallInductiveDimensionLT X m` and `HasCoveringDimLT X m`, yielding the integer comparison bounds between `coveringDim E` and `dimH E` for every metric subset `E ⊆ X`.
4. **Sharpness and separation witnesses**: `dimH (Set.univ : Set ℤ) = 0`, `¬ HasSmallInductiveDimensionLT ℝ 1`, `μH[(1 : ℝ)] (Set.univ : Set ℝ) ≠ 0`, exact coincidence on `ℝ` and `EuclideanSpace ℝ (Fin k)`, and a strict-gap snowflaked metric space with `coveringDim S = 1` and `dimH (Set.univ : Set S) = 2`.

**Main results**

- `TopologicalSpace.hasCoveringDimLT_of_union_zeroDimensionalSpace`, `TopologicalSpace.hasCoveringDimLE_of_union_zeroDimensionalSpace`, `TopologicalSpace.coveringDim_le_add_one_of_union_zeroDimensionalSpace`: addition theorems for unions with a zero-dimensional subset in second-countable totally normal spaces.
- `TopologicalSpace.hasCoveringDimLT_of_hasSmallInductiveDimensionLT`, `TopologicalSpace.hasCoveringDimLE_of_hasSmallInductiveDimensionLE`, `TopologicalSpace.coveringDim_le_smallInductiveDimension`: inductive-to-covering dimension inequality `dim X ≤ ind X` on second-countable totally normal spaces.
- `TopologicalSpace.hasSmallInductiveDimensionLT_of_hausdorffMeasure_eq_zero`, `TopologicalSpace.hasCoveringDimLT_of_hausdorffMeasure_eq_zero`, `TopologicalSpace.hasCoveringDimLE_of_hausdorffMeasure_eq_zero`, `TopologicalSpace.hasSmallInductiveDimensionLE_of_dimH_lt`, `TopologicalSpace.smallInductiveDimension_le_natCast_of_dimH_lt`, `TopologicalSpace.hasCoveringDimLE_of_dimH_lt`, `TopologicalSpace.coveringDim_le_natCast_of_dimH_lt`, `TopologicalSpace.coveringDim_univ_le_natCast_of_dimH_le`, `TopologicalSpace.natCast_le_dimH_univ_of_le_coveringDim`, `TopologicalSpace.dimH_subtype_univ`, `TopologicalSpace.hasCoveringDimLE_subtype_of_dimH_lt`, `TopologicalSpace.coveringDim_subtype_le_natCast_of_dimH_lt`, `TopologicalSpace.coveringDim_le_natCast_of_dimH_le`, `TopologicalSpace.natCast_le_dimH_of_le_coveringDim`, `TopologicalSpace.hasFiniteCoveringDim_subtype_of_dimH_lt_top`, `TopologicalSpace.dimH_eq_top_of_coveringDim_eq_top`, `TopologicalSpace.hasFiniteCoveringDim_of_dimH_lt_top`, `TopologicalSpace.dimH_univ_eq_top_of_coveringDim_eq_top`: the Szpilrajn–Marczewski theorem and Hausdorff-dimension comparison bounds for metric spaces and subsets.
- `TopologicalSpace.dimH_univ_int`, `TopologicalSpace.hausdorffMeasure_one_univ_int`, `TopologicalSpace.not_hasSmallInductiveDimensionLT_real_one`, `TopologicalSpace.hausdorffMeasure_one_univ_real_ne_zero`, `TopologicalSpace.dimH_univ_euclideanSpace`, `TopologicalSpace.not_hasSmallInductiveDimensionLT_euclideanSpace`, `TopologicalSpace.hausdorffMeasure_univ_euclideanSpace_ne_zero`, `TopologicalSpace.coveringDim_and_dimH_univ_real`, `TopologicalSpace.coveringDim_and_dimH_univ_euclideanSpace_one`, `TopologicalSpace.exists_metricSpace_coveringDim_lt_dimH`: realization, sharpness, and strict-gap witnesses.

**Literature-linked results**

- *theorem, exact match* — Zero-dimensional union addition theorem and inequality dim X &lt;= ind X on second-countable totally normal spaces. (4 declarations; Hurewicz & Wallman 1941)
- *theorem, exact match* — The Szpilrajn-Marczewski theorem: vanishing m-dimensional Hausdorff measure implies ind X &lt; m and dim X &lt; m on metric spaces, giving dim E &lt;= dim_H E with strict inequality possible. (6 declarations; Szpilrajn 1937)

**Sources**: [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Szpilrajn 1937](https://doi.org/10.4064/fm-28-1-81-89), *La dimension et la mesure*


### Szpilrajn's Theorem Relating Covering Dimension and Hausdorff Dimension

`PaperLib.Topology.Dimension.SzpilrajnHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/SzpilrajnHausdorff.lean) · 11 public theorems · 0 definitions · 394 lines

Szpilrajn's theorem bounding topological dimension by Hausdorff measure and Hausdorff dimension on metric spaces:

1. **Level-set measure-zero lemma**: if $f : X \to \mathbb{R}$ is $1$-Lipschitz, $s \ge 0$, and $\mathcal{H}^{s+1}(S) = 0$, then $\mathcal{H}^s(S \cap f^{-1}(\{r\})) = 0$ for Lebesgue-almost every $r \in \mathbb{R}$.
2. **Inductive dimension bound**: $\mathcal{H}^{n+1}(X) = 0$ implies `HasSmallInductiveDimensionLE X n` by induction on $n \in \mathbb{N}$ using distance balls centered at each point.
3. **Szpilrajn's theorem**: $\mathcal{H}^{n+1}(X) = 0$ (or $\dim_{\mathcal{H}}(X) < n + 1$) implies $\dim X \le n$, via separability from finite Hausdorff measure and Urysohn–Tumarkin–Hurewicz dimension coincidence, yielding the lower bound $n \le \dim_{\mathcal{H}}(X)$ whenever $n \le \dim X$ (both for $X$ and for subsets $s \subseteq X$).

**Main declarations**

- `MeasureTheory.hausdorffMeasure_inter_preimage_eq_zero_ae`.
- `Metric.hasSmallInductiveDimensionLE_of_hausdorffMeasure_eq_zero`, `Metric.hasCoveringDimLE_of_hausdorffMeasure_eq_zero`, `Metric.coveringDim_le_of_hausdorffMeasure_eq_zero`, `Metric.hasSmallInductiveDimensionLE_of_dimH_lt`, `Metric.coveringDim_le_of_dimH_lt`, `Metric.natCast_le_dimH_of_le_coveringDim`, `Metric.dimH_eq_top_of_coveringDim_eq_top`, `Metric.coveringDim_subtype_le_of_hausdorffMeasure_eq_zero`, `Metric.coveringDim_subtype_le_of_dimH_lt`, `Metric.natCast_le_dimH_of_le_coveringDim_subtype`.

**Literature-linked results**

- *theorem, exact match* — Almost-everywhere vanishing of s-dimensional Hausdorff measure on 1-Lipschitz level fibers of H^{s+1}-null sets and Szpilrajn's bound dim X &lt;= dim_H X. (8 declarations; Szpilrajn 1937)

**Sources**: [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Szpilrajn 1937](https://doi.org/10.4064/fm-28-1-81-89), *La dimension et la mesure*


### Metacompact Spaces, Normal Sum Theorems, Open Finite-to-One Maps, and Totally Normal Spaces

`PaperLib.Topology.Dimension.TotallyNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/TotallyNormal.lean) · 44 public theorems · 2 definitions · 876 lines

Lebesgue covering dimension on normal, metacompact (weakly paracompact), and totally normal spaces:

1. `PointFinite`, `MetacompactSpace` (reused from `PaperLib.Topology.Compactness.Metacompact`), pseudometrizable paracompactness, closed-subspace instance, and `ZeroPointNat` witness.
2. Lefschetz shrinking, closed swelling, countable closed sum, and Dowker's point-finite covers.
3. Open finite-to-one fiber semicontinuity, sheet homeomorphisms, and dimension invariance.
4. `TotallyNormalSpace`, cozero characterization, Dowker subspace monotonicity, and `max` formulas.

**Main declarations**

- `PointFinite`, `MetacompactSpace`, `MetacompactSpace.precise_refinement`, `TopologicalSpace.PseudoMetrizableSpace.toParacompactSpace`, `Subtype.instMetacompactSpace`, `exists_pointFinite_open_closure_subset_of_isClosed`, `exists_open_swelling_of_isClosed`, `coveringDim_eq_iSup_of_countable_isClosed_cover`, `PointFinite.hasCoveringDimLT_of_isOpen_cover`, `hasCoveringDimLT_of_isOpen_cover_of_metacompact`.
- `IsOpenMap.sheetHomeomorph`, `IsOpenMap.coveringDim_eq_of_finite_preimage`, `TotallyNormalSpace`, `totallyNormalSpace_iff_cozero`, `coveringDim_subtype_le`, `coveringDim_eq_max_of_isClosed`.

**Literature-linked results**

- *theorem, close match* — Paracompactness (and hence metacompactness) of metrizable spaces such as R. (1 declaration; Stone 1948)
- *theorem, exact match* — Normal closure-shrinking, closed swelling, the countable closed sum theorem, and Dowker's point-finite open cover theorem on normal and metacompact normal spaces. (5 declarations; Dowker 1947)
- *theorem, exact match* — Cozero-cover characterization of total normality, Dowker's subspace monotonicity dim Y &lt;= dim X for arbitrary subsets of totally normal spaces, and closed/open complement max formulas. (5 declarations; Dowker 1953)
- *theorem, exact match* — Invariance of covering dimension under open continuous surjections with finite fibers between metacompact Hausdorff spaces. (1 declaration; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*; [Stone 1948](https://doi.org/10.1090/s0002-9904-1948-09118-2), *Paracompactness and product spaces*; [Dowker 1947](https://doi.org/10.2307/2371848), *Mapping Theorems for Non-Compact Spaces*; [Dowker 1953](https://doi.org/10.1093/qmath/4.1.267), *Inductive dimension of completely normal spaces*


### Sum Theorems and Closed Bounded-Fiber Preimage Theorem for Weak Infinite-Dimensionality

`PaperLib.Topology.Dimension.WeakInfiniteMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/WeakInfiniteMap.lean) · 4 public theorems · 0 definitions · 882 lines

This module develops permanence and sum theorems for Alexandrov–Smirnov weakly infinite-dimensional spaces (`IsWeaklyInfiniteDim`):

1. **Countable closed sum theorem** (`isWeaklyInfiniteDim_of_countable_isClosed_cover`, Engelking Theorem 6.1.6): every completely normal space covered by a countable family of closed weakly infinite-dimensional subspaces is weakly infinite-dimensional.
2. **Locally finite and $\sigma$-locally finite closed sum theorems** (`LocallyFinite.isWeaklyInfiniteDim_of_isClosed_cover`, `isWeaklyInfiniteDim_of_sigmaLocallyFinite_isClosed_cover`): every metrizable space covered by a locally finite or $\sigma$-locally finite family of closed weakly infinite-dimensional subspaces is weakly infinite-dimensional.
3. **Closed bounded-fiber preimage theorem** (`IsWeaklyInfiniteDim.of_isClosedMap_finite_fibers`, Engelking Theorem 6.1.12): if $f : X \to Y$ is a continuous closed map between metrizable spaces with uniformly bounded finite fibers $|f^{-1}(y)| \le k$ and $Y$ is weakly infinite-dimensional, then $X$ is weakly infinite-dimensional.

**Main declarations**

- `isWeaklyInfiniteDim_of_countable_isClosed_cover`: countable closed sum theorem in completely normal spaces.
- `LocallyFinite.isWeaklyInfiniteDim_of_isClosed_cover`: locally finite closed sum theorem in metrizable spaces.
- `isWeaklyInfiniteDim_of_sigmaLocallyFinite_isClosed_cover`: $\sigma$-locally finite closed sum theorem in metrizable spaces.
- `IsWeaklyInfiniteDim.of_isClosedMap_finite_fibers`: invariance of `IsWeaklyInfiniteDim` under continuous closed maps with uniformly bounded finite fibers between metrizable spaces.

**Literature-linked results**

- *theorem, exact match* — Countable closed sum theorem in completely normal spaces, locally finite and sigma-locally finite closed sum theorems in metrizable spaces, and bounded-fiber closed preimage preservation for weak infinite-dimensionality. (4 declarations; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*


### Mesh Size, $\varepsilon$-Embeddings, and Gromov Width Dimension

`PaperLib.Topology.Dimension.WidthDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/WidthDimension.lean) · 34 public theorems · 3 definitions · 488 lines

Flags: 2 formalization caveats

Mesh size of finite set families on pseudometric spaces, $\varepsilon$-embeddings, and Gromov's $\varepsilon$-width dimension $\mathrm{Widim}_\varepsilon(X, d)$, together with Lebesgue-number and mesh-size comparisons against `TopologicalSpace.coverDeg` and small-scale convergence to Lebesgue covering dimension `TopologicalSpace.coveringDim`. All definitions and theorems are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Metric.coverMesh`: mesh size of a finite family of subsets of a pseudometric space.
- `PaperLib.Metric.IsEpsFiberMap`: predicate for continuous or arbitrary maps whose fibers have pointwise distance strictly below $\varepsilon$.
- `PaperLib.Metric.widthDim`: Gromov's $\varepsilon$-width dimension $\mathrm{Widim}_\varepsilon(X, d)$.

**Main results**

- `PaperLib.Metric.coverMesh_nonneg`, `PaperLib.Metric.coverMesh_empty`, `PaperLib.Metric.diam_le_coverMesh`, `PaperLib.Metric.coverMesh_le_iff`, `PaperLib.Metric.coverMesh_lt_iff`, `PaperLib.Metric.dist_lt_of_mem_coverMesh_lt`, `PaperLib.Metric.coverMesh_mono_refinement`, `PaperLib.Metric.exists_finset_openCover_mesh_lt`: diameter characterizations, refinement monotonicity, and small-mesh finite open covers.
- `PaperLib.Metric.IsEpsFiberMap.diam_preimage_lt`, `PaperLib.Metric.widthDim_le_iff`, `PaperLib.Metric.widthDim_antitone`, `PaperLib.Metric.widthDim_le_of_continuous_dist_lt`: fiber diameter bounds, attainment on compact pseudometric spaces, scale antitonicity, and metric comparison.
- `PaperLib.Metric.coverDeg_le_widthDim_of_lebesgue`, `PaperLib.Metric.widthDim_le_coverDeg_of_coverMesh_lt`, `PaperLib.Metric.widthDim_le_of_hasCoveringDimLE`, `PaperLib.Metric.widthDim_eq_zero_of_diam_lt`, `PaperLib.Metric.widthDim_eq_zero_of_discreteTopology`: Lebesgue-number lower bound and mesh-size upper bound against `TopologicalSpace.coverDeg`.
- `PaperLib.Metric.eventually_widthDim_le_iff_hasCoveringDimLE`, `PaperLib.Metric.eventually_widthDim_eq_of_coveringDim_eq`, `PaperLib.Metric.tendsto_widthDim_nhds_of_coveringDim_eq`, `PaperLib.Metric.tendsto_widthDim_atTop_of_coveringDim_eq_top`, `PaperLib.Metric.iSup_widthDim_eq_coveringDim`: small-scale limit and supremum identities with `TopologicalSpace.coveringDim`.
- `PaperLib.Metric.widthDim_twoPointReal_half`, `PaperLib.Metric.widthDim_unitInterval_half`, `PaperLib.Metric.widthDim_unitInterval_two`, `PaperLib.Metric.eventually_widthDim_unitCube_pi`: exact values on $\{0, 1\} \subseteq \mathbb{R}$, `unitInterval`, and $[0, 1]^k$.

**Literature-linked results**

- *theorem, close match* — Scale antitonicity of Widim_epsilon(X), Lebesgue-number and mesh-size sandwich inequalities against cover degree, and small-scale convergence lim_{eps -> 0+} Widim_eps(X) = dim X on compact metric spaces. (7 declarations; Gromov, Lafontaine & Pansu 2007)

**Sources**: [Gromov, Lafontaine & Pansu 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Hurewicz & Wallman 1941](https://doi.org/10.1515/9781400875665), *Dimension Theory*; [Gromov 1983](https://doi.org/10.4310/jdg/1214509283), *Filling Riemannian manifolds*


### Vedenisov's Inequality, Zero-Dimensional Coincidence, and Rational-Coordinate Strata

`PaperLib.Topology.Dimension.ZeroDimensional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Dimension/ZeroDimensional.lean) · 44 public theorems · 2 definitions · 626 lines

Vedenisov's inequality $\dim X \le \mathrm{Ind}(X)$ on normal spaces, zero-dimensional coincidences and countable closed sums, diameter-guarded small clopen neighborhoods, completely normal finite zero-dimensional unions, and rational-coordinate strata (`rationalCoordStratum`, `rationalCoordCell`) yielding $\dim(\mathbb{R}^n) \le n$.

**Main declarations**

- `HasLargeInductiveDimensionLT.hasCoveringDimLT`, `coveringDim_le_largeInductiveDimension`, `hasCoveringDimLE_zero_iff_ultranormalSpace`, `zeroDimensionalSpace_lindelof_t1_tfae`, `ultranormalSpace_of_countable_isClosed_cover`, `Metric.zeroDimensionalSpace_iff_forall_pos_exists_isClopen_diam_le`, `exists_pairwiseDisjoint_isOpen_of_disjoint_closure_left`, `hasCoveringDimLT_of_finite_cover_hasCoveringDimLE_zero`, `rationalCoordStratum`, `rationalCoordCell`, `hasCoveringDimLE_iUnion_rationalCoordStratum`.

**Literature-linked results**

- *theorem, exact match* — Vedenisov's inequality dim X &lt;= Ind X on normal spaces, equivalence ind X &lt;= 0 &lt;-> Ind X &lt;= 0 &lt;-> dim X &lt;= 0 on Lindelof T_1 spaces, countable closed sum for ultranormality, and zero-dimensionality of rational-coordinate strata in R^n. (9 declarations; Engelking 1995)

**Sources**: [Engelking 1995](https://openalex.org/W2090502056), *Theory of Dimensions, Finite and Infinite*; [Pears 1975](https://openalex.org/W1515859842), *Dimension Theory of General Spaces*; Engelking 1989, *General Topology*


