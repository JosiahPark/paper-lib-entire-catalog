# Bornology Convergence

Area `PaperLib.Topology.BornologyConvergence` of DeepMind's PaperLib: 1 modules, 88 public theorems, 13 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BornologyConvergence` | 88 | Metric Bornological Convergence, Enlargement Stability, and Strong Uniform Continuity |

### Metric Bornological Convergence, Enlargement Stability, and Strong Uniform Continuity

`PaperLib.Topology.BornologyConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BornologyConvergence.lean) · 88 public theorems · 13 definitions · 1,077 lines

This module develops reusable mathematical infrastructure connecting bornologies with metric thickenings, subset convergence along filters, and uniform continuity of partial maps:

1. **Totally bounded bornology (`Bornology.totallyBounded`)**: the bornology on a uniform space `X` whose bounded sets are the totally bounded subsets, refining the metric bornology (`Bornology.totallyBounded_le_metric`) as well as `Bornology.inCompact` and `Bornology.relativelyCompact`, and coinciding with the metric bornology on `ProperSpace`s.
2. **Stability under small enlargement (`Bornology.IsEnlargementStable`)**: bornologies on a pseudometric space in which every bounded set `B` admits some `ζ > 0` whose open thickening `Metric.thickening ζ B` remains bounded. Holds for `⊤`, `BoundedSpace`, the metric bornology `inferInstance`, and `Bornology.inCompact` on locally compact pseudometric spaces, while failing for `Bornology.cofinite` on `ℝ`.
3. **Lower and upper bornological filter convergence (`Bornology.IsLowerFilterLim`, `Bornology.IsUpperFilterLim`, `Bornology.IsFilterLim`)**: bornological convergence of subset families `D_net : Γ → Set X` along a filter `F : Filter Γ`, with monotonicity in both the bornology and the filter, bornology-base reductions (`Bornology.isLowerFilterLim_iff_isBase`, `Bornology.isUpperFilterLim_iff_isBase`), and product-cylinder reductions along `Prod.fst` (`Bornology.isBase_prod_fst_induced`, `Bornology.isLowerFilterLim_induced_fst_iff`, `Bornology.isUpperFilterLim_induced_fst_iff`).
4. **Uniform and strong uniform continuity relative to a bornology (`Bornology.IsUniformContinuousRel`, `Bornology.IsStrongUniformContinuousRel`)**: one-sided thickening equivalence (`Bornology.isStrongUniformContinuousRel_iff_mem_right`), implications from global `UniformContinuous` and from `Bornology.IsEnlargementStable`, continuity of strongly uniformly continuous maps, and a concrete `ℕ × Bool` sharpness witness (`Bornology.VanishingPairs`) exhibiting a continuous map that is uniformly continuous relative to a bornology yet not strongly uniformly continuous (and hence whose bornology is not enlargement-stable).

**Main declarations**

- `Bornology.totallyBounded`, `Bornology.totallyBounded_def`, `Bornology.isBounded_totallyBounded_iff`, `Bornology.boundedSpace_totallyBounded_iff`, `Bornology.isBase_totallyBounded`, `Bornology.totallyBounded_le_metric`.
- `Bornology.IsEnlargementStable`, `Bornology.isEnlargementStable_def`, `Bornology.isEnlargementStable_iff`, `Bornology.IsEnlargementStable.exists_isBounded_thickening`, `Bornology.IsEnlargementStable.isBounded_thickening_of_le`, `Bornology.isEnlargementStable_top`, `Bornology.isEnlargementStable_of_boundedSpace`, `Bornology.isEnlargementStable_metric`, `Bornology.not_isEnlargementStable_cofinite_real`.
- `Bornology.IsLowerFilterLim`, `Bornology.IsUpperFilterLim`, `Bornology.IsFilterLim`, `Bornology.isLowerFilterLim_iff_isBase`, `Bornology.isUpperFilterLim_iff_isBase`, `Bornology.isBase_prod_fst_induced`, `Bornology.isLowerFilterLim_induced_fst_iff`, `Bornology.isUpperFilterLim_induced_fst_iff`.
- `Bornology.IsUniformContinuousRel`, `Bornology.IsStrongUniformContinuousRel`, `Bornology.isStrongUniformContinuousRel_iff_mem_right`, `Bornology.IsStrongUniformContinuousRel.isUniformContinuousRel`, `UniformContinuous.isStrongUniformContinuousRel`, `Bornology.IsEnlargementStable.isStrongUniformContinuousRel`, `Bornology.IsStrongUniformContinuousRel.continuous`.
- `Bornology.VanishingPairs`, `Bornology.vanishingPairsBornology`, `Bornology.vanishingPairsMap`, `Bornology.continuous_vanishingPairsMap`, `Bornology.isUniformContinuousRel_vanishingPairsMap`, `Bornology.not_isStrongUniformContinuousRel_vanishingPairsMap`, `Bornology.not_isEnlargementStable_vanishingPairsBornology`.

**Sources**: [Lechicki, Levi & Spakowski 2004](https://doi.org/10.1016/j.jmaa.2004.04.046), *Bornological convergences*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*


