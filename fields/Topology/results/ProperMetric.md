# Proper Metric

Area `PaperLib.Topology.ProperMetric` of DeepMind's PaperLib: 1 modules, 36 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Vaughan` | 36 | Vaughan's Proper Metric Theorem |

### Vaughan's Proper Metric Theorem

`PaperLib.Topology.ProperMetric.Vaughan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ProperMetric/Vaughan.lean) · 36 public theorems · 4 definitions · 584 lines

Flags: 1 formalization caveat

A metric space is **proper** (`ProperSpace`, also known as satisfying the Heine–Borel property) if every closed metric ball is compact. Every proper metric space is complete, locally compact, Hausdorff, σ-compact, and second countable, yet many familiar locally compact metrizable spaces—such as bounded open intervals `(0, 1)` or proper open subsets of `ℝⁿ` under the restricted Euclidean metric—fail to be proper or even complete in their ambient metric.

**Main declarations**

- `TopologicalSpace.secondCountableTopology_onePoint`, `TopologicalSpace.metrizableSpace_onePoint`, `TopologicalSpace.onePointMetricSpace`, `TopologicalSpace.onePointMetricSpace_toTopologicalSpace`: second countability, Urysohn metrizability, and compatible metric structure on `OnePoint E`.
- `TopologicalSpace.vaughanGauge`, `TopologicalSpace.vaughanGauge_pos`, `TopologicalSpace.continuous_vaughanGauge`, `TopologicalSpace.tendsto_vaughanGauge_cocompact_atTop`: Vaughan's reciprocal distance-to-infinity gauge and its cocompact blow-up.
- `TopologicalSpace.vaughanDist`, `TopologicalSpace.vaughanDist_self`, `TopologicalSpace.vaughanDist_comm`, `TopologicalSpace.vaughanDist_triangle`, `TopologicalSpace.vaughanDist_eq_zero_iff`, `TopologicalSpace.isOpen_iff_vaughanDist`: Vaughan's distance, metric axioms, and topological compatibility.
- `TopologicalSpace.vaughanMetricSpace`, `TopologicalSpace.vaughanMetricSpace_toTopologicalSpace`, `TopologicalSpace.properSpace_vaughanMetricSpace`, `TopologicalSpace.completeSpace_vaughanMetricSpace`, `TopologicalSpace.exists_proper_metricSpace`, `TopologicalSpace.exists_proper_metricSpace_iff`, `TopologicalSpace.exists_proper_metricSpace_iff_of_metrizableSpace`, `TopologicalSpace.exists_proper_metricSpace_iff_locallyCompact_sigmaCompact`: Vaughan's proper `MetricSpace E` (with definitional topological equality) and full existence characterizations.
- `TopologicalSpace.properSpace_vaughanMetricSpace_real`, `TopologicalSpace.exists_proper_metricSpace_real`, `TopologicalSpace.not_properSpace_Ioo_zero_one`, `TopologicalSpace.properSpace_vaughanMetricSpace_Ioo_zero_one`, `TopologicalSpace.exists_proper_metricSpace_Ioo_zero_one`, `TopologicalSpace.not_locallyCompactSpace_rat`, `TopologicalSpace.not_exists_proper_metricSpace_rat`, `TopologicalSpace.not_exists_proper_metricSpace_discrete_cantor`: positive and sharpness witnesses.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Vaughan 1937](https://doi.org/10.1090/s0002-9904-1937-06593-1), *On locally compact metrisable spaces*; [Williamson & Janos 1987](https://doi.org/10.1090/s0002-9939-1987-0891165-x), *Constructing metrics with the Heine-Borel property*


