# Hierarchical

Area `PaperLib.Statistics.Hierarchical` of DeepMind's PaperLib: 1 modules, 79 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 79 | Complete-Linkage Hierarchical Clustering, Dendrograms, and Cophenetic Ultrametrics |

### Complete-Linkage Hierarchical Clustering, Dendrograms, and Cophenetic Ultrametrics

`PaperLib.Statistics.Hierarchical.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Hierarchical/Basic.lean) · 79 public theorems · 10 definitions · 1,082 lines

Flags: 2 formalization caveats

Inter-cluster complete-linkage and sum-linkage distances over finite sets, the Lance–Williams maximum recurrence, binary hierarchical dendrogram trees (`ProbabilityTheory.LinkageTree`), complete-linkage trees and cluster diameter bounds, threshold cuts bridging to `ProbabilityTheory.IsClusterPartition`, hierarchical refinement across cut heights, cophenetic distance with its ultrametric triangle inequality and exact cut-cluster equivalence, greedy minimum-linkage pair existence, and concrete finite-point separation witnesses.

**Main declarations**

- `ProbabilityTheory.completeLinkageDist`, `ProbabilityTheory.completeLinkageDist_le_iff`, `ProbabilityTheory.completeLinkageDist_symm`, `ProbabilityTheory.completeLinkageDist_nonneg`, `ProbabilityTheory.completeLinkageDist_union_left`, `ProbabilityTheory.completeLinkageDist_union_right`: complete-linkage inter-cluster distance and the Lance–Williams maximum recurrence.
- `ProbabilityTheory.sumLinkageDist`, `ProbabilityTheory.completeLinkageDist_le_sumLinkageDist`: sum-linkage comparison functional and pointwise domination by sum linkage for nonnegative dissimilarities.
- `ProbabilityTheory.LinkageTree`, `ProbabilityTheory.LinkageTree.leaves`, `ProbabilityTheory.LinkageTree.nodeHeight`, `ProbabilityTheory.LinkageTree.IsDendrogram`, `ProbabilityTheory.LinkageTree.HasCompleteLinkageHeights`, `ProbabilityTheory.LinkageTree.IsCompleteLinkageTree`, `ProbabilityTheory.LinkageTree.IsCompleteLinkageTree.diam_le_nodeHeight`: hierarchical dendrogram trees, complete-linkage merge heights, and the subtree diameter bound.
- `ProbabilityTheory.cutClusters`, `ProbabilityTheory.cutClusters_ne_nil`, `ProbabilityTheory.mem_cutClusters_nonempty`, `ProbabilityTheory.isClusterPartition_cutClusters`, `ProbabilityTheory.mem_cutClusters_diam_le`, `ProbabilityTheory.cutClusters_refinement`: threshold cuts forming valid `ProbabilityTheory.IsClusterPartition` decompositions with bounded cluster diameters and monotone hierarchical refinement.
- `ProbabilityTheory.copheneticDist`, `ProbabilityTheory.copheneticDist_self`, `ProbabilityTheory.copheneticDist_nonneg`, `ProbabilityTheory.copheneticDist_symm`, `ProbabilityTheory.copheneticDist_triangle_max`, `ProbabilityTheory.same_cutCluster_iff_copheneticDist_le`: cophenetic distance, ultrametric triangle inequality on dendrogram leaves, and exact cut-cluster equivalence.
- `ProbabilityTheory.exists_min_completeLinkageDist`, `ProbabilityTheory.exists_min_completeLinkageDist_indexed`, `ProbabilityTheory.exists_fin4_completeLinkageTree`, `ProbabilityTheory.exists_fin3_sumLinkageDist_strict_and_breaks_max`: greedy agglomerative pair existence and concrete separation witnesses.

**Sources**: [Kaufman & Rousseeuw 1990](https://doi.org/10.1002/9780470316801), *Finding Groups in Data*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Johnson 1967](https://doi.org/10.1007/bf02289588), *Hierarchical Clustering Schemes*


