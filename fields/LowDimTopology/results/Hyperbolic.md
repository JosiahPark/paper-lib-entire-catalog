# Hyperbolic

Area `PaperLib.LowDimTopology.Hyperbolic` of DeepMind's PaperLib: 4 modules, 187 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CurveGraph` | 25 | Pants Decompositions and Hempel's Curve-Graph Distance Bound |
| `HexagonAltitude` | 37 | Right-Angled Hexagon Altitudes, Return Orthogeodesics, and Collar Bounds |
| `HyperbolicHexagon` | 96 | Hyperboloid Metric, Ultraparallel Geodesics, and Right-Angled Hyperbolic Hexagons |
| `HyperbolicQuotient` | 29 | Closed Hyperbolic Manifold Quotients, Covering Structure, and Concrete Heegaard Genus |

### Pants Decompositions and Hempel's Curve-Graph Distance Bound

`PaperLib.LowDimTopology.Hyperbolic.CurveGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Hyperbolic/CurveGraph.lean) · 25 public theorems · 4 definitions · 451 lines

This module develops two combinatorial pillars of surface topology on `SimpleGraph`:

1. The sharp Euler-characteristic upper bounds (`r ≤ 2g - 2` pieces and `m ≤ 3g - 3` curves) and pair-of-pants characterization (`m = 3g - 3` if and only if every piece has genus `0` and `3` boundary components) for cutting a closed surface along pairwise disjoint essential curves.
2. The curve disjointness graph `SimpleGraph.disjointnessGraph`, pullback invariance along equivalences (`SimpleGraph.disjointnessGraphComapIso` and `Equiv.isHempelIntersection_iff`), Hempel's curve-surgery intersection axioms (`SimpleGraph.IsHempelIntersection`), connectivity of the disjointness graph, and the sharp logarithmic distance bound `dist α β ≤ 2 log₂ i(α, β) + 2`.

**Main declarations**

- `SimpleGraph.one_le_genus_of_euler_sum_neg`, `SimpleGraph.pants_decomposition_card_and_curves_le`, `SimpleGraph.pants_decomposition_curves_eq_iff`, `SimpleGraph.pants_decomposition_pieces_and_dim_of_max`, `SimpleGraph.exists_pants_decomposition_genus_two`: sharp pants-decomposition Euler bounds and pair-of-pants characterization (`3g - 3` curves, `2g - 2` pants, simplex dimension `3g - 4`).
- `SimpleGraph.disjointnessGraph`, `SimpleGraph.disjointnessGraph_comap`, `SimpleGraph.disjointnessGraphComapIso`: disjointness graph of a symmetric intersection function and its pullback isomorphism under equivalences.
- `SimpleGraph.IsHempelIntersection`, `SimpleGraph.isHempelIntersection_iff`, `Equiv.isHempelIntersection_iff`: Hempel's once-intersecting and surgery-halving axioms and invariance under equivalences.
- `SimpleGraph.reachable_disjointnessGraph`, `SimpleGraph.connected_disjointnessGraph`, `SimpleGraph.dist_disjointnessGraph_le_two_mul_log_add_two`, `SimpleGraph.dist_disjointnessGraph_le_two_mul_logb_add_two`: walk connectivity and Hempel's discrete and real logarithmic distance bounds.
- `SimpleGraph.logGapInter`, `SimpleGraph.isHempelIntersection_logGapInter`, `SimpleGraph.exists_logGapInter_values`, `SimpleGraph.not_isHempelIntersection_const_one_int`: explicit `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Sharp Euler-characteristic cardinality bounds r ≤ 2g - 2 pieces and m ≤ 3g - 3 curves on a closed genus-g surface, pair-of-pants characterization at equality, and curve complex top simplex dimension 3g - 4. (6 declarations; Harvey 1981)
- *theorem, close match* — Hempel's curve-surgery intersection bound proving connectivity of the curve graph and dist(α, β) ≤ 2 log₂ i(α, β) + 2. (5 declarations; Hempel 2001)

**Sources**: [Harvey 1981](https://doi.org/10.1515/9781400881550-019), *Boundary Structure of The Modular Group*; [Hempel 2001](https://doi.org/10.1016/s0040-9383(00)00033-1), *3-Manifolds as viewed from the curve complex*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Right-Angled Hexagon Altitudes, Return Orthogeodesics, and Collar Bounds

`PaperLib.LowDimTopology.Hyperbolic.HexagonAltitude` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Hyperbolic/HexagonAltitude.lean) · 37 public theorems · 2 definitions · 546 lines

Flags: 2 formalization caveats

This module extends `PaperLib.Topology.LowDimensional.HyperbolicHexagon` with the altitude `TauCeti.Hyperboloid.hexagonAltitude` between opposite sides of a right-angled hyperbolic hexagon and the associated pair-of-pants return orthogeodesic arc length `TauCeti.Hyperboloid.pantsReturnArcLength`, proving exact Lorentzian realization in `ℝ × ℝ²`, evenness and swap symmetries, uniform Keen–Bers collar lower bounds, and asymptotic decay.

**Main declarations**

- `TauCeti.Hyperboloid.hexagonAltitude`, `TauCeti.Hyperboloid.hexagonAltitude_def`, `TauCeti.Hyperboloid.hexagonAltitude_zero_left`, `TauCeti.Hyperboloid.hexagonAltitude_neg_left`, `TauCeti.Hyperboloid.hexagonAltitude_neg_mid`, `TauCeti.Hyperboloid.hexagonAltitude_neg_right`, `TauCeti.Hyperboloid.hexagonAltitude_swap_last`: altitude of a right-angled hyperbolic hexagon opposite side `a₁` and its boundary, parity, and swap symmetries.
- `TauCeti.Hyperboloid.pantsReturnArcLength`, `TauCeti.Hyperboloid.pantsReturnArcLength_def`, `TauCeti.Hyperboloid.pantsReturnArcLength_zero_left`, `TauCeti.Hyperboloid.pantsReturnArcLength_neg_left`, `TauCeti.Hyperboloid.pantsReturnArcLength_neg_mid`, `TauCeti.Hyperboloid.pantsReturnArcLength_neg_right`, `TauCeti.Hyperboloid.pantsReturnArcLength_swap_last`: pair-of-pants simple return orthogeodesic arc length leaving and returning perpendicularly to the first cuff.
- `TauCeti.Hyperboloid.neg_det_hexagonGram_eq`, `TauCeti.Hyperboloid.one_lt_sqrt_neg_det_hexagonGram_div_abs_sinh`, `TauCeti.Hyperboloid.hexagonAltitude_nonneg`, `TauCeti.Hyperboloid.hexagonAltitude_pos`, `TauCeti.Hyperboloid.hexagonAltitude_pos_iff`, `TauCeti.Hyperboloid.cosh_hexagonAltitude`, `TauCeti.Hyperboloid.sinh_sq_hexagonAltitude`, `TauCeti.Hyperboloid.pantsReturnArcLength_nonneg`, `TauCeti.Hyperboloid.pantsReturnArcLength_pos`, `TauCeti.Hyperboloid.pantsReturnArcLength_pos_iff`: Gram determinant expansion, positivity, and hyperbolic trigonometry of `hexagonAltitude` and `pantsReturnArcLength`.
- `TauCeti.Hyperboloid.abs_lorentzForm_hexagonCuffNormal_zero_seamNormal_zero`, `TauCeti.Hyperboloid.hexagonAltitude_eq_arcosh_abs_lorentzForm`, `TauCeti.Hyperboloid.isSpacelikeUnit_hexagonSeamNormal_zero`, `TauCeti.Hyperboloid.hexagonAltitude_le_hyperboloidDist`, `TauCeti.Hyperboloid.exists_mem_geodesic_hyperboloidDist_eq_hexagonAltitude`: Lorentzian cross-product realization of `hexagonAltitude` as the exact minimum distance between the opposite geodesics `hexagonCuffNormal ... 0` and `hexagonSeamNormal ... 0`.
- `TauCeti.Hyperboloid.four_add_sinh_sq_le_neg_det_hexagonGram`, `TauCeti.Hyperboloid.arcosh_le_hexagonAltitude_of_abs_le`, `TauCeti.Hyperboloid.forall_arcosh_le_hexagonAltitude_of_abs_le`, `TauCeti.Hyperboloid.collar_lower_bound_pantsReturnArcLength`, `TauCeti.Hyperboloid.forall_collar_lower_bound_pantsReturnArcLength`: uniform Keen–Bers collar lower bounds depending only on a cuff upper bound `A` or `ε₀`.
- `TauCeti.Hyperboloid.tendsto_hexagonAltitude_zero`, `TauCeti.Hyperboloid.tendsto_pantsReturnArcLength_zero`: asymptotic decay as the base cuff parameter tends to `+∞`.
- `TauCeti.Hyperboloid.hexagonAltitude_one_one_one_pos`, `TauCeti.Hyperboloid.pantsReturnArcLength_two_two_two_pos`, `TauCeti.Hyperboloid.collar_strict_witness_two_two_two`: concrete positive and strict collar witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Exact altitude formula sinh(h₀) sinh(a₀) = √(-det G) between opposite sides of a right-angled hyperbolic hexagon, Lorentzian realization as ultraparallel geodesic distance, and Keen–Bers collar lower bound on pair-of-pants return orthogeodesics. (9 declarations; Buser 2010)
- *theorem, related* — Collar width lower bound 2 arcosh(coth(ℓ/2)) for orthogeodesic return arcs on hyperbolic pairs of pants and asymptotic decay as cuff length grows. (3 declarations; Keen 1974)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Keen 1974](https://doi.org/10.1515/9781400881642-021), *Collars on Riemann surfaces*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Hyperboloid Metric, Ultraparallel Geodesics, and Right-Angled Hyperbolic Hexagons

`PaperLib.LowDimTopology.Hyperbolic.HyperbolicHexagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Hyperbolic/HyperbolicHexagon.lean) · 96 public theorems · 10 definitions · 945 lines

This module extends `TauCeti.Geometry.Hyperbolic.Hyperboloid.Basic` and `TauCeti.Geometry.Hyperbolic.Hyperboloid.Tangent` with the global metric geometry of the upper unit hyperboloid over any real inner product space `E`, coordinate-free ultraparallel geodesic distance bounds, and right-angled hyperbolic hexagon trigonometry via the Lorentzian cross product in `ℝ × EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `TauCeti.Hyperboloid.lorentzForm_le_neg_one`, `TauCeti.Hyperboloid.lorentzForm_eq_neg_one_iff`, `TauCeti.Hyperboloid.hyperboloidDist`, `TauCeti.Hyperboloid.hyperboloidDist_triangle`, `TauCeti.Hyperboloid.hyperboloidDist_hyperboloidMap`: reversed Lorentzian Cauchy–Schwarz, hyperboloid metric, triangle inequality, and `TauCeti.hyperboloidMap` isometry invariance.
- `TauCeti.Hyperboloid.IsSpacelikeUnit`, `TauCeti.Hyperboloid.isSpacelikeUnit_map_iff`, `TauCeti.Hyperboloid.hyperboloidGeodesic`, `TauCeti.Hyperboloid.hyperboloidHalfSpace`, `TauCeti.Hyperboloid.abs_lorentzForm_le_cosh_hyperboloidDist_of_mem_geodesic`: unit spacelike normals, Lorentz-isometry transfer, totally geodesic hypersurfaces, closed half-spaces, and the universal ultraparallel lower bound.
- `TauCeti.Hyperboloid.lorentzCross`, `TauCeti.Hyperboloid.lorentzForm_lorentzCross_lorentzCross`, `TauCeti.Hyperboloid.exists_mem_geodesic_eq_abs_lorentzForm`, `TauCeti.Hyperboloid.exists_mem_geodesic_hyperboloidDist_eq_arcosh`: Lorentzian cross product in `ℝ × EuclideanSpace ℝ (Fin 2)`, Lagrange's Lorentzian identity, and exact common-perpendicular realization for ultraparallel geodesics.
- `TauCeti.Hyperboloid.hexagonGram`, `TauCeti.Hyperboloid.det_hexagonGram_neg`, `TauCeti.Hyperboloid.hexagonCuffNormal`, `TauCeti.Hyperboloid.hexagonSeamNormal`, `TauCeti.Hyperboloid.hexagonSeamLength`, `TauCeti.Hyperboloid.pantsSeamLength`, `TauCeti.Hyperboloid.neg_lorentzForm_hexagonSeamNormal_zero_one`: right-angled hexagon Gram matrix and principal minors, explicit cuff and seam normals, cyclic hexagon cosine laws, and pair-of-pants orthogeodesic seam lengths.

**Literature-linked results**

- *theorem, close match* — Reversed Lorentzian Cauchy–Schwarz inequality, hyperboloid metric arcosh(-B(x, y)), Lorentzian cross product in ℝ^{1,2}, and realization of ultraparallel geodesic distance as arcosh|B(u, v)|. (12 declarations; Ratcliffe 2006)
- *theorem, close match* — Lorentzian Gram matrix realization of right-angled hyperbolic hexagons for arbitrary positive cuff half-lengths and exact hyperbolic law of cosines cosh(s_{ij}) = (cosh a_i cosh a_j + cosh a_k)/(sinh a_i sinh a_j). (8 declarations; Buser 2010)

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*


### Closed Hyperbolic Manifold Quotients, Covering Structure, and Concrete Heegaard Genus

`PaperLib.LowDimTopology.Hyperbolic.HyperbolicQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Hyperbolic/HyperbolicQuotient.lean) · 29 public theorems · 9 definitions · 689 lines

Flags: 1 formalization caveat

This module develops the topological and manifold quotient theory of closed hyperbolic $(m + 1)$-manifolds `TauCeti.ClosedHypManifold m` and concrete Heegaard genus on closed hyperbolic $3$-manifolds (`m = 2`):

1. **Hyperbolic Quotient Covering and Manifold Structure (`ClosedHypManifold.Quotient`)**: global homeomorphic chart `hypSpaceHomeomorph : HypVec m ≃ₜ HypSpace m`, contractibility, simple connectivity, local path-connectivity, properness, and `ChartedSpace (HypVec m) (HypSpace m)`; free properly discontinuous action of `M.subgroup` on `HypSpace m`; quotient covering `ClosedHypManifold.isQuotientCoveringMap_quotientMk`, compactness, path-connectivity, Hausdorffness, `ChartedSpace (HypVec m) M.Quotient`, fundamental-group isomorphism `FundamentalGroup M.Quotient (M.quotientMk x₀) ≃* M.subgroup`, isometry-induced quotient homeomorphisms, finite-index subgroup covers `ClosedHypManifold.ofFiniteIndexSubgroup`, and strict positivity of `M.injRadius` and `M.maxEmbeddedBallRadius` (`0 < M.injRadius ≤ M.maxEmbeddedBallRadius`).
2. **Concrete Heegaard Genus on `ClosedHypManifold 2`**: `finrank_hypVec_two`, unconditional fundamental-group rank lower bound `M.rank ≤ s.genus` for every `HeegaardSplitting M.Quotient`, `ClosedHypManifold.heegaardGenus` with unconditional bounds `M.rank ≤ M.heegaardGenus ≤ s.genus`, isometry invariance, and `IsometryClass.heegaardGenus`.

**Main declarations**

- `TauCeti.hypSpaceHomeomorph`, `TauCeti.finrank_hypVec`, `TauCeti.finrank_hypVec_two`
- `TauCeti.ClosedHypManifold.ofFiniteIndexSubgroup`, `TauCeti.ClosedHypManifold.Quotient`, `TauCeti.ClosedHypManifold.quotientMk`, `TauCeti.ClosedHypManifold.isQuotientCoveringMap_quotientMk`, `TauCeti.ClosedHypManifold.fundamentalGroupMulEquiv`, `TauCeti.ClosedHypManifold.rank_fundamentalGroup_quotient`, `TauCeti.ClosedHypManifold.IsIsometricTo.quotientHomeomorph`
- `TauCeti.ClosedHypManifold.injRadius_pos`, `TauCeti.ClosedHypManifold.injRadius_le_maxEmbeddedBallRadius`, `TauCeti.ClosedHypManifold.maxEmbeddedBallRadius_pos`
- `TauCeti.ClosedHypManifold.rank_le_heegaardSplitting_genus`, `TauCeti.ClosedHypManifold.heegaardGenus`, `TauCeti.ClosedHypManifold.rank_le_heegaardGenus`, `TauCeti.ClosedHypManifold.heegaardGenus_le_of_splitting`, `TauCeti.IsometryClass.heegaardGenus`

**Literature-linked results**

- *theorem, close match* — Global chart homeomorphism ℝ^{m+1} ≃ₜ H^{m+1}, quotient topological manifold Γ \ H^{m+1} for torsion-free cocompact discrete Lorentzian lattices, fundamental-group isomorphism π₁(Γ \ H^{m+1}) ≃* Γ, finite-sheeted covers, and positive injectivity radius. (12 declarations; Ratcliffe 2006)
- *theorem, close match* — Concrete Heegaard genus on closed hyperbolic 3-manifolds, fundamental-group rank lower bound rk(M) ≤ g_H(M), and hyperbolic exclusion g_H(M) ≥ 2. (6 declarations; Hempel 2004)

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


