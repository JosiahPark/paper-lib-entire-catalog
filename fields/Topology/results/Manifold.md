# Manifold

Area `PaperLib.Topology.Manifold` of DeepMind's PaperLib: 30 modules, 859 public theorems, 197 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BorelRigidity` | 11 | Sharpness Witnesses for Topological Manifold Structure Sets and Asphericity |
| `CechGodementHypercoverInterop/CechGodementSheafCohomologyHypercoverBridge` | 38 | Čech–Godement–Derived Cohomology, Subcanonical Hypercover Descent, and Covering Monodromy |
| `CollarBicollarChart/BoundaryCollarDouble` | 57 | Boundary Invariance, Collars, Doubles, and Regular Precompact Exhaustions |
| `Contractible` | 26 | Contractible Manifolds and Stabilization by the Real Line |
| `ContractibleStabilization` | 7 | Smooth Euclidean Stabilization of Contractible Manifolds |
| `CurtisDobrowolskiMogilski/CapSetUniqueness` | 5 | Uniqueness of Compact-Absorbing Sets in $\ell_2$ |
| `CurtisDobrowolskiMogilski/ConvexCapSet` | 1 | Compact-Absorbing Property for Sigma-Compact Convex Subsets |
| `CurtisDobrowolskiMogilski/ConvexDiscreteCells` | 17 | Discrete Cells for Non-Locally-Compact Closed Convex Subsets of Fréchet Spaces |
| `Ellipticization` | 33 | Thurston–Perelman Geometrization and Perelman's Ellipticization Theorem |
| `FourManifoldBounds` | 103 | Signature Congruences, Indefinite Bounds, and Wall-Chamber Geometry for 4-Manifolds |
| `GeometrizationDecomposition` | 13 | Thurston–Perelman Geometrization Decomposition for Closed Orientable 3-Manifolds |
| `HCobordism/Basic` | 48 | Topological $h$-cobordisms |
| `HCobordism/ProductHomeomorph` | 10 | Topological $h$-cobordisms from product homeomorphisms |
| `HalfSpaceBicollarOrientInterop/CollarOrientationBridge` | 55 | Half-Space Boundary Collars, Sphere Bicollars, and Orientation Transport |
| `HighDimPoincare` | 24 | High-Dimensional Topological Poincaré Theorem and Unified Poincaré Classification (`n ≥ 3`) |
| `HomologyManifold/Basic` | 84 | Homology Manifolds, Homotopy Negligibility, and Uniform Local Contractibility |
| `HomologyManifold/LocalCohomology` | 4 | Local Cohomological Criterion for Integral Homology Manifolds |
| `KoshinoUniformContinuous` | 7 | Koshino's Theorem on Uniformly Continuous Representatives in $L^p$ |
| `LocalOrientPoincareInterop/ChartLocalOrientationPoincareCapBridge` | 74 | Chart Local Orientations, Singular Cap-Cup-Intersection Algebra, and Poincaré Symmetry |
| `OneManifold/ArcGluing` | 1 | Two-Arc Overlap Dichotomy for Open Embeddings of the Real Line |
| `OneManifold/Basic` | 25 | Local Topology, Boundary Discreteness, and Interior Connectedness of One-Manifolds |
| `OneManifold/Classification` | 12 | Topological Classification of Connected One-Manifolds with Boundary |
| `OneManifold/NoncompactLine` | 10 | Classification of Noncompact Connected Boundaryless One-Manifolds |
| `PerelmanGeometrization` | 31 | Perelman's Geometrization Theorem and Three-Dimensional Poincaré Theorems |
| `Stabilization/CobordismRigidity` | 8 | Closed Orientable 3-Manifold Topological $h$-Cobordism Rigidity (Turaev--Perelman) |
| `Stabilization/ThreeManifolds` | 17 | Topological $h$-Cobordism Rigidity, Schoenflies, and Geometric 3-Manifold Rigidity |
| `ThreeManifoldDecompositions` | 40 | Prime and Torus Decompositions of Three-Manifolds (Kneser and JSJ) |
| `TopologicalStructureSet` | 33 | Topological Manifold Structure Sets and the Borel Conjecture Predicate |
| `TorunczykCharacterization` | 45 | Toruńczyk's Characterizations of $Q$ and $\ell_2$ and the Dobrowolski–Toruńczyk Theorem |
| `UniformContinuousLp` | 20 | Spaces of Uniformly Continuous Representatives in $L^p$ and Completeness Obstructions |

### Sharpness Witnesses for Topological Manifold Structure Sets and Asphericity

`PaperLib.Topology.Manifold.BorelRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/BorelRigidity.lean) · 11 public theorems · 3 definitions · 257 lines

This module establishes three families of theorems under standard Lean axioms demonstrating the sharpness of the topological structure-set equivalence relation (`PaperLib.TopologicalSpace.ManifoldStructure.Rel`) and of the asphericity and compactness hypotheses in topological Borel rigidity:

1. **Homeomorphism-twist sharpness on `Circle`**: complex inversion `PaperLib.TopologicalSpace.circleConjHomeomorph` ($z \mapsto z^{-1}$) is not homotopic to `ContinuousMap.id Circle` (`PaperLib.TopologicalSpace.not_homotopic_circleConjHomeomorph_id`, proved via loop degree $-1 \ne 1$), yet `(Circle, id)` and `(Circle, z ↦ z⁻¹)` represent the same class in `PaperLib.TopologicalSpace.TopologicalStructureSet 1 Circle` (`PaperLib.TopologicalSpace.rel_circle_refl_circleConjHomeomorph`).
2. **Non-asphericity sharpness on spheres $S^n$ ($n \ge 2$, in particular $n \ge 5$)**: `Metric.sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1` is a closed topological $n$-manifold whose fundamental group is trivial and hence belongs to `PaperLib.ClassifyingSpace.InFarrellJonesClass` under standard Lean axioms (`PaperLib.TopologicalSpace.inFarrellJonesClass_fundamentalGroup_sphere`), yet fails `TauCeti.IsAspherical` because $\pi_n(S^n) \cong \mathbb{Z} \ne 0$ (`PaperLib.TopologicalSpace.not_isAspherical_sphere`, `PaperLib.TopologicalSpace.non_asphericity_sharpness_sphere`).
3. **Non-compactness sharpness on cylinders $M \times \mathbb{R}$**: for every nonempty compact space $M$, $M \times \mathbb{R}$ is homotopy equivalent to $M$ yet admits no homeomorphism to $M$ (`PaperLib.TopologicalSpace.non_compactness_sharpness_prod_euclideanSpace_one`).

**Main declarations**

- `PaperLib.TopologicalSpace.circleConjHomeomorph`, `PaperLib.TopologicalSpace.circleConjHomeomorph_apply`, `PaperLib.TopologicalSpace.circleConjHomeomorph_symm`, `PaperLib.TopologicalSpace.circleConjManifoldStructure`, `PaperLib.TopologicalSpace.not_homotopic_circleConjHomeomorph_id`, `PaperLib.TopologicalSpace.rel_circle_refl_circleConjHomeomorph`, `PaperLib.TopologicalSpace.mk_circleConjManifoldStructure_eq_basepoint`.
- `PaperLib.TopologicalSpace.inFarrellJonesClass_fundamentalGroup_sphere`, `PaperLib.TopologicalSpace.not_isAspherical_sphere`, `PaperLib.TopologicalSpace.non_asphericity_sharpness_sphere`.
- `PaperLib.TopologicalSpace.prodEuclideanOneHomotopyEquiv`, `PaperLib.TopologicalSpace.nonempty_homotopyEquiv_prod_euclideanSpace_one`, `PaperLib.TopologicalSpace.isEmpty_homeomorph_prod_euclideanSpace_one`, `PaperLib.TopologicalSpace.non_compactness_sharpness_prod_euclideanSpace_one`.

**Literature-linked results**

- *theorem, close match* — Unconditional sharpness witnesses for the circle homeomorphism twist, sphere non-asphericity, and cylinder non-compactness. (11 declarations; Bartels & Lück 2012; Ranicki 1992)

**Sources**: [Bartels & Lück 2012](https://doi.org/10.4007/annals.2012.175.2.5), *The Borel Conjecture for hyperbolic and CAT(0)-groups*; [Ranicki 1992](https://openalex.org/W1990645519), *Algebraic L-Theory and Topological Manifolds*; [Wall 1999](https://doi.org/10.1090/surv/069), *Surgery on Compact Manifolds*; [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*


### Čech–Godement–Derived Cohomology, Subcanonical Hypercover Descent, and Covering Monodromy

`PaperLib.Topology.Manifold.CechGodementHypercoverInterop.CechGodementSheafCohomologyHypercoverBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/CechGodementHypercoverInterop/CechGodementSheafCohomologyHypercoverBridge.lean) · 38 public theorems · 20 definitions · 1,110 lines

This module provides an interoperability bridge connecting four pillars of sheaf cohomology, hypercover descent, and covering space theory across `Mathlib`, `TauCeti`, and `PaperLib`, uniformly universe-polymorphic in `u`:

1. **Closed-embedding pushforward, free-Yoneda pullback, and Čech–derived naturality**: API lemmas for `TauCeti.Topology.pullbackFreeYonedaIso` and `TauCeti.Topology.cohomologyPushforwardNatIso`; naturality and Godement factorization of `TauCeti.Topology.cechCohomologyIsoRightDerivedΓ` along sheaf pushforward (`cechIsoRightDerived_pushforward_natural`); and the full closed-embedding comparison isomorphisms on both derived global sections (`closedEmbeddingDerivedPushforwardNatIso`) and cover-colimit Čech cohomology (`closedEmbeddingCechPushforwardNatIso`), mediated by `TauCeti.Topology.moduleCohomologyForgetComparison` and `CategoryTheory.Sheaf.cohomologyPresheafEvaluationIsoFunctorH`.
2. **Degree-`0` Čech–Godement–derived–global-sections compatibility**: explicit identification of the composite from global sections through `cechCohomologyZeroIso` and `cechCohomologyIsoGodement 0` with the Godement augmentation cycle lift (`cechIsoGodement_degreeZero_sections_compat`), its naturality in `F`, and degree-`0` natural isomorphisms uniting `Γ(F)`, `H⁰_Č(X, F)`, `H⁰(Γ(G•(F)))`, and `R⁰Γ(F)`.
3. **Subcanonical `0`-hypercover descent and degree-`0` Čech cohomology**: subcanonicity of `Opens.grothendieckTopology X` (`opensGrothendieckTopology_subcanonical` and a `scoped instance` within `Topology.MonodromyCechDescentInterop`), canonical `0`-hypercovers attached to open covers (`openCoverZeroHypercover`) and point-neighborhood covers (`pointOpenCoverZeroHypercover`), overlap-compatible descent data (`ZeroHypercoverDescentData`), the canonical equivalence `zeroHypercoverCechH0Equiv` and descent theorem `zeroHypercover_homEquiv_cechH0_descent` between degree-`0` Čech cohomology and descent data, and identification with `CategoryTheory.Precoverage.ZeroHypercover.glueMorphisms` on representable sheaves `yoneda.obj V`.
4. **Trivial `2`-sheeted circle cover monodromy and compact-normal witnesses**: explicit verification on a `u`-lifted unit circle `AddCircle (1 : ℝ)` that the trivial `2`-sheeted cover has trivial monodromy on both fiber points over the basepoint, is neither fiberwise pretransitive nor fiberwise transitive, and admits two distinct continuous global sections (`trivialTwoSheetCover_monodromy_witness`), together with a concrete non-vacuity witness for `0`-hypercovers, subcanonical gluing, and closed-embedding Čech pushforward.

**Public declarations** (extracted from source; the module docstring lists none)

`pullbackFreeYonedaIso_hom_inv_id`, `pullbackFreeYonedaIso_inv_hom_id`, `pullbackFreeYonedaTopIso`, `pullbackFreeYonedaTopIso_hom_def`, `pullbackFreeYonedaTopIso_inv_def`, `extPullbackFreeYonedaTopNatIso`, `extPullbackFreeYonedaInclusion`, `cohomologyPushforwardNatIso_inv_app`, `cohomologyPushforwardIso_hom_inv_id`, `cohomologyPushforwardIso_inv_hom_id`, `cohomologyPushforwardIso_inv_naturality`, `cohomologyPushforwardTopNatIso`, `sheafPushforwardIdIso`, `sheafPushforwardCompIso`, `cohomologyPushforwardNatIsoIdCompat`, `cohomologyPushforwardNatIsoCompCompat`, `cechIsoRightDerived_pushforward_natural`, `cechIsoRightDerived_pushforward_inv_natural`, `cechIsoRightDerived_pushforward_godement_factor`, `closedEmbeddingDerivedPushforwardNatIso`, `closedEmbeddingDerivedPushforwardNatIso_naturality`, `closedEmbeddingCechPushforwardNatIso`, `closedEmbeddingCechPushforwardNatIso_naturality`, `closedEmbeddingCechPushforwardNatIso_comm_cechIsoRightDerived`, `gammaIsoCechZeroNatIso`, `gammaIsoCechZeroNatIso_hom_app`, `cechIsoGodement_degreeZero_sections_compat`, `cechIsoGodement_degreeZero_sections_compat_naturality`, `gammaIsoGodementZeroNatIso`, `gammaIsoRightDerivedZeroNatIso`, `gammaIsoRightDerivedZero_comp_rightDerivedΓIsoGodement`, `opensGrothendieckTopology_subcanonical`, `opensToPrecoverageToGrothendieck_subcanonical`, `openCoverZeroHypercover`, `openCoverZeroHypercover_X`, `openCoverZeroHypercover_f`, `pointOpenCoverZeroHypercover`, `pointOpenCoverZeroHypercover_X`, `pointOpenCoverZeroHypercover_f`, `openCoverZeroHypercoverPullbackIsoInf` …

**Literature-linked results**

- *theorem, close match* — Naturality of Cech-to-derived global-section isomorphisms along pushforwards, closed-embedding acyclicity comparisons, equivalence between degree-0 Cech cohomology and 0-hypercover descent data on Opens(X), and 2-sheeted circle covering monodromy. (40 declarations; Grothendieck 1957; Dugger, Hollander & Isaksen 2004; Bredon 1997; Kashiwara & Schapira 1990)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*; [Dugger, Hollander & Isaksen 2004](https://doi.org/10.1017/s0305004103007175), *Hypercovers and simplicial presheaves*


### Boundary Invariance, Collars, Doubles, and Regular Precompact Exhaustions

`PaperLib.Topology.Manifold.CollarBicollarChart.BoundaryCollarDouble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/CollarBicollarChart/BoundaryCollarDouble.lean) · 57 public theorems · 17 definitions · 1,294 lines

This module develops four core foundational constructions for topological and smooth manifolds with boundary, proved under standard Lean axioms without additional axioms:

1. **Topological and smooth invariance of boundary versus interior**: characterization of interior and boundary points in `EuclideanHalfSpace (n + 1)` and in manifolds with boundary (`isInteriorPoint_iff_chart_pos`, `isBoundaryPoint_iff_chart_zero`, `isOpen_manifoldInterior`, `isClosed_manifoldBoundary`), general-dimension topological invariance of boundary and interior under arbitrary homeomorphisms between open subsets of `EuclideanHalfSpace (n + 1)` via Brouwer's invariance of domain, and an elementary punctured-neighborhood connectedness proof in dimension one.
2. **Brown's topological boundary collar theorem**: every `C^k` manifold with boundary has a locally collared boundary inclusion (`isLocallyCollared_manifoldBoundary`); when the manifold is Hausdorff and its boundary is compact, Brown's theorem yields a global open boundary collar (`exists_boundaryCollar_of_compactBoundary`) sending positive normal coordinates into the manifold interior (`boundaryCollar_image_interior`), witnessed concretely on `EuclideanHalfSpace (n + 1)` (`euclideanHalfSpace_boundaryCollar_witness`).
3. **Canonical boundary double, reflection involution, and collared bicollar**: the boundary double `ManifoldDouble M B` obtained by gluing two copies of `M` along a subset `B`, its sheet inclusions, Hausdorff/compactness/local-compactness inheritance, the canonical reflection involution `doubleSwap` (`manifoldBoundaryDouble_involution`) with exact fixed-point locus `doubleInl B '' B`, the equivariant two-sided open bicollar embedding induced by a boundary collar (`isOpenEmbedding_doubleBicollar`), and the concrete identification of the double of `[0, ∞)` with `ℝ` (`halfLineDoubleHomeomorph`).
4. **Regular precompact exhaustions and σ-compactness**: the structure `RegularPrecompactExhaustion`, its equivalence with `SigmaCompactSpace` for weakly locally compact Hausdorff spaces (`nonempty_regularPrecompactExhaustion_iff`), permanence under forming the boundary double (`exists_regularPrecompactExhaustion_manifoldDouble`), an explicit exhaustion on `EuclideanHalfSpace (n + 1)`, and a non-existence witness for uncountable discrete spaces.

**Public declarations** (extracted from source; the module docstring lists none)

`euclideanHalfSpace_isInteriorPoint_iff`, `euclideanHalfSpace_isBoundaryPoint_iff`, `euclideanHalfSpace_homeomorph_preserves_interior`, `euclideanHalfSpace_homeomorph_preserves_boundary`, `halfLine_homeomorph_boundary_invariance`, `isInteriorPoint_iff_chart_pos`, `isBoundaryPoint_iff_chart_zero`, `isOpen_manifoldInterior`, `isClosed_manifoldBoundary`, `isLocallyCollared_manifoldBoundary`, `exists_boundaryCollar_of_compactBoundary`, `boundaryCollar_image_interior`, `euclideanHalfSpace_boundaryCollar_witness`, `doubleRel`, `doubleRel_iff`, `doubleSetoid`, `ManifoldDouble`, `doubleMk`, `doubleMk_eq_iff`, `isQuotientMap_doubleMk`, `continuous_doubleMk`, `surjective_doubleMk`, `doubleProj`, `doubleProj_doubleMk`, `continuous_doubleProj`, `doubleInl`, `doubleInr`, `doubleProj_doubleInl`, `doubleProj_doubleInr`, `doubleInl_continuous`, `doubleInr_continuous`, `doubleInl_injective`, `doubleInr_injective`, `doubleInl_eq_doubleInr_iff`, `range_doubleInl_union_range_doubleInr`, `isEmbedding_doubleInl`, `isEmbedding_doubleInr`, `isClosedEmbedding_doubleInl`, `isClosedEmbedding_doubleInr`, `t2Space_manifoldDouble` …

**Literature-linked results**

- *theorem, exact match* — Homeomorphism invariance of interior vs boundary points in EuclideanHalfSpace via invariance of domain, Brown's global open collar theorem for Hausdorff manifolds with compact boundary, open bicollar embedding into ManifoldDouble, and equivalence of regular precompact exhaustions with sigma-compactness. (58 declarations; Brown 1962; Lee 2012; Hirsch 1976; Bredon 1993)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; Munkres 2000, *Topology*; [Brown 1962](https://doi.org/10.2307/1970177), *Locally Flat Imbeddings of Topological Manifolds*


### Contractible Manifolds and Stabilization by the Real Line

`PaperLib.Topology.Manifold.Contractible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/Contractible.lean) · 26 public theorems · 5 definitions · 694 lines

This module develops foundations under standard Lean axioms for contractible smooth manifolds and Euclidean product stabilization $M \times \mathbb{R} \cong_{\mathrm{diff}} \mathbb{R}^{n+1}$:

1. **Contractibility transfer and product retractions**: contractibility passes to a factor of a product whenever the complementary factor is nonempty (`PaperLib.Topology.Manifold.contractibleSpace_left_of_prod`, `PaperLib.Topology.Manifold.contractibleSpace_right_of_prod`), and hence any space `M` whose product `M × ℝ` is homeomorphic or homotopy equivalent to a contractible space is itself contractible (`PaperLib.Topology.Manifold.contractibleSpace_of_homeomorph_prod_real`).
2. **Euclidean stabilization (`PaperLib.Topology.Manifold.StabilizesToEuclidean`)**: a smooth `n`-manifold `M` stabilizes to Euclidean space if `M × ℝ` is smoothly diffeomorphic to `ℝⁿ⁺¹`. We establish its defining characterization, Euclidean model instances, diffeomorphism invariance, and the necessity of contractibility (`PaperLib.Topology.Manifold.StabilizesToEuclidean.contractibleSpace`) together with concrete `[Nontrivial]` negative witnesses (`Circle` and all unit spheres `Sⁿ`).
3. **Non-compactness of positive-dimensional contractible manifolds**: no contractible Hausdorff topological `n`-manifold with `0 < n` is compact (`PaperLib.Topology.Manifold.not_compactSpace_of_contractibleSpace_manifold`), proved via the top singular homology isomorphism `Hₙ(M; ℤ) ≅ ℤ` for compact simply connected manifolds.
4. **Unconditional low-dimensional classification and stabilization (`n = 0` and `n = 1`)**:
- `n = 0`: every nonempty connected Hausdorff smooth `0`-manifold is diffeomorphic to `EuclideanSpace ℝ (Fin 0)` (`PaperLib.Topology.Manifold.diffeomorphEuclideanSpaceZeroOfConnected`), yielding `PaperLib.Topology.Manifold.contractibleManifoldStabilization_zero`. We also record the concrete witness `PaperLib.Topology.Manifold.nonempty_contractible_zero_manifold` showing that `ℝ⁰` is a contractible `0`-manifold not homeomorphic to `ℝ¹` or `ℝ²`.
- `n = 1`: every connected noncompact Hausdorff second-countable smooth `1`-manifold is smoothly diffeomorphic to `EuclideanSpace ℝ (Fin 1)` (`PaperLib.Topology.Manifold.diffeomorph_euclideanSpace_one_of_connected_noncompact`), proved via a Nomizu--Ozeki complete smooth Riemannian metric (`TauCeti.Manifold.exists_complete_contMDiffRiemannianMetric`) and a unit-speed all-time maximal geodesic; this yields `PaperLib.Topology.Manifold.contractibleManifoldStabilization_one`.

**Main declarations**

- `PaperLib.Topology.Manifold.contractibleSpace_of_retract`, `PaperLib.Topology.Manifold.contractibleSpace_left_of_prod`, `PaperLib.Topology.Manifold.contractibleSpace_right_of_prod`, `PaperLib.Topology.Manifold.contractibleSpace_of_homotopyEquiv_prod`, `PaperLib.Topology.Manifold.contractibleSpace_of_homeomorph_prod_real`: retraction and product-factor inheritance of contractibility.
- `PaperLib.Topology.Manifold.euclideanProdRealCLE`, `PaperLib.Topology.Manifold.euclideanProdRealCLE_apply`, `PaperLib.Topology.Manifold.euclideanProdRealDiffeomorph`, `PaperLib.Topology.Manifold.coe_euclideanProdRealDiffeomorph`, `PaperLib.Topology.Manifold.coe_euclideanProdRealDiffeomorph_symm`, `PaperLib.Topology.Manifold.euclideanProdRealDiffeomorph_apply`, `PaperLib.Topology.Manifold.StabilizesToEuclidean`, `PaperLib.Topology.Manifold.stabilizesToEuclidean_def`, `PaperLib.Topology.Manifold.stabilizesToEuclidean_iff`, `PaperLib.Topology.Manifold.stabilizesToEuclidean_euclideanSpace`, `PaperLib.Topology.Manifold.StabilizesToEuclidean.of_diffeomorph`, `PaperLib.Topology.Manifold.StabilizesToEuclidean.diffeomorph_iff`, `PaperLib.Topology.Manifold.StabilizesToEuclidean.contractibleSpace`: Euclidean stabilization predicate and API.
- `PaperLib.Topology.Manifold.not_stabilizesToEuclidean_circle`, `PaperLib.Topology.Manifold.not_stabilizesToEuclidean_sphere`: `[Nontrivial]` negative non-vacuity witnesses.
- `PaperLib.Topology.Manifold.not_compactSpace_of_contractibleSpace_manifold`: non-compactness of positive-dimensional contractible manifolds.
- `PaperLib.Topology.Manifold.ContractibleManifoldStabilization`, `PaperLib.Topology.Manifold.contractibleManifoldStabilization_iff`: the general stabilization property in dimension `n`.
- `PaperLib.Topology.Manifold.diffeomorphEuclideanSpaceZeroOfConnected`, `PaperLib.Topology.Manifold.diffeomorphEuclideanSpaceZeroOfConnected_apply`, `PaperLib.Topology.Manifold.contractibleManifoldStabilization_zero`, `PaperLib.Topology.Manifold.nonempty_contractible_zero_manifold`: unconditional `n = 0` classification and stabilization.
- `PaperLib.Topology.Manifold.exists_surjective_localDiffeomorph_periodic_of_connected_one`, `PaperLib.Topology.Manifold.diffeomorph_real_of_connected_noncompact_one`, `PaperLib.Topology.Manifold.diffeomorph_euclideanSpace_one_of_connected_noncompact`, `PaperLib.Topology.Manifold.contractibleManifoldStabilization_one`: universal unit-speed geodesic cover and unconditional `n = 1` classification and stabilization.

**Literature-linked results**

- *theorem, exact match* — Retract and product-factor inheritance of contractibility, necessity of contractibility and non-compactness (n >= 1) for Euclidean stabilization, and complete smooth classification and stabilization of contractible 0- and 1-manifolds via Nomizu--Ozeki complete Riemannian geodesics. (26 declarations; Stallings 1962; McMillan 1961; Nomizu & Ozeki 1961; Whitehead 1935)

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Stallings 1962](https://doi.org/10.1017/s0305004100036756), *The Piecewise-Linear Structure of Euclidean Space*; [McMillan 1961](https://doi.org/10.1090/s0002-9904-1961-10662-9), *Cartesian products of contractible open manifolds*; [Nomizu & Ozeki 1961](https://doi.org/10.1090/s0002-9939-1961-0133785-8), *The Existence of Complete Riemannian Metrics*; [Whitehead 1935](https://doi.org/10.1093/qmath/os-6.1.268), *A certain open manifold whose group is unity*


### Smooth Euclidean Stabilization of Contractible Manifolds

`PaperLib.Topology.Manifold.ContractibleStabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/ContractibleStabilization.lean) · 7 public theorems · 0 definitions · 248 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module provides the smooth Euclidean stabilization theorem (`M × ℝ ≃ₘ^∞ ℝⁿ⁺¹` for every dimension `n ≠ 3` and every contractible Hausdorff second-countable smooth `n`-manifold `M` without boundary), together with low-dimensional base cases and hypothesis-sharpness counterexamples proved unconditionally under standard Lean axioms, and `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `mcmillan_stallings_contractible_stabilization` — Smooth Euclidean stabilization of contractible manifolds (`n ≠ 3`) [Stallings 1962; Munkres 1960; Moise 1977; Hirsch 1976]

**Main results**

- `PaperLib.Topology.Manifold.contractibleManifoldStabilization_le_one`: unified proof under standard Lean axioms of `ContractibleManifoldStabilization.{u} n` for `n ≤ 1`.
- `PaperLib.Topology.Manifold.stabilizesToEuclidean_of_diffeomorph_euclideanSpace`: stabilization under standard Lean axioms of any smooth `n`-manifold smoothly diffeomorphic to `ℝⁿ`.
- `PaperLib.Topology.Manifold.exists_connected_noncompact_not_stabilizesToEuclidean`: `[Nontrivial]` sharpness counterexample under standard Lean axioms in every dimension `n + 2 ≥ 2` exhibiting a connected, noncompact, Hausdorff, second-countable, smooth boundaryless `(n + 2)`-manifold (`S¹ × ℝⁿ⁺¹`) that is not contractible and does not stabilize to `ℝⁿ⁺³`.
- `PaperLib.Topology.Manifold.isEmpty_bool_prod_euclideanSpace_prod_real_homeomorph`: `[Nontrivial]` sharpness counterexample under standard Lean axioms showing that disconnected manifolds `(Bool × ℝⁿ)` never stabilize to `ℝⁿ⁺¹` even topologically.
- `PaperLib.Topology.Manifold.mcmillan_stallings_contractible_stabilization`: published `megatheorem` stating `ContractibleManifoldStabilization.{u} n` for every `n ≠ 3`.
- `PaperLib.Topology.Manifold.stabilizesToEuclidean_of_contractibleSpace` and its explicit diffeomorphism and smooth Euclidean product-cancellation corollaries (`nonempty_diffeomorph_prod_real_euclideanSpace_of_contractibleSpace` and `diffeomorph_euclideanSpace_of_diffeomorph_prod_real_contractibleSpace`): `@[megatheorem_corollary]` consequences for `n ≠ 3`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Smooth Euclidean stabilization for n != 3 (n &lt;= 1 proved unconditionally; n = 2 via Rado/Moise + Munkres smoothing; n >= 4 via Stallings 1962 Cor. 5.2 + Munkres/Hirsch--Mazur smoothing): for every n != 3 and every contractible Hausdorff second-countable smooth n-manifold M without boundary, M x R is smoothly diffeomorphic to R^{n+1}. Dimension n = 3 is excluded (Kirby Problem 4.44). (1 declaration; Stallings 1962; Munkres 1960; Moise 1977; Hirsch 1976)
- *theorem, exact match* — Low-dimensional n &lt;= 1 stabilization, non-contractible S^1 x R^{n+1} and disconnected Bool x R^n sharpness counterexamples, and smooth diffeomorphism M x R ~= R^{n+1} corollaries for every contractible smooth boundaryless n-manifold with n != 3. (7 declarations; Stallings 1962; Munkres 1960; Moise 1977; Hirsch 1976)

**Sources**: [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Stallings 1962](https://doi.org/10.1017/s0305004100036756), *The Piecewise-Linear Structure of Euclidean Space*; [Munkres 1960](https://doi.org/10.2307/1970228), *Obstructions to the Smoothing of Piecewise-Differentiable Homeomorphisms*


### Uniqueness of Compact-Absorbing Sets in $\ell_2$

`PaperLib.Topology.Manifold.CurtisDobrowolskiMogilski.CapSetUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/CurtisDobrowolskiMogilski/CapSetUniqueness.lean) · 5 public theorems · 12 definitions · 1,473 lines

This module develops, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the infinite-dimensional Hilbert-space extension and back-and-forth machinery of Anderson (1967) and Bessaga–Pełczyński (1970, 1975):

1. **Radial retractions and uniformly continuous bounded extensions**: a $2$-Lipschitz radial retraction onto $\overline{B}(0, r) \subseteq \ell_2$ and a McShane–Lipschitz series extension producing a uniformly continuous extension $F : \ell_2 \to \overline{B}(0, r)$ of any continuous map $f : K \to \overline{B}(0, r)$ on a compact set $K \subseteq \ell_2$.
2. **Coordinate-subspace flattening**: for every compact $K \subseteq \ell_2$ and $\delta > 0$, a uniform homeomorphism $\Phi : \ell_2 \simeq_t \ell_2$ moving points by at most $2\delta$ and flattening $\Phi(K)$ into the first complementary coordinate copy (all odd-tail coordinates vanish).
3. **Anderson's $\varepsilon$-controlled uniform homeomorphism extension**: extending any $\varepsilon$-small homeomorphism $h : K_1 \simeq_t K_2$ between compact subsets of $\ell_2$ to a uniform homeomorphism $H : \ell_2 \simeq_t \ell_2$ moving every point by at most $4\varepsilon$.
4. **Bessaga–Pełczyński uniqueness of compact-absorbing sets**: any two compact-absorbing sets $A, B \subseteq \ell_2$ (`IsCompactAbsorbingSet`) satisfy $(\ell_2, A) \cong (\ell_2, B)$.

**Main declarations**

- `PaperLib.Topology.InfiniteDimensionalManifolds.IsCompactAbsorbingSet`: compact-absorbing subset predicate in `TopologicalSpace.ell2Space`.
- `PaperLib.Topology.InfiniteDimensionalManifolds.exists_uniformContinuous_extension_closedBall`: uniformly continuous extension of continuous maps from compact subsets into $\overline{B}(0, r)$.
- `PaperLib.Topology.InfiniteDimensionalManifolds.exists_uniformHomeomorph_into_fst_of_isCompact`: $2\delta$-controlled uniform homeomorphism flattening a compact set into the first coordinate half-space.
- `PaperLib.Topology.InfiniteDimensionalManifolds.exists_uniformHomeomorph_extend_of_isCompact`: Anderson's $\varepsilon$-controlled uniform homeomorphism extension theorem on $\ell_2$.
- `PaperLib.Topology.InfiniteDimensionalManifolds.isPairHomeomorphic_of_isCompactAbsorbingSet`: Bessaga–Pełczyński uniqueness theorem $(\ell_2, A) \cong (\ell_2, B)$ for compact-absorbing sets.

**Literature-linked results**

- *theorem, exact match* — Uniformly continuous bounded extensions, controlled coordinate-half-space flattening, and Anderson's ε-controlled uniform homeomorphism extension theorem on ℓ_2 (Bessaga–Pełczyński 1975 Ch. IV–V; Sakai 2020 Ch. 5). (3 declarations; Bessaga & Pełczyński 1975; Sakai 2020)
- *theorem, exact match* — Compact-absorbing sets in ℓ_2 and the Bessaga–Pełczyński back-and-forth uniqueness theorem (ℓ_2, A) ≃ (ℓ_2, B) (Bessaga–Pełczyński 1975 Ch. V; Curtis–Dobrowolski–Mogilski 1984). (2 declarations; Bessaga & Pełczyński 1975; Curtis, Dobrowolski & Mogilski 1984)

**Sources**: [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Curtis, Dobrowolski & Mogilski 1984](https://doi.org/10.1090/s0002-9947-1984-0743748-7), *Some applications of the topological characterizations of the sigma-compact spaces l_2^f and Σ*


### Compact-Absorbing Property for Sigma-Compact Convex Subsets

`PaperLib.Topology.Manifold.CurtisDobrowolskiMogilski.ConvexCapSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/CurtisDobrowolskiMogilski/ConvexCapSet.lean) · 1 public theorems · 1 definitions · 1,170 lines

This module proves that if $C$ is a $\sigma$-compact convex subset of a Fréchet space $E$ containing an infinite-dimensional compact convex core $K_0 \subseteq C$, and $\phi : \overline{C} \simeq_t \ell_2$ is a homeomorphism onto `TopologicalSpace.ell2Space`, then $\phi(C) \subseteq \ell_2$ is a compact-absorbing set (`PaperLib.Topology.InfiniteDimensionalManifolds.IsCompactAbsorbingSet`).

**Main Result**

- `isCompactAbsorbingSet_image_of_sigmaCompact_convex`: the image in $\ell_2$ of a $\sigma$-compact convex subset $C \subseteq E$ containing an infinite-dimensional compact convex subset $K_0 \subseteq C$ is compact-absorbing in $\ell_2$.

**Literature-linked results**

- *theorem, exact match* — Compact-absorbing property of the image in ell_2 of a sigma-compact convex subset of a Fréchet space containing an infinite-dimensional compact convex core. (1 declaration; Curtis, Dobrowolski & Mogilski 1984)

**Sources**: [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Curtis, Dobrowolski & Mogilski 1984](https://doi.org/10.1090/s0002-9947-1984-0743748-7), *Some applications of the topological characterizations of the sigma-compact spaces l_2^f and Σ*


### Discrete Cells for Non-Locally-Compact Closed Convex Subsets of Fréchet Spaces

`PaperLib.Topology.Manifold.CurtisDobrowolskiMogilski.ConvexDiscreteCells` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/CurtisDobrowolskiMogilski/ConvexDiscreteCells.lean) · 17 public theorems · 4 definitions · 1,370 lines

This module establishes the Fréchet-space seminorm metric infrastructure, the Dobrowolski–Toruńczyk discrete-cells property for non-locally-compact closed convex subsets of Fréchet spaces, and the extraction of compact infinite-dimensional convex cores from locally compact convex sets.

**Main Results**

- `exists_countable_seminormFamily`: every Fréchet space admits a countable family of continuous seminorms generating its topology.
- `frechetMetricSpace`: the translation-invariant metric $d(x, y) = \sum_{k=0}^\infty 2^{-k} \min(1, p_k(x - y))$ induces the Fréchet topology and is complete (`completeSpace_frechetMetricSpace`).
- `hasTorunczykDiscreteCellsProperty_of_closed_convex`: every non-locally-compact closed convex subset of a Fréchet space satisfies Toruńczyk's discrete-cells property.
- `exists_compact_convex_not_finite_of_locallyCompact`: every locally compact convex subset with infinite-dimensional affine vector span contains a compact convex subset with infinite-dimensional affine vector span.

**Literature-linked results**

- *theorem, exact match* — Countable seminorm metrics on Fréchet spaces, the Dobrowolski–Toruńczyk discrete-cells property for non-locally-compact closed convex subsets, and extraction of compact infinite-dimensional convex cores. (5 declarations; Dobrowolski & Toruńczyk 1981; Curtis, Dobrowolski & Mogilski 1984)

**Sources**: [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Dobrowolski & Toruńczyk 1981](https://doi.org/10.1016/0166-8641(81)90001-8), *Separable complete ANR's admitting a group structure are Hilbert manifolds*; [Curtis, Dobrowolski & Mogilski 1984](https://doi.org/10.1090/s0002-9947-1984-0743748-7), *Some applications of the topological characterizations of the sigma-compact spaces l_2^f and Σ*


### Thurston–Perelman Geometrization and Perelman's Ellipticization Theorem

`PaperLib.Topology.Manifold.Ellipticization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/Ellipticization.lean) · 33 public theorems · 6 definitions · 1,487 lines

Flags: 10 results depend on megatheorems

Derived `@[megatheorem_corollary]` proof of Grigori Perelman's resolution of William Thurston's geometrization theorem (`PaperLib.Topology.Manifold.thurston_perelman_geometrization`) from the unified prime–JSJ–Thurston-8-geometries megatheorem `PaperLib.Topology.Manifold.perelman_prime_jsj_geometrization`, together with the derived `@[megatheorem_corollary]` proof of Perelman's ellipticization theorem (`PaperLib.Topology.Manifold.perelman_ellipticization`, the spherical space form theorem for closed smooth 3-manifolds with finite fundamental group):

1. Structural lemmas under standard Lean axioms relating spherical geometric structures, finite `π₁`, compactness, connectedness, atoroidality, universal covers, and obstructions to virtual fibering and virtual Haken-ness, plus private base-case witnesses (`S³`, `Σ(2, 3, 5)`, lens spaces `L(m; ℓ₀, ℓ₁)`) and public hypothesis-sharpness counterexamples (`T³`, `S² × S¹`, `ℝ³`, `Bool × S³`).
2. Derived `@[megatheorem_corollary]` geometrization theorem: `PaperLib.Topology.Manifold.thurston_perelman_geometrization` (deduced from `PaperLib.Topology.Manifold.perelman_prime_jsj_geometrization`).
3. Tagged `@[megatheorem_corollary]` consequences: `perelman_ellipticization` (proved from `thurston_perelman_geometrization` via Seifert–van Kampen for connected sums, Thurston's classification of compact model geometries, and the orientation double cover degree obstruction on `S³`), orientability, spherical quotient covering `S³ → M`, universal-cover identification, non-virtual-fibering, topological 3D Poincaré (`M ≃ₜ S³`), and the full `_iff` characterization.

**Main declarations**

- All public declarations live in `namespace PaperLib.Topology.Manifold`:
- **Definitions**: `IsSmoothConnectedSum`, `IsSmoothIteratedConnectedSum`, `IsThurstonGeometricTorusDecomposition`.
- **Derived `@[megatheorem_corollary]` geometrization theorem**: `PaperLib.Topology.Manifold.thurston_perelman_geometrization`.
- **General helper lemmas (under standard Lean axioms)**: `isSmoothConnectedSum_iff`, `IsSmoothConnectedSum.toIsConnectedSumOf`, `isSmoothIteratedConnectedSum_zero_iff`, `isSmoothIteratedConnectedSum_succ_iff`, `connectedSpace_of_isSmoothIteratedConnectedSum`, `nonempty_diffeomorph_of_isSmoothConnectedSum_sphere`, `isAtoroidal_of_finite_fundamentalGroup`, `finite_of_properlyDiscontinuousSMul_of_compactSpace`, `hasGeometricStructure_spherical_iff_exists_finite_isQuotientCoveringMap`, `hasGeometricStructure_spherical_universalCover_homeomorph`, `finite_fundamentalGroup_of_hasGeometricStructure_spherical`, `compactSpace_of_hasGeometricStructure_spherical`, `connectedSpace_of_hasGeometricStructure_spherical`, `isAtoroidal_of_hasGeometricStructure_spherical`, `not_isVirtuallyFibered_of_hasGeometricStructure_spherical`, `not_isVirtuallyHaken_of_hasGeometricStructure_spherical`, `nonempty_homeomorph_sphere_three_of_hasGeometricStructure_spherical`.
- **Hypothesis-sharpness counterexamples (under standard Lean axioms)**: `infinite_fundamentalGroup_prod_circle`, `not_hasGeometricStructure_spherical_prod_circle`, `not_hasGeometricStructure_spherical_torus_three`, `not_hasGeometricStructure_spherical_sphereTwo_prod_circle`, `not_hasGeometricStructure_spherical_of_noncompactSpace`, `not_hasGeometricStructure_spherical_euclideanSpace_three`, `not_hasGeometricStructure_spherical_bool_prod_sphere_three`.
- **`@[megatheorem_corollary]` consequences**: `perelman_ellipticization`, `perelman_ellipticization_orientable`, `perelman_ellipticization_hasGeometricStructure_spherical`, `perelman_ellipticization_exists_finite_spherical_quotient`, `perelman_ellipticization_nonempty_homeomorph_universalCover_sphere_three`, `perelman_ellipticization_not_isVirtuallyFibered`, `perelman_ellipticization_homeomorph_sphere_three_of_simplyConnected`, `perelman_ellipticization_hasGeometricStructure_spherical_iff_finite_fundamentalGroup`.

**Literature-linked results**

- *theorem, exact match* — Thurston–Perelman geometrization theorem (derived as a corollary of PaperLib.Topology.Manifold.perelman_prime_jsj_geometrization): every closed connected orientable smooth 3-manifold decomposes as a finite smooth iterated connected sum of prime 3-manifolds each admitting a Thurston geometric torus decomposition into Seifert-fibered and finite-volume hyperbolic pieces carrying one of Thurston's eight model geometries (Thurston 1982 Conj. 1.1; Scott 1983 Thm. 5.3; Cao–Zhu 2006 Thms. 1.1.1–1.1.2; Kleiner–Lott 2008 Thm. 1.1 & Sec. 93; BBBMP 2010 Thms. 1.1.2–1.1.3; Morgan–Tian 2014 Thm. 0.1 & Cor. 0.2). (1 declaration; Thurston 1982; Scott 1983; Cao & Zhu 2006; Kleiner & Lott 2008)
- *theorem, exact match* — Perelman's ellipticization (spherical space form) theorem, formally proved as a corollary of PaperLib.Topology.Manifold.thurston_perelman_geometrization: every closed connected smooth 3-manifold with finite fundamental group is orientable and admits a spherical geometric structure. (1 declaration; Perelman 2008; Kleiner & Lott 2008)
- *theorem, close match* — Characterization of spherical 3-manifold structures via finite isometric quotients of S³, atoroidality and virtual-fibering obstructions for finite fundamental groups, and corollaries of Perelman's ellipticization theorem. (25 declarations; Kleiner & Lott 2008; Hamilton 1982)

**Sources**: [Thurston 1982](https://doi.org/10.1090/s0273-0979-1982-15003-0), *Three-dimensional manifolds, Kleinian groups and hyperbolic geometry*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The geometries of 3-manifolds*; [Cao & Zhu 2006](https://doi.org/10.4310/ajm.2006.v10.n2.a2), *A complete proof of the Poincaré and geometrization conjectures — application of the Hamilton–Perelman theory of the Ricci flow*; [Kleiner & Lott 2008](https://doi.org/10.2140/gt.2008.12.2587), *Notes on Perelman's papers*; [Bessières, Besson, Boileau et al. 2010](https://doi.org/10.4171/082), *Geometrisation of 3-manifolds*; Morgan & Tian 2014, *The Geometrization Conjecture*; [Perelman 2008](https://doi.org/10.3731/topologica.1.005), *Finite Extinction Time for the Solutions to the Ricci Flow on Certain Three-Manifolds*; [Hamilton 1982](https://doi.org/10.4310/jdg/1214436922), *Three-manifolds with positive Ricci curvature*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*


### Signature Congruences, Indefinite Bounds, and Wall-Chamber Geometry for 4-Manifolds

`PaperLib.Topology.Manifold.FourManifoldBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/FourManifoldBounds.lean) · 103 public theorems · 16 definitions · 1,231 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module develops the rational inertia and signature API (under standard Lean axioms) for integral bilinear forms and oriented closed `4`-manifolds, constructs the canonical indefinite even unimodular lattice families `(-E₈)² ⊕ H^m` and `E₈ ⊕ H^m`, formalizes the Donaldson wall-and-chamber equivalence relation directly on `LinearMap.BilinForm ℤ A`, proves base-case witnesses and hypothesis-sharpness counterexamples under standard Lean axioms, and registers the canonical published `megatheorem` pillar of Furuta (2001) together with its `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `furuta_ten_eighths_bound` — Furuta's `10/8` Theorem [Furuta 2001]

**Main definitions**

- **Integral bilinear form inertia & signature**: `PaperLib.LinearMap.BilinForm.sigPosInt`, `PaperLib.LinearMap.BilinForm.sigNegInt`, `PaperLib.LinearMap.BilinForm.signatureInt`, `PaperLib.LinearMap.BilinForm.rankInt`.
- **Donaldson walls and chambers**: `PaperLib.LinearMap.BilinForm.IsDonaldsonWallClass`, `PaperLib.LinearMap.BilinForm.IsOffDonaldsonWalls`, `PaperLib.LinearMap.BilinForm.SeparatesPeriodPoints`, `PaperLib.LinearMap.BilinForm.AreInSameDonaldsonChamber`.
- **4-manifold Betti and signature invariants**: `PaperLib.HomologicalOrientation.b2Pos`, `PaperLib.HomologicalOrientation.b2Neg`, `PaperLib.HomologicalOrientation.b2`, `PaperLib.HomologicalOrientation.signature`.
- **Even unimodular lattices**: `PaperLib.IntegralLattice.hyperbolicPow`, `PaperLib.IntegralLattice.negE8TwicePlusHyp`, `PaperLib.IntegralLattice.e8PlusHyp`.

**Main results**

- **Inertia & isometry invariance**: `PaperLib.LinearMap.BilinForm.IsometryEquiv.sigPosInt_eq`, `PaperLib.LinearMap.BilinForm.IsometryEquiv.sigNegInt_eq`, `PaperLib.LinearMap.BilinForm.IsometryEquiv.signatureInt_eq`, `PaperLib.LinearMap.BilinForm.IsometryEquiv.rankInt_eq`, `PaperLib.LinearMap.BilinForm.isTorsionFree_of_isDefiniteOnInt`, and exact agreement with `TauCeti.IntegralLattice` (`PaperLib.IntegralLattice.integralForm_sigPosInt`, `PaperLib.IntegralLattice.integralForm_sigNegInt`, `PaperLib.IntegralLattice.integralForm_signatureInt`, `PaperLib.IntegralLattice.integralForm_rankInt`).
- **Donaldson chambers**: `PaperLib.LinearMap.BilinForm.equivalence_areInSameDonaldsonChamber`, `PaperLib.LinearMap.BilinForm.areInSameDonaldsonChamber_iff_not_separatesPeriodPoints`.
- **4-manifold invariants**: `PaperLib.HomologicalOrientation.signature_eq_b2Pos_sub_b2Neg` and atlas-independence (`PaperLib.HomologicalOrientation.b2_eq_of_chartedSpace`, `PaperLib.HomologicalOrientation.signature_eq_or_eq_neg_of_chartedSpace`, `PaperLib.HomologicalOrientation.abs_signature_eq_of_chartedSpace`, `PaperLib.HomologicalOrientation.b2Pos_b2Neg_of_chartedSpace`, `PaperLib.HomologicalOrientation.isEvenInt_iff_of_chartedSpace`).
- **Witnesses (under standard Lean axioms) & sharpness** (in `PaperLib.Topology.Manifold`): `sphere_four_signature_zero`, `hyperbolicPlane_furuta_equality`, `k3Lattice_furuta_equality`, `not_sixteen_dvd_signature_typeE8`, `not_sixteen_dvd_signature_unitLattice_one`, `sphere_four_violates_furuta_without_indefinite`, `negE8TwicePlusHyp_one_violates_furuta`.
- **Canonical megatheorems & corollaries** (in `PaperLib.Topology.Manifold`): `furuta_ten_eighths_bound`, `donaldson_subsingleton_integralCohomology_two_of_isEven_isDefinite`, `donaldson_freedman_homeomorph_sphere_four_of_isEven_isDefinite`, `donaldson_freedman_diffeomorph_sphere_four_of_smoothPoincare`, `furuta_ten_eighths_bound_rat`, `freedman_unique_realization_of_isEven`, `freedman_unique_e8Manifold`.

**Literature-linked results**

- *theorem, exact match* — Furuta's 10/8 megatheorem: every closed simply connected oriented smooth 4-manifold with even indefinite intersection form satisfies 10 |σ(M)| + 16 ≤ 8 b₂(M). (1 declaration; Furuta 2001)
- *theorem, close match* — Isometry invariance of integral signature invariants, equivalence of Donaldson chamber membership, lattice signature and 10/8 sharpness witnesses, and Donaldson-Freedman-Furuta topological/smooth 4-manifold corollaries. (103 declarations; Furuta 2001; Donaldson 1983; Donaldson 1987; Freedman 1982)

**Sources**: [Furuta 2001](https://doi.org/10.4310/mrl.2001.v8.n3.a5), *Monopole equation and the 11/8-conjecture*; [Donaldson 1983](https://doi.org/10.4310/jdg/1214437665), *An application of gauge theory to four-dimensional topology*; [Donaldson 1987](https://doi.org/10.4310/jdg/1214441485), *The orientation of Yang-Mills moduli spaces and 4-manifold topology*; [Freedman 1982](https://doi.org/10.4310/jdg/1214437136), *The topology of four-dimensional manifolds*; [Donaldson & Kronheimer 1990](https://doi.org/10.1093/oso/9780198535539.001.0001), *The Geometry of Four-Manifolds*; [Scorpan 2005](https://openalex.org/W1534400662), *The Wild World of 4-Manifolds*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### Thurston–Perelman Geometrization Decomposition for Closed Orientable 3-Manifolds

`PaperLib.Topology.Manifold.GeometrizationDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/GeometrizationDecomposition.lean) · 13 public theorems · 1 definitions · 1,044 lines

Flags: **1 megatheorem** (stated, not proved)

Canonical published `megatheorem` pillar for the unified Thurston–Perelman geometrization decomposition theorem for closed, connected, orientable smooth `3`-manifolds: every such manifold `M` admits a finite prime connected-sum decomposition `M ≃ P 0 # ⋯ # P (k - 1)` (with `k = 0` representing `S³`) into closed, connected, orientable, prime smooth `3`-manifolds `P i`, each admitting a canonical minimal JSJ torus decomposition `T` (unique up to ambient isotopy) that is simultaneously a geometric torus decomposition whose complementary components are Seifert-fibered or finite-volume hyperbolic and each carry a complete geometric structure modelled on one of Thurston's eight model geometries (`TauCeti.ModelGeometry`).

**Megatheorems (literature results taken as axioms)**

- `perelman_prime_jsj_geometrization` — Thurston–Perelman Geometrization Theorem (Prime–JSJ–Thurston-8-Geometries Decomposition) [Kneser 1929; Milnor 1962; Jaco & Shalen 1979; Johannson 1979]

**Main declarations**

- All public declarations live in `namespace PaperLib.Topology.Manifold`:
- **Canonical geometric JSJ predicate & transport (under standard Lean axioms)**: `HasCanonicalGeometricJSJDecomposition`, `hasCanonicalGeometricJSJDecomposition_iff`, `isSeifertFibered_sphere_three`, `isFiniteVolumeHyperbolic_of_diffeomorph`, `IsGeometricTorusDecomposition.diffeomorph_comp`, `HasCanonicalGeometricJSJDecomposition.of_diffeomorph`, `hasCanonicalGeometricJSJDecomposition_of_geometric`, `compactSpace_modelGeometry_eq_spherical`, `hasGeometricStructure_spherical_of_hasCanonicalGeometricJSJDecomposition_of_finite_pi1`.
- **Shared 3-manifold connected-sum sphere unit law (under standard Lean axioms)**: `GeometrizationDecomposition.nonempty_diffeomorph_of_isConnectedSumOf_sphere`.
- **Base-case witnesses & hypothesis-sharpness checks (under standard Lean axioms)**: `hasCanonicalGeometricJSJDecomposition_sphere_three`, `not_compactSpace_modelGeometry_of_ne_spherical`, `not_compactSpace_euclideanSpace_three_geometrization`, `not_connectedSpace_bool_prod_sphere_three_geometrization`.
- **Canonical `megatheorem` pillar**: `PaperLib.Topology.Manifold.perelman_prime_jsj_geometrization`.

**Literature-linked results**

- *theorem, exact match* — Unified Thurston-Perelman prime-JSJ-Thurston-8-geometries geometrization megatheorem for closed connected orientable smooth 3-manifolds. (1 declaration; Kneser 1929; Milnor 1962; Jaco & Shalen 1979; Johannson 1979)
- *theorem, close match* — Hopf Seifert fibration of S³, smooth diffeomorphism transport of finite-volume hyperbolic metrics and canonical geometric JSJ decompositions, uniqueness of S³ as the sole compact Thurston model geometry, finite-pi_1 spherical reduction, sphere connected-sum unit law, and compactness/connectedness sharpness witnesses. (13 declarations; Kleiner & Lott 2008; Thurston 1997; Hempel 2004)

**Sources**: [Kneser 1929](https://zbmath.org/2570474), *Closed surfaces in three-dimensional manifolds*; [Milnor 1962](https://doi.org/10.2307/2372800), *A Unique Decomposition Theorem for 3-Manifolds*; [Jaco & Shalen 1979](https://doi.org/10.1090/memo/0220), *Seifert fibered spaces in 3-manifolds*; [Johannson 1979](https://doi.org/10.1007/bfb0085406), *Homotopy Equivalences of 3-Manifolds with Boundaries*; [Cao & Zhu 2006](https://doi.org/10.4310/ajm.2006.v10.n2.a2), *A complete proof of the Poincaré and geometrization conjectures — application of the Hamilton–Perelman theory of the Ricci flow*; [Kleiner & Lott 2008](https://doi.org/10.2140/gt.2008.12.2587), *Notes on Perelman's papers*; Morgan & Tian 2014, *The Geometrization Conjecture*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*


### Topological $h$-cobordisms

`PaperLib.Topology.Manifold.HCobordism.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/HCobordism/Basic.lean) · 48 public theorems · 8 definitions · 947 lines

Let `J : ModelWithCorners ℝ F G` be a model with corners and let `W` be a compact Hausdorff topological manifold modelled on `J`. Two continuous maps `ι₀ : C(M, W)` and `ι₁ : C(N, W)` exhibit `W` as a **topological $h$-cobordism** between `M` and `N` (`PaperLib.Topology.Manifold.IsTopologicalHCobordism J ι₀ ι₁`) when `ι₀` and `ι₁` are closed topological embeddings with disjoint images covering the manifold boundary `J.boundary W`, and each of `ι₀` and `ι₁` is the forward map of a homotopy equivalence into `W`. Two topological spaces `M` and `N` are **topologically $h$-cobordant in dimension `n`** (`PaperLib.Topology.Manifold.AreTopologicallyHCobordant n M N`) when they admit a topological $h$-cobordism modelled on the product half-space model `TauCeti.modelWithCornersHalfSpace (EuclideanSpace ℝ (Fin n))`.

**Main declarations**

- `PaperLib.Topology.Manifold.interior_range_modelWithCornersHalfSpace`, `PaperLib.Topology.Manifold.frontier_range_modelWithCornersHalfSpace`
- `PaperLib.Topology.Manifold.isBoundaryPoint_modelWithCornersHalfSpace_iff`
- `PaperLib.Topology.Manifold.IsTopologicalHCobordism`
- `PaperLib.Topology.Manifold.AreTopologicallyHCobordant`
- `PaperLib.Topology.Manifold.IsTopologicalHCobordism.symm`, `PaperLib.Topology.Manifold.AreTopologicallyHCobordant.symm`
- `PaperLib.Topology.Manifold.IsTopologicalHCobordism.compactSpace_left`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.compactSpace_right`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.t2Space_left`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.t2Space_right`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.isClosed_boundary`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.compactSpace_boundary`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.isClopen_preimage_range_left`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.isClopen_preimage_range_right`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.boundaryHomeomorph`
- `PaperLib.Topology.Manifold.IsTopologicalHCobordism.homotopyEquiv`, `PaperLib.Topology.Manifold.AreTopologicallyHCobordant.nonempty_homotopyEquiv`
- `PaperLib.Topology.Manifold.IsTopologicalHCobordism.connectedSpace_left_iff`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.connectedSpace_iff`
- `PaperLib.Topology.Manifold.IsTopologicalHCobordism.singularHomologyIso`, `PaperLib.Topology.Manifold.IsTopologicalHCobordism.isHomologyCobordism`
- `PaperLib.Topology.Manifold.AreTopologicallyHCobordant.refl`, `PaperLib.Topology.Manifold.AreTopologicallyHCobordant.of_homeomorph`
- `PaperLib.Topology.Manifold.areTopologicallyHCobordant_circle_self`, `PaperLib.Topology.Manifold.not_areTopologicallyHCobordant_circle_boolProdCircle`, `PaperLib.Topology.Manifold.not_areTopologicallyHCobordant_sphereTwo_torus`, `PaperLib.Topology.Manifold.not_areTopologicallyHCobordant_euclideanSpace_punit`

**Literature-linked results**

- *theorem, exact match* — Topological h-cobordism with closed boundary embeddings, h-cobordant relation, boundary sum homeomorphism M ⊕ N ≃ₜ ∂_J W, induced homotopy equivalence, and singular homology isomorphism. (5 declarations; Milnor 1965; Smale 1962)
- *theorem, exact match* — Compactness and Hausdorffness of both ends and the boundary, closed/clopen boundary decomposition, evaluation of the boundary homeomorphism, homology-cobordism bridge, and product-cylinder h-cobordisms. (24 declarations; Milnor 1965; Smale 1962)
- *theorem, close match* — Positive and negative non-vacuity and compactness-sharpness witnesses: S¹ is h-cobordant to itself, S¹ is not h-cobordant to {0,1} × S¹, S² is not h-cobordant to T², and ℝⁿ (n ≥ 1) is not h-cobordant to a point. (4 declarations; Milnor 1965; Bredon 1993)

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Smale 1962](https://doi.org/10.2307/2372978), *On the Structure of Manifolds*


### Topological $h$-cobordisms from product homeomorphisms

`PaperLib.Topology.Manifold.HCobordism.ProductHomeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/HCobordism/ProductHomeomorph.lean) · 10 public theorems · 10 definitions · 885 lines

Let `M` and `N` be compact connected Hausdorff boundaryless topological `n`-manifolds modelled on `EuclideanSpace ℝ (Fin n)`. If `ψ : M × ℝ ≃ₜ N × ℝ` is a homeomorphism, then `M` and `N` are topologically $h$-cobordant (`PaperLib.Topology.Manifold.areTopologicallyHCobordant_of_prod_real_homeomorph`).

**Main declarations**

- `PaperLib.Topology.Manifold.carvedRegion`
- `PaperLib.Topology.Manifold.exists_separated_prodRealHomeomorph`
- `PaperLib.Topology.Manifold.isCompact_carvedRegion`
- `PaperLib.Topology.Manifold.carvedRegionChartedSpace`
- `PaperLib.Topology.Manifold.boundary_carvedRegion_eq_union`
- `PaperLib.Topology.Manifold.exists_deformationRetraction_carvedRegion`
- `PaperLib.Topology.Manifold.isTopologicalHCobordism_carvedRegion`
- `PaperLib.Topology.Manifold.areTopologicallyHCobordant_of_prod_real_homeomorph`

**Literature-linked results**

- *theorem, exact match* — Compact carved cobordism region inside N × ℝ bounded by M × {0} and a separated copy of N × {t}, with its manifold-with-boundary atlas. (4 declarations; Milnor 1965; Bredon 1993)
- *theorem, exact match* — Separation of slices in N × ℝ, compactness and boundary decomposition of the carved region, strong deformation retractions onto both ends, and resulting topological h-cobordism. (6 declarations; Milnor 1965; Smale 1962)

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Smale 1962](https://doi.org/10.2307/2372978), *On the Structure of Manifolds*


### Half-Space Boundary Collars, Sphere Bicollars, and Orientation Transport

`PaperLib.Topology.Manifold.HalfSpaceBicollarOrientInterop.CollarOrientationBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/HalfSpaceBicollarOrientInterop/CollarOrientationBridge.lean) · 55 public theorems · 10 definitions · 1,265 lines

This module bridges Euclidean half-space boundary-normal coordinates (`TauCeti.Geometry.Manifold.Boundary.Model`), local product collar charts (`TauCeti.Geometry.Manifold.Boundary.Collar.Local`), sphere bicollars and ball exteriors (`TauCeti.Geometry.Manifold.Boundary.BallExterior`), and global orientation preservation, reversal, and `Diffeomorph.orientationPreservingSubgroup` (`TauCeti.Geometry.Manifold.Orientation.Preserving`, `Boundary.InducedOrientation`):

1. **Outward-first boundary-normal orientation**: identifies boundary membership and outwardness through `TauCeti.euclideanHalfSpaceBoundaryNormalEquiv` and `TauCeti.euclideanFinConsEquiv`, constructs the outward-first / inward-first basis `boundaryNormalConsBasis`, and proves `boundaryNormalEquiv_outwardFirst_sign` equating the orientation sign of the ambient cons-basis to `Orientation.halfSpaceBoundaryOrientation`.
2. **Normal ray and `homeomorphNormalIio` boundary slice**: gives the exact boundary-slice characterizations for `TauCeti.EuclideanHalfSpace.normalRay`, `normalIio`, `normalIioOpens`, and `homeomorphNormalIio`, including `homeomorphNormalIio_boundarySlice_simp` on `TauCeti.IsProductCollarChart.homeomorphProd` and `collarDiffeomorph`.
3. **Collar extensions and orientation-preserving subgroup conjugation**: defines `collarExtension` on `M × normalIioOpens ε` and `halfSpaceCollarExtension` on `EuclideanHalfSpace (n + 1)`, proves `collarExtension_isOrientationPreserving_iff`, `orientationReversing_squared_mem_preserving`, and conjugation isomorphism `orientationPreservingCongrOfReversing` for orientation-reversing diffeomorphisms.
4. **Sphere bicollar normal reflection and spherical inversion**: defines the smooth normal reflection `sphereBicollarNormalReflection` on `sphere (0 : E) 1 × ℝ`, proves `sphereBicollar_reflection_reversesOrientation`, lifts `TauCeti.sphereBicollar id r` to the smooth diffeomorphism `sphereBicollarDiffeomorph` onto `({0}ᶜ : Opens E)`, proves orientation reversal of `sphereInversion`, and links `Topology.IsOpenEmbedding.ballExteriorChartedSpace` with `frontier (TauCeti.ballExterior φ r)`.
5. **Non-vacuity and sharpness witnesses**: concrete realizations on `EuclideanSpace ℝ (Fin 2)` and `ℝ × normalIioOpens 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`boundaryNormalEquiv_mem_boundary_iff`, `euclideanFinConsEquiv_mem_boundary_iff`, `euclideanFinConsEquiv_eq_boundaryNormalEquiv`, `boundaryNormalEquiv_eq_boundaryParam_add_smul`, `boundaryNormalEquiv_isOutwardPointing_iff`, `boundaryNormalConsBasis`, `boundaryNormalConsBasis_def`, `boundaryNormalConsBasis_zero`, `boundaryNormalConsBasis_succ`, `det_boundaryNormalConsBasis`, `boundaryNormalEquiv_outwardFirst_orientation_iff`, `boundaryNormalEquiv_outwardFirst_sign`, `boundaryNormalEquiv_inwardFirst_sign`, `normalRay_mem_boundary_iff`, `normalRay_mem_normalIio_iff`, `homeomorphNormalIio_zero`, `homeomorphNormalIio_symm_zero`, `homeomorphNormalIio_eq_zero_iff`, `homeomorphNormalIio_boundarySlice_simp`, `homeomorphNormalIio_boundarySlice_iff`, `collarDiffeomorph_boundarySlice_eq`, `normalIioOpensOrientation`, `normalIioOpensOrientation_def`, `collarExtension`, `collarExtension_def`, `collarExtension_apply`, `collarExtension_symm`, `collarExtension_one`, `collarExtension_mul`, `collarExtensionHom`, `collarExtensionHom_apply`, `collarExtension_isOrientationPreserving_iff`, `collarExtension_isOrientationReversing_iff`, `collarExtension_mem_orientationPreservingSubgroup_iff`, `halfSpaceCollarExtension`, `halfSpaceCollarExtension_def`, `halfSpaceCollarExtension_apply_boundaryParam`, `halfSpaceCollarExtension_isOrientationPreserving_iff`, `orientationReversing_squared_mem_preserving`, `orientationReversing_mul_mem_preserving` …

**Literature-linked results**

- *theorem, close match* — Agreement of outward-first determinant sign with induced half-space boundary orientation, orientation preservation criteria for collar extensions, smooth diffeomorphism S^n x R ~= E \ {0}, and orientation reversal of spherical inversion x |-> (r^2 / ||x||^2) x. (55 declarations; Lee 2012; Hirsch 1976; Bredon 1993)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### High-Dimensional Topological Poincaré Theorem and Unified Poincaré Classification (`n ≥ 3`)

`PaperLib.Topology.Manifold.HighDimPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/HighDimPoincare.lean) · 24 public theorems · 13 definitions · 853 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module develops (under standard Lean axioms) high-dimensional sphere foundations—the Alexander radial coning homeomorphism on unit closed balls, twisted spheres `Dⁿ ∪_ψ Dⁿ ≃ₜ Sⁿ`, vanishing of the Whitehead group `Wh(π₁(M, x₀))` for simply connected manifolds, and homotopy-invariance helpers for simple connectivity and integral cohomology—together with (under standard Lean axioms) base-case witnesses and hypothesis-sharpness counterexamples, the canonical published `megatheorem` pillar for the Smale–Stallings–Zeeman–Newman generalized topological Poincaré theorem (`n ≥ 5`), and the unified topological Poincaré theorem across all dimensions `n ≥ 3` combining Perelman (`n = 3`), Freedman (`n = 4`), and Smale–Stallings–Zeeman–Newman (`n ≥ 5`).

**Megatheorems (literature results taken as axioms)**

- `smale_newman_poincare_homeomorph` — Generalized Topological Poincaré Theorem in dimensions `n ≥ 5` [Smale 1961; Newman 1966]

**Main declarations**

- **Alexander radial coning & twisted spheres (under standard Lean axioms)**: `PaperLib.Topology.Manifold.radialConeHomeomorph`, `PaperLib.Topology.Manifold.twistedSphereRel`, `PaperLib.Topology.Manifold.twistedSphereSetoid`, `PaperLib.Topology.Manifold.TwistedSphere`, `PaperLib.Topology.Manifold.TwistedSphere.mk`, `PaperLib.Topology.Manifold.TwistedSphere.equivUntwisted`, `PaperLib.Topology.Manifold.TwistedSphere.untwistedHomeomorphSphere`, `PaperLib.Topology.Manifold.twistedSphereHomeomorphSphere`, `PaperLib.Topology.Manifold.twistedSphere_homeomorph_sphere`.
- **Whitehead vanishing & homotopy-sphere helpers (under standard Lean axioms)**: `PaperLib.Topology.Manifold.subsingleton_whiteheadGroup_fundamentalGroup_of_simplyConnectedSpace`, `PaperLib.Topology.Manifold.simplyConnectedSpace_of_retract`, `PaperLib.Topology.Manifold.simplyConnectedSpace_of_homotopyEquiv_sphere`, `PaperLib.Topology.Manifold.integralCohomologyLinearEquivOfHomotopyEquiv`, `PaperLib.Topology.Manifold.subsingleton_integralCohomology_two_of_homotopyEquiv_sphere_four`.
- **Base-case (under standard Lean axioms) witnesses & hypothesis-sharpness counterexamples**: `PaperLib.Topology.Manifold.nonempty_homeomorph_sphere_self`, `PaperLib.Topology.Manifold.nonempty_homotopyEquiv_sphere_self`, `PaperLib.Topology.Manifold.isEmpty_homeomorph_euclideanSpace_sphere`, `PaperLib.Topology.Manifold.isEmpty_homeomorph_bool_prod_sphere`, `PaperLib.Topology.Manifold.not_simplyConnectedSpace_circle_prod`, `PaperLib.Topology.Manifold.isEmpty_homotopyEquiv_circle_prod_sphere_sphere`, `PaperLib.Topology.Manifold.isEmpty_homeomorph_circle_prod_sphere_sphere`.
- **Canonical `megatheorem` pillar**: `PaperLib.Topology.Manifold.smale_newman_poincare_homeomorph`.
- **`@[megatheorem_corollary]` consequences**: `PaperLib.Topology.Manifold.smale_newman_poincare_nonempty_homeomorph_between`, `PaperLib.Topology.Manifold.topological_poincare_all_dim_ge_three`, `PaperLib.Topology.Manifold.topological_poincare_all_dim_ge_three_between`.

**Literature-linked results**

- *theorem, exact match* — Smale-Stallings-Zeeman-Newman high-dimensional topological Poincaré megatheorem (n ≥ 5): every closed topological n-manifold homotopy equivalent to Sⁿ is homeomorphic to Sⁿ. (1 declaration; Smale 1961; Newman 1966)
- *theorem, close match* — Alexander trick homeomorphism TwistedSphere ψ ≃ₜ Sⁿ, Whitehead-group vanishing on simply connected spaces, and unified topological Poincaré classification across all dimensions n ≥ 3. (24 declarations; Smale 1961; Newman 1966)

**Sources**: [Smale 1961](https://doi.org/10.2307/1970239), *Generalized Poincaré's Conjecture in Dimensions Greater Than Four*; [Newman 1966](https://doi.org/10.2307/1970460), *The Engulfing Theorem for Topological Manifolds*; [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*; [Wall 1999](https://doi.org/10.1090/surv/069), *Surgery on Compact Manifolds*


### Homology Manifolds, Homotopy Negligibility, and Uniform Local Contractibility

`PaperLib.Topology.Manifold.HomologyManifold.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/HomologyManifold/Basic.lean) · 84 public theorems · 15 definitions · 1,234 lines

Theory (under standard Lean axioms) of homotopy negligible subsets, singular local homology interior and boundary points, homology manifolds with and without boundary, and uniform local contractibility of metric spaces and map fibers.

**Main declarations**

- `PaperLib.ContinuousMap.IsHomotopyEquiv`, `PaperLib.TopologicalSpace.IsHomotopyNegligible`, `PaperLib.TopologicalSpace.isHomotopyNegligible_empty`, `PaperLib.TopologicalSpace.IsHomotopyNegligible.inter_open`, `PaperLib.TopologicalSpace.isHomotopyNegligible_singleton_zero_Ici`, `PaperLib.TopologicalSpace.not_isHomotopyNegligible_singleton_zero_real`.
- `PaperLib.TopologicalSpace.IsHomologyInteriorPoint`, `PaperLib.TopologicalSpace.IsHomologyBoundaryPoint`, `PaperLib.TopologicalSpace.homologyBoundary`, `PaperLib.TopologicalSpace.IsHomologyManifold`, `PaperLib.TopologicalSpace.IsHomologyManifoldWithBoundary`, `PaperLib.TopologicalSpace.IsHomologicallyLocallyConnected`, `PaperLib.TopologicalSpace.isHomologyManifold_of_chartedSpace`, `PaperLib.TopologicalSpace.homologyBoundary_eq_boundary_of_chartedSpace_euclideanHalfSpace`, `PaperLib.TopologicalSpace.isHomologyManifoldWithBoundary_of_chartedSpace_euclideanHalfSpace`.
- `PaperLib.Metric.IsContractibilityFunction`, `PaperLib.Metric.IsNullhomotopicIn`, `PaperLib.Metric.IsUniformlyLocallyContractibleWith`, `PaperLib.Metric.HasUniformlyLocallyContractibleFibers`, `PaperLib.Metric.isUniformlyLocallyContractibleWith_id_of_isCATZeroSpace`, `PaperLib.Metric.hasUniformlyLocallyContractibleFibers_iff_uniform_of_compact`.

**Literature-linked results**

- *theorem, exact match* — Boundary-empty characterization of homology manifolds without boundary, singleton homotopy negligibility implies homology boundary point, topological invariance, and compactness equivalence for uniformly locally contractible fibers. (4 declarations; Bredon 1997; Daverman 2007)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Daverman 2007](https://doi.org/10.1090/chel/362), *Decompositions of Manifolds*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Toruńczyk 1978](https://doi.org/10.4064/fm-101-2-93-110), *Concerning locally homotopy negligible sets and characterization of l_2-manifolds*


### Local Cohomological Criterion for Integral Homology Manifolds

`PaperLib.Topology.Manifold.HomologyManifold.LocalCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/HomologyManifold/LocalCohomology.lean) · 4 public theorems · 4 definitions · 410 lines

This module proves, under standard Lean axioms, a general local cohomological criterion for boundaryless integral homology `d`-manifolds (`PaperLib.TopologicalSpace.IsHomologyManifold d X`) for arbitrary dimension `d : ℕ`.

**Main results**

- `PaperLib.TopologicalSpace.isHomologyInteriorPoint_of_local_singularCohomology`: pointwise local cohomological criterion for a homology `d`-manifold interior point in a `T₁` space.
- `PaperLib.TopologicalSpace.isHomologyManifold_of_local_singularCohomology`: global local cohomological criterion for a boundaryless homology `d`-manifold on a locally compact Hausdorff space of finite covering dimension.
- `PaperLib.TopologicalSpace.isHomologyManifold_of_local_singularCohomology_euclideanSpace`: ball-neighborhood corollary for relatively closed subsets of open sets in `ℝ^m`.
- `PaperLib.TopologicalSpace.isHomologyManifold_of_local_singularCohomology_complexEuclideanSpace`: ball-neighborhood corollary for relatively closed subsets of open sets in `ℂ^m`.

**Literature-linked results**

- *theorem, exact match* — Pointwise and global local cohomological criteria for integral homology d-manifolds, and Euclidean/complex-Euclidean ball-neighborhood corollaries. (4 declarations; Bredon 1997; Daverman 2007; Dold 1995)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Daverman 2007](https://doi.org/10.1090/chel/362), *Decompositions of Manifolds*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*


### Koshino's Theorem on Uniformly Continuous Representatives in $L^p$

`PaperLib.Topology.Manifold.KoshinoUniformContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/KoshinoUniformContinuous.lean) · 7 public theorems · 0 definitions · 224 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module declares the canonical missing-pillar megatheorem `PaperLib.TopologicalSpace.koshino_unifContLp_homeomorph` (Koshino, 2020, *Topology Appl.* 282, 107303), establishing that on any separable locally compact Borel-regular metric measure space $(X, d, \mu)$ whose set of atoms $\{x \in X \mid \mu(\{x\}) \neq 0\}$ is not dense in $X$, and for any finite exponent $1 \le p < \infty$, the subspace $\mathrm{UC}(X)$ (`PaperLib.MeasureTheory.unifContLpSet μ p`) of $L^p(X, \mu)$ classes admitting a uniformly continuous representative is homeomorphic to the countable power $(\ell_2^f)^{\mathbb{N}}$ (`ℕ → ↥(TauCeti.finiteSupportL2 ℝ)`), together with joint-hypothesis witnesses, hypothesis-sharpness counterexamples under standard Lean axioms, and convenience corollaries:

1. **Joint-hypothesis witnesses and hypothesis-sharpness counterexamples (under standard Lean axioms)**: `PaperLib.TopologicalSpace.koshino_unifContLp_real_hypotheses` verifies all hypotheses jointly on $(\mathbb{R}, \mathrm{volume})$; `PaperLib.TopologicalSpace.not_nonempty_unifContLpSet_homeomorph_top` and `PaperLib.TopologicalSpace.not_nonempty_unifContLpSet_homeomorph_real_top` prove sharpness of $p \neq \infty$ at $p = \infty$; and `PaperLib.TopologicalSpace.int_count_koshino_hypotheses` with `PaperLib.TopologicalSpace.not_nonempty_unifContLpSet_homeomorph_int_count` prove sharpness of the atom-non-density hypothesis `¬ Dense {x | μ {x} ≠ 0}` on $(\mathbb{Z}, \mathrm{count})$;
2. **Universe-polymorphic megatheorem and `@[megatheorem_corollary]` interfaces**: `PaperLib.TopologicalSpace.koshino_unifContLp_homeomorph` in arbitrary universe `Type u`, `PaperLib.TopologicalSpace.nonempty_unifContLpSet_homeomorph` with implicit space/measure/exponent binders, and `PaperLib.TopologicalSpace.nonempty_unifContLpSet_homeomorph_real` on $(\mathbb{R}, \mathrm{volume})$.

**Megatheorems (literature results taken as axioms)**

- `koshino_unifContLp_homeomorph` — Koshino's Theorem on Uniformly Continuous Functions in $L^p$ [Koshino 2020; Cauty 1991]

**Main declarations**

- `PaperLib.TopologicalSpace.koshino_unifContLp_real_hypotheses`: verification (under standard Lean axioms) of all hypotheses on $(\mathbb{R}, \mathrm{volume})$.
- `PaperLib.TopologicalSpace.not_nonempty_unifContLpSet_homeomorph_top`, `PaperLib.TopologicalSpace.not_nonempty_unifContLpSet_homeomorph_real_top`: sharpness (under standard Lean axioms) of $p \neq \infty$ showing $\mathrm{UC}(X) \not\simeq_t (\ell_2^f)^{\mathbb{N}}$ in $L^\infty$.
- `PaperLib.TopologicalSpace.int_count_koshino_hypotheses`, `PaperLib.TopologicalSpace.not_nonempty_unifContLpSet_homeomorph_int_count`: sharpness (under standard Lean axioms) of `¬ Dense {x | μ {x} ≠ 0}` on $(\mathbb{Z}, \mathrm{count})$ for every $1 \le p \le \infty$.
- `PaperLib.TopologicalSpace.koshino_unifContLp_homeomorph`: canonical universe-polymorphic (`Type u`) missing-pillar megatheorem establishing $\mathrm{UC}(X) \simeq_t (\ell_2^f)^{\mathbb{N}}$.
- `PaperLib.TopologicalSpace.nonempty_unifContLpSet_homeomorph`, `PaperLib.TopologicalSpace.nonempty_unifContLpSet_homeomorph_real`: implicit-binder (`Type u`) and $(\mathbb{R}, \mathrm{volume})$ `@[megatheorem_corollary]` consequences.

**Literature-linked results**

- *theorem, exact match* — Axiomatized megatheorem stating Koshino's (2020) theorem (generalizing Cauty 1991) that the subspace of L^p classes admitting a uniformly continuous representative is homeomorphic to (ℓ_2^f)^ℕ. (1 declaration; Koshino 2020; Cauty 1991)
- *theorem, exact match* — Specialization of Koshino's theorem to ℝ with Lebesgue measure and sharpness counterexamples at p = ∞ and purely atomic (ℤ, count). (7 declarations; Koshino 2020)

**Sources**: [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Koshino 2020](https://doi.org/10.1016/j.topol.2020.107303), *The space consisting of uniformly continuous functions on a metric measure space with the L^p norm*; [Cauty 1991](https://doi.org/10.4064/fm-139-1-23-36), *Les fonctions continues et les fonctions intégrables au sens de Riemann comme sous-espaces de L^1*


### Chart Local Orientations, Singular Cap-Cup-Intersection Algebra, and Poincaré Symmetry

`PaperLib.Topology.Manifold.LocalOrientPoincareInterop.ChartLocalOrientationPoincareCapBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/LocalOrientPoincareInterop/ChartLocalOrientationPoincareCapBridge.lean) · 74 public theorems · 8 definitions · 866 lines

Bridges local homological orientations (`TauCeti.LocalOrientation`, `TauCeti.localOrientationOfChart`, `TauCeti.localOrientationOfZeroDimChart`) with singular cap-product Poincaré duality (`TopCat.singularCapWith`, `TopCat.singularIntersectionPairing`, `TopologicalSpace.IsPoincareDualitySpace`, `TopologicalSpace.poincareCapEquiv`, `AlgebraicTopology.truncatedEulerChar`). All proofs use standard Lean axioms only.

**Public declarations** (extracted from source; the module docstring lists none)

`localOrientation_map_comp_simp`, `localOrientation_map_symm_cancel`, `localOrientation_symm_map_cancel`, `localOrientationMapEquiv`, `localOrientationMapEquiv_apply`, `localOrientationMapEquiv_symm`, `localOrientationMapEquiv_symm_apply`, `localOrientationMapEquiv_apply_symm`, `localOrientationMapEquiv_neg`, `localOrientationMapEquiv_refl`, `localOrientationMapEquiv_trans`, `homeomorphComplPairIso`, `homeomorphComplPairIso_refl`, `homeomorphComplPairIso_trans`, `localOrientationHomeomorphEquiv`, `localOrientationHomeomorphEquiv_apply`, `localOrientationHomeomorphEquiv_neg`, `localOrientationHomeomorphEquiv_refl`, `localOrientationHomeomorphEquiv_trans`, `localOrientationHomeomorphEquiv_symm_eq_mapEquiv`, `localOrientationHomeomorphEquiv_coe_val`, `localOrientationOfChart_eq_or_eq_neg`, `localOrientationOfChart_pair_eq_or_eq_neg`, `localOrientationOfZeroDimChart_eq_or_eq_neg`, `localOrientationOfChart_neg_ne`, `localOrientationOfZeroDimChart_neg_ne`, `localOrientation_neg_ne_of_chart`, `nat_card_localOrientation_of_chart`, `nat_card_localOrientation_of_zero_dim_chart`, `subsingleton_localOrientation_of_chart_ne`, `nat_card_localOrientation_of_chart_ne`, `euclideanPunctured_localOrient_witness`, `euclideanSpace_succ_localOrient_witness`, `zeroDimEuclidean_localOrient_witness`, `punit_localOrient_witness`, `singularCapWith_apply_eq_singularCap`, `singularCapWith_neg`, `singularCapWith_bijective_neg_iff`, `singularIntersectionPairing_zero`, `singularIntersectionPairing_neg` …

**Literature-linked results**

- *theorem, exact match* — Homeomorphism naturality of chart local orientations, cap-cup associativity and graded intersection symmetry on Poincare duality spaces, compatibility of fundamental-class pushforwards with Poincare duality, and alternating Betti-sum Euler characteristic identities. (74 declarations; Hatcher 2002; Bredon 1993; Spanier 1981)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Two-Arc Overlap Dichotomy for Open Embeddings of the Real Line

`PaperLib.Topology.Manifold.OneManifold.ArcGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/OneManifold/ArcGluing.lean) · 1 public theorems · 1 definitions · 1,054 lines

Under standard Lean axioms, this module exposes the two-arc overlap dichotomy used in the topological classification of connected `1`-manifolds: if `e₁, e₂ : ℝ → M` are open embeddings into a Hausdorff space `M` with nonempty overlap `Set.range e₁ ∩ Set.range e₂`, then their union `Set.range e₁ ∪ Set.range e₂` is either the range of a single open embedding `ℝ → M` or homeomorphic to `Circle`.

**Main declarations**

- `PaperLib.TopologicalSpace.two_openArc_union_dichotomy`: overlapping open embeddings `ℝ → M` into a Hausdorff space have union equal either to the range of an open embedding `ℝ → M` or homeomorphic to `Circle`.

**Literature-linked results**

- *theorem, exact match* — Proves Gale's two-arc gluing dichotomy: the union of two overlapping open embeddings R -> M into a Hausdorff space M is either the range of a single open embedding R -> M or homeomorphic to the circle S^1. (1 declaration; Gale 1987; Lee 2011)

**Sources**: [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; Munkres 2000, *Topology*; [Gale 1987](https://doi.org/10.1080/00029890.1987.12000613), *The Classification of 1-Manifolds: A Take-Home Exam*


### Local Topology, Boundary Discreteness, and Interior Connectedness of One-Manifolds

`PaperLib.Topology.Manifold.OneManifold.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/OneManifold/Basic.lean) · 25 public theorems · 3 definitions · 618 lines

Under standard Lean axioms, this module develops the foundational point-set topology of one-dimensional topological manifolds with boundary modelled on `EuclideanHalfSpace 1` and boundaryless one-dimensional manifolds modelled on a one-dimensional real normed space `E`:

1. **Boundary neighborhoods and half-open intervals**: every boundary point `x ∈ (𝓡∂ 1).boundary M` has arbitrarily small open neighborhoods `V` homeomorphic to `[0, 1)` sending `0` to `x`. In particular, `V` and `V \ {x}` are connected, and `V \ {x}` is open in `M` and homeomorphic to `(0, 1)` and `ℝ` (without assuming `T1Space M`).
2. **Interior neighborhoods and openness**: every interior point `x ∉ (𝓡∂ 1).boundary M` lies in arbitrarily small open embeddings `ℝ → M` avoiding `(𝓡∂ 1).boundary M`. Consequently, `((𝓡∂ 1).boundary M)ᶜ` (equivalently `(𝓡∂ 1).interior M`) is open in `M`, `(𝓡∂ 1).boundary M` is closed and discrete in `M`, and `((𝓡∂ 1).boundary M)ᶜ` is covered by open arcs and carries a boundaryless `1`-manifold atlas.
3. **Connectedness and density of the interior**: when `M` is preconnected, `((𝓡∂ 1).boundary M)ᶜ` is preconnected; when `M` is nonempty, `((𝓡∂ 1).boundary M)ᶜ` is nonempty; when `M` is connected, `((𝓡∂ 1).boundary M)ᶜ` (and `(𝓡∂ 1).interior M`) is connected, and `((𝓡∂ 1).boundary M)ᶜ` is dense in every charted `EuclideanHalfSpace 1` space.
4. **Open-arc characterization of empty boundary and one-dimensional normed models**: every manifold modelled on a real normed space `E` with `Module.finrank ℝ E = 1` admits arbitrarily small open embeddings `ℝ → M` around each point, and for `[ChartedSpace (EuclideanHalfSpace 1) M]`, a point lies outside `(𝓡∂ 1).boundary M` if and only if it lies in the range of an open embedding `ℝ → M`.

**Main declarations**

- `PaperLib.TopologicalSpace.isConnected_of_homeomorph_Ico`, `PaperLib.TopologicalSpace.isConnected_sdiff_singleton_of_homeomorph_Ico`, `PaperLib.TopologicalSpace.isOpen_sdiff_singleton_of_homeomorph_Ico`, `PaperLib.TopologicalSpace.exists_isOpenEmbedding_real_of_homeomorph_Ico`, `PaperLib.TopologicalSpace.nonempty_homeomorph_Ioo_sdiff_singleton_of_homeomorph_Ico`: openness, connectedness, and `(0, 1)` / `ℝ` parametrizations of `[0, 1)`-neighborhoods punctured at `0`.
- `PaperLib.TopologicalSpace.exists_isOpenEmbedding_real_of_finrank_one`: arbitrarily small open embeddings `ℝ → M` around each point of a manifold modelled on `E` with `Module.finrank ℝ E = 1`.
- `PaperLib.ModelWithCorners.exists_open_homeomorph_Ico_of_mem_boundary`, `PaperLib.ModelWithCorners.exists_open_isConnected_sdiff_singleton_of_mem_boundary`: arbitrarily small open neighborhoods of boundary points homeomorphic to `[0, 1)` with connected punctured complements.
- `PaperLib.ModelWithCorners.exists_isOpenEmbedding_real_of_notMem_boundary`: arbitrarily small open embeddings `ℝ → M` around interior points, avoiding the boundary.
- `PaperLib.ModelWithCorners.isOpen_compl_boundary_euclideanHalfSpace_one`, `PaperLib.ModelWithCorners.isOpen_interior_euclideanHalfSpace_one`, `PaperLib.ModelWithCorners.isClosed_boundary_euclideanHalfSpace_one`, `PaperLib.ModelWithCorners.isDiscrete_boundary_euclideanHalfSpace_one`: openness of the interior and closedness and discreteness of the boundary.
- `PaperLib.ModelWithCorners.isPreconnected_compl_boundary_euclideanHalfSpace_one`, `PaperLib.ModelWithCorners.nonempty_compl_boundary_euclideanHalfSpace_one`, `PaperLib.ModelWithCorners.isConnected_compl_boundary_euclideanHalfSpace_one`, `PaperLib.ModelWithCorners.isConnected_interior_euclideanHalfSpace_one`, `PaperLib.ModelWithCorners.instConnectedSpaceComplBoundary`, `PaperLib.ModelWithCorners.dense_compl_boundary_euclideanHalfSpace_one`, `PaperLib.ModelWithCorners.dense_interior_euclideanHalfSpace_one`: connectedness and density of the interior.
- `PaperLib.ModelWithCorners.isOpenEmbedding_val_compl_boundary`, `PaperLib.ModelWithCorners.exists_isOpenEmbedding_real_compl_boundary`, `PaperLib.ModelWithCorners.nonempty_chartedSpace_euclideanSpace_one_compl_boundary`: interior inclusion, open-arc cover, and boundaryless `1`-manifold atlas on `((𝓡∂ 1).boundary M)ᶜ`.
- `PaperLib.TopologicalSpace.open_arc_covered_of_boundary_empty`, `PaperLib.ModelWithCorners.notMem_boundary_iff_exists_isOpenEmbedding_real`, `PaperLib.ModelWithCorners.boundary_eq_empty_iff_open_arc_covered`: equivalence between empty boundary and covering by open embeddings `ℝ → M`.

**Literature-linked results**

- *theorem, close match* — Establishes half-open boundary neighborhoods and open-arc interior neighborhoods on 1-manifolds with boundary, proving that the boundary is closed and discrete while the interior is open, dense, and connected when M is connected. (8 declarations; Lee 2011; Lee 2012; Munkres 2000)

**Sources**: [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; Munkres 2000, *Topology*


### Topological Classification of Connected One-Manifolds with Boundary

`PaperLib.Topology.Manifold.OneManifold.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/OneManifold/Classification.lean) · 12 public theorems · 5 definitions · 940 lines

Under standard Lean axioms, this module classifies connected, Hausdorff, second-countable one-dimensional manifolds modelled on `EuclideanHalfSpace 1`: the boundary is finite of cardinality `≤ 2`, and `M` is homeomorphic to `Circle`, `Set.Icc 0 1`, `Set.Ico 0 1`, or `Set.Ioo 0 1`, determined by compactness and boundary cardinality, with concrete witnesses and pairwise non-homeomorphism.

**Main declarations**

- `PaperLib.ModelWithCorners.finite_boundary_euclideanHalfSpace_one_of_connected`, `PaperLib.ModelWithCorners.ncard_boundary_le_two_of_connected`, `PaperLib.ModelWithCorners.homeomorph_of_connected_oneManifold`, `PaperLib.ModelWithCorners.homeomorph_circle_of_connected_boundary_empty_compact`, `PaperLib.ModelWithCorners.homeomorph_Ioo_of_connected_boundary_empty_noncompact`, `PaperLib.ModelWithCorners.homeomorph_Ico_of_connected_ncard_boundary_eq_one`, `PaperLib.ModelWithCorners.homeomorph_Icc_of_connected_ncard_boundary_eq_two`, `PaperLib.ModelWithCorners.exists_chartedSpace_circle_boundary_empty`, `PaperLib.ModelWithCorners.exists_chartedSpace_Ioo_boundary_empty`, `PaperLib.ModelWithCorners.exists_chartedSpace_Ico_ncard_boundary_eq_one`, `PaperLib.ModelWithCorners.ncard_boundary_Icc_zero_one_eq_two`, `PaperLib.ModelWithCorners.pairwise_not_homeomorph_oneManifold_models`.

**Literature-linked results**

- *theorem, exact match* — Proves that every connected Hausdorff second-countable 1-manifold with boundary has at most two boundary points and is homeomorphic to S^1, (0,1), [0,1), or [0,1], with all four models pairwise non-homeomorphic. (8 declarations; Gale 1987; Lee 2011; Lee 2012)

**Sources**: [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; Munkres 2000, *Topology*; [Gale 1987](https://doi.org/10.1080/00029890.1987.12000613), *The Classification of 1-Manifolds: A Take-Home Exam*


### Classification of Noncompact Connected Boundaryless One-Manifolds

`PaperLib.Topology.Manifold.OneManifold.NoncompactLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/OneManifold/NoncompactLine.lean) · 10 public theorems · 8 definitions · 618 lines

Under standard Lean axioms, this module classifies noncompact connected boundaryless one-dimensional topological manifolds:

1. **Order-connected open subsets of `ℝ` and open-interval chart extension**: every nonempty open order-connected `V ⊆ ℝ` is homeomorphic to `ℝ`, and an open embedding `Set.Ioo a b → M` into an open arc `g : ℝ → M` extends onto `Set.range g`.
2. **Noncompact connected boundaryless `1`-manifolds**: every noncompact, connected, Hausdorff, second-countable space covered by open embeddings `ℝ → M` is homeomorphic to `ℝ` and `(0, 1)`, yielding the compact/noncompact dichotomy (`Circle` vs `ℝ`).

**Main declarations**

- `PaperLib.TopologicalSpace.homeomorphIooReal`, `PaperLib.TopologicalSpace.nonempty_homeomorph_real_of_isOpen_ordConnected`, `PaperLib.TopologicalSpace.exists_open_extension_of_openEmbedding_Ioo`, `PaperLib.TopologicalSpace.homeomorph_real_of_noncompact_connected_openArcCover`, `PaperLib.TopologicalSpace.homeomorph_Ioo_of_noncompact_connected_openArcCover`, `PaperLib.TopologicalSpace.homeomorph_real_of_noncompact_connected_finrank_one`, `PaperLib.TopologicalSpace.homeomorph_real_of_noncompact_connected_chart_real`, `PaperLib.TopologicalSpace.homeomorph_real_of_noncompact_connected_oneManifold`, `PaperLib.TopologicalSpace.connected_openArcCover_dichotomy`, `PaperLib.TopologicalSpace.connected_finrank_one_dichotomy`, `PaperLib.TopologicalSpace.connected_boundaryless_oneManifold_dichotomy`.

**Literature-linked results**

- *theorem, exact match* — Proves that every noncompact connected Hausdorff second-countable boundaryless 1-manifold is homeomorphic to R, yielding the S^1 vs R dichotomy for connected boundaryless 1-manifolds. (5 declarations; Gale 1987; Lee 2011)

**Sources**: [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; Munkres 2000, *Topology*; [Gale 1987](https://doi.org/10.1080/00029890.1987.12000613), *The Classification of 1-Manifolds: A Take-Home Exam*


### Perelman's Geometrization Theorem and Three-Dimensional Poincaré Theorems

`PaperLib.Topology.Manifold.PerelmanGeometrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/PerelmanGeometrization.lean) · 31 public theorems · 3 definitions · 1,470 lines

Flags: 12 results depend on megatheorems

Derived `@[megatheorem_corollary]` proof of Perelman's geometrization theorem for closed orientable irreducible smooth 3-manifolds (`PaperLib.Topology.Manifold.perelman_geometrization`, i.e. `TauCeti.GeometrizationConjecture`, Kirby Problem 3.45) from the canonical published Thurston–Perelman geometrization theorem `PaperLib.Topology.Manifold.thurston_perelman_geometrization` (declared in `PaperLib.Topology.Manifold.Ellipticization`), together with:

1. Unmarked (under standard Lean axioms) base-case witnesses and hypothesis-sharpness counterexamples:
- `S³` self-homeomorphism, self-diffeomorphism, smoothability, homology-sphere structure, and the trivial lens space `L(1; 1, 1) ≃ₜ S³`;
- empty geometric torus decompositions for connected Seifert-fibered smooth 3-manifolds, including concrete smooth `ℝ³`-modelled structures on the 3-torus `T³ = (S¹ × S¹) × S¹` and `S² × S¹`;
- sharpness counterexamples refuting homeomorphism/diffeomorphism to `S³` when simple connectivity is dropped (`PoincareHomologySphere`, `LensSpace m ℓ` for `m ≥ 2`), when compactness is dropped (`ℝ³`, `PuncturedNormed ℝ³`), or when connectedness is dropped (`Bool × S³`), plus failure of atoroidality on `T³`.
2. Tagged `@[megatheorem_corollary]` consequences:
- Perelman's geometrization theorem (`perelman_geometrization`), proved from `thurston_perelman_geometrization` via the Hopf Seifert fibration on `S³`, Alexander-type ball recognition of connected-sum necks in irreducible 3-manifolds, and smooth `S³` absorption;
- topological and smooth 3-dimensional Poincaré theorems (`perelman_poincare_homeomorph` and `perelman_poincare_diffeomorph`), smoothability, spherical geometric structure, $R$-homology $3$-sphere property, and pairwise homeomorphism / diffeomorphism of closed simply connected 3-manifolds;
- geometric torus decompositions of closed orientable irreducible smooth 3-manifolds;
- the Perelman–Thurston hyperbolization dichotomy for closed orientable irreducible atoroidal smooth 3-manifolds (`IsSeifertFibered M ∨ IsHyperbolic M`).

**Main declarations**

- All public declarations live in `namespace PaperLib.Topology.Manifold`:
- **Base-case witnesses & helper bridges (under standard Lean axioms)**: `nonempty_homeomorph_sphere_three_self`, `nonempty_diffeomorph_sphere_three_self`, `nonempty_homeomorph_lensSpace_one_sphere_three`, `isSmoothable_sphere_three`, `isHomologySphere_sphere_three`, `isHyperbolic_of_diffeomorph_compactSpace`, `exists_smooth_structure_prod_euclidean`, `exists_isGeometricTorusDecomposition_of_isSeifertFibered`, `exists_isGeometricTorusDecomposition_of_homeomorph_torus_three`, `exists_isGeometricTorusDecomposition_of_homeomorph_sphereTwo_prod_circle`, `exists_smooth_structure_torus_three_isGeometricTorusDecomposition`, `exists_smooth_structure_sphereTwo_prod_circle_isGeometricTorusDecomposition`.
- **Hypothesis-sharpness counterexamples (under standard Lean axioms)**: `isEmpty_diffeomorph_poincareHomologySphere_sphere_three`, `isEmpty_diffeomorph_lensSpace_sphere_three`, `isEmpty_diffeomorph_euclideanSpace_three_sphere_three`, `simplyConnectedSpace_puncturedEuclidean_three`, `isEmpty_diffeomorph_puncturedEuclidean_three_sphere_three`, `isSmoothable_bool_prod_sphere_three`, `isEmpty_diffeomorph_bool_prod_sphere_three`, `not_isAtoroidal_torus_three`.
- **`@[megatheorem_corollary]` consequences**: `perelman_geometrization`, `perelman_poincare_homeomorph`, `perelman_poincare_diffeomorph`, `perelman_poincare_homeomorph_of_isClosedConnectedThreeManifold`, `perelman_poincare_smoothable`, `perelman_poincare_hasGeometricStructure_spherical`, `perelman_poincare_isHomologySphere`, `perelman_poincare_nonempty_homeomorph_between`, `perelman_poincare_nonempty_diffeomorph_between`, `perelman_geometrization_exists_isGeometricTorusDecomposition`, `perelman_geometrization_closed_orientable_atoroidal_or_seifert`.

**Literature-linked results**

- *theorem, exact match* — Perelman's geometrization theorem for irreducible 3-manifolds, formally proved as a corollary of PaperLib.Topology.Manifold.thurston_perelman_geometrization: every closed orientable irreducible smooth 3-manifold admits a geometric torus decomposition into Seifert-fibered and finite-volume hyperbolic pieces. (1 declaration; Kleiner & Lott 2008; Cao & Zhu 2006)
- *theorem, close match* — Topological and smooth 3-dimensional Poincaré corollaries, Seifert/hyperbolic atoroidal dichotomy, trivial torus decompositions on Seifert-fibered 3-manifolds, and Poincaré-sphere/lens-space/noncompact sharpness witnesses. (30 declarations; Kleiner & Lott 2008; Cao & Zhu 2006)

**Sources**: [Kleiner & Lott 2008](https://doi.org/10.2140/gt.2008.12.2587), *Notes on Perelman's papers*; [Cao & Zhu 2006](https://doi.org/10.4310/ajm.2006.v10.n2.a2), *A complete proof of the Poincaré and geometrization conjectures — application of the Hamilton–Perelman theory of the Ricci flow*; Morgan & Tian 2007, *Ricci Flow and the Poincaré Conjecture*; Morgan & Tian 2014, *The Geometrization Conjecture*


### Closed Orientable 3-Manifold Topological $h$-Cobordism Rigidity (Turaev--Perelman)

`PaperLib.Topology.Manifold.Stabilization.CobordismRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/Stabilization/CobordismRigidity.lean) · 8 public theorems · 0 definitions · 281 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module provides standard Lean axioms low-dimensional base cases (`n ≤ 1`), standard Lean axioms topological $h$-cobordism invariance under homeomorphisms, standard Lean axioms `[Nontrivial]` hypothesis-sharpness counterexamples, and the canonical missing-pillar `megatheorem` for Turaev--Perelman closed orientable `3`-manifold topological $h$-cobordism rigidity (`ClosedOrientableHCobordismRigidity 3`), together with `@[megatheorem_corollary]` consequences combining Turaev--Perelman rigidity with Moise--Munkres smooth structure uniqueness and carved-region `× ℝ` cancellation.

**Megatheorems (literature results taken as axioms)**

- `turaev_perelman_hcobordism_rigidity` — Turaev--Perelman closed orientable `3`-manifold topological $h$-cobordism rigidity [Perelman 2003; Kleiner & Lott 2008; Aschenbrenner, Friedl & Wilton 2015; Scott 1983]

**Main results**

- **Unmarked base cases (under standard Lean axioms) & hypothesis-sharpness counterexamples**:
- `PaperLib.Topology.Manifold.closedOrientableHCobordismRigidity_le_one`: unified proof (under standard Lean axioms) of `ClosedOrientableHCobordismRigidity.{u} n` for `n ≤ 1`.
- `PaperLib.Topology.Manifold.areTopologicallyHCobordant_of_homeomorph_closed` and `PaperLib.Topology.Manifold.areTopologicallyHCobordant_refl_closed`: every homeomorphism between compact connected Hausdorff boundaryless topological `n`-manifolds induces a topological $h$-cobordism.
- `[Nontrivial]` sharpness counterexample (under standard Lean axioms) showing that `S¹ × S²` and `S³` are neither topologically $h$-cobordant nor homeomorphic: `PaperLib.Topology.Manifold.not_areTopologicallyHCobordant_circle_prod_sphere_two_sphere_three`
- `PaperLib.Topology.Manifold.isEmpty_homeomorph_euclideanSpace_three_sphere_three_sharpness`: `[Nontrivial]` standard Lean axioms compactness sharpness counterexample (`ℝ³` vs `S³`).
- **Canonical published `megatheorem` pillar**:
- `PaperLib.Topology.Manifold.turaev_perelman_hcobordism_rigidity`: `ClosedOrientableHCobordismRigidity.{u} 3`.
- **`@[megatheorem_corollary]` consequences**:
- `PaperLib.Topology.Manifold.nonempty_homeomorph_of_areTopologicallyHCobordant_three`
- `PaperLib.Topology.Manifold.nonempty_diffeomorph_of_areTopologicallyHCobordant_three`
- Smooth `× ℝ` cancellation: `PaperLib.Topology.Manifold.nonempty_diffeomorph_of_homeomorph_prod_real_closed_orientable_three`

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Turaev--Perelman closed orientable 3-manifold topological h-cobordism rigidity: any two closed, connected, orientable, Hausdorff, second-countable smooth 3-manifolds without boundary that are topologically h-cobordant are homeomorphic. (1 declaration; Perelman 2003; Kleiner & Lott 2008; Aschenbrenner, Friedl & Wilton 2015; Scott 1983)
- *theorem, exact match* — Unconditional topological h-cobordism rigidity in dimensions n &lt;= 1, non-cobordance of S^1 x S^2 and S^3, smooth diffeomorphism of topologically h-cobordant closed orientable smooth 3-manifolds, and diffeomorphism M ~= N from M x R ~=_{top} N x R. (8 declarations; Perelman 2003; Kleiner & Lott 2008; Aschenbrenner, Friedl & Wilton 2015; Moise 1952)

**Sources**: [Aschenbrenner, Friedl & Wilton 2015](https://doi.org/10.4171/154), *3-Manifold Groups*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*; [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Perelman 2003](https://doi.org/10.48550/arxiv.math/0303109), *Ricci flow with surgery on three-manifolds*; [Kleiner & Lott 2008](https://doi.org/10.2140/gt.2008.12.2587), *Notes on Perelman's papers*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The geometries of 3-manifolds*; [Moise 1952](https://doi.org/10.2307/1969769), *Affine Structures in 3-Manifolds: V. The Triangulation Theorem and Hauptvermutung*; [Munkres 1960](https://doi.org/10.2307/1970228), *Obstructions to the Smoothing of Piecewise-Differentiable Homeomorphisms*


### Topological $h$-Cobordism Rigidity, Schoenflies, and Geometric 3-Manifold Rigidity

`PaperLib.Topology.Manifold.Stabilization.ThreeManifolds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/Stabilization/ThreeManifolds.lean) · 17 public theorems · 3 definitions · 532 lines

Flags: 7 results depend on megatheorems

This module re-exports `PaperLib.Topology.ManifoldStabilization.SmoothUniqueness` and develops reusable (under standard Lean axioms) product diffeomorphism upgrade, product homotopy cancellation, topological $h$-cobordism rigidity, and generalized Schoenflies infrastructure, together with `@[megatheorem_corollary]` geometric `3`-manifold rigidity results underlying the smooth classification of products `M × ℝ`:

1. **Product diffeomorphism upgrade, homotopy cancellation, and $h$-cobordism rigidity**:
- Smooth product upgrade `PaperLib.Topology.Manifold.diffeomorphProdRealOfDiffeomorph`, connected `1`-manifold stabilization `PaperLib.Topology.Manifold.diffeomorph_prod_real_of_homeomorph_connected_one`, and product homotopy cancellation `PaperLib.Topology.Manifold.homotopyEquivOfHomeomorphProdReal` (`M × ℝ ≃ₜ N × ℝ ⇒ M ≃ₕ N`).
- `PaperLib.Topology.Manifold.ClosedOrientableHCobordismRigidity`: the proposition that topologically $h$-cobordant closed connected orientable smooth `n`-manifolds are homeomorphic (Turaev 1988 + Perelman in dimension `3`), proved unconditionally under standard Lean axioms for `n = 0` and `n = 1`.
2. **`3`-dimensional Schoenflies sphere-bounds-a-ball**:
- Homeomorphism invariance of `TauCeti.IsSphereBoundsBall` (`PaperLib.Topology.Manifold.isSphereBoundsBall_iff_three_manifolds`) and proofs (under standard Lean axioms) that every closed locally flat embedded `2`-sphere bounds a closed embedded `3`-ball in `S³` (`PaperLib.Topology.Manifold.isSphereBoundsBall_sphere_three`) and in `ℝ³` (`PaperLib.Topology.Manifold.isSphereBoundsBall_euclideanSpace_three`) via Brown's bicollaring and generalized Schoenflies theorems.
3. **`@[megatheorem_corollary]` Kneser–JSJ–Perelman decompositions and simply connected rigidity**:
- Combined Kneser prime decomposition (`PaperLib.Topology.Manifold.kneser_prime_decomposition_closed_orientable_three`) and simultaneous JSJ + Perelman geometric torus decomposition for closed orientable irreducible smooth `3`-manifolds (`PaperLib.Topology.Manifold.jsj_and_geometrization_closed_orientable_irreducible_three`).
- Every closed simply connected Hausdorff topological `3`-manifold satisfies `TauCeti.IsSphereBoundsBall` (`PaperLib.Topology.Manifold.isSphereBoundsBall_of_simplyConnected_three`).
- Smooth rigidity of closed simply connected `3`-manifolds under homotopy equivalence (`PaperLib.Topology.Manifold.diffeomorph_of_homotopyEquiv_simplyConnected_three`) and under `ℝ`-stabilization homeomorphism (`PaperLib.Topology.Manifold.diffeomorph_of_homeomorph_prod_real_simplyConnected_three`), together with smooth standardness of homotopy `3`-spheres (`PaperLib.Topology.Manifold.diffeomorph_sphere_three_of_homotopyEquiv`).

**Main declarations**

- **Under standard Lean axioms, product stabilization, $h$-cobordism rigidity & Schoenflies**: `PaperLib.Topology.Manifold.diffeomorphProdRealOfDiffeomorph`, `PaperLib.Topology.Manifold.homotopyEquivOfHomeomorphProdReal`, `PaperLib.Topology.Manifold.diffeomorph_prod_real_of_homeomorph_connected_one`, `PaperLib.Topology.Manifold.ClosedOrientableHCobordismRigidity`, `PaperLib.Topology.Manifold.closedOrientableHCobordismRigidity_def`, `PaperLib.Topology.Manifold.closedOrientableHCobordismRigidity_iff`, `PaperLib.Topology.Manifold.closedOrientableHCobordismRigidity_zero`, `PaperLib.Topology.Manifold.closedOrientableHCobordismRigidity_one`, `PaperLib.Topology.Manifold.isSphereBoundsBall_iff_three_manifolds`, `PaperLib.Topology.Manifold.isSphereBoundsBall_sphere_three`, `PaperLib.Topology.Manifold.isSphereBoundsBall_euclideanSpace_three`.
- **`@[megatheorem_corollary]` Kneser–JSJ–Perelman & Poincaré rigidity**: `PaperLib.Topology.Manifold.kneser_prime_decomposition_closed_orientable_three`, `PaperLib.Topology.Manifold.jsj_and_geometrization_closed_orientable_irreducible_three`, `PaperLib.Topology.Manifold.isSphereBoundsBall_of_simplyConnected_three`, `PaperLib.Topology.Manifold.diffeomorph_sphere_three_of_homotopyEquiv`, `PaperLib.Topology.Manifold.diffeomorph_of_homotopyEquiv_simplyConnected_three`, `PaperLib.Topology.Manifold.diffeomorph_of_homeomorph_prod_real_simplyConnected_three`, `PaperLib.Topology.Manifold.diffeomorph_prod_real_of_homeomorph_prod_real_simplyConnected_three`.

**Literature-linked results**

- *theorem, exact match* — Locally flat 2-sphere Schoenflies theorems in S^3 and R^3 via Brown bicollaring, Kneser--Milnor prime and JSJ--Perelman geometric decompositions, and smooth standardness of closed simply connected 3-manifolds (including homotopy 3-spheres and M x R cancellation). (17 declarations; Brown 1960; Mazur 1959; Milnor 1962; Jaco & Shalen 1979)

**Sources**: [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*; [Aschenbrenner, Friedl & Wilton 2015](https://doi.org/10.4171/154), *3-Manifold Groups*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Johannson 1979](https://doi.org/10.1007/bfb0085406), *Homotopy Equivalences of 3-Manifolds with Boundaries*; [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Brown 1960](https://doi.org/10.1090/s0002-9904-1960-10400-4), *A proof of the generalized Schoenflies theorem*; [Mazur 1959](https://doi.org/10.1090/s0002-9904-1959-10274-3), *On embeddings of spheres*; [Milnor 1962](https://doi.org/10.2307/2372800), *A Unique Decomposition Theorem for 3-Manifolds*; [Jaco & Shalen 1979](https://doi.org/10.1090/memo/0220), *Seifert fibered spaces in 3-manifolds*; [Perelman 2003](https://doi.org/10.48550/arxiv.math/0303109), *Ricci flow with surgery on three-manifolds*; …


### Prime and Torus Decompositions of Three-Manifolds (Kneser and JSJ)

`PaperLib.Topology.Manifold.ThreeManifoldDecompositions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/ThreeManifoldDecompositions.lean) · 40 public theorems · 3 definitions · 1,472 lines

Flags: 13 results depend on megatheorems

Derived `@[megatheorem_corollary]` theorems for the topological prime–JSJ decomposition of closed, connected, orientable smooth `3`-manifolds—unifying Kneser's prime connected-sum decomposition (`TauCeti.KneserPrimeDecompositionTheorem`) and the Jaco–Shalen–Johannson (JSJ) torus decomposition (`TauCeti.JSJTheorem`) as corollaries of the unified prime–JSJ–Thurston-8-geometries megatheorem `PaperLib.Topology.Manifold.perelman_prime_jsj_geometrization`—together with:

1. Unmarked (under standard Lean axioms) base-case witnesses, homeomorphism transport, connected-sum structure theorems, and sharpness counterexamples:
- empty (`k = 0`) prime decomposition of `S³`, 1-factor prime decomposition of any nonempty prime smooth 3-manifold `M`, and the connected-sum unit laws `S³ ≃ S³ # S³` and `M ≃ P # S³ → M ≃ P` (`nonempty_diffeomorph_of_isConnectedSumOf_sphere`);
- sharpness of primality (`S³` and nontrivial connected sums such as `TauCeti.PoincareHomologySphere # TauCeti.PoincareHomologySphere` are not prime) and of compactness / connectedness (`ℝ³`, `Bool × S³`);
- empty (`n = 0`) JSJ decompositions for connected Seifert-fibered or atoroidal 3-manifolds (`S³`, smooth `ℝ³`-modelled `T³`, `S² × S¹`), homeomorphism invariance of `TauCeti.IsTorusDecomposition`, `TauCeti.IsJSJDecomposition`, and `PaperLib.Topology.Manifold.HasCanonicalJSJDecomposition`, peripheral-torus contrast examples (`T² × {0} ↪ T² × ℝ` vs compact `S³`, `T³`), and JSJ sharpness (`T³`, `ℝ³`);
- Brouwer Invariance-of-Domain splitting of irreducible connected sums (`isSphereBoundsBall_connectedSum_homeomorph_sphere_or`): if an irreducible smooth `3`-manifold splits as `M ≃ N₁ # N₂`, then `N₁ ≃ₜ S³` or `N₂ ≃ₜ S³`.
2. Derived `@[megatheorem_corollary]` canonical prime–JSJ decomposition: `PaperLib.Topology.Manifold.canonical_three_manifold_decomposition` (deduced from `PaperLib.Topology.Manifold.perelman_prime_jsj_geometrization`).
3. Further tagged `@[megatheorem_corollary]` consequences: `PaperLib.Topology.Manifold.kneser_prime_decomposition`, `PaperLib.Topology.Manifold.jsj_torus_decomposition` (derived via `isSphereBoundsBall_connectedSum_homeomorph_sphere_or`, Moise–Munkres smooth-structure uniqueness on `S³`, and `nonempty_diffeomorph_of_isConnectedSumOf_sphere`), existence of prime connected-sum decompositions and positive factor count for non-`S³` manifolds, plus JSJ existence, ambient-isotopy uniqueness, torus-count and homeomorphism invariance, vanishing on Seifert-fibered / atoroidal / simply connected manifolds, and combined JSJ–Perelman consequences (`TauCeti.IsGeometricTorusDecomposition`).

**Main results**

- **Definition**: `PaperLib.Topology.Manifold.HasCanonicalJSJDecomposition`.
- **Kneser prime-decomposition witnesses & sharpness (under standard Lean axioms)**: `PaperLib.Topology.Manifold.isIteratedConnectedSum_zero_sphere_three`, `PaperLib.Topology.Manifold.isIteratedConnectedSum_zero_of_diffeomorph_sphere_three`, `PaperLib.Topology.Manifold.exists_prime_decomposition_sphere_three`, `PaperLib.Topology.Manifold.isIteratedConnectedSum_one_of_isPrimeManifold`, `PaperLib.Topology.Manifold.isConnectedSumOf_sphere_three_self`, `PaperLib.Topology.Manifold.not_isPrimeManifold_sphere_three`, `PaperLib.Topology.Manifold.not_isPrimeManifold_of_isConnectedSumOf_nonSphere`, `PaperLib.Topology.Manifold.not_isPrimeManifold_connectedSum_poincareHomologySphere`, `PaperLib.Topology.Manifold.not_compactSpace_euclideanSpace_three_decomp`, `PaperLib.Topology.Manifold.not_isIteratedConnectedSum_zero_euclideanSpace_three`, `PaperLib.Topology.Manifold.not_isIteratedConnectedSum_zero_bool_prod_sphere_three`.
- **JSJ & connected-sum witnesses, transport & sharpness (under standard Lean axioms)**: `PaperLib.Topology.Manifold.isJSJDecomposition_empty_of_isSeifertFibered`, `PaperLib.Topology.Manifold.isJSJDecomposition_empty_of_isAtoroidal`, `PaperLib.Topology.Manifold.isJSJDecomposition_empty_sphere_three`, `PaperLib.Topology.Manifold.exists_smooth_structure_torus_three_isJSJDecomposition_empty`, (in `PaperLib.Topology.Manifold`: `exists_smooth_structure_sphereTwo_prod_circle_isJSJDecomposition_empty`), `PaperLib.Topology.Manifold.not_isAtoroidal_torus_three_jsj`, `PaperLib.Topology.Manifold.isAtoroidal_euclideanSpace_three_noncompact`, `PaperLib.Topology.Manifold.IsTorusDecomposition.homeomorph_comp`, `PaperLib.Topology.Manifold.IsJSJDecomposition.homeomorph_comp`, `PaperLib.Topology.Manifold.hasCanonicalJSJDecomposition_iff`, `PaperLib.Topology.Manifold.HasCanonicalJSJDecomposition.of_homeomorph`, `PaperLib.Topology.Manifold.hasCanonicalJSJDecomposition_of_isSeifertFibered_or_isAtoroidal`, `PaperLib.Topology.Manifold.exists_canonicalThreeManifoldDecomposition_sphere_three`, `PaperLib.Topology.Manifold.exists_canonicalThreeManifoldDecomposition_of_prime`, `PaperLib.Topology.Manifold.nonempty_diffeomorph_of_isConnectedSumOf_sphere`, `PaperLib.Topology.Manifold.isSphereBoundsBall_connectedSum_homeomorph_sphere_or`.
- **`@[megatheorem_corollary]` consequences**: `PaperLib.Topology.Manifold.canonical_three_manifold_decomposition`, `PaperLib.Topology.Manifold.kneser_prime_decomposition`, `PaperLib.Topology.Manifold.jsj_torus_decomposition`, `PaperLib.Topology.Manifold.kneser_exists_isIteratedConnectedSum`, `kneser_exists_positive_prime_decomposition_of_not_diffeomorph_sphere_three` (in `PaperLib.Topology.Manifold`), `PaperLib.Topology.Manifold.jsj_exists_isJSJDecomposition`, `PaperLib.Topology.Manifold.jsj_exists_ambientIsotopy_image_eq`, `PaperLib.Topology.Manifold.jsj_card_eq`, `PaperLib.Topology.Manifold.jsj_card_eq_of_homeomorph`, `PaperLib.Topology.Manifold.jsj_eq_zero_of_isSeifertFibered_or_isAtoroidal`, `PaperLib.Topology.Manifold.jsj_eq_zero_of_simplyConnected`, `PaperLib.Topology.Manifold.jsj_and_geometrization_exists`, `PaperLib.Topology.Manifold.jsj_atoroidal_seifert_or_hyperbolic_and_empty`.

**Literature-linked results**

- *theorem, exact match* — Canonical Prime-JSJ decomposition theorem, derived as a corollary of perelman_prime_jsj_geometrization: every closed connected orientable smooth 3-manifold decomposes as a finite iterated connected sum of closed connected orientable prime smooth 3-manifolds, each admitting an ambient-isotopy-unique minimal JSJ torus decomposition. (1 declaration; Kneser 1929; Milnor 1962; Jaco & Shalen 1979; Johannson 1979)
- *theorem, exact match* — Kneser's prime decomposition theorem (derived as a corollary of canonical_three_manifold_decomposition): every closed connected orientable smooth 3-manifold decomposes as a finite iterated connected sum of prime smooth 3-manifolds. (1 declaration; Kneser 1929; Milnor 1962)
- *theorem, exact match* — Jaco-Shalen-Johannson (JSJ) torus decomposition theorem (derived as a corollary of canonical_three_manifold_decomposition via invariance-of-domain irreducible connected-sum splitting and Moise-Munkres uniqueness on S³). (1 declaration; Jaco & Shalen 1979; Johannson 1979)
- *theorem, close match* — Base-case prime decompositions of S³ and prime 3-manifolds, connected-sum sphere unit law, irreducible connected-sum splitting via invariance of domain, non-primality of nontrivial connected sums, and Kneser prime-factor existence corollaries. (15 declarations; Milnor 1962; Kneser 1929; Hempel 2004)
- *theorem, close match* — Empty JSJ decompositions on Seifert-fibered and atoroidal 3-manifolds, homeomorphism invariance of torus and canonical JSJ decompositions, canonical decomposition base cases, and JSJ uniqueness and torus-count corollaries. (22 declarations; Jaco & Shalen 1979; Johannson 1979)

**Sources**: [Kneser 1929](https://zbmath.org/2570474), *Closed surfaces in three-dimensional manifolds*; [Milnor 1962](https://doi.org/10.2307/2372800), *A Unique Decomposition Theorem for 3-Manifolds*; [Jaco & Shalen 1979](https://doi.org/10.1090/memo/0220), *Seifert fibered spaces in 3-manifolds*; [Johannson 1979](https://doi.org/10.1007/bfb0085406), *Homotopy Equivalences of 3-Manifolds with Boundaries*; Morgan & Tian 2014, *The Geometrization Conjecture*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Topological Manifold Structure Sets and the Borel Conjecture Predicate

`PaperLib.Topology.Manifold.TopologicalStructureSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/TopologicalStructureSet.lean) · 33 public theorems · 10 definitions · 736 lines

For a dimension `n : ℕ` and a target topological space `M : Type u`, this module constructs the topological manifold structure set `PaperLib.TopologicalSpace.TopologicalStructureSet n M` ($\mathcal{S}^{\mathrm{TOP}}(M)$) in the sense of surgery theory (Wall, Kirby--Siebenmann, Ranicki, Bartels--Lück, Lück--Macko) together with the topological Borel rigidity predicate `PaperLib.TopologicalSpace.SatisfiesBorelConjecture n M`, and proves their foundational structural properties under standard Lean axioms.

**Main definitions**

- `PaperLib.TopologicalSpace.ManifoldStructure`, `PaperLib.TopologicalSpace.ManifoldStructure.refl`, `PaperLib.TopologicalSpace.ManifoldStructure.ofHomeomorph`
- `PaperLib.TopologicalSpace.ManifoldStructure.Rel`, `PaperLib.TopologicalSpace.ManifoldStructure.instSetoid`
- `PaperLib.TopologicalSpace.TopologicalStructureSet`, `PaperLib.TopologicalSpace.TopologicalStructureSet.mk`, `PaperLib.TopologicalSpace.TopologicalStructureSet.lift`, `PaperLib.TopologicalSpace.TopologicalStructureSet.basepoint`, `PaperLib.TopologicalSpace.TopologicalStructureSet.instInhabited`, `PaperLib.Homeomorph.topologicalStructureSetEquiv`
- `PaperLib.TopologicalSpace.SatisfiesBorelConjecture`

**Main results**

- `PaperLib.TopologicalSpace.TopologicalStructureSet.eq_basepoint_of_satisfiesBorelConjecture`, `PaperLib.TopologicalSpace.subsingleton_topologicalStructureSet_iff_satisfiesBorelConjecture`
- `PaperLib.TopologicalSpace.small_of_compactSpace_chartedSpace`, `PaperLib.TopologicalSpace.SatisfiesBorelConjecture.exists_homeomorph_homotopic`, `PaperLib.TopologicalSpace.SatisfiesBorelConjecture.exists_homeomorph_homotopic_of_homotopyInv`, `PaperLib.TopologicalSpace.SatisfiesBorelConjecture.of_homeomorph_iff`, `PaperLib.Homeomorph.satisfiesBorelConjecture_iff`
- `PaperLib.TopologicalSpace.discreteTopology_of_chartedSpace_zero`, `PaperLib.TopologicalSpace.subsingleton_of_preconnectedSpace_chartedSpace_zero`, `PaperLib.TopologicalSpace.satisfiesBorelConjecture_zero`, `PaperLib.TopologicalSpace.subsingleton_topologicalStructureSet_zero`
- `PaperLib.TopologicalSpace.nonempty_homotopyEquiv_euclideanSpace_punit`, `PaperLib.TopologicalSpace.isEmpty_homeomorph_euclideanSpace_punit`, `PaperLib.TopologicalSpace.compactness_sharpness_euclideanSpace_punit`

**Literature-linked results**

- *theorem, close match* — Equivalence between structure-set subsingleton triviality and SatisfiesBorelConjecture, universe-polymorphic chart smallness and homeomorphism invariance, unconditional 0-dimensional Borel rigidity, and R^n compactness sharpness. (33 declarations; Ranicki 1992; Bartels & Lück 2012)

**Sources**: [Ranicki 1992](https://openalex.org/W1990645519), *Algebraic L-Theory and Topological Manifolds*; [Bartels & Lück 2012](https://doi.org/10.4007/annals.2012.175.2.5), *The Borel Conjecture for hyperbolic and CAT(0)-groups*; [Wall 1999](https://doi.org/10.1090/surv/069), *Surgery on Compact Manifolds*; [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*


### Toruńczyk's Characterizations of $Q$ and $\ell_2$ and the Dobrowolski–Toruńczyk Theorem

`PaperLib.Topology.Manifold.TorunczykCharacterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/TorunczykCharacterization.lean) · 45 public theorems · 5 definitions · 1,477 lines

Flags: **1 megatheorem** (stated, not proved) · 20 results depend on megatheorems

This module unifies Toruńczyk's two canonical published characterization theorems (1980, 1981) for the Hilbert cube $Q = [0, 1]^{\mathbb{N}}$ and the separable real Hilbert space $\ell_2$ under a single atomic published megatheorem (`PaperLib.TopologicalSpace.torunczyk_polish_ar_homeomorph`), deriving both `PaperLib.TopologicalSpace.torunczyk_hilbertCube_characterization` and `PaperLib.TopologicalSpace.torunczyk_ell2_characterization` as `@[megatheorem_corollary]` theorems via unconditional closed-discrete spectrum and discrete-cell bridge theorems proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), together with unconditional forward-necessity theorems, nontrivial base-case witnesses, full hypothesis-sharpness counterexamples, and further `@[megatheorem_corollary]` consequences (including the Dobrowolski–Toruńczyk theorem for Polish absolute-retract groups, the Kadec–Anderson theorem, and Anderson's theorems):

0. **Unified Toruńczyk characterization of Polish model ARs (Toruńczyk, 1980, 1981)**: closed-discrete embeddings (`PaperLib.TopologicalSpace.HasClosedDiscreteEmbedding`), $\iota$-indexed discrete cells (`PaperLib.TopologicalSpace.HasDiscreteCellsFor`), Toruńczyk's closed-discrete cells property (`PaperLib.TopologicalSpace.HasTorunczykClosedDiscreteCellsProperty`), unconditional closed- discrete spectrum and bridge reductions for compact infinite $T_1$ spaces, compact metric ARs with the disjoint-maps property, non-compact Polish spaces, and Polish spaces with the discrete-cells property, the unified megatheorem `PaperLib.TopologicalSpace.torunczyk_polish_ar_homeomorph`, base-case witnesses across all three regimes (`PUnit`, `Q × [0, 1] ≃ₜ Q`, `ℓ₂ × ℝ ≃ₜ ℓ₂`), and sharpness counterexamples dropping `PolishSpace` (`ℓ₂^f`), `IsAbsoluteRetractForMetrizable` (`ℓ₂ × Bool`), matching closed-discrete spectra (`Q` vs. `ℓ₂`), and the closed-discrete cells property (`ℝ` vs. `ℓ₂`).
1. **Toruńczyk's characterization of the Hilbert cube (Toruńczyk, 1980)**: unconditional forward necessity across arbitrary universes, the `@[megatheorem_corollary]` theorem `PaperLib.TopologicalSpace.torunczyk_hilbertCube_characterization`, base-case witnesses on $Q$ and $Q \times [0, 1]$, sharpness counterexamples dropping $\mathrm{AR}(\mathcal{M})$ ($Q \times \{0, 1\}$), compactness ($Q \times \mathbb{R}$), and the disjoint-maps property ($[0, 1]$), universe-polymorphic characterization equivalence, and compact absolute-retract and compact convex factor stabilization ($X \times Y \simeq_t Q$, $Q \times Y \simeq_t Q$, and $Q \times C \simeq_t Q$).
2. **Toruńczyk's characterization of $\ell_2$ (Toruńczyk, 1981) and Dobrowolski–Toruńczyk (1981)**: unconditional forward necessity across arbitrary universes, the `@[megatheorem_corollary]` theorem `PaperLib.TopologicalSpace.torunczyk_ell2_characterization`, the proved `@[megatheorem_corollary]` `PaperLib.TopologicalSpace.dobrowolski_torunczyk_ar_group` (combining `PaperLib.TopologicalSpace.torunczyk_ell2_characterization` with `TopologicalSpace.hasTorunczykDiscreteCellsProperty_of_topologicalGroup`), base-case witnesses on $\ell_2$, $\ell_2 \times \mathbb{R}$, and `Multiplicative ell2Space`, sharpness counterexamples dropping non-local-compactness / discrete-cells ($\mathbb{R}$ and $Q$), $\mathrm{AR}(\mathcal{M})$ ($\ell_2 \times \{0, 1\}$ and `Multiplicative ell2Space × ℤˣ`), complete metrizability ($\ell_2^f$), and separability ($\ell^2(\mathbb{R})$), universe-polymorphic characterization equivalence and compact factor stabilization ($\ell_2 \times Y \simeq_t \ell_2$ and $\ell_2 \times Q \simeq_t \ell_2$), multiplicative and additive Dobrowolski–Toruńczyk theorems, the Kadec–Anderson theorem for separable infinite-dimensional Fréchet and Banach spaces, and Anderson's theorems $\mathbb{R}^{\mathbb{N}} \simeq_t \ell_2$ and $s \simeq_t \ell_2$.

**Megatheorems (literature results taken as axioms)**

- `torunczyk_polish_ar_homeomorph` — Toruńczyk's unified characterization of Polish model absolute retracts [Toruńczyk 1980; Toruńczyk 1981; Sakai 2020]

**Main results**

- `PaperLib.TopologicalSpace.HasClosedDiscreteEmbedding`, `PaperLib.TopologicalSpace.HasDiscreteCellsFor`, `PaperLib.TopologicalSpace.HasTorunczykClosedDiscreteCellsProperty`: closed discrete embeddings and Toruńczyk's closed-discrete cells property unifying the disjoint-maps and discrete-cells hypotheses.
- `PaperLib.TopologicalSpace.hasClosedDiscreteEmbedding_iff_finite_of_compact_infinite`, `PaperLib.TopologicalSpace.hasTorunczykClosedDiscreteCellsProperty_of_compact_ar_disjointMaps`, `PaperLib.TopologicalSpace.hasClosedDiscreteEmbedding_iff_countable_of_polish_not_compact`, `PaperLib.TopologicalSpace.hasTorunczykClosedDiscreteCellsProperty_of_polish_discreteCells`: unconditional closed-discrete spectrum and bridge reductions under standard Lean axioms.
- `PaperLib.TopologicalSpace.torunczyk_polish_ar_homeomorph`: unified published megatheorem characterizing homeomorphisms between Polish absolute retracts via matching closed-discrete embedding spectra and Toruńczyk's closed-discrete cells property.
- `PaperLib.TopologicalSpace.compactSpace_of_nonempty_homeomorph_hilbertCube`, `PaperLib.TopologicalSpace.tietzeExtension_of_nonempty_homeomorph_hilbertCube`, `PaperLib.TopologicalSpace.isAbsoluteRetractForMetrizable_of_nonempty_homeomorph_hilbertCube`, `PaperLib.TopologicalSpace.compact_and_ar_and_disjointMaps_of_nonempty_homeomorph_hilbertCube`: unconditional forward necessity for spaces homeomorphic to `TopologicalSpace.HilbertCube`.
- `PaperLib.TopologicalSpace.torunczyk_hilbertCube_characterization`: `@[megatheorem_corollary]` Hilbert-cube characterization theorem deduced from `PaperLib.TopologicalSpace.torunczyk_polish_ar_homeomorph`.
- `PaperLib.TopologicalSpace.exists_nontrivial_torunczyk_hypotheses`, `PaperLib.TopologicalSpace.not_nonempty_hilbertCube_prod_bool_homeomorph_hilbertCube`, `PaperLib.TopologicalSpace.not_nonempty_hilbertCube_prod_real_homeomorph_hilbertCube`, `PaperLib.TopologicalSpace.not_nonempty_unitInterval_homeomorph_hilbertCube_sharpness`: base-case non-vacuity and hypothesis-sharpness counterexamples for $Q$ under standard Lean axioms.
- `PaperLib.TopologicalSpace.nonempty_homeomorph_hilbertCube_of_disjointMaps`, `PaperLib.TopologicalSpace.nonempty_subspace_homeomorph_hilbertCube`, `PaperLib.TopologicalSpace.nonempty_homeomorph_hilbertCube_iff`, `PaperLib.TopologicalSpace.nonempty_prod_homeomorph_hilbertCube`, `PaperLib.TopologicalSpace.nonempty_hilbertCube_prod_homeomorph`, `PaperLib.TopologicalSpace.nonempty_hilbertCube_prod_convex_homeomorph`: `@[megatheorem_corollary]` consequences for $Q$.
- `PaperLib.TopologicalSpace.polishSpace_of_nonempty_homeomorph_ell2Space`, `PaperLib.TopologicalSpace.isAbsoluteRetractForMetrizable_of_nonempty_homeomorph_ell2Space`, `PaperLib.TopologicalSpace.not_locallyCompactSpace_of_nonempty_homeomorph_ell2Space`, `PaperLib.TopologicalSpace.polish_and_ar_and_discreteCells_of_nonempty_homeomorph_ell2Space`: unconditional forward necessity for spaces homeomorphic to `TopologicalSpace.ell2Space`.
- `PaperLib.TopologicalSpace.torunczyk_ell2_characterization`: `@[megatheorem_corollary]` $\ell_2$ characterization theorem deduced from `PaperLib.TopologicalSpace.torunczyk_polish_ar_homeomorph`.
- `PaperLib.TopologicalSpace.dobrowolski_torunczyk_ar_group`: proved `@[megatheorem_corollary]` characterizing `TopologicalSpace.ell2Space` among non-locally-compact Polish topological groups in an arbitrary universe, deduced from `PaperLib.TopologicalSpace.torunczyk_ell2_characterization` via `TopologicalSpace.hasTorunczykDiscreteCellsProperty_of_topologicalGroup`.
- `PaperLib.TopologicalSpace.not_nonempty_real_homeomorph_ell2Space_sharpness`, `PaperLib.TopologicalSpace.not_nonempty_hilbertCube_homeomorph_ell2Space_sharpness`, `PaperLib.TopologicalSpace.not_nonempty_ell2Space_prod_bool_homeomorph_ell2Space`, `PaperLib.TopologicalSpace.not_nonempty_ell2Space_prod_intUnits_homeomorph_ell2Space`, `PaperLib.TopologicalSpace.not_nonempty_finiteSupportL2_homeomorph_ell2Space_sharpness`, `PaperLib.TopologicalSpace.not_nonempty_lp_real_homeomorph_ell2Space_sharpness`: hypothesis-sharpness counterexamples for $\ell_2$ under standard Lean axioms.
- `PaperLib.TopologicalSpace.nonempty_homeomorph_ell2Space_of_discreteCells`, `PaperLib.TopologicalSpace.nonempty_homeomorph_ell2Space_iff`, `PaperLib.TopologicalSpace.nonempty_prod_homeomorph_ell2Space_of_compactSpace`, `PaperLib.TopologicalSpace.nonempty_ell2Space_prod_homeomorph_of_compactSpace`, `PaperLib.TopologicalSpace.nonempty_ell2Space_prod_hilbertCube_homeomorph`, `PaperLib.TopologicalSpace.nonempty_homeomorph_ell2Space_of_topologicalGroup`, `PaperLib.TopologicalSpace.nonempty_homeomorph_ell2Space_of_topologicalAddGroup`, `PaperLib.TopologicalSpace.nonempty_homeomorph_ell2Space_of_locallyConvexSpace`, `PaperLib.TopologicalSpace.nonempty_homeomorph_ell2Space_of_banachSpace`, `PaperLib.TopologicalSpace.nonempty_pi_nat_real_homeomorph_ell2Space`, `PaperLib.TopologicalSpace.nonempty_hilbertCubePseudoInterior_homeomorph_ell2Space`: `@[megatheorem_corollary]` consequences for $\ell_2$, including the Kadec–Anderson and Anderson theorems.

**Literature-linked results**

- *theorem, exact match* — Unified Toruńczyk (1980, Theorem 1; 1981, Theorem 3.1) megatheorem characterizing homeomorphisms between Polish ARs with matching closed-discrete embedding spectra and Toruńczyk's closed-discrete cells property. (1 declaration; Toruńczyk 1980; Toruńczyk 1981; Sakai 2020)
- *theorem, exact match* — Toruńczyk's (1980, Theorem 1) characterization of the Hilbert cube Q = [0, 1]^ℕ among compact metric ARs via the disjoint-maps property, proved as a corollary of torunczyk_polish_ar_homeomorph. (1 declaration; Toruńczyk 1980)
- *theorem, exact match* — Toruńczyk's (1981, Theorem 3.1) characterization of separable Hilbert space ℓ_2 among Polish ARs via the discrete-cells property, proved as a corollary of torunczyk_polish_ar_homeomorph. (1 declaration; Toruńczyk 1981)
- *theorem, exact match* — If-and-only-if Hilbert-cube and ℓ_2 characterizations, Dobrowolski–Toruńczyk theorem for Polish AR topological groups, compact-factor stabilization, Kadec–Anderson theorem for separable Banach spaces, and Anderson's theorems ℝ^ℕ ≃ ℓ_2 and s ≃ ℓ_2. (8 declarations; Toruńczyk 1980; Toruńczyk 1981; Dobrowolski & Toruńczyk 1981; Anderson 1966)

**Sources**: [Chapman 1976](https://doi.org/10.1090/cbms/028), *Lectures on Hilbert Cube Manifolds*; [Bessaga & Pełczyński 1975](https://openalex.org/W1490184824), *Selected Topics in Infinite-Dimensional Topology*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Toruńczyk 1980](https://doi.org/10.4064/fm-106-1-31-40), *On CE-images of the Hilbert cube and characterization of Q-manifolds*; [Toruńczyk 1981](https://doi.org/10.4064/fm-111-3-247-262), *Characterizing Hilbert space topology*; [Dobrowolski & Toruńczyk 1981](https://doi.org/10.1016/0166-8641(81)90001-8), *Separable complete ANR's admitting a group structure are Hilbert manifolds*; [Anderson 1966](https://doi.org/10.1090/s0002-9904-1966-11524-0), *Hilbert space is homeomorphic to the countable infinite product of lines*


### Spaces of Uniformly Continuous Representatives in $L^p$ and Completeness Obstructions

`PaperLib.Topology.Manifold.UniformContinuousLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/UniformContinuousLp.lean) · 20 public theorems · 3 definitions · 518 lines

This module defines the canonical subspace `PaperLib.MeasureTheory.unifContLpSet` ($\mathrm{UC}(X)$) consisting of real $L^p$-equivalence classes on a pseudometric measure space $(X, d, \mu)$ that admit a uniformly continuous representative, develops its algebraic, convexity, and measure-preserving isometric invariance API, and proves topological obstructions under standard Lean axioms for countably infinite powers of $\ell_2^f$, the $L^\infty$ endpoint $p = \infty$, and discrete counting-measure spaces:

1. **Canonical subspace `PaperLib.MeasureTheory.unifContLpSet` and linear/isometric API**: `PaperLib.MeasureTheory.unifContLpSet` ($\{f \in L^p(X, \mu) \mid \exists g : X \to \mathbb{R},\; \text{UniformContinuous } g \wedge f =^{\mathrm{a.e.}}_{\mu} g\}$), bundled as an $\mathbb{R}$- submodule `PaperLib.MeasureTheory.unifContLpSubmodule`, with zero, addition, negation, subtraction, scalar multiplication, $\mathbb{R}$-convexity, and measure-preserving bi-uniformly-continuous transport `PaperLib.MeasureTheory.homeomorphUnifContLpSet`;
2. **Baire-category non-complete-metrizability of $\ell_2^f$ and $(\ell_2^f)^{\mathbb{N}}$**: `PaperLib.TopologicalSpace.not_isCompletelyMetrizableSpace_pi_nat_finiteSupportL2` shows that $(\ell_2^f)^{\mathbb{N}}$ admits no complete compatible metric via closed coordinate-slice embedding of $\ell_2^f$ (building on `PaperLib` and `TauCeti`);
3. **Closedness and complete metrizability at $p = \infty$ under `Measure.IsOpenPosMeasure`**: `PaperLib.MeasureTheory.isClosed_unifContLpSet_top` and `PaperLib.MeasureTheory.isCompletelyMetrizableSpace_unifContLpSet_top` prove that when every nonempty open subset of $X$ has positive $\mu$-measure, $\mathrm{UC}(X)$ is norm-closed in $L^\infty(X, \mu)$ and hence completely metrizable;
4. **Full-space identity on $(\mathbb{Z}, \mathrm{count})$**: `PaperLib.MeasureTheory.unifContLpSet_int_count_eq_univ` and `PaperLib.MeasureTheory.isCompletelyMetrizableSpace_unifContLpSet_int_count` show that on $\mathbb{Z}$ with counting measure (where every point is an atom and every function is uniformly continuous), $\mathrm{UC}(\mathbb{Z}) = L^p(\mathbb{Z}, \mathrm{count})$ is completely metrizable for every $1 \le p \le \infty$.

**Main definitions**

- `PaperLib.MeasureTheory.unifContLpSet`, `PaperLib.MeasureTheory.unifContLpSubmodule`: canonical subspace and $\mathbb{R}$-submodule of $L^p(X, \mu)$ classes admitting uniformly continuous representatives.
- `PaperLib.MeasureTheory.homeomorphUnifContLpSet`: transport homeomorphism on `PaperLib.MeasureTheory.unifContLpSet` along measure-preserving bi-uniformly-continuous equivalences.

**Main results**

- `PaperLib.MeasureTheory.unifContLpSet_def`, `PaperLib.MeasureTheory.mem_unifContLpSet_iff`, `PaperLib.MeasureTheory.coe_unifContLpSubmodule`, `PaperLib.MeasureTheory.mem_unifContLpSubmodule_iff`: definitional, coercion, and membership API for `PaperLib.MeasureTheory.unifContLpSet` and `PaperLib.MeasureTheory.unifContLpSubmodule`.
- `PaperLib.MeasureTheory.zero_mem_unifContLpSet`, `PaperLib.MeasureTheory.unifContLpSet_add_mem`, `PaperLib.MeasureTheory.unifContLpSet_neg_mem`, `PaperLib.MeasureTheory.unifContLpSet_sub_mem`, `PaperLib.MeasureTheory.unifContLpSet_smul_mem`, `PaperLib.MeasureTheory.convex_unifContLpSet`: algebraic closure and $\mathbb{R}$-convexity of `PaperLib.MeasureTheory.unifContLpSet`.
- `PaperLib.MeasureTheory.compMeasurePreserving_mem_unifContLpSet`, `PaperLib.MeasureTheory.coe_homeomorphUnifContLpSet_apply`, `PaperLib.MeasureTheory.homeomorphUnifContLpSet_symm`, `PaperLib.MeasureTheory.coe_homeomorphUnifContLpSet_symm_apply`, `PaperLib.MeasureTheory.homeomorphUnifContLpSet_refl`: precomposition preservation and `@[simp]` API for `PaperLib.MeasureTheory.homeomorphUnifContLpSet`.
- `PaperLib.TopologicalSpace.not_isCompletelyMetrizableSpace_pi_nat_finiteSupportL2`: Baire-category obstruction showing $(\ell_2^f)^{\mathbb{N}}$ is not completely metrizable.
- `PaperLib.MeasureTheory.isClosed_unifContLpSet_top`, `PaperLib.MeasureTheory.isCompletelyMetrizableSpace_unifContLpSet_top`: norm-closedness and complete metrizability of `PaperLib.MeasureTheory.unifContLpSet μ ∞` under `Measure.IsOpenPosMeasure μ`.
- `PaperLib.MeasureTheory.unifContLpSet_int_count_eq_univ`, `PaperLib.MeasureTheory.isCompletelyMetrizableSpace_unifContLpSet_int_count`: identity $\mathrm{UC}(\mathbb{Z}) = L^p(\mathbb{Z}, \mathrm{count})$ and complete metrizability on $(\mathbb{Z}, \mathrm{count})$.

**Literature-linked results**

- *theorem, exact match* — Non-complete-metrizability of (ℓ_2^f)^ℕ and completeness obstructions at p = ∞ and on discrete counting measure spaces. (4 declarations; Koshino 2020)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4), *Topology of Infinite-Dimensional Manifolds*; [Koshino 2020](https://doi.org/10.1016/j.topol.2020.107303), *The space consisting of uniformly continuous functions on a metric measure space with the L^p norm*; [Cauty 1991](https://doi.org/10.4064/fm-139-1-23-36), *Les fonctions continues et les fonctions intégrables au sens de Riemann comme sous-espaces de L^1*


