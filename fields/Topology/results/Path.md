# Path

Area `PaperLib.Topology.Path` of DeepMind's PaperLib: 18 modules, 760 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Arc` | 70 | Simple Arcs, Endpoint Rigidity, and Open-Interval Extensions |
| `ArcConnected` | 7 | Arc Extraction and Circle-Free Unique Arcs |
| `FirstHit` | 35 | First-Entry and Last-Exit Stopping Parameters and Irreducible Bridges |
| `Lifting` | 80 | Partial Path Lifting, Rectifiable Lifts, Monodromy, and Asymptotic Values |
| `MountainClimbing/Basic` | 6 | Whittaker's Mountain Climbing Theorem (`PaperLib.Topology.Path.MountainClimbing.Basic`) |
| `MountainClimbing/GridWalk` | 12 | Cell-Graph Parity and Path Reparametrization for Mountain Climbing |
| `MountainClimbing/PiecewiseMono` | 17 | Piecewise Strictly Monotone Functions on Compact Intervals |
| `MountainClimbing/Sharpness` | 16 | Mountain Climbing Multi-Bump Profiles and Sharpness Counterexamples |
| `PiecewiseLinear` | 24 | Piecewise Linear Paths and Pointwise Relation Liftings |
| `PlanarArc` | 41 | Planar Jordan Arcs and Disjoint-Arc Mergelyan Approximation |
| `Reparam` | 72 | Relative Functoriality, Subpath–Truncation Reparametrization, and Path Spaces |
| `Separation` | 51 | Path Separation, Punctured Closed Loops, and Topological Crosscuts |
| `SimplicialPath` | 6 | Simplicial Paths in Geometric Simplicial Complexes |
| `Space/Conjugation` | 91 | Path Reversal, Right Concatenation, Monoid Rigidity, and Loop Conjugation |
| `Space/FreeLoop` | 29 | Functoriality and Reversal on the Free Moore Loop Space |
| `Space/Lifting` | 50 | Constructions, Uniqueness Criteria, and Transitivity Obstructions for Moore Lifting Functions |
| `Space/Variation` | 87 | Closed Embeddings, Metric Variation, and Arzelà–Ascoli Compactness on Moore Path Spaces |
| `Variation` | 66 | Total Variation, Constant-Speed Arclength Paths, and Geodesic Optimality |

### Simple Arcs, Endpoint Rigidity, and Open-Interval Extensions

`PaperLib.Topology.Path.Arc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Arc.lean) · 70 public theorems · 6 definitions · 966 lines

A path `γ : Path x y` in a topological space `X` is a *simple arc parametrization* when `γ` is injective on the unit interval `I = [0, 1]`. In a Hausdorff space `X`, compactness of `I` upgrades any injective path to a closed topological embedding onto its range `Set.range γ`, allowing both the unordered pair of endpoints `{x, y}` and the parameter orientation to be recovered intrinsically from the subspace topology of `Set.range γ`.

**Main declarations**

- `Path.source_ne_target_of_injective`, `Path.injective_symm_iff`, `Path.injective_subpath_iff`, `Path.injective_reparam_iff`, `Path.injective_map'_iff`, `Path.injective_map'_of_injOn`, `Path.injective_map_iff_of_injective`, `Path.injective_map_of_injective`: algebraic permanence of path injectivity.
- `Path.isClosedEmbedding_of_injective`, `Path.rangeHomeomorph`, `Path.coe_rangeHomeomorph_apply`, `Path.rangeHomeomorph_symm_apply_coe`: closed embedding and canonical homeomorphism `I ≃ₜ Set.range γ` in Hausdorff spaces.
- `Path.range_sdiff_singleton_eq_union`, `Path.not_isPreconnected_range_sdiff_of_mem_Ioo`, `Path.connectedComponentIn_source_ne_target_of_mem_Ioo`, `Path.isConnected_range_sdiff_source`, `Path.isConnected_range_sdiff_target`, `Path.isPreconnected_range_sdiff_singleton_iff`, `Path.isConnected_range_sdiff_singleton_iff`: cut-point characterization of arc endpoints.
- `Path.mem_endpoints_iff_of_homeomorph_range`, `Path.endpoints_eq_of_range_eq`, `Path.endpoints_eq_or_swap_of_range_eq`, `Path.arcReparamHomeomorph`, `Path.strictMono_arcReparamHomeomorph`, `Path.existsUnique_reparam_of_range_eq`, `Path.reparam_arcReparamHomeomorph`, `Path.homotopic_of_injective_of_range_eq`: topological rigidity of arc endpoints and monotone reparametrizations.
- `TauCeti.Path.eq_or_eq_endpoints_ofContinuousOnIoo`, `TauCeti.Path.injective_ofContinuousOnIoo`, `TauCeti.Path.closureImageIooHomeomorph`, `TauCeti.Path.isJordanCurve_closure_image_Ioo`: arc injectivity and Jordan-curve closures for curves defined on open real intervals.
- `Path.unitArcPath`, `Path.quadArcPath`, `Path.tentLoopPath`, `Path.exists_tentLoop_range_eq_unitArc_endpoints_ne`: nontrivial witnesses and sharpness on `ℝ`.

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*


### Arc Extraction and Circle-Free Unique Arcs

`PaperLib.Topology.Path.ArcConnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/ArcConnected.lean) · 7 public theorems · 1 definitions · 874 lines

In a Hausdorff space `X`, every path `γ : Path x y` between distinct endpoints `x ≠ y` contains a simple arc — an injective path `α : Path x y` with `Set.range α ⊆ Set.range γ` (Mazurkiewicz--Moore / Diestel--Kühn arc extraction). Consequently, any two distinct points in a path-connected subset of a Hausdorff space are joined by an injective path inside that subset.

**Main declarations**

- `Path.exists_injective_of_ne`: every path between distinct points in a Hausdorff space contains an injective path between the same endpoints inside its range.
- `IsPathConnected.exists_injective_path`: any two distinct points in a path-connected subset of a Hausdorff space are joined by an injective path inside that subset.
- `Path.exists_isJordanCurve_of_range_ne`: two injective paths with the same endpoints and distinct ranges in a Hausdorff space contain a Jordan curve in the union of their ranges.
- `Path.range_eq_of_no_isJordanCurve`: uniqueness of arc ranges inside a circle-free subset of a Hausdorff space.
- `Path.arc_to_source_initial_segment_of_no_isJordanCurve`: initial-segment and strict order-reversal rigidity for arcs back to the source inside a circle-free subset.
- `Path.no_isJordanCurve_Icc_and_unique_arc_real`, `Path.exists_distinct_arcs_circle`: nontrivial positive witness on `ℝ` and sharpness witness on `Circle`.

**Sources**: [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*; Engelking 1989, *General Topology*; [Kuratowski 1968](https://doi.org/10.1016/c2013-0-11023-9), *Topology. Vol. II*


### First-Entry and Last-Exit Stopping Parameters and Irreducible Bridges

`PaperLib.Topology.Path.FirstHit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/FirstHit.lean) · 35 public theorems · 3 definitions · 492 lines

Compactness of the unit interval `I = [0, 1]` equips every continuous path `γ : Path x y` in an arbitrary topological space `X` (requiring no separation axioms on `X`) with canonical extremal stopping parameters whenever `γ` meets a closed subset `F ⊆ X`:

1. **First-entry and last-exit parameters (`Path.firstHit`, `Path.lastExit`)**: defined on closed subsets `F` meeting `Set.range γ` and identified with `sInf (γ ⁻¹' F)` and `sSup (γ ⁻¹' F)` in the complete linear order `I`, with attainment, order characterizations, endpoint tests, singleton equality criterion, and exact reversal duality `γ.symm.firstHit = σ (γ.lastExit)`.
2. **Frontier hitting and prefix/suffix avoidance**: when `x ∉ F`, `γ (γ.firstHit hF h) ∈ frontier F` and the prefix subpath `γ.subpath 0 (γ.firstHit hF h)` meets `F` solely at `s = 1`; dually for `y ∉ F` and the suffix subpath `γ.subpath (γ.lastExit hF h) 1`.
3. **Frontier-crossing principle and first exit from an open set**: any path from `closure S` to `closure Sᶜ` meets `frontier S` for an arbitrary subset `S ⊆ X`; for an open set `U` with `x ∈ U` and `y ∉ U`, there is a unique first-exit parameter `t₀ > 0` with `γ t₀ ∈ frontier U`.
4. **Irreducible bridge subpaths between disjoint closed sets**: any path from `A` to `B` for disjoint closed `A, B ⊆ X` admits `a < b` in `I` with `γ a ∈ frontier A`, `γ b ∈ frontier B`, and `γ.subpath a b` strictly avoiding `A ∪ B` on `Set.Ioo (0 : I) 1`.
5. **Sharpness on `ℝ`**: explicit `[1/3, 2/3]` evaluation and non-attainment witness for `(1/2, 1]`.

**Main declarations**

- `Path.firstHit`, `Path.lastExit`, `Path.firstHit_def`, `Path.lastExit_def`: canonical first-entry and last-exit stopping parameters in `I`.
- `Path.firstHit_mem`, `Path.firstHit_le_of_mem`, `Path.notMem_of_lt_firstHit`, `Path.firstHit_eq_iff`, `Path.firstHit_eq_zero_iff`, `Path.firstHit_pos_iff`, `Path.lastExit_mem`, `Path.le_lastExit_of_mem`, `Path.notMem_of_lastExit_lt`, `Path.lastExit_eq_iff`, `Path.lastExit_eq_one_iff`, `Path.lastExit_lt_one_iff`, `Path.firstHit_le_lastExit`, `Path.firstHit_eq_lastExit_iff_subsingleton`, `Path.symm_firstHit`, `Path.symm_lastExit`: stopping-parameter calculus and reversal duality.
- `Path.firstHit_mem_frontier`, `Path.subpath_zero_firstHit_mem_iff`, `Path.lastExit_mem_frontier`, `Path.subpath_lastExit_one_mem_iff`: frontier hitting and prefix/suffix avoidance.
- `Path.exists_mem_frontier_of_mem_closure`, `Path.exists_mem_frontier`, `Path.existsUnique_firstExit_of_isOpen`: frontier-crossing principle and unique open exit.
- `Path.exists_subpath_between_disjoint_isClosed`: irreducible bridge between disjoint closed sets.
- `Path.realUnitPath_firstHit_Icc_third_twoThirds`, `Path.realUnitPath_lastExit_Icc_third_twoThirds`, `Path.realUnitPath_sInf_Ioc_half_one_notMem`: `[Nontrivial ℝ]` calculation and closedness sharpness witnesses.

**Sources**: [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*; Engelking 1989, *General Topology*; [Kuratowski 1968](https://doi.org/10.1016/c2013-0-11023-9), *Topology. Vol. II*; Munkres 2000, *Topology*


### Partial Path Lifting, Rectifiable Lifts, Monodromy, and Asymptotic Values

`PaperLib.Topology.Path.Lifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Lifting.lean) · 80 public theorems · 7 definitions · 1,001 lines

This module develops a general topological and metric theory of partial, closed partial, and full path lifts of real-parameterized curves through arbitrary maps `f : X → Y`, together with uniqueness for locally injective maps into Hausdorff domains, supremum continuation and bounded partial-lift extension for local homeomorphisms, asymptotic paths and asymptotic values, and homotopy monodromy and global injectivity on simply connected codomains.

**Main declarations**

- `IsPartialPathLift`, `IsClosedPartialPathLift`, `IsPathLift`: partial lifts on `[0, t)`, closed partial lifts on `[0, t]`, and full lifts on `[0, 1]`, together with projection, restriction, reversal (`IsPathLift.comp_one_sub`), left-limit gluing (`IsPartialPathLift.isClosedPartialPathLift_update_of_tendsto`), and `TauCeti.IsCurveJoining` bridge (`IsPathLift.isCurveJoining`) APIs.
- `HasPathLiftingProperty`, `HasRectifiablePathLiftingPropertyWith`: global path lifting and quantitative rectifiable path lifting with total variation bound `eVariationOn β (Set.Icc 0 1) ≤ L * eVariationOn α (Set.Icc 0 1)` and endpoint distance bound.
- `IsLocallyInjective.eqOn_of_isPartialPathLift`, `IsLocallyInjective.eqOn_of_isClosedPartialPathLift`, `IsLocallyInjective.eqOn_of_isPathLift`, `IsLocalHomeomorph.eqOn_of_isPartialPathLift`, `IsLocalHomeomorph.eqOn_of_isClosedPartialPathLift`, `IsLocalHomeomorph.eqOn_of_isPathLift`, `IsLocalHomeomorph.eqOn_of_isPathLift_of_map_one_eq`, `IsLocalHomeomorph.eq_of_isPathLift_of_map_one_eq`: uniqueness of lifts via `T2Space.isSeparatedMap` and `IsSeparatedMap.eqOn_of_comp_eqOn`.
- `IsLocalHomeomorph.exists_isClosedPartialPathLift_pos`, `IsLocalHomeomorph.exists_extend_isClosedPartialPathLift`, `IsLocalHomeomorph.exists_isPathLift_of_limit_extension`: local starting lifts, right extensions, and supremum continuation for local homeomorphisms.
- `IsLocalHomeomorph.tendsto_of_isPartialPathLift_of_mapClusterPt`, `IsLocalHomeomorph.tendsto_of_isPartialPathLift_of_isCompact`, `IsLocalHomeomorph.exists_isClosedPartialPathLift_of_subset_closedBall`, `IsLocalHomeomorph.not_subset_closedBall_of_maximal_isPartialPathLift`, `IsLocalHomeomorph.exists_dist_gt_of_maximal_isPartialPathLift`: cluster-point convergence and escape-to-infinity of maximal partial lifts in proper metric spaces.
- `IsAsymptoticPath`, `HasAsymptoticValue`, `IsAsymptoticPath.exists_dist_gt`: asymptotic paths escaping every compact set and their asymptotic values.
- `HasPathLiftingProperty.endpoint_eq_of_homotopic`, `IsLocalHomeomorph.injective_of_simplyConnectedSpace`: homotopy monodromy (via `IsLocalHomeomorph.monodromy_theorem`) and global injectivity of local homeomorphisms with the path lifting property into simply connected spaces.
- Concrete positive and negative witnesses on `ℝ`: `hasPathLiftingProperty_id`, `not_hasPathLiftingProperty_const_real`, `hasRectifiablePathLiftingPropertyWith_id`, `not_hasRectifiablePathLiftingPropertyWith_const_real`, `isAsymptoticPath_inv_one_add_sq`, `hasAsymptoticValue_inv_one_add_sq_zero`, `not_hasAsymptoticValue_id_real`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; Munkres 2000, *Topology*


### Whittaker's Mountain Climbing Theorem (`PaperLib.Topology.Path.MountainClimbing.Basic`)

`PaperLib.Topology.Path.MountainClimbing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/MountainClimbing/Basic.lean) · 6 public theorems · 0 definitions · 1,040 lines

This module proves Whittaker's (1966) two-climber and single-peak mountain climbing theorems for piecewise strictly monotone real functions and nonconstant real-analytic profiles on compact intervals `[a, b]`.

**Main declarations**

- `exists_mountain_climbing_two`, `exists_mountain_climbing_two_strict`: Whittaker's two-function mountain climbing theorem (general and strict-interior versions).
- `exists_mountain_climbing_peak`, `exists_mountain_climbing_peak_strict`, `exists_mountain_climbing_peak_of_analyticOnNhd`, `exists_mountain_climbing_peak_strict_of_analyticOnNhd`: single-peak and real-analytic mountain climbing theorems on `[a, b]`.

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Whittaker 1966](https://doi.org/10.4153/cjm-1966-087-x), *A Mountain-Climbing Problem*; [Homma 1952](https://doi.org/10.2996/kmj/1138843207), *A theorem on continuous functions*; [Keleti 1993](https://doi.org/10.1090/s0002-9939-1993-1123655-1), *The mountain climbers' problem*; [Huneke 1969](https://doi.org/10.1090/s0002-9947-1969-0239013-9), *Mountain climbing*


### Cell-Graph Parity and Path Reparametrization for Mountain Climbing

`PaperLib.Topology.Path.MountainClimbing.GridWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/MountainClimbing/GridWalk.lean) · 12 public theorems · 1 definitions · 760 lines

(`PaperLib.Topology.Path.MountainClimbing.GridWalk`)

**Main declarations**

- `MountainClimbing.finite_preimage_piecewise`
- `MountainClimbing.cell_image_eq_Icc`
- `MountainClimbing.exists_unique_fin_of_strictMono`
- `MountainClimbing.homeomorph_Icc_of_strictMonoOn`
- `MountainClimbing.homeomorph_Icc_of_strictMonoOrAntiOn`
- `MountainClimbing.exists_continuous_reparam_Icc`
- `MountainClimbing.exists_walk_of_endpoints_odd_other_even`
- `MountainClimbing.concat_continuousOn_paths`
- `MountainClimbing.gridDirStep_symm`
- `MountainClimbing.gridCell_pair`
- `MountainClimbing.gridCell_unique`
- `MountainClimbing.gridDegree_eq_card_filter_and_zero`

**Sources**: Munkres 2000, *Topology*; [Whittaker 1966](https://doi.org/10.4153/cjm-1966-087-x), *A Mountain-Climbing Problem*; [Keleti 1993](https://doi.org/10.1090/s0002-9939-1993-1123655-1), *The mountain climbers' problem*


### Piecewise Strictly Monotone Functions on Compact Intervals

`PaperLib.Topology.Path.MountainClimbing.PiecewiseMono` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/MountainClimbing/PiecewiseMono.lean) · 17 public theorems · 1 definitions · 429 lines

(`PaperLib.Topology.Path.MountainClimbing.PiecewiseMono`)

**Main declarations**

- `MountainClimbing.IsPiecewiseStrictMonoOn`, `MountainClimbing.isPiecewiseStrictMonoOn_def`, `MountainClimbing.isPiecewiseStrictMonoOn_iff`: continuous real functions on `[a, b]` (`a < b`) admitting a strictly increasing finite partition on each subinterval of which `f` is strictly monotone or strictly antitone.
- `StrictMonoOn.isPiecewiseStrictMonoOn`, `StrictAntiOn.isPiecewiseStrictMonoOn`, `MountainClimbing.IsPiecewiseStrictMonoOn.lt`, `MountainClimbing.IsPiecewiseStrictMonoOn.le`, `MountainClimbing.IsPiecewiseStrictMonoOn.continuousOn`, `MountainClimbing.IsPiecewiseStrictMonoOn.congr`, `MountainClimbing.IsPiecewiseStrictMonoOn.neg`, `MountainClimbing.IsPiecewiseStrictMonoOn.comp_const_sub`, `MountainClimbing.IsPiecewiseStrictMonoOn.comp_add_sub`, `MountainClimbing.IsPiecewiseStrictMonoOn.trans`, `MountainClimbing.IsPiecewiseStrictMonoOn.mono_Icc`.
- `AnalyticOnNhd.finite_setOf_deriv_eq_zero`, `MountainClimbing.isPiecewiseStrictMonoOn_of_analyticOnNhd`: finiteness of critical points on compact subsets for nonconstant analytic maps on preconnected domains and the resulting piecewise strict monotonicity of nonconstant real-analytic functions.

**Sources**: Munkres 2000, *Topology*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Whittaker 1966](https://doi.org/10.4153/cjm-1966-087-x), *A Mountain-Climbing Problem*; [Keleti 1993](https://doi.org/10.1090/s0002-9939-1993-1123655-1), *The mountain climbers' problem*


### Mountain Climbing Multi-Bump Profiles and Sharpness Counterexamples

`PaperLib.Topology.Path.MountainClimbing.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/MountainClimbing/Sharpness.lean) · 16 public theorems · 3 definitions · 408 lines

Flags: 2 formalization caveats

(`PaperLib.Topology.Path.MountainClimbing.Sharpness`)

**Main declarations**

- `flatShelfMountain`, `flatShelfMountain_def`, `flatShelfMountain_eq_one`, `not_isPiecewiseStrictMonoOn_of_const_on`, `exists_isPiecewiseStrictMonoOn_and_not`
- `multiBumpMountain`, `multiBumpMountain_def`, `multiBumpMountain_apply_le_one`, `multiBumpMountain_apply_one_two`, `multiBumpMountain_apply_two_three`, `multiBumpMountain_apply_gt_three`, `exists_multi_bump_mountain_climbing_strict`
- `exists_analytic_mountain_climbing_strict`
- `twoEqualSummits`, `twoEqualSummits_def`, `twoEqualSummits_apply_le_one`, `twoEqualSummits_apply_one_two`, `twoEqualSummits_apply_two_three`, `twoEqualSummits_apply_gt_three`, `exists_two_equal_summits_obstruction`

**Sources**: Munkres 2000, *Topology*; [Whittaker 1966](https://doi.org/10.4153/cjm-1966-087-x), *A Mountain-Climbing Problem*; [Huneke 1969](https://doi.org/10.1090/s0002-9947-1969-0239013-9), *Mountain climbing*; [Keleti 1993](https://doi.org/10.1090/s0002-9939-1993-1123655-1), *The mountain climbers' problem*


### Piecewise Linear Paths and Pointwise Relation Liftings

`PaperLib.Topology.Path.PiecewiseLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/PiecewiseLinear.lean) · 24 public theorems · 8 definitions · 633 lines

This module develops piecewise linear (PL) functions on the unit interval `I = [0, 1]`, piecewise linear paths in real topological vector spaces and their subsets, and pointwise liftings of binary relations to paths.

**Main declarations**

- `Path.IsPiecewiseLinearOnUnitInterval`, `Path.isPiecewiseLinearOnUnitInterval_def`: piecewise affine interpolation on a finite monotone partition `0 = r_0 ≤ r_1 ≤ … ≤ r_k = 1` of `unitInterval`.
- `Path.IsPiecewiseLinear`, `Path.isPiecewiseLinear_def`: piecewise linear paths in a real topological vector space `E`.
- `Path.IsSubspacePiecewiseLinear`, `Path.isSubspacePiecewiseLinear_def`: paths in a subset `P ⊆ E` whose ambient composition `I → E` is piecewise linear.
- `Path.isPiecewiseLinearOnUnitInterval_const`, `Path.isPiecewiseLinearOnUnitInterval_segment`, `Path.IsPiecewiseLinear.refl`, `Path.IsSubspacePiecewiseLinear.refl`, `Path.IsPiecewiseLinear.symm`, `Path.IsSubspacePiecewiseLinear.symm`, `Path.IsPiecewiseLinear.trans`, `Path.IsSubspacePiecewiseLinear.trans`, `Path.subpath_apply`, `Path.IsPiecewiseLinear.subpath`, `Path.IsSubspacePiecewiseLinear.subpath`: closure of piecewise linear paths under constant paths, affine segments, reversal, concatenation, and subpath restriction.
- `Path.RelLift`, `Path.relLift_def`, `Path.relLift_iff`, `Path.RelLift.refl`, `Path.RelLift.symm`, `Path.RelLift.trans_rel`, `Path.RelLift.trans`, `Path.RelLift.subpath`: pointwise lifting of binary relations to paths and compatibility with path operations.

**Sources**: [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Planar Jordan Arcs and Disjoint-Arc Mergelyan Approximation

`PaperLib.Topology.Path.PlanarArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/PlanarArc.lean) · 41 public theorems · 3 definitions · 640 lines

A subset $K \subseteq \mathbb{C}$ is a *planar Jordan arc* (`Complex.IsJordanArc K`) when it is traced by an injective continuous path $\gamma \colon [0, 1] \to \mathbb{C}$. Compactness of the unit interval and Hausdorffness of $\mathbb{C}$ identify planar Jordan arcs with topological embeddings of $[0, 1]$ and with injective continuous images of arbitrary nondegenerate compact real intervals $[a, b]$ ($a < b$).

**Main declarations**

- `Complex.IsJordanArc`, `Complex.isJordanArc_def`, `Complex.isJordanArc_iff`, `Complex.IsJordanArc.exists_injective_path`, `Complex.IsJordanArc.exists_homeomorph_unitInterval`, `Complex.isJordanArc_iff_nonempty_homeomorph_unitInterval`, `Complex.isJordanArc_of_continuousOn_injOn_Icc`, `Complex.isJordanArc_iff_exists_continuousOn_injOn_Icc`.
- `Complex.IsJordanArc.isCompact`, `Complex.IsJordanArc.isClosed`, `Complex.IsJordanArc.isBounded`, `Complex.IsJordanArc.nonempty`, `Complex.IsJordanArc.ne_empty`, `Complex.not_isJordanArc_empty`, `Complex.IsJordanArc.isPathConnected`, `Complex.IsJordanArc.isConnected`, `Complex.IsJordanArc.image`, `Complex.IsJordanArc.of_image`, `Complex.isJordanArc_image_homeomorph_iff`, `Complex.IsJordanArc.interior_eq_empty`, `Complex.IsJordanArc.isNowhereDense`, `Complex.IsJordanArc.isConnected_compl`, `Complex.IsJordanArc.filledHull_eq_self`.
- `Complex.isConnected_compl_biUnion_of_pairwise_disjoint`, `Complex.isConnected_compl_iUnion_of_pairwise_disjoint`, `Complex.interior_biUnion_eq_empty_of_isJordanArc`, `Complex.interior_iUnion_eq_empty_of_isJordanArc`, `Complex.filledHull_biUnion_eq_self_of_pairwise_disjoint`, `Complex.filledHull_iUnion_eq_self_of_pairwise_disjoint`, `Complex.IsJordanArc.mergelyan_polynomial_approx`, `Complex.mergelyan_polynomial_approx_of_pairwise_disjoint_isJordanArc`, `Complex.mergelyan_polynomial_approx_of_pairwise_disjoint_isJordanArc_iUnion`.
- `Complex.isJordanArc_ofReal_Icc`, `Complex.not_isJordanArc_unitCircle`, `Complex.upperSemicircle`, `Complex.lowerSemicircle`, `Complex.upperSemicircle_def`, `Complex.lowerSemicircle_def`, `Complex.isJordanArc_upperSemicircle`, `Complex.isJordanArc_lowerSemicircle`, `Complex.upperSemicircle_union_lowerSemicircle`, `Complex.not_isConnected_compl_upperSemicircle_union_lowerSemicircle`, `Complex.exists_pair_isJordanArc_not_isConnected_compl`, `Complex.isJordanArc_parallel_segments_witness`.

**Sources**: [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Mergelyan 1954](https://openalex.org/W598081467), *Uniform Approximations to Functions of a Complex Variable*; [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*


### Relative Functoriality, Subpath–Truncation Reparametrization, and Path Spaces

`PaperLib.Topology.Path.Reparam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Reparam.lean) · 72 public theorems · 9 definitions · 864 lines

Flags: 1 formalization caveat

This module develops three foundational aspects of continuous paths in topological and uniform spaces:

1. **Relative functoriality and finite concatenation traces**: `Path.map'` (transporting a path along a map continuous only on its trace, extending `TauCeti.Topology.Path.Map`) commutes with real extensions, constant paths, reversals, binary and finite concatenations (`Path.concat`), endpoint-fixing reparametrizations, affine subpaths (`Path.subpath`), and real truncations (`Path.truncate`, `Path.truncateOfLE`); affine subpaths also commute with binary products, indexed products, and reparametrization composition.
2. **Asymmetric reparametrization equivalence of subpaths and truncations**: the clipped affine map `unitInterval.truncateReparam` exhibits every ordered truncation `γ.truncateOfLE h` (`0 ≤ t₀ ≤ t₁ ≤ 1`) as an explicit monotone endpoint-fixing reparametrization of `γ.subpath t₀ t₁`, yielding range equality `Set.range (γ.truncateOfLE h) = γ '' Set.Icc t₀ t₁` and an explicit relative path homotopy, while for injective `γ` and `t₀ < t₁` a reverse endpoint-fixing reparametrization exists if and only if `t₀ = 0 ∧ t₁ = 1`.
3. **Functorial pushforwards and structural homeomorphisms on path spaces**: bundled continuous pushforwards `ContinuousMap.pathMap` (compatible with `ContinuousMap.loopMap` and uniformly continuous when the underlying map is uniformly continuous), `Homeomorph.pathCongr`, `Path.symmHomeomorph`, `Path.symmUniformEquiv`, `Path.castHomeomorph`, `Path.prodHomeomorph`, and `Path.piHomeomorph`.

**Main declarations**

- `Path.range_map'`, `Path.range_map`, `Path.extend_map'`, `Path.extend_map`, `Path.map'_refl`, `Path.map'_symm`, `Path.map'_trans`, `Path.map'_reparam`, `Path.map'_subpath`, `Path.map'_truncate`, `Path.map'_truncateOfLE`, `Path.map'_id`, `Path.map'_map'`, `Path.map_subpath`, `Path.map_truncate`, `Path.map_truncateOfLE`: relative and global functoriality of path operations.
- `Path.concat_range`, `Path.concat_range_of_neZero`, `Path.subset_concat_range`, `Path.map_concat`, `Path.map'_concat`, `Path.prod_subpath`, `Path.pi_subpath`, `Path.reparam_reparam`, `Path.symm_reparam`: finite concatenation traces and subpath/reparametrization identities.
- `unitInterval.truncateReparam`, `Path.subpath_reparam_truncateReparam`, `Path.subpath_apply_truncateReparam`, `Path.range_truncateOfLE_coe`, `Path.subpathHomotopyTruncateOfLE`, `Path.homotopic_subpath_truncateOfLE`, `Path.exists_reparam_truncateOfLE_eq_subpath_iff`: clipped affine truncation reparametrization and sharp converse obstruction.
- `ContinuousMap.pathMap`, `Path.uniformContinuous_map`, `Homeomorph.pathCongr`, `Path.symmHomeomorph`, `Path.symmUniformEquiv`, `Path.castHomeomorph`, `Path.prodHomeomorph`, `Path.piHomeomorph`: path-space functorial maps and structural homeomorphisms.

**Sources**: Munkres 2000, *Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; Engelking 1989, *General Topology*


### Path Separation, Punctured Closed Loops, and Topological Crosscuts

`PaperLib.Topology.Path.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Separation.lean) · 51 public theorems · 3 definitions · 846 lines

A path `γ : Path x y` in a topological space `X` separates two points `z` and `w` inside an ambient subset `U ⊆ X` (`Path.SeparatesIn γ U z w`, from `TauCeti.Topology.Path.Separation`) when both `z` and `w` belong to the cut set `U \ Set.range γ` and lie in distinct connected components of `U \ Set.range γ`.

**Main definitions**

- `PaperLib.Path.IsCrosscutOf`: topological crosscut predicate for an injective path with endpoints in `frontier U` and interior `(0, 1)` mapped into `U`.
- `PaperLib.Path.verticalSquareCrosscut`: explicit vertical segment `t ↦ (0, 2t - 1)` from `(0, -1)` to `(0, 1)` in `ℝ × ℝ`.

**Main results**

- `PaperLib.Path.separatesIn_iff_of_range_eq`, `PaperLib.Path.separatesIn_reparam`, `PaperLib.Path.separatesIn_cast`: range congruence and parametrization invariance for `Path.SeparatesIn`.
- `PaperLib.Path.SeparatesIn.or_of_mem`, `PaperLib.Path.SeparatesIn.congr_left_of_isPreconnected`, `PaperLib.Path.SeparatesIn.congr_right_of_isPreconnected`, `PaperLib.Path.separatesIn_iff_left_of_isPreconnected`, `PaperLib.Path.separatesIn_iff_right_of_isPreconnected`: co-transitivity and connected transfer.
- `PaperLib.Path.SeparatesIn.mono_set`, `PaperLib.Path.SeparatesIn.mono_range`, `PaperLib.Path.SeparatesIn.trans_left`, `PaperLib.Path.SeparatesIn.trans_right`, `PaperLib.Path.SeparatesIn.of_subpath`: domain shrinking and range monotonicity.
- `PaperLib.Path.SeparatesIn.not_joinedIn`, `PaperLib.Path.SeparatesIn.nonempty_range_inter`, `PaperLib.Path.separatesIn_iff_not_joinedIn`, `PaperLib.Path.separatesIn_iff_forall_path_inter`: path-intersection characterization of separation.
- `PaperLib.Path.mem_Ioo_of_loop_unique`, `PaperLib.Path.isPathConnected_range_sdiff_singleton_of_loop`, `PaperLib.Path.exists_mem_range_ne_of_simple_loop`, `PaperLib.Path.isPathConnected_range_sdiff_singleton_of_simple_loop`: path-connectedness of punctured closed loops.
- `PaperLib.Path.isCrosscutOf_def`, `PaperLib.Path.isCrosscutOf_iff`, `PaperLib.Path.IsCrosscutOf.source_ne_target`, `PaperLib.Path.IsCrosscutOf.range_subset_closure`, `PaperLib.Path.IsCrosscutOf.isConnected_range_inter`, `PaperLib.Path.IsCrosscutOf.range_inter_frontier`, `PaperLib.Path.IsCrosscutOf.range_inter_eq_image_Ioo`, `PaperLib.Path.isCrosscutOf_symm`, `PaperLib.Path.isCrosscutOf_cast`, `PaperLib.Path.IsCrosscutOf.reparam_of_strictMono`, `PaperLib.Path.isCrosscutOf_map_homeomorph`, `PaperLib.Path.IsCrosscutOf.map'`: topological crosscuts of general domains.
- `PaperLib.Path.separatesIn_refl_zero_real`, `PaperLib.Path.isPreconnected_univ_sdiff_singleton_prod`, `PaperLib.Path.not_separatesIn_refl_prod`, `PaperLib.Path.isCrosscutOf_verticalSquareCrosscut`, `PaperLib.Path.separatesIn_verticalSquareCrosscut`: Euclidean witnesses on `ℝ` and `ℝ × ℝ`.

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*


### Simplicial Paths in Geometric Simplicial Complexes

`PaperLib.Topology.Path.SimplicialPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/SimplicialPath.lean) · 6 public theorems · 8 definitions · 640 lines

This module defines simplicial paths `Path.IsSimplicial` in the underlying space `K.space` of a geometric simplicial complex `K` and establishes their closure under constant paths, reversal, concatenation, and subpath restriction.

**Main declarations**

- `Path.IsSimplicial`, `Path.isSimplicial_def`: a path `γ : Path x y` in `K.space` is simplicial if there exists a strictly increasing partition `0 = s 0 < s 1 < … < s k = 1` of `unitInterval` such that `γ` maps each open subinterval `(s i, s (i + 1))` into the algebraic relative interior `Geometry.simplexRelint 𝕜 (τ i)` of a face `τ i ∈ K.faces`.
- `Path.IsSimplicial.refl`, `Path.IsSimplicial.symm`, `Path.IsSimplicial.trans`, `Path.IsSimplicial.subpath`: algebraic closure of simplicial paths under constant paths, path reversal, path concatenation, and subpath restriction.

**Sources**: [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*


### Path Reversal, Right Concatenation, Monoid Rigidity, and Loop Conjugation

`PaperLib.Topology.Path.Space.Conjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Space/Conjugation.lean) · 91 public theorems · 22 definitions · 1,153 lines

Reversal homeomorphisms, right concatenation, prepend--append homotopy bimodule coherence, and change-of-basepoint loop conjugation on unit-interval path spaces, together with reversal topological-monoid anti-automorphisms, conical monoid unit rigidity, equal-duration fiber products, and Moore loop conjugation on stopped Moore path and loop spaces. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Path.append`, `PaperLib.Path.appendHomotopyEquiv`, `PaperLib.Path.conjLoopLeft`, `PaperLib.Path.conjLoopHomotopyEquiv`: right concatenation and change-of-basepoint loop conjugation on unit-interval path spaces.
- `PaperLib.MoorePath.EqualLengthProd`, `PaperLib.MoorePath.equalLengthProdHomeomorph`, `PaperLib.MoorePath.prodHomotopyEquiv`: equal-duration fiber product and product homotopy equivalence on unbased Moore path spaces.
- `PaperLib.MooreLoopSpace.symm`, `PaperLib.MooreLoopSpace.symmHomeomorph`, `PaperLib.MooreLoopSpace.symmMulEquiv`, `PaperLib.MooreLoopSpace.symmContinuousMulEquiv`, `PaperLib.MooreLoopSpace.EqualLengthProd`, `PaperLib.MooreLoopSpace.equalLengthProdHomeomorph`, `PaperLib.MooreLoopSpace.equalLengthProdMulEquiv`, `PaperLib.MooreLoopSpace.equalLengthProdContinuousMulEquiv`, `PaperLib.MooreLoopSpace.prodHomotopyEquiv`: reversal topological-monoid anti-automorphisms and equal-duration fiber-product monoid isomorphisms on based Moore loop spaces.
- `PaperLib.MoorePathBetween.conjLoop`, `PaperLib.MoorePathBetween.conjLoopHomotopyEquiv`: change-of-basepoint conjugation on based Moore loop spaces.

**Main results**

- `PaperLib.Path.symmHomeomorph_refl_path`, `PaperLib.Path.symmHomeomorph_comp_append`, `PaperLib.Path.symmHomeomorph_comp_prepend`, `PaperLib.Path.homotopic_append_comp_append`, `PaperLib.Path.homotopic_append_comp_prepend`, `PaperLib.Path.homotopic_conjLoop_trans`, `PaperLib.Path.conjLoop_real_unit_refl_ne_refl`, `PaperLib.ContinuousMap.loopMap_symm`, `PaperLib.ContinuousMap.loopMap_comp_symmHomeomorph`, `PaperLib.ContinuousMap.loopMap_comp_conjLoop`: duality, homotopy coherence, naturality, and non-strictness witness for unit-interval reversal, appending, and conjugation.
- `PaperLib.MooreLoopSpace.mul_eq_one_iff`, `PaperLib.MooreLoopSpace.isUnit_iff_eq_one`, `PaperLib.MooreLoopSpace.joined_one_mul_symm`, `PaperLib.MooreLoopSpace.joined_one_symm_mul`, `PaperLib.MooreLoopSpace.exists_ne_one_mul_symm_ne_one_joined_real`: conical monoid unit rigidity versus homotopy inverses on based Moore loop spaces.
- `PaperLib.MoorePathBetween.homotopic_conjLoop_mul`, `PaperLib.MoorePathBetween.conjLoop_one_eq_one_iff`: homotopy multiplicativity and strict unit preservation rigidity for Moore loop conjugation.

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Functoriality and Reversal on the Free Moore Loop Space

`PaperLib.Topology.Path.Space.FreeLoop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Space/FreeLoop.lean) · 29 public theorems · 5 definitions · 281 lines

Functorial pushforward `PaperLib.MooreFreeLoopSpace.map` on free Moore loops and on the subspace of contractible free Moore loops `TauCeti.MooreFreeLoopSpace.contractibleLoops`, intertwining with based loop maps and circle normalization, together with involutive free-loop reversal `PaperLib.MooreFreeLoopSpace.symmHomeomorph` and its restriction to contractible free loops. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.MooreFreeLoopSpace.map`, `PaperLib.MooreFreeLoopSpace.mapContractible`: continuous functorial pushforward on free Moore loops and on contractible free Moore loops.
- `PaperLib.MooreFreeLoopSpace.symm`, `PaperLib.MooreFreeLoopSpace.symmHomeomorph`, `PaperLib.MooreFreeLoopSpace.symmContractibleHomeomorph`: orientation-reversal involution and homeomorphisms on free Moore loops and on contractible free Moore loops.

**Main results**

- `PaperLib.MooreFreeLoopSpace.map_id`, `PaperLib.MooreFreeLoopSpace.map_comp`, `PaperLib.MooreFreeLoopSpace.toFreeLoop_map`, `PaperLib.MooreFreeLoopSpace.toCircleMap_map`: functoriality of `PaperLib.MooreFreeLoopSpace.map` and compatibility with based loops and circle normalization.
- `PaperLib.MooreFreeLoopSpace.map_mem_contractibleLoops`, `PaperLib.MooreFreeLoopSpace.mapContractible_id`, `PaperLib.MooreFreeLoopSpace.mapContractible_comp`: invariance and functoriality on contractible free Moore loops.
- `PaperLib.MooreFreeLoopSpace.symm_symm`, `PaperLib.MooreFreeLoopSpace.map_symm`, `PaperLib.MooreFreeLoopSpace.symm_mem_contractibleLoops_iff`, `PaperLib.MooreFreeLoopSpace.exists_symm_ne_self_real`: involutivity, naturality, contractible loop invariance, and nontriviality witness on `ℝ` for free-loop reversal.

**Sources**: [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Constructions, Uniqueness Criteria, and Transitivity Obstructions for Moore Lifting Functions

`PaperLib.Topology.Path.Space.Lifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Space/Lifting.lean) · 50 public theorems · 7 definitions · 890 lines

This module develops categorical constructions, transport naturality, unique path-lifting criteria, and an explicit Euclidean non-transitivity counterexample for `TauCeti.MooreLiftingFunction`: identity, vertical composition, topological base change (`Function.Pullback` / `ContinuousMap.pullbackFst`), and Cartesian products of Moore lifting functions; transitivity permanence and factor reflection; compatibility of `fiberAct` and `transport` along composite lifting functions; `PaperLib.ContinuousMap.HasUniqueMoorePathLift` with automatic transitivity and criteria for injective, locally injective, and covering maps; and the Euclidean quadratic-drift counterexample `PaperLib.MooreLiftingFunction.quadraticDriftLiftingFunction`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.MooreLiftingFunction.id`, `PaperLib.MooreLiftingFunction.comp`, `PaperLib.MooreLiftingFunction.pullback`, `PaperLib.MooreLiftingFunction.prodMap`: identity, composite, base-change, and Cartesian-product Moore lifting functions.
- `PaperLib.ContinuousMap.HasUniqueMoorePathLift`: unique Moore path lifting property for a continuous map.
- `PaperLib.MooreLiftingFunction.quadraticDriftLiftingFunction`: quadratic-drift Moore lifting function for `ContinuousMap.fst : C(ℝ × ℝ, ℝ)`.

**Main results**

- `PaperLib.MooreLiftingFunction.comp_assoc`, `PaperLib.MooreLiftingFunction.id_comp`, `PaperLib.MooreLiftingFunction.comp_id`: strict associativity and unit laws for vertical composition.
- `PaperLib.MooreLiftingFunction.isTransitive_id`, `PaperLib.MooreLiftingFunction.IsTransitive.comp`, `PaperLib.MooreLiftingFunction.IsTransitive.pullback`, `PaperLib.MooreLiftingFunction.IsTransitive.prodMap`, `PaperLib.MooreLiftingFunction.IsTransitive.of_prodMap_left`, `PaperLib.MooreLiftingFunction.IsTransitive.of_prodMap_right`, `PaperLib.MooreLiftingFunction.isTransitive_prodMap_iff`: transitivity permanence and factor reflection.
- `PaperLib.MooreLiftingFunction.id_fiberAct`, `PaperLib.MooreLiftingFunction.id_transport`, `PaperLib.MooreLiftingFunction.apply_comp_fiberAct`, `PaperLib.MooreLiftingFunction.apply_comp_transport`: compatibility of `fiberAct` and `transport` with identity and composite lifting functions.
- `PaperLib.ContinuousMap.HasUniqueMoorePathLift.subsingleton_mooreLiftingFunction`, `PaperLib.MooreLiftingFunction.eq_of_hasUniqueMoorePathLift`, `PaperLib.ContinuousMap.HasUniqueMoorePathLift.isTransitive`, `PaperLib.ContinuousMap.HasUniqueMoorePathLift.of_injective`, `PaperLib.ContinuousMap.hasUniqueMoorePathLift_id`, `PaperLib.ContinuousMap.HasUniqueMoorePathLift.comp`, `PaperLib.ContinuousMap.HasUniqueMoorePathLift.pullback`, `PaperLib.ContinuousMap.HasUniqueMoorePathLift.prodMap`, `PaperLib.ContinuousMap.HasUniqueMoorePathLift.of_isSeparatedMap_of_isLocallyInjective`, `PaperLib.ContinuousMap.HasUniqueMoorePathLift.of_locally_injective`, `PaperLib.IsCoveringMap.hasUniqueMoorePathLift`: uniqueness of lifting functions, automatic transitivity, and topological criteria for unique path lifting.
- `PaperLib.MooreLiftingFunction.quadraticDriftLiftingFunction_ne_fst`, `PaperLib.ContinuousMap.not_hasUniqueMoorePathLift_fst_real`, `PaperLib.MooreLiftingFunction.quadraticDriftLiftingFunction_fiberAct_mul_ne`, `PaperLib.MooreLiftingFunction.not_isTransitive_quadraticDriftLiftingFunction`: Euclidean counterexample to unique Moore path lifting and transitivity.

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Hurewicz 1955](https://doi.org/10.1073/pnas.41.11.956), *On the concept of fiber space*


### Closed Embeddings, Metric Variation, and Arzelà–Ascoli Compactness on Moore Path Spaces

`PaperLib.Topology.Path.Space.Variation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Space/Variation.lean) · 87 public theorems · 5 definitions · 1,099 lines

Point-set separation transfer, Hausdorff closed-subspace embeddings, extended geometric length (`eLength`), bounded-variation calculus, lower semicontinuity, Arzelà–Ascoli compactness, and Euclidean sharpness counterexamples for `TauCeti.MoorePath`, `TauCeti.MooreFreeLoopSpace`, and `TauCeti.MooreLoopSpace`.

**Main definitions**

- `PaperLib.MoorePath.eLength`: extended geometric length `eVariationOn γ (Set.Icc 0 γ.length)` of a stopped Moore path.
- `PaperLib.MooreFreeLoopSpace.eLength`: extended geometric length of a free Moore loop via its underlying Moore path.
- `PaperLib.MooreLoopSpace.eLength`: extended geometric length of a based Moore loop via its underlying Moore path.
- `PaperLib.MoorePath.rampPath`: canonical affine ramp Moore path `t ↦ min (t : ℝ) 1` of duration `1` in `ℝ`.
- `PaperLib.MooreLoopSpace.oscLoop`: oscillatory unit-duration based Moore loops `t ↦ (1 - cos (2π (n + 1) min(t, 1))) / (n + 1)` in `ℝ`.

**Main results**

- **Separation and closed embeddings**: `PaperLib.MoorePath.range_refl`, `PaperLib.MoorePath.isClosedEmbedding_refl`, `PaperLib.MoorePath.t0Space_iff` .. `PaperLib.MoorePath.t3Space_iff`, `PaperLib.MooreFreeLoopSpace.t0Space_iff` .. `PaperLib.MooreFreeLoopSpace.t3Space_iff`, `PaperLib.MooreLoopSpace.instT0Space` .. `PaperLib.MooreLoopSpace.instT3Space`, `PaperLib.MoorePath.range_length_toContinuousMap`, `PaperLib.MoorePath.isClosedEmbedding_length_toContinuousMap`, `PaperLib.MooreFreeLoopSpace.range_toMoorePath`, `PaperLib.MooreFreeLoopSpace.isClosedEmbedding_toMoorePath`, `PaperLib.MooreLoopSpace.range_toMoorePath`, `PaperLib.MooreLoopSpace.isClosedEmbedding_toFreeLoop`, `PaperLib.MooreLoopSpace.isClosedEmbedding_toMoorePath`.
- **Extended geometric length calculus**: `PaperLib.MoorePath.truncate_truncate`, `PaperLib.MoorePath.drop_drop`, `PaperLib.MoorePath.eVariationOn_Icc_of_length_le`, `PaperLib.MoorePath.eVariationOn_univ`, `PaperLib.MoorePath.eLength_refl`, `PaperLib.MoorePath.eLength_constOfLength`, `PaperLib.MoorePath.edist_apply_le_eLength`, `PaperLib.MoorePath.edist_source_target_le_eLength`, `PaperLib.MoorePath.eLength_eq_zero_iff`, `PaperLib.MoorePath.eLength_eq_zero_iff_eq_constOfLength`, `PaperLib.MoorePath.eLength_trans`, `PaperLib.MoorePath.eLength_symm`, `PaperLib.MoorePath.eLength_rescale`, `PaperLib.MoorePath.eLength_rescale_zero`, `PaperLib.MoorePath.eVariationOn_toUnitPath_univ`, `PaperLib.MoorePath.eLength_ofUnitPath`, `PaperLib.MoorePath.eLength_truncate_add_eLength_drop`, `PaperLib.MoorePath.monotone_eLength_truncate`, `PaperLib.MoorePath.antitone_eLength_drop`, `PaperLib.LipschitzWith.eLength_map_le`, `PaperLib.LipschitzWith.eLength_le`, `PaperLib.Isometry.eLength_map`, `PaperLib.MooreFreeLoopSpace.eLength_toMoorePath`, `PaperLib.MooreFreeLoopSpace.eLength_const`, `PaperLib.MooreLoopSpace.eLength_toMoorePath`, `PaperLib.MooreLoopSpace.eLength_toFreeLoop`, `PaperLib.MooreLoopSpace.eLength_one`, `PaperLib.MooreLoopSpace.eLength_constOfLength`, `PaperLib.MooreLoopSpace.eLength_mul`.
- **Semicontinuity, closed loci, and Arzelà–Ascoli compactness**: `PaperLib.MoorePath.lowerSemicontinuous_eLength`, `PaperLib.MooreFreeLoopSpace.lowerSemicontinuous_eLength`, `PaperLib.MooreLoopSpace.lowerSemicontinuous_eLength`, `PaperLib.MoorePath.isClosed_setOf_eLength_le`, `PaperLib.MooreFreeLoopSpace.isClosed_setOf_eLength_le`, `PaperLib.MooreLoopSpace.isClosed_setOf_eLength_le`, `PaperLib.MoorePath.isClosed_setOf_lipschitzWith`, `PaperLib.MooreFreeLoopSpace.isClosed_setOf_lipschitzWith`, `PaperLib.MooreLoopSpace.isClosed_setOf_lipschitzWith`, `PaperLib.MoorePath.isCompact_setOf_source_mem_and_length_le_and_lipschitzWith`, `PaperLib.MooreFreeLoopSpace.isCompact_setOf_basepoint_mem_and_length_le_and_lipschitzWith`, `PaperLib.MooreLoopSpace.isCompact_setOf_length_le_and_lipschitzWith`.
- **Unit-speed comparison and sharpness counterexamples on `ℝ`**: `PaperLib.MoorePath.lipschitzWith_one_of_hasUnitSpeedOn`, `PaperLib.MoorePath.eLength_of_hasUnitSpeedOn`, `PaperLib.MoorePath.lipschitzWith_rampPath`, `PaperLib.MoorePath.eLength_rampPath`, `PaperLib.MooreLoopSpace.tendsto_oscLoop`, `PaperLib.MooreLoopSpace.four_le_eLength_oscLoop`, `PaperLib.MooreLoopSpace.not_upperSemicontinuous_eLength`, `PaperLib.MooreLoopSpace.not_continuous_eLength`, `PaperLib.MooreLoopSpace.not_isClosed_setOf_length_le_eLength`, `PaperLib.MooreFreeLoopSpace.not_upperSemicontinuous_eLength`, `PaperLib.MooreFreeLoopSpace.not_continuous_eLength`, `PaperLib.MooreFreeLoopSpace.not_isClosed_setOf_length_le_eLength`, `PaperLib.MoorePath.not_upperSemicontinuous_eLength`, `PaperLib.MoorePath.not_continuous_eLength`, `PaperLib.MoorePath.not_isClosed_setOf_length_le_eLength`, `PaperLib.MooreLoopSpace.not_isCompact_setOf_lipschitzWith_zero`, `PaperLib.MoorePath.not_isCompact_univ_source_length_le_zero_lipschitzWith_zero`, `PaperLib.MooreLoopSpace.not_isCompact_setOf_length_le_one_and_mem_Icc`.

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Ambrosio & Tilli 2004](https://doi.org/10.1093/oso/9780198529385.001.0001), *Topics on Analysis in Metric Spaces*; Engelking 1989, *General Topology*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Total Variation, Constant-Speed Arclength Paths, and Geodesic Optimality

`PaperLib.Topology.Path.Variation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Path/Variation.lean) · 66 public theorems · 7 definitions · 930 lines

Flags: 2 formalization caveats

This module develops lower bounds, zero-variation rigidity, real-truncation monotonicity, and Lipschitz/isometric functoriality for the total variation `eVariationOn γ Set.univ` of bundled paths `γ : Path x y`, constructs the canonical bundled constant-speed arclength path `Path.constantSpeed` and normalized arclength reparametrization `Path.normalizedArclength` of a rectifiable path in a metric space together with the canonical endpoint-fixing homotopy `Path.constantSpeedHomotopy`, characterizes when `Path.constantSpeed` lies in `TauCeti.geodesicPaths X` via variational optimality `eVariationOn γ Set.univ = edist x y`, and exhibits concrete rectifiable geodesic, folded non-geodesic, and unrectifiable loop witnesses on `ℝ`.

**Main declarations**

- `Path.edist_le_eVariationOn`, `Path.edist_apply_le_eVariationOn_subpath`, `Path.dist_le_toReal_eVariationOn`, `Path.eVariationOn_eq_zero_iff`, `Path.eVariationOn_loop_eq_zero_iff`: endpoint lower bounds and zero-variation rigidity.
- `Path.eVariationOn_truncateOfLE`, `Path.eVariationOn_truncate_of_le`, `Path.eVariationOn_truncate_le`, `Path.eVariationOn_map'_le_of_lipschitzOnWith`, `Path.eVariationOn_map_isometry`, `LipschitzWith.eVariationOn_path_le`: truncation monotonicity and Lipschitz/isometric functoriality.
- `Path.arclengthProgress`, `Path.constantSpeed`, `Path.normalizedArclength`, `Path.constantSpeedHomotopy`: cumulative arclength, bundled constant-speed arclength path, normalized arclength reparametrization, and canonical endpoint-fixing homotopy.
- `Path.lipschitzWith_constantSpeed`, `Path.dist_constantSpeed_le`, `Path.eVariationOn_constantSpeed_Icc`, `Path.constantSpeed_reparam_normalizedArclength`, `Path.range_constantSpeed`, `Path.constantSpeed_homotopic`: constant-speed reparametrization API.
- `Path.constantSpeed_mem_geodesicPaths_iff`, `Path.constantSpeed_mem_geodesicPaths_iff_toReal`: variational optimality characterization of geodesic paths in `TauCeti.geodesicPaths X`.
- `Path.quadraticPath`, `Path.foldedSegmentLoop`, `Path.dampedOscillationLoop`: concrete rectifiable minimal, rectifiable non-minimal, and unrectifiable continuous paths on `ℝ`.

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Ambrosio & Tilli 2004](https://doi.org/10.1093/oso/9780198529385.001.0001), *Topics on Analysis in Metric Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*


