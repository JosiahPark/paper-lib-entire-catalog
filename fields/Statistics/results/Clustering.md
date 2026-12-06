# Clustering

Area `PaperLib.Statistics.Clustering` of DeepMind's PaperLib: 12 modules, 606 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryMixtureEM` | 30 | Symmetric Two-Component Bernoulli Product Mixtures and Population EM |
| `CompetitiveRatio` | 10 | Competitive Expectation Analysis for Directed Quasi-Metric $k$-Means++ |
| `CompleteLinkage` | 43 | Threshold-Cut Complete-Linkage Clustering, Merge Monotonicity, and Partition Recovery |
| `DBSCAN` | 64 | DBSCAN Density-Based Clustering and Single-Linkage Equivalence |
| `GeneralizedVoronoi` | 100 | Generalized Centroidal Voronoi Tessellations, Lloyd Descent, and Min–Expectation Interchange |
| `KMeans` | 53 | $K$-Means Clustering, Pythagorean Centroid Optimality, and Classification Accuracy |
| `LloydSeeding` | 66 | Directed Quasi-Metrics, Tie-Preserving Lloyd Iteration, and $k$-Means++ Seeding |
| `MisclassificationError` | 35 | Permutation-Invariant Clustering Misclassification Error |
| `PartitionObjectives` | 56 | Finite Clustering Partition Objectives and Metric-Graph Correspondences |
| `SingleLinkage` | 75 | Single-Linkage Hierarchical Clustering, Minimax Ultrametric Duality, and Dendrogram Gaps |
| `Standardization` | 60 | Empirical Feature Centering and $\ell_2$ Standardization |
| `VoronoiFilter` | 14 | Local Constancy, Differentiation, and Average-Rate Aggregation for Finite Voronoi Filters |

### Symmetric Two-Component Bernoulli Product Mixtures and Population EM

`PaperLib.Statistics.Clustering.BinaryMixtureEM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/BinaryMixtureEM.lean) · 30 public theorems · 7 definitions · 700 lines

Flags: 1 formalization caveat

Population theory for symmetric two-component Bernoulli product mixtures over arbitrary finite index types `{ι : Type*} [Fintype ι]`, modeling conditionally independent binary observations under a balanced binary latent class variable (the homogeneous-observer Dawid–Skene model). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Statistics.binaryMixturePosProb`, `Statistics.binaryMixtureNegProb`: positive-class and negative-class conditional product weights over `{ι : Type*} [Fintype ι]`.
- `Statistics.binaryMixtureProb`: symmetric two-component Bernoulli product mixture probability mass function `(binaryMixturePosProb x r + binaryMixtureNegProb x r) / 2`.
- `Statistics.binaryMixturePosteriorNeg`: posterior negative-class responsibility given an observation vector `r : ι → Bool`.
- `Statistics.binaryMixtureEM`, `Statistics.binaryMixtureEMDrift`: population expectation–maximization update operator and mean-field drift `binaryMixtureEM π x - x`.
- `Statistics.BinaryMixtureEMEquilibriumConjecture`: canonical open equilibrium classification conjecture on `Fin n` (`3 ≤ n`) asserting that the only interior fixed points of `binaryMixtureEM π` are `π`, `1 - π`, and `(1 / 2, ..., 1 / 2)`.

**Main results**

- `Statistics.binaryMixtureProb_compl_param`, `Statistics.binaryMixtureProb_compl_obs`, `Statistics.binaryMixtureProb_nonneg`, `Statistics.binaryMixtureProb_pos`, `Statistics.sum_binaryMixtureProb_eq_one`, `Statistics.sum_binaryMixtureProb_pair`: label-flip and observation-flip symmetries, positivity, normalization, and pairwise marginals.
- `Statistics.binaryMixtureProb_eq_iff`: identifiability up to global label flip `x = π` or `x = 1 - π` whenever `3 ≤ Fintype.card ι` and `∀ i, π i ≠ 1 / 2`.
- `Statistics.ite_binaryMixturePosteriorNeg_eq`, `Statistics.binaryMixtureEM_eq_sum_likelihoodFactor`: `±1` likelihood-difference representation for `x ∈ (0, 1)^ι`.
- `Statistics.binaryMixtureEM_mem_Ioo`, `Statistics.binaryMixtureEMDrift_eq_zero_iff`, `Statistics.binaryMixtureEM_congr_prob`, `Statistics.binaryMixtureEM_self`, `Statistics.binaryMixtureEM_compl`, `Statistics.binaryMixtureEM_const_half`: interior invariance of `(0, 1)^ι` and universal fixed points `π`, `1 - π`, and `(1 / 2, ..., 1 / 2)`.
- `Statistics.exists_extra_fixedPoint_fin_two`, `Statistics.exists_extra_fixedPoint_when_two_coords_eq_half`: sharpness counterexamples on `Fin 2` and on `Fin 3` with two coordinates equal to `1 / 2`.
- `Statistics.binaryMixtureEM_comp_equiv`, `Statistics.BinaryMixtureEMEquilibriumConjecture.eq_of_fintype`, `Statistics.BinaryMixtureEMEquilibriumConjecture.fixedPointSet_eq`: bijection equivariance and universe-polymorphic transfer of `Statistics.BinaryMixtureEMEquilibriumConjecture` to arbitrary `[Fintype ι] [DecidableEq ι]`.

**Sources**: [Dawid & Skene 1979](https://doi.org/10.2307/2346806), *Maximum Likelihood Estimation of Observer Error-Rates Using the EM Algorithm*; [Dempster, Laird & Rubin 1977](https://doi.org/10.1111/j.2517-6161.1977.tb01600.x), *Maximum Likelihood from Incomplete Data Via the EM Algorithm*; [Zhang, Chen, Zhou & Jordan 2014](https://doi.org/10.48550/arxiv.1406.3824), *Spectral Methods meet EM: A Provably Optimal Algorithm for Crowdsourcing*


### Competitive Expectation Analysis for Directed Quasi-Metric $k$-Means++

`PaperLib.Statistics.Clustering.CompetitiveRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/CompetitiveRatio.lean) · 10 public theorems · 5 definitions · 989 lines

This module extends the Arthur–Vassilvitskii $k$-means++ competitive expectation analysis to directed quasi-metric spaces of skewness `σ ≥ 1`, establishing the `2 * (1 + σ) * (2 + Real.log k)` competitive expectation guarantee for $k$-means++ seeding (`ProbabilityTheory.kmeansPPCentersPMF`) and fixed-point Lloyd termination (`ProbabilityTheory.lloydRun`), together with concrete finite examples of asymmetry, triangle-inequality failure, strict Lloyd descent and tie preservation, and Markov recovery.

**Main results**

- `ProbabilityTheory.one_add_harmonic_le_two_add_log`: harmonic envelope bound `1 + harmonic m ≤ 2 + Real.log (m + 1)`.
- `ProbabilityTheory.pmfFinsetExpectation_kmeansPPCentersPMF_le_succ`, `ProbabilityTheory.pmfFinsetExpectation_kmeansPPCentersPMF_le`, `ProbabilityTheory.pmfExpectation_kmeansPPCentersPMF_le_succ`, `ProbabilityTheory.pmfExpectation_kmeansPPCentersPMF_le`: $O(\log k)$ competitive expectation bounds for `kmeansPPCentersPMF` under `IsDirectedQuasiMetric d σ`.
- `ProbabilityTheory.expected_lloydRun_kmeansPPCentersPMF_le`: end-to-end competitive expectation bound after running `lloydRun` to a fixed point from $k$-means++ initialization.
- `ProbabilityTheory.exists_nontrivial_directedQuasiMetric_skew_two`, `ProbabilityTheory.exists_sq_dist_not_directedQuasiMetric`, `ProbabilityTheory.exists_nontrivial_lloydRun_strict_and_tie`, `ProbabilityTheory.exists_nontrivial_kmeansPP_and_markov_witness`: finite sharpness and non-vacuity witnesses for directed quasi-metrics, Lloyd iteration, $k$-means++, and Markov recovery.

**Sources**: [Arthur & Vassilvitskii 2007](https://zbmath.org/?q=an:1302.68273), *k-means++: the advantages of careful seeding*; [Nielsen & Nock 2017](https://doi.org/10.1109/lsp.2017.2712195), *Generalizing Skew Jensen Divergences and Bregman Divergences With Comparative Convexity*


### Threshold-Cut Complete-Linkage Clustering, Merge Monotonicity, and Partition Recovery

`PaperLib.Statistics.Clustering.CompleteLinkage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/CompleteLinkage.lean) · 43 public theorems · 6 definitions · 729 lines

Agglomerative threshold-cut complete-linkage clustering on finite observation sets equipped with a real-valued dissimilarity `d : ι → ι → ℝ`, built atop `ProbabilityTheory.completeLinkageDist` and `ProbabilityTheory.exists_min_completeLinkageDist` from `PaperLib.Statistics.Hierarchical.Basic`. This module develops localized `completeLinkageDist` extensions (`lt_completeLinkageDist_iff`, monotonicity, and the Lance–Williams linear-absolute parameterization), closest-pair merge operators and dendrogram merge-height monotonicity, canonical threshold-cut clustering (`completeLinkThresholdPartition`), and tie-breaking-independent exact partition recovery under separated within/between-cluster dissimilarities.

**Main definitions**

- `ProbabilityTheory.IsClosestCompleteLinkPair`: predicate asserting that an ordered pair of distinct clusters attains the minimum complete-linkage dissimilarity in a cluster family.
- `ProbabilityTheory.mergeClusterPair`: agglomerative merge operator replacing two clusters by their union.
- `ProbabilityTheory.singletonPartition`: initial discrete singleton partition of a finite set.
- `ProbabilityTheory.completeLinkStep`: single thresholded complete-linkage agglomerative merge step at cutoff `α`.
- `ProbabilityTheory.completeLinkThresholdPartition`: canonical threshold-cut complete-linkage partition obtained by iterating `completeLinkStep` to termination.
- `ProbabilityTheory.CompleteLinkThresholdReachable`: nondeterministic reachability along valid thresholded complete-linkage merge steps across arbitrary tie-breaking choices.

**Main results**

- `ProbabilityTheory.lt_completeLinkageDist_iff`, `ProbabilityTheory.completeLinkageDist_nonneg_of_mem`, `ProbabilityTheory.completeLinkageDist_symm_of_mem`, `ProbabilityTheory.completeLinkageDist_mono`, `ProbabilityTheory.completeLinkageDist_eq_lanceWilliams`: strict threshold, localized nonnegativity and symmetry, inclusion monotonicity, and Lance–Williams linear-absolute parameterization for `ProbabilityTheory.completeLinkageDist`.
- `ProbabilityTheory.isClusterPartition_mergeClusterPair`, `ProbabilityTheory.card_mergeClusterPair`, `ProbabilityTheory.completeLinkageDist_le_of_mem_mergeClusterPair`, `ProbabilityTheory.completeLinkageDist_le_of_mergeClusterPair_closest`: partition preservation, cardinality decrement, and dendrogram merge-height monotonicity (absence of inversions).
- `ProbabilityTheory.isClusterPartition_completeLinkThresholdPartition`, `ProbabilityTheory.nonempty_of_mem_completeLinkThresholdPartition`, `ProbabilityTheory.lt_completeLinkageDist_of_mem_completeLinkThresholdPartition`, `ProbabilityTheory.le_of_mem_completeLinkThresholdPartition`: partition, cut-termination, and within-cluster diameter compactness guarantees for `completeLinkThresholdPartition`.
- `ProbabilityTheory.eq_of_separated_of_refines`, `ProbabilityTheory.eq_of_completeLinkThresholdReachable_of_separated`, `ProbabilityTheory.completeLinkThresholdPartition_eq_of_separated`, `ProbabilityTheory.completeLinkThresholdPartition_eq_singletonPartition`, `ProbabilityTheory.completeLinkThresholdPartition_eq_singleton_self`: tie-breaking-independent exact partition recovery and discrete/merged boundary regimes.

**Sources**: [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Jardine & Sibson 1974](https://doi.org/10.2307/3151168), *Mathematical Taxonomy*; [Kaufman & Rousseeuw 1990](https://doi.org/10.1002/9780470316801), *Finding Groups in Data*


### DBSCAN Density-Based Clustering and Single-Linkage Equivalence

`PaperLib.Statistics.Clustering.DBSCAN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/DBSCAN.lean) · 64 public theorems · 8 definitions · 676 lines

Density-based spatial clustering of applications with noise (DBSCAN) on finite indexed families `x : ι → E` in a pseudometric space `(E, dist)` with radius parameter `ε : ℝ` and core-point threshold `minPts : ℕ`. Under standard Lean axioms, this module formalizes closed `ε`-neighborhoods, core points, direct density-reachability, density-reachability, density-connectivity, DBSCAN clusters and noise sets, monotonicity in `(ε, minPts)`, the Ester–Kriegel–Sander–Xu maximality and density-connectivity characterization of DBSCAN clusters, exact equivalence with single-linkage threshold clustering at `minPts = 1` and `0 ≤ ε`, and a planar Euclidean separation theorem exhibiting core points and nonempty noise at `minPts = 2`.

**Main definitions**

- `PaperLib.ProbabilityTheory.dbscanEpsBall`, `PaperLib.ProbabilityTheory.IsDbscanCore`: closed `ε`-neighborhoods and core-point predicate `minPts ≤ (dbscanEpsBall x ε i).card`.
- `PaperLib.ProbabilityTheory.DbscanDirectReachable`, `PaperLib.ProbabilityTheory.DbscanReachable`, `PaperLib.ProbabilityTheory.DbscanDensityConnected`: direct density-reachability, its reflexive-transitive closure, and symmetric density-connectivity through a common ancestor.
- `PaperLib.ProbabilityTheory.dbscanCluster`, `PaperLib.ProbabilityTheory.dbscanClusters`, `PaperLib.ProbabilityTheory.dbscanNoise`: core-generated DBSCAN clusters, cluster collection, and noise complement.

**Main results**

- `PaperLib.ProbabilityTheory.DbscanReachable.symm_of_isDbscanCore`, `PaperLib.ProbabilityTheory.dbscanDensityConnected_iff_dbscanReachable_of_isDbscanCore`: symmetry of reachability between core points and equivalence with density-connectivity from a core seed.
- `PaperLib.ProbabilityTheory.dbscanCluster_eq_of_isDbscanCore_mem`, `PaperLib.ProbabilityTheory.mem_dbscanClusters_iff`: Ester–Kriegel–Sander–Xu cluster characterization via reachability maximality, pairwise density-connectivity, and core-point containment.
- `PaperLib.ProbabilityTheory.mem_dbscanNoise_iff_not_reachable`, `PaperLib.ProbabilityTheory.dbscanNoise_disjoint_biUnion_dbscanClusters`, `PaperLib.ProbabilityTheory.dbscanNoise_union_biUnion_dbscanClusters`: noise characterization and partition decomposition of the index space.
- `PaperLib.ProbabilityTheory.dbscanClusters_one_eq_singleLinkPartition`, `PaperLib.ProbabilityTheory.isClusterPartition_dbscanClusters_one`, `PaperLib.ProbabilityTheory.exists_dbscan_enumeration`, `PaperLib.ProbabilityTheory.card_dbscanClusters_one_pos_and_le`: equivalence with single-linkage partitions at `minPts = 1` and `0 ≤ ε`, canonical block enumeration, and cluster count bounds.
- `PaperLib.ProbabilityTheory.exists_dbscan_minPts_two_core_and_noise`: Euclidean plane separation theorem exhibiting core points and nonempty noise at `minPts = 2`.

**Sources**: [Hahsler, Piekenbrock & Doran 2019](https://doi.org/10.18637/jss.v091.i01), *dbscan: Fast Density-Based Clustering with R*; [Everitt, Landau & Leese 1974](https://openalex.org/W2612166593), *Cluster Analysis*; [Carlsson & Mémoli 2010](https://openalex.org/W2165879774), *Characterization, Stability and Convergence of Hierarchical Clustering Methods*


### Generalized Centroidal Voronoi Tessellations, Lloyd Descent, and Min–Expectation Interchange

`PaperLib.Statistics.Clustering.GeneralizedVoronoi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/GeneralizedVoronoi.lean) · 100 public theorems · 21 definitions · 1,004 lines

Generalized Voronoi tessellations (gVT) and generalized centroidal Voronoi tessellations (gCVT) for arbitrary dissimilarity functionals `loss : U → G → ℝ` separating the data space `U` from the generator space `G` (generalizing Euclidean $K$-means and subspace/projection clustering). Built on `ProbabilityTheory.IsClusterPartition` and `ProbabilityTheory.voronoiCluster` from `PaperLib.Statistics.Clustering.KMeans` together with Mathlib's Bochner integral.

**Main declarations**

- `ProbabilityTheory.clusterFiber`, `ProbabilityTheory.isClusterPartition_clusterFiber`, `ProbabilityTheory.sum_card_clusterFiber`, `ProbabilityTheory.sum_clusterFiber`, `ProbabilityTheory.sum_clusterFiber_reindex`: cluster fibers, partition and reindexing identities.
- `ProbabilityTheory.IsInGenVoronoiCell`, `ProbabilityTheory.genVoronoiCellSet`, `ProbabilityTheory.IsGenVoronoiPartition`, `ProbabilityTheory.IsGenVoronoiSetPartition`, `ProbabilityTheory.IsGenVoronoiAssignment`, `ProbabilityTheory.genVoronoiAssign`, `ProbabilityTheory.loss_genVoronoiAssign_eq_inf'`, `ProbabilityTheory.genVoronoiAssign_eq_iff`, `ProbabilityTheory.genVoronoiAssign_eq_of_strict`: generalized Voronoi cells, partitions, and canonical tie-breaking nearest-generator assignment.
- `ProbabilityTheory.genClusterLoss`, `ProbabilityTheory.indexedGenClusterLoss`, `ProbabilityTheory.genCVTEnergy`, `ProbabilityTheory.indexedGenCVTEnergy`, `ProbabilityTheory.indexedGenCVTEnergy_eq_sum_assign`, `ProbabilityTheory.IsGenCentroid`, `ProbabilityTheory.IsIndexedGenCentroid`, `ProbabilityTheory.IsGenCVT`, `ProbabilityTheory.IsIndexedGenCVT`, `ProbabilityTheory.expectedClusterLoss`, `ProbabilityTheory.IsExpectedGenCentroid`, `ProbabilityTheory.IsContinuousGenCVT`: discrete and measure-theoretic generalized cluster losses, centroids, and gCVT fixed points.
- `ProbabilityTheory.indexedGenCVTEnergy_voronoi_le`, `ProbabilityTheory.indexedGenCVTEnergy_centroid_le`, `ProbabilityTheory.indexedGenCVTEnergy_lloydStep_le`, `ProbabilityTheory.lloydGenStep`, `ProbabilityTheory.antitone_indexedGenCVTEnergy_iterate`, `ProbabilityTheory.IsGenCVTStopped`, `ProbabilityTheory.isIndexedGenCVT_of_isGenCVTStopped`: generalized Lloyd alternating-minimization monotone energy descent, antitone iteration, and fixed-point gCVT optimality.
- `ProbabilityTheory.integrable_finset_inf'`, `ProbabilityTheory.integral_finset_inf'_le`, `ProbabilityTheory.integral_sInf_le`, `ProbabilityTheory.integral_sInf_le_of_nonneg`, `ProbabilityTheory.sum_finset_inf'_le`, `ProbabilityTheory.sum_sInf_le`, `ProbabilityTheory.empirical_finset_inf'_le_scaled`, `ProbabilityTheory.empirical_sInf_le_scaled`: min–expectation interchange and scaling bounds.

**Sources**: [Du, Faber & Gunzburger 1999](https://doi.org/10.1137/s0036144599352836), *Centroidal Voronoi Tessellations: Applications and Algorithms*; [Lloyd 1982](https://zbmath.org/?q=an:0504.94015), *Least squares quantization in PCM*; [MacQueen 1967](https://openalex.org/W2127218421), *Some methods for classification and analysis of multivariate observations*


### $K$-Means Clustering, Pythagorean Centroid Optimality, and Classification Accuracy

`PaperLib.Statistics.Clustering.KMeans` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/KMeans.lean) · 53 public theorems · 6 definitions · 512 lines

Flags: 1 formalization caveat

Finite-sample cluster partitions, within-cluster sum of squares (`clusterWCSS` and `partitionWCSS`) over arbitrary real inner product spaces, the Pythagorean centroid identity and unique centroid optimality built on Mathlib's `Finset.centroid` and TauCeti's `Finset.centroid_vsub_eq_smul_sum_vsub`, Voronoi reassignment optimality, Lloyd one-step monotone WCSS descent, and finite-sample classification accuracy and error-rate decompositions.

**Main declarations**

- `Finset.sum_vsub_centroid`, `Finset.sum_sub_centroid`: zero-sum displacement identity around `Finset.centroid` on nonempty finite sets.
- `ProbabilityTheory.IsClusterPartition`: finite cluster partition predicate (`C.biUnion K = S` and `(C : Set α).PairwiseDisjoint K`).
- `ProbabilityTheory.clusterWCSS`, `ProbabilityTheory.clusterWCSS_eq_centroid_add`, `ProbabilityTheory.clusterWCSS_centroid_le`, `ProbabilityTheory.clusterWCSS_eq_centroid_iff`: cluster WCSS, Pythagorean centroid identity, and unique centroid optimality.
- `ProbabilityTheory.partitionWCSS`, `ProbabilityTheory.voronoiCluster`, `ProbabilityTheory.partitionWCSS_voronoiCluster_le`, `ProbabilityTheory.partitionWCSS_centroid_le`, `ProbabilityTheory.partitionWCSS_lloydStep_le`: partition objective, Voronoi clusters, and Lloyd one-step WCSS descent.
- `ProbabilityTheory.classificationAccuracy`, `ProbabilityTheory.classificationErrorRate`, `ProbabilityTheory.classificationAccuracy_add_classificationErrorRate`, `ProbabilityTheory.classificationAccuracy_eq_one_iff`, `ProbabilityTheory.classificationAccuracy_eq_sum_of_isClusterPartition`, `ProbabilityTheory.classificationErrorRate_eq_sum_of_isClusterPartition`: empirical classification accuracy, error rate, and cluster-partition decompositions.

**Sources**: [MacQueen 1967](https://openalex.org/W2127218421), *Some methods for classification and analysis of multivariate observations*; [Lloyd 1982](https://zbmath.org/?q=an:0504.94015), *Least squares quantization in PCM*; [Hartigan & Wong 1979](https://doi.org/10.2307/2346830), *Algorithm AS 136: A K-Means Clustering Algorithm*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Meilă 2006](https://doi.org/10.1016/j.jmva.2006.11.013), *Comparing clusterings—an information based distance*


### Directed Quasi-Metrics, Tie-Preserving Lloyd Iteration, and $k$-Means++ Seeding

`PaperLib.Statistics.Clustering.LloydSeeding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/LloydSeeding.lean) · 66 public theorems · 12 definitions · 637 lines

Foundational definitions and finite-termination / seeding-support lemmas for asymmetric quasi-metric $k$-means clustering over arbitrary (possibly infinite) ambient spaces `V`: directed quasi-metric axioms and pseudometric specialization, multi-center objective bridged to `ProbabilityTheory.genCVTEnergy`, tie-preserving Lloyd alternating minimization with strict descent on change and finite termination in at most `k ^ S.card` steps, adaptive $D$-sampling (`dSamplePMF`), recursive $k$-means++ center seeding (`kmeansPPCentersPMF`), finite-support expectation (`pmfFinsetExpectation` / `pmfExpectation`), and Markov probability recovery.

**Main declarations**

- `ProbabilityTheory.IsDirectedQuasiMetric`, `ProbabilityTheory.isDirectedQuasiMetric_dist_one`
- `ProbabilityTheory.multiCenterLoss`, `ProbabilityTheory.genCVTEnergy_voronoiCluster_genVoronoiAssign`
- `ProbabilityTheory.lloydCluster`, `ProbabilityTheory.lloydCentroids`, `ProbabilityTheory.lloydClusterStep`, `ProbabilityTheory.lloydClusterLoss`, `ProbabilityTheory.lloydClusterLoss_lloydClusterStep_le`, `ProbabilityTheory.lloydClusterLoss_lloydClusterStep_lt`, `ProbabilityTheory.lloydRun`, `ProbabilityTheory.lloydClusterStep_lloydRun_eq`, `ProbabilityTheory.isIndexedGenCVT_of_lloydClusterStep_eq`
- `ProbabilityTheory.uniformFinsetPMF`, `ProbabilityTheory.dSamplePMF`, `ProbabilityTheory.kmeansPPCentersPMF`, `ProbabilityTheory.support_kmeansPPCentersPMF_subset`, `ProbabilityTheory.support_kmeansPPCentersPMF_subset_piFinset`, `ProbabilityTheory.finite_support_kmeansPPCentersPMF`, `ProbabilityTheory.pmfFinsetExpectation`, `ProbabilityTheory.pmfExpectation`, `ProbabilityTheory.markov_recovery_of_pmfFinsetExpectation_lt`

**Sources**: [Lloyd 1982](https://zbmath.org/?q=an:0504.94015), *Least squares quantization in PCM*; [Arthur & Vassilvitskii 2007](https://zbmath.org/?q=an:1302.68273), *k-means++: the advantages of careful seeding*; [Nielsen & Nock 2017](https://doi.org/10.1109/lsp.2017.2712195), *Generalizing Skew Jensen Divergences and Bregman Divergences With Comparative Convexity*; [Celebi, Kingravi & Vela 2012](https://doi.org/10.1016/j.eswa.2012.07.021), *A comparative study of efficient initialization methods for the k-means clustering algorithm*


### Permutation-Invariant Clustering Misclassification Error

`PaperLib.Statistics.Clustering.MisclassificationError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/MisclassificationError.lean) · 35 public theorems · 4 definitions · 510 lines

Flags: 1 formalization caveat

Permutation-aligned misclassification sets, minimum misclassified counts, and misclassification error rates over finite cluster relabelings (`Equiv.Perm C`), together with permutation invariance, zero-error characterization, symmetry and triangle inequalities, equivalence with optimal relabeled `classificationErrorRate` from `PaperLib.Statistics.Clustering.KMeans`, and partial-to-complete clustering completion bounds.

**Main definitions**

- `ProbabilityTheory.clusterMisclassifiedSet`: permutation-aligned misclassified state set.
- `ProbabilityTheory.minClusterMisclassifiedCard`: minimum misclassified cardinality over `Equiv.Perm C`.
- `ProbabilityTheory.clusterMisclassificationRate`: normalized misclassification error rate in `[0, 1]`.
- `ProbabilityTheory.completePartialClusters`: completion of a partial cluster family into a full covering of `Finset.univ`.

**Main results**

- `ProbabilityTheory.minClusterMisclassifiedCard_comp_right`, `ProbabilityTheory.minClusterMisclassifiedCard_comp_left`, `ProbabilityTheory.clusterMisclassificationRate_comp_right`, `ProbabilityTheory.clusterMisclassificationRate_comp_left`: invariance under relabeling either cluster family.
- `ProbabilityTheory.clusterMisclassifiedSet_eq_empty_iff_of_isClusterPartition`, `ProbabilityTheory.minClusterMisclassifiedCard_eq_zero_iff_of_isClusterPartition`, `ProbabilityTheory.clusterMisclassifiedSet_symm_of_isClusterPartition`, `ProbabilityTheory.minClusterMisclassifiedCard_symm_of_isClusterPartition`, `ProbabilityTheory.clusterMisclassificationRate_symm_of_isClusterPartition`: exact-recovery characterization and symmetry on cluster partitions of `Finset.univ`.
- `ProbabilityTheory.clusterMisclassifiedSet_triangle_subset`, `ProbabilityTheory.minClusterMisclassifiedCard_triangle`, `ProbabilityTheory.clusterMisclassificationRate_triangle`: triangle inequalities for arbitrary finite cluster families.
- `ProbabilityTheory.clusterMisclassifiedSet_fiber_eq_filter`, `ProbabilityTheory.clusterMisclassificationRate_fiber_eq_inf_classificationErrorRate`: equivalence between fiber-partition misclassification error and optimal relabeled `classificationErrorRate`.
- `ProbabilityTheory.isClusterPartition_completePartialClusters`, `ProbabilityTheory.clusterMisclassifiedSet_completePartialClusters_subset`, `ProbabilityTheory.minClusterMisclassifiedCard_completePartialClusters_le`: completion of disjoint partial clusters into a full cluster partition and its misclassification error bound.

**Sources**: [Meilă 2006](https://doi.org/10.1016/j.jmva.2006.11.013), *Comparing clusterings—an information based distance*; [Everitt, Landau & Leese 1974](https://openalex.org/W2612166593), *Cluster Analysis*; [Kaufman & Rousseeuw 1990](https://doi.org/10.1002/9780470316801), *Finding Groups in Data*


### Finite Clustering Partition Objectives and Metric-Graph Correspondences

`PaperLib.Statistics.Clustering.PartitionObjectives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/PartitionObjectives.lean) · 56 public theorems · 22 definitions · 1,410 lines

This module develops general partition-based clustering objectives over finite sets, metric and similarity kernels, simple graphs, and inner-product spaces, proved under standard Lean axioms:

1. **Fixed-cardinality partitions and hereditary refinement** (`kPartitions`, `nonempty_kPartitions_iff`, `exists_kPartition_of_le_of_hereditary`): characterization of nonemptiness of the set of `k`-partitions of a finite ground type `V` and refinement of any partition of size `≤ k ≤ |V|` into a `k`-partition preserving any hereditary block predicate.
2. **Threshold `{0, 1, 2}` graph metrics, conflict utility, and complete-linkage diameter** (`graphDist`, `conflictUtility`, `completeLinkageDiam`): verification of metric axioms for the `{0, 1, 2}` adjacency distance of a simple graph, equivalence between nonnegativity of the unit-distance conflict utility over `k`-partitions and `k`-colorability, and equivalence between complete-linkage diameter `≤ 1` and `k`-clique-coverability.
3. **Discrete `k`-median, exemplar similarity, and affinity propagation** (`kMedianCost`, `exemplarSim`, `exemplarUtility`, `IsAPFeasible`): equivalence between `{0, 1, 2}`-metric `k`-median cost `≤ |V| - k` and `k`-element dominating sets, equality of `k`-exemplar selection and `k`-partition exemplar utility under self-similarity maximality `∀ j e, s j e ≤ s j j`, and unconditional equality of idempotent affinity-propagation optimization and unconstrained partition exemplar utility.
4. **Neighborhood-graph monotonicity and BIRCH clustering-feature centroid identities** (`epsGraph`, `densityClusterUtility`, `ClusteringFeature`): monotonicity of `ε`-neighborhood graphs and density-connected cluster utilities across scale sets, and exact Huygens/centroid decomposition for clustering-feature `(N, LS, SS)` weighted sum-of-squares objectives.

**Main definitions**

- `PaperLib.Statistics.Clustering.kPartitions`: `k`-block `Finpartition`s of `Finset.univ`.
- `PaperLib.Statistics.Clustering.graphDist`: `{0, 1, 2}` metric induced by a `SimpleGraph`.
- `PaperLib.Statistics.Clustering.conflictPairs`, `PaperLib.Statistics.Clustering.conflictUtility`: intra-cluster unit-distance conflict count and its negated partition utility.
- `PaperLib.Statistics.Clustering.clusterDiam`, `PaperLib.Statistics.Clustering.completeLinkageDiam`: cluster diameter and minimax complete-linkage objective.
- `PaperLib.Statistics.Clustering.kMedianCost`, `PaperLib.Statistics.Clustering.exemplarSim`, `PaperLib.Statistics.Clustering.exemplarUtility`, `PaperLib.Statistics.Clustering.IsAPFeasible`: discrete `k`-median cost, exemplar assignment similarity, blockwise exemplar utility, and idempotent affinity-propagation feasibility.
- `PaperLib.Statistics.Clustering.epsGraph`, `PaperLib.Statistics.Clustering.densityClusterUtility`: `ε`-neighborhood graph and connected fixed-density two-way partition utility.
- `PaperLib.Statistics.Clustering.ClusteringFeature`, `PaperLib.Statistics.Clustering.birchWeightedCost`, `PaperLib.Statistics.Clustering.birchPartitionCost`: clustering-feature triples and weighted sum-of-squares objectives.

**Main results**

- `PaperLib.Statistics.Clustering.nonempty_kPartitions_iff`, `PaperLib.Statistics.Clustering.exists_kPartition_of_le_of_hereditary`.
- `PaperLib.Statistics.Clustering.graphDist_triangle`, `PaperLib.Statistics.Clustering.colorable_iff_exists_kPartition_conflictUtility_nonneg`, `PaperLib.Statistics.Clustering.cliqueCoverable_iff_exists_kPartition_completeLinkageDiam_le_one`.
- `PaperLib.Statistics.Clustering.exists_kPartition_kMedianCost_le_iff_exists_isDominatingSet`, `PaperLib.Statistics.Clustering.exists_kPartition_le_exemplarUtility_of_self_max`, `PaperLib.Statistics.Clustering.apObjective_le_exemplarUtility`, `PaperLib.Statistics.Clustering.exists_isAPFeasible_eq_exemplarUtility`.
- `PaperLib.Statistics.Clustering.densityClusterUtility_mono_eps`, `PaperLib.Statistics.Clustering.sup_opticsScales_densityClusterUtility_eq`, `PaperLib.Statistics.Clustering.birchPartitionCost_le_birchWeightedCost`, `PaperLib.Statistics.Clustering.birchWeightedCost_optimalCentroids`.

**Sources**: [Zhang, Ramakrishnan & Livny 1996](https://doi.org/10.1145/233269.233324), *BIRCH: an efficient data clustering method for very large databases*; Garey & Johnson 1979, *Computers and Intractability: A Guide to the Theory of NP-Completeness*; [MacQueen 1967](https://openalex.org/W2127218421), *Some methods for classification and analysis of multivariate observations*


### Single-Linkage Hierarchical Clustering, Minimax Ultrametric Duality, and Dendrogram Gaps

`PaperLib.Statistics.Clustering.SingleLinkage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/SingleLinkage.lean) · 75 public theorems · 13 definitions · 1,016 lines

Single-linkage hierarchical clustering on finite observation sets equipped with a real-valued dissimilarity `d : ι → ι → ℝ`, threshold-graph connected components, dendrogram partition refinement and cluster-count antitonicity across scales, Jardine–Sibson / Carlsson–Mémoli minimax path ultrametric duality and maximal sub-ultrametricity, merge-height gap cutoff persistence, and a planar Euclidean four-point chaining benchmark on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `ProbabilityTheory.SingleLinkStep`, `ProbabilityTheory.SingleLinkRel`: $\delta$-threshold step and reflexive-transitive $\delta$-reachability on $S$.
- `ProbabilityTheory.singleLinkCluster`, `ProbabilityTheory.singleLinkPartition`, `ProbabilityTheory.singleLinkCount`: single-linkage clusters, partition, and cluster count.
- `ProbabilityTheory.isClusterPartition_singleLinkPartition`, `ProbabilityTheory.existsUnique_superset_of_mem_singleLinkPartition`, `ProbabilityTheory.singleLinkCount_anti`: cluster partition theorem, dendrogram refinement, and cluster-count antitonicity.
- `ProbabilityTheory.chainMaxStep`, `ProbabilityTheory.nodupChains`, `ProbabilityTheory.ultrametricDist`, `ProbabilityTheory.mem_singleLinkCluster_iff_ultrametricDist_le`, `ProbabilityTheory.ultrametricDist_le_max`, `ProbabilityTheory.le_ultrametricDist`: minimax path ultrametric, threshold duality, strong triangle inequality, and maximal sub-ultrametricity.
- `ProbabilityTheory.dendrogramGap`, `ProbabilityTheory.singleLinkCount_eq_of_mem_Ico`, `ProbabilityTheory.planarFourPointSet`: merge-height gaps, cutoff persistence, and Euclidean four-point benchmark.

**Sources**: [Jardine & Sibson 1974](https://doi.org/10.2307/3151168), *Mathematical Taxonomy*; [Carlsson & Mémoli 2010](https://openalex.org/W2165879774), *Characterization, Stability and Convergence of Hierarchical Clustering Methods*; [Kaufman & Rousseeuw 1990](https://doi.org/10.1002/9780470316801), *Finding Groups in Data*


### Empirical Feature Centering and $\ell_2$ Standardization

`PaperLib.Statistics.Clustering.Standardization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/Standardization.lean) · 60 public theorems · 6 definitions · 430 lines

Flags: 2 formalization caveats

Finite-sample centering, centered $\ell_2$ norm, coordinatewise $\ell_2$ standardization, and rowwise matrix standardization on finite real sample spaces `(x : ι → ℝ)` (`[Fintype ι]`), handling empty index types and constant vectors cleanly via totalized real division (`0 / 0 = 0`).

**Main declarations**

- `ProbabilityTheory.finsetSampleMean`, `ProbabilityTheory.sampleMean`: empirical sample means over a `Finset ι` and over `[Fintype ι]`.
- `ProbabilityTheory.centerVec`, `ProbabilityTheory.centeredL2Norm`: centered feature vector `i ↦ x i - sampleMean x` and its Euclidean norm `√(∑ i, centerVec x i ^ 2)`.
- `ProbabilityTheory.standardizeVec`, `ProbabilityTheory.standardizeRows`: coordinatewise $\ell_2$ vector standardization and rowwise matrix standardization.
- `ProbabilityTheory.centeredL2Norm_ne_zero_iff_exists_ne`, `ProbabilityTheory.standardizeVec_eq_zero_iff_const`, `ProbabilityTheory.norm_toLp_standardizeVec_eq_one_iff`: exact non-degeneracy, vanishing, and unit-sphere normalization characterizations.

**Sources**: [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Magnus & Neudecker 1988](https://doi.org/10.2307/2531754), *Matrix Differential Calculus with Applications in Statistics and Econometrics.*


### Local Constancy, Differentiation, and Average-Rate Aggregation for Finite Voronoi Filters

`PaperLib.Statistics.Clustering.VoronoiFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Clustering/VoronoiFilter.lean) · 14 public theorems · 1 definitions · 421 lines

This module develops local constancy and differentiation of tie-free finite Voronoi (argmax and argmin) filters, together with Voronoi cluster partitions away from pairwise ties and positive cluster-partition sum and average-rate aggregation built on `ProbabilityTheory.IsClusterPartition` from `PaperLib.Statistics.Clustering.KMeans`.

**Main results**

- `PaperLib.Statistics.Clustering.eventuallyEq_filter_argmax_of_ne`, `PaperLib.Statistics.Clustering.eventuallyEq_filter_argmin_of_ne`: local constancy of tie-free finite Voronoi argmax and argmin filter cells near a base point `x₀`.
- `PaperLib.Statistics.Clustering.eventuallyEq_sum_filter_argmax_of_ne`, `PaperLib.Statistics.Clustering.eventuallyEq_sum_filter_argmin_of_ne`: local coincidence of moving-cell Voronoi sums with fixed-cell sums evaluated at `x₀`.
- `PaperLib.Statistics.Clustering.hasFDerivAt_sum_filter_argmax_of_ne`, `PaperLib.Statistics.Clustering.hasFDerivAt_sum_filter_argmin_of_ne`: Fréchet derivatives of tie-free moving-cell Voronoi sums.
- `PaperLib.Statistics.Clustering.hasGradientAt_sum_filter_argmax_of_ne`, `PaperLib.Statistics.Clustering.hasGradientAt_sum_filter_argmin_of_ne`: Hilbert-space gradients of tie-free moving-cell Voronoi sums.
- `PaperLib.Statistics.Clustering.isClusterPartition_filter_argmax_of_pairwise_ne`, `PaperLib.Statistics.Clustering.isClusterPartition_filter_argmin_of_pairwise_ne`: Voronoi argmax and argmin filters form a `ProbabilityTheory.IsClusterPartition` away from pairwise ties.
- `PaperLib.Statistics.Clustering.card_mul_le_sum_of_isClusterPartition`, `PaperLib.Statistics.Clustering.le_sum_div_card_of_isClusterPartition`, `PaperLib.Statistics.Clustering.sum_le_card_mul_of_isClusterPartition`, `PaperLib.Statistics.Clustering.sum_div_card_le_of_isClusterPartition`: positive lower and upper cluster-partition sum and average-rate aggregation inequalities.

**Sources**: [Du, Faber & Gunzburger 1999](https://doi.org/10.1137/s0036144599352836), *Centroidal Voronoi Tessellations: Applications and Algorithms*; [Lloyd 1982](https://zbmath.org/?q=an:0504.94015), *Least squares quantization in PCM*; [MacQueen 1967](https://openalex.org/W2127218421), *Some methods for classification and analysis of multivariate observations*


