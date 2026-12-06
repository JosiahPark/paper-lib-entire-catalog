# Homotopy

Area `PaperLib.Topology.Homotopy` of DeepMind's PaperLib: 32 modules, 1,869 public theorems, 700 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CWConnectednessBounds` | 26 | Connectedness and Homotopic CW-Dimension Upper Bounds for LS Category and TC |
| `CWTopologicalComplexity` | 12 | CW Complexes, Product Inequalities, and Connectivity Bounds for LS Category and TC |
| `ClosedCategory` | 51 | Closed Lusternik–Schnirelmann Category and ANR Neighborhood Stability |
| `CofiberGluing` | 59 | Cofiber Homotopy Invariance and Gluing for Homotopy Pushouts |
| `CupLengthComplexity` | 30 | Zero-Divisors Cup-Length Bound and Topological Complexity of Spheres |
| `DoldFibration/Basic` | 31 | Dold's Characterization, Fiber Invariance, and Operations on h-Fibrations |
| `DoldFibration/Defs` | 47 | Fiber Homotopy and the Weak Covering Homotopy Property |
| `DoldFibration/Lifting` | 34 | Unique Path Lifting, Weak Homotopy Lifting, and Homotopically Lifting Functions |
| `EquivariantDescent` | 71 | Equivariant Homotopy Equivalences, Fixed-Point Functors, and Orbit Descent |
| `EuclideanNeighborhoodRetract` | 18 | Euclidean Neighborhood Retracts and Local Euclidean Neighborhood Retracts |
| `FiniteSpace/SimplicialJoin` | 63 | Dominated Vertices, Simplicial Joins, and Ordinal-Sum Order Complexes |
| `FiniteSpace/SimplicialLSCat` | 20 | Unreduced Simplicial LS-Category and Finite-Space Comparison Inequalities |
| `FundamentalTwoGroupoid` | 31 | The Fundamental 2-Groupoid Bicategory and Track-Discrete Spaces |
| `GeodesicComplexity` | 53 | Locally Compact Partitions, Motion-Planning Partitions, and Geodesic Complexity |
| `HigherTopologicalComplexity` | 68 | Higher Topological Complexity and Map Topological Complexity |
| `HomotopicDistance` | 83 | Higher Homotopic Distance |
| `HomotopyLimit` | 98 | Topological Homotopy Pullbacks and Homotopy Pushouts |
| `HomotopyPushoutSquare` | 12 | Two-Dimensional Homotopy Assembly for Homotopy Pushouts |
| `Isovariant` | 110 | Isovariant Maps, Isotropy Strata, and Fixed-Point Complements |
| `JoinGluing` | 31 | Two-Point Gluing, CW Subcomplex Pushouts, and Homotopy Extension Upgrades |
| `LipschitzPath` | 162 | Bundled Lipschitz Paths, Lipschitz Homotopies, and Lipschitz Groupoids |
| `OrbitCategory` | 69 | Bredon Orbit Categories, Elmendorf Fixed-Point Diagrams, and Bredon Weak Equivalences |
| `OrbitSimpleConnected` | 102 | Group-Orbit Open Covers, Affine Braid Groups, and Simple Connectedness |
| `PathTrack` | 86 | Path 2-Homotopies, Tracks, and Convex Cube Parameter Interpolation |
| `RelativeTopologicalComplexity` | 77 | Relative Topological Complexity and Strict Sectional Category |
| `SectionalCategory` | 62 | Schwarz Sectional Category and Farber Topological Complexity |
| `Shape/Basic` | 78 | Mardešić's Shape Category of Topological Spaces and Pro-ANR Resolutions |
| `Shape/Equivariant` | 92 | Equivariant Shape Theory and Morita's Pro-$G$-ANR Bridge |
| `Shape/EquivariantResolution` | 34 | Equivariant Resolutions, Alexandroff Ambient Spaces, and Associated Inverse Systems |
| `SphereConeBall` | 38 | Unreduced Cone over a Sphere, Closed-Ball Adjunction Spaces, and Radial Collar Equivalence |
| `ThinGroupoid` | 60 | Thin Loops, Thin Equivalence, and the Thin Fundamental Groupoid |
| `WedgeSum` | 61 | CW Complex Structure, Homotopy Extension, and Homotopy Invariance for Wedge Sums |

### Connectedness and Homotopic CW-Dimension Upper Bounds for LS Category and TC

`PaperLib.Topology.Homotopy.CWConnectednessBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/CWConnectednessBounds.lean) · 26 public theorems · 17 definitions · 1,468 lines

This module defines $q$-connectedness (`TopologicalComplexity.IsQConnected`), the cellular dimension of a CW complex (`TopologicalComplexity.cwComplexDim`), and the homotopic CW-dimension of a topological space (`TopologicalComplexity.homotopicDim`), and proves the classical cellular compression and dimensional upper bounds for Lusternik--Schnirelmann category and Farber topological complexity:

- For a $q$-connected CW complex $C$, the inclusion of its $r$-skeleton $\mathrm{skeletonLT}\,C\,r \hookrightarrow C$ is nullhomotopic whenever $r \le q + 1$ (`TopologicalComplexity.nullhomotopic_inclusion_skeletonLT_of_isQConnected`).
- Consequently, $\mathrm{cat}_0(C) \le \lfloor \dim C / (q + 1) \rfloor + 1$ and $\mathrm{cat}(Y) \le \lfloor \mathrm{hdim}(Y) / (q + 1) \rfloor$ for every $q$-connected space $Y$ (`TopologicalComplexity.lsCategoryCount_le_of_isQConnected_of_cwComplex`, `TopologicalComplexity.lsCategoryCount_le_of_isQConnected`, `TopologicalComplexity.normalizedLSCategory_le_of_isQConnected`).
- Combining the Lusternik--Schnirelmann dimensional bound with Farber's product bound yields $\mathrm{TC}_0(Y) \le \lfloor 2\,\mathrm{hdim}(Y) / (q + 1) \rfloor + 1$ and $\mathrm{TC}(Y) \le \lfloor 2\,\mathrm{hdim}(Y) / (q + 1) \rfloor$ (`TopologicalComplexity.topologicalComplexityCount_le_of_isQConnected_of_cwComplex`, `TopologicalComplexity.topologicalComplexity_le_of_isQConnected_of_cwComplex`), specializing on every positive-dimensional sphere $S^d$ ($d \ge 1$) to $\mathrm{TC}_0(S^d) \le 3$ and $\mathrm{TC}(S^d) \le 2$ (`TopologicalComplexity.topologicalComplexityCount_sphere_le`, `TopologicalComplexity.topologicalComplexity_sphere_le`).

**Main declarations**

- `TopologicalComplexity.IsQConnected`, `TopologicalComplexity.isQConnected_def`, `TopologicalComplexity.isQConnected_iff`, `TopologicalComplexity.IsQConnected.nonempty`, `TopologicalComplexity.IsQConnected.subsingleton_homotopyGroup`, `TopologicalComplexity.IsQConnected.mono`, `TopologicalComplexity.IsQConnected.pathConnectedSpace`, `ContinuousMap.HomotopyEquiv.isQConnected_iff`, `TopologicalComplexity.IsQConnected.prod`, `TopologicalComplexity.isQConnected_sphere`: $q$-connected topological spaces and invariance properties.
- `TopologicalComplexity.cwComplexDim`, `TopologicalComplexity.cwComplexDim_def`, `TopologicalComplexity.cwComplexDim_le_iff`, `TopologicalComplexity.cwComplexDim_sphere`, `TopologicalComplexity.cwComplexDim_prod_le`, `TopologicalComplexity.homotopicDim`, `TopologicalComplexity.homotopicDim_def`, `TopologicalComplexity.homotopicDim_le_of_homotopyEquiv`, `ContinuousMap.HomotopyEquiv.homotopicDim_eq`, `TopologicalComplexity.homotopicDim_sphere_le`: cellular dimension and homotopic CW-dimension.
- `TopologicalComplexity.nullhomotopic_inclusion_skeletonLT_of_isQConnected`, `TopologicalComplexity.lsCategoryCount_skeletonLT_le_of_isQConnected`, `TopologicalComplexity.lsCategoryCount_le_of_isQConnected_of_cwComplex`, `TopologicalComplexity.lsCategoryCount_le_of_isQConnected`, `TopologicalComplexity.normalizedLSCategory_le_of_isQConnected`, `TopologicalComplexity.topologicalComplexityCount_le_of_isQConnected_of_cwComplex`, `TopologicalComplexity.topologicalComplexity_le_of_isQConnected_of_cwComplex`, `TopologicalComplexity.topologicalComplexityCount_sphere_le`, `TopologicalComplexity.topologicalComplexity_sphere_le`: cellular compression and dimensional upper bounds for Lusternik--Schnirelmann category and Farber topological complexity.

**Literature-linked results**

- *theorem, exact match* — q-connectedness predicate, cellular CW dimension, and homotopic CW dimension. (3 declarations; Cornea, Lupton, Oprea & Tanré 2003; Farber 2008; Hatcher 2002)
- *theorem, exact match* — Nullhomotopy of low-dimensional skeleta of q-connected CW complexes and connectivity/dimension upper bounds for LS category and Farber topological complexity (including spheres). (5 declarations; Cornea, Lupton, Oprea & Tanré 2003; Farber 2008; Farber 2003)

**Sources**: [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [Farber 2008](https://doi.org/10.4171/054), *Invitation to Topological Robotics*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Farber 2003](https://doi.org/10.1007/s00454-002-0760-9), *Topological Complexity of Motion Planning*


### CW Complexes, Product Inequalities, and Connectivity Bounds for LS Category and TC

`PaperLib.Topology.Homotopy.CWTopologicalComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/CWTopologicalComplexity.lean) · 12 public theorems · 6 definitions · 831 lines

This module proves the normality of Hausdorff CW complexes, Ostrand's open-partition shrinking lemma, and the product subadditivity inequalities for Schwarz sectional category, Lusternik--Schnirelmann category, and Farber topological complexity.

**Main declarations**

- `TopologicalComplexity.normalSpace_of_cwComplex`: every CW complex in a Hausdorff ambient space is a normal topological space.
- `TopologicalComplexity.exists_levelwiseDisjoint_openCover_of_normalSpace`: Ostrand's open-partition shrinking lemma for finite open covers of normal spaces.
- `ContinuousMap.HasStrictSectionOn.iUnion_of_pairwiseDisjoint`, `ContinuousMap.HasHomotopySectionOn.iUnion_of_pairwiseDisjoint`: gluing strict and homotopy sections across pairwise disjoint open sets.
- `TopologicalComplexity.sectionalCategoryCount_prod_le`, `TopologicalComplexity.sectionalCategory_prod_le`, `TopologicalComplexity.lsCategoryCount_prod_le`, `TopologicalComplexity.normalizedLSCategory_prod_le`, `TopologicalComplexity.topologicalComplexityCount_prod_le`, `TopologicalComplexity.topologicalComplexity_prod_le`, `TopologicalComplexity.topologicalComplexityCount_prod_le_of_cwComplex`, `TopologicalComplexity.topologicalComplexity_prod_le_of_cwComplex`: product inequalities for sectional category, Lusternik--Schnirelmann category, and topological complexity.

**Literature-linked results**

- *theorem, exact match* — Normality of CW complexes, Ostrand's open-cover shrinking lemma, and product inequalities secat(p × q) ≤ secat(p) + secat(q), cat(X × Y) ≤ cat(X) + cat(Y), and TC(X × Y) ≤ TC(X) + TC(Y). (6 declarations; Lundell & Weingram 1969; Ostrand 1971; Cornea, Lupton, Oprea & Tanré 2003; Farber 2003)

**Sources**: [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [Farber 2008](https://doi.org/10.4171/054), *Invitation to Topological Robotics*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Ostrand 1971](https://doi.org/10.1016/0016-660x(71)90093-6), *Covering dimension in general spaces*; [Farber 2003](https://doi.org/10.1007/s00454-002-0760-9), *Topological Complexity of Motion Planning*; [Schwarz 1966](https://doi.org/10.1090/trans2/055/03), *The genus of a fiber space*


### Closed Lusternik–Schnirelmann Category and ANR Neighborhood Stability

`PaperLib.Topology.Homotopy.ClosedCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/ClosedCategory.lean) · 51 public theorems · 10 definitions · 991 lines

Closed Lusternik–Schnirelmann categorical covers (`TauCeti.ClosedLSCategoricalCover`), the unnormalized closed Lusternik–Schnirelmann category count (`TauCeti.closedLsCategoryCount`), fundamental properties `(P1)`–`(P4)` (monotonicity, pullback/subspace transfer, finite union subadditivity, homotopy deformation invariance, homeomorphism invariance, closed convex sets, and finite disjoint closed balls in path-connected open sets), `(P5)` ANR open-neighborhood nullhomotopy extension and equality with open LS category `TauCeti.lsCategoryCount` on compact sets, Hausdorff-metric upper-semicontinuity on `TopologicalSpace.NonemptyCompacts`, and domain-authentic witnesses on `unitInterval` and `TopCat.sphere 1`.

**Main declarations**

- `TauCeti.ClosedLSCategoricalCover`, `TauCeti.closedLsCategoryCount`: closed categorical covers and unnormalized closed LS category count in `ℕ∞`.
- `TauCeti.closedLsCategoryCount_mono`, `TauCeti.closedLsCategoryCount_le_of_mapsTo`, `TauCeti.closedLsCategoryCount_subtype_le`, `TauCeti.closedLsCategoryCount_subtype_le_of_isClosed`, `TauCeti.closedLsCategoryCount_union_le`, `TauCeti.closedLsCategoryCount_biUnion_le`, `TauCeti.closedLsCategoryCount_le_of_homotopic`, `Homeomorph.closedLsCategoryCount_image`: fundamental calculus `(P1)`–`(P4)` and homeomorphism invariance.
- `TauCeti.closedLsCategoryCount_le_one_of_isClosed_convex`, `TauCeti.closedLsCategoryCount_biUnion_le_one_of_pairwiseDisjoint`, `TauCeti.closedLsCategoryCount_biUnion_closedBall_le_one`: closed convex sets and finite disjoint unions of closed balls in path-connected spaces.
- `IsAbsoluteNeighborhoodRetractForMetrizable.exists_isOpen_nullhomotopic_of_isCompact`, `IsAbsoluteNeighborhoodRetractForMetrizable.closedLsCategoryCount_eq_lsCategoryCount`, `IsAbsoluteNeighborhoodRetractForMetrizable.exists_isOpen_superset_closedLsCategoryCount_eq`, `IsAbsoluteNeighborhoodRetractForMetrizable.eventually_closedLsCategoryCount_le_of_tendsto`, `TauCeti.le_closedLsCategoryCount_of_tendsto_nonemptyCompacts`: `(P5)` ANR neighborhood extension, closed-vs-open LS category coincidence on compacts, neighborhood stability, and Hausdorff-metric upper-semicontinuity (under `TopologicalSpace`).
- `TauCeti.isAbsoluteNeighborhoodRetractForMetrizable_sphere`, `TauCeti.closedLsCategoryCount_univ_sphere`, `TauCeti.closedLsCategoryCount_univ_topCatSphere_one`, `TauCeti.closedLsCategoryCount_univ_unitInterval`, `TauCeti.exists_nontrivial_closedLsCategoryCount_witnesses`: ANR property for normed spheres and separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Finite closed nullhomotopic covers and unnormalized closed LS category count. (2 declarations; Cornea, Lupton, Oprea & Tanré 2003)
- *theorem, exact match* — Subadditivity, homotopy invariance, ANR open-neighborhood extension of closed nullhomotopic subsets, equality of closed and open LS category on metrizable ANRs, Hausdorff-convergence semicontinuity, and closed LS category of spheres. (7 declarations; Cornea, Lupton, Oprea & Tanré 2003)

**Sources**: [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*


### Cofiber Homotopy Invariance and Gluing for Homotopy Pushouts

`PaperLib.Topology.Homotopy.CofiberGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/CofiberGluing.lean) · 59 public theorems · 25 definitions · 1,217 lines

This module establishes the homotopy-invariance and gluing theorems for topological homotopy pushouts (double mapping cylinders `HomotopyPushout`), unreduced mapping cones (`TauCeti.MappingCone`), unreduced suspensions (`TauCeti.TopSuspension`), and strict pushouts along cofibrations in `TopCat`.

**Main declarations**

- **Homotopy pushout functoriality and full square homotopy invariance**:
- `HomotopyPushout.map`, `HomotopyPushout.map_def`, `HomotopyPushout.map_id`, `HomotopyPushout.map_comp`
- `HomotopyPushout.homotopyEquivLeft`, `HomotopyPushout.homotopyEquivRight`, `HomotopyPushout.homotopyEquivMid`
- `HomotopyPushout.homotopyEquivOfEquiv`: Brown's gluing lemma for double mapping cylinders under a homotopy-commutative cube of homotopy equivalences, strictly compatible with `inl` and `inr`
- **Homotopy pushout ↔ mapping cone bridge**:
- `HomotopyPushout.homeomorphMappingCone`: homeomorphism `HomotopyPushout f (const A PUnit.unit) ≃ₜ TauCeti.MappingCone f` compatible with `inl` and `MappingCone.mkBase`
- `HomotopyPushout.homotopyEquivMappingConeOfContractible`: `HomotopyPushout f g ≃ₕ TauCeti.MappingCone f` for any contractible right leg `[ContractibleSpace Y]`
- **Cofiber homotopy invariance**:
- `TauCeti.MappingCone.homotopyEquivOfHomotopySquare`: homotopy equivalence `TauCeti.MappingCone f ≃ₕ TauCeti.MappingCone f'` induced by a homotopy-commutative square of homotopy equivalences, compatible with `MappingCone.mkBase`
- `TauCeti.MappingCone.homotopyEquivOfHomotopy`: homotopic maps have homotopy equivalent mapping cones under the codomain
- **Gluing lemmas for homotopy pushouts and cofibration pushouts**:
- `HomotopyPushout.homotopyEquivLeftOfRightEquiv`, `HomotopyPushout.homotopyEquivRightOfLeftEquiv`
- `CategoryTheory.IsPushout.exists_homotopyEquiv_inl_of_isEmbedding_inl`, `CategoryTheory.IsPushout.exists_homotopyEquiv_inl_of_isEmbedding_inr`: strict pushouts along a cofibration preserve homotopy equivalences on the opposite or cofibration leg
- `HomotopyPushout.toPushout`, `HomotopyPushout.fromMappingCylinderRight`, `HomotopyPushout.isPushout_mappingCylinderRight`, `HomotopyPushout.homotopyEquivPushoutOfLeft`, `HomotopyPushout.homotopyEquivPushoutOfRight`: comparison `HomotopyPushout f.hom g.hom ≃ₕ P` for strict pushouts in `TopCat` when either leg is an embedding with the homotopy extension property
- **Suspension bridge and nontrivial witnesses**:
- `TauCeti.MappingCone.homotopyEquivTopSuspensionOfContractible`: `TauCeti.MappingCone f ≃ₕ TauCeti.TopSuspension A` when `[ContractibleSpace X]`
- Concrete `[Nontrivial]` witnesses on `Circle`, `Bool`, `ℝ`, and `PUnit`: `TauCeti.MappingCone.simplyConnectedSpace_const_circle_real`, `TauCeti.MappingCone.homotopyEquivCircleConstBoolReal`, `TauCeti.MappingCone.not_simplyConnectedSpace_const_bool_real`, `HomotopyPushout.contractibleSpace_const_circle_id`, `HomotopyPushout.homotopyEquivCircleConstBoolPUnit`, `HomotopyPushout.not_simplyConnectedSpace_const_bool_punit`

**Literature-linked results**

- *theorem, exact match* — Induced maps and homotopy equivalences on homotopy pushouts and mapping cones, comparison map to the strict pushout, and gluing homotopy equivalences along cofibrations. (9 declarations; Mather 1976; Spencer 1977; tom Dieck 2008)
- *theorem, exact match* — Pushout identification of the double mapping cylinder and benchmark simple-connectedness/contractibility witnesses. (3 declarations; Mather 1976; tom Dieck 2008)

**Sources**: [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Mather 1976](https://doi.org/10.4153/cjm-1976-029-0), *Pull-Backs in Homotopy Theory*; [Spencer 1977](https://openalex.org/W128711979), *An abstract setting for homotopy pushouts and pullbacks*


### Zero-Divisors Cup-Length Bound and Topological Complexity of Spheres

`PaperLib.Topology.Homotopy.CupLengthComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/CupLengthComplexity.lean) · 30 public theorems · 21 definitions · 1,464 lines

This module develops Farber's zero-divisors cup-length lower bound for topological complexity and computes the exact topological complexity of odd spheres together with the sharp lower bound for even spheres.

**Main declarations**

- `TopologicalComplexity.nilpotencyIndex`: the nilpotency index $\mathrm{nil}(S) \in \mathbb{N}\cup\{\infty\}$ of $S \subseteq A$, with `nilpotencyIndex_le_iff`, `natCast_add_one_le_nilpotencyIndex_iff`, `natCast_le_nilpotencyIndex_iff`, `nilpotencyIndex_eq_top_iff`, `nilpotencyIndex_mono`, `nilpotencyIndex_singleton_zero`, and `natCast_le_nilpotencyIndex_of_list_prod_ne_zero`.
- `TopologicalComplexity.diagMap`, `TopologicalComplexity.homotopic_subtypeVal_diag_comp_fst`, `TopologicalComplexity.IsZeroDivisorCupProduct`, `TopologicalComplexity.IsZeroDivisorCupProduct.exists_singularCohomologyπ_eq`, and `TopologicalComplexity.natCast_add_one_le_topologicalComplexityCount_of_singularCup_ne_zero`: Farber's cohomological lower bound in singular cohomology over any commutative ring $R$.
- `TopologicalComplexity.MultiplicativePairCohomologyTheory`, `TopologicalComplexity.singularPairCohomologyTheory`, `TopologicalComplexity.MultiplicativePairCohomologyTheory.CohomologyRing`, `TopologicalComplexity.zeroDivisors`, and `TopologicalComplexity.nilpotencyIndex_zeroDivisors_le_topologicalComplexityCount`: axiomatic multiplicative pair cohomology theories, singular cohomology instantiation, and $\mathrm{nil}(\ker \Delta^*) \le \mathrm{TC}_0(X)$.
- `TopologicalComplexity.topologicalComplexityCount_odd_sphere` and `TopologicalComplexity.three_le_topologicalComplexityCount_even_sphere`: Farber's exact $\mathrm{TC}_0(S^{2m-1}) = 2$ for $m \ge 1$ and sharp lower bound $\mathrm{TC}_0(S^{2k}) \ge 3$ for $k \ge 1$.

**Literature-linked results**

- *theorem, exact match* — Diagonal map, ideal nilpotency index in ℕ∞, abstract multiplicative pair cohomology theory with singular cohomology instance, and zero-divisors ideal ker(Δ*). (6 declarations; Farber 2003; Farber 2008)
- *theorem, exact match* — Farber's zero-divisors cup-length lower bound for topological complexity, exact value on odd spheres, and lower bound 3 on even spheres. (4 declarations; Farber 2003; Farber 2008)

**Sources**: [Farber 2008](https://doi.org/10.4171/054), *Invitation to Topological Robotics*; [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Farber 2003](https://doi.org/10.1007/s00454-002-0760-9), *Topological Complexity of Motion Planning*


### Dold's Characterization, Fiber Invariance, and Operations on h-Fibrations

`PaperLib.Topology.Homotopy.DoldFibration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/DoldFibration/Basic.lean) · 31 public theorems · 9 definitions · 816 lines

This module develops Dold's characterization of h-fibrations (`Topology.IsHFibration`) as maps fiber homotopy equivalent to Hurewicz fibrations, homotopy invariance of fibers over a path-connected base, total-space path connectedness and path-component localization, and closure under Whitney sums and disjoint unions.

**Main declarations**

- `Topology.IsHFibration.fiberHomotopyEquivEndpoint`: an h-fibration is fiber homotopy equivalent to the endpoint fibration of its mapping-path space.
- `Topology.IsHFibration.of_fiberHomotopyEquiv`: a continuous map fiber homotopy equivalent to a Hurewicz fibration is an h-fibration.
- `Topology.IsHFibration.up`: universe lifting for h-fibrations.
- `Topology.isHFibration_iff_fiberHomotopyEquiv`: characterization of h-fibrations as maps fiber homotopy equivalent to Hurewicz fibrations.
- `Topology.IsHFibration.fiberHomotopyEquiv_fibers`: homotopy equivalence of all fibers over a path-connected base.
- `Topology.IsHFibration.pathConnectedSpace_fibers` and `Topology.IsHFibration.pathConnectedSpace`: path connectedness of all fibers and of the total space when the base is path-connected and one fiber is path-connected.
- `Topology.IsHFibration.image_pathComponent_eq`, `Topology.IsHFibration.restrict_pathComponent`, `Topology.IsHFibration.restrict_image_pathComponent`, `Topology.isHFibration_of_pathComponent`, and `Topology.isHFibration_iff_pathComponent`: path-component image property and localization to path components on locally path-connected total spaces.
- `Topology.WhitneySum`: Whitney sum of an indexed family over a common base, with `whitneySum_def`, `WhitneySum.ext`, `WhitneySum.proj`, `WhitneySum.component`, `WhitneySum.fiberHomeomorph`, `WhitneySum.homeomorphNonempty`, `WhitneySum.homeomorphEmpty`, and `WhitneySum.isHFibration_proj`.
- `Topology.IsHFibration.sigmaMap`, `Topology.IsHFibration.sigma`, and `Topology.isHFibration_sigmaMk`: disjoint unions, fold maps, and summand inclusions of h-fibrations.

**Literature-linked results**

- *theorem, exact match* — Canonical fiber homotopy equivalence with the mapping-path fibration and Whitney-sum fiber product construction. (4 declarations; Dold 1963; Dold 1995)
- *theorem, exact match* — Dold's theorem equating h-fibrations with maps fiber homotopy equivalent to Hurewicz fibrations, homotopy invariance of fibers, path-component criterion, and Whitney-sum / sigma closure. (5 declarations; Dold 1963; Dold 1995)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Dold 1963](https://doi.org/10.2307/1970341), *Partitions of Unity in the Theory of Fibrations*


### Fiber Homotopy and the Weak Covering Homotopy Property

`PaperLib.Topology.Homotopy.DoldFibration.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/DoldFibration/Defs.lean) · 47 public theorems · 4 definitions · 611 lines

This module introduces fiberwise homotopy relative to a continuous map `p : C(E, B)` (`ContinuousMap.FiberHomotopic`), the weak covering homotopy property (`Topology.HasWeakCoveringHomotopyProperty`), and Dold / h-fibrations (`Topology.IsHFibration`), together with their basic equivalence, composition, product, restriction, and witness APIs.

**Main declarations**

- `ContinuousMap.FiberHomotopic`: fiberwise homotopy `f₀ ≃_p f₁` relative to `p : C(E, B)`, with `fiberHomotopic_def`, `fiberHomotopic_iff`, `fiberHomotopic_iff_exists_homotopy`, equivalence-relation lemmas (`refl`, `symm`, `trans`), and composition lemmas (`comp_base`, `precomp`, `postcomp`).
- `TauCeti.FiberHomotopyEquiv.ofFiberHomotopic`: constructor for `TauCeti.FiberHomotopyEquiv` from fiberwise homotopies `g ∘ f ≃_{p₁} id` and `f ∘ g ≃_{p₂} id`.
- `Topology.HasWeakCoveringHomotopyProperty`: weak covering homotopy property with respect to a test space `A`, with `hasWeakCoveringHomotopyProperty_iff_fiberHomotopic` and `hasWeakCoveringHomotopyProperty_iff_prodRight`.
- `Topology.IsHFibration`: continuity together with the weak covering homotopy property for all test spaces in a universe `w`, with `isHFibration_iff`, `IsHFibration.down`, `TauCeti.IsHurewiczFibration.isHFibration`, `Homeomorph.isHFibration`, `isHFibration_of_subsingleton`, `isHFibration_fst`, `IsHFibration.comp`, `IsHFibration.prodMap`, `IsHFibration.restrictPreimage`, `IsHFibration.comp_subtypeVal`, and `[Nontrivial]` witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Fiberwise homotopy equivalence relation, weak covering homotopy property, and Dold h-fibration predicate. (4 declarations; Dold 1963; Dold 1995)
- *theorem, exact match* — Every Hurewicz fibration is a Dold h-fibration, and h-fibrations are closed under composition, products, and base restriction. (5 declarations; Dold 1963; Dold 1995)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Dold 1963](https://doi.org/10.2307/1970341), *Partitions of Unity in the Theory of Fibrations*


### Unique Path Lifting, Weak Homotopy Lifting, and Homotopically Lifting Functions

`PaperLib.Topology.Homotopy.DoldFibration.Lifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/DoldFibration/Lifting.lean) · 34 public theorems · 8 definitions · 754 lines

This module develops the path-lifting properties of Dold / h-fibrations: unique path lifting (`PaperLib.Topology.HasUniquePathLifting`), weak unique path homotopy lifting (`PaperLib.Topology.HasWeakUniquePathHomotopyLifting`), the homotopically path lifting property (`PaperLib.Topology.HasHomotopicallyPathLiftingProperty`), and homotopically lifting functions (`PaperLib.Topology.IsHomotopicallyLiftingFunction`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Topology.HasUniquePathLifting`: unique path lifting (`UPL`), where continuous paths in the total space with equal projections and initial points coincide.
- `PaperLib.Topology.HasWeakUniquePathHomotopyLifting`: weak unique path homotopy lifting (`WUPHL`), where base path homotopies lift to endpoint-relative path homotopies.
- `PaperLib.Topology.HasHomotopicallyPathLiftingProperty`: homotopically path lifting (`HPL`), where every base path lifts to a total-space path whose projection is homotopic relative to `{0, 1}`.
- `PaperLib.Topology.IsHomotopicallyLiftingFunction`: continuous homotopically lifting functions on `TauCeti.MappingPathSpace`.

**Main results**

- `PaperLib.Topology.HasUniquePathLifting.eq_of_fiberHomotopic`, `PaperLib.Topology.IsHurewiczFibration.of_isHFibration_of_hasUniquePathLifting`, and `PaperLib.Topology.IsHFibration.hasUniquePathLifting_iff_fiber_const`: fiber-homotopy rigidity, upgrade of an h-fibration with `UPL` to a Hurewicz fibration, and the constant-fiber-path characterization.
- `PaperLib.Topology.IsHFibration.hasWeakUniquePathHomotopyLifting_iff_fiber_loops`, `PaperLib.Topology.HasWeakUniquePathHomotopyLifting.fiberHomotopyEquiv_iff`, permanence under composition, products, and disjoint unions (`comp`, `prodMap`, `sigmaMap`, `sigma`, `sigmaMk`), and simply-connected criteria (`hasWeakUniquePathHomotopyLifting_of_simplyConnectedSpace`, `hasWeakUniquePathHomotopyLifting_fst_of_simplyConnectedSpace`).
- `PaperLib.Topology.IsHFibration.hasHomotopicallyPathLiftingProperty`, `PaperLib.Topology.IsHFibration.exists_path_homotopic_lift`, and `PaperLib.Topology.IsHFibration.exists_homotopicallyLiftingFunction`: `HPL` and existence of a homotopically lifting function for h-fibrations.

**Literature-linked results**

- *theorem, exact match* — Unique path lifting, weak unique path-homotopy lifting, homotopically path-lifting property, and homotopically lifting functions. (4 declarations; Dold 1963; Dold 1995)
- *theorem, exact match* — Upgrade of an h-fibration with unique path lifting to a Hurewicz fibration, totally path-disconnected fiber criterion, and existence of homotopically lifting functions. (5 declarations; Dold 1963; Dold 1995)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dold 1963](https://doi.org/10.2307/1970341), *Partitions of Unity in the Theory of Fibrations*


### Equivariant Homotopy Equivalences, Fixed-Point Functors, and Orbit Descent

`PaperLib.Topology.Homotopy.EquivariantDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/EquivariantDescent.lean) · 71 public theorems · 20 definitions · 859 lines

This module develops bundled $G$-equivariant homotopy equivalences (`EquivariantHomotopyEquiv`), subgroup fixed-point functors ($X \mapsto X^H$, $f \mapsto f^H$), orbit space universal descent and homotopy invariance ($X \mapsto X / G$), and the homogeneous orbit--fixed-point adjunction $\mathrm{Map}_G((G / H) \times A, X) \simeq C(A, X^H)$ (`MulAction.OrbitProd`, `EquivariantMap.orbitProdAdjEquiv`).

**Main declarations**

- `EquivariantHomotopyEquiv`, `EquivariantHomotopyEquiv.refl`, `EquivariantHomotopyEquiv.symm`, `EquivariantHomotopyEquiv.trans`, `EquivariantHomotopyEquiv.ofEquivariantHomeomorph`, `EquivariantHomotopyEquiv.toHomotopyEquiv`, `EquivariantHomotopyClasses.equivOfHomotopyEquivLeft`, `EquivariantHomotopyClasses.equivOfHomotopyEquivRight`: bundled $G$-equivariant homotopy equivalences and their induced bijections on equivariant homotopy classes $[X, Y]^G$.
- `MulAction.mem_fixedPoints_subgroup_iff_le_stabilizer`, `MulAction.isClosed_fixedPoints_subgroup`, `EquivariantMap.fixedPointMap`, `EquivariantHomeomorph.fixedPointHomeomorph`, `EquivariantHomotopy.fixedPointHomotopy`, `EquivariantHomotopyEquiv.fixedPointHomotopyEquiv`: stabilizer and closedness properties of subgroup fixed points $X^H$ and functorial restriction of equivariant maps, homeomorphisms, homotopies, and homotopy equivalences.
- `MulAction.orbitProj`, `MulAction.orbitLift`, `EquivariantMap.orbitMap`, `EquivariantHomeomorph.orbitHomeomorph`, `EquivariantHomotopy.orbitHomotopy`, `EquivariantHomotopyEquiv.orbitHomotopyEquiv`: orbit quotient descent and induced homeomorphisms, homotopies, and homotopy equivalences on $X / G$.
- `MulAction.OrbitProd`, `EquivariantMap.orbitProdAdjEquiv`: the homogeneous product $(G / H) \times A$ with discrete left coset space $G / H$ and trivial $G$-action on $A$, and the evaluation bijection $\mathrm{Map}_G((G / H) \times A, X) \simeq C(A, X^H)$.

**Literature-linked results**

- *theorem, exact match* — Equivariant homotopy equivalences, fixed-point and orbit-space functors, and the homogeneous-space adjunction Map_G((G/H) × A, X) ≃ C(A, X^H). (9 declarations; tom Dieck 1987; Bredon 1967)
- *theorem, exact match* — Closedness of fixed-point loci in Hausdorff G-spaces, homotopy functoriality of fixed points, and quotient universal property of the orbit projection. (4 declarations; tom Dieck 1987; Bredon 1967)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Bredon 1967](https://doi.org/10.1007/bfb0082690), *Equivariant Cohomology Theories*


### Euclidean Neighborhood Retracts and Local Euclidean Neighborhood Retracts

`PaperLib.Topology.Homotopy.EuclideanNeighborhoodRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/EuclideanNeighborhoodRetract.lean) · 18 public theorems · 4 definitions · 442 lines

This module develops the general topological theory of Euclidean neighborhood retracts (`ENR`) and local Euclidean neighborhood retracts (`local ENR`) for arbitrary universe-polymorphic topological spaces `T : Type*`.

**Main declarations**

- `EuclideanRetract.IsEuclideanNeighborhoodRetract`: a topological space `T` admitting a topological embedding `ι : T → EuclideanSpace ℝ (Fin N)` together with an open neighborhood `U ⊇ Set.range ι` and a continuous retraction `r : U → T` satisfying `r ⟨ι t, _⟩ = t`.
- `EuclideanRetract.isEuclideanNeighborhoodRetract_iff_image_retract`: equivalence with Borsuk's classical image formulation (`Set.range ι` is a neighborhood retract inside `ℝ^N`).
- `EuclideanRetract.IsLocalENR`, `EuclideanRetract.isLocalENR_iff_exists_nhds`: spaces in which every point possesses an open (equivalently arbitrary) `ENR` neighborhood.
- `EuclideanRetract.IsEuclideanNeighborhoodRetract.of_isOpen`, `EuclideanRetract.IsLocalENR.of_isOpen`: stability of `ENR` and `local ENR` under passing to open subspaces.
- `EuclideanRetract.isEuclideanNeighborhoodRetract_euclideanSpace`, `EuclideanRetract.IsEuclideanNeighborhoodRetract.prod`, `EuclideanRetract.isEuclideanNeighborhoodRetract_iff_of_homeomorph`: concrete Euclidean instances, finite products, and homeomorphism invariance.
- `EuclideanRetract.IsEuclideanNeighborhoodRetract.t2Space`, `EuclideanRetract.IsEuclideanNeighborhoodRetract.secondCountableTopology`, `EuclideanRetract.IsEuclideanNeighborhoodRetract.locallyCompactSpace`, `EuclideanRetract.IsEuclideanNeighborhoodRetract.sigmaCompactSpace`, `EuclideanRetract.IsLocalENR.locallyCompactSpace`: Hausdorffness, second countability, `σ`-compactness, and local compactness of `ENR`s and `local ENR`s.

**Literature-linked results**

- *theorem, exact match* — Dold's Euclidean neighborhood retract (ENR) and local ENR predicates. (2 declarations; Dold 1995)
- *theorem, exact match* — Retract characterization, open-subset and product stability, and local compactness / second-countability of ENRs. (6 declarations; Dold 1995)

**Sources**: [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Dominated Vertices, Simplicial Joins, and Ordinal-Sum Order Complexes

`PaperLib.Topology.Homotopy.FiniteSpace.SimplicialJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/FiniteSpace/SimplicialJoin.lean) · 63 public theorems · 16 definitions · 1,075 lines

Combinatorial and geometric homotopy theory of dominated vertices and simplicial joins on `PreAbstractSimplicialComplex` and `AbstractSimplicialComplex`:

1. **Dominated vertices and strong collapse steps**: an active vertex `v` is dominated by a distinct active vertex `w` (`PaperLib.PreAbstractSimplicialComplex.IsDominatedVertexBy`) when every face containing `v` is contained in a face containing `w` (equivalently, adjoining `w` to any face containing `v` stays in the complex, and on finite complexes every maximal face containing `v` also contains `w`). Deleting a dominated vertex preserves strong homotopy type and strong collapsibility.
2. **Simplicial joins, contiguity, and strong collapsibility**: functorial join maps (`SimplicialMap.joinMap`, `SimplicialMap.joinSwap`), contiguity and strong homotopy invariance of joins, preservation of dominated vertices under joins, cone structure of joins with a single-vertex complex, and strong collapsibility of joins when either factor is strongly collapsible.
3. **Contractibility of realized finite joins**: if either factor of `K.join L` on finite vertex types has contractible weak realization, then `Realization (K.join L)` is contractible.
4. **Order complexes of lexicographic / ordinal sums**: for preorders `P` and `Q`, the order complex of `P ⊕ₗ Q` corresponds under `ofLex` to `(orderComplex P).join (orderComplex Q)`, giving strong homotopy equivalence and a canonical realization homeomorphism.

**Main declarations**

- `PaperLib.PreAbstractSimplicialComplex.IsDominatedVertexBy`, `isDominatedVertexBy_iff_insert_mem`, `isDominatedVertexBy_iff_forall_maximal`, `SimplicialMap.dominatorRetraction`, `IsDominatedVertexBy.isStrongHomotopyEquiv_inclusion_deletion`, `IsDominatedVertexBy.sameStrongHomotopyType_deletion`, `IsDominatedVertexBy.isStronglyCollapsible_iff_deletion`.
- `PaperLib.PreAbstractSimplicialComplex.SimplicialMap.joinMap`, `SimplicialMap.joinSwap`, `AreContiguous.joinMap`, `SameContiguityClass.joinMap`, `IsStrongHomotopyEquiv.joinMap`, `SameStrongHomotopyType.join`, `IsDominatedVertexBy.join_left`, `IsDominatedVertexBy.join_right`, `isCone_join_ofVertex_left`, `isCone_join_ofVertex_right`, `IsStronglyCollapsible.join_left`, `IsStronglyCollapsible.join_right`.
- `PaperLib.AbstractSimplicialComplex.contractibleSpace_realization_join_left`, `contractibleSpace_realization_join_right`, `joinSwapSimplicialMap`, `joinSwapRealizationHomeomorph`.
- `PaperLib.AbstractSimplicialComplex.orderComplexLexToJoin`, `orderComplexJoinToLex`, `sameStrongHomotopyType_orderComplex_lex`, `orderComplexLexRealizationHomeomorph`.

**Literature-linked results**

- *theorem, exact match* — Dominated vertices and elementary strong collapses of abstract simplicial complexes, contiguity and strong homotopy invariance of simplicial joins, contractibility of weak geometric realizations of joins, and isomorphism of ordinal-sum order complexes with simplicial joins. (63 declarations; Barmak & Minian 2012)

**Sources**: [Barmak & Minian 2012](https://doi.org/10.1007/s00454-011-9357-5), *Strong Homotopy Types, Nerves and Collapses*; [Barmak 2011](https://doi.org/10.1007/978-3-642-22003-6), *Algebraic Topology of Finite Topological Spaces and Applications*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Unreduced Simplicial LS-Category and Finite-Space Comparison Inequalities

`PaperLib.Topology.Homotopy.FiniteSpace.SimplicialLSCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/FiniteSpace/SimplicialLSCat.lean) · 20 public theorems · 4 definitions · 789 lines

Flags: 1 formalization caveat

This module develops the unreduced simplicial Lusternik--Schnirelmann category `PaperLib.PreAbstractSimplicialComplex.unreducedSimplicialLSCat` ($\mathrm{scat}(K) \in \mathbb{N}_\infty$, equal to `0` on `⊥` and `K.simplicialLSCatENat + 1` on nonempty complexes) and proves its comparison inequalities with the ordinary Lusternik--Schnirelmann category `TauCeti.lsCategoryCount` on weak polyhedral realizations, lower-set Alexandrov topologies `Topology.WithLowerSet P` of finite posets, and face posets `Topology.WithLowerSet (Face K)`:

- $\mathrm{cat}(|K|) \le \mathrm{scat}(K)$, proved via the derived open simplicial neighborhood deformation retraction and contiguity-to-homotopy realization.
- Monotone inequality $f \le g$ out of a finite poset induces contiguity-class equivalence on order complexes, yielding $\mathrm{scat}(\mathcal{O}(P)) \le \mathrm{cat}(P)$ and $\mathrm{cat}(\mathrm{Face}(K)) \le \mathrm{scat}(K)$ in the lower-set Alexandrov topology.
- Order-complex strong collapsibility on a nontrivial finite poset forces an order-theoretic down or up beat point.

**Main declarations**

- `PaperLib.PreAbstractSimplicialComplex.unreducedSimplicialLSCat` and its characterization API (`unreducedSimplicialLSCat_def`, `unreducedSimplicialLSCat_bot`, `unreducedSimplicialLSCat_of_ne_bot`, `unreducedSimplicialLSCat_eq_zero_iff`, `unreducedSimplicialLSCat_eq_one_iff`, `unreducedSimplicialLSCat_le_natCast_iff`, `unreducedSimplicialLSCat_le_succ_iff`, `unreducedSimplicialLSCat_le_two_of_cover_isStronglyCollapsible`, `unreducedSimplicialLSCat_eq_of_sameStrongHomotopyType`).
- In `PaperLib.AbstractSimplicialComplex`: `lsCategoryCount_realization_le_unreducedSimplicialLSCat`, `sameContiguityClass_orderComplexMap_of_le`, `unreducedSimplicialLSCat_orderComplex_le_lsCategoryCount_withLowerSet`, `lsCategoryCount_withLowerSet_face_le_unreducedSimplicialLSCat`, `exists_beat_of_isStronglyCollapsible_orderComplex`.
- Nontrivial positive and negative benchmark witnesses: `unreducedSimplicialLSCat_simplex_univ_fin_two`, `unreducedSimplicialLSCat_simplexBoundary_univ_fin_two`, `unreducedSimplicialLSCat_orderComplex_fin_two`, `exists_beat_fin_two`, `nontrivial_properSubsets_fin_three`, `not_isStronglyCollapsible_orderComplex_properSubsets_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Unreduced simplicial Lusternik–Schnirelmann category scat(K), strong homotopy invariance, comparison inequalities with polyhedral realization LS-category and finite-poset Alexandrov lower-set LS-category, and beat-point existence under strong collapsibility. (20 declarations; Fernández-Ternero, Macías-Virgós, Minuz & Vilches 2018; Fernández-Ternero, Macías-Virgós & Vilches 2015; Barmak & Minian 2012)

**Sources**: [Fernández-Ternero, Macías-Virgós, Minuz & Vilches 2018](https://doi.org/10.5565/publmat6311909), *Simplicial Lusternik-Schnirelmann category*; [Fernández-Ternero, Macías-Virgós & Vilches 2015](https://doi.org/10.1016/j.topol.2015.08.001), *Lusternik–Schnirelmann category of simplicial complexes and finite spaces*; [Barmak & Minian 2012](https://doi.org/10.1007/s00454-011-9357-5), *Strong Homotopy Types, Nerves and Collapses*; [Barmak 2011](https://doi.org/10.1007/978-3-642-22003-6), *Algebraic Topology of Finite Topological Spaces and Applications*


### The Fundamental 2-Groupoid Bicategory and Track-Discrete Spaces

`PaperLib.Topology.Homotopy.FundamentalTwoGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/FundamentalTwoGroupoid.lean) · 31 public theorems · 16 definitions · 1,024 lines

Building on `PaperLib.Topology.Homotopy.PathTrack`, this module equips any topological space `X` with its *fundamental `2`-groupoid* `PaperLib.FundamentalTwoGroupoid X` (`Π₂(X)`), a locally groupoidal bicategory with `0`-cells `X`, `1`-morphisms `Path a.as b.as`, and `2`-morphisms `Path.Track p q`. Every path `p : a ⟶ b` promotes to an internal adjoint equivalence (`PaperLib.FundamentalTwoGroupoid.equivalenceOfPath p`), continuous maps `φ : C(X, Y)` induce strict pseudofunctors `Π₂(X) ⥤ᵖ Π₂(Y)` (`PaperLib.FundamentalTwoGroupoid.strictMap φ`, `PaperLib.FundamentalTwoGroupoid.map φ`), `2`-isomorphism classes recover `FundamentalGroupoid X`, and `Aut (𝟙 (mk x))` is abelian and isomorphic to `π₂(X, x)` (`PaperLib.FundamentalTwoGroupoid.autIdMulEquivPiTwo x`). We also characterize *track-discrete* (`1`-truncated) spaces (`PaperLib.IsTrackDiscreteSpace X`) via `∀ x, Subsingleton (π₂(X, x))` and separate `ℝ` from `S² ⊆ ℝ³`.

**Main definitions**

- `PaperLib.FundamentalTwoGroupoid`: the locally groupoidal bicategory `Π₂(X)` (`instCategoryStruct`, `instHomGroupoid`, `instBicategory`, `instIsLocallyGroupoid`).
- `PaperLib.FundamentalTwoGroupoid.reflTransSymmIso`, `PaperLib.FundamentalTwoGroupoid.symmTransReflIso`, `PaperLib.FundamentalTwoGroupoid.equivalenceOfPath`: `2`-isomorphism quasi-inverses and internal adjoint equivalences for paths in `Π₂(X)`.
- `PaperLib.FundamentalTwoGroupoid.strictMap`, `PaperLib.FundamentalTwoGroupoid.map`: strict pseudofunctorial pushforward `Π₂(X) ⥤ᵖ Π₂(Y)` along `φ : C(X, Y)`.
- `PaperLib.FundamentalTwoGroupoid.homotopyReflEquivGenLoopTwo`, `PaperLib.FundamentalTwoGroupoid.trackReflEquivPiTwo`, `PaperLib.FundamentalTwoGroupoid.autIdMulEquivPiTwo`: identification of endomorphisms of `𝟙 (mk x)` with `π₂(X, x)`.
- `PaperLib.IsTrackDiscreteSpace`: typeclass of track-discrete (`1`-truncated) topological spaces.

**Main results**

- `PaperLib.Path.Track.hcomp_assoc`, `PaperLib.Path.Track.whiskerRight_refl_vcomp_transRefl`, `PaperLib.Path.Track.whiskerLeft_refl_vcomp_reflTrans`, `PaperLib.Path.Track.transAssoc_refl_vcomp_whiskerLeft_reflTrans`, `PaperLib.Path.Track.pentagon_tracks`: associator, unitor, triangle, and Mac Lane pentagon coherences on tracks.
- `PaperLib.FundamentalTwoGroupoid.nonempty_iso_iff_homotopic`, `PaperLib.FundamentalTwoGroupoid.nonempty_iso_iff_fundamentalGroupoid_eq`: `Π₁(X)` truncation equivalences.
- `PaperLib.FundamentalTwoGroupoid.comp_comm_of_id`, `PaperLib.FundamentalTwoGroupoid.instCommGroupAutId`: Eckmann–Hilton commutativity on endomorphisms of identity `1`-morphisms.
- `PaperLib.isTrackDiscreteSpace_iff_forall_subsingleton_pi_two`, `PaperLib.Homeomorph.isTrackDiscreteSpace_iff`, `PaperLib.Convex.isTrackDiscreteSpace`, `PaperLib.IsTrackDiscreteSpace.instOfTopologicalVectorSpace`, `PaperLib.isTrackDiscreteSpace_real`, `PaperLib.not_isTrackDiscreteSpace_sphere_fin_three`, `PaperLib.exists_not_twoHomotopic_sphere_fin_three`, `PaperLib.exists_nontrivial_isTrackDiscreteSpace`, `PaperLib.exists_nontrivial_not_isTrackDiscreteSpace`: `π₂` characterization of track-discrete spaces, convex/`ℝ` positive witnesses, and `S² ⊆ ℝ³` negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Fundamental 2-groupoid locally groupoidal bicategory, path adjoint equivalences, functoriality, group isomorphism Aut(id_x) ≃* π₂(X, x), and track-discrete space predicate. (8 declarations; Hardie, Kamps & Kieboom 2000)
- *theorem, exact match* — Mac Lane pentagon coherence for path tracks, decategorification to Π₁(X), characterization of track-discrete spaces via trivial π₂, and nontriviality of π₂(S²). (4 declarations; Hardie, Kamps & Kieboom 2000)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Hardie, Kamps & Kieboom 2000](https://doi.org/10.1007/978-94-017-2529-3_11), *A Homotopy 2-Groupoid of a Hausdorff Space*


### Locally Compact Partitions, Motion-Planning Partitions, and Geodesic Complexity

`PaperLib.Topology.Homotopy.GeodesicComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/GeodesicComplexity.lean) · 53 public theorems · 22 definitions · 1,199 lines

Flags: 2 formalization caveats

This module develops locally compact partitions, Farber's partition-based topological complexity, Recio-Mitter's geodesic complexity, Euclidean neighborhood retract comparison with open-cover topological complexity, similarity and isometry invariance, Arzelà--Ascoli unique-geodesic continuity, and benchmarks on normed spaces and `AddCircle 1`. Note that the ENR assumption in `topologicalComplexity X ≤ geodesicComplexity X` and `[LocallyCompactSpace E]` assumption in `geodesicComplexity_eq_zero_of_locallyCompact_normedSpace` are both sharp (the Hawaiian earring has `GC ≤ 2` and `TC = ⊤`, while non-locally-compact normed additive groups have `GC = ⊤`). All results are proved under standard Lean axioms.

**Main definitions**

- `Topology.LocallyCompactPartition` (`ofIsOpenCover`, `single`, `pad`, `mapHomeomorph`).
- `Topology.IsMotionPlanningRule`, `Topology.HasMotionPlanningRule`, `Topology.MotionPlanningPartition`, `Topology.partitionTopologicalComplexityCount`, `Topology.partitionTopologicalComplexity`.
- `Topology.IsGeodesicMotionPlanningRule`, `Topology.HasGeodesicMotionPlanningRule`, `Topology.GeodesicMotionPlanningPartition`, `Topology.geodesicComplexityCount`, `Topology.geodesicComplexity`.
- `Topology.IsEuclideanNeighborhoodRetract` (`prod`, `of_finiteDimensional`, `circle`, `addCircle`).

**Main results**

- `Topology.isLocallyClosed_of_locallyCompactSpace`, `Topology.locallyCompactSpace_iff_isLocallyClosed`, `Topology.locallyCompactSpace_iff_isClosed_closure_sdiff`, `Topology.isOpen_of_dense_of_locallyCompactSpace`.
- `Topology.hasMotionPlanningRule_iff_hasStrictSectionOn`, `Topology.partitionTopologicalComplexity_le_topologicalComplexity`, `Topology.partitionTopologicalComplexity_le_geodesicComplexity`, `Topology.topologicalComplexity_eq_zero_of_geodesicComplexity_eq_zero`.
- `Topology.topologicalComplexity_le_partitionTopologicalComplexity`, `Topology.partitionTopologicalComplexity_eq_topologicalComplexity`, `Topology.topologicalComplexity_le_geodesicComplexity`.
- `Topology.geodesicComplexityCount_eq_of_dist_eq_mul`, `Topology.geodesicComplexity_eq_of_dist_eq_mul`, `IsometryEquiv.geodesicComplexityCount_eq`, `IsometryEquiv.geodesicComplexity_eq`, `Topology.continuousAt_of_unique_geodesic`.
- `Topology.geodesicComplexity_eq_zero_of_locallyCompact_normedSpace`, `Topology.geodesicComplexity_real`, `Topology.geodesicComplexity_eq_top_of_not_locallyCompactSpace`, `Topology.geodesicComplexity_unitAddCircle`.

**Literature-linked results**

- *theorem, exact match* — Locally compact partitions, Farber's partition topological complexity, and Recio-Mitter's geodesic complexity. (9 declarations; Farber 2004; Farber 2008; Recio-Mitter 2021)
- *theorem, exact match* — Equality of partition and open-cover TC on ENRs, universal bound TC(X) ≤ GC(X), isometry invariance, Arzelà-Ascoli continuity of unique geodesics, and exact values on normed spaces and AddCircle 1. (7 declarations; Farber 2004; Farber 2008; Recio-Mitter 2021)

**Sources**: [Farber 2008](https://doi.org/10.4171/054), *Invitation to Topological Robotics*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Farber 2004](https://doi.org/10.1016/j.topol.2003.07.011), *Instabilities of robot motion*; [Recio-Mitter 2021](https://doi.org/10.1007/s41468-020-00064-w), *Geodesic complexity of motion planning*


### Higher Topological Complexity and Map Topological Complexity

`PaperLib.Topology.Homotopy.HigherTopologicalComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/HigherTopologicalComplexity.lean) · 68 public theorems · 37 definitions · 1,471 lines

Flags: 4 formalization caveats

This module develops Rudyak's *higher (sequential) topological complexity* (`TauCeti.higherTopologicalComplexityCount`, `TauCeti.higherTopologicalComplexity`) of a topological space $X$, Pavešić's *topological complexity of a map* (`TauCeti.mapTopologicalComplexityCount`, `TauCeti.mapTopologicalComplexity`) for a continuous map $g \colon X \to Y$, and *higher topological complexity of a fibration* in both homotopic-distance (`TauCeti.fibrationHigherTopologicalComplexityDistCount`) and Schwarz sectional-category (`TauCeti.fibrationHigherTopologicalComplexitySecatCount`) models.

**Main declarations**

- `TauCeti.higherTopologicalComplexityCount`, `TauCeti.higherTopologicalComplexity`, `TauCeti.higherTopologicalComplexityCount_eq_homotopicDistanceCount`, `TauCeti.higherTopologicalComplexityCount_two_eq`, `TauCeti.higherTopologicalComplexityCount_one`, `TauCeti.higherTopologicalComplexityCount_mono`, `TauCeti.homotopicDistanceCount_le_higherTopologicalComplexityCount`, `TauCeti.lsCategoryCount_fin_le_higherTopologicalComplexityCount`, `TauCeti.higherTopologicalComplexityCount_le_lsCategoryCount_fin`, `TauCeti.higherTopologicalComplexityCount_eq_one_of_contractibleSpace`, `ContinuousMap.HomotopyEquiv.higherTopologicalComplexityCount_eq`, `TauCeti.higherTopologicalComplexityCount_prod_le`: Rudyak's higher topological complexity, homotopic distance characterization, specialization at $n = 2$, monotonicity, LS sandwich bounds, contractibility and homotopy-equivalence invariance, and product subadditivity.
- `TauCeti.mapPathEndpoints`, `TauCeti.isHurewiczFibration_mapPathEndpoints`, `TauCeti.mapTopologicalComplexityCount`, `TauCeti.mapTopologicalComplexity`, `TauCeti.mapTopologicalComplexityCount_eq_binaryHomotopicDistanceCount`, `TauCeti.mapTopologicalComplexityCount_le_comp_right_of_right_inv`, `TauCeti.mapTopologicalComplexityCount_comp_right_le`, `TauCeti.mapTopologicalComplexityCount_eq_of_fiberHomotopyEquiv`, `TauCeti.mapTopologicalComplexityCount_id_eq`, `TauCeti.mapTopologicalComplexityCount_le_topologicalComplexityCount_target`, `TauCeti.mapTopologicalComplexityCount_le_topologicalComplexityCount_source`: Pavešić's topological complexity of a map, fibration endpoint property, binary homotopic distance characterization, composition inequalities, fiber homotopy invariance, and target/source bounds.
- `TauCeti.fibrationHigherTopologicalComplexityDistCount`, `TauCeti.fibrationHigherTopologicalComplexityDist`, `TauCeti.inducedMultiPathEndpoints`, `TauCeti.isHurewiczFibration_inducedMultiPathEndpoints`, `TauCeti.fibrationHigherTopologicalComplexitySecatCount`, `TauCeti.fibrationHigherTopologicalComplexitySecat`, `TauCeti.InducedMultiPathPullback`, `TauCeti.InducedMultiPathPullback.proj`, `TauCeti.InducedMultiPathPullback.isHurewiczFibration_proj`, `TauCeti.fibrationHigherTopologicalComplexitySecatCount_eq_pullback`: homotopic-distance and Schwarz-genus models for higher topological complexity of a fibration, pullback fiber homotopy equivalence, and concrete witnesses on $\mathbb{R}$, $S^1$, and $\mathrm{Bool}$.

**Literature-linked results**

- *theorem, exact match* — Rudyak's sequential TC_n(X), Pavešić's map TC(g), and homotopic-distance / sectional-category models of higher fibration TC. (9 declarations; Rudyak 2010; Pavešić 2019)
- *theorem, exact match* — Identification of TC_n(X) with higher homotopic distance, TC_2 = TC, monotonicity in n, cat(X^{n-1}) ≤ TC_n(X) ≤ cat(X^n), homotopy invariance, product inequality, and TC(g) = D(g ∘ pr₁, pr₂). (9 declarations; Rudyak 2010; Pavešić 2019; Macías-Virgós & Mosquera-Lois 2021; Borat & Vergili 2021)

**Sources**: [Farber 2008](https://doi.org/10.4171/054), *Invitation to Topological Robotics*; [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [Rudyak 2010](https://doi.org/10.1016/j.topol.2009.12.007), *On higher analogs of topological complexity*; [Pavešić 2019](https://doi.org/10.4310/hha.2019.v21.n2.a7), *Topological complexity of a map*; [Macías-Virgós & Mosquera-Lois 2021](https://doi.org/10.1017/s0305004121000116), *Homotopic distance between maps*; [Borat & Vergili 2021](https://doi.org/10.12775/tmna.2020.053), *Higher homotopic distance*


### Higher Homotopic Distance

`PaperLib.Topology.Homotopy.HomotopicDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/HomotopicDistance.lean) · 83 public theorems · 26 definitions · 1,364 lines

Flags: 2 formalization caveats

This module develops Macías-Virgós and Mosquera-Lois's *homotopic distance* between pairs of continuous maps and Borat and Vergili's *higher homotopic distance* (`TauCeti.homotopicDistanceCount`, `TauCeti.homotopicDistance`) for arbitrary indexed families $f \colon \iota \to C(X, Y)$, unifying Lusternik--Schnirelmann category (`TauCeti.lsCategoryCount`, `TauCeti.normalizedLSCategory`) and Farber's topological complexity (`TauCeti.topologicalComplexityCount`, `TauCeti.topologicalComplexity`).

**Main declarations**

- `TauCeti.HigherHomotopicCover`, `TauCeti.homotopicDistanceCount`, `TauCeti.homotopicDistance`: finite open covers on which all maps in a family are pairwise homotopic, and the unnormalized and normalized higher homotopic distances.
- `TauCeti.binaryHomotopicDistanceCount`, `TauCeti.binaryHomotopicDistance`, `TauCeti.binaryHomotopicDistanceCount_symm`, `TauCeti.binaryHomotopicDistance_symm`, `TauCeti.binaryHomotopicDistance_eq_zero_iff_homotopic`: binary homotopic distance for pairs of continuous maps, symmetry, homotopy invariance, and homotopy detection.
- `TauCeti.BinaryPathPullback`, `TauCeti.BinaryPathPullback.isHurewiczFibration_proj`, `TauCeti.binaryHomotopicDistanceCount_eq_sectionalCategoryCount`, `TauCeti.MultiPathSpace`, `TauCeti.multiPathEndpoints`, `TauCeti.isHurewiczFibration_multiPathEndpoints`, `TauCeti.MultiPathPullback`, `TauCeti.MultiPathPullback.isHurewiczFibration_proj`, `TauCeti.homotopicDistanceCount_eq_sectionalCategoryCount`: Hurewicz fibration models and exact identification with Schwarz sectional category (`TauCeti.sectionalCategoryCount`).
- `TauCeti.homotopicDistanceCount_congr`, `TauCeti.homotopicDistanceCount_comp_right_le`, `TauCeti.homotopicDistanceCount_comp_left_le`, `TauCeti.homotopicDistanceCount_comp_left_eq_of_left_inv`, `TauCeti.homotopicDistanceCount_comp_right_eq_of_right_inv`, `TauCeti.homotopicDistanceCount_eq_of_homotopyEquiv`, `TauCeti.homotopicDistanceCount_reparam_le`, `TauCeti.homotopicDistanceCount_le_lsCategoryCount`, `TauCeti.binaryHomotopicDistanceCount_comp_le`, `TauCeti.homotopicDistanceCount_prodMap_le`: homotopy invariance, composition and reparametrization inequalities, Lusternik--Schnirelmann upper bound, and normal-space composition and product subadditivity.
- `TauCeti.homotopicDistance_real`, `TauCeti.binaryHomotopicDistance_id_const_bool`, `TauCeti.binaryHomotopicDistanceCount_id_const_circle`, `TauCeti.binaryHomotopicDistance_id_const_circle`: concrete values and sharpness witnesses on $\mathbb{R}$, $\mathrm{Bool}$, and $S^1$.

**Literature-linked results**

- *theorem, exact match* — Higher homotopic covers, binary and higher homotopic distance counts and normalized invariants, and multi-path pullback fibrations. (8 declarations; Macías-Virgós & Mosquera-Lois 2021; Borat & Vergili 2021)
- *theorem, exact match* — Vanishing iff homotopic, bound D ≤ cat(X), composition and product subadditivity inequalities, and circle benchmark D(id, const) = 1. (5 declarations; Macías-Virgós & Mosquera-Lois 2021; Borat & Vergili 2021)

**Sources**: [Farber 2008](https://doi.org/10.4171/054), *Invitation to Topological Robotics*; [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [Macías-Virgós & Mosquera-Lois 2021](https://doi.org/10.1017/s0305004121000116), *Homotopic distance between maps*; [Borat & Vergili 2021](https://doi.org/10.12775/tmna.2020.053), *Higher homotopic distance*


### Topological Homotopy Pullbacks and Homotopy Pushouts

`PaperLib.Topology.Homotopy.HomotopyLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/HomotopyLimit.lean) · 98 public theorems · 36 definitions · 1,142 lines

This module develops canonical point-set models for homotopy pullbacks and homotopy pushouts (double mapping cylinders) of topological spaces, their universal 2-cone and 2-cocone properties, symmetry homeomorphisms, bridges to `TauCeti`'s mapping-path spaces, mapping-path fibers, and mapping cylinders, leg-homotopy invariance, Hurewicz fibration strict-pullback comparison, and the non-fibrant failure witness on `ℝ`.

**Main declarations**

- `HomotopyPullback`, `HomotopyPullback.fst`, `HomotopyPullback.snd`, `HomotopyPullback.path`, `HomotopyPullback.commHomotopy`, `HomotopyPullback.fromPullback`, `HomotopyPullback.lift`, `HomotopyPullback.universalEquiv`, `HomotopyPullback.symmHomeomorph`, `HomotopyPullback.homeomorphMappingPathSpace`, `HomotopyPullback.homeomorphMappingPathFiber`
- `HomotopyPushout`, `HomotopyPushout.mkCyl`, `HomotopyPushout.inl`, `HomotopyPushout.inr`, `HomotopyPushout.commHomotopy`, `HomotopyPushout.desc`, `HomotopyPushout.universalEquiv`, `HomotopyPushout.symmHomeomorph`, `HomotopyPushout.homeomorphMappingCylinder`
- `HomotopyPullback.congrHomotopyEquiv`, `HomotopyPushout.congrHomotopyEquiv`, `HomotopyPullback.pullbackHomotopyEquivOfRight`, `HomotopyPullback.pullbackHomotopyEquivOfLeft`, `HomotopyPullback.not_isWeakHomotopyEquivalence_fromPullback_const_zero_one_real`

**Literature-linked results**

- *theorem, exact match* — Topological homotopy pullback and double-mapping-cylinder homotopy pushout, universal 2-(co)cone properties, and strict-pullback comparison homotopy equivalences along Hurewicz fibrations. (9 declarations; Mather 1976; Spencer 1977; tom Dieck 2008)
- *theorem, exact match* — Weak-homotopy-equivalence comparison when one leg is a Hurewicz fibration and non-fibrant counterexample comparing empty strict pullback with contractible homotopy pullback. (3 declarations; Mather 1976; tom Dieck 2008)

**Sources**: [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Mather 1976](https://doi.org/10.4153/cjm-1976-029-0), *Pull-Backs in Homotopy Theory*; [Spencer 1977](https://openalex.org/W128711979), *An abstract setting for homotopy pushouts and pullbacks*


### Two-Dimensional Homotopy Assembly for Homotopy Pushouts

`PaperLib.Topology.Homotopy.HomotopyPushoutSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/HomotopyPushoutSquare.lean) · 12 public theorems · 7 definitions · 518 lines

This module extends the topological homotopy pushout `HomotopyPushout f g` (`PaperLib.Topology.Homotopy.HomotopyLimit`) with its $2$-dimensional homotopy assembly principles, compactness preservation, and path-connectedness criterion.

**Main declarations**

- `HomotopyPushout.glue`, `HomotopyPushout.glue_apply`, `HomotopyPushout.commHomotopy_evalAt`, `HomotopyPushout.map_glue_desc`: canonical gluing paths `inl f g (f a) ⇝ inr f g (g a)` and their interaction with `HomotopyPushout.commHomotopy` and `HomotopyPushout.desc`.
- `HomotopyPushout.mkHomotopy`, `HomotopyPushout.mkHomotopy_inl`, `HomotopyPushout.mkHomotopy_inr`, `HomotopyPushout.mkHomotopy_mkCyl`: $2$-dimensional homotopy assembly out of `HomotopyPushout f g`.
- `HomotopyPushout.homotopic_of_pathHomotopic`, `HomotopyPushout.homotopic_of_symm_trans_pathHomotopic`: discrete path-square homotopy criteria for maps out of `HomotopyPushout f g`.
- `HomotopyPushout.compactSpace`, `HomotopyPushout.pathConnectedSpace`: compactness and path-connectedness of `HomotopyPushout f g`.
- `HomotopyPushout.nontrivial_and_pathConnectedSpace_id_punit`, `HomotopyPushout.nontrivial_and_not_pathConnectedSpace_pempty_punit`: positive and negative `[Nontrivial]` witnesses for path-connectedness.

**Literature-linked results**

- *theorem, exact match* — Explicit 2-dimensional homotopy constructor on a double mapping cylinder from compatible leg homotopies and a filling square homotopy. (2 declarations; Mather 1976; Spencer 1977; tom Dieck 2008)
- *theorem, exact match* — Homotopy criterion for maps out of a homotopy pushout, compactness preservation, and path-connectedness criterion. (3 declarations; Mather 1976; tom Dieck 2008)

**Sources**: [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Mather 1976](https://doi.org/10.4153/cjm-1976-029-0), *Pull-Backs in Homotopy Theory*; [Spencer 1977](https://openalex.org/W128711979), *An abstract setting for homotopy pushouts and pullbacks*


### Isovariant Maps, Isotropy Strata, and Fixed-Point Complements

`PaperLib.Topology.Homotopy.Isovariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/Isovariant.lean) · 110 public theorems · 45 definitions · 1,498 lines

This module develops *isovariant* homotopy theory for topological $G$-spaces, where equivariant maps and homotopies preserve exact point stabilizers ($G_{f(x)} = G_x$ and $G_{F(t, x)} = G_x$). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). We establish the four-way `List.TFAE` characterization of isovariance, automatic isovariance into free $G$-spaces, closure of bundled continuous isovariant maps (`PaperLib.IsovariantMap`), homotopies (`PaperLib.IsovariantHomotopy`, `PaperLib.IsovariantHomotopic`), homotopy classes (`PaperLib.IsovariantHomotopyClasses`), and homotopy equivalences (`PaperLib.IsovariantHomotopyEquiv`), functorial restrictions to exact isotropy strata $X_{(H)}$ (`PaperLib.MulAction.isotropyStratum`) and fixed-point complements $X \setminus X^H$ (`PaperLib.MulAction.fixedPointCompl`), and `[Nontrivial]` separating witnesses under sign reflection of $\mathbb{Z}/2\mathbb{Z}$ on $\mathbb{R}$.

**Main definitions**

- `PaperLib.MulAction.IsIsovariant`, `PaperLib.EquivariantMap.IsIsovariant`: unbundled and bundled isovariance predicates requiring $G_{f(x)} = G_x$.
- `PaperLib.IsovariantMap`, `PaperLib.IsovariantHomotopy`, `PaperLib.IsovariantHomotopic`, `PaperLib.IsovariantHomotopyClasses`, `PaperLib.IsovariantHomotopyEquiv`: bundled continuous $G$-isovariant maps, homotopies, homotopy relation, homotopy classes, and homotopy equivalences.
- `PaperLib.MulAction.isotropyStratum`, `PaperLib.IsovariantMap.isotropyStratumMap`, `PaperLib.IsovariantHomotopy.isotropyStratumHomotopy`, `PaperLib.IsovariantHomotopyEquiv.isotropyStratumHomotopyEquiv`: exact isotropy strata $X_{(H)}$ and induced functorial restrictions.
- `PaperLib.MulAction.fixedPointCompl`, `PaperLib.IsovariantMap.fixedPointComplMap`, `PaperLib.IsovariantHomotopy.fixedPointComplHomotopy`, `PaperLib.IsovariantHomotopyEquiv.fixedPointComplHomotopyEquiv`: fixed-point complements $X \setminus X^H$ and induced functorial restrictions.
- `PaperLib.MulAction.SignReflectReal.scaleTwoHomeomorph`, `PaperLib.MulAction.SignReflectReal.constZeroEquivariantMap`, `PaperLib.MulAction.SignReflectReal.constZeroEquivariantHomotopyEquiv`, `PaperLib.MulAction.SignReflectReal.negIsovariantMap`: separating witnesses on `SignReflectReal`.

**Main results**

- `PaperLib.EquivariantMap.stabilizer_le`, `PaperLib.EquivariantMap.isIsovariant_iff_smul_eq_iff`, `PaperLib.EquivariantMap.isIsovariant_iff_injOn_orbit`, `PaperLib.EquivariantMap.isIsovariant_iff_mem_fixedPoints_iff`, `PaperLib.EquivariantMap.isIsovariant_tfae`: four-way characterization of isovariance.
- `PaperLib.EquivariantHomeomorph.isIsovariant`, `PaperLib.EquivariantMap.isIsovariant_of_isFreeAction`, `PaperLib.EquivariantMap.toIsovariantMapOfFree`, `PaperLib.EquivariantHomotopy.toIsovariantHomotopyOfFree`: automatic isovariance for equivariant homeomorphisms and maps or homotopies into free $G$-spaces.
- `PaperLib.IsovariantHomotopyClasses.equivOfHomotopyEquivLeft`, `PaperLib.IsovariantHomotopyClasses.equivOfHomotopyEquivRight`: induced class bijections.
- `PaperLib.MulAction.SignReflectReal.isBredonWeakEquiv_constZero`, `PaperLib.MulAction.SignReflectReal.not_isIsovariant_constZero`, `PaperLib.MulAction.SignReflectReal.nonempty_equivariantHomotopyEquiv_fixedPoints_top`, `PaperLib.MulAction.SignReflectReal.isEmpty_isovariantHomotopyEquiv_fixedPoints_top`, `PaperLib.MulAction.SignReflectReal.not_isovariantHomotopic_id_neg`, `PaperLib.MulAction.exists_nontrivial_isIsovariant`, `PaperLib.MulAction.exists_nontrivial_not_isIsovariant`: `[Nontrivial]` separating witnesses.

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Two-Point Gluing, CW Subcomplex Pushouts, and Homotopy Extension Upgrades

`PaperLib.Topology.Homotopy.JoinGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/JoinGluing.lean) · 31 public theorems · 26 definitions · 1,428 lines

This module develops cofibration, pointed-upgrade, and homotopy-gluing machinery identifying CW subcomplex unions along null-homotopic subcomplexes with two-point gluings and three-fold wedge sums involving unreduced suspensions.

**Main declarations**

- **HEP API and pointed upgrades**: `TauCeti.HasHomotopyExtensionProperty.exists_extension_univ`, `.trans`, `.of_isClopen_subset`, `.sum`, `.pointedHomotopyEquivOfUnpointed`, `.pointedHomotopyEquivOfHomotopyEquiv`.
- **CW subcomplex and suspension HEP**: `Topology.CWComplex.Subcomplex.hasHomotopyExtensionProperty`, `.hasHomotopyExtensionProperty_ofLE`, `Topology.CWComplex.hasHomotopyExtensionProperty_singleton_of_mem_skeletonLT`, `TauCeti.UnreducedSuspension.hasHomotopyExtensionProperty_poles`, `.hasHomotopyExtensionProperty_north`, `.hasHomotopyExtensionProperty_south`, `.homeomorphUnitIntervalPUnit`, `.contractibleSpace_of_contractible`, `.homeomorphCircleBool`.
- **Two-point gluing and CW subcomplex gluing**: `Topology.Homotopy.TwoPointGluing` (`inl`, `inr`, `susp`, `desc`, `hom_ext`, `instT2Space`, `isPushout`, `homeomorphHomotopyPushout`, `wedgeFamily`, `wedgeFinThree`, `homotopyEquivWedgeSum`), `Topology.CWComplex.isPushout_subcomplex_sup`, `.homotopyEquivTwoPointGluingOfNullhomotopic`, `.homotopyEquivWedgeSumOfNullhomotopic`, `.homotopyEquivWedgeSumOfNullhomotopicOfConnected`, `.exists_homotopyEquiv_wedgeSum_of_nullhomotopic_of_connected`.
- **Non-vacuity witnesses**: `TauCeti.UnreducedSuspension.not_simplyConnectedSpace_bool`, `Topology.CWComplex.twoPointGluing_bool_not_simplyConnectedSpace`, `Topology.CWComplex.wedgeCircles_fin_two_subcomplex_gluing_witness`.

**Literature-linked results**

- *theorem, exact match* — Pointed upgrade of unpointed homotopy equivalences along cofibrations, two-point gluing model, and CW union wedge-sum equivalence E ∪ F ≃ₕ E ∨ F ∨ Σ(E ∩ F). (7 declarations; Hatcher 2002; Dowker 1956; Morita 1975)
- *theorem, exact match* — CW subcomplex HEP, pole HEP for unreduced suspensions, pushout property of CW subcomplex unions, and wedge-sum splitting along nullhomotopic intersections. (4 declarations; Hatcher 2002; Lundell & Weingram 1969; Dowker 1956)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Dowker 1956](https://doi.org/10.1112/plms/s3-6.1.100), *Homotopy Extension Theorems*; [Morita 1975](https://doi.org/10.4064/fm-88-1-1-6), *On generalizations of Borsuk's homotopy extension theorem*


### Bundled Lipschitz Paths, Lipschitz Homotopies, and Lipschitz Groupoids

`PaperLib.Topology.Homotopy.LipschitzPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/LipschitzPath.lean) · 162 public theorems · 50 definitions · 1,495 lines

Flags: 1 formalization caveat

This module develops bundled Lipschitz paths (`PaperLib.LipschitzPath`), fixed-endpoint Lipschitz homotopies (`PaperLib.LipschitzPath.Homotopy`), Lipschitz-thin loops and Lipschitz-thin equivalence (`PaperLib.LipschitzPath.IsThinLoop`, `PaperLib.LipschitzPath.ThinEquiv`), and the groupoids `PaperLib.LipschitzFundamentalGroupoid` and `PaperLib.LipschitzThinGroupoid` on extended pseudometric spaces. On pseudometric spaces we establish sharp `Metric.lipschitzSeminorm` bounds for reversal, concatenation, and affine subpaths (`PaperLib.LipschitzPath.lipNorm`), together with the optimal `ℓ¹` Lipschitz seminorm `PaperLib.LipschitzPath.Homotopy.l1LipNorm` controlling horizontal/vertical increments and slice seminorms. On `ℝ`, both groupoids collapse to `CategoryTheory.Codiscrete ℝ`, while `PaperLib.LipschitzPath.sqrtPath` witnesses a continuous non-Lipschitz path. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.LipschitzPath`, `PaperLib.LipschitzPath.ofLipschitzWith`, `PaperLib.LipschitzPath.refl`, `PaperLib.LipschitzPath.symm`, `PaperLib.LipschitzPath.trans`, `PaperLib.LipschitzPath.subpath`, `PaperLib.LipschitzPath.reparam`, `PaperLib.LipschitzPath.map`, `PaperLib.LipschitzPath.lineMap`, `PaperLib.LipschitzPath.lipNorm`.
- `PaperLib.LipschitzPath.Homotopy`, `PaperLib.LipschitzPath.Homotopy.l1LipNorm`, `PaperLib.LipschitzPath.Homotopic`, `PaperLib.LipschitzPath.lipschitzHomotopicSetoid`.
- `PaperLib.LipschitzPath.IsThinLoop`, `PaperLib.LipschitzPath.ThinEquiv`, `PaperLib.LipschitzPath.lipschitzThinEquivSetoid`.
- `PaperLib.LipschitzFundamentalGroupoid`, `PaperLib.LipschitzFundamentalGroupoid.toFundamentalGroupoid`, `PaperLib.LipschitzThinGroupoid`, `PaperLib.LipschitzThinGroupoid.toLipschitzFundamentalGroupoid`.
- `PaperLib.LipschitzPath.sqrtPath`.

**Main results**

- `PaperLib.LipschitzPath.lipschitzWith_convexComb_unitInterval`, `PaperLib.LipschitzPath.lipNorm_refl`, `PaperLib.LipschitzPath.lipNorm_symm`, `PaperLib.LipschitzPath.lipNorm_trans_le`, `PaperLib.LipschitzPath.lipNorm_subpath_le`.
- `PaperLib.LipschitzPath.Homotopy.exists_lipschitzWith_iff_l1`, `PaperLib.LipschitzPath.Homotopy.dist_le_l1LipNorm_mul`, `PaperLib.LipschitzPath.Homotopy.lipNorm_slice_le_l1LipNorm`.
- `PaperLib.LipschitzPath.thinEquiv_reparam`, `PaperLib.LipschitzPath.isThinLoop_real`, `PaperLib.LipschitzPath.thinEquiv_real`.
- `PaperLib.LipschitzFundamentalGroupoid.realEquivCodiscrete`, `PaperLib.LipschitzThinGroupoid.realEquivCodiscrete`.
- `PaperLib.LipschitzPath.not_exists_lipschitzWith_sqrtPath`.

**Literature-linked results**

- *theorem, close match* — Groupoid composition and quotient-equivalence laws for the Lipschitz fundamental and Lipschitz thin fundamental groupoids. (4 declarations; Hatcher 2001; Caetano & Picken 1994)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Barrett 1991](https://doi.org/10.1007/bf00671007), *Holonomy and path structures in general relativity and Yang-Mills theory*; [Caetano & Picken 1994](https://doi.org/10.1142/s0129167x94000425), *An axiomatic definition of holonomy*


### Bredon Orbit Categories, Elmendorf Fixed-Point Diagrams, and Bredon Weak Equivalences

`PaperLib.Topology.Homotopy.OrbitCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/OrbitCategory.lean) · 69 public theorems · 20 definitions · 957 lines

This module develops the Bredon orbit category `MulAction.OrbitCat G` of transitive left $G$-sets $G / H$, the coset fixed-point Yoneda bijection $\mathrm{Hom}_{\mathrm{Orb}_G}(G / H, G / K) \simeq (G / K)^H$ (`MulAction.cosetFixedPointEval`), Elmendorf's contravariant fixed-point functor `MulAction.fixedPointFunctor : (MulAction.OrbitCat G)ᵒᵖ ⥤ TopCat` and its categorical uniqueness among fixed-point diagram models (`MulAction.IsFixedPointDiagram`), and Bredon weak equivalences (`EquivariantMap.IsBredonWeakEquiv`) with 2-out-of-3 closure, equivariant homotopy invariance, and domain-authentic `[Nontrivial]` witnesses on $\mathbb{R}$, $\mathbb{R}^\times$, and $\mathbb{Z}$.

**Main declarations**

- `MulAction.OrbitCat`, `MulAction.OrbitCat.inclHom`, `MulAction.OrbitCat.subconjHom`, `MulAction.OrbitCat.conjIso`: the Bredon orbit category $\mathrm{Orb}_G$ with subgroup objects $H \le G$, $G$-equivariant coset morphisms $(G / H) \to[G] (G / K)$, and inclusion, subconjugacy, and conjugation morphisms.
- `MulAction.mem_fixedPoints_quotient_iff`, `MulAction.inv_coe_mem_fixedPoints_quotient_iff`, `MulAction.cosetFixedPointEval`: characterization of fixed cosets $(G / K)^H$ via subconjugacy and the Yoneda evaluation bijection $(H \longrightarrow K) \simeq (G / K)^H$.
- `MulAction.OrbitCat.fixedPointsMap`, `MulAction.fixedPointsConjHomeomorph`, `MulAction.fixedPointFunctor`, `EquivariantMap.fixedPointNatTrans`, `EquivariantHomeomorph.fixedPointNatIso`: Elmendorf's contravariant fixed-point functor $\Phi^G(X) \colon \mathrm{Orb}_G^{\mathrm{op}} \to \mathbf{Top}$ and its naturality in equivariant continuous maps and homeomorphisms.
- `MulAction.SignReflectReal`, `MulAction.IsFixedPointDiagram`, `MulAction.isFixedPointDiagram_fixedPointFunctor`, `MulAction.IsFixedPointDiagram.natIsoFixedPointFunctor`, `MulAction.exists_nontrivial_isFixedPointDiagram`, `MulAction.exists_nontrivial_not_isFixedPointDiagram`: real sign-reflection carrier, existence, uniqueness up to natural isomorphism, and `[Nontrivial]` separating witnesses for fixed-point diagram models.
- `EquivariantMap.IsBredonWeakEquiv`, `EquivariantMap.IsBredonWeakEquiv.id`, `EquivariantMap.IsBredonWeakEquiv.comp`, `EquivariantMap.IsBredonWeakEquiv.of_postcomp`, `EquivariantMap.IsBredonWeakEquiv.of_precomp`, `EquivariantHomotopyEquiv.isBredonWeakEquiv`, `MulAction.mulRightUnitsEquivariantHomeomorph`, `MulAction.mulRightUnitsEquivariantMap`, `MulAction.not_equivariantHomotopic_mulRightUnits_two_neg_one`, `MulAction.exists_nontrivial_isBredonWeakEquiv`, `MulAction.exists_nontrivial_not_isBredonWeakEquiv`: Bredon weak equivalences, 2-out-of-3 closure, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Bredon orbit category, coset fixed-point Yoneda equivalence, Elmendorf fixed-point functor, and Bredon weak equivariant equivalence predicate. (7 declarations; Bredon 1967; Elmendorf 1983; tom Dieck 1987)
- *theorem, exact match* — Fixed-point diagram characterization and invariance of Bredon weak equivalences under equivariant homotopy and equivariant homotopy equivalence. (3 declarations; Bredon 1967; Elmendorf 1983; tom Dieck 1987)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Bredon 1967](https://doi.org/10.1007/bfb0082690), *Equivariant Cohomology Theories*; [Elmendorf 1983](https://doi.org/10.1090/s0002-9947-1983-0690052-0), *Systems of Fixed Point Sets*


### Group-Orbit Open Covers, Affine Braid Groups, and Simple Connectedness

`PaperLib.Topology.Homotopy.OrbitSimpleConnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/OrbitSimpleConnected.lean) · 102 public theorems · 26 definitions · 1,482 lines

Reusable Seifert--van Kampen criteria for simple connectedness from structured open covers, free-group and affine-braid-group orbit covers, and Bridgeland stability chambers:

1. **Seifert--van Kampen open-cover criteria**: `simplyConnectedSpace_union_of_isOpen`, `simplyConnectedSpace_of_directed_iUnion_isOpen`, `simplyConnectedSpace_of_star_isOpen`, and `simplyConnectedSpace_of_attach_disjoint_isOpen`.
2. **Free-group / Bass--Serre orbit covers**: `FreeGroup.syllableLength`, `FreeGroup.lastGen?`, `FreeGroup.existsUnique_mul_of_zpow_of_ne_one`, `simplyConnectedSpace_of_freeGroup_orbit_cover`.
3. **Contractible Bridgeland chamber space**: `bridgelandChamberSpace`, `chamberLt`, `chamberGt`, `chamberEq`, convexity/contractibility/simple-connectedness, and `bridgelandChamberSwap`.
4. **Affine braid groups $B_{N+1}$ and $B_2 \simeq F_2 \rtimes \mathbb{Z}/2\mathbb{Z}$**: `AffineBraidGroup N` ($r^{N+1} = 1$), `affineBraidGroupTwoEquiv`, `affineBraidGroupTwo_braid_ne`, `affineBraidGroupTwo_r_ne_one`, `simplyConnectedSpace_of_affineBraidGroupTwo_orbit_cover`.
5. **Authentic witnesses**: explicit chamber points, `FreeGroup Unit`-orbit covers of `ℝ` and `combPlane`, and the slit-plane disconnected-overlap sharpness counterexample.

**Main declarations**

- `simplyConnectedSpace_union_of_isOpen`, `simplyConnectedSpace_of_directed_iUnion_isOpen`, `simplyConnectedSpace_iUnion_of_directed_isOpen`, `simplyConnectedSpace_of_star_isOpen`, `simplyConnectedSpace_of_attach_disjoint_isOpen`
- `FreeGroup.syllableLength`, `FreeGroup.lastGen?`, `FreeGroup.existsUnique_mul_of_zpow_of_ne_one`, `simplyConnectedSpace_of_freeGroup_orbit_cover`
- `bridgelandChamberSpace`, `chamberLt`, `chamberGt`, `chamberEq`, `bridgelandChamberSwap`, `bridgelandChamberSpaceSwap`
- `AffineBraidGroup`, `AffineBraidGroup.r`, `AffineBraidGroup.gen`, `AffineBraidGroup.lift`, `affineBraidGroupTwoEquiv`, `affineBraidGroupTwoFreeIncl`, `affineBraidGroupTwo_braid_ne`, `affineBraidGroupTwo_r_ne_one`, `simplyConnectedSpace_of_affineBraidGroupTwo_orbit_cover`
- `simplyConnectedSpace_real_of_freeGroup_orbit_cover`, `combPlane`, `simplyConnectedSpace_combPlane`, `slitRightComplex`, `slitLeftComplex`, `not_isPathConnected_slitRight_inter_slitLeft`, `not_simplyConnectedSpace_slitRight_union_slitLeft`

**Literature-linked results**

- *theorem, exact match* — Bridgeland stability chamber model space, affine braid group presentation, and semidirect-product equivalence B̃₂ ≃ F₂ ⋊ ℤ/2ℤ. (3 declarations; Bridgeland 2007; Khovanov & Seidel 2001)
- *theorem, exact match* — Seifert-van Kampen simple-connectedness criteria for open covers and group-orbit covers, plus punctured-plane non-simple-connectedness witness when the intersection is disconnected. (6 declarations; Hatcher 2002; Munkres 2000; Bridgeland 2007)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Khovanov & Seidel 2001](https://doi.org/10.1090/s0894-0347-01-00374-5), *Quivers, Floer cohomology, and braid group actions*


### Path 2-Homotopies, Tracks, and Convex Cube Parameter Interpolation

`PaperLib.Topology.Homotopy.PathTrack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/PathTrack.lean) · 86 public theorems · 32 definitions · 969 lines

For a topological space `X` and continuous paths `p, q : Path x y`, retaining relative path homotopies `F : Path.Homotopy p q` up to boundary-preserving `2`-homotopy relative to the square boundary `unitInterval.squareBoundary` (`∂(I × I)`) produces *tracks* `Path.Track p q`.

**Main declarations**

- `unitInterval.squareBoundary`: the topological boundary `∂(I × I)` of the unit square.
- `Path.Homotopy.TwoHomotopy`, `Path.Homotopy.TwoHomotopic`, `Path.Homotopy.twoHomotopicSetoid`: boundary-preserving `2`-homotopies between relative path homotopies and their setoid.
- `Path.Track`: tracks modulo `TwoHomotopic`, with vertical (`Path.Track.id`, `Path.Track.vcomp`, `Path.Track.symm`), horizontal (`Path.Track.hcomp`, `Path.Track.whiskerLeft`, `Path.Track.whiskerRight`), and functorial (`Path.Track.map`) operations.
- `Path.Homotopy.assocParam`, `Path.Homotopy.transReflParam`, `Path.Homotopy.reflTransParam`, `Path.Homotopy.affineInterp`: canonical unit-interval reparametrization maps for associativity, right/left unitor pause-collapsing, and affine parameter interpolation.
- `Path.Homotopy.ofParameterMap`, `Path.Homotopy.TwoHomotopy.ofConvexInterpolation`, `Path.Homotopy.twoHomotopic_of_convex_interpolation`, `Path.Homotopy.twoHomotopic_of_factor_convex`, `Path.Homotopy.twoHomotopic_of_factor_path`, `Path.Homotopy.twoHomotopic_of_factor_homotopy`, `Path.Homotopy.twoHomotopic_reparam_naturality`: convex cube parameter interpolation and its `1`D, `2`D, and naturality specializations.
- `Path.Track.id_vcomp`, `Path.Track.vcomp_id`, `Path.Track.vcomp_assoc`, `Path.Track.vcomp_symm`, `Path.Track.symm_vcomp`, `Path.Track.vcomp_hcomp_vcomp`, `Path.Track.whiskerLeft_vcomp_whiskerRight`, `Path.Track.whiskerRight_vcomp_whiskerLeft`: vertical groupoid and horizontal interchange laws on tracks.

**Literature-linked results**

- *theorem, exact match* — Square boundary ∂(I × I), relative 2-homotopies, path tracks, vertical/horizontal track compositions and whiskering, and convex parameter-interpolation constructor. (9 declarations; Hardie, Kamps & Kieboom 2000; Whitehead 1978)
- *theorem, exact match* — Groupoid laws for vertical track composition, middle-four interchange law, and functoriality of horizontal composition. (5 declarations; Hardie, Kamps & Kieboom 2000; Whitehead 1978)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Hardie, Kamps & Kieboom 2000](https://doi.org/10.1007/978-94-017-2529-3_11), *A Homotopy 2-Groupoid of a Hausdorff Space*


### Relative Topological Complexity and Strict Sectional Category

`PaperLib.Topology.Homotopy.RelativeTopologicalComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/RelativeTopologicalComplexity.lean) · 77 public theorems · 31 definitions · 870 lines

Flags: 3 formalization caveats

Strict and closed sectional covers, open-neighborhood homotopy-retraction transfer for local homotopy sections, relative topological complexity $\mathrm{TC}(X, Y)$, and compact-open supremum metric metrizability of $C(\alpha, \beta)$ and the relative path space $P(X, Y)$.

**Main declarations**

- `ContinuousMap.HasStrictSectionOn`, `TauCeti.StrictSectionalCover`, `TauCeti.strictSectionalCategoryCount`, `TauCeti.strictSectionalCategory`, `TauCeti.IsHurewiczFibration.strictSectionalCategoryCount_eq`, `TauCeti.IsHurewiczFibration.strictSectionalCategory_eq`: strict sections and Hurewicz equality.
- `ContinuousMap.HasHomotopySectionOn.of_retraction`, `TauCeti.ClosedSectionalCover`, `TauCeti.closedSectionalCategoryCount`, `TauCeti.closedSectionalCategory`, `TauCeti.SectionalCover.ofNeighborhoodRetractions`, `TauCeti.sectionalCategoryCount_le_of_neighborhoodRetractions`, `TauCeti.sectionalCategory_le_of_neighborhoodRetractions`: closed covers and retraction transfer.
- `TauCeti.RelativePathSpace`, `TauCeti.relativePathEndpoints`, `TauCeti.isHurewiczFibration_relativePathEndpoints`, `TauCeti.relativeDiag`, `TauCeti.constRelativePath`, `TauCeti.terminalRelativePath`, `TauCeti.relativePathHomotopyEquiv`, `TauCeti.relativeTopologicalComplexityCount`, `TauCeti.relativeTopologicalComplexity`, `TauCeti.relativeTopologicalComplexity_eq_strictSectionalCategory`, `TauCeti.relativeTopologicalComplexity_eq_sectionalCategory_relativeDiag`, `TauCeti.relativeTopologicalComplexity_univ_eq`, `TauCeti.relativeTopologicalComplexity_eq_zero_iff`, `TauCeti.relativeTopologicalComplexity_singleton_eq_normalizedLSCategory`: relative path space, endpoint fibration, four-way characterization, and explicit values on $\mathbb{R}$ and $S^1$.
- `ContinuousMap.compactOpen_eq_supMetric`, `TauCeti.relativePathSpace_dist_eq_iSup`, `TauCeti.relativePathSpace_dist_le_iff`, `TauCeti.relativePathSpace_dist_lt_iff`, `TauCeti.relativePathSpace_metrizableSpace`: compact-open supremum metric metrizability.

**Literature-linked results**

- *theorem, exact match* — Strict and closed sectional covers/category, relative path space P(X, Y), and relative topological complexity TC(X, Y). (11 declarations; Farber 2008; Farber 2003; Schwarz 1966; Cornea, Lupton, Oprea & Tanré 2003)
- *theorem, exact match* — Equivalence of strict and homotopy sections for Hurewicz fibrations, vanishing and singleton-LS-category reduction of TC(X, Y), and supremum-metric identification of the compact-open topology on P(X, Y). (5 declarations; Farber 2008; Farber 2003; Schwarz 1966; Engelking 1989)

**Sources**: [Farber 2008](https://doi.org/10.4171/054), *Invitation to Topological Robotics*; [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; Engelking 1989, *General Topology*; [Farber 2003](https://doi.org/10.1007/s00454-002-0760-9), *Topological Complexity of Motion Planning*; [Schwarz 1966](https://doi.org/10.1090/trans2/055/03), *The genus of a fiber space*


### Schwarz Sectional Category and Farber Topological Complexity

`PaperLib.Topology.Homotopy.SectionalCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/SectionalCategory.lean) · 62 public theorems · 17 definitions · 889 lines

Flags: 2 formalization caveats

This module develops Schwarz's *sectional category* (`TauCeti.sectionalCategoryCount`, `TauCeti.sectionalCategory`) of a continuous map $p \colon E \to B$ and Farber's *topological complexity* (`TauCeti.topologicalComplexityCount`, `TauCeti.topologicalComplexity`) of a topological space $X$, building on `TauCeti.lsCategoryCount`, `TauCeti.normalizedLSCategory`, Hurewicz fibrations (`TauCeti.IsHurewiczFibration`), and topological homotopy pullbacks (`HomotopyPullback`).

**Main declarations**

- `ContinuousMap.HasHomotopySectionOn`, `TauCeti.SectionalCover`, `TauCeti.sectionalCategoryCount`, `TauCeti.sectionalCategory`: local homotopy sections, finite open sectional covers, and unnormalized/normalized Schwarz sectional category.
- `TauCeti.sectionalCategoryCount_mono`, `TauCeti.sectionalCategoryCount_union_le`, `TauCeti.sectionalCategoryCount_homotopyPullback_le`, `TauCeti.sectionalCategoryCount_le_comp_right`, `TauCeti.sectionalCategoryCount_univ_eq_of_homotopyEquiv`, `TauCeti.IsHurewiczFibration.hasHomotopySectionOn_iff`, `TauCeti.IsHurewiczFibration.sectionalCategoryCount_pullback_le`: calculus of sectional category, homotopy-pullback base change, homotopy invariance, and Hurewicz fibration strictification.
- `TauCeti.sectionalCategoryCount_le_lsCategoryCount`, `TauCeti.lsCategoryCount_le_sectionalCategoryCount`, `TauCeti.sectionalCategoryCount_eq_lsCategoryCount`, `TauCeti.sectionalCategory_const_false_bool`: Lusternik--Schnirelmann category comparison bounds, exact equality for path-connected base and nonempty contractible total space, and the disconnected two-point sharpness counterexample.
- `TauCeti.freePathEndpoints`, `TauCeti.isHurewiczFibration_freePathEndpoints`, `TauCeti.topologicalComplexityCount`, `TauCeti.topologicalComplexity`, `ContinuousMap.HomotopyEquiv.topologicalComplexity_eq`, `TauCeti.normalizedLSCategory_le_topologicalComplexity`, `TauCeti.topologicalComplexity_le_normalizedLSCategory_prod`, `TauCeti.topologicalComplexity_eq_zero_iff`, `TauCeti.topologicalComplexity_eq_normalizedLSCategory_of_isTopologicalGroup`, `TauCeti.topologicalComplexity_real`, `TauCeti.topologicalComplexity_circle`: Farber topological complexity, Hurewicz fibration of free-path endpoints, sandwich bounds, contractibility criterion, Farber--Lupton--Scherer theorem for path-connected topological groups, and explicit values $\mathrm{TC}(\mathbb{R}) = 0$ and $\mathrm{TC}(S^1) = 1$.

**Literature-linked results**

- *theorem, exact match* — Local homotopy sections, Schwarz sectional category, free path-endpoint fibration, and Farber topological complexity. (7 declarations; Schwarz 1966; Farber 2003; Farber 2008)
- *theorem, exact match* — Homotopy invariance of TC, bounds cat(X) ≤ TC(X) ≤ cat(X × X), contractibility iff TC = 0, Farber's identity TC(G) = cat(G) for topological groups, and TC(S¹) = 1. (6 declarations; Schwarz 1966; Farber 2003; Farber 2008)

**Sources**: [Farber 2008](https://doi.org/10.4171/054), *Invitation to Topological Robotics*; [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [Schwarz 1966](https://doi.org/10.1090/trans2/055/03), *The genus of a fiber space*; [Farber 2003](https://doi.org/10.1007/s00454-002-0760-9), *Topological Complexity of Motion Planning*


### Mardešić's Shape Category of Topological Spaces and Pro-ANR Resolutions

`PaperLib.Topology.Homotopy.Shape.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/Shape/Basic.lean) · 78 public theorems · 29 definitions · 1,208 lines

This module develops Mardešić's shape category $\mathbf{Sh}$ of arbitrary topological spaces (Mardešić 1973; Mardešić–Segal 1982) and Morita's pro-homotopy ANR-expansion bridge to `TauCeti.Pro`, proved under standard Lean axioms on top of `TopologicalSpace.IsAbsoluteNeighborhoodRetractForMetrizable`, `TopCat.HomotopyCat`, and `ContinuousMap.Homotopic.Quotient`.

**Main declarations**

- `PaperLib.TopologicalSpace.IsAbsoluteNeighborhoodRetractForMetrizable.t2Space`, `PaperLib.TopologicalSpace.isAbsoluteRetractForMetrizable_punit`, `PaperLib.TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_punit`, `PaperLib.TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_real`, `PaperLib.TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_unitInterval`, `PaperLib.TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_circle`, `PaperLib.TopologicalSpace.isAbsoluteNeighborhoodRetractForMetrizable_unitAddCircle`: Hausdorff separation and canonical metrizable ANR witnesses on `PUnit`, `ℝ`, `unitInterval`, `Circle`, and `UnitAddCircle`.
- `PaperLib.TopCat.HomotopyCat.homEquivQuotient`, `PaperLib.TopCat.HomotopyCat.isoOfHomotopyEquiv`, `PaperLib.TopCat.HomotopyCat.homotopyEquivOfIso`, `PaperLib.TopCat.HomotopyCat.nonempty_iso_iff_nonempty_homotopyEquiv`: functorial identification of morphisms and isomorphisms in `TopCat.HomotopyCat` with `ContinuousMap.Homotopic.Quotient` and `ContinuousMap.HomotopyEquiv`.
- `PaperLib.TopCat.ANRHomotopyCat`, `PaperLib.TopCat.ANRHomotopyCat.of`, `PaperLib.TopCat.ANRHomotopyCat.inclusion`, `PaperLib.TopCat.anrHomotopyFunctor`: the full homotopy subcategory of metrizable ANRs and the covariant homotopy-probe functor $P \mapsto \mathrm{Hom}_{\mathrm{Ho}(\mathbf{Top})}(X, P) \simeq [X, P]$.
- `PaperLib.TopCat.ShapeCat`, `PaperLib.TopCat.ShapeCat.Hom`, `PaperLib.TopCat.ShapeCat.quotientApp`, `PaperLib.TopCat.ShapeCat.fromHomotopyCat`, `PaperLib.TopCat.ShapeCat.functor`, `PaperLib.TopCat.ShapeCat.isoOfHomotopyEquiv`, `PaperLib.TopCat.ShapeCat.isoOfHomeomorph`: Mardešić's shape category, componentwise action on $[Y, P] \to [X, P]$, shape functor $\mathbf{Top} \to \mathbf{Sh}$, and homotopy invariance.
- `PaperLib.TopCat.ShapeCat.isIso_iff_forall_bijective_quotientApp`, `PaperLib.TopCat.ShapeCat.isIso_functor_map_iff`, `PaperLib.TopCat.ShapeCat.isIso_functor_map_iff_bijective_compLeft`: Mardešić's shape equivalence characterization via bijectivity on $[-, P]$ for all $P \in \mathrm{ANR}(\mathfrak{M})$.
- `PaperLib.TopCat.ShapeCat.homToANREquiv`, `PaperLib.TopCat.ShapeCat.fromANRHomotopyCat`, `PaperLib.TopCat.ShapeCat.fullyFaithfulOnANR`, `PaperLib.TopCat.ShapeCat.nonempty_iso_iff_nonempty_homotopyEquiv_of_anr`, `PaperLib.TopCat.ShapeCat.isEmpty_circle_iso_punit`: Mardešić's Yoneda theorem identifying shape morphisms into metrizable ANRs with free homotopy classes, full faithfulness on metrizable ANRs, and shape non-equivalence between `Circle` and `PUnit`.
- `PaperLib.TopCat.ShapeCat.IsANRExpansion`, `PaperLib.TopCat.ShapeCat.isANRExpansion_const`, `PaperLib.TopCat.ShapeCat.isANRExpansion_punit`, `PaperLib.TopCat.ShapeCat.IsANRExpansion.precomp_iff_isIso_functor_map`, `PaperLib.TopCat.ShapeCat.IsANRExpansion.natIsoIndInclusion`, `PaperLib.TopCat.ShapeCat.IsANRExpansion.anrHomotopyFunctorIso`, `PaperLib.TopCat.ShapeCat.IsANRExpansion.homEquivPro`, `PaperLib.TopCat.ShapeCat.IsANRExpansion.isoEquivPro`: Morita's conditions (E1)–(E2) for cofiltered ANR-expansions and the natural equivalence between shape morphisms $X \to Y$ and pro-homotopy morphisms in `TauCeti.Pro PaperLib.TopCat.ANRHomotopyCat`.

**Literature-linked results**

- *theorem, exact match* — Full faithfulness of the shape functor on metrizable ANRs (shape equivalence coincides with homotopy equivalence on ANRs) and Morita's equivalence between shape morphisms and pro-homotopy morphisms between ANR-expansions. (4 declarations; Mardešić 1973; Morita 1975; Borsuk 1968)

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Mardešić 1973](https://doi.org/10.1016/0016-660x(72)90018-9), *Shapes for topological spaces*; [Morita 1975](https://doi.org/10.4064/fm-86-3-251-259), *On shapes of topological spaces*; [Borsuk 1968](https://doi.org/10.4064/fm-62-3-223-254), *Concerning homotopy properties of compacta*


### Equivariant Shape Theory and Morita's Pro-$G$-ANR Bridge

`PaperLib.Topology.Homotopy.Shape.Equivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/Shape/Equivariant.lean) · 92 public theorems · 41 definitions · 1,484 lines

Mardešić–Antonyan equivariant shape theory for topological $G$-spaces, proved with standard Lean axioms on top of `PaperLib.MulAction.TopGSpace`, `PaperLib.TopologicalSpace.IsEquivariantANR`, `PaperLib.CategoryTheory.EquivariantHomotopyCat`, `PaperLib.CategoryTheory.EquivariantANRCat`, `PaperLib.CategoryTheory.IsAssociatedInverseSystem`, and `TauCeti.Pro`.

**Public declarations** (extracted from source; the module docstring lists none)

`ulift`, `equivariantHomeomorphULift`, `isoOfEquivariantHomotopyEquiv`, `isoOfEquivariantHomotopyEquiv_hom`, `isoOfEquivariantHomotopyEquiv_inv`, `equivariantHomotopyEquivOfIso`, `nonempty_iso_iff_nonempty_equivariantHomotopyEquiv`, `of`, `of_obj`, `of_toTopGSpace`, `inclusion`, `fullyFaithfulInclusion`, `inclusion_obj`, `inclusion_map`, `anrEquivariantHomotopyFunctor`, `anrEquivariantHomotopyFunctor_def`, `anrEquivariantHomotopyFunctor_obj`, `anrEquivariantHomotopyFunctor_map_apply`, `EquivariantShapeCat`, `of_as`, `Hom`, `hom_ext`, `hom_ext_app`, `id_toNatTrans`, `comp_toNatTrans`, `homEquivNatTrans`, `homEquivNatTrans_apply`, `homEquivNatTrans_symm_apply`, `quotientApp`, `quotientApp_def`, `quotientApp_id`, `quotientApp_comp`, `quotientApp_comp_apply`, `quotientApp_naturality`, `hom_ext_quotientApp`, `fromEquivariantHomotopyCat`, `fromEquivariantHomotopyCat_obj`, `fromEquivariantHomotopyCat_map_toNatTrans_app`, `quotientApp_fromEquivariantHomotopyCat_map`, `homOfEquivariantMap` …

**Literature-linked results**

- *theorem, exact match* — Yoneda full faithfulness of equivariant shape on G-ANRs, Morita's pro-G-ANR isomorphism for associated inverse systems, and equivariant shape invariance of equivariant movability. (4 declarations; Antonian & Mardešić 1987; Morita 1975)

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Antonian & Mardešić 1987](https://doi.org/10.4064/fm-127-3-213-224), *Equivariant shape*; [Morita 1975](https://doi.org/10.4064/fm-86-3-251-259), *On shapes of topological spaces*


### Equivariant Resolutions, Alexandroff Ambient Spaces, and Associated Inverse Systems

`PaperLib.Topology.Homotopy.Shape.EquivariantResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/Shape/EquivariantResolution.lean) · 34 public theorems · 33 definitions · 1,495 lines

This module establishes Morita's associated-inverse-system resolution theorems in the equivariant homotopy category `PaperLib.CategoryTheory.EquivariantHomotopyCat` for compact topological groups:

1. **Topological and equivariant inverse sequences and the Alexandroff-tower ambient space** (`PaperLib.TopInverseSeq`, `PaperLib.EquivariantTopInverseSeq`, `PaperLib.InverseSeqAmbient`): Alexandroff-style ambient topology on $(\varprojlim C) \sqcup \bigsqcup_n C_n$, closed embedding of the limit, open stage slices, tail-absorption of open neighborhoods of the limit, compactness, Hausdorffness, second-countability, metrizability, and continuous `G`-actions.
2. **Compact inverse-limit and Lie-quotient-tower resolutions** (`PaperLib.CategoryTheory.IsAssociatedInverseSystem.of_compact_inverseSeq`, `PaperLib.CategoryTheory.IsAssociatedInverseSystem.of_lieQuotientTower`, `PaperLib.CategoryTheory.IsAssociatedInverseSystem.of_lieQuotientTowerBot`): every compact `G`-space homeomorphically presented as the inverse limit of compact `G`-ANRs admits an associated inverse `G`-ANR system, specializing to Lie quotient towers `G ⧸ N_n` converging to `G ⧸ H` or `G`.
3. **Canonical `RightShiftSpace` $G$-ANR sequence for compact metrizable $G$-spaces** (`PaperLib.CategoryTheory.metricShiftDiagram`, `PaperLib.CategoryTheory.metricShiftProj`, `PaperLib.CategoryTheory.IsAssociatedInverseSystem.of_compact_metrizable`): nested open `1/(n+1)`-neighborhood sequence in `PaperLib.MulAction.RightShiftSpace` (with `PEmpty` in the empty case) yielding an associated inverse `G`-ANR sequence for every compact metrizable `G`-space.
4. **Domain-authentic witnesses** (`PaperLib.CategoryTheory.exists_associated_isLieQuotientKernel_seq_cantorGroup`, `PaperLib.CategoryTheory.isAssociatedInverseSystem_circle_metricShift`): explicit finite-quotient `CantorGroup`-ANR sequence for `CantorGroup` and metric-shift `Circle`-ANR sequence for `Circle`.

**Public declarations** (extracted from source; the module docstring lists none)

`TopInverseSeq`, `continuous_bond`, `continuous_bondingMap`, `truncate`, `truncate_toInverseSeq`, `IsEquivariant`, `IsEquivariant.bondingMap_smul`, `EquivariantTopInverseSeq`, `bond_smul`, `bondingMap_smul`, `equivariantBond`, `equivariantBond_apply`, `equivariantBondingMap`, `equivariantBondingMap_apply`, `truncate`, `truncate_toTopInverseSeq`, `InverseSeqAmbient`, `basicOpen`, `basicOpen_def`, `mem_basicOpen_limit`, `mem_basicOpen_stage`, `stageSet`, `stageSet_def`, `notMem_stageSet_limit`, `mem_stageSet_stage`, `isOpen_iff`, `isOpen_basicOpen`, `isOpen_stageSet`, `isOpenEmbedding_stage`, `isClosedEmbedding_limit`, `exists_stage_subset_of_isOpen`, `metrizableSpace`, `smul_limit`, `smul_stage`, `limitSubMulAction`, `mem_limitSubMulAction_iff`, `equivariantStage`, `equivariantStage_apply`, `diagram`, `diagram_obj` …

**Literature-linked results**

- *theorem, close match* — Metrizability and compactness of the Alexandroff-tower ambient space and Morita's associated-inverse-system theorem for sequential inverse limits of compact metrizable G-spaces and Lie quotient towers. (4 declarations; Antonian & Mardešić 1987; Morita 1975)

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Antonian & Mardešić 1987](https://doi.org/10.4064/fm-127-3-213-224), *Equivariant shape*; [Morita 1975](https://doi.org/10.4064/fm-86-3-251-259), *On shapes of topological spaces*


### Unreduced Cone over a Sphere, Closed-Ball Adjunction Spaces, and Radial Collar Equivalence

`PaperLib.Topology.Homotopy.SphereConeBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/SphereConeBall.lean) · 38 public theorems · 19 definitions · 1,095 lines

This module relates the unreduced cone and mapping cone of a continuous map out of the unit sphere $S(E) = \{x \in E \mid \|x\| = 1\}$ in a finite-dimensional real normed space $E$ to the closed unit ball $D(E) = \{x \in E \mid \|x\| \le 1\}$ and closed-ball adjunction spaces $D(E) \cup_f Y$, and constructs an explicit radial-collar homotopy equivalence between $D(E) \cup_f Y$ and $D(E) \cup_g Y$ from a homotopy $H \colon f \simeq g$.

**Main declarations**

- `TauCeti.TopologicalCone.sphereHomeomorphClosedBall`: canonical homeomorphism $\mathrm{C}(S(E)) \simeqₜ D(E)$ sending the apex to $0$ and $(t, u)$ to $t \cdot u$, covering both nontrivial and subsingleton normed spaces $E$.
- `TopologicalSpace.ClosedBallAdjunctionSpace`: the adjunction space $D(E) \cup_f Y$ obtained by attaching $D(E)$ to $Y$ along $S(E) \subseteq D(E)$ via $f \colon S(E) \to Y$, with canonical maps `inl`, `inr`, universal descent `desc` and `descContinuousMap`, boundary identification `inl_apply_of_mem_sphere`, induction principle `ind`, extensionality `hom_ext`, and `CompactSpace` instance.
- `TauCeti.MappingCone.homeomorphClosedBallAdjunction`: canonical homeomorphism $\mathrm{C}_f \simeqₜ D(E) \cup_f Y$ for $f \in C(S(E), Y)$.
- `TopologicalSpace.ClosedBallAdjunctionSpace.collarHomotopyMap` and `TopologicalSpace.ClosedBallAdjunctionSpace.collarHomotopyEquiv`: explicit radial-collar map and homotopy equivalence $D(E) \cup_f Y \simeqₕ D(E) \cup_g Y$ induced by $H \colon f \simeq g$.
- `TopologicalSpace.ClosedBallAdjunctionSpace.collarRawFormula_not_wellDefined_on_sphere_zero`: counterexample over $\mathbb{R}^1$ showing that replacing the reversed collar parameter $2 - 2\|x\|$ with $2\|x\| - 1$ violates boundary gluing along $S(E)$.

**Literature-linked results**

- *theorem, exact match* — Cone-ball homeomorphism CS(E) ≃ₜ D(E), cell-attachment space D(E) ∪_f Y, mapping-cone identification, and radial-collar homotopy equivalence for homotopic attaching maps. (5 declarations; Hatcher 2002; tom Dieck 2008; Lundell & Weingram 1969)
- *theorem, exact match* — Compatibility properties of the cone-ball and mapping-cone identifications and S⁰ degeneracy witness for naive collar rescaling. (3 declarations; Hatcher 2002; tom Dieck 2008)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*


### Thin Loops, Thin Equivalence, and the Thin Fundamental Groupoid

`PaperLib.Topology.Homotopy.ThinGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/ThinGroupoid.lean) · 60 public theorems · 11 definitions · 1,038 lines

This module develops the theory of thin loops, thin equivalence of continuous paths (Barrett 1991, Caetano--Picken 1994), and the thin fundamental groupoid of a topological space, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Path.IsThinLoop`, `PaperLib.Path.ThinEquiv`, `PaperLib.Path.thinEquivSetoid`: thin null-homotopic loops, finite-chain thin equivalence of paths, and its setoid.
- `PaperLib.ThinFundamentalGroupoid`, `PaperLib.ThinFundamentalGroupoid.equiv`, `PaperLib.ThinFundamentalGroupoid.instGroupoid`: the thin fundamental groupoid and its `CategoryTheory.Groupoid` structure.
- `PaperLib.ThinFundamentalGroupoid.map`, `PaperLib.ThinFundamentalGroupoid.toFundamentalGroupoid`: functorial pushforward along continuous maps and canonical projection to `FundamentalGroupoid X`.
- `PaperLib.ThinFundamentalGroupoid.realEquivCodiscrete`, `PaperLib.FundamentalGroupoid.uniqueHomReal`, `PaperLib.FundamentalGroupoid.realEquivCodiscrete`: equivalences with `CategoryTheory.Codiscrete ℝ`.

**Main results**

- `PaperLib.Path.isThinLoop_def`, `PaperLib.Path.isThinLoop_iff`, `PaperLib.Path.IsThinLoop.homotopic`, `PaperLib.Path.isThinLoop_refl`, `PaperLib.Path.IsThinLoop.symm`, `PaperLib.Path.IsThinLoop.cast`, `PaperLib.Path.IsThinLoop.map`, `PaperLib.Path.isThinLoop_trans_symm`, `PaperLib.Path.isThinLoop_symm_trans`.
- `PaperLib.Path.thinEquiv_def`, `PaperLib.Path.ThinEquiv.of_isThinLoop`, `PaperLib.Path.ThinEquiv.refl`, `PaperLib.Path.ThinEquiv.symm`, `PaperLib.Path.ThinEquiv.trans`, `PaperLib.Path.ThinEquiv.homotopic`, `PaperLib.Path.ThinEquiv.map`, `PaperLib.Path.IsThinLoop.thinEquiv_refl`.
- `PaperLib.Path.IsThinLoop.of_convex_range`, `PaperLib.Real.convex_range_path`, `PaperLib.Real.isThinLoop`, `PaperLib.Real.thinEquiv`, `PaperLib.unitInterval.isThinLoop`, `PaperLib.unitInterval.thinEquiv`.
- `PaperLib.Path.thinEquiv_reparam`, `PaperLib.Path.thinEquiv_trans_refl`, `PaperLib.Path.thinEquiv_refl_trans`, `PaperLib.Path.thinEquiv_subpath_trans_subpath`, `PaperLib.Path.thinEquiv_trans_assoc`, `PaperLib.Path.ThinEquiv.whisker_left`, `PaperLib.Path.ThinEquiv.whisker_right`, `PaperLib.Path.ThinEquiv.trans_congr`, `PaperLib.Path.ThinEquiv.symm_congr`.
- `PaperLib.ThinFundamentalGroupoid.id_eq_path_refl`, `PaperLib.ThinFundamentalGroupoid.comp_eq`, `PaperLib.ThinFundamentalGroupoid.inv_eq`, `PaperLib.ThinFundamentalGroupoid.quotient_subpath_trans`, `PaperLib.ThinFundamentalGroupoid.quotient_subpath_comp`, `PaperLib.ThinFundamentalGroupoid.toFundamentalGroupoid_obj_bijective`, `PaperLib.ThinFundamentalGroupoid.instFullToFundamentalGroupoid`, `PaperLib.ThinFundamentalGroupoid.map_comp_toFundamentalGroupoid`.
- `PaperLib.Circle.not_thinEquiv_of_degree_ne`, `PaperLib.Circle.not_thinEquiv_expLoop_refl`, `PaperLib.Circle.not_isThinLoop_expLoop`.

**Literature-linked results**

- *theorem, exact match* — Functoriality of the thin fundamental groupoid, naturality of projection to Π₁(X), and non-thinness of nonzero-degree loops on S¹. (4 declarations; Barrett 1991; Caetano & Picken 1994)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Barrett 1991](https://doi.org/10.1007/bf00671007), *Holonomy and path structures in general relativity and Yang-Mills theory*; [Caetano & Picken 1994](https://doi.org/10.1142/s0129167x94000425), *An axiomatic definition of holonomy*


### CW Complex Structure, Homotopy Extension, and Homotopy Invariance for Wedge Sums

`PaperLib.Topology.Homotopy.WedgeSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Homotopy/WedgeSum.lean) · 61 public theorems · 32 definitions · 1,390 lines

Point-set embeddings, basepoint homotopy extension properties (HEP), canonical structural homeomorphisms, finite CW complex structures, and pointed/unpointed homotopy invariance of the wedge sum `TauCeti.WedgeSum x`.

**Main declarations**

- **Embeddings and HEP**: `isClosed_base`, `isClosedEmbedding_incl`, `isClosed_range_incl`, `mem_range_incl_iff`, `range_incl_eq`, `hasHomotopyExtensionProperty_base`, `instDiscreteTopology`, `instFinite`.
- **Structural homeomorphisms**: `pairFamily`, `pairPt`, `isEmptyHomeomorphPUnit`, `uniqueHomeomorph`, `elimPUnitHomeomorph`, `sumHomeomorph`, `sumULiftHomeomorph`, `optionHomeomorph`, `optionULiftHomeomorph`, `boolBinaryCommHomeomorph`, `punitRightHomeomorph`, `punitLeftHomeomorph`, `boolBinaryAssocHomeomorph`, `constBoolHomeomorphFin`, `pairConstULiftBoolHomeomorphSum`, `constSphereZeroHomeomorphFin`.
- **Finite CW structure**: `cwComplexUniv`, `finite_cwComplexUniv`, `base_mem_skeletonLT_one`, `nat_card_cell_cwComplexUniv_zero`, `nat_card_cell_cwComplexUniv_succ`, `summandSubcomplex`, `iSup_summandSubcomplex`, `coe_inf_summandSubcomplex`, `finiteCWType_of_cwComplex`, `finiteCWType`.
- **Homotopy invariance & witnesses**: `pointedHomotopyEquivCongr`, `homotopyEquivCongrRel`, `pointedHomotopyEquivCongr_of_hep`, `homotopyEquivCongr_of_hep`, `homotopyEquivCongr_of_pathConnected`, `pointedHomotopyEquivSubfamily_of_contractible`, `homotopyEquivSubfamily_of_contractible`, `nontrivial_constBool_fin_two`, `nontrivial_wedgeSum_sphereOne_fin_two`, `nontrivial_wedgeSum_circle_fin_two_cw`, `homotopyEquiv_circle_real_circle`.

**Literature-linked results**

- *theorem, exact match* — Commutativity and associativity homeomorphisms, CW complex structure on finite wedge sums, summand subcomplexes, and pointed/relative homotopy-equivalence congruence. (6 declarations; Hatcher 2002; Lundell & Weingram 1969; Wall 1965)
- *theorem, exact match* — Closed summand embeddings, basepoint HEP, homotopy invariance along well-pointed / path-connected summands, finite CW type preservation, and contraction of contractible wedge summands. (6 declarations; Hatcher 2002; Lundell & Weingram 1969; Wall 1965)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*


