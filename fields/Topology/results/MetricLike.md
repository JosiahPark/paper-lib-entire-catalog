# Metric Like

Area `PaperLib.Topology.MetricLike` of DeepMind's PaperLib: 6 modules, 310 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CStarValued` | 62 | C⋆-Algebra Valued Metric and Partial Metric Spaces |
| `ComplexOrder` | 52 | Coordinatewise Complex Partial Order and Complex Absolute Value |
| `ComplexValued` | 85 | Complex Valued Metric, Partial Metric, and Metric-Like Spaces |
| `PartialHausdorff` | 40 | Partial Hausdorff Metric and Nadler Fixed-Point Theorem |
| `PartialMetric` | 46 | Partial Metrics and Metric-Like Spaces |
| `SymmMetric` | 25 | Matthews Induced Symmetric Metric |

### C⋆-Algebra Valued Metric and Partial Metric Spaces

`PaperLib.Topology.MetricLike.CStarValued` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricLike/CStarValued.lean) · 62 public theorems · 10 definitions · 844 lines

This module develops C⋆-algebra valued metric spaces (Ma, Jiang, and Sun) and C⋆-algebra valued partial metric spaces (Chandok, Kumar, and Park, extending Matthews' partial metric spaces) over arbitrary carriers `X : Type*` and unital C⋆-algebras `A : Type*` equipped with their spectral partial order `[PartialOrder A] [StarOrderedRing A]`:

1. **Order-norm unit characterization and monotonicity**: `le_one_iff_norm_le_one`, `norm_le_norm_of_nonneg_of_le`, and `mul_star_self_le_algebraMap_sq_iff`.
2. **C⋆-algebra valued metric spaces**: `IsCStarMetric`, `ConvergesTo`, `IsCauchySeq`, `IsComplete`, uniqueness of limits, Cauchyness of convergent sequences, joint distance continuity, geometric Cauchy criterion, and scalar embedding of `MetricSpace`.
3. **C⋆-algebra valued partial metric spaces and symmetrization**: `IsCStarPartialMetric`, `symmMetric`, `PartialConvergesTo`, `IsPartialCauchySeq`, `IsPartialComplete`, equivalence of partial Cauchyness and completeness with `symmMetric`, and difference-limit continuity.
4. **Canonical positive-rank partial metric**: `maxOneAddMulStar` on `Set.Icc (0 : ℝ) 1`.

**Main declarations**

- `CStarValuedMetric.le_one_iff_norm_le_one`, `CStarValuedMetric.norm_le_norm_of_nonneg_of_le`, `CStarValuedMetric.mul_star_self_le_algebraMap_sq_iff`.
- `CStarValuedMetric.IsCStarMetric`, `CStarValuedMetric.ConvergesTo`, `CStarValuedMetric.IsCauchySeq`, `CStarValuedMetric.IsComplete`, `CStarValuedMetric.IsCStarMetric.convergesTo_unique`, `CStarValuedMetric.IsCStarMetric.isCauchySeq_of_convergesTo`, `CStarValuedMetric.IsCStarMetric.tendsto_dist_of_convergesTo`, `CStarValuedMetric.IsCStarMetric.isCauchySeq_of_geometric_le`.
- `CStarValuedMetric.IsCStarPartialMetric`, `CStarValuedMetric.symmMetric`, `CStarValuedMetric.PartialConvergesTo`, `CStarValuedMetric.IsPartialCauchySeq`, `CStarValuedMetric.IsPartialComplete`, `CStarValuedMetric.IsCStarPartialMetric.isCStarMetric_symmMetric`, `CStarValuedMetric.isPartialCauchySeq_iff_isCauchySeq_symmMetric`, `CStarValuedMetric.IsCStarPartialMetric.convergesTo_symmMetric_iff`, `CStarValuedMetric.IsCStarPartialMetric.isPartialComplete_iff_isComplete_symmMetric`, `CStarValuedMetric.IsCStarPartialMetric.tendsto_sub_self_left_of_convergesTo_symmMetric`, `CStarValuedMetric.IsCStarPartialMetric.tendsto_sub_self_right_of_convergesTo_symmMetric`.
- `CStarValuedMetric.isCStarMetric_algebraMap_dist`, `CStarValuedMetric.maxOneAddMulStar`, `CStarValuedMetric.isCStarPartialMetric_maxOneAddMulStar`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Ma, Jiang & Sun 2014](https://doi.org/10.1186/1687-1812-2014-206), *C*-algebra-valued metric spaces and related fixed point theorems*; [Matthews 1994](https://doi.org/10.1111/j.1749-6632.1994.tb44144.x), *Partial Metric Topology*


### Coordinatewise Complex Partial Order and Complex Absolute Value

`PaperLib.Topology.MetricLike.ComplexOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricLike/ComplexOrder.lean) · 52 public theorems · 6 definitions · 373 lines

This module defines the Azam–Fisher–Khan coordinatewise partial order $\precsim$ (`ComplexMetric.le`), its strict partial order $\precnsim$ (`ComplexMetric.lt`), the strong positivity relation $\prec$ (`ComplexMetric.strictLt`), the coordinatewise lattice join (`ComplexMetric.sup`), and the coordinatewise complex absolute value $|\cdot|_c$ (`ComplexMetric.abs`) on $\mathbb{C}$.

**Main declarations**

- `ComplexMetric.le`, `ComplexMetric.lt`, `ComplexMetric.strictLt`, `ComplexMetric.IsPositive`, `ComplexMetric.sup`, `ComplexMetric.abs`.
- `ComplexMetric.le_iff_cases`, `ComplexMetric.lt_iff_cases`, `ComplexMetric.sup_le_iff`, `ComplexMetric.strictLt_of_le_of_strictLt`, `ComplexMetric.norm_lt_norm_of_nonneg_of_lt`.
- `ComplexMetric.abs_nonneg`, `ComplexMetric.abs_add_le`, `ComplexMetric.abs_sub_le`, `ComplexMetric.norm_abs_eq`, `ComplexMetric.abs_le_one_add_I_mul_norm`, `ComplexMetric.exists_pos_one_add_I_strictLt`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Azam, Fisher & Khan 2011](https://doi.org/10.1080/01630563.2011.533046), *Common Fixed Point Theorems in Complex Valued Metric Spaces*


### Complex Valued Metric, Partial Metric, and Metric-Like Spaces

`PaperLib.Topology.MetricLike.ComplexValued` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricLike/ComplexValued.lean) · 85 public theorems · 23 definitions · 1,405 lines

Flags: 1 formalization caveat

This module develops complex valued metric spaces (`ComplexMetric.IsComplexMetric`, Azam–Fisher–Khan), complex valued partial metric spaces (`ComplexMetric.IsComplexPartialMetric`), and complex valued metric-like spaces (`ComplexMetric.IsComplexMetricLike`, Hosseini–Mohammadzadeh Karizaki) over arbitrary carriers `X : Type*`.

**Main declarations**

- `ComplexMetric.IsComplexMetric`, `ComplexMetric.IsComplexPartialMetric`, `ComplexMetric.IsComplexMetricLike`, `ComplexMetric.IsComplexMetric.isComplexMetricLike`, `ComplexMetric.IsComplexPartialMetric.isComplexMetricLike`, `ComplexMetric.isComplexMetric_ofReal_dist`, `ComplexMetric.isComplexPartialMetric_ofReal`, `ComplexMetric.isComplexMetricLike_ofReal`.
- `ComplexMetric.ball`, `ComplexMetric.ConvergesTo`, `ComplexMetric.IsCauchySeq`, `ComplexMetric.IsComplexMetricLikeComplete`, `ComplexMetric.IsComplete`, `ComplexMetric.IsWeaklyComplete`, `ComplexMetric.IsComplexMetricLike.convergesTo_iff_tendsto_norm`.
- `ComplexMetric.IsComplexMetric.toCStarMetricSpace`, `ComplexMetric.IsComplexMetric.toCStarMetricSpace_dist`, `ComplexMetric.IsComplexMetric.tendsto_toCStarMetricSpace_iff`, `ComplexMetric.IsComplexMetric.cauchySeq_toCStarMetricSpace_iff`, `ComplexMetric.IsComplexMetric.isComplete_toCStarMetricSpace_iff`.
- `ComplexMetric.QuasiEqual`, `ComplexMetric.CompletelySeparate`, `ComplexMetric.IsComplexMetricLike.not_convergesTo_both_of_completelySeparate`, `ComplexMetric.IsComplexMetricLike.not_quasiEqual_of_completelySeparate`.
- `ComplexMetric.IsClusterPoint`, `ComplexMetric.closure`, `ComplexMetric.IsLimitPoint`, `ComplexMetric.derivedSet`, `ComplexMetric.IsClosedSet`, `ComplexMetric.IsComplexMetricLike.mem_closure_iff_ball_inter_nonempty`, `ComplexMetric.subset_closure`, `ComplexMetric.IsComplexMetricLike.mem_closure_iff_exists_seq_convergesTo`, `ComplexMetric.IsComplexMetricLike.closure_eq_union_derivedSet`, `ComplexMetric.IsComplexMetricLike.isClosedSet_iff_closure_eq`.
- `ComplexMetric.ediam`, `ComplexMetric.IsBoundedSet`, `ComplexMetric.diam`, `ComplexMetric.isBoundedSet_iff_bddAbove`, `ComplexMetric.diam_eq_of_le_of_forall_lt`, `ComplexMetric.phaseNormSumDist`, `ComplexMetric.iMaxNormDist`, `ComplexMetric.onePlusIMaxDist`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Azam, Fisher & Khan 2011](https://doi.org/10.1080/01630563.2011.533046), *Common Fixed Point Theorems in Complex Valued Metric Spaces*; [Matthews 1994](https://doi.org/10.1111/j.1749-6632.1994.tb44144.x), *Partial Metric Topology*; [Amini-Harandi 2012](https://doi.org/10.1186/1687-1812-2012-204), *Metric-like spaces, partial metric spaces and fixed points*


### Partial Hausdorff Metric and Nadler Fixed-Point Theorem

`PaperLib.Topology.MetricLike.PartialHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricLike/PartialHausdorff.lean) · 40 public theorems · 8 definitions · 1,159 lines

Flags: 2 formalization caveats

This module develops the Aydi–Abbas–Vetro partial Hausdorff metric on closed bounded subsets of a partial metric space `(X, p)` (`PaperLib.Metric.IsPartialMetric p`) over an arbitrary carrier `X : Type*`, together with its comparison to the Hausdorff metric of Matthews' induced symmetric metric $p^S$, completeness of the compact hyperspace, and the partial-Hausdorff contraction fixed-point theorem.

**Main declarations**

- `PaperLib.Metric.IsPartialBounded`, `PaperLib.Metric.IsPartialClosed`, `PaperLib.Metric.PartialClosedBoundeds`, `PaperLib.Metric.IsPartialMetric.isPartialBounded_singleton`, `PaperLib.Metric.IsPartialMetric.bddAbove_image_partial_of_isPartialBounded`, `PaperLib.Metric.IsPartialMetric.isPartialBounded_of_isCompact_partialSymm`.
- `PaperLib.Metric.partialPtSetDist`, `PaperLib.Metric.partialExcess`, `PaperLib.Metric.partialHausdorffDist`, `PaperLib.Metric.IsPartialMetric.mem_closure_partialMetricTopology_iff`, `PaperLib.Metric.IsPartialMetric.partialPtSetDist_nonneg`, `PaperLib.Metric.IsPartialMetric.self_le_partialPtSetDist`, `PaperLib.Metric.IsPartialMetric.partialPtSetDist_le_of_mem`, `PaperLib.Metric.IsPartialMetric.le_partialPtSetDist_iff`, `PaperLib.Metric.IsPartialMetric.exists_lt_of_partialPtSetDist_lt`, `PaperLib.Metric.IsPartialMetric.partialPtSetDist_triangle`, `PaperLib.Metric.IsPartialMetric.partialPtSetDist_singleton`.
- `PaperLib.Metric.IsPartialMetric.partialExcess_nonneg`, `PaperLib.Metric.IsPartialMetric.partialExcess_self`, `PaperLib.Metric.IsPartialMetric.partialExcess_self_le`, `PaperLib.Metric.IsPartialMetric.subset_of_partialExcess_eq_zero`, `PaperLib.Metric.IsPartialMetric.subset_of_partialExcess_eq_zero_of_isClosed_partialSymm`, `PaperLib.Metric.IsPartialMetric.partialExcess_triangle`.
- `PaperLib.Metric.IsPartialMetric.partialHausdorffDist_nonneg`, `PaperLib.Metric.IsPartialMetric.partialHausdorffDist_self_le`, `PaperLib.Metric.partialHausdorffDist_symm`, `PaperLib.Metric.IsPartialMetric.partialHausdorffDist_symm`, `PaperLib.Metric.IsPartialMetric.partialHausdorffDist_triangle`, `PaperLib.Metric.IsPartialMetric.eq_of_partialHausdorffDist_eq_zero`, `PaperLib.Metric.IsPartialMetric.eq_of_partialHausdorffDist_eq_zero_of_isClosed_partialSymm`, `PaperLib.Metric.IsPartialMetric.partialHausdorffDist_singleton`, `PaperLib.Metric.IsPartialMetric.partialHausdorffDist_union_le`.
- `PaperLib.Metric.IsPartialMetric.hausdorffDist_partialSymm_le`, `PaperLib.Metric.IsPartialMetric.partialHausdorffDist_le_half_add`, `PaperLib.Metric.IsPartialMetric.exists_tendsto_partialHausdorff_of_cauchy`, `PaperLib.Metric.IsPartialMetric.exists_fixedPt_partialHausdorff_contraction`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Aydi, Abbas & Vetro 2012](https://doi.org/10.1016/j.topol.2012.06.012), *Partial Hausdorff metric and Nadler's fixed point theorem on partial metric spaces*; [Nadler 1969](https://doi.org/10.2140/pjm.1969.30.475), *Multi-valued contraction mappings*; [Matthews 1994](https://doi.org/10.1111/j.1749-6632.1994.tb44144.x), *Partial Metric Topology*


### Partial Metrics and Metric-Like Spaces

`PaperLib.Topology.MetricLike.PartialMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricLike/PartialMetric.lean) · 46 public theorems · 10 definitions · 672 lines

This module develops Matthews partial metric spaces (`PaperLib.Metric.IsPartialMetric`) and Amini-Harandi metric-like spaces (`PaperLib.Metric.IsMetricLike`) over arbitrary carriers `X : Type*`, together with their open balls, sequential convergence, Cauchy sequences, completeness, metric-space bridges, Matthews ball-basis topology, and separation counterexamples.

**Main declarations**

- `PaperLib.Metric.IsPartialMetric`, `PaperLib.Metric.IsMetricLike`, `PaperLib.Metric.IsPartialMetric.isMetricLike`, `PaperLib.Metric.isPartialMetric_dist`, `PaperLib.Metric.isMetricLike_dist`.
- `PaperLib.Metric.metricLikeBall`, `PaperLib.Metric.MetricLikeConvergesTo`, `PaperLib.Metric.IsMetricLikeCauchy`, `PaperLib.Metric.IsMetricLikeComplete`, `PaperLib.Metric.IsMetricLike.convergesTo_iff_ball`, `PaperLib.Metric.metricLikeConvergesTo_dist_iff`, `PaperLib.Metric.isMetricLikeCauchy_dist_iff`, `PaperLib.Metric.isMetricLikeComplete_dist_iff`.
- `PaperLib.Metric.partialMetricTopology`, `PaperLib.Metric.IsPartialMetric.isTopologicalBasis_metricLikeBall`, `PaperLib.Metric.IsPartialMetric.tendsto_partialMetricTopology_iff`.
- `PaperLib.Metric.maxNonneg`, `PaperLib.Metric.isPartialMetric_maxNonneg`, `PaperLib.Metric.exists_lt_self_maxNonneg`, `PaperLib.Metric.shiftedAbsMax`, `PaperLib.Metric.isMetricLike_shiftedAbsMax`, `PaperLib.Metric.not_isPartialMetric_shiftedAbsMax`, `PaperLib.Metric.isPartialMetric_shiftedAbsMax_Iic`, `PaperLib.Metric.isPartialMetric_shiftedAbsMax_Ici`, `PaperLib.Metric.exists_lt_self_shiftedAbsMax`, `PaperLib.Metric.exists_lt_self_shiftedAbsMax_Iic`, `PaperLib.Metric.exists_lt_self_shiftedAbsMax_Ici`, `PaperLib.Metric.finThreeMetricLike`, `PaperLib.Metric.isMetricLike_finThreeMetricLike`, `PaperLib.Metric.not_isTopologicalBasis_metricLikeBall_finThreeMetricLike`, `PaperLib.Metric.not_tendsto_generateFrom_of_metricLikeConvergesTo_finThreeMetricLike`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Matthews 1994](https://doi.org/10.1111/j.1749-6632.1994.tb44144.x), *Partial Metric Topology*; [Amini-Harandi 2012](https://doi.org/10.1186/1687-1812-2012-204), *Metric-like spaces, partial metric spaces and fixed points*; [O'Neill 1996](https://doi.org/10.1111/j.1749-6632.1996.tb49177.x), *Partial Metrics, Valuations, and Domain Theory*; [Banach 1922](https://doi.org/10.4064/fm-3-1-133-181), *Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales*


### Matthews Induced Symmetric Metric

`PaperLib.Topology.MetricLike.SymmMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/MetricLike/SymmMetric.lean) · 25 public theorems · 3 definitions · 506 lines

This module develops Matthews' induced symmetric metric $p^S$ on a partial metric space `(X, p)` (`PaperLib.Metric.IsPartialMetric p`) over an arbitrary carrier `X : Type*`, proving the metric space bridge, sequential convergence equivalence, Cauchy equivalence, completeness equivalence, and canonical real-interval examples.

**Main declarations**

- `PaperLib.Metric.partialSymmDist`, `PaperLib.Metric.partialSymmDist_apply`, `PaperLib.Metric.partialSymmDist_self`, `PaperLib.Metric.partialSymmDist_comm`, `PaperLib.Metric.IsPartialMetric.partialSymmDist_comm`, `PaperLib.Metric.IsPartialMetric.partialSymmDist_nonneg`, `PaperLib.Metric.IsPartialMetric.eq_of_partialSymmDist_eq_zero`, `PaperLib.Metric.IsPartialMetric.partialSymmDist_eq_zero_iff`, `PaperLib.Metric.IsPartialMetric.partialSymmDist_triangle`, `PaperLib.Metric.IsPartialMetric.partialSymmDist_le_two_mul`, `PaperLib.Metric.IsPartialMetric.abs_sub_self_le_partialSymmDist`, `PaperLib.Metric.IsPartialMetric.abs_sub_le_partialSymmDist`.
- `PaperLib.Metric.IsPartialMetric.partialSymmMetricSpace`, `PaperLib.Metric.IsPartialMetric.partialSymmMetricSpace_dist`, `PaperLib.Metric.partialSymmDist_dist`.
- `PaperLib.Metric.IsPartialMetric.tendsto_partialSymm_iff`, `PaperLib.Metric.IsPartialMetric.tendsto_partialMetricTopology_of_tendsto_partialSymm`, `PaperLib.Metric.IsPartialMetric.tendsto_apply_of_tendsto_partialSymm`, `PaperLib.Metric.IsPartialMetric.isMetricLikeCauchy_iff_cauchySeq_partialSymm`, `PaperLib.Metric.IsPartialMetric.isMetricLikeComplete_iff_completeSpace_partialSymm`.
- `PaperLib.Metric.partialSymmDist_maxNonneg`, `PaperLib.Metric.closedIntervalPartialDist`, `PaperLib.Metric.closedIntervalPartialDist_apply`, `PaperLib.Metric.closedIntervalPartialDist_self`, `PaperLib.Metric.isPartialMetric_closedIntervalPartialDist`, `PaperLib.Metric.not_isMetric_closedIntervalPartialDist`, `PaperLib.Metric.partialSymmDist_closedIntervalPartialDist`, `PaperLib.Metric.not_tendsto_partialSymm_of_tendsto_partialMetricTopology_maxNonneg`.

**Sources**: [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Matthews 1994](https://doi.org/10.1111/j.1749-6632.1994.tb44144.x), *Partial Metric Topology*; [O'Neill 1996](https://doi.org/10.1111/j.1749-6632.1996.tb49177.x), *Partial Metrics, Valuations, and Domain Theory*


