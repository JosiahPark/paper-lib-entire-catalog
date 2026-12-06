# Graphical Model

Area `PaperLib.Statistics.GraphicalModel` of DeepMind's PaperLib: 4 modules, 294 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CausalSpaceBackdoorInterop/KernelBackdoorBridge` | 59 | Canonical Causal-Space Realizations of Acyclic Bayesian Networks and Back-Door Bridges |
| `ChordalJunctionTreeLaurit/ChordalGraphicalModel` | 43 | Chordal Graphs, Decomposable Graphical Models, Möbius-Quotient MLE, and Gaussian Precision |
| `Core/DAGDSeparationFactorization` | 84 | DAG d-Separation, Markov Blankets, Factorization Equivalences, and Verma–Pearl Equivalence |
| `Core/HammersleyCliffordGibbs` | 108 | Normalized Gibbs Clique Factorizations, Hammersley–Clifford Equivalence, and Canonical Models |

### Canonical Causal-Space Realizations of Acyclic Bayesian Networks and Back-Door Bridges

`PaperLib.Statistics.GraphicalModel.CausalSpaceBackdoorInterop.KernelBackdoorBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GraphicalModel/CausalSpaceBackdoorInterop/KernelBackdoorBridge.lean) · 59 public theorems · 7 definitions · 1,245 lines

Bridges under standard Lean axioms across:

1. Measure-theoretic causal spaces (`ProbabilityTheory.CausalSpace`, `intervene`, `ofObs`);
2. Finite discrete Bayesian networks and Pearl's back-door criterion (`bayesianJointDist`, `interventionalJointDist`, `backdoor_adjustment`);
3. Single-parameter exponential families (`spefLogPartition`, `spefNaturalDomain`, `spefMean`).

**Main declarations**

- `PaperLib.Statistics.ExpFamCausalSiloInterop.interveneSetCPT`, `interveneSetJointDist`, `dagCausalSpace`, `dagCausalSpace_obs`, `dagCausalSpace_kernel`, `dagCausalSpace_obs_cylinder`, `dagCausalSpace_kernel_cylinder`, `dagCausalSpace_bot_eq_ofObs`.
- `PaperLib.Statistics.ExpFamCausalSiloInterop.dagCPT_toCausalSpace_interveneMatch`, `dagCausalSpace_intervene_dirac_eq`, `nonDescendant_dagCausalSpace_interveneObs_eq`.
- `PaperLib.Statistics.ExpFamCausalSiloInterop.backdoorConfig_identifies_interveneObs`, `backdoorConfig_identifies_interveneObs_eq_cylinderMarginal`.
- `PaperLib.Statistics.ExpFamCausalSiloInterop.intervene_empty`, `intervene_intervene_self`, `intervene_comm_of_disjoint`, `intervene_idempotent_commute_disjoint_simp`.
- `PaperLib.Statistics.ExpFamCausalSiloInterop.bernoulliBaseMeasure`, `bernoulliExpProb`, `spefNaturalDomain_bernoulli`, `spefLogPartition_bernoulli`, `spefMean_bernoulli`.

**Sources**: [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; Koller & Friedman 2009, *Probabilistic Graphical Models: Principles and Techniques*


### Chordal Graphs, Decomposable Graphical Models, Möbius-Quotient MLE, and Gaussian Precision

`PaperLib.Statistics.GraphicalModel.ChordalJunctionTreeLaurit.ChordalGraphicalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GraphicalModel/ChordalJunctionTreeLaurit/ChordalGraphicalModel.lean) · 43 public theorems · 8 definitions · 1,398 lines

Flags: 1 formalization caveat

Unified combinatorial, information-theoretic, and statistical theory of chordal graphical models under standard Lean axioms: chordal/PEO/simplicial/junction-tree/running-intersection equivalence (`isChordal_perfectElimination_junctionTree_iff`), decomposable factorization, additive Shannon entropy, and unique KL/MLE optimality (`decomposableGraphical_cliqueOverSeparator_mle`), Dempster's precision-zero rule and Gaussian Markov equivalence (`gaussianGraphical_precisionZero_iff_condIndep`), and concrete non-vacuity and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_runningIntersection_of_isTreeDecomposition`, `isChordal_perfectElimination_junctionTree_iff`, `isChordal_iff_exists_isJunctionTree_runningIntersection`, `edgeBagSepFinset`, `edgeBagSepFinset_mk`, `coe_edgeBagSepFinset`, `edgeBagSepFinset_subset_of_mem`, `separatorFinset`, `mem_separatorFinset_iff`, `isClique_of_mem_separatorFinset`, `separatorMultiplicity`, `separatorMultiplicity_pos_iff`, `prod_edgeFinset_eq_prod_separatorFinset`, `sum_edgeFinset_eq_sum_separatorFinset`, `restrictMarginal`, `restrictMarginal_restrict`, `sum_restrictMarginal_eq`, `isProbDist_restrictMarginal`, `marginalEntropy`, `marginalEntropy_eq_neg_sum`, `marginalEntropy_eq_neg_sum_config`, `marginalEntropy_eq_pmfShannonEntropyReal`, `marginalEntropy_eq_shannonEntropyReal`, `marginalEntropy_nonneg`, `shannonEntropyReal_configMeasure_eq`, `cliqueOverSeparatorDist`, `cliqueOverSeparatorDist_apply`, `cliqueOverSeparatorDist_eq_div_prod_edgeBagSep`, `cliqueOverSeparatorDist_pos`, `eq_cliqueOverSeparatorDist_of_isGlobalMarkov`, `shannonEntropyReal_decomposable_eq`, `shannonEntropyReal_configMeasure_decomposable_eq`, `cylinderMarginal_cliqueOverSeparatorDist_eq_of_mem_maximalCliques`, `cylinderMarginal_cliqueOverSeparatorDist_eq_of_mem_separator`, `isProbDist_cliqueOverSeparatorDist`, `hasPosCliqueFactorization_cliqueOverSeparatorDist`, `isGlobalMarkov_cliqueOverSeparatorDist`, `decomposableGraphical_cliqueOverSeparator_mle`, `decomposableGraphical_cliqueOverSeparator_mle_of_positiveGibbs`, `gaussian_isGlobalMarkov_of_inv_mem_graphPosDefCone` …

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; Koller & Friedman 2009, *Probabilistic Graphical Models: Principles and Techniques*; [Wainwright & Jordan 2007](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*; [Gavril 1974](https://doi.org/10.1016/0095-8956(74)90094-x), *The intersection graphs of subtrees in trees are exactly the chordal graphs*; [Dempster 1972](https://doi.org/10.2307/2528966), *Covariance Selection*


### DAG d-Separation, Markov Blankets, Factorization Equivalences, and Verma–Pearl Equivalence

`PaperLib.Statistics.GraphicalModel.Core.DAGDSeparationFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GraphicalModel/Core/DAGDSeparationFactorization.lean) · 84 public theorems · 20 definitions · 1,485 lines

Unified core theory of directed graphical models over `Digraph V`:

1. DAG terminology (`parents`, `children`, `ancestors`, `descendants`, `nonDescendants`) and the Markov blanket (`markovBlanket`), its equality with neighborhood in the moral graph (`markovBlanket_eq_neighborSet_moralGraph`), and the DAG Markov blanket property (`dSeparated_markovBlanket`).
2. Active trails (`IsActiveTrail`), d-separation (`IsDSeparated`) including downward monotonicity under spanning subdigraph inclusion (`IsDSeparated.anti_digraph`), ancestral moral separation (`IsMoralGraphSeparated` and `dSeparated_iff_ancestralMoralSeparated`), and the graphoid axioms (`isCompositionalGraphoid_isDSeparated`, `isGraphoid_isDSeparated`, `isSemiGraphoid_isDSeparated`).
3. Lauritzen–Verma–Pearl Bayesian network factorization equivalences (`dagFactorizes_implies_globalMarkov`, `dag_localMarkov_iff_orderedMarkov_iff_factorizes`, `tfae_dag_markov_factorization`).
4. Verma–Pearl (1990) structural Markov equivalence theorem: two DAGs have the same d-separation relations if and only if they share the same undirected skeleton and the same immoralities (`vermaPearl_markovEquivalent_skeleton_vStructures`), together with distributional Markov equivalence (`isMarkovEquivalent_iff_same_bayesianFactorizations`).
5. Concrete non-vacuity and separation witnesses on `Fin 3` (`chainDigraphFinThree`, `forkDigraphFinThree`, `colliderDigraphFinThree`).

**Public declarations** (extracted from source; the module docstring lists none)

`parents`, `mem_parents_iff`, `parents_mono`, `children`, `mem_children_iff`, `children_mono`, `ancestors`, `mem_ancestors_iff`, `ancestors_mono`, `ancestors_mono_digraph`, `descendants`, `mem_descendants_iff`, `descendants_mono`, `descendants_mono_digraph`, `nonDescendants`, `mem_nonDescendants_iff`, `nonDescendants_anti_digraph`, `markovBlanket`, `mem_markovBlanket_iff`, `notMem_markovBlanket_self`, `markovBlanket_eq_neighborSet_moralGraph`, `IsAcyclic.markovBlanket_eq_neighborSet_moralGraph`, `IsActiveTrail`, `isActiveTrail_iff`, `IsActiveTrail.reverse`, `IsActiveTrail.isPath`, `IsActiveTrail.start_notMem`, `IsActiveTrail.end_notMem`, `IsDSeparated`, `isDSeparated_iff`, `IsDSeparated.symm`, `isDSeparated_comm`, `IsDSeparated.mono_left`, `IsDSeparated.mono_right`, `IsDSeparated.mono`, `IsDSeparated.anti_digraph`, `IsMoralGraphSeparated`, `isMoralGraphSeparated_iff`, `isMoralGraphSeparated_iff_isMoralSeparated`, `dSeparated_iff_ancestralMoralSeparated` …

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*; Koller & Friedman 2009, *Probabilistic Graphical Models: Principles and Techniques*; [Pearl & Verma 1991](https://zbmath.org/0765.68177), *A theory of inferred causation*


### Normalized Gibbs Clique Factorizations, Hammersley–Clifford Equivalence, and Canonical Models

`PaperLib.Statistics.GraphicalModel.Core.HammersleyCliffordGibbs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GraphicalModel/Core/HammersleyCliffordGibbs.lean) · 108 public theorems · 16 definitions · 1,486 lines

Flags: 2 formalization caveats

Normalized strictly positive clique-potential Gibbs distributions on finite product configuration spaces, their equivalence with positive clique factorizations, explicit Möbius-inversion vacuum log-potentials and uniqueness, the four-way Hammersley–Clifford equivalence theorem, canonical undirected graphical model families (general pairwise Gibbs models, Ising models, $q$-state Potts models, and pairwise factorization on acyclic graphs and trees), and concrete non-vacuity and positivity-sharpness witnesses. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Statistics.GraphicalModel.Core.cliqueSet`, `PaperLib.Statistics.GraphicalModel.Core.gibbsPartitionFn`, `PaperLib.Statistics.GraphicalModel.Core.gibbsCliqueDist`, `PaperLib.Statistics.GraphicalModel.Core.HasPositiveGibbsFactorization`, and `hasPositiveGibbsFactorization_iff_hasPosCliqueFactorization`
- `PaperLib.Statistics.GraphicalModel.Core.mobiusCliqueLogPotential`, `PaperLib.Statistics.GraphicalModel.Core.vacuumCliquePotential`, `PaperLib.Statistics.GraphicalModel.Core.gibbsPartitionFn_vacuumCliquePotential`, `PaperLib.Statistics.GraphicalModel.Core.eq_gibbsCliqueDist_vacuumCliquePotential`, `PaperLib.Statistics.GraphicalModel.Core.eq_mobiusCliqueLogPotential_of_gibbs_exp`
- `PaperLib.Statistics.GraphicalModel.Core.hammersleyClifford_positive_cliqueFactorization`, `PaperLib.Statistics.GraphicalModel.Core.hasPositiveGibbsFactorization_iff_isPairwiseMarkov`, `PaperLib.Statistics.GraphicalModel.Core.hasPositiveGibbsFactorization_iff_isLocalMarkov`, `PaperLib.Statistics.GraphicalModel.Core.hasPositiveGibbsFactorization_iff_isGlobalMarkov`, and `isPairwiseMarkov_iff_isLocalMarkov_iff_isGlobalMarkov_of_pos`
- `PaperLib.Statistics.GraphicalModel.Core.pairwiseGibbsWeight`, `PaperLib.Statistics.GraphicalModel.Core.pairwiseGibbsDist`, `PaperLib.Statistics.GraphicalModel.Core.hasPositiveGibbsFactorization_pairwiseGibbsDist`, `PaperLib.Statistics.GraphicalModel.Core.clique_card_le_two_of_isTree`, `PaperLib.Statistics.GraphicalModel.Core.hasPositiveGibbsFactorization_iff_pairwise_of_isTree`
- `PaperLib.Statistics.GraphicalModel.Core.isingSpin`, `PaperLib.Statistics.GraphicalModel.Core.isingEnergy`, `PaperLib.Statistics.GraphicalModel.Core.isingDist`, `PaperLib.Statistics.GraphicalModel.Core.isGlobalMarkov_isingDist`
- `PaperLib.Statistics.GraphicalModel.Core.pottsEnergy`, `PaperLib.Statistics.GraphicalModel.Core.pottsDist`, `PaperLib.Statistics.GraphicalModel.Core.isGlobalMarkov_pottsDist`
- `PaperLib.Statistics.GraphicalModel.Core.pathGraphFinThree`, `PaperLib.Statistics.GraphicalModel.Core.isTree_pathGraphFinThree`, `PaperLib.Statistics.GraphicalModel.Core.pathIsingDist`, `PaperLib.Statistics.GraphicalModel.Core.pathPottsDist`, `PaperLib.Statistics.GraphicalModel.Core.not_hasPositiveGibbsFactorization_moussourisDist`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; Koller & Friedman 2009, *Probabilistic Graphical Models: Principles and Techniques*; [Wainwright & Jordan 2007](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*; [Besag 1974](https://doi.org/10.1111/j.2517-6161.1974.tb00999.x), *Spatial Interaction and the Statistical Analysis of Lattice Systems*; [Moussouris 1974](https://doi.org/10.1007/bf01011714), *Gibbs and Markov random systems with constraints*


