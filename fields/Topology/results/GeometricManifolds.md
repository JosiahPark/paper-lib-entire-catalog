# Geometric Manifolds

Area `PaperLib.Topology.GeometricManifolds` of DeepMind's PaperLib: 18 modules, 713 public theorems, 214 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AgolVirtualFibering` | 20 | Circle-Fibering Witnesses, Hyperbolic Model Transport, and Virtual-Haken Obstructions |
| `BarycenterJacobian` | 5 | Besson–Courtois–Gallot Jacobian Bound and Equality Characterization |
| `CompactCompleteness` | 14 | Ehresmann–Thurston Completeness for Compact Metric `(G, X)`-Manifolds |
| `Developing` | 78 | Transition Cocycles, Monodromy, and the Ehresmann--Thurston Developing Theorem |
| `ExoticSpheres` | 52 | Exotic Spheres, Parallelizable Cobordisms, and Open Smooth-Sphere Uniqueness Conjectures |
| `HopfManifold` | 99 | Similarity Structures, Hopf Manifolds, and Incomplete Compact Quotients |
| `HyperbolicBarycenter` | 30 | Hyperbolic Barycenter and the Besson–Courtois–Gallot Natural Map |
| `HyperbolicBoundary` | 46 | Morse Lemma and Visual Boundary Homeomorphism for Hyperbolic Space |
| `HyperbolicPreissmann` | 44 | Hyperbolic Upper Half-Space, Cartan Fixed Points, and Preissmann's Theorem |
| `HyperbolicUniformization` | 16 | Hyperbolic Uniformization and Bi-Lipschitz Universal Cover Lift |
| `HyperboloidModel` | 40 | Hyperboloid Graph Model of Hyperbolic Space |
| `LorentzGeometry` | 55 | Orthochronous Lorentz Group, Hyperbolic Distance, and Metric Isometry Rigidity |
| `MetricCompleteness` | 55 | Local Metric Isometries, Lipschitz Path Lifting, and Complete Uniformization |
| `MostowRigidity` | 23 | Mostow Rigidity |
| `MostowRigidityProof` | 1 | Proof of Mostow's Strong Rigidity Theorem via Besson–Courtois–Gallot |
| `PoincareHomologySphere` | 44 | The Poincaré Homology Sphere and Three-Manifold Sharpness Witnesses |
| `RigidAction` | 72 | Analytical Group Actions, Local Rigidity, and `(G, X)`-Maps |
| `VisualMeasure` | 19 | Visual Measures and Conformal Transformation Law on `∂ℍ^{m+1}` |

### Circle-Fibering Witnesses, Hyperbolic Model Transport, and Virtual-Haken Obstructions

`PaperLib.Topology.GeometricManifolds.AgolVirtualFibering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/AgolVirtualFibering.lean) · 20 public theorems · 2 definitions · 494 lines

Results proved under standard Lean axioms for virtual circle fibering (`TauCeti.IsVirtuallyFibered`) and virtual Haken-ness (`TauCeti.IsVirtuallyHaken`) of 3-manifolds:

1. A model-transport bridge showing that every compact Hausdorff space carrying a hyperbolic geometric structure (`HasGeometricStructure M .hyperbolic`) is homeomorphic to a closed `ℝ³`-modelled smooth hyperbolic metric manifold.
2. Circle-fibering and virtual-fibering constructions via mapping tori (`F × UnitAddCircle`, `F × Circle`, the 3-torus `(Circle × Circle) × Circle`, `S² × S¹`, and Hopf manifolds `HopfManifold ℝ^(d+2) λ`).
3. Topological obstructions refuting virtual fibering and virtual Haken-ness for compact spaces covered by a compact simply connected locally path-connected space (including `S³` and every 3-dimensional lens space `L(m; ℓ₀, ℓ₁)`), spaces with finite fundamental group, `ℝ³`, and `Bool × T³`.

**Main declarations**

- `TauCeti.exists_closed_isHyperbolic_modelEuclidean_of_hasGeometricStructure`: model-transport bridge under standard Lean axioms from `HasGeometricStructure M .hyperbolic` to a closed `ℝ³`-modelled hyperbolic metric manifold.
- `TauCeti.fibersOverCircle_iff`, `TauCeti.mappingTorusReflHomeomorph`, `TauCeti.fibersOverCircle_prod_unitAddCircle`, `TauCeti.isVirtuallyFibered_prod_unitAddCircle`, `TauCeti.isVirtuallyFibered_prod_circle`, `TauCeti.isVirtuallyFibered_torus_three`, `TauCeti.isVirtuallyFibered_sphereTwo_prod_circle`, `TauCeti.isVirtuallyFibered_hopfManifold`: circle-fibering characterization and base-case witnesses under standard Lean axioms.
- `TauCeti.not_isVirtuallyFibered_of_isCoveringMap_compact_simplyConnected`, `TauCeti.not_isVirtuallyFibered_of_compact_simplyConnected`, `TauCeti.not_isVirtuallyHaken_of_finite_fundamentalGroup`, `TauCeti.not_isVirtuallyHaken_of_simplyConnected`, `TauCeti.not_isVirtuallyFibered_sphere_three`, `TauCeti.not_isVirtuallyHaken_sphere_three`, `TauCeti.not_isVirtuallyHaken_lensSpace_three`, `TauCeti.not_isVirtuallyFibered_lensSpace_three`, `TauCeti.not_isVirtuallyHaken_euclideanSpace_three`, `TauCeti.not_isVirtuallyFibered_bool_prod_torus_three`: topological obstructions under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Model transport for compact hyperbolic 3-manifolds, trivial mapping-torus circle fiberings (3-torus, S² × S¹, Hopf manifolds), and fundamental-group obstructions to virtual fibering and virtual Haken-ness. (20 declarations; Agol 2013; Stallings 1962)

**Sources**: [Agol 2013](https://doi.org/10.4171/dm/421), *The virtual Haken conjecture (with an appendix by Ian Agol, Daniel Groves and Jason Manning)*; [Stallings 1962](https://openalex.org/W1550283619), *On fibering certain 3-manifolds*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*


### Besson–Courtois–Gallot Jacobian Bound and Equality Characterization

`PaperLib.Topology.GeometricManifolds.BarycenterJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/BarycenterJacobian.lean) · 5 public theorems · 2 definitions · 1,030 lines

This module establishes the finite-dimensional linear-algebraic heart of the Besson–Courtois–Gallot (BCG) proof of Mostow rigidity in dimension `m + 1 ≥ 3` (`2 ≤ m`):

- `TauCeti.Mostow.hadamard_det_le`: Hadamard's determinant inequality `|det T| ≤ ∏ i, ‖T (b i)‖` for any linear endomorphism `T` and orthonormal basis `b`.
- `TauCeti.Mostow.bcg_simplex_inequality` and `TauCeti.Mostow.bcg_simplex_eq_iff`: for `3 ≤ n` and `x : Fin n → ℝ` in the open-topped simplex (`0 ≤ x i < 1`, `∑ x i = 1`), `(∏ x i) / (∏ (1 - x i)^2) ≤ n^n / (n - 1)^(2n)` with equality iff `∀ i, x i = n⁻¹`.
- `TauCeti.Mostow.bcg_abs_det_le_one`: if `D` satisfies the BCG differential equation `D v - baryCovOp ψ (D v) = m • baryCrossOp ψ v` (`2 ≤ m`), then `|D.det| ≤ 1`.
- `TauCeti.Mostow.bcg_isometry_of_abs_det_eq_one`: if moreover `|D.det| = 1`, then `D` is a linear isometry (`∀ v, ‖D v‖ = ‖v‖`).

**Public declarations** (extracted from source; the module docstring lists none)

`hadamard_det_le`, `bcg_simplex_inequality`, `bcg_simplex_eq_iff`, `bcg_abs_det_le_one`, `bcg_isometry_of_abs_det_eq_one`

**Literature-linked results**

- *theorem, exact match* — Hadamard determinant inequality, Besson-Courtois-Gallot sharp simplex determinant inequality with uniform-weight equality characterization, and Jacobian ≤ 1 bound with linear-isometry rigidity in dimension ≥ 3. (5 declarations; Besson, Courtois & Gallot 1995)

**Sources**: [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Mostow 1973](https://openalex.org/W1480611223), *Strong Rigidity of Locally Symmetric Spaces*


### Ehresmann–Thurston Completeness for Compact Metric `(G, X)`-Manifolds

`PaperLib.Topology.GeometricManifolds.CompactCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/CompactCompleteness.lean) · 14 public theorems · 4 definitions · 985 lines

Develops the Ehresmann–Thurston completeness and Kleinian uniformization theorem for compact, connected, Hausdorff `(G, X)`-manifolds modeled on a locally simply connected, simply connected metric space `X` equipped with an isometric, analytical action of `G`, using `TauCeti.smulGroupoid`, `TauCeti.IsAnalyticalSMul`, `TauCeti.universalDevelopingMap`, and `TauCeti.holonomyHom` under standard Lean axioms.

**Main declarations**

- `GeometricManifold.locallySimplyConnectedSpace_of_chartedSpace`: every `ChartedSpace X M` modeled on a locally simply connected space `X` is locally simply connected.
- `GeometricManifold.locallyCompactSpace_of_isLocalHomeomorph`: local homeomorphisms pull back local compactness.
- `GeometricManifold.properlyDiscontinuousSMul_of_isQuotientCoveringMap`: every quotient covering onto a Hausdorff space has properly discontinuous deck action.
- `GeometricManifold.isCoveringMap_universalDevelopingMap_of_compact`, `GeometricManifold.universalCoverEquivModelOfCompact`: surjectivity, covering property, and homeomorphism `TauCeti.UniversalCover x₀ ≃ₜ X` of `TauCeti.universalDevelopingMap` when `M` is compact, connected, and Hausdorff.
- `GeometricManifold.locallyCompactSpace_of_compact_gxManifold`: the model space `X` of a nonempty compact Hausdorff `(G, X)`-manifold satisfying the hypotheses above is locally compact.
- `GeometricManifold.compact_completeness`, `GeometricManifold.compact_completeness_stronglyLocallyContractible`: Ehresmann–Thurston completeness and uniformization producing a free, properly discontinuous subgroup `Γ ≤ G`, a `Structomorph (TauCeti.smulGroupoid G X) M (MulAction.orbitRel.Quotient Γ X)`, and `FundamentalGroup M x₀ ≃* Γ`.
- `GeometricManifold.intTranslationSubgroup`, `GeometricManifold.addCircle_completeness_witness`, `GeometricManifold.isEmpty_structomorph_ioo_quotient`: positive compact circle witness and non-compactness sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Ehresmann-Thurston completeness and Kleinian quotient uniformization for compact connected metric (G, X)-manifolds, with AddCircle completeness and open-interval non-compactness witnesses. (14 declarations; Ehresmann 1936; Thurston 1997)

**Sources**: [Ehresmann 1936](https://zbmath.org/2530237), *Sur les espaces localement homogènes*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Transition Cocycles, Monodromy, and the Ehresmann--Thurston Developing Theorem

`PaperLib.Topology.GeometricManifolds.Developing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/Developing.lean) · 78 public theorems · 15 definitions · 1,038 lines

This module formalizes local chart transition cocycles, fundamental-groupoid path continuation and holonomy, and the Ehresmann--Thurston developing theorem for `(G, X)`-manifolds, together with `[Nontrivial]` witnesses on `ℝ` and `AddCircle (1 : ℝ)`.

**Main declarations**

- `TauCeti.existsUnique_smul_eventuallyEq_chartAt_overlap`, `TauCeti.chartTransition`, `TauCeti.chartTransitionAt`, `TauCeti.isLocallyConstant_chartTransition`, `TauCeti.chartTransition_self`, `TauCeti.chartTransition_symm`, `TauCeti.chartTransition_mul_chartTransition`
- `TauCeti.localChartTransportFunctor`, `TauCeti.chartTransportFunctor`, `TauCeti.pathTransport`, `TauCeti.subdivCenter`, `TauCeti.subdivisionTransport`, `TauCeti.pathTransport_eq_subdivisionTransport`, `TauCeti.holonomyHom`
- `TauCeti.universalDevelopingMap`, `TauCeti.isSMulChartedMap_universalDevelopingMap`, `TauCeti.universalDevelopingMap_smul`, `TauCeti.existsUnique_universalDevelopingMap`, `TauCeti.existsUnique_holonomy_universalDevelopingMap`, `TauCeti.universalDevelopingMapEquiv`, `TauCeti.developingHolonomyHom_const_smul_universalDevelopingMap`
- `TauCeti.simplyConnectedCoverHomeomorph`, `TauCeti.simplyConnectedDevelopingMap`, `TauCeti.isSMulChartedMap_simplyConnectedDevelopingMap`, `TauCeti.existsUnique_simplyConnectedDevelopingMap`, `TauCeti.developingMapEquiv`, `TauCeti.simplyConnectedDevelopingMap_real_eq_id`, `TauCeti.nontrivial_holonomyHom_addCircle_one`

**Literature-linked results**

- *theorem, close match* — Cocycle identities and local constancy of chart transitions, homotopy invariance of path transport, and the Ehresmann-Thurston holonomy-equivariant developing theorem. (78 declarations; Ehresmann 1936; Thurston 1997)

**Sources**: [Ehresmann 1936](https://zbmath.org/2530237), *Sur les espaces localement homogènes*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Exotic Spheres, Parallelizable Cobordisms, and Open Smooth-Sphere Uniqueness Conjectures

`PaperLib.Topology.GeometricManifolds.ExoticSpheres` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/ExoticSpheres.lean) · 52 public theorems · 13 definitions · 667 lines

Flags: states conjecture(s)

This module develops the (under standard Lean axioms) smooth-manifold infrastructure for parallelizable manifolds, parallelizable cobordism boundaries, exotic spheres, nontrivial `bP` spheres, very exotic spheres, and the canonical open conjectures on smooth sphere uniqueness in dimensions `n > 4`.

**Main declarations (in `namespace PaperLib.Topology.GeometricManifolds`)**

- **Smooth parallelizability**:
- `IsParallelizableManifold`, `isParallelizableManifold_iff`, `IsParallelizableManifold.finrank_eq`
- `isParallelizableManifold_euclideanSpace`, `isParallelizableManifold_closedBall`, `not_isParallelizableManifold_euclideanSpace_of_ne`, `not_isParallelizableManifold_euclideanSpace_one_two`
- **Bounding a compact smooth parallelizable manifold**:
- `BoundsParallelizableManifold`, `boundsParallelizableManifold_iff`, `BoundsParallelizableManifold.of_diffeomorph`, `BoundsParallelizableManifold.congr`, `BoundsParallelizableManifold.compactSpace`
- `boundsParallelizableManifold_sphere`, `not_boundsParallelizableManifold_euclideanSpace`
- **Smooth sphere uniqueness, exotic spheres, nontrivial `bP` spheres, and very exotic spheres**:
- `HasUniqueSmoothSphereStructure`, `hasUniqueSmoothSphereStructure_iff`, `IsExoticSphere`, `isExoticSphere_iff`, `ExistsExoticSphere`, `existsExoticSphere_iff`, `IsBPSphere`, `isBPSphere_iff`, `IsVeryExoticSphere`, `isVeryExoticSphere_iff`, `ExistsVeryExoticSphere`, `existsVeryExoticSphere_iff`
- `not_isExoticSphere_sphere`, `not_isBPSphere_sphere`, `not_isVeryExoticSphere_sphere`
- `existsExoticSphere_iff_not_hasUniqueSmoothSphereStructure`, `hasUniqueSmoothSphereStructure_iff_not_existsExoticSphere`, `ExistsVeryExoticSphere.existsExoticSphere`, `not_hasUniqueSmoothSphereStructure_of_existsVeryExoticSphere`
- `smoothFourDimensionalPoincareConjecture_of_hasUniqueSmoothSphereStructure_four`, `hasUniqueSmoothSphereStructure_four_iff_smoothFourDimensionalPoincareConjecture`
- `hasUniqueSmoothSphereStructure_zero`, `not_existsExoticSphere_zero`, `not_existsVeryExoticSphere_zero`
- **Canonical open conjectures**:
- `wangXuExceptionDims`, `wangXuOddUniqueDims`, `WangXuUniqueSmoothConjecture`, `wangXuUniqueSmoothConjecture_iff`, `existsExoticSphere_iff_of_wangXuUniqueSmoothConjecture`, `hasUniqueSmoothSphereStructure_iff_of_wangXuUniqueSmoothConjecture_odd`, `hasUniqueSmoothSphereStructure_iff_mem_wangXuOddUniqueDims_of_wangXu`
- `veryExoticExceptionDims`, `wangXuExceptionDims_subset_veryExoticExceptionDims`, `VeryExoticSpheresConjecture`, `veryExoticSpheresConjecture_iff`, `existsExoticSphere_of_veryExoticSpheresConjecture`, `not_hasUniqueSmoothSphereStructure_of_veryExoticSpheresConjecture`
- `not_forall_existsVeryExoticSphere_iff_notMem_veryExoticExceptionDims`, `not_forall_hasUniqueSmoothSphereStructure_iff_mem_wangXuExceptionDims`

**Literature-linked results**

- *conjecture, exact match* — Wang-Xu smooth sphere uniqueness conjecture: for n > 4, the topological n-sphere admits a unique smooth structure if and only if n ∈ {5, 6, 12, 56, 61}. (1 declaration; Wang & Xu 2017)
- *conjecture, close match* — Open conjecture asserting that exotic smooth n-spheres not bounding any compact smooth parallelizable (n + 1)-manifold exist in every dimension n > 4 outside {5, 6, 7, 11, 12, 27, 43, 56, 61}. (1 declaration; Kervaire & Milnor 1963; Hill, Hopkins & Ravenel 2016; Wang & Xu 2017)
- *theorem, close match* — Diffeomorphism invariance of parallelizable boundaries, relations between unique smooth sphere structures, nontrivial bP spheres, and the Smooth 4D Poincaré Conjecture, and conditional consequences of the smooth sphere uniqueness conjectures. (52 declarations; Kervaire & Milnor 1963; Milnor 1956; Wang & Xu 2017)

**Sources**: [Wang & Xu 2017](https://doi.org/10.4007/annals.2017.186.2.3), *The triviality of the 61-stem in the stable homotopy groups of spheres*; [Kervaire & Milnor 1963](https://doi.org/10.2307/1970128), *Groups of Homotopy Spheres: I*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*; [Milnor 1956](https://doi.org/10.2307/1969983), *On Manifolds Homeomorphic to the 7-Sphere*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Similarity Structures, Hopf Manifolds, and Incomplete Compact Quotients

`PaperLib.Topology.GeometricManifolds.HopfManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/HopfManifold.lean) · 99 public theorems · 25 definitions · 1,109 lines

Flags: 2 formalization caveats

Similarity equivalences on real normed spaces, punctured cones `V \ {0}`, Hopf quotients `HopfManifold V lam hlam`, fundamental shells and quotient covering maps, `(G_hom(V), V)` and `(G_sim(V), V)` similarity atlases, the polar homeomorphism `HopfManifold V lam hlam ≃ₜ S(V) × S¹`, connectedness and Riesz compactness criteria, and Ehresmann–Thurston incompleteness for `d ≥ 3`.

**Main declarations**

- `TauCeti.SimilarityEquiv`, `TauCeti.posHomothetySubgroup`, `TauCeti.SimilarityEquiv.dilation`: similarity group, open-set analytical rigidity, positive homotheties, and pure dilations.
- `TauCeti.PuncturedNormed`, `TauCeti.HopfManifold`, `TauCeti.hopfProj`: punctured cone, cyclic dilation action, and Hopf manifold `V^\times / λ^ℤ`.
- `TauCeti.hopfFundamentalShell`, `TauCeti.hopfOpenShell`, `TauCeti.isQuotientCoveringMap_hopfProj`, `TauCeti.instHasGroupoidHopfManifoldSimilarity`: fundamental shells, quotient covering, and atlas.
- `TauCeti.hopfPolarHomeomorph`, `TauCeti.hopfProdAddCircleHomeomorph`, `TauCeti.compactSpace_hopfManifold_iff_finiteDimensional`: polar product homeomorphism, Hausdorffness, connectedness, and Riesz compactness criteria.
- `TauCeti.simplyConnectedSpace_puncturedNormed`, `TauCeti.hopfFundamentalGroupMulEquiv`, `TauCeti.hopfDevelopingMap`, `TauCeti.not_isCoveringMap_hopfDevelopingMap`: universal cover, `π₁ ≃* Multiplicative ℤ`, developing map, and Ehresmann–Thurston incompleteness.

**Literature-linked results**

- *theorem, close match* — Analytical rigidity of similarities, quotient covering and similarity-manifold structure on Hopf manifolds, compactness in finite dimension, fundamental group ℤ in rank ≥ 3, and Ehresmann-Thurston incompleteness. (99 declarations; Hopf 2001; Thurston 1997)

**Sources**: [Hopf 2001](https://doi.org/10.1007/978-3-642-40036-0_52), *Zur Topologie der komplexen Mannigfaltigkeiten*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Hyperbolic Barycenter and the Besson–Courtois–Gallot Natural Map

`PaperLib.Topology.GeometricManifolds.HyperbolicBarycenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/HyperbolicBarycenter.lean) · 30 public theorems · 13 definitions · 1,499 lines

This module constructs the Douady–Earle / Besson–Courtois–Gallot (BCG) barycenter of any atomless probability measure `μ` on the visual sphere `HypSphere m` (`1 ≤ m`) as the unique global minimizer of the Busemann potential `y ↦ ∫ θ, busemann y θ ∂μ`, and establishes `C¹` regularity together with the exact implicit differential equation of the induced natural map `baryMap φ : HypSpace m → HypSpace m` associated to any boundary homeomorphism `φ : HypSphere m ≃ₜ HypSphere m`.

**Public declarations** (extracted from source; the module docstring lists none)

`buseGrad`, `buseGrad_zero`, `hypTime_sub_inner_coord_pos`, `continuous_buseGrad`, `norm_buseGrad_le`, `hasFDerivAt_hypTime`, `hasFDerivAt_busemann_coord`, `busemannPotential`, `busemannPotential_hypOrigin`, `busemannPotential_map_lorentzGroup`, `continuous_busemannPotential`, `baryGrad`, `hasFDerivAt_busemannPotential`, `busemann_hypRay`, `strictConvexOn_busemannPotential_geodesic`, `busemannPotential_coercive`, `existsUnique_barycenter`, `barycenter`, `barycenter_isMin`, `eq_barycenter_of_isMin`, `barycenter_map_lorentzGroup`, `barycenter_eq_iff_baryGrad_eq_zero`, `barycenter_sphereMeasure`, `baryMap`, `baryMap_intertwine`, `baryMap_equivariant`, `baryCovOp`, `baryCovOp_apply`, `inner_baryCovOp`, `baryCrossOp`, `baryCrossOp_apply`, `inner_baryCrossOp`, `inner_sub_baryCovOp_pos`, `baryHessEquiv`, `baryHessEquiv_apply`, `baryMap_origin_contDiffAt_and_fderiv`, `contMDiff_baryMap`, `exists_bcg_differential`

**Literature-linked results**

- *theorem, close match* — Strict geodesic convexity and coercivity of the Busemann potential, existence, uniqueness, Lorentz equivariance, and C¹ implicit differentiation identity of the BCG barycenter map. (30 declarations; Besson, Courtois & Gallot 1995; Douady & Earle 1986)

**Sources**: [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Douady & Earle 1986](https://doi.org/10.1007/bf02392590), *Conformally natural extension of homeomorphisms of the circle*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Morse Lemma and Visual Boundary Homeomorphism for Hyperbolic Space

`PaperLib.Topology.GeometricManifolds.HyperbolicBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/HyperbolicBoundary.lean) · 46 public theorems · 11 definitions · 1,493 lines

Flags: 2 formalization caveats

This module proves the Morse stability lemma for bi-Lipschitz quasi-geodesics in `HypSpace m` and constructs the functorial equivariant boundary homeomorphism `∂f : HypSphere m ≃ₜ HypSphere m` induced by any bi-Lipschitz homeomorphism `f : HypSpace m ≃ₜ HypSpace m`.

**Public declarations** (extracted from source; the module docstring lists none)

`cosh_sub_one_eq`, `cosh_sub_eq`, `continuous_hypDist`, `continuous_lorentzGroup_smul_sphere`, `continuous_of_hypDist_lipschitz`, `hypRay`, `hypRay_zero`, `hypTime_hypRay`, `hypLift_hypRay`, `hypDist_hypRay`, `hypDist_hypOrigin_hypRay`, `continuous_hypRay_snd`, `continuous_hypRay_fst`, `hypDir`, `norm_hypDir`, `hypDir_hypRay`, `hypDir_ofOrthogonal_smul`, `norm_sq_hypDir_sub_le`, `axisDir`, `axisGeod`, `axisGeod_zero`, `hypDist_axisGeod`, `axisRadius`, `axisParam`, `one_le_axisRadius`, `axisRadius_pos`, `axisRadius_sq`, `continuous_axisRadius`, `continuous_axisParam`, `axisRadius_mul_sinh_axisParam`, `axisRadius_mul_cosh_axisParam`, `axisRadius_axisGeod`, `axisParam_axisGeod`, `cosh_hypDist_axisGeod`, `hypDist_axisGeod_axisParam`, `hypDist_axisGeod_axisParam_le`, `abs_axisParam_sub_le`, `exists_lorentzGroup_axisGeod_segment`, `morseConst`, `morseConst_pos` …

**Literature-linked results**

- *theorem, close match* — Exponential contraction of nearest-point geodesic projection, Morse quasi-geodesic stability lemma in hyperbolic space, and functorial Lorentz-equivariant boundary extension of bi-Lipschitz homeomorphisms. (46 declarations; Mostow 1968; Besson, Courtois & Gallot 1995)

**Sources**: [Mostow 1968](https://doi.org/10.1007/bf02684590), *Quasi-conformal mappings in n-space and the rigidity of hyperbolic space forms*; [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Hyperbolic Upper Half-Space, Cartan Fixed Points, and Preissmann's Theorem

`PaperLib.Topology.GeometricManifolds.HyperbolicPreissmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/HyperbolicPreissmann.lean) · 44 public theorems · 16 definitions · 1,196 lines

Flags: 1 formalization caveat

Pure-formalization under standard Lean axioms on the canonical three-dimensional hyperbolic model `ModelGeometry.hyperbolic.Space` (`UpperHalfSpace (EuclideanSpace ℝ (Fin 2))`) and its isometry group `Isom ModelGeometry.hyperbolic.model ModelGeometry.hyperbolic.Space`.

**Main declarations**

- Smooth diffeomorphism `ℍ³ ≃ₘ^∞ ℝ³` (`GeometricManifold.diffeomorphUpperHalfSpace3Euclidean3`) and universal covers (`GeometricManifold.exists_homeomorph_universalCover_euclideanSpace_three`).
- Minkowski hyperboloid model (`GeometricManifold.minkowskiForm`, `GeometricManifold.hyperboloid3Embed`, `GeometricManifold.hyperboloid3Inv`), `Isom` invariance (`GeometricManifold.minkowskiForm_hyperboloid3Embed_isom`), `O(3, 1)` extension (`GeometricManifold.lorentzLinearOfIsom`), and `GeometricManifold.hyp3Dist`.
- Cartan fixed-point and torsion-freeness (`GeometricManifold.exists_fixedPoint_of_pow_eq_one_hyperbolic`, `GeometricManifold.isMulTorsionFree_of_isCancelSMul_hyperbolic`, `GeometricManifold.isMulTorsionFree_of_hasGeometricStructure_hyperbolic`).
- Preissmann's centralizer theorem and atoroidality of compact hyperbolic geometric 3-manifolds: `GeometricManifold.centralizer_mulEquiv_multiplicative_int_of_cocompact`, `GeometricManifold.centralizer_mulEquiv_multiplicative_int_of_hasGeometricStructure_hyperbolic` and `GeometricManifold.not_injective_int_prod_int_of_hasGeometricStructure_hyperbolic`, `GeometricManifold.isAtoroidal_of_hasGeometricStructure_hyperbolic`.

**Literature-linked results**

- *theorem, close match* — Hyperbolic metric axioms, Cartan fixed-point theorem for finite isometric actions on ℍ³, torsion-freeness, Preissmann's cyclic centralizer theorem, and atoroidality of compact hyperbolic 3-manifolds. (44 declarations; Preissmann 1942)

**Sources**: [Preissmann 1942](https://doi.org/10.1007/bf02565638), *Quelques propriétés globales des espaces de Riemann*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Hyperbolic Uniformization and Bi-Lipschitz Universal Cover Lift

`PaperLib.Topology.GeometricManifolds.HyperbolicUniformization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/HyperbolicUniformization.lean) · 16 public theorems · 8 definitions · 1,456 lines

This module provides the geometric uniformization step for the Besson–Courtois–Gallot proof of Mostow's strong rigidity theorem:

1. **Boundaryless model reduction** (`ModelReduced`): any boundaryless smooth manifold modeled on an arbitrary model with corners `I : ModelWithCorners ℝ E H` with `finrank ℝ E = m + 1` is smoothly diffeomorphic to a smooth manifold modeled on `𝓡 (m + 1)`, pulling back hyperbolic metrics and transporting hyperbolic isometries verbatim.
2. **Killing–Hopf universal covering** (`hypCoverMap`): on a compact connected hyperbolic manifold `(M, g)` modeled on `𝓡 (m + 1)`, the exponential map composed with a linear isometry of tangent spaces and `(hypExpOriginDiffeo m).symm` defines a smooth local Riemannian isometry and universal covering map `p : HypSpace m → WithMetric g.metric`. Every deck homeomorphism is given by a unique element of `LorentzGroup m`.
3. **Equivariant bi-Lipschitz lift** (`exists_equivariant_bilipschitz_lift`): given two hyperbolic metrics `g₁, g₂` on a compact connected manifold `M` modeled on `𝓡 (m + 1)`, the identity diffeomorphism lifts to a smooth diffeomorphism `f̃ : HypSpace m ≃ₘ^∞ HypSpace m` intertwining the covering maps, conjugating the deck groups in `LorentzGroup m`, and satisfying a global `K`-bi-Lipschitz estimate in `hypDist`.

**Public declarations** (extracted from source; the module docstring lists none)

`ModelReduced`, `homeomorph`, `coe_homeomorph`, `coe_homeomorph_symm`, `liftChart`, `liftChart_apply`, `liftChart_symm_apply`, `diffeo`, `coe_diffeo`, `coe_diffeo_symm`, `pullbackHyperbolicMetric`, `transportIsometry`, `LorentzGroup.eq_of_smul_eq`, `riemannianExp_hypSpace_eq_smul`, `exists_hypExpDiffeo`, `hypCoverMap`, `exists_tangentLinearIsometry`, `isLocalRiemannianIsometry_hypCoverMap`, `isLocalRiemannianIsometry_riemannianExp_comp`, `isCoveringMap_hypCoverMap`, `existsUnique_lorentzGroup_of_deck`, `exists_fundamental_radius`, `EquivariantLift`, `exists_equivariant_bilipschitz_lift`

**Literature-linked results**

- *theorem, close match* — Local Riemannian isometry and covering properties of the hyperbolic exponential universal cover, Lorentz deck-transformation homomorphism, and equivariant bi-Lipschitz lifting of homotopy equivalences. (16 declarations; Besson, Courtois & Gallot 1995; Mostow 1968)

**Sources**: [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Mostow 1968](https://doi.org/10.1007/bf02684590), *Quasi-conformal mappings in n-space and the rigidity of hyperbolic space forms*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Hyperboloid Graph Model of Hyperbolic Space

`PaperLib.Topology.GeometricManifolds.HyperboloidModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/HyperboloidModel.lean) · 40 public theorems · 12 definitions · 674 lines

Flags: 1 formalization caveat

This module constructs hyperbolic `(m + 1)`-space `HypSpace m` in global hyperboloid graph coordinates on `EuclideanSpace ℝ (Fin (m + 1))`, proves its smooth Riemannian isometry with the upper half-space model `TauCeti.UpperHalfSpace (EuclideanSpace ℝ (Fin m))`, establishes the explicit hyperboloid inner product formula `⟪u, v⟫ - ⟪x, u⟫ ⟪x, v⟫ / (1 + ‖x‖²)`, and deduces topological properties, constant sectional curvature `-1`, and metric completeness.

**Public declarations** (extracted from source; the module docstring lists none)

`hypTime`, `hypTime_def`, `hypTime_zero`, `hypTime_pos`, `hypTime_sq`, `norm_lt_hypTime`, `hypTime_add_zero_coord_pos`, `hypLift`, `hypLift_fst`, `hypLift_snd`, `hypLift_zero`, `hypLift_eq_parametrization`, `hypLift_mem_hyperboloid`, `lorentzForm_hypLift_self`, `one_le_neg_lorentzForm_hypLift`, `hypTailCLM`, `hypTailCLM_apply`, `hypConsCLM`, `hypConsCLM_zero`, `hypConsCLM_succ`, `hypTailCLM_hypConsCLM`, `hypConsCLM_apply_self`, `norm_sq_split`, `inner_split`, `norm_sq_hypConsCLM`, `inner_hypConsCLM`, `hypToUpperFun`, `upperToHypAmbient`, `upperToHypFun`, `hypTime_upperToHypAmbient`, `upperToHypFun_hypToUpperFun`, `hypToUpperFun_upperToHypFun`, `contDiff_hypTime`, `contMDiff_hypToUpperFun`, `contMDiff_upperToHypFun`, `hypToUpperDiffeo`, `coe_hypToUpperDiffeo`, `coe_hypToUpperDiffeo_symm`, `hypMetric`, `HypSpace` …

**Literature-linked results**

- *theorem, close match* — Explicit hyperboloid Riemannian metric formula, contractibility and simple connectivity, constant sectional curvature -1, and metric completeness of HypSpace m. (40 declarations; Besson, Courtois & Gallot 1995; Mostow 1968)

**Sources**: [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Mostow 1968](https://doi.org/10.1007/bf02684590), *Quasi-conformal mappings in n-space and the rigidity of hyperbolic space forms*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Orthochronous Lorentz Group, Hyperbolic Distance, and Metric Isometry Rigidity

`PaperLib.Topology.GeometricManifolds.LorentzGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/LorentzGeometry.lean) · 55 public theorems · 11 definitions · 1,292 lines

This module constructs the orthochronous Lorentz group `LorentzGroup m` (`O⁺(m + 1, 1)`), its action on `HypSpace m` by smooth Riemannian isometries, its Cartan decomposition `O(m + 1) · boost(t) · O(m + 1)`, its conformal action on the boundary sphere `HypSphere m`, the Busemann function and its Lipschitz property, the exact hyperbolic distance formula `cosh(hypDist x y) = -lorentzForm (hypLift x) (hypLift y)`, the global exponential diffeomorphism at the origin, and global metric isometry rigidity.

**Public declarations** (extracted from source; the module docstring lists none)

`tangentSpaceCastModel_curveVelocity`, `LorentzGroup`, `toContinuousLinearEquiv`, `coe_toContinuousLinearEquiv`, `map_lorentzForm`, `map_minkowskiNormSq`, `time_pos_of_norm_le`, `mapsTo_futureCone`, `one_apply`, `mul_apply`, `inv_apply_apply`, `apply_inv_apply`, `map_hypLift_mem_hyperboloid`, `ofWithMetric_smul`, `hypLift_smul`, `toIsom`, `toIsom_apply`, `ofOrthogonal`, `ofOrthogonal_apply`, `ofOrthogonal_smul`, `boost`, `boost_apply`, `boost_zero`, `boost_add`, `boost_neg`, `exists_linearIsometryEquiv_single_zero`, `exists_smul_hypOrigin_eq`, `exists_ofOrthogonal_of_smul_hypOrigin`, `cartan_decomposition`, `HypSphere`, `hypSphere_norm`, `lorentzFactor`, `lorentzFactor_pos`, `smulSphere`, `smul_sphere_coe`, `lorentz_apply_null`, `lorentzFactor_mul`, `lorentzFactor_ofOrthogonal`, `ofOrthogonal_smul_sphere`, `lorentzFactor_boost` …

**Literature-linked results**

- *theorem, close match* — Isometric action and KAK decomposition of O⁺(m + 1, 1), Lipschitz bound for Busemann functions, hyperbolic law of cosines, global exponential diffeomorphism, and global metric isometry rigidity. (55 declarations; Besson, Courtois & Gallot 1995; Mostow 1968)

**Sources**: [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Mostow 1968](https://doi.org/10.1007/bf02684590), *Quasi-conformal mappings in n-space and the rigidity of hyperbolic space forms*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Local Metric Isometries, Lipschitz Path Lifting, and Complete Uniformization

`PaperLib.Topology.GeometricManifolds.MetricCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/MetricCompleteness.lean) · 55 public theorems · 11 definitions · 1,145 lines

Flags: 1 formalization caveat

This module develops local metric isometries, uniform local isometry radii, unique Lipschitz path lifting on complete metric spaces, the covering and global isometry theorems into locally Lipschitz-star-shaped spaces, and Kleinian uniformization of complete metric `(G, X)`-manifolds.

**Main declarations**

- `Metric.IsLocalMetricIsometry`, `Metric.HasUniformLocalIsometryRadius`, `Metric.IsLocalMetricIsometry.localBallIsometryEquiv`, `Metric.IsLocalMetricIsometry.localBallOpenPartialHomeomorph`
- `Metric.IsLocalMetricIsometry.lipschitzWith_of_lift`, `Metric.IsLocalMetricIsometry.eq_of_lift`, `Metric.IsLocalMetricIsometry.existsUnique_continuous_lift_Icc`, `Metric.IsLocalMetricIsometry.lipschitzLift`
- `Metric.IsLocallyLipschitzStarShaped`, `Metric.IsLocalMetricIsometry.isCoveringMap`, `Metric.IsLocalMetricIsometry.isHomeomorph`, `Metric.IsLocalMetricIsometry.exists_isometryEquiv`
- `TauCeti.devHomeomorph`, `TauCeti.holonomy_injective_of_complete`, `TauCeti.isQuotientCoveringMap_holonomyQuotient`, `TauCeti.uniformizationHomeomorph`, `TauCeti.exists_chartedSpace_hasGroupoid_smulGroupoid_of_complete`

**Literature-linked results**

- *theorem, close match* — Covering-map theorem for uniform-radius local metric isometries on complete spaces, global isometry on simply connected targets, and complete metric (G, X)-manifold uniformization. (55 declarations; Ehresmann 1936; Thurston 1997)

**Sources**: [Ehresmann 1936](https://zbmath.org/2530237), *Sur les espaces localement homogènes*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*


### Mostow Rigidity

`PaperLib.Topology.GeometricManifolds.MostowRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/MostowRigidity.lean) · 23 public theorems · 2 definitions · 502 lines

Formalization of George Mostow's strong rigidity theorem for closed hyperbolic manifolds of dimension at least three (`TauCeti.MostowRigidity`; Mostow 1968, 1973; Prasad 1973; Ratcliffe Theorem 11.8.5), together with:

1. Pullback bridges, base-case witnesses, and hypothesis-failure examples:
- pullback of a bundled `HyperbolicMetric` along a smooth diffeomorphism `Φ : M ≃ₘ^∞⟮I, J⟯ N`, the induced `RiemannianIsometry`, and preservation of `hypVolumeOfMetric`;
- reflexive self-isometry of every `HyperbolicMetric`, conformal uniqueness and area of hyperbolic metrics on closed surfaces in dimension `2`, the complete hyperbolic 3-manifold `UpperHalfSpace (EuclideanSpace ℝ (Fin 2))` with nontrivial similarity self-isometries, vanishing of `hypVolumeOfMetric` on empty manifolds, and nonnegativity and strict positivity of hyperbolic volume on compact manifolds;
- examples violating the dimension (`3 ≤ finrank`), compactness (`UpperHalfSpace (EuclideanSpace ℝ (Fin 2))`), and connectedness (`Bool × S³`) hypotheses.
2. Mostow's strong rigidity theorem (`TauCeti.mostow_rigidity`).
3. Consequences of Mostow rigidity:
- fixed-manifold Mostow rigidity, pairwise isometry of hyperbolic metrics, metric-independence and diffeomorphism invariance of `hypVolume`, and promotion of diffeomorphisms between closed hyperbolic manifolds of dimension at least three to Riemannian isometries.

**Main declarations**

- **Pullback bridges & base-case witnesses**: `TauCeti.hyperbolicMetricPullback`, `TauCeti.hyperbolicMetricPullback_metric`, `TauCeti.hyperbolicMetricPullbackIsometry`, `TauCeti.toDiffeomorph_hyperbolicMetricPullbackIsometry`, `TauCeti.coe_hyperbolicMetricPullbackIsometry`, `TauCeti.hypVolumeOfMetric_pullback_of_diffeomorph`, `TauCeti.nonempty_hyperbolicMetric_isometry_refl`, `TauCeti.hypVolumeOfMetric_eq_of_conformal_dim_two`, `TauCeti.isHyperbolic_upperHalfSpace_three`, `TauCeti.exists_nontrivial_isometry_upperHalfSpace_three`, `TauCeti.hypVolumeOfMetric_empty_eq_zero`, `TauCeti.hypVolume_nonneg_witness`, `TauCeti.hypVolumeOfMetric_pos`, `TauCeti.hypVolume_pos`.
- **Hypothesis-failure examples**: `TauCeti.not_three_le_finrank_euclideanSpace_two`, `TauCeti.not_compactSpace_upperHalfSpace_three`, `TauCeti.not_connectedSpace_bool_prod_of_nonempty`, `TauCeti.not_connectedSpace_bool_prod_sphere_three_mostow`.
- **Main theorem**: `TauCeti.mostow_rigidity`.
- **Corollaries of Mostow rigidity**: `TauCeti.mostow_isMostowRigid`, `TauCeti.mostow_nonempty_isometry`, `TauCeti.mostow_hypVolumeOfMetric_eq`, `TauCeti.mostow_hypVolume_eq_hypVolumeOfMetric`, `TauCeti.mostow_hypVolume_eq_of_diffeomorph`, `TauCeti.mostow_exists_riemannianIsometry_of_diffeomorph`.

**Literature-linked results**

- *theorem, close match* — Mostow strong rigidity in dimension ≥ 3, pairwise isometry of hyperbolic metrics, diffeomorphism invariance of hyperbolic volume, promotion of diffeomorphisms to Riemannian isometries, and dimension/compactness sharpness counterexamples. (23 declarations; Mostow 1968; Prasad 1973; Besson, Courtois & Gallot 1995)

**Sources**: [Mostow 1968](https://doi.org/10.1007/bf02684590), *Quasi-conformal mappings in n-space and the rigidity of hyperbolic space forms*; [Prasad 1973](https://doi.org/10.1007/bf01418789), *Strong rigidity of Q-rank 1 lattices*; [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Mostow 1973](https://openalex.org/W1480611223), *Strong Rigidity of Locally Symmetric Spaces*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Proof of Mostow's Strong Rigidity Theorem via Besson–Courtois–Gallot

`PaperLib.Topology.GeometricManifolds.MostowRigidityProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/MostowRigidityProof.lean) · 1 public theorems · 5 definitions · 1,368 lines

This file completes the Besson–Courtois–Gallot (BCG) proof of Mostow's strong rigidity theorem (`TauCeti.MostowRigidity`) for closed connected boundaryless hyperbolic manifolds of dimension `n ≥ 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`mostow_rigidity_proof`

**Literature-linked results**

- *theorem, exact match* — Complete Besson-Courtois-Gallot proof of Mostow's strong rigidity theorem for closed connected boundaryless hyperbolic manifolds of dimension n ≥ 3. (1 declaration; Besson, Courtois & Gallot 1995; Mostow 1968)

**Sources**: [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Mostow 1968](https://doi.org/10.1007/bf02684590), *Quasi-conformal mappings in n-space and the rigidity of hyperbolic space forms*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Mostow 1973](https://openalex.org/W1480611223), *Strong Rigidity of Locally Symmetric Spaces*


### The Poincaré Homology Sphere and Three-Manifold Sharpness Witnesses

`PaperLib.Topology.GeometricManifolds.PoincareHomologySphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/PoincareHomologySphere.lean) · 44 public theorems · 48 definitions · 1,188 lines

Construction (under standard Lean axioms) of the binary icosahedral group $2I \le S^3(\mathbb{H})$ (finite, perfect, order $120$, acting freely by analytic orientation-preserving isometries on $S^3 \subset \mathbb{H}$) and its orbit quotient, the **Poincaré homology sphere** $\Sigma(2, 3, 5) = S^3 / 2I$, together with $S^3$ base-case witnesses and non-compact, disconnected, and lens-space three-manifold sharpness witnesses.

**Main declarations**

- `TauCeti.factFinrankQuaternion`, `TauCeti.sphereQuaternionHomeomorph`, `TauCeti.quaternionLeftMulIsom`: `S³(ℍ) ≃ₜ S³(ℝ⁴)` and left multiplication by `unitary ℍ[ℝ]`.
- `TauCeti.icosianX`, `TauCeti.icosianY`, `TauCeti.binaryIcosahedralGroup`, `TauCeti.card_binaryIcosahedralGroup`, `TauCeti.subsingleton_abelianization_binaryIcosahedralGroup`: generators of `2I`, relations `x^3 = y^5 = (xy)^2 = -1`, order `120`, perfectness, and free analytic isometric action on `S³`.
- `TauCeti.PoincareHomologySphere` and its API (`mk`, `isQuotientCoveringMap_mk`, `isClosedConnectedThreeManifold`, `hasGeometricStructure_spherical`, `fundamentalGroupMulEquiv`, `card_fundamentalGroup`, `nontrivial_fundamentalGroup`, `not_simplyConnectedSpace`, `isEmpty_homeomorph_sphere_three`, `subsingleton_singularHomology_one`, `orientable`, `isHomologySphere_rat`).
- `TauCeti.simplyConnectedSpace_sphere_three`, `TauCeti.isClosedConnectedThreeManifold_sphere_three`, `TauCeti.orientable_sphere_three`, `TauCeti.hasGeometricStructure_spherical_sphere_three`, `TauCeti.isEmpty_homeomorph_euclideanSpace_three_sphere_three`, `TauCeti.isEmpty_homeomorph_puncturedEuclidean_three_sphere_three`, `TauCeti.isEmpty_homeomorph_bool_prod_sphere_three`, `TauCeti.isEmpty_homeomorph_lensSpace_sphere_three`: `S³` base-case and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Order 120 and perfectness ([2I, 2I] = 2I) of the binary icosahedral group, real-analytic spherical manifold structure, fundamental group 2Iᵐᵒᵖ, integral homology-sphere property, and non-homeomorphism to S³. (44 declarations; Poincaré 1904; Kirby & Scharlemann 1979)

**Sources**: [Poincaré 1904](https://doi.org/10.1007/bf03014091), *Cinquième complément à l'Analysis situs*; [Kirby & Scharlemann 1979](https://doi.org/10.1016/b978-0-12-158860-1.50015-0), *Eight faces of the Poincaré homology 3-sphere*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*


### Analytical Group Actions, Local Rigidity, and `(G, X)`-Maps

`PaperLib.Topology.GeometricManifolds.RigidAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/RigidAction.lean) · 72 public theorems · 10 definitions · 1,095 lines

This module develops locally rigid (*analytical*) group actions, unique connected extension in Thurston's pseudogroup `TauCeti.smulGroupoid G X`, and the functoriality and analytic-continuation rigidity of `(G, X)`-maps between `(G, X)`-manifolds.

**Main declarations**

- `TauCeti.IsAnalyticalSMul`, `TauCeti.IsAnalyticalVAdd`, `TauCeti.isAnalyticalSMul_iff`, `TauCeti.eq_of_smul_eventuallyEq_nhds`, `TauCeti.isAnalyticalSMul_iff_eq_one_of_eqOn_isOpen`, `TauCeti.IsAnalyticalSMul.toFaithfulSMul`, `TauCeti.piecewiseScaleHomeomorph`, `TauCeti.piecewiseScaleZPowersMulEquiv`, `TauCeti.not_isAnalyticalSMul_zpowers_piecewiseScaleHomeomorph`, `TauCeti.not_isAnalyticalSMul_homeomorph_real`, `TauCeti.not_isAnalyticalVAdd_additive_homeomorph_real`
- `AffineEquiv.applyMulAction`, `ContinuousAffineEquiv.instGroup`, `ContinuousAffineEquiv.applyMulAction`, `ContinuousLinearEquiv.applyMulAction`, `LinearIsometryEquiv.applyMulAction`
- `TauCeti.existsUnique_smul_eventuallyEq`, `TauCeti.localSMulElem`, `TauCeti.isLocallyConstant_localSMulElem`, `TauCeti.existsUnique_smul_eqOn_of_isConnected`, `TauCeti.existsUnique_eventuallyEq_nhds_connectedComponentIn`, `TauCeti.existsUnique_smul_eqOn_of_isOpen_connectedComponentIn`, `TauCeti.existsUnique_smul_eqOn_connectedComponentIn`, `TauCeti.existsUnique_smul_eqOn_source_of_mem_smulGroupoid`
- `IsLocalHomeomorph.hasGroupoid_chartedSpaceComap`, `IsLocalHomeomorph.isSMulChartedMap_chartedSpaceComap`, `IsLocalHomeomorph.isSMulChartedMap_of_comp`
- `TauCeti.IsSMulChartedMapAt`, `TauCeti.IsSMulChartedMap`, `TauCeti.isSMulChartedMapAt_iff_of_mem_atlas`, `TauCeti.isSMulChartedMapAt_model_iff`, `TauCeti.IsSMulChartedMap.isLocalHomeomorph`, `TauCeti.IsSMulChartedMap.eq_of_eventuallyEq`, `TauCeti.existsUnique_smul_comp_of_isSMulChartedMap`, `TauCeti.developingHolonomyHom`, `TauCeti.developingHolonomyHom_const_smul`, `TauCeti.not_isSMulChartedMapAt_const_zero_real`, `TauCeti.not_isSMulChartedMap_const_zero_real`

**Literature-linked results**

- *theorem, close match* — Identity-principle uniqueness on connected spaces, analytical instances for linear and affine isomorphisms, groupoid functoriality and rigidity of (G, X)-maps, and uniqueness of developing holonomy. (72 declarations; Ehresmann 1936; Zimmer 1986)

**Sources**: [Ehresmann 1936](https://zbmath.org/2530237), *Sur les espaces localement homogènes*; [Zimmer 1986](https://doi.org/10.1007/bf01394415), *On the automorphism group of a compact Lorentz manifold and other geometric manifolds*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*; [Goldman 2022](https://doi.org/10.1090/gsm/227), *Geometric Structures on Manifolds*


### Visual Measures and Conformal Transformation Law on `∂ℍ^{m+1}`

`PaperLib.Topology.GeometricManifolds.VisualMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeometricManifolds/VisualMeasure.lean) · 19 public theorems · 6 definitions · 1,000 lines

This file develops the normalized round measure `sphereMeasure m` on the visual boundary sphere `HypSphere m = S^m ⊂ ℝ^{m+1}` and the family of visual (Patterson–Sullivan) probability measures `visualMeasure x` parametrized by `x ∈ HypSpace m`: `d(visualMeasure x)(θ) = exp(-m · busemann x θ) d(sphereMeasure m)(θ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`abs_det_linearIsometryEquiv`, `continuous_lorentzAction_sphere`, `lorentzSphereHomeo`, `lorentzSphereHomeo_apply`, `lorentzSphereHomeo_symm`, `continuous_busemann_snd`, `continuous_lorentzFactor`, `sphereMeasure`, `nullSingletonClass_sphereMeasure`, `sphereMeasure_image_lorentzGroup`, `sphereMeasure_map_lorentzGroup`, `sphereMeasure_map_ofOrthogonal`, `integral_sphereMeasure_id`, `integral_inner_mul_inner_sphereMeasure`, `visualMeasure`, `visualMeasure_hypOrigin`, `busemann_smul_hypOrigin`, `visualMeasure_smul_hypOrigin`, `visualMeasure_map_lorentzGroup`, `nullSingletonClass_visualMeasure`, `nullSingletonClass_map_homeomorph`, `integral_visualMeasure`

**Literature-linked results**

- *theorem, close match* — Conformal Jacobian transformation law under O⁺(m + 1, 1), O(m + 1)-invariance, first and second moments of the round measure, Lorentz equivariance, and atomlessness of visual measures. (19 declarations; Patterson 1976; Sullivan 1979; Besson, Courtois & Gallot 1995)

**Sources**: [Patterson 1976](https://doi.org/10.1007/bf02392046), *The limit set of a Fuchsian group*; [Sullivan 1979](https://doi.org/10.1007/bf02684773), *The density at infinity of a discrete group of hyperbolic motions*; [Besson, Courtois & Gallot 1995](https://doi.org/10.1007/bf01897050), *Entropies et rigidités des espaces localement symétriques de courbure strictement négative*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


