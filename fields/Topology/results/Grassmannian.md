# Grassmannian

Area `PaperLib.Topology.Grassmannian` of DeepMind's PaperLib: 23 modules, 1,056 public theorems, 282 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtlasDimension` | 31 | Smooth Atlas, Bi-Lipschitz Charts, and Metric Dimensions of Finite Grassmannians |
| `ChordalMetric` | 67 | Chordal Metric, Orthonormal Frame Formulas, and Leading Singular Subspaces on Finite Grassmannians |
| `Connectedness` | 39 | Connectedness, Rank-One Covers, and Infinite Grassmannian Topology |
| `DoublyInfinite` | 96 | The Doubly Infinite Grassmannian and Ye–Lim Subspace Metrics |
| `EqualNorm` | 66 | Equal-Norm Grassmannian Locus, Moment Map, Hilbert--Mumford Polytope, and Descent |
| `GapMetric` | 106 | Orthogonal Complement Duality, Operator Projections, and the Gap Metric on Finite Grassmannians |
| `GeodesicMetric` | 54 | Procrustes and Grassmann Geodesic Metrics on Finite Grassmannians |
| `Homogeneous` | 102 | Functoriality, Coordinate Graph Atlas, and Homogeneous Models of Finite Grassmannians |
| `MetricEntropy` | 12 | Pajor's Metric Entropy Packing Bounds for the Real Grassmannian |
| `OrientedFlag` | 47 | Oriented Rank Stabilization and the Partial Flag Sphere Bundles |
| `PinchSurgery` | 41 | Manifold Disk-Pinch Surgery and Cohomology Evaluation Additivity |
| `PluckerQuadric` | 72 | Unit-Sphere Plücker Embeddings, the Plücker–Klein Quadric, and Totally Nonnegative Contractibility |
| `PrincipalOrbit` | 59 | Principal-Angle Orbits, Ye–Lim Factorization, and Graph-Subspace Gap Bounds |
| `RankPadding` | 4 | Rank-Padding Embedding on Finite Grassmannians |
| `RankStrata` | 12 | Exact-Rank Strata of Real Finite Grassmannians: Submanifold Structure and Dimensions |
| `RankStrataCore` | 12 | Exact-Rank Strata of Real Finite Grassmannians: Kernel Duality and Adapted Charts |
| `RealLocus` | 71 | Conjugation Involutions, Complexification, and Real Fixed-Point Loci of Grassmannians |
| `SchubertRank` | 69 | Oriented Ambient Stabilization, Coordinate Rank Loci, and Schubert Codimension Bounds |
| `SphereClutching` | 31 | Sphere Clutching Map, Orthogonal Bundle Identification, and Clutching Euler Number |
| `StiefelPacking` | 18 | Euclidean Ball Packing, Stiefel Local Charts, and Gilbert--Varshamov Codes |
| `SubspaceBundle` | 25 | Grassmannian Subspace Bundles, Support Closure, and Countable-Ordinal Stabilization |
| `TorusGIT` | 17 | Complex Torus Action, Kempf--Ness Theorem, and Hilbert--Mumford GIT Criterion |
| `UnitaryArcMetric` | 5 | Unitary Spectral Theorem, Hoffman–Wielandt Inequality, and Arc-Distance Metric |

### Smooth Atlas, Bi-Lipschitz Charts, and Metric Dimensions of Finite Grassmannians

`PaperLib.Topology.Grassmannian.AtlasDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/AtlasDimension.lean) · 31 public theorems · 7 definitions · 1,040 lines

This module develops two general bridges between Euclidean metric geometry and the Kato gap metric on real finite Grassmannians `TauCeti.finiteGrassmannian.WithGap ℝ k d`:

1. **Metric dimension calculus (`namespace Metric`)**: Exact Hausdorff and packing dimensions of open balls, closed balls, and the ambient space in `EuclideanSpace ℝ (Fin m)`, together with general dimension-determination principles for sets covered by countably many Lipschitz images of Euclidean subsets containing a bi-Lipschitz Euclidean ball image, and for nonempty subspaces of second-countable metric spaces locally bi-Lipschitzly modeled on finite-dimensional linear subspaces of `EuclideanSpace ℝ (Fin d)`.
2. **Frobenius-vs-gap bi-Lipschitz estimates, smooth atlas, and dimensions (`namespace TauCeti.finiteGrassmannian`)**: The canonical Frobenius linear isometry `frobeniusLinearIsometryEquiv r q` identifying `Matrix (Fin r) (Fin q) ℝ` with `EuclideanSpace ℝ (Fin (r * q))`, the global `1`-Lipschitz bound `gapDist (graph X) (graph Y) ≤ ‖X - Y‖` and its permuted-chart counterpart, the sharp local bi-Lipschitz lower bound `‖X - Y‖ ≤ Real.sqrt r * (1 + R₁ ^ 2) * gapDist (graph X) (graph Y)` on Frobenius balls of radius `R₁`, the permuted coordinate graph atlas `withGapPermGraphChart` and `withGapCoordChart`, `C^∞` smoothness of transition maps via Cramer's determinant-adjugate formula, the resulting `ChartedSpace` and `IsManifold` instances on `WithGap ℝ r (r + q)`, and exact Hausdorff and packing dimension formulas `dimH (Set.univ : Set (WithGap ℝ k d)) = ↑(k * (d - k))` and `packingDim (Set.univ : Set (WithGap ℝ k d)) = ↑(k * (d - k))` for all `k ≤ d`.

**Main declarations**

- `Metric.dimH_ball_euclideanSpace`, `Metric.dimH_closedBall_euclideanSpace`, `Metric.packingDim_univ_euclideanSpace`, `Metric.packingDim_ball_euclideanSpace`, `Metric.packingDim_closedBall_euclideanSpace`: exact Hausdorff and packing dimensions of balls and the ambient space in `EuclideanSpace ℝ (Fin m)`.
- `Metric.dimH_and_packingDim_eq_of_countable_biLipschitz_cover`, `Metric.dimH_and_packingDim_eq_of_locally_biLipschitz_subspace`: general Hausdorff and packing dimension invariance under countable Lipschitz covers and local subspace charts.
- `TauCeti.finiteGrassmannian.frobeniusLinearIsometryEquiv`, `TauCeti.finiteGrassmannian.gapDist_graph_le_frobenius`, `TauCeti.finiteGrassmannian.gapDist_permGraph_le_frobenius`, `TauCeti.finiteGrassmannian.frobenius_sub_le_of_gapDist_graph`, `TauCeti.finiteGrassmannian.frobenius_sub_le_of_gapDist_permGraph`: quantitative Frobenius-vs-gap bi-Lipschitz estimates on coordinate graph charts.
- `TauCeti.finiteGrassmannian.withGapPermGraphChart`, `TauCeti.finiteGrassmannian.withGapCoordChart`, `TauCeti.finiteGrassmannian.contDiffOn_withGapPermGraphChart_symm_trans`, `TauCeti.finiteGrassmannian.instChartedSpaceWithGap`, `TauCeti.finiteGrassmannian.instIsManifoldWithGap`, `TauCeti.finiteGrassmannian.mem_maximalAtlas_withGapPermGraphChart`: smooth manifold atlas on `WithGap ℝ r (r + q)` and coordinate charts on `WithGap ℝ k d`.
- `TauCeti.finiteGrassmannian.dimH_univ_withGap`, `TauCeti.finiteGrassmannian.packingDim_univ_withGap`: exact Hausdorff and packing dimensions `k * (d - k)` of real finite Grassmannians in the gap metric.

**Literature-linked results**

- *theorem, exact match* — Smooth permuted graph coordinate atlas and manifold structure on the real finite Grassmannian with the gap metric. (4 declarations; Lee 2012)
- *theorem, exact match* — Hausdorff and packing dimensions of Euclidean balls, countable bi-Lipschitz cover invariance, local bi-Lipschitz graph charts, and exact dimension k(d - k) of Gr(k, d). (7 declarations; Mattila 1995; Lee 2012)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Chordal Metric, Orthonormal Frame Formulas, and Leading Singular Subspaces on Finite Grassmannians

`PaperLib.Topology.Grassmannian.ChordalMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/ChordalMetric.lean) · 67 public theorems · 10 definitions · 1,348 lines

Over `𝕜` satisfying `RCLike 𝕜` (`ℝ` or `ℂ`), this module develops the canonical **chordal metric** `TauCeti.finiteGrassmannian.chordalDist` on the finite Grassmannian `TauCeti.finiteGrassmannian 𝕜 r N`, together with its principal-angle, orthonormal-frame, and projector Frobenius-norm characterizations, its `U(r)` frame-change and isometric/zero-padding invariances, the compact metric carrier `WithChordal 𝕜 r N`, and the canonical leading `ρ`-dimensional left singular subspace map `topLeftSingularSubspace` under a strict spectral gap.

**Main declarations**

- `TauCeti.finiteGrassmannian.chordalDist`, `chordalDist_def`, `chordalDist_eq_sqrt_sum_sq_principalSines`, `sq_chordalDist_eq_sum_sq_principalSines`, `sq_chordalDist_eq_sum_sq_sin_arccos`: canonical chordal distance and principal-angle formulas.
- `TauCeti.finiteGrassmannian.sq_chordalDist_eq_rank_sub_sum_norm_inner_sq`, `TauCeti.finiteGrassmannian.ofOrthonormalCols`, `sq_chordalDist_ofOrthonormalCols`, `chordalDist_ofOrthonormalCols_eq_sqrt_frobenius`, `sq_chordalDist_eq_half_sq_frobenius_starProjectionMap`, `chordalDist_eq_inv_sqrt_two_mul_frobenius_starProjectionMap`, `sq_chordalDist_ofOrthonormalCols_eq_half_sum_proj_sub`, `chordalDist_ofOrthonormalCols_eq_inv_sqrt_two_mul_frobenius_proj_sub`: orthonormal-frame, matrix-overlap, and projector Frobenius-norm identities.
- `TauCeti.finiteGrassmannian.ofOrthonormalCols_mul_unitary`, `proj_mul_unitary`, `chordalDist_frameSpan_smul_left`, `chordalDist_frameSpan_smul_right`: `O(r)` / `U(r)` frame-change invariance.
- `TauCeti.finiteGrassmannian.chordalDist_nonneg`, `chordalDist_self`, `chordalDist_comm`, `chordalDist_triangle`, `chordalDist_eq_zero_iff`, `chordalDist_pos_iff`, `chordalDist_le_sqrt_rank`, `chordalDist_eq_sqrt_rank_iff`, `chordalDist_eq_sqrt_rank_iff_forall_inner_eq_zero`, `gapDist_le_chordalDist`, `chordalDist_le_sqrt_rank_mul_gapDist`, `continuous_chordalDist`: metric axioms, sharp upper bound, comparison with `gapDist`, and continuity.
- `TauCeti.finiteGrassmannian.WithChordal`, `toWithChordal`, `ofWithChordal`, `instMetricSpaceWithChordal`, `dist_withChordal`, `dist_toWithChordal`, `withChordalHomeomorph`, `instCompactSpaceWithChordal`, `isOpen_iff_chordalDist`: compact metric carrier inducing the frame-quotient topology.
- `TauCeti.finiteGrassmannian.ofUnitVec`, `chordalDist_ofUnitVec_eq_sqrt_one_sub_sq`, `chordalDist_ofUnitVec_eq_sin_arccos`, `chordalDist_rankCongr`, `chordalDist_orthogonal`, `chordalDist_mapLinearIsometry`, `chordalDist_mapLinearIsometryEquiv`, `chordalDist_mapLinearIsometryEquiv_unitary`, `chordalDist_ambientInclusion`, `chordalDist_ambientStabilization`: rank-`1` specialization, orthogonal duality, and isometric / zero-padding invariance.
- `TauCeti.finiteGrassmannian.HasTopLeftSingularGap`, `TauCeti.finiteGrassmannian.topLeftSingularSubmodule`, `TauCeti.finiteGrassmannian.topLeftSingularSubspace`, `topLeftSingularSubspace_eq_of_orthonormal_eigenvectors`, `topLeftSingularSubspace_pos_smul`, `topLeftSingularSubspace_pos_smul_matrix`, `topLeftSingularSubspace_linearIsometry_comp`, `chordalDist_topLeftSingularSubspace_linearIsometry_comp`: canonical leading `ρ`-dimensional left singular subspace, uniqueness, positive-scaling invariance, and left-isometric / zero-row-padding invariance.
- Concrete `[Nontrivial]` witnesses on `finiteGrassmannian 𝕜 1 2`: `instNontrivialWithChordalOneTwo`, `chordalDist_e0_e1_eq_one`, `chordalDist_e0_diag_eq_inv_sqrt_two`, `hasTopLeftSingularGap_diag_witness`.

**Literature-linked results**

- *theorem, exact match* — Chordal Grassmannian metric, metric-space type synonym, homeomorphism with the canonical Grassmannian topology, and top-ρ left singular subspace under a singular-value gap. (7 declarations; Conway, Hardin & Sloane 1996; Ye & Lim 2016; Golub & Van Loan 2012)
- *theorem, exact match* — Principal-sine and projector Frobenius-norm identities for chordal distance, triangle inequality, two-sided comparison with Kato's gap distance, and orthogonal-complement invariance. (6 declarations; Conway, Hardin & Sloane 1996; Ye & Lim 2016; Golub & Van Loan 2012)

**Sources**: [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Conway, Hardin & Sloane 1996](https://doi.org/10.1080/10586458.1996.10504585), *Packing Lines, Planes, etc.: Packings in Grassmannian Spaces*; [Ye & Lim 2016](https://doi.org/10.1137/15m1054201), *Schubert Varieties and Distances between Subspaces of Different Dimensions*


### Connectedness, Rank-One Covers, and Infinite Grassmannian Topology

`PaperLib.Topology.Grassmannian.Connectedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/Connectedness.lean) · 39 public theorems · 2 definitions · 798 lines

This module establishes the connectedness dichotomies of finite real and complex Stiefel manifolds, unoriented Grassmannians, and oriented real Grassmannians; compares rank-one real Grassmannian and oriented Grassmannian models with real projective space and the unit sphere; and proves path-connectedness, compact-stage exhaustion and factorization, normal Hausdorff ($T_4$) separation, and positive-rank nontriviality for the infinite Grassmannians.

**Main declarations**

- `TauCeti.finiteOrthonormalFrame.instUniqueZero`, `TauCeti.finiteOrthonormalFrame.nonempty_iff_le`, `TauCeti.finiteOrthonormalFrame.isEmpty_iff_lt`, `TauCeti.finiteOrthonormalFrame.tfae_pathConnectedSpace_complex`, `TauCeti.finiteOrthonormalFrame.pathConnectedSpace_complex_iff`, `TauCeti.finiteOrthonormalFrame.connectedSpace_complex_iff`, `TauCeti.finiteOrthonormalFrame.pathConnectedSpace_complex_of_le`, `TauCeti.finiteOrthonormalFrame.not_connectedSpace_real_self_of_pos`, `TauCeti.finiteOrthonormalFrame.tfae_pathConnectedSpace_real`, `TauCeti.finiteOrthonormalFrame.pathConnectedSpace_real_iff`, `TauCeti.finiteOrthonormalFrame.connectedSpace_real_iff`, `TauCeti.finiteOrthonormalFrame.pathConnectedSpace_real_of_lt`: connectedness regimes of complex and real Stiefel manifolds $V_r(\mathbb{K}^N)$.
- `TauCeti.finiteGrassmannian.instPreconnectedSpaceReal`, `TauCeti.finiteGrassmannian.instPreconnectedSpaceComplex`, `TauCeti.finiteGrassmannian.tfae_pathConnectedSpace_real`, `TauCeti.finiteGrassmannian.pathConnectedSpace_real_iff`, `TauCeti.finiteGrassmannian.connectedSpace_real_iff`, `TauCeti.finiteGrassmannian.pathConnectedSpace_real_of_le`, `TauCeti.finiteGrassmannian.tfae_pathConnectedSpace_complex`, `TauCeti.finiteGrassmannian.pathConnectedSpace_complex_iff`, `TauCeti.finiteGrassmannian.connectedSpace_complex_iff`, `TauCeti.finiteGrassmannian.pathConnectedSpace_complex_of_le`: preconnectedness and connectedness dichotomies of finite unoriented Grassmannians $\mathrm{Gr}_r(\mathbb{K}^N)$.
- `TauCeti.finiteOrientedGrassmannian.nonempty_iff_le`, `TauCeti.finiteOrientedGrassmannian.isEmpty_iff_lt`, `TauCeti.finiteOrientedGrassmannian.finite_fullRank`, `TauCeti.finiteOrientedGrassmannian.discreteTopology_fullRank`, `TauCeti.finiteOrientedGrassmannian.nontrivial_fullRank`, `TauCeti.finiteOrientedGrassmannian.not_connectedSpace_fullRank`, `TauCeti.finiteOrientedGrassmannian.tfae_pathConnectedSpace`, `TauCeti.finiteOrientedGrassmannian.pathConnectedSpace_iff`, `TauCeti.finiteOrientedGrassmannian.connectedSpace_iff`, `TauCeti.finiteOrientedGrassmannian.pathConnectedSpace_of_lt`: full-rank two-point discreteness and connectedness dichotomy of finite oriented real Grassmannians $\widetilde{\mathrm{Gr}}_r(\mathbb{R}^N)$.
- `TauCeti.finiteGrassmannian.realProjectiveHomeomorph`, `TauCeti.finiteGrassmannian.realProjectiveHomeomorph_mk`, `TauCeti.finiteGrassmannian.realProjectiveHomeomorph_symm_frameSpan`, `TauCeti.finiteGrassmannian.coe_realProjectiveHomeomorph_mk`, `TauCeti.finiteGrassmannian.mem_toEuclidean_realProjectiveHomeomorph_mk`, `TauCeti.finiteOrientedGrassmannian.sphereHomeomorph`, `TauCeti.finiteOrientedGrassmannian.sphereHomeomorph_apply`, `TauCeti.finiteOrientedGrassmannian.sphereHomeomorph_symm_orientedFrameSpan`, `TauCeti.finiteOrientedGrassmannian.forget_sphereHomeomorph`, `TauCeti.finiteOrientedGrassmannian.sphereHomeomorph_neg`: rank-one homeomorphisms $\mathbb{RP}^n \simeq_t \mathrm{Gr}_1(\mathbb{R}^{n+1})$ and $S^n \simeq_t \widetilde{\mathrm{Gr}}_1(\mathbb{R}^{n+1})$ intertwining the antipodal quotient and orientation-reversing deck involution.
- `TauCeti.infiniteGrassmannian.instPathConnectedSpaceReal`, `TauCeti.infiniteGrassmannian.instPathConnectedSpaceComplex`, `TauCeti.infiniteGrassmannian.exists_subset_range_toInfinite_of_isCompact`, `TauCeti.infiniteGrassmannian.exists_continuous_factor_toInfinite`, `TauCeti.infiniteGrassmannian.instNormalSpace`, `TauCeti.infiniteGrassmannian.instNontrivialSucc`: path-connectedness, compact-stage exhaustion and factorization, normal separation, and positive-rank nontriviality of $\mathrm{Gr}_k(\mathbb{K}^\infty)$.

**Literature-linked results**

- *theorem, exact match* — Canonical homeomorphisms Gr_1(ℝ^N) ≃ₜ ℝP^{N-1} and Gr̃_1(ℝ^N) ≃ₜ S^{N-1}, plus path-connectedness and normality of the infinite Grassmannian. (5 declarations; Hatcher 2002; Milnor & Stasheff 1974)
- *theorem, exact match* — Exact path-connectedness criteria for Stiefel and (oriented) Grassmann manifolds and compact-subset factorization into finite stages of the infinite Grassmannian. (7 declarations; Hatcher 2002; Milnor & Stasheff 1974; Husemöller 1994)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### The Doubly Infinite Grassmannian and Ye–Lim Subspace Metrics

`PaperLib.Topology.Grassmannian.DoublyInfinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/DoublyInfinite.lean) · 96 public theorems · 19 definitions · 1,248 lines

Flags: 1 formalization caveat

For a field `𝕜`, this module defines the **doubly infinite Grassmannian** `Grassmannian.DoublyInfinite 𝕜`, representing the disjoint union `⨆ k : ℕ, TauCeti.infiniteGrassmannian 𝕜 k` of all finite-dimensional subspaces of the countable coordinate space `ℕ →₀ 𝕜`, together with the canonical embeddings `ofFinite` and `ofSubmodule`.

**Main declarations**

- `Grassmannian.DoublyInfinite`, `DoublyInfinite.toSubmodule`, `DoublyInfinite.ext`, `DoublyInfinite.ofFinite`, `DoublyInfinite.ofSubmodule`, `DoublyInfinite.exists_common_ambient`
- `Grassmannian.DoublyInfinite.principalAngles`, `principalAngles_ofFinite`, `principalAngles_eq_zero_iff`
- `Grassmannian.DoublyInfinite.chordalPremetric`, `grassmannPremetric`, `procrustesPremetric`, `chordalPremetric_eq_zero_iff`, `grassmannPremetric_eq_zero_iff`, `procrustesPremetric_eq_zero_iff`
- `Grassmannian.DoublyInfinite.chordalDist`, `grassmannDist`, `procrustesDist`, `chordalDist_triangle`, `grassmannDist_triangle`, `procrustesDist_triangle`, `chordalDist_eq_zero_iff`, `grassmannDist_eq_zero_iff`, `procrustesDist_eq_zero_iff`
- `Grassmannian.DoublyInfinite.WithChordal`, `WithGrassmann`, `WithProcrustes`, `instMetricSpaceWithChordal`, `instMetricSpaceWithGrassmann`, `instMetricSpaceWithProcrustes`

**Literature-linked results**

- *theorem, exact match* — Doubly infinite Grassmannian Gr(∞), principal angles, Ye-Lim premetrics, and dimension-agnostic chordal, Grassmann geodesic, and Procrustes metrics. (13 declarations; Ye & Lim 2016)
- *theorem, exact match* — Characterization of zero Ye-Lim premetrics via subspace containment (X ≤ Y ∨ Y ≤ X) and identification of the doubly infinite distances with finite rank-padded Grassmannian distances. (6 declarations; Ye & Lim 2016)

**Sources**: [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ye & Lim 2016](https://doi.org/10.1137/15m1054201), *Schubert Varieties and Distances between Subspaces of Different Dimensions*


### Equal-Norm Grassmannian Locus, Moment Map, Hilbert--Mumford Polytope, and Descent

`PaperLib.Topology.Grassmannian.EqualNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/EqualNorm.lean) · 66 public theorems · 14 definitions · 1,342 lines

This module develops the torus moment map, energy functional, Hilbert--Mumford moment polytope criterion, real descent, and covering-space homotopy lifting on finite real, complex, and oriented Grassmannians (`TauCeti.finiteGrassmannian` and `TauCeti.finiteOrientedGrassmannian`):

1. **Moment map, energy functional, and equal-norm locus**: the torus moment map `momentMap V = (‖P_V e_0‖^2, ..., ‖P_V e_{N-1}‖^2)`, trace identity `∑ i, momentMap V i = r`, equal-norm target `equalNormTarget r N = (r / N, ..., r / N)`, closed equal-norm locus `equalNormLocus 𝕜 r N`, Schur--Horn exclusion `equalNormLocus 𝕜 r N ⊆ (unstableLocus 𝕜 r N)ᶜ`, shifted energy identity `momentEnergy V = ‖momentMap V - equalNormTarget r N‖^2 + r^2 / N` (for `0 < N`) with exact minimizer characterization, conjugation and complexification invariance, and the oriented equal-norm locus `orientedEqualNormLocus`.
2. **Unconditional Hilbert--Mumford polytope criterion**: for every `[RCLike 𝕜]`, `r : ℕ`, and `0 < N`, a plane `V : finiteGrassmannian 𝕜 r N` satisfies `equalNormTarget r N ∈ pluckerPolytope V` if and only if `V ∉ unstableLocus 𝕜 r N`, proved unconditionally via hyperplane separation, coordinate sorting, greedy basis extraction, and summation by parts.
3. **Real descent and covering-space homotopy lifting**: general covering-space lifting of strong deformation retractions (`isStrongDeformationRetract_preimage_of_isCoveringMap`), real descent from a conjugation-invariant complex strong deformation retraction (`HasConjInvariantComplexSDR`), and unconditional lifting to the oriented Grassmannian `finiteOrientedGrassmannian r N`.
4. **Base-case (under standard Lean axioms) witnesses**: explicit equal-norm and unstable lines in `finiteGrassmannian ℝ 1 2` together with an unconditional proof under standard Lean axioms of `HasConjInvariantComplexSDR 1 2` (and hence strong deformation retractions on real and oriented `Gr_1(ℝ^2)`).

**Main declarations**

- `TauCeti.finiteGrassmannian.momentMap`
- `TauCeti.finiteGrassmannian.sum_momentMap`
- `TauCeti.finiteGrassmannian.equalNormTarget`
- `TauCeti.finiteGrassmannian.equalNormLocus`
- `TauCeti.finiteGrassmannian.isClosed_equalNormLocus`
- `TauCeti.finiteGrassmannian.mem_equalNormLocus_iff_momentMap_eq`
- `TauCeti.finiteGrassmannian.equalNormLocus_subset_compl_unstableLocus`
- `TauCeti.finiteGrassmannian.momentEnergy`
- `TauCeti.finiteGrassmannian.momentEnergy_eq_norm_sub_sq_add`
- `TauCeti.finiteGrassmannian.div_le_momentEnergy`
- `TauCeti.finiteGrassmannian.momentEnergy_eq_div_iff`
- `TauCeti.finiteGrassmannian.momentMap_conjMap`
- `TauCeti.finiteGrassmannian.momentMap_toComplex`
- `TauCeti.finiteOrientedGrassmannian.orientedEqualNormLocus`
- `TauCeti.finiteGrassmannian.basisIndicator`
- `TauCeti.finiteGrassmannian.pluckerPolytope`
- `TauCeti.finiteGrassmannian.IsHilbertMumfordSemistable`
- `TauCeti.finiteGrassmannian.isHilbertMumfordSemistable_iff_notMem_unstableLocus`
- `TauCeti.isStrongDeformationRetract_preimage_of_isCoveringMap`
- `TauCeti.finiteGrassmannian.HasConjInvariantComplexSDR`
- `TauCeti.finiteGrassmannian.HasConjInvariantComplexSDR.isStrongDeformationRetract_real`
- `TauCeti.finiteOrientedGrassmannian.isStrongDeformationRetract_orientedEqualNormLocus_of_real`
- `TauCeti.finiteOrientedGrassmannian.isStrongDeformationRetract_orientedEqualNormLocus_of_complex`
- `TauCeti.finiteGrassmannian.hasConjInvariantComplexSDR_one_two`

**Literature-linked results**

- *theorem, exact match* — Diagonal torus moment map, moment energy functional, equal-norm frame locus, Plücker moment polytope (convex hull of basis indicators), and Hilbert-Mumford semistability predicate. (8 declarations; Kirwan 1984; Mumford, Fogarty & Kirwan 1994; Atiyah 1982)
- *theorem, exact match* — Trace conservation and minimum energy characterization of the equal-norm locus, equivalence of Hilbert-Mumford polytope semistability with avoiding the unstable Schubert locus, and covering-space SDR lifting. (7 declarations; Kirwan 1984; Mumford, Fogarty & Kirwan 1994; Atiyah 1982)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Kirwan 1984](https://doi.org/10.1515/9780691214566), *Cohomology of Quotients in Symplectic and Algebraic Geometry*; [Atiyah 1982](https://doi.org/10.1112/blms/14.1.1), *Convexity and Commuting Hamiltonians*


### Orthogonal Complement Duality, Operator Projections, and the Gap Metric on Finite Grassmannians

`PaperLib.Topology.Grassmannian.GapMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/GapMetric.lean) · 106 public theorems · 16 definitions · 1,084 lines

Over `𝕜` satisfying `RCLike 𝕜` (`ℝ` or `ℂ`), each `r`-plane `V : TauCeti.finiteGrassmannian 𝕜 r N` corresponds via `V.toEuclidean` to an `r`-dimensional subspace of `EuclideanSpace 𝕜 (Fin N)` with orthogonal projection `starProjectionMap V`. We develop:

1. **Isometric pushforwards, orthogonal complement, projector locus, and gap distance**: closed embeddings `mapLinearIsometry` and homeomorphisms `mapLinearIsometryEquiv` along Euclidean linear isometries and unitary matrices; `orthogonal` sending `V` to `Vᗮ` of rank `N - r`; `projectorLocus 𝕜 r N` of rank-`r` self-adjoint idempotent operators; and the Kato projection gap `gapDist V W = ‖starProjectionMap V - starProjectionMap W‖`.
2. **Orthogonal complement duality and tautological complement pullback**: `starProjectionMap V.orthogonal = 1 - starProjectionMap V`, continuity and unitary equivariance of `orthogonal`, the sharp bijectivity criterion `Function.Bijective orthogonal ↔ r ≤ N`, involutivity up to `rankCongr`, `orthogonalHomeomorph`, `hyperplaneHomeomorphProjectivization`, and the total-space homeomorphism `tautologicalOrthogonalHomeomorphPullback` identifying `TautologicalOrthogonal 𝕜 r N` with `orthogonal *ᵖ Tautological 𝕜 (N - r) N`.
3. **Closed projector embedding, gap metric topology, and radius-`1` chart domain**: closedness/compactness of `projectorLocus 𝕜 r N`, trace `r`, and `projectorLocusHomeomorph`; invariance of `gapDist` under `orthogonal`, arbitrary linear isometries, `ambientInclusion`, and `ambientStabilization`, the equal-rank directed sine law, unit-ball characterizations of transversality and `Set.range graph`, and the compact metric carrier `WithGap 𝕜 r N`.

**Main declarations**

- `TauCeti.finiteGrassmannian.mapLinearIsometry`, `mapLinearIsometryEquiv`, `isClosedEmbedding_mapLinearIsometry`, `mapLinearIsometryEquiv_unitary`: functorial pushforwards along linear isometries and compatibility with the homogeneous unitary action.
- `TauCeti.finiteGrassmannian.orthogonal`, `rankCongr`, `bijective_orthogonal_iff`, `orthogonalHomeomorph`, `hyperplaneHomeomorphProjectivization`: orthogonal complement duality.
- `TauCeti.finiteGrassmannian.tautologicalOrthogonalEquivPullback`, `tautologicalOrthogonalHomeomorphPullback`: `γ⊥ ≅ orthogonal *ᵖ γ`.
- `TauCeti.finiteGrassmannian.starProjectionMap`, `projectorLocus`, `trace_starProjectionMap`, `range_starProjectionMap_eq_projectorLocus`, `projectorLocusHomeomorph`: projector locus model.
- `TauCeti.finiteGrassmannian.gapDist`, `gapDist_mapLinearIsometry`, `gapDist_eq_directedProjectionGap`, `gapDist_lt_one_iff_disjoint_orthogonal`, `mem_range_graph_iff_gapDist_lt_one`, `mem_graphChart_source_iff_gapDist_lt_one`: Kato gap API.
- `TauCeti.finiteGrassmannian.WithGap`, `toWithGap`, `ofWithGap`, `instMetricSpaceWithGap`, `withGapHomeomorph`, `isOpen_iff_gapDist`, `isometry_starProjectionMap_withGap`: compact metric carrier and `finiteGrassmannian 𝕜 1 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Orthogonal complement homeomorphism, orthogonal projector embedding, Kato gap distance, and compact metric-space identification. (10 declarations; Kato 1995; Husemöller 1994)
- *theorem, exact match* — Closed embedding into self-adjoint idempotents, operator-norm gap identity, isometric embedding of WithGap, and topological equivalence with the canonical Grassmannian topology. (5 declarations; Kato 1995; Milnor & Stasheff 1974)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Procrustes and Grassmann Geodesic Metrics on Finite Grassmannians

`PaperLib.Topology.Grassmannian.GeodesicMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/GeodesicMetric.lean) · 54 public theorems · 13 definitions · 1,386 lines

Over `𝕜` satisfying `RCLike 𝕜` (`ℝ` or `ℂ`), this module develops the canonical **Procrustes metric** `TauCeti.finiteGrassmannian.procrustesDist` and the canonical **Grassmann geodesic (arc-length) metric** `TauCeti.finiteGrassmannian.grassmannDist` on the finite Grassmannian `TauCeti.finiteGrassmannian 𝕜 r N`, together with their principal-angle formulas, metric-space axioms, isometric/unitary/zero-padding invariances, comparison inequalities with `chordalDist`, and compact metric carriers `WithProcrustes 𝕜 r N` and `WithGrassmann 𝕜 r N` inducing the frame-quotient topology.

**Main declarations**

- `procrustesDist`, `procrustesDist_def`, `procrustesDist_nonneg`, `procrustesDist_self`, `procrustesDist_comm`, `sq_procrustesDist_eq_four_mul_sum_sq_sin_half`, `sq_procrustesDist_eq_two_mul_sum_one_sub_cos`, `procrustesDist_eq_zero_iff`, `procrustesDist_pos_iff`, `procrustesDist_triangle`, `procrustesDist_mapLinearIsometry`, `procrustesDist_mapLinearIsometryEquiv`, `procrustesDist_unitaryGroup_smul`, `procrustesDist_ambientInclusion`, `procrustesDist_ambientStabilization`, `procrustesDist_le_sqrt_two_mul_rank`, `chordalDist_le_procrustesDist`, `procrustesDist_le_sqrt_two_mul_chordalDist`, `WithProcrustes`, `toWithProcrustes`, `ofWithProcrustes`, `instMetricSpaceWithProcrustes`, `dist_withProcrustes`, `dist_toWithProcrustes`, `withProcrustesHomeomorph`, `instCompactSpaceWithProcrustes`.
- `grassmannDist`, `grassmannDist_def`, `grassmannDist_nonneg`, `grassmannDist_self`, `grassmannDist_comm`, `sq_grassmannDist_eq_sum_sq_ascendingPrincipalAngles`, `grassmannDist_eq_zero_iff`, `grassmannDist_pos_iff`, `grassmannDist_triangle`, `grassmannDist_mapLinearIsometry`, `grassmannDist_mapLinearIsometryEquiv`, `grassmannDist_unitaryGroup_smul`, `grassmannDist_ambientInclusion`, `grassmannDist_ambientStabilization`, `grassmannDist_le_sqrt_rank_mul_pi_div_two`, `chordalDist_le_grassmannDist`, `procrustesDist_le_grassmannDist`, `grassmannDist_le_pi_div_two_mul_chordalDist`, `WithGrassmann`, `toWithGrassmann`, `ofWithGrassmann`, `instMetricSpaceWithGrassmann`, `dist_withGrassmann`, `dist_toWithGrassmann`, `withGrassmannHomeomorph`, `instCompactSpaceWithGrassmann`.
- Concrete witnesses on `finiteGrassmannian ℝ 1 2`: `instNontrivialWithProcrustesOneTwo`, `instNontrivialWithGrassmannOneTwo`, `procrustesDist_graph_one_neg_one_real`, `grassmannDist_graph_one_neg_one_real`, `procrustesDist_graph_zero_one_real`, `grassmannDist_graph_zero_one_real`.

**Literature-linked results**

- *theorem, exact match* — Procrustes and Grassmann geodesic distances and their compact metric-space type synonyms. (8 declarations; Edelman, Arias & Smith 1998; Ye & Lim 2016)
- *theorem, exact match* — Principal-angle formulas, triangle inequalities, and sharp bi-Lipschitz equivalence chains d_chord ≤ d_Proc ≤ d_Gr ≤ (π/2) d_chord. (8 declarations; Edelman, Arias & Smith 1998; Ye & Lim 2016)

**Sources**: [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Edelman, Arias & Smith 1998](https://doi.org/10.1137/s0895479895290954), *The Geometry of Algorithms with Orthogonality Constraints*; [Ye & Lim 2016](https://doi.org/10.1137/15m1054201), *Schubert Varieties and Distances between Subspaces of Different Dimensions*


### Functoriality, Coordinate Graph Atlas, and Homogeneous Models of Finite Grassmannians

`PaperLib.Topology.Grassmannian.Homogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/Homogeneous.lean) · 102 public theorems · 17 definitions · 1,146 lines

Functorial homeomorphisms and coordinate-permutation actions on finite Grassmannians, closed embeddings along injective linear maps and Plücker coordinates, second-countability, metrizability, and sharp cardinality dichotomies (`0 < r < N`), the open permuted coordinate graph atlas covering `TauCeti.finiteGrassmannian 𝕜 r (r + q)`, and transitive homogeneous quotient descriptions under `GL (Fin N) 𝕜`, `Matrix.unitaryGroup (Fin N) 𝕜`, and `Matrix.specialUnitaryGroup (Fin N) 𝕜`, culminating in `U(r) × U(m) ≃ₜ H_{r, r+m}`.

**Main declarations**

- `TauCeti.finiteGrassmannian.mapEquiv`, `TauCeti.finiteGrassmannian.mapHomeomorph`, `TauCeti.finiteGrassmannian.permLinearEquiv`, `TauCeti.finiteGrassmannian.permEquiv`, `TauCeti.finiteGrassmannian.permHomeomorph`: functorial and coordinate-permutation maps.
- `TauCeti.finiteGrassmannian.isClosedEmbedding_map`, `TauCeti.finiteGrassmannian.isClosedEmbedding_pluckerMap`, `TauCeti.finiteGrassmannian.instSecondCountableTopology`, `TauCeti.finiteGrassmannian.instMetrizableSpace`, `TauCeti.finiteGrassmannian.subsingleton_iff`, `TauCeti.finiteGrassmannian.nontrivial_iff`: closed embeddings, metrizability, and dichotomies.
- `TauCeti.finiteGrassmannian.permGraph`, `TauCeti.finiteGrassmannian.frameSpan_eq_permGraph_iff`, `TauCeti.finiteGrassmannian.exists_permGraph_eq`, `TauCeti.finiteGrassmannian.permGraphChart`, `TauCeti.finiteGrassmannian.iUnion_permGraphChart_source`: permuted coordinate graph atlas.
- `TauCeti.finiteFullRankFrame.glMap`, `TauCeti.finiteGrassmannian.basePlane`, `TauCeti.finiteGrassmannian.isOpenQuotientMap_frameSpan_toFullRankFrame`, `TauCeti.finiteGrassmannian.isClosedMap_frameSpan_toFullRankFrame`, `TauCeti.finiteGrassmannian.unitaryPlaneStabilizer`, `TauCeti.finiteGrassmannian.specialUnitaryPlaneStabilizer`, `TauCeti.finiteGrassmannian.unitaryPlaneQuotientHomeomorph`, `TauCeti.finiteGrassmannian.specialUnitaryPlaneQuotientHomeomorph`, `Matrix.UnitaryGroup.blockSumFin`, `Matrix.UnitaryGroup.isClosedEmbedding_blockSumFin`, `TauCeti.finiteGrassmannian.range_blockSumFin_eq_unitaryPlaneStabilizer`, `TauCeti.finiteGrassmannian.unitaryPlaneStabilizerMulEquiv`, `TauCeti.finiteGrassmannian.unitaryPlaneStabilizerHomeomorph`: ambient group actions, open/closed Stiefel quotient, equivariant homogeneous coset homeomorphisms, and block-diagonal stabilizer.

**Literature-linked results**

- *theorem, exact match* — Permuted coordinate graph charts and unitary/special-unitary homogeneous-space quotient homeomorphisms. (8 declarations; Lee 2012; Husemöller 1994)
- *theorem, exact match* — Closedness of the Plücker embedding, open coordinate graph cover, transitivity of SU(r+q), and stabilizer identification U(r) × U(q). (5 declarations; Lee 2012; Husemöller 1994)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*


### Pajor's Metric Entropy Packing Bounds for the Real Grassmannian

`PaperLib.Topology.Grassmannian.MetricEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/MetricEntropy.lean) · 12 public theorems · 10 definitions · 1,468 lines

This module formalizes Pajor's (1998) global and local Frobenius-norm packing theorems for the real Grassmannian of rank-$r$ orthogonal projections in $M_p(\mathbb{R})$, together with a sharp volumetric impossibility counterexample showing that bounded-diameter packings cannot have unboundedly growing cardinality as the radius shrinks.

**Main declarations**

- `Matrix.IsRankROrthProj`, `Matrix.isRankROrthProj_def`, `Matrix.isRankROrthProj_iff`: symmetric idempotent $p \times p$ real matrices of trace $r$.
- `Matrix.grassmannGraphFrame`, `Matrix.grassmannGraphFrame_def`, `Matrix.graphProj`, `Matrix.graphProj_def`, `Matrix.isRankROrthProj_graphProj`, `Matrix.graphProj_zero`: the smooth graph-chart embedding $B \mapsto E (I_r + B^{\mathsf{T}} B)^{-1} E^{\mathsf{T}}$ from $M_{(p-r) \times r}(\mathbb{R})$ into rank-$r$ orthogonal projections in $M_p(\mathbb{R})$.
- `Matrix.frobenius_graphProj_sub_le`, `Matrix.inv_sqrt_two_mul_frobenius_le_graphProj_sub`: exact bi-Lipschitz equivalence between Frobenius distance on the operator-norm unit ball $\{B : \lVert B \rVert_{\mathrm{op}} \le 1\}$ and Frobenius distance between graph projections.
- `Matrix.exists_finset_l2OpNorm_ball_packing`: Gaussian volume lower bound and greedy maximal packing in the $\ell^2$-operator-norm ball of $M_{m \times r}(\mathbb{R})$.
- `Matrix.exists_grassmannian_global_packing`: Pajor's global Grassmannian packing theorem at scale $\varepsilon \in (0, 1]$ with cardinality at least $\frac{1}{2} (c_0 / \varepsilon)^{r(p-r)}$.
- `Matrix.exists_grassmannian_local_packing`: Pajor's local Grassmannian packing theorem at scale $\varepsilon \in (0, 1]$ with cardinality at least $2^{r(p-r)}$ and two-sided Frobenius separation $c_1 \varepsilon \sqrt{r} \le \lVert P - Q \rVert_{\mathrm{F}} \le c_2 \varepsilon \sqrt{r}$.
- `Matrix.not_exists_grassmannian_bounded_diam_unbounded_card`: sharp volumetric impossibility counterexample on $r = 1, p = 2$ showing that no bounded-diameter family of rank-$1$ projections can have cardinality growing as $\lfloor \bar{c} / \varepsilon \rfloor$ for all $\varepsilon > 0$.

**Literature-linked results**

- *theorem, exact match* — Rank-r symmetric idempotent projector predicate and graph-chart embedding B ↦ E(I_r + BᵀB)⁻¹Eᵀ. (3 declarations; Pajor 1998; Szarek 1983)
- *theorem, exact match* — Bi-Lipschitz Frobenius equivalence on the operator-norm unit ball, Pajor's global and local Grassmannian packing bounds, and volumetric impossibility of unbounded packings at bounded diameter. (5 declarations; Pajor 1998; Szarek 1983; Vershynin 2018)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Pajor 1998](https://doi.org/10.1017/9781009701761.019), *Metric Entropy of the Grassmann Manifold*; [Szarek 1983](https://doi.org/10.1007/bf02393205), *The finite dimensional basis problem with an appendix on nets of Grassmann manifolds*


### Oriented Rank Stabilization and the Partial Flag Sphere Bundles

`PaperLib.Topology.Grassmannian.OrientedFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/OrientedFlag.lean) · 47 public theorems · 17 definitions · 979 lines

Reusable topological infrastructure on finite oriented real Grassmannians `TauCeti.finiteOrientedGrassmannian r N`:

1. **Oriented rank stabilization**: the closed embedding `rankStabilization` ($\widetilde{j} : \widetilde{G}_{N,r} \hookrightarrow \widetilde{G}_{N+1,r+1}$) prepending $e_0$, lifting `TauCeti.finiteGrassmannian.rankStabilization`, intertwining `VectorBundleOrientationCover.deck`, and identifying its range with oriented planes containing $e_0$.
2. **Oriented orthogonal complement bundle**: the pullback bundle `TautologicalOrthogonal` ($\widetilde{\gamma}_{N,r}^\perp$), total-space embeddings into `finiteOrientedGrassmannian r N × EuclideanSpace ℝ (Fin N)`, and continuity of fibre norms.
3. **Partial flag space and dual sphere-bundle identifications**: the compact Hausdorff partial flag space `PartialFlagSpace r N` ($W_{r,1}^N = \{(P, v) \in \widetilde{G}_{N,r} \times S^{N-1} \mid v \perp P\}$), its projections `partialFlagFst` ($p_1$) and `partialFlagSpan` ($\mathrm{sp}$), explicit homeomorphisms `partialFlagEquivOrthogonalSphere` ($W_{r,1}^N \simeq_t S(\widetilde{\gamma}_{N,r}^\perp)$) and `partialFlagEquivTautologicalSphere` ($W_{r,1}^N \simeq_t S(\widetilde{\gamma}_{N,r+1})$), and sharp non-vacuity and empty-regime witnesses.

**Main declarations**

- **Oriented rank stabilization**: `rankStabilization`, `rankStabilizationMap`, `forget_rankStabilization`, `rankStabilization_orientedFrameSpan`, `continuous_rankStabilization`, `rankStabilization_injective`, `isClosedEmbedding_rankStabilization`, `rankStabilization_deck`, `mem_range_rankStabilization_iff`.
- **Oriented orthogonal complement bundle**: `TautologicalOrthogonal`, `isEmbedding_totalSpace_tautological`, `isEmbedding_totalSpace_tautologicalOrthogonal`, `continuous_norm_tautological`, `continuous_norm_tautologicalOrthogonal`.
- **Partial flag space and dual sphere bundles**: `PartialFlagSpace`, `isClosed_partialFlagSet`, `instCompactSpacePartialFlagSpace`, `partialFlagFst`, `partialFlagSpan`, `partialFlagSpan_deck`, `partialFlagSpan_neg`, `partialFlagEquivOrthogonalSphere`, `partialFlagEquivTautologicalSphere`, `nonempty_partialFlagSpace_iff`, `isEmpty_partialFlagSpace_iff`, `nontrivial_partialFlagSpace_iff`.

**Literature-linked results**

- *theorem, exact match* — Oriented rank stabilization map, orthogonal tautological bundle, partial flag space, and homeomorphisms with the orthogonal and tautological unit sphere bundles. (6 declarations; Milnor & Stasheff 1974; Husemöller 1994)
- *theorem, exact match* — Closed embedding of oriented rank stabilization and exact nonemptiness / nontriviality criteria for the partial flag space. (3 declarations; Milnor & Stasheff 1974; Husemöller 1994)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Manifold Disk-Pinch Surgery and Cohomology Evaluation Additivity

`PaperLib.Topology.Grassmannian.PinchSurgery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/PinchSurgery.lean) · 41 public theorems · 23 definitions · 1,475 lines

Given a compact oriented `(m + 1)`-manifold `M` equipped with an open coordinate embedding `e : (Fin (m + 1) → ℝ) → M` (`IsOpenEmbedding e`) and continuous maps `f : C(M, N)` and `ν : C(S^{m + 1}, N)` into a path-connected space `N`, this module constructs the topological disk-pinch map `p : M → M ∨ S^{m + 1}`, the collar-adjusted surgery map `f_ν : M → N`, and proves cohomology-evaluation additivity (`lem:change_of_euler`) together with stabilization invariance and sign-reversible surgery iteration.

**Main declarations**

- `TauCeti.chartCollapseToSphere`, `TauCeti.degree_chartCollapseToSphere`: collapse `M → S^{m + 1}` on `e(ball 0 1)` of degree `±1`.
- `TauCeti.manifoldPinchMap`, `homotopic_proj_zero_manifoldPinchMap`, `homotopic_proj_one_manifoldPinchMap`: disk-pinch map `M → M ∨ S^{m + 1}` and its projections.
- `TauCeti.sphereReflection`, `degree_sphereReflection_eq_neg_one`: basepoint-fixing reflection on `S^{m + 1}` of degree `-1`.
- `TauCeti.manifoldSurgeryMap`, `evalFundamentalClass_manifoldSurgeryMap`, `homotopic_comp_manifoldSurgeryMap_of_nullhomotopic`: collar-adjusted surgery map, evaluation additivity, and stabilization homotopy invariance.
- `TauCeti.exists_manifoldSurgeryMap_add_and_sub`, `TauCeti.exists_iterated_manifoldSurgeryMap_eval_eq_zero`: `+`/`-` surgery and iterated killing.

**Literature-linked results**

- *theorem, exact match* — Chart disk-collapse and radial annulus expansion, manifold pinch map M → M ∨ S^{m+1}, orientation-reversing sphere reflection, and surgery-modified map f_ν. (7 declarations; Hatcher 2002; Bredon 1993)
- *theorem, exact match* — Degree of chart collapse and sphere reflection, wedge-sum cohomology splitting, additivity of fundamental-class evaluation under pinch surgery, and iterated killing of top cohomology evaluation. (6 declarations; Hatcher 2002; Bredon 1993)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*


### Unit-Sphere Plücker Embeddings, the Plücker–Klein Quadric, and Totally Nonnegative Contractibility

`PaperLib.Topology.Grassmannian.PluckerQuadric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/PluckerQuadric.lean) · 72 public theorems · 23 definitions · 1,457 lines

This module develops three layers of the real Plücker geometry and topology of finite oriented Grassmannians:

1. **Unit-sphere Plücker closed embedding in arbitrary rank `(r, N)`**: For any `r : ℕ+` and `N : ℕ`, Cauchy–Binet and `SO(r)`-invariance descend the Plücker map on orthonormal frames `V_r(ℝ^N)` to `orientedPluckerMap r N : finiteOrientedGrassmannian r N → S^{C(N, r) - 1}`, which negates under `VectorBundleOrientationCover.deck`, is injective, and is a closed topological embedding.
2. **The `(2, 4)` Plücker–Klein quadric sphere and `S² × S²` splitting**: Transporting `orientedPluckerMap 2 4` along `powersetCardFourTwoEquiv : Set.powersetCard (Fin 4) 2 ≃ Fin 6` identifies `Set.range orientedPluckerSix` with `pluckerQuadricSphere` via rank-`4` Klein bivector decomposability and positive-determinant `2 × 2` Gram–Schmidt orthonormalization, yielding `pluckerQuadricHomeomorph`, `pluckerQuadricSphereHomeomorphProd`, and `sphereProdHomeomorph : finiteOrientedGrassmannian 2 4 ≃ₜ S² × S²`.
3. **Totally nonnegative and totally positive Plücker quadrics**: Under `pluckerQuadricSphereHomeomorphProd`, `totallyNonnegPluckerQuadric` and `totallyPosPluckerQuadric` map homeomorphically onto `totallyNonnegSphereProd` and `totallyPosSphereProd` in `S² × S²`. An explicit two-stage contraction to `((1/√2, 0, 1/√2), (0, 1, 0))` proves `closure totallyPosPluckerQuadric = totallyNonnegPluckerQuadric`, `ContractibleSpace`, and `TauCeti.eulerChar = 1` for `totallyNonnegPluckerQuadric`, `totallyNonnegOrientedGrassmannian`, and `totallyPosPluckerQuadric`.

**Main declarations**

- `TauCeti.finiteOrientedGrassmannian.sum_plucker_sq_orthonormalFrame`, `TauCeti.finiteOrientedGrassmannian.plucker_specialOrthogonal_smul`, `TauCeti.finiteOrientedGrassmannian.orientedPluckerMap`, `TauCeti.finiteOrientedGrassmannian.orientedPluckerMap_deck`, `TauCeti.finiteOrientedGrassmannian.orientedPluckerMap_injective`, `TauCeti.finiteOrientedGrassmannian.isClosedEmbedding_orientedPluckerMap`
- `TauCeti.finiteOrientedGrassmannian.powersetCardFourTwoEquiv`, `TauCeti.finiteOrientedGrassmannian.orientedPluckerSix`, `TauCeti.finiteOrientedGrassmannian.pluckerQuadricSphere`, `TauCeti.finiteOrientedGrassmannian.range_orientedPluckerSix`, `TauCeti.finiteOrientedGrassmannian.pluckerQuadricHomeomorph`, `TauCeti.finiteOrientedGrassmannian.pluckerQuadricSphereHomeomorphProd`, `TauCeti.finiteOrientedGrassmannian.sphereProdHomeomorph`
- `TauCeti.finiteOrientedGrassmannian.totallyNonnegPluckerQuadric`, `TauCeti.finiteOrientedGrassmannian.totallyPosPluckerQuadric`, `TauCeti.finiteOrientedGrassmannian.totallyNonnegOrientedGrassmannian`, `TauCeti.finiteOrientedGrassmannian.totallyNonnegOrientedGrassmannianHomeomorph`, `TauCeti.finiteOrientedGrassmannian.closure_totallyPosPluckerQuadric_eq`, `TauCeti.finiteOrientedGrassmannian.instContractibleSpaceTotallyNonnegPluckerQuadric`, `TauCeti.finiteOrientedGrassmannian.instContractibleSpaceTotallyNonnegOrientedGrassmannian`, `TauCeti.finiteOrientedGrassmannian.instContractibleSpaceTotallyPosPluckerQuadric`, `TauCeti.finiteOrientedGrassmannian.eulerChar_totallyNonnegPluckerQuadric`, `TauCeti.finiteOrientedGrassmannian.eulerChar_totallyNonnegOrientedGrassmannian`, `TauCeti.finiteOrientedGrassmannian.eulerChar_totallyPosPluckerQuadric`

**Literature-linked results**

- *theorem, exact match* — Oriented unit-sphere Plücker map, Klein quadric homeomorphism Gr̃_2(ℝ^4) ≃ₜ S² × S², and totally nonnegative/positive loci with contractibility instances. (10 declarations; Griffiths & Harris 1994; Postnikov 2006; Galashin, Karp & Lam 2021)
- *theorem, exact match* — Cauchy-Binet unit-sphere normalization, Plücker-Klein quadric image characterization, closure of the totally positive part equaling the totally nonnegative part, and Euler characteristic 1. (5 declarations; Griffiths & Harris 1994; Postnikov 2006; Galashin, Karp & Lam 2021)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Postnikov 2006](https://arxiv.org/abs/math/0609764), *Total positivity, Grassmannians, and networks*; [Galashin, Karp & Lam 2021](https://doi.org/10.1016/j.aim.2021.108123), *The totally nonnegative Grassmannian is a ball*


### Principal-Angle Orbits, Ye–Lim Factorization, and Graph-Subspace Gap Bounds

`PaperLib.Topology.Grassmannian.PrincipalOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/PrincipalOrbit.lean) · 59 public theorems · 6 definitions · 1,402 lines

Over `𝕜` satisfying `RCLike 𝕜` (`ℝ` or `ℂ`), this module develops three pillars of Grassmannian invariant theory and operator-graph perturbation theory:

1. **Subspace cosine–sine index reversal and ascending principal angles**: In `TauCeti`, both `Submodule.principalCosines U V` and `Submodule.principalAngles U V` are listed in nonincreasing (`Antitone`) order. Because `cos` is strictly decreasing on `[0, π / 2]`, for any finite-dimensional subspaces `U, V ≤ E` and `i < finrank 𝕜 U` we prove the index-reversed Pythagorean and inverse-cosine identities `(U.principalCosines V i) ^ 2 + (U.principalSines V (finrank 𝕜 U - 1 - i)) ^ 2 = 1`, `Real.cos (U.principalAngles V (finrank 𝕜 U - 1 - i)) = U.principalCosines V i`, and `U.principalAngles V (finrank 𝕜 U - 1 - i) = Real.arccos (U.principalCosines V i)`, together with isometric invariance of principal cosines, sines, and angles. On `TauCeti.finiteGrassmannian 𝕜 r N`, we define `ascendingPrincipalAngles V W : Fin r → ℝ` and establish its monotonicity, `[0, π / 2]` range, symmetry, isometric/unitary/zero-padding invariance, and exact links to `principalCosines`, `gapDist`, and `chordalDist`.
2. **Diagonal `U(N)` / `O(N)` two-subspace orbit classification and Ye–Lim factorization**: Constructing canonical Halmos–Jordan orthonormal configurations in any finite-dimensional inner product space, we prove that two equal-rank subspace pairs `(V, W)` and `(V', W')` in `TauCeti.finiteGrassmannian 𝕜 r N` lie in the same diagonal `Matrix.unitaryGroup (Fin N) 𝕜`-orbit (and, over `ℝ`, the same `Matrix.orthogonalGroup (Fin N) ℝ`-orbit) if and only if their principal angles agree (`exists_unitaryGroup_smul_eq_iff_principalAngles_eq`). As a corollary we obtain **Ye–Lim's theorem** (`exists_eq_comp_ascendingPrincipalAngles_of_unitaryGroup_invariant`, Ye–Lim 2016, Theorem 2): every diagonally `U(N)`- or `O(N)`-invariant function on pairs of `r`-planes factors through `ascendingPrincipalAngles`.
3. **Qiu–Davison two-sided gap bounds for operator and matrix graph subspaces**: For bounded linear operators `F, G : E₁ →L[𝕜] E₂` between inner product spaces with `E₁` complete, we define the closed complete graph subspace `F.graphSubmodule` in `WithLp 2 (E₁ × E₂)` and prove Qiu–Davison's sharp two-sided projection-gap inequalities `‖F - G‖ / (√(1 + ‖F‖ ^ 2) * √(1 + ‖G‖ ^ 2)) ≤ F.graphSubmodule.projectionGap G.graphSubmodule` and `F.graphSubmodule.projectionGap G.graphSubmodule ≤ ‖F - G‖` (Qiu–Davison 1992, Proposition 7), along with finite-dimensional corollaries for block-column range subspaces `LinearMap.range (Matrix.toEuclideanLin (Matrix.fromRows 1 F))` and Grassmannian coordinate graphs `TauCeti.finiteGrassmannian.graph A`, plus concrete sharpness and orbit-separation witnesses on `finiteGrassmannian ℝ 1 2` and `Matrix (Fin 1) (Fin 1) ℝ`.

**Main declarations**

- `Submodule.sq_principalCosines_add_sq_principalSines_sub`, `Submodule.cos_principalAngles_sub`, `Submodule.principalAngles_sub_eq_arccos_principalCosines`, `Submodule.sin_arccos_principalCosines`, `Submodule.principalCosines_map_linearIsometry`, `Submodule.principalSines_map_linearIsometry`, `Submodule.principalAngles_map_linearIsometry`: subspace cosine–sine reversal and isometric invariance.
- `TauCeti.finiteGrassmannian.ascendingPrincipalAngles`, `ascendingPrincipalAngles_monotone`, `ascendingPrincipalAngles_comm`, `ascendingPrincipalAngles_unitaryGroup_smul`, `cos_ascendingPrincipalAngles`, `ascendingPrincipalAngles_eq_arccos_principalCosines`, `sin_ascendingPrincipalAngles_sub_one`, `sin_ascendingPrincipalAngles_last`, `sq_chordalDist_eq_sum_sq_sin_ascendingPrincipalAngles`: ascending principal angles API.
- `Submodule.exists_linearIsometryEquiv_map_eq_iff_principalAngles_eq`, `TauCeti.finiteGrassmannian.exists_unitaryGroup_smul_eq_iff_principalAngles_eq`, `exists_unitaryGroup_smul_eq_iff_ascendingPrincipalAngles_eq`, `exists_orthogonalGroup_smul_eq_iff_principalAngles_eq`, `exists_orthogonalGroup_smul_eq_iff_ascendingPrincipalAngles_eq`, `exists_eq_comp_ascendingPrincipalAngles_of_unitaryGroup_invariant`, `exists_eq_comp_ascendingPrincipalAngles_of_unitaryGroup_invariant_of_le`, `exists_eq_comp_ascendingPrincipalAngles_of_orthogonalGroup_invariant`: Halmos–Jordan two-subspace orbit theorem and Ye–Lim factorization.
- `ContinuousLinearMap.graphSubmodule`, `ContinuousLinearMap.instCompleteSpaceGraphSubmodule`, `ContinuousLinearMap.projectionGap_graphSubmodule_zero`, `ContinuousLinearMap.projectionGap_graphSubmodule_le`, `ContinuousLinearMap.div_sqrt_le_projectionGap_graphSubmodule`, `Matrix.projectionGap_range_toEuclideanLin_fromRows_one_le`, `Matrix.div_sqrt_le_projectionGap_range_toEuclideanLin_fromRows_one`, `TauCeti.finiteGrassmannian.gapDist_ofOrthonormalCols_eq_l2_opNorm_proj_sub`, `TauCeti.finiteGrassmannian.gapDist_eq_l2_opNorm_conjTranspose_mul`, `TauCeti.finiteGrassmannian.gapDist_ofOrthonormalCols_eq_l2_opNorm_conjTranspose_mul`, `TauCeti.finiteGrassmannian.gapDist_graph_zero_right`, `TauCeti.finiteGrassmannian.gapDist_graph_le`, `TauCeti.finiteGrassmannian.div_sqrt_le_gapDist_graph`: `ℓ²`-operator-norm orthonormal-frame identities and Qiu–Davison graph-subspace gap bounds.
- Concrete `ℝ`-witnesses on `finiteGrassmannian ℝ 1 2` and `Matrix (Fin 1) (Fin 1) ℝ`: `gapDist_graph_one_zero_real`, `ascendingPrincipalAngles_graph_zero_one_real`, `gapDist_graph_one_neg_one_real`, `gapDist_graph_one_neg_one_eq_qiu_davison_lower`, `ascendingPrincipalAngles_graph_one_neg_one_real`, `exists_orthogonalGroup_smul_graph_one_neg_one`, `not_exists_orthogonalGroup_smul_graph_zero_one_orthogonal`, `not_exists_lt_one_gapDist_graph_le_mul_norm_sub`.

**Literature-linked results**

- *theorem, exact match* — Ascending principal angles in [0, π/2] and closed graph submodule of a bounded linear operator. (2 declarations; Ye & Lim 2016; Kato 1995)
- *theorem, exact match* — Jordan's principal-angle orbit theorem, Ye-Lim factorization of unitarily invariant two-plane functions through principal angles, and two-sided operator-graph gap bounds. (8 declarations; Ye & Lim 2016; Kato 1995; Foias, Georgiou & Smith 1993)

**Sources**: [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ye & Lim 2016](https://doi.org/10.1137/15m1054201), *Schubert Varieties and Distances between Subspaces of Different Dimensions*; [Foias, Georgiou & Smith 1993](https://doi.org/10.1137/0331071), *Robust Stability of Feedback Systems: A Geometric Approach Using the Gap Metric*


### Rank-Padding Embedding on Finite Grassmannians

`PaperLib.Topology.Grassmannian.RankPadding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/RankPadding.lean) · 4 public theorems · 4 definitions · 632 lines

Over a field `𝕜`, this module defines the **rank-padding embedding** `Grassmannian.padToRank : TauCeti.finiteGrassmannian 𝕜 k N → TauCeti.finiteGrassmannian 𝕜 r (N + r)` for `k ≤ r`, which places a `k`-plane `V ⊆ 𝕜^N` in the first `N` coordinates, adjoins `r - k` free coordinates in `[N, N + (r - k))`, and pads the final `k` coordinates `[N + (r - k), N + r)` with zeros.

**Main declarations**

- `Grassmannian.padToRank`, `Grassmannian.mem_padToRank_iff`
- `Grassmannian.principalCosines_padToRank`
- `Grassmannian.ascendingPrincipalAngles_padToRank`
- `Grassmannian.sum_comp_ascendingPrincipalAngles_padToRank`

**Literature-linked results**

- *theorem, exact match* — Rank-padding embedding mapping a k-plane in 𝕜^N to an r-plane in 𝕜^{N+r}. (1 declaration; Ye & Lim 2016)
- *theorem, exact match* — Principal-cosine and ascending-principal-angle spectrum of rank-padded subspaces and additive sum formula for functions vanishing at 0. (4 declarations; Ye & Lim 2016)

**Sources**: [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Ye & Lim 2016](https://doi.org/10.1137/15m1054201), *Schubert Varieties and Distances between Subspaces of Different Dimensions*


### Exact-Rank Strata of Real Finite Grassmannians: Submanifold Structure and Dimensions

`PaperLib.Topology.Grassmannian.RankStrata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/RankStrata.lean) · 12 public theorems · 7 definitions · 554 lines

Building on `PaperLib.Topology.Grassmannian.RankStrataCore`, this module equips every exact-rank stratum `rankStratum (k := k) W j` inside `TauCeti.finiteGrassmannian.WithGap ℝ k d` with its canonical smooth (`C^∞`) Euclidean manifold structure modeled on `EuclideanSpace ℝ (Fin (k * (d - k) - (Module.finrank ℝ W - j) * (k - j)))`, proves that the canonical inclusion `Subtype.val : rankStratum (k := k) W j → WithGap ℝ k d` is a topological embedding and smooth immersion, and establishes the exact Hausdorff and packing dimensions `k * (d - k) - (Module.finrank ℝ W - j) * (k - j)` (with the hyperplane-containment corollary `k * (d - 1 - k)` for orthogonal complements of lines).

**Main declarations**

- `TauCeti.finiteGrassmannian.rankStratumChart`, `mem_rankStratumChart_source`, `instChartedSpaceRankStratum`, `instIsManifoldRankStratum`: smooth charted-space and `C^∞` manifold structure on `rankStratum W j`.
- `TauCeti.finiteGrassmannian.isEmbedding_subtypeVal_rankStratum`, `contMDiff_withGapIsometryEquivOfLe_subtypeVal_rankStratum`, `injective_mfderiv_withGapIsometryEquivOfLe_subtypeVal_rankStratum`, `contMDiff_subtypeVal_rankStratum`: topological embedding and `C^∞` immersion of the canonical inclusion.
- `TauCeti.finiteGrassmannian.dimH_and_packingDim_rankStratum`, `dimH_rankStratum`, `packingDim_rankStratum`, `dimH_rankStratum_of_not_feasible`, `packingDim_rankStratum_of_not_feasible`, `dimH_subspace_le_orthogonal_line`, `packingDim_subspace_le_orthogonal_line`: exact Hausdorff and packing dimensions of rank strata and orthogonal-line Grassmannian loci.

**Literature-linked results**

- *theorem, exact match* — Adapted smooth manifold charts and C^∞ submanifold structure on exact-rank Grassmannian strata. (3 declarations; Lee 2012; Griffiths & Harris 1994)
- *theorem, exact match* — Smooth embedding of exact-rank strata into Gr(k, d) and exact Hausdorff and packing dimensions. (6 declarations; Mattila 1995; Lee 2012)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Exact-Rank Strata of Real Finite Grassmannians: Kernel Duality and Adapted Charts

`PaperLib.Topology.Grassmannian.RankStrataCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/RankStrataCore.lean) · 12 public theorems · 9 definitions · 1,115 lines

For a fixed linear subspace `W ≤ EuclideanSpace ℝ (Fin d)` of dimension `q := Module.finrank ℝ W`, we stratify the real finite Grassmannian `TauCeti.finiteGrassmannian.WithGap ℝ k d` (equipped with the Kato projection-gap metric) into the exact-rank strata `rankStratum W j` consisting of `k`-planes `V` whose restricted orthogonal projection `P_V|_W` has rank `j`.

**Public declarations** (extracted from source; the module docstring lists none)

`rankStratum`, `rankStratum_def`, `mem_rankStratum_iff`, `finrank_range_starProjection_domRestrict_add_finrank_inf_orthogonal_right`, `mem_rankStratum_iff_finrank_inf_orthogonal`, `mem_rankStratum_iff_finrank_orthogonal_inf`, `rankStratum_zero_eq`, `rankStratum_eq_empty_of_lt`, `nonempty_rankStratum_iff`, `withGapMapLinearIsometryEquiv`, `withGapMapLinearIsometryEquiv_apply`, `withGapMapLinearIsometryEquiv_symm_apply`, `contMDiff_withGapMapLinearIsometryEquiv`, `exists_adapted_chart_rankStratum`

**Literature-linked results**

- *theorem, exact match* — Exact-rank projection stratum of a fixed subspace W and orthogonal-group action on WithGap. (2 declarations; Griffiths & Harris 1994; Lee 2012)
- *theorem, exact match* — Rank-nullity duality rank(P_V|_W) + dim(W ∩ V^⊥) = dim W, exact feasibility bounds on j, and adapted submanifold chart construction. (4 declarations; Griffiths & Harris 1994; Lee 2012)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Conjugation Involutions, Complexification, and Real Fixed-Point Loci of Grassmannians

`PaperLib.Topology.Grassmannian.RealLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/RealLocus.lean) · 71 public theorems · 17 definitions · 948 lines

Coordinatewise field involutions on finite and infinite Grassmannians, scalar extension from real to complex Grassmannians, compatibility with coordinate graphs, ambient inclusions, stage embeddings, orthogonal complements, and the Kato projection-gap metric, and homeomorphisms identifying the real Grassmannians with the complex-conjugation fixed-point loci together with their sharp nontriviality dichotomies.

**Main declarations**

- `TauCeti.finiteFullRankFrame.starFrame`: coordinatewise `star` involution on ordered full-rank frames over any `[Field 𝕜] [StarRing 𝕜]`.
- `TauCeti.finiteGrassmannian.conjMap`, `TauCeti.finiteGrassmannian.conjHomeomorph`: coordinatewise conjugation involution and involutive homeomorphism on `TauCeti.finiteGrassmannian 𝕜 r N`, with `conjMap_graph`, `orthogonal_conjMap`, and `gapDist_conjMap`.
- `TauCeti.infiniteGrassmannian.conjMap`, `TauCeti.infiniteGrassmannian.conjHomeomorph`: coordinatewise conjugation involution and involutive homeomorphism on `TauCeti.infiniteGrassmannian 𝕜 k`, intertwining `TauCeti.finiteGrassmannian.toInfinite`.
- `TauCeti.finiteFullRankFrame.toComplex`, `TauCeti.finiteGrassmannian.toComplex`: scalar extension from real to complex frames and finite Grassmannians, proved to be a gap-isometric closed topological embedding compatible with `graph`, `ambientInclusion`, `ambientStabilization`, and `orthogonal`.
- `TauCeti.finiteGrassmannian.range_toComplex_eq_fixedPoints_conjHomeomorph`, `TauCeti.finiteGrassmannian.realHomeomorphFixedPointsConj`, `TauCeti.finiteGrassmannian.fixedPoints_conjHomeomorph_complex_eq_univ_iff`: identification of `TauCeti.finiteGrassmannian ℝ r N` with `Function.fixedPoints (conjHomeomorph ℂ r N)` and sharp triviality dichotomy `N < r ∨ r = 0 ∨ r = N`.
- `TauCeti.infiniteGrassmannian.toComplex`, `TauCeti.infiniteGrassmannian.isClosedEmbedding_toComplex`, `TauCeti.infiniteGrassmannian.range_toComplex_eq_fixedPoints_conjHomeomorph`, `TauCeti.infiniteGrassmannian.realHomeomorphFixedPointsConj`, `TauCeti.infiniteGrassmannian.fixedPoints_conjHomeomorph_complex_eq_univ_iff`: closed real-locus embedding, fixed-point homeomorphism, and `k = 0` dichotomy on infinite Grassmannians.

**Literature-linked results**

- *theorem, exact match* — Conjugation involutions, complexification embeddings, and homeomorphisms identifying real Grassmannians with conjugation fixed points. (8 declarations; Milnor & Stasheff 1974; Husemöller 1994)
- *theorem, exact match* — Involutivity and gap-metric isometry of conjugation, closedness of complexification, and exact identification of its image with the fixed-point locus. (5 declarations; Milnor & Stasheff 1974; Husemöller 1994)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Oriented Ambient Stabilization, Coordinate Rank Loci, and Schubert Codimension Bounds

`PaperLib.Topology.Grassmannian.SchubertRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/SchubertRank.lean) · 69 public theorems · 21 definitions · 1,452 lines

Flags: 1 formalization caveat

Reusable Layer 3 infrastructure on finite real, complex, and oriented Grassmannians (`TauCeti.finiteGrassmannian 𝕜 r N` and `TauCeti.finiteOrientedGrassmannian r N`), covering:

1. **Oriented ambient stabilization (`G̃_{r,N} ↪ G̃_{r,M}`)**: `ambientInclusion` and `ambientStabilization` in `TauCeti.finiteOrientedGrassmannian`, lifting unoriented ambient inclusions as closed embeddings equivariant under orientation reversal and frame spans, with range consisting of oriented planes orthogonal to coordinates `≥ N`.
2. **Coordinate subspaces, restricted projections, Plücker basis support, and rank loci**: `coordSubspace`, `projCoordSpan`, fundamental dimension duality `finrank (projCoordSpan V I) + finrank (V.toEuclidean ⊓ coordSubspace 𝕜 N Iᶜ) = r`, closed rank loci `rankLocus`, `conjMap` and `toComplex` compatibility, `IsUnstablePair`, `unstableLocus`, `orientedRankLocus`, `orientedUnstableLocus`, and `pluckerSupport`.
3. **Schubert codimension formula and top-dimensional strata**: `rankLocusCodim`, exact characterizations of `zeroCoordLocus` (`Z_i`), `essentialCoordLocus` (`N_i`), and `coordPlaneInterLocus` (`D_{i,j}`), `rankLocusCodim_ge_of_isUnstablePair`, the complete equality classifications `rankLocusCodim_eq_iff*`, and intersection codimension/disjointness.
4. **Normal disk coordinates and `D_{i,j}^±` components**: `normalizedOrthCoordProj`, `coordPlaneInterLocusPos` (`D_{i,j}^+`), `coordPlaneInterLocusNeg` (`D_{i,j}^-`), splitting and disjointness, and `normalPlane` at `F ∈ N_i` with exact `t < 0` / `0 < t` sign criteria.

**Main declarations**

- `TauCeti.finiteOrientedGrassmannian.ambientInclusion`
- `TauCeti.finiteOrientedGrassmannian.ambientStabilization`
- `TauCeti.finiteGrassmannian.coordSubspace`
- `TauCeti.finiteGrassmannian.projCoordSpan`
- `TauCeti.finiteGrassmannian.finrank_projCoordSpan_add_finrank_inf_compl`
- `TauCeti.finiteGrassmannian.rankLocus`
- `TauCeti.finiteGrassmannian.IsUnstablePair`
- `TauCeti.finiteGrassmannian.unstableLocus`
- `TauCeti.finiteGrassmannian.pluckerSupport`
- `TauCeti.finiteGrassmannian.rankLocusCodim`
- `TauCeti.finiteGrassmannian.zeroCoordLocus`
- `TauCeti.finiteGrassmannian.essentialCoordLocus`
- `TauCeti.finiteGrassmannian.coordPlaneInterLocus`
- `TauCeti.finiteGrassmannian.rankLocusCodim_ge_of_isUnstablePair`
- `TauCeti.finiteGrassmannian.rankLocusCodim_eq_iff`
- `TauCeti.finiteGrassmannian.coordPlaneInterLocusPos`
- `TauCeti.finiteGrassmannian.coordPlaneInterLocusNeg`
- `TauCeti.finiteGrassmannian.normalPlane`

**Literature-linked results**

- *theorem, exact match* — Oriented ambient stabilization, coordinate-projection rank loci, unstable locus, Plücker support, Schubert codimension, and normalized orthogonal coordinate projection. (9 declarations; Griffiths & Harris 1994; Mumford, Fogarty & Kirwan 1994)
- *theorem, exact match* — Closedness of oriented ambient inclusions, rank loci, and unstable loci, plus codimension ≥ 2 for pairwise intersections. (4 declarations; Griffiths & Harris 1994; Mumford, Fogarty & Kirwan 1994)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*


### Sphere Clutching Map, Orthogonal Bundle Identification, and Clutching Euler Number

`PaperLib.Topology.Grassmannian.SphereClutching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/SphereClutching.lean) · 31 public theorems · 16 definitions · 1,079 lines

1. **Sphere clutching map (`σ : S^k → G̃_{d, d+k}`)**:

- Reuses `TauCeti.finiteOrientedGrassmannian.ambientStabilization` and `ambientInclusion` (`PaperLib.Topology.Grassmannian.SchubertRank`), packages `ambientStabilizationMap` and `ambientInclusionMap`, and constructs `sphereClutchingMap d k : C(S^k, G̃_{d, d+k})`.
- Trivializes `σ^* τ_{d, d+k}` via `sphereClutchingSection` and `sphereClutchingTautologicalTriv`, constructs `sphereClutchingStabilizedNullhomotopy` in `G̃_{d, d+k+1}` (yielding nullhomotopies in `G̃_{d, m}` for `m ≥ d + k + 1` and in `TauCeti.infiniteGrassmannian ℝ d`), and records `sphereClutchingMap 1` injectivity witnesses.
- Identifies `σ^* τ_{d, d+k}^⊥` with `TS^k` (`mem_orthogonal_sphereClutching_iff`, `sphereClutchingOrthogonalFiberEquiv`, `sphereClutchingOrthogonalHomeomorph`, `sphereClutchingOrthogonalTangentEquiv`).
2. **Euler number of `σ^* τ_{d, d+m+1}^⊥`**:
- Combines `sphereClutchingOrthogonalTangentEquiv`, cross-model-fiber Euler class invariance, and `evalFundamentalClass_eulerClass_sphere_tangent` (`PaperLib.Topology.VectorBundle.SphereEuler`) to deduce `|⟨e(σ^* τ_{d, d+m+1}^⊥), [S^{m+1}]⟩| = 2` for even `m + 1` (`abs_evalFundamentalClass_eulerClass_sphereClutchingOrthogonal`).

**Main declarations**

- `PaperLib.Topology.Grassmannian.ambientStabilizationMap`
- `PaperLib.Topology.Grassmannian.ambientInclusionMap`
- `PaperLib.Topology.Grassmannian.sphereClutchingMap`
- `PaperLib.Topology.Grassmannian.sphereClutchingTautologicalTriv`
- `PaperLib.Topology.Grassmannian.sphereClutchingStabilizedNullhomotopy`
- `PaperLib.Topology.Grassmannian.sphereClutchingOrthogonalHomeomorph`
- `PaperLib.Topology.Grassmannian.sphereClutchingOrthogonalTangentEquiv`
- `PaperLib.Topology.Grassmannian.abs_evalFundamentalClass_eulerClass_sphereClutchingOrthogonal`

**Literature-linked results**

- *theorem, exact match* — Sphere clutching classifying map σ : S^k → Gr̃_{d, d+k}, tautological trivialization, stabilized nullhomotopy, and bundle equivalence σ* τ^⊥ ≃ TS^k. (4 declarations; Milnor & Stasheff 1974; Husemöller 1994)
- *theorem, exact match* — Stable nullhomotopy of the clutching map under ambient stabilization and Euler-class fundamental-class evaluation for the orthogonal pullback bundle. (3 declarations; Milnor & Stasheff 1974; Husemöller 1994)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Euclidean Ball Packing, Stiefel Local Charts, and Gilbert--Varshamov Codes

`PaperLib.Topology.Grassmannian.StiefelPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/StiefelPacking.lean) · 18 public theorems · 3 definitions · 1,113 lines

Flags: 1 formalization caveat

This module establishes finite packing lower bounds and local orthogonal-frame chart estimates used in minimax lower bounds on Stiefel and Grassmannian manifolds:

1. **Euclidean Closed-Ball Packing (`Metric.exists_finset_closedBall_packing_card_ge`)**: in any `D`-dimensional real inner-product space `E`, a closed ball of radius `R > 0` contains a `(c * R)`-separated finite subset (`0 < c ≤ 1`) of cardinality at least `(1 / c) ^ D`.
2. **Stiefel Local Chart (`Matrix.stiefelChart`)**: for `M : Matrix (Fin m) (Fin r) ℝ` with `Matrix.spectralNorm M < 1`, stacking `stiefelSqrt M = CFC.sqrt (1 - Mᵀ * M)` above `M` yields an orthonormal-column frame `stiefelChart M : Matrix (Fin (r + m)) (Fin r) ℝ` whose anchor projector distance satisfies `‖P_M - P_0‖_F ^ 2 = 2 * ‖M‖_F ^ 2`, whose pairwise projector spectral gap satisfies `((3 / 8) / √r) * ‖M₁ - M₂‖_F ≤ spectralNorm (P_{M₁} - P_{M₂})` on `‖M_i‖_F ≤ ε ≤ 1 / 4`, and which yields an explicit `2 ^ (m * r)`-point Stiefel packing, together with its `TauCeti.finiteGrassmannian.chordalDist` bridge.
3. **Gilbert--Varshamov Binary Hamming Packing (`Finset.exists_finset_hamming_packing`)**: for every `r ≥ 8`, `{0, 1}^r` admits a binary code of size at least `2 ^ (r / 8)` with pairwise Hamming distance at least `r / 8`.

**Main declarations**

- `Metric.exists_finset_closedBall_packing_card_ge`: Euclidean closed-ball packing lower bound.
- `Matrix.stiefelSqrt`, `Matrix.stiefelChart`, `Matrix.stiefelChart_castAdd`, `Matrix.stiefelChart_natAdd`, `Matrix.transpose_mul_stiefelChart_eq_one`, `Matrix.isOrthonormalCols_stiefelChart`, `Matrix.frobenius_norm_sq_stiefelChart_sub_anchor`, `Matrix.spectralNorm_stiefelChart_sub_ge`, `Matrix.exists_finset_stiefel_packing`: Stiefel local chart, anchor Frobenius identity, spectral separation, and packing existence.
- `TauCeti.finiteGrassmannian.stiefelChartSubspace`, `TauCeti.finiteGrassmannian.chordalDist_stiefelChartSubspace_anchor`: Grassmannian bridge.
- `Finset.exists_finset_hamming_packing`: Gilbert--Varshamov binary Hamming packing bound.
- `Matrix.stiefelChart_one_one_witness`, `Finset.hamming_packing_eight_witness`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Square-root completion √(I - MᵀM), local Stiefel chart into orthonormal frames, and induced Grassmannian subspace. (3 declarations; Vershynin 2018; Szarek 1983)
- *theorem, exact match* — Euclidean ball packing lower bound, orthonormality and distortion of the local Stiefel chart, and finite Stiefel packing bound. (5 declarations; Vershynin 2018; Szarek 1983; Pajor 1998)
- *theorem, exact match* — Gilbert-Varshamov packing lower bound in the binary Hamming cube. (1 declaration; MacWilliams & Sloane 1977; Vershynin 2018)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Szarek 1983](https://doi.org/10.1007/bf02393205), *The finite dimensional basis problem with an appendix on nets of Grassmann manifolds*; [Pajor 1998](https://doi.org/10.1017/9781009701761.019), *Metric Entropy of the Grassmann Manifold*


### Grassmannian Subspace Bundles, Support Closure, and Countable-Ordinal Stabilization

`PaperLib.Topology.Grassmannian.SubspaceBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/SubspaceBundle.lean) · 25 public theorems · 21 definitions · 973 lines

For a topological vector bundle `E : B → Type*` over a topological space `B` with scalars `𝕜` (`[RCLike 𝕜]`) and finite-dimensional model fibre `F`, the `q`-Grassmannian bundle `Grassmannian.SubspaceBundle 𝕜 q F E` has points `(x, V)` where `x : B` and `V ≤ E x` is a `q`-dimensional `𝕜`-linear subspace. Local linear trivializations `e : Trivialization F (π F E)` identify the preimage of `e.baseSet` with `e.baseSet × TauCeti.finiteGrassmannian 𝕜 q N` (`N = Module.finrank 𝕜 F`), equipping `SubspaceBundle 𝕜 q F E` with a canonical locally trivial fiber-bundle topology.

**Main declarations**

- `Grassmannian.SubspaceBundle`, `Grassmannian.SubspaceBundle.proj`, `Grassmannian.SubspaceBundle.subspace`, `Grassmannian.SubspaceBundle.support`: the `q`-Grassmannian bundle of a topological vector bundle, its projections, and base support.
- `Grassmannian.SubspaceBundle.instTopologicalSpace`, `Grassmannian.SubspaceBundle.chart`, `Grassmannian.SubspaceBundle.continuous_proj`, `Grassmannian.SubspaceBundle.isOpenMap_proj`, `Grassmannian.SubspaceBundle.isClosedMap_proj`, `Grassmannian.SubspaceBundle.isClosed_support`, `Grassmannian.SubspaceBundle.instSecondCountableTopology`: canonical fiber-bundle topology, local charts, closedness of the projection, support closure, and second-countability.
- `Grassmannian.inducedGrassmannian`, `Grassmannian.exists_mem_inducedGrassmannian_proj_eq_iff`, `Grassmannian.isClosed_inducedGrassmannian`, `Grassmannian.notMem_support_inducedGrassmannian_iff`, `Grassmannian.isOpen_setOf_finrank_lt`: induced `q`-Grassmannian of a fibrewise subspace family, fibre nonemptiness, closedness preservation, and open support complement.
- `Grassmannian.exists_countable_ordinal_stabilize_lt`, `Grassmannian.exists_countable_ordinal_stabilize`, `Grassmannian.exists_countable_ordinal_stabilize_subspaceBundle`: countable-ordinal stabilization of closed antitone chains and `OrdinalApprox.gfpApprox` iterations on second-countable spaces.
- `Grassmannian.instNontrivialTrivialRankTwoReal`: nontriviality witness on the trivial rank-`2` real vector bundle for `q = 1`.

**Literature-linked results**

- *theorem, exact match* — Associated q-Grassmannian fiber bundle of a topological vector bundle and induced Grassmannian locus. (4 declarations; Husemöller 1994; Milnor & Stasheff 1974)
- *theorem, exact match* — Openness and closedness (properness) of the Grassmannian bundle projection, closedness of support and induced loci, and Cantor-Baire countable-ordinal stabilization. (6 declarations; Husemöller 1994; Kechris 1995)

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Complex Torus Action, Kempf--Ness Theorem, and Hilbert--Mumford GIT Criterion

`PaperLib.Topology.Grassmannian.TorusGIT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/TorusGIT.lean) · 17 public theorems · 6 definitions · 775 lines

This module develops the diagonal torus action on finite Grassmannians `TauCeti.finiteGrassmannian` and proves **unconditionally under standard Lean axioms** both directions of the Kempf--Ness / Hilbert--Mumford polytope theorem for the complex torus `(ℂˣ)^n` acting on `TauCeti.finiteGrassmannian ℂ d n`:

1. **Diagonal torus action and GIT semistability**: `diagScaleEquiv`, `diagTorusAction`, invariance of the Plücker basis support `pluckerSupport_diagTorusAction`, and the GIT `c`-semistability predicate `IsGITSemistable` (orbit closure meets `equalNormLocus ℂ d n`).
2. **Unconditional Kempf--Ness / Hilbert--Mumford equivalence**:
- Forward direction (`isHilbertMumfordSemistable_of_isGITSemistable`): closedness of rank loci and Schur--Horn exclusion.
- Reverse direction (`isGITSemistable_of_isHilbertMumfordSemistable`): proved via the Kempf--Ness log-Gram potential `Ψ(x) = (1/2) log det(A(x) A(x)ᴴ) - ⟪x, equalNormTarget d n⟫`, Hermitian Cauchy--Binet (`TauCeti.det_mul_conjTranspose_eq_sum_plucker_mul_star`) for a global lower bound from `equalNormTarget d n ∈ pluckerPolytope V`, Sylvester's rank-one determinant identity (`Matrix.det_one_add_replicateCol_mul_replicateRow`) and Parseval's identity for the coordinate derivative `∂_i Ψ(x) = momentMap (g(x) · V) i - d / n`, quadratic-penalty minimization on closed balls, and compactness of `finiteGrassmannian ℂ d n`.
- Full equivalences `isGITSemistable_iff_isHilbertMumfordSemistable` and `isGITSemistable_iff_notMem_unstableLocus`.
3. **Witnesses (under standard Lean axioms)**: `equalNormLocus_subset_isGITSemistable` together with positive and negative witnesses on the `[Nontrivial]` carrier `finiteGrassmannian ℂ 1 2` (`toComplex diagLine` vs `toComplex axisLine`).

**Main declarations**

- `TauCeti.finiteGrassmannian.diagScaleEquiv`
- `TauCeti.finiteGrassmannian.diagTorusAction`
- `TauCeti.finiteGrassmannian.pluckerSupport_diagTorusAction`
- `TauCeti.finiteGrassmannian.IsGITSemistable`
- `TauCeti.finiteGrassmannian.isHilbertMumfordSemistable_of_isGITSemistable`
- `TauCeti.finiteGrassmannian.isGITSemistable_of_isHilbertMumfordSemistable`
- `TauCeti.finiteGrassmannian.isGITSemistable_iff_isHilbertMumfordSemistable`
- `TauCeti.finiteGrassmannian.isGITSemistable_iff_notMem_unstableLocus`
- `TauCeti.finiteGrassmannian.equalNormLocus_subset_isGITSemistable`

**Literature-linked results**

- *theorem, exact match* — Diagonal torus scaling action on finite Grassmannians and GIT semistability predicate. (3 declarations; Mumford, Fogarty & Kirwan 1994; Kempf & Ness 1979; Kirwan 1984)
- *theorem, exact match* — Both directions of the Kempf-Ness / Hilbert-Mumford theorem equating torus GIT semistability with moment-polytope semistability and complement of the unstable Schubert locus. (5 declarations; Kempf & Ness 1979; Mumford, Fogarty & Kirwan 1994; Kirwan 1984)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Kirwan 1984](https://doi.org/10.1515/9780691214566), *Cohomology of Quotients in Symplectic and Algebraic Geometry*; [Kempf & Ness 1979](https://doi.org/10.1007/bfb0066647), *The length of vectors in representation spaces*


### Unitary Spectral Theorem, Hoffman–Wielandt Inequality, and Arc-Distance Metric

`PaperLib.Topology.Grassmannian.UnitaryArcMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Grassmannian/UnitaryArcMetric.lean) · 5 public theorems · 1 definitions · 516 lines

Over a finite-dimensional complex inner product space, this module establishes the spectral decomposition of unitary operators (`LinearIsometryEquiv` over `ℂ`), basis invariance of the Hilbert–Schmidt (Frobenius) norm, the unitary Hoffman–Wielandt eigenvalue matching inequality via Birkhoff's doubly stochastic polytope theorem, a circle chord-to-arc eigenangle perturbation bound, and the unitary eigenangle $\ell^2$ (arc-distance) triangle inequality.

**Main declarations**

- `LinearIsometryEquiv.exists_orthonormalBasis_eigenvector_unitary`: every unitary operator `U : E ≃ₗᵢ[ℂ] E` on a finite-dimensional complex inner product space admits an orthonormal eigenbasis with unit-modulus eigenvalues.
- `LinearIsometryEquiv.sum_norm_apply_sq_eq`: basis-invariance of the squared Hilbert–Schmidt norm `∑ j, ‖T (b₁ j)‖ ^ 2 = ∑ k, ‖T (b₂ k)‖ ^ 2`.
- `LinearIsometryEquiv.exists_perm_sum_sq_sub_eigenvalue_le`: unitary Hoffman–Wielandt inequality via Birkhoff's theorem.
- `LinearIsometryEquiv.sqrt_sum_sq_arg_sub_le_of_frobenius_le`: eigenangle $\ell^2$ perturbation bound under Frobenius perturbation `ε < 2`.
- `LinearIsometryEquiv.sqrt_sum_sq_arg_trans_le`: unitary arc-distance triangle inequality `√(∑ j, arg (lam₁₂ j) ^ 2) ≤ √(∑ j, arg (lam₁ j) ^ 2) + √(∑ j, arg (lam₂ j) ^ 2)`.

**Literature-linked results**

- *theorem, exact match* — Unitary spectral theorem, Hilbert-Schmidt invariance, Hoffman-Wielandt eigenvalue pairing inequality via Birkhoff's theorem, and chord-to-arc eigenangle metric inequality. (5 declarations; Hoffman & Wielandt 1953; Horn & Johnson 2012)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hoffman & Wielandt 1953](https://doi.org/10.1215/s0012-7094-53-02004-3), *The variation of the spectrum of a normal matrix*


