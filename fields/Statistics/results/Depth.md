# Depth

Area `PaperLib.Statistics.Depth` of DeepMind's PaperLib: 14 modules, 408 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ExtremeSpatialQuantile` | 6 | Extreme Asymptotic Expansions of Geometric Quantiles |
| `HalfspaceDepth` | 50 | Tukey Halfspace Depth, Central Regions, and Rado's Measure-Theoretic Centerpoint Theorem |
| `HalfspaceDepth/Defs` | 46 | Halfspace Depth, Closed Halfspaces, and Central Regions |
| `HalfspaceDepth/FlagHalfspace` | 23 | Flag Halfspaces and the Pokorný–Laketa–Nagy Minimization Theorem |
| `HalfspaceDepth/SupportConfinement` | 10 | Support Confinement, Equal-Depth Null Sets, and Atomic Extreme Points |
| `HalfspaceDepth/TouchingHalfspace` | 2 | Touching Halfspaces of Central Regions via Inverse Ray Limits |
| `SpatialQuantile` | 41 | Spatial Signs, Geometric Quantiles, and First-Order Optimality Characterization |
| `SpatialQuantileExpansion` | 2 | Third-Moment Second-Order Radial Asymptotic Expansion of Extreme Geometric Quantiles |
| `StatisticalDepth/Basic` | 60 | Statistical Depth Functions: Halfspace Depth, Simplicial Depth, and Kernel Depth |
| `StatisticalDepth/KernelMeanEmbedding` | 27 | Kernel Mean Embeddings and Maximum Mean Discrepancy |
| `StatisticalDepth/Univariate` | 32 | Univariate Depth Random Variable Laws, Moments, and Stochastic Dominance |
| `TukeyHalfspaceCenterpoint/TukeyCenterpointBreakdown` | 25 | Rado's Centerpoint Theorem, Canonical Tukey Median, and Donoho–Gasko Breakdown Point |
| `TukeyHalfspaceCenterpoint/ZuoSerflingDepth` | 42 | Zuo–Serfling Statistical Depth Axioms and Classical Depth Functions |
| `TukeySimplicialOja/TukeyHalfspaceDepth` | 42 | Halfspace Symmetry, Compact Central Regions, Tukey Medians, and Donoho–Gasko Breakdown |

### Extreme Asymptotic Expansions of Geometric Quantiles

`PaperLib.Statistics.Depth.ExtremeSpatialQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/ExtremeSpatialQuantile.lean) · 6 public theorems · 1 definitions · 1,468 lines

This module establishes the moment-free and second-moment extreme asymptotic expansions of Chaudhuri's multivariate geometric (spatial) quantiles `μ.geometricQuantile (α • u)` as the quantile level `α → 1⁻` along a unit direction `u` (Girard and Stupfler, 2017, *REVSTAT* 15(1), 107–139, Theorem 2.2 and Lemmas 6.2–6.4):

1. **Moment-free radial divergence and directional convergence**: for every probability measure `μ` not supported on any affine line on a finite-dimensional nontrivial real inner-product space, both the spherical infimum `⨅ v : Metric.sphere 0 1, ‖μ.geometricQuantile (α • v)‖` and `‖μ.geometricQuantile (α • u)‖` diverge to `+∞` as `α → 1⁻`, while the normalized quantile direction `spatialSign (μ.geometricQuantile (α • u))` converges to `u`.
2. **Second-moment radial and directional asymptotic expansions**: on `EuclideanSpace ℝ ι` under singleton atomlessness, non-collinear support, and a finite second moment (`MemLp id 2 μ`), `‖q_α‖ ^ 2 * (1 - α) → (1 / 2) * (tr(Σ) - ⟪Σ u, u⟫)` (Girard and Stupfler, 2017, Theorem 2.2) and `‖q_α‖ • (q_α - ‖q_α‖ • u - P⊥ m) → -(1 / 2) * ‖P⊥ m‖ ^ 2 • u + P⊥ (Σ u)`, where `Σ = TauCeti.covMatrix μ`, `m = ∫ x, x ∂μ`, and `P⊥ z = z - ⟪z, u⟫ • u` (simplifying to `‖q_α‖ • (q_α - ‖q_α‖ • u) → P⊥ (Σ u)` when `m = 0`).

**Main declarations**

- `MeasureTheory.Measure.tendsto_iInf_norm_geometricQuantile_nhdsLT_one`: uniform spherical radial divergence of geometric quantiles as `α → 1⁻` without moment assumptions.
- `MeasureTheory.Measure.tendsto_norm_geometricQuantile_nhdsLT_one`: radial divergence along a fixed unit direction `u` as `α → 1⁻`.
- `MeasureTheory.Measure.tendsto_spatialSign_geometricQuantile_nhdsLT_one`: directional convergence `spatialSign (μ.geometricQuantile (α • u)) → u` as `α → 1⁻`.
- `MeasureTheory.Measure.tendsto_norm_sq_mul_one_sub_geometricQuantile`: second-moment radial asymptotic rate `‖q_α‖ ^ 2 * (1 - α) → (1 / 2) * (tr(Σ) - ⟪Σ u, u⟫)`.
- `MeasureTheory.Measure.tendsto_norm_mul_geometricQuantile_sub_dir_and_mean`: second-order directional expansion `‖q_α‖ • (q_α - ‖q_α‖ • u - P⊥ m)`.
- `MeasureTheory.Measure.tendsto_norm_mul_geometricQuantile_sub_dir_of_integral_eq_zero`: centered specialization of the second-order directional expansion.

**Literature-linked results**

- *theorem, exact match* — Moment-free divergence, unit-direction spatial-sign alignment, and second-moment first-order asymptotic expansions for extreme multivariate geometric quantiles as alpha -> 1-. (5 declarations; Girard & Stupfler 2022)

**Sources**: [Girard & Stupfler 2022](https://doi.org/10.57805/revstat.v15i1.206), *Intriguing Properties of Extreme Geometric Quantiles*; [Girard & Stupfler 2015](https://doi.org/10.1007/s10687-015-0226-0), *Extreme geometric quantiles in a multivariate regular variation framework*; [Chaudhuri 1996](https://doi.org/10.1080/01621459.1996.10476954), *On a Geometric Notion of Quantiles for Multivariate Data*


### Tukey Halfspace Depth, Central Regions, and Rado's Measure-Theoretic Centerpoint Theorem

`PaperLib.Statistics.Depth.HalfspaceDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/HalfspaceDepth.lean) · 50 public theorems · 4 definitions · 1,211 lines

This module develops Tukey's halfspace (location) depth and its associated central regions for Borel measures on finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι`:

1. **Closed halfspaces and hyperplane-atomless laws**: `MeasureTheory.Measure.IsClosedHalfspace` (closedness, Borel measurability, convexity) and `MeasureTheory.Measure.IsHyperplaneAtomless` (singleton atomlessness, atomlessness of nondegenerate linear projections, invariance under translations and continuous linear equivalences, sufficient condition from absolute continuity with respect to Lebesgue `volume`, and instantiations on standard Gaussian, nondegenerate multivariate Gaussian, and nondegenerate multivariate Student-$t$ distributions).
2. **Tukey halfspace depth and central regions**: `MeasureTheory.Measure.halfspaceDepth` and `MeasureTheory.Measure.halfspaceCentralRegion`, unit-sphere representation `halfspaceDepth_eq_sInf_sphere`, directional upper bounds, range bounds `[0, 1]` and `[0, 1/2]` under hyperplane atomlessness, affine invariance under invertible continuous linear maps and translations, the Tukey–Liu intersection identity `halfspaceCentralRegion_eq_sInter_gt`, convexity and closedness of central regions, quasi-concavity, ray monotonicity from global depth maximizers, upper semicontinuity, and vanishing at infinity (`Bornology.cobounded` and rays).
3. **Continuity, minimizing directions, boundary, and central symmetry**: under hyperplane atomlessness on probability measures, attainment of a minimizing unit normal on the sphere, continuity of `halfspaceDepth`, strict positivity and exact level-set boundary identification `frontier (μ.halfspaceCentralRegion α) = {x | μ.halfspaceDepth x = α}` under full support, and exact median depth `1 / 2` under reflection symmetry `μ.map (fun y ↦ 2 • m - y) = μ`.
4. **Global median existence and Rado's centerpoint theorem**: attainment of a global depth maximizer for every probability measure on a nonempty Euclidean space and Rado's sharp universal lower bound `1 / (Fintype.card ι + 1)` via Helly's theorem for compact convex sets.
5. **Planar Gaussian benchmarks**: exact depth `1 / 2` at the origin and strict sub-median decay on `EuclideanSpace ℝ (Fin 2)` under `ProbabilityTheory.stdGaussian`.

**Main declarations**

- `MeasureTheory.Measure.IsClosedHalfspace`, `MeasureTheory.Measure.isClosedHalfspace_def`, `MeasureTheory.Measure.isClosedHalfspace_iff`, `MeasureTheory.Measure.IsClosedHalfspace.isClosed`, `MeasureTheory.Measure.IsClosedHalfspace.measurableSet`, `MeasureTheory.Measure.IsClosedHalfspace.convex`.
- `MeasureTheory.Measure.IsHyperplaneAtomless`, `MeasureTheory.Measure.isHyperplaneAtomless_def`, `MeasureTheory.Measure.isHyperplaneAtomless_iff`, `MeasureTheory.Measure.IsHyperplaneAtomless.noAtoms`, `MeasureTheory.Measure.IsHyperplaneAtomless.noAtoms_map_inner`, `MeasureTheory.Measure.IsHyperplaneAtomless.map_add_right`, `MeasureTheory.Measure.IsHyperplaneAtomless.map_continuousLinearEquiv`, `MeasureTheory.Measure.isHyperplaneAtomless_of_absolutelyContinuous_volume`, `MeasureTheory.Measure.isHyperplaneAtomless_stdGaussian`, `MeasureTheory.Measure.isHyperplaneAtomless_multivariateGaussian_of_posDef`, `MeasureTheory.Measure.isHyperplaneAtomless_multivariateTMeasure_of_posDef`.
- `MeasureTheory.Measure.halfspaceDepth`, `MeasureTheory.Measure.halfspaceDepth_def`, `MeasureTheory.Measure.halfspaceCentralRegion`, `MeasureTheory.Measure.halfspaceCentralRegion_def`, `MeasureTheory.Measure.mem_halfspaceCentralRegion_iff`, `MeasureTheory.Measure.halfspaceCentralRegion_antitone`, `MeasureTheory.Measure.halfspaceDepth_eq_sInf_sphere`, `MeasureTheory.Measure.halfspaceDepth_le_measureReal_halfspace`, `MeasureTheory.Measure.halfspaceDepth_le_measureReal_halfspace_of_norm_eq_one`, `MeasureTheory.Measure.le_measureReal_halfspace_of_mem_halfspaceCentralRegion`, `MeasureTheory.Measure.halfspaceDepth_nonneg`, `MeasureTheory.Measure.halfspaceDepth_le_one`, `MeasureTheory.Measure.IsHyperplaneAtomless.halfspaceDepth_le_half`, `MeasureTheory.Measure.halfspaceDepth_map_affine`, `MeasureTheory.Measure.halfspaceDepth_map_add_right`, `MeasureTheory.Measure.halfspaceCentralRegion_map_affine`, `MeasureTheory.Measure.halfspaceCentralRegion_map_add_right`, `MeasureTheory.Measure.halfspaceCentralRegion_eq_sInter_gt`, `MeasureTheory.Measure.convex_halfspaceCentralRegion`, `MeasureTheory.Measure.isClosed_halfspaceCentralRegion`, `MeasureTheory.Measure.min_halfspaceDepth_le`, `MeasureTheory.Measure.halfspaceDepth_antitone_ray`, `MeasureTheory.Measure.upperSemicontinuous_halfspaceDepth`, `MeasureTheory.Measure.tendsto_halfspaceDepth_cobounded`, `MeasureTheory.Measure.tendsto_halfspaceDepth_smul_atTop`.
- `MeasureTheory.Measure.IsHyperplaneAtomless.exists_sphere_halfspaceDepth_eq`, `MeasureTheory.Measure.IsHyperplaneAtomless.continuous_halfspaceDepth`, `MeasureTheory.Measure.IsHyperplaneAtomless.halfspaceDepth_pos`, `MeasureTheory.Measure.IsHyperplaneAtomless.frontier_halfspaceCentralRegion_eq`, `MeasureTheory.Measure.IsHyperplaneAtomless.halfspaceDepth_eq_half_of_map_reflect`.
- `MeasureTheory.Measure.exists_isMaxOn_halfspaceDepth`, `MeasureTheory.Measure.IsMaxOn.halfspaceDepth_ge_inv_card_add_one`, `MeasureTheory.Measure.exists_halfspaceDepth_ge_inv_card_add_one`.
- `MeasureTheory.Measure.halfspaceDepth_stdGaussian_zero`, `MeasureTheory.Measure.halfspaceDepth_stdGaussian_fin_two_zero`, `MeasureTheory.Measure.exists_halfspaceDepth_stdGaussian_lt_half`, `MeasureTheory.Measure.exists_halfspaceDepth_stdGaussian_fin_two_pos_and_lt_half`.

**Literature-linked results**

- *theorem, exact match* — Affine invariance, convexity and closedness of central regions, ray monotonicity, upper semicontinuity, vanishing at infinity, and continuity for hyperplane-atomless laws. (10 declarations; Donoho & Gasko 1992)
- *theorem, exact match* — Rado measure-theoretic centerpoint theorem: every probability measure on R^d admits a point of halfspace depth at least 1/(d+1). (2 declarations; Rado 1946)

**Sources**: [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*; [Rado 1946](https://doi.org/10.1112/jlms/s1-21.4.291), *A theorem on general measure*; [Zuo & Serfling 2000](https://doi.org/10.1214/aos/1016218226), *General notions of statistical depth function*


### Halfspace Depth, Closed Halfspaces, and Central Regions

`PaperLib.Statistics.Depth.HalfspaceDepth.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/HalfspaceDepth/Defs.lean) · 46 public theorems · 7 definitions · 858 lines

Flags: 1 formalization caveat

This module develops the foundational definitions and basic geometric, measure-theoretic, and convexity API for Tukey's halfspace depth in real inner product spaces:

1. **Closed halfspaces (`PaperLib.ProbabilityTheory.IsClosedHalfspace`)**: halfspaces `{y : E | ⟪y, u⟫_ℝ ≤ c}` with nonzero outer normal `u ≠ 0`, closedness, Borel measurability, convexity, exact interior `{y : E | ⟪y, u⟫_ℝ < c}`, exact frontier `{y : E | ⟪y, u⟫_ℝ = c}`, and nonemptiness of the frontier.
2. **Boundary-containing closed halfspaces (`PaperLib.ProbabilityTheory.closedHalfspacesThrough`)**: the family `{y : E | ⟪y - x, u⟫_ℝ ≤ 0}` (`u ≠ 0`) of closed halfspaces containing `x` in their frontier, characterization via `IsClosedHalfspace H ∧ x ∈ frontier H`, nonemptiness in nontrivial spaces, point containment, and Borel measurability.
3. **Touching halfspaces (`PaperLib.ProbabilityTheory.IsTouchingHalfspace`)**: closed halfspaces `H` meeting a set `A` while keeping `interior H` disjoint from `A`, and nonemptiness of `frontier H ∩ A`.
4. **Halfspace depth (`PaperLib.ProbabilityTheory.halfspaceDepth`)**: Tukey's depth `sInf (Measure.real μ '' closedHalfspacesThrough x)`, nonnegativity, upper bound by `μ.real Set.univ`, lower bound by `μ.real {x}`, infimum characterization, measure monotonicity, point-mass perturbation bound, translation invariance, and orthogonal invariance under linear isometric equivalences.
5. **Minimizing halfspaces and central regions (`PaperLib.ProbabilityTheory.IsMinimizingHalfspace`, `PaperLib.ProbabilityTheory.centralRegion`, `PaperLib.ProbabilityTheory.strictCentralRegion`)**: upper level sets `{x : E | α ≤ halfspaceDepth μ x}` and strict upper level sets `{x : E | α < halfspaceDepth μ x}`, antitonicity in `α`, convexity, and closedness of `centralRegion μ α` for finite Borel measures via continuity from above.
6. **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses**: exact depth values, central region at level `1 / 2`, minimizing halfspace witness, and touching halfspace witness for `Measure.dirac 0`.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsClosedHalfspace`, `PaperLib.ProbabilityTheory.isClosedHalfspace_def`, `PaperLib.ProbabilityTheory.isClosedHalfspace_iff`, `PaperLib.ProbabilityTheory.IsClosedHalfspace.isClosed`, `PaperLib.ProbabilityTheory.IsClosedHalfspace.measurableSet`, `PaperLib.ProbabilityTheory.IsClosedHalfspace.convex`, `PaperLib.ProbabilityTheory.IsClosedHalfspace.interior_eq`, `PaperLib.ProbabilityTheory.IsClosedHalfspace.frontier_eq`, `PaperLib.ProbabilityTheory.IsClosedHalfspace.nonempty_frontier`, `PaperLib.ProbabilityTheory.IsClosedHalfspace.frontier_nonempty`.
- `PaperLib.ProbabilityTheory.closedHalfspacesThrough`, `PaperLib.ProbabilityTheory.closedHalfspacesThrough_def`, `PaperLib.ProbabilityTheory.mem_closedHalfspacesThrough_iff`, `PaperLib.ProbabilityTheory.mem_closedHalfspacesThrough_iff_isClosedHalfspace_frontier`, `PaperLib.ProbabilityTheory.closedHalfspacesThrough_nonempty`, `PaperLib.ProbabilityTheory.mem_self_of_mem_closedHalfspacesThrough`, `PaperLib.ProbabilityTheory.measurableSet_of_mem_closedHalfspacesThrough`.
- `PaperLib.ProbabilityTheory.IsTouchingHalfspace`, `PaperLib.ProbabilityTheory.isTouchingHalfspace_def`, `PaperLib.ProbabilityTheory.isTouchingHalfspace_iff`, `PaperLib.ProbabilityTheory.IsTouchingHalfspace.frontier_inter_nonempty`.
- `PaperLib.ProbabilityTheory.halfspaceDepth`, `PaperLib.ProbabilityTheory.halfspaceDepth_def`, `PaperLib.ProbabilityTheory.halfspaceDepth_nonneg`, `PaperLib.ProbabilityTheory.halfspaceDepth_le_measureReal_univ`, `PaperLib.ProbabilityTheory.halfspaceDepth_le_of_mem`, `PaperLib.ProbabilityTheory.le_halfspaceDepth_iff`, `PaperLib.ProbabilityTheory.exists_mem_closedHalfspacesThrough_lt`, `PaperLib.ProbabilityTheory.measureReal_singleton_le_halfspaceDepth`, `PaperLib.ProbabilityTheory.halfspaceDepth_mono`, `PaperLib.ProbabilityTheory.halfspaceDepth_add_dirac_le`, `PaperLib.ProbabilityTheory.halfspaceDepth_map_add_const`, `PaperLib.ProbabilityTheory.halfspaceDepth_map_linearIsometryEquiv`.
- `PaperLib.ProbabilityTheory.IsMinimizingHalfspace`, `PaperLib.ProbabilityTheory.isMinimizingHalfspace_def`, `PaperLib.ProbabilityTheory.isMinimizingHalfspace_iff`, `PaperLib.ProbabilityTheory.centralRegion`, `PaperLib.ProbabilityTheory.centralRegion_def`, `PaperLib.ProbabilityTheory.mem_centralRegion_iff`, `PaperLib.ProbabilityTheory.strictCentralRegion`, `PaperLib.ProbabilityTheory.strictCentralRegion_def`, `PaperLib.ProbabilityTheory.mem_strictCentralRegion_iff`, `PaperLib.ProbabilityTheory.strictCentralRegion_subset_centralRegion`, `PaperLib.ProbabilityTheory.centralRegion_antitone`, `PaperLib.ProbabilityTheory.strictCentralRegion_antitone`, `PaperLib.ProbabilityTheory.convex_centralRegion`, `PaperLib.ProbabilityTheory.convex_strictCentralRegion`, `PaperLib.ProbabilityTheory.isClosed_centralRegion`.
- `PaperLib.ProbabilityTheory.halfspaceDepth_dirac_zero_self`, `PaperLib.ProbabilityTheory.halfspaceDepth_dirac_zero_of_ne`, `PaperLib.ProbabilityTheory.centralRegion_dirac_zero_half`, `PaperLib.ProbabilityTheory.isMinimizingHalfspace_dirac_zero`, `PaperLib.ProbabilityTheory.isTouchingHalfspace_centralRegion_dirac_zero`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Tukey 1975](https://openalex.org/W3114932062), *Mathematics and the Picturing of Data*; [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*; [Zuo & Serfling 2000](https://doi.org/10.1214/aos/1016218226), *General notions of statistical depth function*; [Laketa & Nagy 2021](https://doi.org/10.1007/s00362-021-01259-8), *Halfspace depth for general measures: the ray basis theorem and its consequences*


### Flag Halfspaces and the Pokorný–Laketa–Nagy Minimization Theorem

`PaperLib.Statistics.Depth.HalfspaceDepth.FlagHalfspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/HalfspaceDepth/FlagHalfspace.lean) · 23 public theorems · 5 definitions · 1,473 lines

This module develops the theory of flag halfspaces in finite-dimensional real inner product spaces and proves the Pokorný–Laketa–Nagy (2022) minimization theorem showing that Tukey's halfspace depth is always attained by a flag halfspace:

1. **Orthonormal-basis and geometric flag halfspaces (`PaperLib.ProbabilityTheory.flagHalfspaceOfBasis`, `PaperLib.ProbabilityTheory.IsFlagHalfspaceAt`)**: coordinate representation via an orthonormal basis and intrinsic geometric representation via complete flags of affine subspaces and relative interiors of closed halfspaces, together with their equivalence `PaperLib.ProbabilityTheory.isFlagHalfspaceAt_iff_exists_orthonormalBasis`.
2. **Basic geometric, measurability, and translation API**: self-containment, nonemptiness, Borel measurability, inclusion in a boundary-containing closed halfspace, and translation covariance.
3. **Shift, open-slab, and open-segment lemmas**: nested translation containment `PaperLib.ProbabilityTheory.vadd_flagHalfspace_subset_sdiff`, relative unit outer normals and open-slab containment `PaperLib.ProbabilityTheory.exists_openSlab_subset_sdiff_vadd_flagHalfspace`, and open-segment endpoint dichotomy `PaperLib.ProbabilityTheory.exists_unique_mem_flagHalfspace_sdiff_of_mem_openSegment`.
4. **Pokorný–Laketa–Nagy minimization theorem (`PaperLib.ProbabilityTheory.IsMinimizingFlagHalfspace`, `PaperLib.ProbabilityTheory.halfspaceDepth_le_measureReal_of_isFlagHalfspaceAt`, `PaperLib.ProbabilityTheory.exists_isMinimizingFlagHalfspace`, `PaperLib.ProbabilityTheory.halfspaceDepth_eq_sInf_flagHalfspace`)**: lower bound via polynomial normal perturbations and Dominated Convergence, existence of a minimizing flag halfspace via inductive orthogonal-projection compactness extraction, and infimum/minimum equality.
5. **Planar examples (`EuclideanSpace ℝ (Fin 2)`)**: explicit minimizing flag halfspace examples for `Measure.dirac 0`.

**Main declarations**

- `PaperLib.ProbabilityTheory.flagHalfspaceOfBasis`, `PaperLib.ProbabilityTheory.flagHalfspaceOfBasis_def`, `PaperLib.ProbabilityTheory.mem_flagHalfspaceOfBasis_iff`, `PaperLib.ProbabilityTheory.self_mem_flagHalfspaceOfBasis`.
- `PaperLib.ProbabilityTheory.IsFlagHalfspaceAt`, `PaperLib.ProbabilityTheory.isFlagHalfspaceAt_def`, `PaperLib.ProbabilityTheory.isFlagHalfspaceAt_iff`, `PaperLib.ProbabilityTheory.isFlagHalfspaceAt_flagHalfspaceOfBasis`, `PaperLib.ProbabilityTheory.isFlagHalfspaceAt_iff_exists_orthonormalBasis`.
- `PaperLib.ProbabilityTheory.mem_self_of_isFlagHalfspaceAt`, `PaperLib.ProbabilityTheory.IsFlagHalfspaceAt.nonempty`, `PaperLib.ProbabilityTheory.IsFlagHalfspaceAt.measurableSet`, `PaperLib.ProbabilityTheory.IsFlagHalfspaceAt.subset_closedHalfspace`, `PaperLib.ProbabilityTheory.IsFlagHalfspaceAt.vadd`.
- `PaperLib.ProbabilityTheory.vadd_flagHalfspace_subset_sdiff`, `PaperLib.ProbabilityTheory.exists_relOuterNormal_openSlab_of_basis`, `PaperLib.ProbabilityTheory.exists_openSlab_subset_sdiff_vadd_flagHalfspace`, `PaperLib.ProbabilityTheory.exists_unique_mem_flagHalfspace_sdiff_of_mem_openSegment`.
- `PaperLib.ProbabilityTheory.IsMinimizingFlagHalfspace`, `PaperLib.ProbabilityTheory.isMinimizingFlagHalfspace_def`, `PaperLib.ProbabilityTheory.isMinimizingFlagHalfspace_iff`, `PaperLib.ProbabilityTheory.halfspaceDepth_le_measureReal_of_isFlagHalfspaceAt`, `PaperLib.ProbabilityTheory.exists_isMinimizingFlagHalfspace`, `PaperLib.ProbabilityTheory.halfspaceDepth_eq_sInf_flagHalfspace`.
- `PaperLib.ProbabilityTheory.isMinimizingFlagHalfspace_dirac_zero`, `PaperLib.ProbabilityTheory.isMinimizingFlagHalfspace_dirac_zero_single`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Pokorný, Laketa & Nagy 2023](https://doi.org/10.1080/10485252.2023.2236721), *Another look at halfspace depth: flag halfspaces with applications*


### Support Confinement, Equal-Depth Null Sets, and Atomic Extreme Points

`PaperLib.Statistics.Depth.HalfspaceDepth.SupportConfinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/HalfspaceDepth/SupportConfinement.lean) · 10 public theorems · 0 definitions · 961 lines

This module develops the Pokorný–Laketa–Nagy equal-depth null-measure lemma and the Laketa–Nagy (2022) support confinement, atomic extreme-point, and open-segment depth-jump theorems for Tukey's halfspace depth in finite-dimensional real inner product spaces:

1. **Pokorný–Laketa–Nagy null-measure lemma on relatively open equal-depth sets**: `PaperLib.ProbabilityTheory.measure_eq_zero_of_isOpen_affineSpan_const_depth` and `PaperLib.ProbabilityTheory.measureReal_eq_zero_of_isOpen_affineSpan_const_depth`, showing that any relatively open subset `K` of its affine hull containing at least two distinct points on which `halfspaceDepth μ` is constant has `μ K = 0` (`μ.real K = 0`).
2. **Laketa–Nagy support confinement, atomic extreme-point, and open-segment depth-jump theorems**:
- `PaperLib.ProbabilityTheory.support_restrict_subset_closure_iUnion_frontier_centralRegion` and `PaperLib.ProbabilityTheory.support_restrict_subset_ambient_closure_iUnion_frontier`: confinement of `(μ.restrict A).support` on any nontrivial affine subspace `A` to the closure of the union of relative boundaries of central regions.
- `PaperLib.ProbabilityTheory.support_subset_closure_iUnion_frontier_centralRegion`: global support confinement `μ.support ⊆ closure (⋃ α ≥ 0, frontier (centralRegion μ α))`.
- `PaperLib.ProbabilityTheory.mem_extremePoints_centralRegion_of_atom`: every atom `x` of `μ` with depth `α = halfspaceDepth μ x` is an extreme point of `centralRegion μ β` for all `β ∈ Set.Ioc (α - μ.real {x}) α`.
- `PaperLib.ProbabilityTheory.halfspaceDepth_le_sub_of_mem_openSegment`: open-segment depth jump `halfspaceDepth μ y ≤ halfspaceDepth μ x - μ.real {x}` whenever `z ∈ strictCentralRegion μ (halfspaceDepth μ x)` and `x ∈ openSegment ℝ y z`.
3. **Concrete `EuclideanSpace ℝ (Fin 2)` examples**: explicit planar instances illustrating the null-measure equal-depth lemma (both on an open disk and on an open line segment) and atomic extreme points.

**Main declarations**

- `PaperLib.ProbabilityTheory.measure_eq_zero_of_isOpen_affineSpan_const_depth`, `PaperLib.ProbabilityTheory.measureReal_eq_zero_of_isOpen_affineSpan_const_depth`.
- `PaperLib.ProbabilityTheory.support_restrict_subset_closure_iUnion_frontier_centralRegion`, `PaperLib.ProbabilityTheory.support_restrict_subset_ambient_closure_iUnion_frontier`, `PaperLib.ProbabilityTheory.support_subset_closure_iUnion_frontier_centralRegion`.
- `PaperLib.ProbabilityTheory.mem_extremePoints_centralRegion_of_atom`, `PaperLib.ProbabilityTheory.halfspaceDepth_le_sub_of_mem_openSegment`.
- `PaperLib.ProbabilityTheory.measure_ball_dirac_zero_eq_zero`, `PaperLib.ProbabilityTheory.measure_segment_dirac_zero_eq_zero`, `PaperLib.ProbabilityTheory.zero_mem_extremePoints_centralRegion_dirac_zero`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Pokorný, Laketa & Nagy 2023](https://doi.org/10.1080/10485252.2023.2236721), *Another look at halfspace depth: flag halfspaces with applications*; [Laketa & Nagy 2021](https://doi.org/10.1007/s00362-021-01259-8), *Halfspace depth for general measures: the ray basis theorem and its consequences*


### Touching Halfspaces of Central Regions via Inverse Ray Limits

`PaperLib.Statistics.Depth.HalfspaceDepth.TouchingHalfspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/HalfspaceDepth/TouchingHalfspace.lean) · 2 public theorems · 0 definitions · 380 lines

This module develops the Laketa–Nagy (2022) touching-halfspace / inverse ray basis lemma for halfspace depth central regions in finite-dimensional real inner product spaces:

1. **Touching-halfspace / inverse ray basis lemma**:
- `PaperLib.ProbabilityTheory.exists_isTouchingHalfspace_of_disjoint_openSegment`: given `0 < α`, `x ∉ centralRegion μ α`, and a nonempty convex extreme subset `F` of `centralRegion μ α` such that every open segment `openSegment ℝ x y` (`y ∈ F`) is disjoint from `centralRegion μ α`, there exists a touching halfspace `H` of `centralRegion μ α` satisfying `μ.real (interior H) ≤ α`, `x ∈ H`, and `F ⊆ frontier H`.
- `PaperLib.ProbabilityTheory.exists_isTouchingHalfspace_of_disjoint_openSegment_of_nonempty` weakens `F.Nonempty` to `(centralRegion μ α).Nonempty` by selecting a first entry point along a segment into the closed set `centralRegion μ α` when `F = ∅`.
2. **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses**: explicit planar witnesses for `Measure.dirac 0` at level `1 / 2` both for `F = {0}` and for `F = ∅`.

**Main declarations**

- `PaperLib.ProbabilityTheory.exists_isTouchingHalfspace_of_disjoint_openSegment`
- `PaperLib.ProbabilityTheory.exists_isTouchingHalfspace_of_disjoint_openSegment_of_nonempty`

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Laketa & Nagy 2021](https://doi.org/10.1007/s00362-021-01259-8), *Halfspace depth for general measures: the ray basis theorem and its consequences*


### Spatial Signs, Geometric Quantiles, and First-Order Optimality Characterization

`PaperLib.Statistics.Depth.SpatialQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/SpatialQuantile.lean) · 41 public theorems · 5 definitions · 1,155 lines

This module develops Chaudhuri's (1996) multivariate spatial (geometric) quantiles, spatial-sign expectation, and the Chaudhuri (1996) / Girard–Stupfler (2017) / Konen–Paindaveine (2022) first-order spatial-sign characterization on real inner-product spaces:

1. **Spatial sign (`MeasureTheory.spatialSign`)**: unit-vector normalization `‖x‖⁻¹ • x` with `spatialSign 0 = 0`, norm identities, reflection oddness, positive scale invariance, radial inner-product identity, continuity on `{0}ᶜ`, and Borel measurability.
2. **Non-collinear support (`MeasureTheory.Measure.NotSupportedOnLine`)**: condition that every affine line `{x₀ + t • v : t ∈ ℝ}` has strictly sub-unit measure, implying singleton atomlessness, ambient nontriviality, invariance under similarity transformations (positive scaling + linear isometry + translation), and automatic satisfaction by full-support probability laws in dimension `≥ 2`.
3. **Geometric quantile objective (`MeasureTheory.Measure.geometricQuantileObj`)**: the moment-free objective `q ↦ ∫ x, (‖x - q‖ - ‖x‖) ∂μ - ⟪v, q⟫_ℝ`, global `(1 + ‖v‖)`-Lipschitz continuity, global convexity, strict convexity under `NotSupportedOnLine`, and coercivity (`atTop` along `Bornology.cobounded E`) for `‖v‖ < 1`.
4. **Geometric quantile (`MeasureTheory.Measure.geometricQuantile`)**: existence and uniqueness of the global minimizer on finite-dimensional real inner-product spaces for `‖v‖ < 1` under `NotSupportedOnLine`, together with similarity and translation equivariance.
5. **Spatial-sign expectation and first-order optimality (`MeasureTheory.Measure.spatialSignExpectation`)**: Bochner integrability and continuity of `q ↦ ∫ x, spatialSign (x - q) ∂μ` for singleton-null laws, Fréchet differentiability of `geometricQuantileObj` with derivative `-innerSL ℝ (μ.spatialSignExpectation q + v)`, strict sub-unit norm bound `‖μ.spatialSignExpectation q‖ < 1`, the first-order equivalence `q = μ.geometricQuantile v ↔ μ.spatialSignExpectation q = -v`, and the central quantile region identity `{q | ‖μ.spatialSignExpectation q‖ ≤ α} = {μ.geometricQuantile (β • u) | 0 ≤ β ≤ α, ‖u‖ = 1}`.
6. **Standard Gaussian benchmarks**: non-collinear support, vanishing spatial-sign expectation at the origin, and unique spatial median `0` for `ProbabilityTheory.stdGaussian` on `EuclideanSpace ℝ ι` (`2 ≤ Fintype.card ι`) and `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `MeasureTheory.spatialSign`, `MeasureTheory.spatialSign_def`, `MeasureTheory.spatialSign_zero`, `MeasureTheory.spatialSign_apply_of_ne_zero`, `MeasureTheory.norm_spatialSign_of_ne_zero`, `MeasureTheory.norm_spatialSign_le_one`, `MeasureTheory.spatialSign_neg`, `MeasureTheory.spatialSign_smul_of_pos`, `MeasureTheory.inner_spatialSign_self_of_ne_zero`, `MeasureTheory.continuousOn_spatialSign`, `MeasureTheory.measurable_spatialSign`.
- `MeasureTheory.Measure.NotSupportedOnLine`, `MeasureTheory.Measure.notSupportedOnLine_def`, `MeasureTheory.Measure.notSupportedOnLine_iff`, `MeasureTheory.Measure.NotSupportedOnLine.measure_singleton_lt_one`, `MeasureTheory.Measure.NotSupportedOnLine.nontrivial`, `MeasureTheory.Measure.NotSupportedOnLine.map_affine_isometry`, `MeasureTheory.Measure.NotSupportedOnLine.of_support_eq_univ`.
- `MeasureTheory.Measure.geometricQuantileObj`, `MeasureTheory.Measure.geometricQuantileObj_apply`, `MeasureTheory.Measure.geometricQuantileObj_zero`, `MeasureTheory.Measure.integrable_norm_sub_sub_norm`, `MeasureTheory.Measure.lipschitzWith_geometricQuantileObj`, `MeasureTheory.Measure.convexOn_geometricQuantileObj`, `MeasureTheory.Measure.strictConvexOn_geometricQuantileObj`, `MeasureTheory.Measure.tendsto_geometricQuantileObj_cobounded`.
- `MeasureTheory.Measure.geometricQuantile`, `MeasureTheory.Measure.isMinOn_geometricQuantile`, `MeasureTheory.Measure.geometricQuantileObj_geometricQuantile_le`, `MeasureTheory.Measure.eq_geometricQuantile_of_isMinOn`, `MeasureTheory.Measure.geometricQuantile_map_affine_isometry`, `MeasureTheory.Measure.geometricQuantile_map_add_right`.
- `MeasureTheory.Measure.spatialSignExpectation`, `MeasureTheory.Measure.spatialSignExpectation_apply`, `MeasureTheory.Measure.integrable_spatialSign_sub`, `MeasureTheory.Measure.continuous_spatialSignExpectation`, `MeasureTheory.Measure.hasFDerivAt_geometricQuantileObj`, `MeasureTheory.Measure.norm_spatialSignExpectation_lt_one`, `MeasureTheory.Measure.eq_geometricQuantile_iff_spatialSignExpectation_eq`, `MeasureTheory.Measure.spatialSignExpectation_geometricQuantile`, `MeasureTheory.Measure.setOf_norm_spatialSignExpectation_le_eq`.
- `MeasureTheory.Measure.notSupportedOnLine_stdGaussian`, `MeasureTheory.Measure.spatialSignExpectation_stdGaussian_zero`, `MeasureTheory.Measure.geometricQuantile_stdGaussian_zero`, `MeasureTheory.Measure.geometricQuantile_stdGaussian_fin_two_zero`, `MeasureTheory.Measure.eq_zero_of_isMinOn_geometricQuantileObj_stdGaussian_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Strict convexity and coercivity of the geometric quantile objective, existence/uniqueness, affine-isometry equivariance, Frechet differentiability, and first-order spatial-sign optimality characterization. (9 declarations; Chaudhuri 1996)

**Sources**: [Chaudhuri 1996](https://doi.org/10.1080/01621459.1996.10476954), *On a Geometric Notion of Quantiles for Multivariate Data*; [Konen & Paindaveine 2022](https://doi.org/10.3150/21-bej1404), *Multivariate ρ-quantiles: A spatial approach*; [Girard & Stupfler 2022](https://doi.org/10.57805/revstat.v15i1.206), *Intriguing Properties of Extreme Geometric Quantiles*; [Hallin, Paindaveine & Šiman 2010](https://doi.org/10.1214/09-aos723), *Multivariate quantiles and multiple-output regression quantiles: From L1 optimization to halfspace depth*


### Third-Moment Second-Order Radial Asymptotic Expansion of Extreme Geometric Quantiles

`PaperLib.Statistics.Depth.SpatialQuantileExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/SpatialQuantileExpansion.lean) · 2 public theorems · 1 definitions · 1,024 lines

This module establishes the second-order radial asymptotic expansion of Chaudhuri's multivariate geometric (spatial) quantiles `μ.geometricQuantile (α • u)` as `α → 1⁻` under a finite third moment (`MemLp id 3 μ`), proved unconditionally under standard Lean axioms (Girard and Stupfler, 2017, *REVSTAT* 15(1), 107–139, Proposition 6.3):

1. **Centered third-moment radial expansion**: when `∫ x, x ∂μ = 0`, `‖q_α‖ * (‖q_α‖ ^ 2 * (1 - α) - (1 / 2) * (tr(Σ) - ⟪Σ u, u⟫))` converges as `α → 1⁻` to `∫ x, ⟪x, u⟫ * ‖x - ⟪x, u⟫ • u‖ ^ 2 ∂μ`.
2. **General third-moment radial expansion**: for general mean `m = ∫ x, x ∂μ`, the limit equals `∫ x, ⟪x, u⟫ * ‖x - ⟪x, u⟫ • u‖ ^ 2 ∂μ - ⟪2 • (Σ u) + ⟪m, u⟫ • m, m - ⟪m, u⟫ • u⟫`.

**Main results**

- `MeasureTheory.Measure.tendsto_norm_mul_sub_first_order_geometricQuantile_of_integral_eq_zero`: centered third-moment second-order radial expansion of extreme geometric quantiles.
- `MeasureTheory.Measure.tendsto_norm_mul_sub_first_order_geometricQuantile`: general third-moment second-order radial expansion of extreme geometric quantiles.

**Literature-linked results**

- *theorem, exact match* — Centered and general second-order radial asymptotic expansions of extreme geometric quantiles as alpha -> 1- under a finite third moment. (2 declarations; Girard & Stupfler 2022)

**Sources**: [Girard & Stupfler 2022](https://doi.org/10.57805/revstat.v15i1.206), *Intriguing Properties of Extreme Geometric Quantiles*; [Chaudhuri 1996](https://doi.org/10.1080/01621459.1996.10476954), *On a Geometric Notion of Quantiles for Multivariate Data*


### Statistical Depth Functions: Halfspace Depth, Simplicial Depth, and Kernel Depth

`PaperLib.Statistics.Depth.StatisticalDepth.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/StatisticalDepth/Basic.lean) · 60 public theorems · 6 definitions · 1,216 lines

Foundational definitions, invariance properties, univariate specializations, and positive semidefiniteness results for three classical statistical depth functions on finite-dimensional Euclidean spaces:

1. **Tukey Halfspace Depth (`PaperLib.ProbabilityTheory.halfspaceDepth`, imported from `PaperLib.Statistics.Depth.HalfspaceDepth.Defs`)**: minimum probability mass of closed halfspaces anchored at $x \in \mathbb{R}^d$, together with upper bound $1$ (`halfspaceDepth_le_one`), full invertible affine invariance (`halfspaceDepth_map_affineEquiv` and `halfspaceDepth_map_affine`), the sharp $1/2$ upper bound for atomless laws in positive dimension (`halfspaceDepth_le_half_of_noAtoms`), and exact univariate reduction to $\min(F(x), 1 - F(x))$ (`PaperLib.ProbabilityTheory.univariateHalfspaceDepth`).
2. **Liu Simplicial Depth (`PaperLib.ProbabilityTheory.simplicialDepth`)**: probability that $x$ belongs to the random $(d + 1)$-simplex generated by $d + 1$ independent draws from $P$, together with closedness and measurability of the simplex-containment event (`isClosed_mem_convexHull_range`, `measurableSet_mem_convexHull_range`), $[0, 1]$ bounds, invertible affine invariance, exact univariate reduction to $2 F(x)(1 - F(x))$ for atomless laws (`PaperLib.ProbabilityTheory.univariateSimplicialDepth`), and the pointwise stochastic-dominance inequality $D_H(x; P) \le D_S(x; P) = 2 D_H(x; P)(1 - D_H(x; P))$.
3. **Kernel Depth and Standard Gaussian Kernel (`PaperLib.ProbabilityTheory.kernelDepth`, `PaperLib.ProbabilityTheory.stdGaussianKernel`)**: expected kernel similarity $\int k(x, y)\,dP(y)$, bounds, measurable and affine-isometric invariance, integrability and $[0, 1]$ bounds for the standard Gaussian kernel $\exp(-\|x - y\|^2 / 2)$, and positive semidefiniteness of finite Gaussian Gram matrices via the standard Gaussian characteristic function (`posSemidef_stdGaussianKernel`).

**Main declarations**

- `PaperLib.ProbabilityTheory.halfspaceDepth_le`, `PaperLib.ProbabilityTheory.halfspaceDepth_le_one`, `PaperLib.ProbabilityTheory.halfspaceDepth_map_affineEquiv`, `PaperLib.ProbabilityTheory.halfspaceDepth_map_affine`, `PaperLib.ProbabilityTheory.halfspaceDepth_le_half_of_noAtoms`: multivariate Tukey halfspace depth bounds, affine invariance, and atomless $1/2$ upper bound extending `PaperLib.Statistics.Depth.HalfspaceDepth.Defs`.
- `PaperLib.ProbabilityTheory.realToEuclidean1`, `PaperLib.ProbabilityTheory.halfspaceDepth_map_realToEuclidean1`, `PaperLib.ProbabilityTheory.halfspaceDepth_map_realToEuclidean1_of_noAtoms`, `PaperLib.ProbabilityTheory.univariateHalfspaceDepth`: canonical 1-dimensional isometry and univariate halfspace depth formula.
- `PaperLib.ProbabilityTheory.isClosed_mem_convexHull_range`, `PaperLib.ProbabilityTheory.measurableSet_mem_convexHull_range`, `PaperLib.ProbabilityTheory.simplicialDepth`, `PaperLib.ProbabilityTheory.simplicialDepth_nonneg`, `PaperLib.ProbabilityTheory.simplicialDepth_le_one`, `PaperLib.ProbabilityTheory.simplicialDepth_map_affine`, `PaperLib.ProbabilityTheory.simplicialDepth_map_realToEuclidean1_of_noAtoms`, `PaperLib.ProbabilityTheory.univariateSimplicialDepth`, `PaperLib.ProbabilityTheory.univariateSimplicialDepth_eq_two_mul_halfspaceDepth`, `PaperLib.ProbabilityTheory.univariateHalfspaceDepth_le_univariateSimplicialDepth`: multivariate and univariate simplicial depth and comparison with halfspace depth.
- `PaperLib.ProbabilityTheory.kernelDepth`, `PaperLib.ProbabilityTheory.stdGaussianKernel`, `PaperLib.ProbabilityTheory.integrable_stdGaussianKernel`, `PaperLib.ProbabilityTheory.kernelDepth_stdGaussianKernel_nonneg`, `PaperLib.ProbabilityTheory.kernelDepth_stdGaussianKernel_le_one`, `PaperLib.ProbabilityTheory.kernelDepth_stdGaussianKernel_map_affine`, `PaperLib.ProbabilityTheory.posSemidef_stdGaussianKernel`: kernel depth, standard Gaussian kernel, and positive semidefiniteness via the standard Gaussian characteristic function.

**Literature-linked results**

- *theorem, exact match* — Affine invariance of Tukey halfspace and Liu simplicial depth, atomless 1/2 upper bound, univariate identity SD(x) = 2 HD(x)(1 - HD(x)), and positive semidefiniteness of the Gaussian kernel. (5 declarations; Donoho & Gasko 1992; Liu 1990; Zuo & Serfling 2000)

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Liu 1990](https://doi.org/10.1214/aos/1176347507), *On a Notion of Data Depth Based on Random Simplices*; [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*; [Zuo & Serfling 2000](https://doi.org/10.1214/aos/1016218226), *General notions of statistical depth function*


### Kernel Mean Embeddings and Maximum Mean Discrepancy

`PaperLib.Statistics.Depth.StatisticalDepth.KernelMeanEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/StatisticalDepth/KernelMeanEmbedding.lean) · 27 public theorems · 5 definitions · 621 lines

Foundational theory connecting kernel depth (`PaperLib.ProbabilityTheory.kernelDepth`), Maximum Mean Discrepancy (MMD), and reproducing kernel Hilbert space (RKHS) kernel mean embeddings:

1. **Squared MMD and Kernel Depth Identity (`PaperLib.ProbabilityTheory.mmdSq`, `PaperLib.ProbabilityTheory.mmdSq_eq_kernelDepth`)**: squared MMD between measures $P$ and $Q$ with respect to a kernel $k : E \times E \to \mathbb{R}$, self-vanishing (`mmdSq_self`), symmetry under product integrability (`mmdSq_symm`), and exact decomposition into expected self-depths minus expected cross-depths: $$\mathrm{MMD}^2(k; P, Q) = \int D_k(x; P)\,dP(x) + \int D_k(y; Q)\,dQ(y)
- \int D_k(x; Q)\,dP(x) - \int D_k(y; P)\,dQ(y).$$
2. **RKHS Kernel Mean Embedding and Supremum Representation (`PaperLib.ProbabilityTheory.kernelMeanEmbedding`, `PaperLib.ProbabilityTheory.rkhsMmdSup`)**: Bochner integral embedding $\mu_P = \int K(x, \cdot)\,dP(x)$ in a real RKHS (`RKHS ℝ H X ℝ`), reproducing identity for Bochner integrals (`integral_rkhs_eval_eq_inner`), unit-ball supremum representation `rkhsMmdSup H P Q = ‖kernelMeanEmbedding H P - kernelMeanEmbedding H Q‖` (`rkhsMmdSup_eq_norm_sub`), squared-MMD identity (`rkhsMmdSup_sq_eq_mmdSq`), and nonnegativity (`mmdSq_nonneg_of_rkhs`).
3. **Scalar Kernel Bridge and Standard Gaussian RKHS (`PaperLib.ProbabilityTheory.realScalarKernelMatrix`, `PaperLib.ProbabilityTheory.StdGaussianRKHS`)**: equivalence between positive semidefiniteness of a scalar kernel `k : X → X → ℝ` and its scalar-multiplication operator matrix (`posSemidef_realScalarKernelMatrix_iff`), construction of `StdGaussianRKHS d` from `posSemidef_stdGaussianKernel d`, integrability of canonical Gaussian features for finite measures (`integrable_kerFun_stdGaussianRKHS`), squared-MMD equivalence (`rkhsMmdSup_sq_stdGaussianRKHS_eq_mmdSq`), kernel depth decomposition (`mmdSq_stdGaussianKernel_eq_kernelDepth`), and Dirac point-mass separation benchmarks.

**Main declarations**

- `PaperLib.ProbabilityTheory.mmdSq`, `PaperLib.ProbabilityTheory.mmdSq_def`, `PaperLib.ProbabilityTheory.mmdSq_self`, `PaperLib.ProbabilityTheory.mmdSq_symm`, `PaperLib.ProbabilityTheory.mmdSq_eq_kernelDepth`: squared MMD and its decomposition in terms of kernel depth.
- `PaperLib.ProbabilityTheory.kernelMeanEmbedding`, `PaperLib.ProbabilityTheory.kernelMeanEmbedding_def`, `PaperLib.ProbabilityTheory.rkhsMmdSup`, `PaperLib.ProbabilityTheory.rkhsMmdSup_def`, `PaperLib.ProbabilityTheory.rkhsMmdSup_nonneg`, `PaperLib.ProbabilityTheory.integral_rkhs_eval_eq_inner`, `PaperLib.ProbabilityTheory.rkhsMmdSup_eq_norm_sub`, `PaperLib.ProbabilityTheory.rkhsMmdSup_sq_eq_mmdSq`, `PaperLib.ProbabilityTheory.mmdSq_nonneg_of_rkhs`: canonical RKHS kernel mean embedding and unit-ball supremum MMD identities.
- `PaperLib.ProbabilityTheory.realScalarKernelMatrix`, `PaperLib.ProbabilityTheory.realScalarKernelMatrix_def`, `PaperLib.ProbabilityTheory.realScalarKernelMatrix_apply`, `PaperLib.ProbabilityTheory.posSemidef_realScalarKernelMatrix_iff`, `PaperLib.ProbabilityTheory.posSemidef_realScalarKernelMatrix_stdGaussianKernel`, `PaperLib.ProbabilityTheory.StdGaussianRKHS`, `PaperLib.ProbabilityTheory.StdGaussianRKHS_def`, `PaperLib.ProbabilityTheory.integrable_kerFun_stdGaussianRKHS`, `PaperLib.ProbabilityTheory.rkhsMmdSup_sq_stdGaussianRKHS_eq_mmdSq`, `PaperLib.ProbabilityTheory.mmdSq_stdGaussianKernel_eq_kernelDepth`: scalar-to-operator kernel bridge and standard Gaussian RKHS instantiation.

**Literature-linked results**

- *theorem, exact match* — Riesz reproducing identity E_P[f] = ⟨f, μ_P⟩_H, norm-of-embedding-difference formula for RKHS MMD, equality of squared RKHS MMD with double-integral MMD^2, and identity with kernel depth. (5 declarations; Gretton, Borgwardt, Rasch et al. 2012; Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017](https://doi.org/10.1561/2200000060), *Kernel Mean Embedding of Distributions: A Review and Beyond*


### Univariate Depth Random Variable Laws, Moments, and Stochastic Dominance

`PaperLib.Statistics.Depth.StatisticalDepth.Univariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/StatisticalDepth/Univariate.lean) · 32 public theorems · 2 definitions · 885 lines

Flags: 1 formalization caveat

Distributional laws, probability density functions, raw moments, means, variances, and stochastic dominance hierarchy for univariate Tukey halfspace depth (`PaperLib.ProbabilityTheory.univariateHalfspaceDepth`) and univariate Liu simplicial depth (`PaperLib.ProbabilityTheory.univariateSimplicialDepth`) under an atomless Borel probability measure $P$ on $\mathbb{R}$:

1. **Univariate Halfspace Depth Law, Density, and Moments**: For an atomless probability measure $P$ on $\mathbb{R}$, the probability integral transform $F_P(X) \sim \mathrm{Unif}(0, 1)$ folded via $u \mapsto \min(u, 1 - u)$ pushes $P$ forward to `TauCeti.Probability.uniformMeasure 0 (1 / 2)` (`map_univariateHalfspaceDepth_eq_uniformMeasure`), yielding the closed-form cumulative distribution function `cdf_map_univariateHalfspaceDepth`, Lebesgue density existence (`hasPDF_univariateHalfspaceDepth`), raw moments $\mathbb{E}_P[D_{H,1}(X; P)^m] = 2^{-m} / (m + 1)$ (`integral_pow_univariateHalfspaceDepth`), mean $1 / 4$ (`integral_univariateHalfspaceDepth`), and variance $1 / 48$ (`variance_univariateHalfspaceDepth`).
2. **Univariate Simplicial Depth Beta Relation, Density, and Moments**: Via $D_{S,1}(x; P) = 2 D_{H,1}(x; P)(1 - D_{H,1}(x; P))$, the doubled simplicial depth $2 D_{S,1}(X; P)$ has law `ProbabilityTheory.betaMeasure 1 (1 / 2)` (`map_two_mul_univariateSimplicialDepth_eq_betaMeasure`), yielding the closed-form cumulative distribution function `cdf_map_univariateSimplicialDepth`, explicit Lebesgue density `simplicialDepthPDFReal` (`map_univariateSimplicialDepth_eq_withDensity`, `hasPDF_univariateSimplicialDepth`, `pdf_univariateSimplicialDepth`), raw moments $\mathbb{E}_P[D_{S,1}(X; P)^m] = 2^m \Gamma(m + 1)^2 / \Gamma(2m + 2)$ (`integral_pow_univariateSimplicialDepth`), mean $1 / 3$ (`integral_univariateSimplicialDepth`), and variance $1 / 45$ (`variance_univariateSimplicialDepth`).
3. **First-, Second-, and Higher-Order Stochastic Dominance**: Pointwise cumulative distribution function domination `cdf_map_univariateSimplicialDepth_le_cdf_map_univariateHalfspaceDepth` with strict separation on $(0, 1 / 2)$ (`cdf_map_univariateSimplicialDepth_lt_cdf_map_univariateHalfspaceDepth`), first-order and strict first-order stochastic dominance (`stochasticallyLe_univariateHalfspaceDepth_univariateSimplicialDepth`, `strictStochasticallyLt_univariateHalfspaceDepth_univariateSimplicialDepth`), increasing convex stochastic order (`isIncreasingConvexOrder_univariateHalfspaceDepth_univariateSimplicialDepth`), and higher-order iterated lower cumulative distribution function dominance via `iteratedLowerCdf` (`iteratedLowerCdf_map_univariateSimplicialDepth_le` and `iteratedLowerCdf_map_univariateSimplicialDepth_lt`).

**Main declarations**

- All declarations below live in namespace `PaperLib.ProbabilityTheory`:
- `PaperLib.ProbabilityTheory.map_univariateHalfspaceDepth_eq_uniformMeasure`, `PaperLib.ProbabilityTheory.cdf_map_univariateHalfspaceDepth`, `PaperLib.ProbabilityTheory.hasPDF_univariateHalfspaceDepth`, `PaperLib.ProbabilityTheory.integral_pow_univariateHalfspaceDepth`, `PaperLib.ProbabilityTheory.integral_univariateHalfspaceDepth`, `PaperLib.ProbabilityTheory.variance_univariateHalfspaceDepth`: exact $\mathrm{Unif}(0, 1 / 2)$ law, CDF, density existence, moments, mean, and variance of univariate halfspace depth.
- `PaperLib.ProbabilityTheory.simplicialDepthPDFReal`, `PaperLib.ProbabilityTheory.map_two_mul_univariateSimplicialDepth_eq_betaMeasure`, `PaperLib.ProbabilityTheory.cdf_map_univariateSimplicialDepth`, `PaperLib.ProbabilityTheory.map_univariateSimplicialDepth_eq_withDensity`, `PaperLib.ProbabilityTheory.hasPDF_univariateSimplicialDepth`, `PaperLib.ProbabilityTheory.pdf_univariateSimplicialDepth`, `PaperLib.ProbabilityTheory.integral_pow_univariateSimplicialDepth`, `PaperLib.ProbabilityTheory.integral_univariateSimplicialDepth`, `PaperLib.ProbabilityTheory.variance_univariateSimplicialDepth`: exact $\mathrm{Beta}(1, 1 / 2)$ scaling, CDF, explicit density, moments, mean, and variance of univariate simplicial depth.
- `cdf_map_univariateSimplicialDepth_le_cdf_map_univariateHalfspaceDepth`, `cdf_map_univariateSimplicialDepth_lt_cdf_map_univariateHalfspaceDepth`, `PaperLib.ProbabilityTheory.stochasticallyLe_univariateHalfspaceDepth_univariateSimplicialDepth`, `strictStochasticallyLt_univariateHalfspaceDepth_univariateSimplicialDepth`, `isIncreasingConvexOrder_univariateHalfspaceDepth_univariateSimplicialDepth`, `PaperLib.ProbabilityTheory.iteratedLowerCdf`, `PaperLib.ProbabilityTheory.iteratedLowerCdf_map_univariateSimplicialDepth_le`, `PaperLib.ProbabilityTheory.iteratedLowerCdf_map_univariateSimplicialDepth_lt`: first-order, strict first-order, increasing convex, and higher-order stochastic dominance of univariate simplicial depth over univariate halfspace depth.

**Literature-linked results**

- *theorem, close match* — Uniform(0, 1/2) law of univariate halfspace depth, Beta(1, 1/2) law and explicit PDF of univariate simplicial depth, and strict first-order and increasing-convex stochastic dominance under atomless Borel laws. (5 declarations; Liu 1990; Zuo & Serfling 2000)

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Liu 1990](https://doi.org/10.1214/aos/1176347507), *On a Notion of Data Depth Based on Random Simplices*; [Zuo & Serfling 2000](https://doi.org/10.1214/aos/1016218226), *General notions of statistical depth function*


### Rado's Centerpoint Theorem, Canonical Tukey Median, and Donoho–Gasko Breakdown Point

`PaperLib.Statistics.Depth.TukeyHalfspaceCenterpoint.TukeyCenterpointBreakdown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/TukeyHalfspaceCenterpoint/TukeyCenterpointBreakdown.lean) · 25 public theorems · 4 definitions · 871 lines

Formalizes Rado's (1946) measure-theoretic centerpoint theorem and Donoho–Gasko's (1992) finite-sample breakdown theory for the Tukey halfspace median on `EuclideanSpace ℝ ι` under standard Lean axioms:

1. **Rado's centerpoint theorem and simplex sharpness**: every Borel probability measure on a nonempty finite-dimensional Euclidean space attains Tukey halfspace depth at least `1 / (d + 1)`, centrally symmetric laws attain at least `1 / 2` (and exactly `1 / 2` under hyperplane atomlessness), and the uniform empirical law on the `d + 1` vertices of the standard simplex in `ℝ^d` achieves exact maximum depth `1 / (d + 1)`.
2. **Canonical translation-equivariant Tukey median and Donoho–Gasko breakdown point**: constructs a lexicographic-minimum selector `PaperLib.Statistics.Depth.canonicalCenter` on compact sets, defines the deepest central region `PaperLib.Statistics.Depth.deepestCentralRegion` and canonical `PaperLib.Statistics.Depth.tukeyMedian`, proves compactness, convexity, affine equivariance, global depth maximality, permutation invariance, and exact translation equivariance, establishes the universal replacement breakdown bound `≥ 1 / (d + 2)` (giving `≥ 1 / 3` in dimension `1`), and proves the `1 / 3` addition breakdown confinement bound in every dimension `d ≥ 1` at clean samples attaining depth `≥ 1 / 2`.

**Main definitions**

- `PaperLib.Statistics.Depth.canonicalCenter`: lexicographic-minimum selector on compact subsets of `EuclideanSpace ℝ ι`.
- `PaperLib.Statistics.Depth.deepestCentralRegion`: top halfspace central region of a Borel measure.
- `PaperLib.Statistics.Depth.tukeyMedian`: canonical translation-equivariant Tukey halfspace median of a nonempty finite sample.

**Main results**

- `PaperLib.Statistics.Depth.radoCenterpoint_tukeyDepth_geOneOverDPlusOne`
- `PaperLib.Statistics.Depth.centrallySymmetric_tukeyDepth_ge_half`
- `PaperLib.Statistics.Depth.radoCenterpoint_simplex_sharpness`
- `PaperLib.Statistics.Depth.canonicalCenter_mem`, `PaperLib.Statistics.Depth.canonicalCenter_singleton`, `PaperLib.Statistics.Depth.canonicalCenter_image_add`
- `PaperLib.Statistics.Depth.deepestCentralRegion_def`, `PaperLib.Statistics.Depth.mem_deepestCentralRegion_iff`, `PaperLib.Statistics.Depth.isClosed_deepestCentralRegion`, `PaperLib.Statistics.Depth.convex_deepestCentralRegion`, `PaperLib.Statistics.Depth.nonempty_deepestCentralRegion`, `PaperLib.Statistics.Depth.isCompact_deepestCentralRegion`, `PaperLib.Statistics.Depth.mem_deepestCentralRegion_iff_isMaxOn`, `PaperLib.Statistics.Depth.deepestCentralRegion_map_affine`, `PaperLib.Statistics.Depth.deepestCentralRegion_map_add_right`
- `PaperLib.Statistics.Depth.tukeyMedian_def`, `PaperLib.Statistics.Depth.tukeyMedian_mem_deepestCentralRegion`, `PaperLib.Statistics.Depth.isMaxOn_halfspaceDepth_tukeyMedian`, `PaperLib.Statistics.Depth.halfspaceDepth_tukeyMedian_ge_inv_card_add_one`, `PaperLib.Statistics.Depth.tukeyMedian_comp_equiv`, `PaperLib.Statistics.Depth.tukeyMedian_add_const`
- `PaperLib.Statistics.Depth.not_estimatorBreaksAt_of_isMaxOn_halfspaceDepth`, `PaperLib.Statistics.Depth.estimatorBreakdownPoint_ge_inv_card_add_two`, `PaperLib.Statistics.Depth.tukeyMedian_additionBreakdown_confinement`, `PaperLib.Statistics.Depth.tukeyMedian_breakdownPoint_atLeastOneThird`

**Sources**: [Rado 1946](https://doi.org/10.1112/jlms/s1-21.4.291), *A theorem on general measure*; [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*


### Zuo–Serfling Statistical Depth Axioms and Classical Depth Functions

`PaperLib.Statistics.Depth.TukeyHalfspaceCenterpoint.ZuoSerflingDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/TukeyHalfspaceCenterpoint/ZuoSerflingDepth.lean) · 42 public theorems · 15 definitions · 1,346 lines

Formalizes Zuo and Serfling's (2000) four statistical depth axioms (`HasAffineInvariance` (P1), `HasCenterMaximality` (P2), `HasRayMonotonicity` (P3), and `HasVanishingAtInfinity` (P4)), together with central symmetry (`IsCentrallySymmetricMeasure`), quasi-concavity (`IsQuasiConcaveDepth`), and closed convex central regions (`HasConvexClosedCentralRegions`), and verifies these properties under standard Lean axioms for:

1. **Tukey halfspace depth**: equivalence between `MeasureTheory.Measure.halfspaceDepth` and `PaperLib.ProbabilityTheory.halfspaceDepth`, center-of-symmetry lower/upper half bounds without hyperplane-atomlessness, and all four Zuo–Serfling axioms plus closed convex central regions.
2. **Mahalanobis depth**: parametric `mahalanobisDepth` and moment-based `momentMahalanobisDepth`, ellipsoid central-region convexity/closedness, quasi-concavity, cobounded vanishing, and full Zuo–Serfling axioms for finite-second-moment laws with positive definite covariance.
3. **Projection depth**: general `projectionDepth`, canonical univariate median (`uniMedian`) and median absolute deviation (`uniMAD`), `medianMADProjectionDepth`, and full Zuo–Serfling axioms for laws with uniformly positive directional MAD.
4. **Liu's simplicial depth**: `liuSimplicialDepth` in arbitrary dimension, general affine invariance (P1) and vanishing at infinity (P4), full Zuo–Serfling axioms and quasi-concavity for one-dimensional atomless laws via `SD = 2 · HD · (1 - HD)`, and a discrete symmetric two-point counterexample demonstrating failure of center maximality (P2) without atomlessness.

**Main declarations**

- `Statistics.LauritzenHSICTukey.IsCentrallySymmetricMeasure`, `Statistics.LauritzenHSICTukey.isCentrallySymmetricMeasure_iff`, `Statistics.LauritzenHSICTukey.IsCentrallySymmetricMeasure.map_affine`, `Statistics.LauritzenHSICTukey.isCentrallySymmetricMeasure_stdGaussian_zero`.
- `Statistics.LauritzenHSICTukey.HasAffineInvariance`, `Statistics.LauritzenHSICTukey.HasCenterMaximality`, `Statistics.LauritzenHSICTukey.HasRayMonotonicity`, `Statistics.LauritzenHSICTukey.HasVanishingAtInfinity`, `Statistics.LauritzenHSICTukey.IsZuoSerflingDepth`, `Statistics.LauritzenHSICTukey.HasConvexClosedCentralRegions`, `Statistics.LauritzenHSICTukey.IsQuasiConcaveDepth`, `Statistics.LauritzenHSICTukey.IsQuasiConcaveDepth.hasRayMonotonicity`, `Statistics.LauritzenHSICTukey.IsZuoSerflingDepth.mono`.
- `Statistics.LauritzenHSICTukey.measure_halfspaceDepth_eq_probabilityTheory`, `Statistics.LauritzenHSICTukey.half_le_halfspaceDepth_of_centrallySymmetric`, `Statistics.LauritzenHSICTukey.halfspaceDepth_le_half_of_centrallySymmetric_ne`, `Statistics.LauritzenHSICTukey.isMaxOn_halfspaceDepth_of_centrallySymmetric`, `Statistics.LauritzenHSICTukey.tukeyHalfspaceDepth_satisfies_zuoSerflingAxioms`.
- `Statistics.LauritzenHSICTukey.mahalanobisDepth`, `Statistics.LauritzenHSICTukey.momentMahalanobisDepth`, `Statistics.LauritzenHSICTukey.mahalanobisDepth_self`, `Statistics.LauritzenHSICTukey.mahalanobisDepth_pos_and_le_one`, `Statistics.LauritzenHSICTukey.convex_and_isClosed_mahalanobisCentralRegion`, `Statistics.LauritzenHSICTukey.min_mahalanobisDepth_le`, `Statistics.LauritzenHSICTukey.tendsto_mahalanobisDepth_cobounded`, `Statistics.LauritzenHSICTukey.momentMahalanobisDepth_satisfies_zuoSerflingAxioms`.
- `Statistics.LauritzenHSICTukey.projectionDepth`, `Statistics.LauritzenHSICTukey.convex_and_isClosed_projectionCentralRegion`, `Statistics.LauritzenHSICTukey.min_projectionDepth_le`, `Statistics.LauritzenHSICTukey.tendsto_projectionDepth_cobounded`, `Statistics.LauritzenHSICTukey.uniMedian`, `Statistics.LauritzenHSICTukey.uniMAD`, `Statistics.LauritzenHSICTukey.medianMADProjectionDepth`, `Statistics.LauritzenHSICTukey.medianMADProjectionDepth_satisfies_zuoSerflingAxioms`.
- `Statistics.LauritzenHSICTukey.liuSimplicialDepth`, `Statistics.LauritzenHSICTukey.simplicialDepth_hasAffineInvariance`, `Statistics.LauritzenHSICTukey.tendsto_simplicialDepth_cobounded`, `Statistics.LauritzenHSICTukey.simplicialDepth_oneDim_atomless_satisfies_zuoSerflingAxioms`, `Statistics.LauritzenHSICTukey.simplicialDepth_fails_centerMaximality_witness`.

**Literature-linked results**

- *theorem, exact match* — Verification of the Zuo-Serfling depth axioms for Tukey halfspace depth, moment Mahalanobis depth, and median-MAD projection depth, plus ray monotonicity from quasi-concavity. (4 declarations; Zuo & Serfling 2000)
- *theorem, exact match* — Affine invariance, vanishing at infinity, 1D atomless Zuo-Serfling axiom verification, and discrete center-maximality failure witness for simplicial depth. (4 declarations; Liu 1990)

**Sources**: [Zuo & Serfling 2000](https://doi.org/10.1214/aos/1016218226), *General notions of statistical depth function*; [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*; [Liu 1990](https://doi.org/10.1214/aos/1176347507), *On a Notion of Data Depth Based on Random Simplices*; [Oja 1983](https://doi.org/10.1016/0167-7152(83)90054-8), *Descriptive statistics for multivariate distributions*


### Halfspace Symmetry, Compact Central Regions, Tukey Medians, and Donoho–Gasko Breakdown

`PaperLib.Statistics.Depth.TukeySimplicialOja.TukeyHalfspaceDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/TukeySimplicialOja/TukeyHalfspaceDepth.lean) · 42 public theorems · 6 definitions · 1,089 lines

Building directly on the canonical Tukey halfspace depth `MeasureTheory.Measure.halfspaceDepth` and central regions `MeasureTheory.Measure.halfspaceCentralRegion` from `PaperLib.Statistics.Depth.HalfspaceDepth`, this module develops:

1. **Halfspace and central symmetry (general Zuo–Serfling P2 without hyperplane atomlessness)**: `PaperLib.MeasureTheory.Measure.IsHalfspaceSymmetric` and `PaperLib.MeasureTheory.Measure.IsCentrallySymmetric`, showing that central symmetry implies halfspace symmetry and that every center of halfspace symmetry has depth at least `1 / 2` and globally maximizes `μ.halfspaceDepth` for any probability measure (including discrete and atomic laws).
2. **Boundedness and compactness of positive-level central regions**: `PaperLib.MeasureTheory.Measure.isBounded_halfspaceCentralRegion` and `PaperLib.MeasureTheory.Measure.isCompact_halfspaceCentralRegion`.
3. **Maximum halfspace depth, Tukey medians, and empirical Rado centerpoint counting**: `PaperLib.MeasureTheory.Measure.maxHalfspaceDepth`, `PaperLib.MeasureTheory.Measure.IsTukeyMedian`, exact empirical halfspace frequency `PaperLib.MeasureTheory.Measure.empiricalMeasureOfFintype_measureReal_halfspace`, and the finite-sample `n / (d + 1)` closed-halfspace counting theorem `PaperLib.MeasureTheory.Measure.radoCenterpoint_empirical_halfspaceCount_ge`.
4. **Donoho–Gasko (1992) population mixture and finite-sample addition-contamination breakdown lower bounds**: depth perturbation inequalities, compact-region containment for `ε < α* / (1 + α*)`, universal `1 / (d + 2)` and dimension-free halfspace-symmetric `1 / 3` breakdown lower bounds, convex-hull containment of positive-depth points, and finite-sample addition-contamination containment and uniform norm bounds.
5. **Explicit four-point planar square witness**: concrete non-degenerate positive and negative witnesses under standard Lean axioms (`squareVertices`, symmetry, depth `1 / 2` at the origin, exterior non-median `(2, 0)`, compact level-`1 / 2` central region, and single-outlier non-breakdown in the unit ball).

**Main definitions**

- `PaperLib.MeasureTheory.Measure.IsHalfspaceSymmetric`: halfspace (angular) symmetry of a Borel measure about a center `m`.
- `PaperLib.MeasureTheory.Measure.IsCentrallySymmetric`: central (point-reflection) symmetry of a Borel measure about `m`.
- `PaperLib.MeasureTheory.Measure.maxHalfspaceDepth`: maximum Tukey halfspace depth attained by a measure `μ`.
- `PaperLib.MeasureTheory.Measure.IsTukeyMedian`: global maximizer of `μ.halfspaceDepth`.
- `PaperLib.MeasureTheory.Measure.squareVertices`: the four unit coordinate vertices `(±1, 0)` and `(0, ±1)` in `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- `PaperLib.MeasureTheory.Measure.IsCentrallySymmetric.isHalfspaceSymmetric`, `PaperLib.MeasureTheory.Measure.IsHalfspaceSymmetric.half_le_halfspaceDepth`, `PaperLib.MeasureTheory.Measure.IsHalfspaceSymmetric.isMaxOn_halfspaceDepth`, `PaperLib.MeasureTheory.Measure.IsCentrallySymmetric.half_le_halfspaceDepth`, `PaperLib.MeasureTheory.Measure.IsCentrallySymmetric.isMaxOn_halfspaceDepth`.
- `PaperLib.MeasureTheory.Measure.isBounded_halfspaceCentralRegion`, `PaperLib.MeasureTheory.Measure.isCompact_halfspaceCentralRegion`.
- `PaperLib.MeasureTheory.Measure.halfspaceDepth_le_maxHalfspaceDepth`, `PaperLib.MeasureTheory.Measure.maxHalfspaceDepth_le_one`, `PaperLib.MeasureTheory.Measure.IsTukeyMedian.halfspaceDepth_eq_maxHalfspaceDepth`, `PaperLib.MeasureTheory.Measure.empiricalMeasureOfFintype_measureReal_halfspace`, `PaperLib.MeasureTheory.Measure.radoCenterpoint_empirical_halfspaceCount_ge`.
- `PaperLib.MeasureTheory.Measure.isProbabilityMeasure_mixture`, `PaperLib.MeasureTheory.Measure.halfspaceDepth_mixture_ge`, `PaperLib.MeasureTheory.Measure.halfspaceDepth_mixture_le`, `PaperLib.MeasureTheory.Measure.donohoGasko_mixture_tukeyMedian_mem_compactRegion`, `PaperLib.MeasureTheory.Measure.donohoGasko_mixture_tukeyMedian_universal_breakdown`, `PaperLib.MeasureTheory.Measure.donohoGasko_mixture_tukeyMedian_symmetric_breakdown`, `PaperLib.MeasureTheory.Measure.mem_convexHull_of_halfspaceDepth_pos`, `PaperLib.MeasureTheory.Measure.donohoGasko_finiteSample_additionBreakdown_mem_convexHull`, `PaperLib.MeasureTheory.Measure.donohoGasko_finiteSample_universal_breakdown`, `PaperLib.MeasureTheory.Measure.donohoGasko_finiteSample_symmetric_breakdown`.
- `PaperLib.MeasureTheory.Measure.isCentrallySymmetric_empiricalMeasure_squareVertices`, `PaperLib.MeasureTheory.Measure.halfspaceDepth_empiricalMeasure_squareVertices_zero`, `PaperLib.MeasureTheory.Measure.isTukeyMedian_empiricalMeasure_squareVertices_zero`, `PaperLib.MeasureTheory.Measure.not_isTukeyMedian_empiricalMeasure_squareVertices_two`, `PaperLib.MeasureTheory.Measure.isCompact_halfspaceCentralRegion_squareVertices_half`, `PaperLib.MeasureTheory.Measure.donohoGasko_squareVertices_singleOutlier_norm_le_one`.

**Literature-linked results**

- *theorem, exact match* — Central symmetry implies halfspace symmetry, and halfspace symmetry implies depth >= 1/2 and center maximality. (3 declarations; Zuo & Serfling 2000)
- *theorem, exact match* — Empirical Rado centerpoint halfspace-count bound. (1 declaration; Rado 1946)
- *theorem, exact match* — Compactness of positive-level halfspace central regions and Donoho-Gasko population mixture and finite-sample addition breakdown bounds for the Tukey median. (8 declarations; Donoho & Gasko 1992)

**Sources**: [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*; [Zuo & Serfling 2000](https://doi.org/10.1214/aos/1016218226), *General notions of statistical depth function*; [Rado 1946](https://doi.org/10.1112/jlms/s1-21.4.291), *A theorem on general measure*


