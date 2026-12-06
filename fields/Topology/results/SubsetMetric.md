# Subset Metric

Area `PaperLib.Topology.SubsetMetric` of DeepMind's PaperLib: 3 modules, 61 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 11 | Matching Reduction, Monotonicity, and Metric Axioms for the Subset Distance |
| `Defs` | 32 | Admissible Subset Weights and the Subset Distance |
| `Metric` | 18 | Subset Metric Spaces, Cardinality Stabilization, and Completeness |

### Matching Reduction, Monotonicity, and Metric Axioms for the Subset Distance

`PaperLib.Topology.SubsetMetric.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SubsetMetric/Basic.lean) · 11 public theorems · 2 definitions · 881 lines

This module proves the core structural lemmas and metric axioms for `Metric.subsetDist`:

- existence of an optimal injection fixing `A ∩ B` pointwise (`Metric.exists_inj_subsetDist_eq_fixing`),
- symmetric-difference reduction `d_S(A, B) = d_S(A \ B, B \ A)` (`Metric.subsetDist_sdiff`),
- single-point insertion monotonicity and subset monotonicity (`Metric.subsetDist_le_insert`, `Metric.subsetDist_mono_right`),
- the triangle inequality on `Finset X` (`Metric.subsetDist_triangle`),
- uniform positivity on nontrivial metric spaces (`Metric.exists_pos_le_of_nontrivial`) and exact zero-distance separation characterizations (`Metric.subsetDist_eq_zero_iff`, `Metric.subsetDist_eq_zero_iff_of_nontrivial`, `Metric.subsetDist_eq_zero_iff_of_nonempty`, `Metric.subsetDist_eq_zero_iff_forall_pos`).

**Main declarations**

- `Metric.exists_inj_subsetDist_eq_fixing`: optimal injection fixing common elements.
- `Metric.subsetDist_sdiff`: reduction to disjoint differences `A \ B` and `B \ A`.
- `Metric.subsetDist_le_insert`, `Metric.subsetDist_mono_right`: insertion and subset monotonicity.
- `Metric.subsetDist_triangle`: triangle inequality for `Metric.subsetDist`.
- `Metric.div_two_le_of_isSubsetWeight`, `Metric.exists_pos_le_of_nontrivial`: positive lower bound `M(x) / 2 ≤ M(y)` on nontrivial spaces.
- `Metric.subsetDist_eq_zero_iff`, `Metric.subsetDist_eq_zero_iff_of_nontrivial`, `Metric.subsetDist_eq_zero_iff_of_nonempty`, `Metric.subsetDist_eq_zero_iff_forall_pos`: point-separation criteria for `Metric.subsetDist`.

**Sources**: [Deza & Deza 2014](https://doi.org/10.1007/978-3-662-44342-2), *Encyclopedia of Distances*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Eiter & Mannila 1997](https://doi.org/10.1007/s002360050075), *Distance measures for point sets and their computation*


### Admissible Subset Weights and the Subset Distance

`PaperLib.Topology.SubsetMetric.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SubsetMetric/Defs.lean) · 32 public theorems · 4 definitions · 414 lines

Flags: 1 formalization caveat

For a pseudometric space `(X, d)` and a real-valued weight function `M : X → ℝ`, this module introduces admissible subset weights (`Metric.IsSubsetWeight`), the injection matching cost `Metric.injSubsetDist`, and the symmetric subset distance `Metric.subsetDist` on `Finset X`.

**Main declarations**

- `Metric.IsSubsetWeight`, `Metric.isSubsetWeight_def`, `Metric.isSubsetWeight_iff`, `Metric.IsSubsetWeight.boundedSpace`, `Metric.isSubsetWeight_const`, `Metric.isSubsetWeight_const_diam`: admissible weight predicate `∀ x y z : X, dist x y ≤ M x ∧ M x ≤ dist x z + M z`, implied boundedness, and constant weights.
- `Metric.supDistWeight`, `Metric.supDistWeight_def`, `Metric.isSubsetWeight_supDistWeight`, `Metric.supDistWeight_le_of_isSubsetWeight`: the pointwise supremum weight `M(x) = sup { dist x y | y : X }` and its pointwise minimality among admissible weights.
- `Metric.injSubsetDist`, `Metric.injSubsetDist_def`, `Metric.injSubsetDist_eq_sdiff`, `Metric.injSubsetDist_const`, `Metric.injSubsetDist_symm_of_card_eq`: injection matching cost `d_χ(A, B)` and its evaluation for constant weights and equal-cardinality bijections.
- `Metric.subsetDist`, `Metric.subsetDist_def`, `Metric.subsetDist_comm`, `Metric.subsetDist_eq_sInf_of_le`, `Metric.exists_inj_subsetDist_eq`, `Metric.subsetDist_nonneg`, `Metric.subsetDist_self`, `Metric.subsetDist_empty_left`, `Metric.subsetDist_empty_right`, `Metric.subsetDist_singleton`: symmetric subset distance `d_S(A, B)` on `Finset X`, attainment by an optimal injection, and basic identities.

**Sources**: [Deza & Deza 2014](https://doi.org/10.1007/978-3-662-44342-2), *Encyclopedia of Distances*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Eiter & Mannila 1997](https://doi.org/10.1007/s002360050075), *Distance measures for point sets and their computation*


### Subset Metric Spaces, Cardinality Stabilization, and Completeness

`PaperLib.Topology.SubsetMetric.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SubsetMetric/Metric.lean) · 18 public theorems · 8 definitions · 745 lines

This module equips `Finset X` with pseudometric and metric structures induced by `Metric.subsetDist`, provides the type synonym `Metric.SubsetSpace` for typeclass inference, proves cardinality stabilization for Cauchy sequences, establishes completeness when the base space is discrete and complete with `∀ y, 0 < M y`, and records concrete non-metric singleton and incompleteness witnesses.

**Main declarations**

- `Metric.subsetPseudoMetricSpace`, `Metric.subsetPseudoMetricSpace_dist_eq`, `Metric.subsetMetricSpace`, `Metric.subsetMetricSpaceOfNontrivial`, `Metric.subsetMetricSpace_dist_eq`: bundled `PseudoMetricSpace` and `MetricSpace` structures on `Finset X`.
- `Metric.SubsetSpace`, `Metric.toSubsetSpace`, `Metric.ofSubsetSpace`, `Metric.SubsetSpace.instPseudoMetricSpace`, `Metric.SubsetSpace.instMetricSpace`, `Metric.SubsetSpace.isometry_singleton`: type synonym carrying `subsetDist` via typeclasses and the isometric singleton embedding `X → SubsetSpace M`.
- `Metric.exists_pos_le_of_forall_pos`, `Metric.eventually_card_eq_of_cauchySeq`, `Metric.eventually_card_eq_of_cauchySeq_of_nontrivial`: uniform positive lower bounds and cardinality stabilization of Cauchy sequences.
- `Metric.completeSpace_subsetMetricSpace_of_discrete`, `Metric.SubsetSpace.instCompleteSpace`: completeness of `Finset X` under `[DiscreteTopology X] [CompleteSpace X]` when `∀ y, 0 < M y`.
- `Metric.unit_zeroWeight_not_definite`, `Metric.supDistWeight_unitInterval`, `Metric.not_completeSpace_subsetMetricSpace_unitInterval`, `Metric.not_completeSpace_subsetMetricSpace_recipNat`: singleton non-definiteness and incompleteness witnesses on `[0, 1]` and `{(n + 1)⁻¹ | n : ℕ}`.

**Sources**: [Deza & Deza 2014](https://doi.org/10.1007/978-3-662-44342-2), *Encyclopedia of Distances*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; Engelking 1989, *General Topology*; [Eiter & Mannila 1997](https://doi.org/10.1007/s002360050075), *Distance measures for point sets and their computation*


