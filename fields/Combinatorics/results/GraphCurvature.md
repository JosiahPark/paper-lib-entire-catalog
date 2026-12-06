# Graph Curvature

Area `PaperLib.Combinatorics.GraphCurvature` of DeepMind's PaperLib: 9 modules, 493 public theorems, 119 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BakryEmery` | 115 | Discrete Bakry–Émery and $p$-Bakry–Émery Curvature on Weighted Graphs |
| `ConferenceGraph` | 13 | Lin–Lu–Yau Curvature of Conference Graphs and the Conference-Graph Curvature Conjecture |
| `FormanRicci` | 56 | Forman–Ricci Curvature, Combinatorial Hodge 1-Laplacian, and Cycle Augmentations |
| `OllivierRicci` | 46 | Ollivier–Ricci Curvature on Simple Graphs |
| `PCurvatureForms` | 69 | Power Optimization Functions and Algebraic $p$-Curvature Forms |
| `SimpleCycle` | 91 | Unoriented Simple Cycles, Edge Ordering, Alignment, and Cycle Count Matrices |
| `TreeLikeEdge` | 20 | Tree-Like Edges, Weighted Jost–Liu Bound, and Exact Cycle Curvatures |
| `WeightedForman` | 18 | Lin–Lu–Yau Curvature and Jost–Münch Weighted Augmented Forman Duality |
| `WeightedRicci` | 65 | Weighted Lin–Lu–Yau Ricci Curvature on Simple Graphs |

### Discrete Bakry–Émery and $p$-Bakry–Émery Curvature on Weighted Graphs

`PaperLib.Combinatorics.GraphCurvature.BakryEmery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/BakryEmery.lean) · 115 public theorems · 34 definitions · 1,442 lines

Flags: 9 formalization caveats

This module develops discrete $p$-Laplace and Bakry–Émery $\Gamma$-calculus on locally finite weighted graphs `(G, w, μ)` modeled directly on Mathlib's `SimpleGraph V`, positive symmetric edge weights `G.IsPosEdgeWeight w`, and positive vertex measures `μ : V → ℝ`. It covers combinatorial metric balls, spheres, and the incomplete $2$-ball $B_2^{\mathrm{inc}}(u)$; the discrete $p$-Laplacian $\Delta_p$, bilinear $\Gamma_{p, u}$, gradient $\Gamma_p$, and iterated $\Gamma_{2, p}$ operators alongside their classical ($p = 2$) specializations; Wang's curvature- dimension condition $CD_p(m, \mathcal{K})$ and its variational formulation for $m = \infty$; unit- weight local expansions on degree-$1$ and degree-$2$ neighborhoods; Cartesian product additivity and classical ($p = 2$) superadditivity of $\Gamma_2$; and concrete positive and negative witnesses on `⊤ : SimpleGraph (Fin 2)`.

**Main declarations**

- `SimpleGraph.metricBall`, `SimpleGraph.metricSphere`, `SimpleGraph.incompleteTwoBall`: combinatorial closed balls and spheres via `SimpleGraph.edist`, and the incomplete $2$-ball subgraph obtained by deleting edges inside the $2$-sphere.
- `SimpleGraph.pLaplacian`, `SimpleGraph.weightedLaplacian`, `SimpleGraph.pGammaBilin`, `SimpleGraph.pGamma`, `SimpleGraph.pGamma2`, `SimpleGraph.gammaBilin`, `SimpleGraph.gamma`, `SimpleGraph.gamma2`: discrete $p$-Laplacian and $p$-Bakry–Émery operators together with their classical $p = 2$ counterparts, nonnegativity, zero characterization, constant-shift invariance, iterative Leibniz identity, $2$-ball locality, and incomplete-$2$-ball invariance.
- `SimpleGraph.pLaplacian_unit_of_neighborFinset_singleton`, `SimpleGraph.pGamma_unit_of_neighborFinset_singleton`, `SimpleGraph.pGamma2_unit_leaf_path`, `SimpleGraph.pLaplacian_unit_of_neighborFinset_pair`, `SimpleGraph.pGamma_unit_of_neighborFinset_pair`, `SimpleGraph.pGamma2_unit_middle_path`: unit-weight local expansions on degree-$1$ and degree-$2$ neighborhoods.
- `SimpleGraph.SatisfiesCDpAt`, `SimpleGraph.SatisfiesCDpPosAt`, `SimpleGraph.SatisfiesCDp`, `SimpleGraph.SatisfiesCDpPos`, `SimpleGraph.SatisfiesCDpInftyAt`, `SimpleGraph.SatisfiesCDpInftyPosAt`, `SimpleGraph.SatisfiesCDpInfty`, `SimpleGraph.pCurvatureQuotientSetInfty`, `SimpleGraph.IsPCurvatureAt`, `SimpleGraph.IsPCurvatureInftyAt`, `SimpleGraph.pCurvatureAt`, `SimpleGraph.pCurvatureInftyAt`, `SimpleGraph.HasNegInftyPCurvatureInftyAt`, `SimpleGraph.SatisfiesCDAt`, `SimpleGraph.SatisfiesCDInftyAt`, `SimpleGraph.SatisfiesCD`, `SimpleGraph.SatisfiesCDInfty`, `SimpleGraph.IsBakryEmeryCurvatureAt`, `SimpleGraph.IsBakryEmeryCurvatureInftyAt`, `SimpleGraph.bakryEmeryCurvatureAt`, `SimpleGraph.bakryEmeryCurvatureInftyAt`, `SimpleGraph.exists_pos_eq_add_const_on_finset`: $CD_p(m, \mathcal{K})$ and classical $CD(m, \mathcal{K})$ predicates, equivalence of positive and real-valued test functions, variational infimum characterization, $-\infty$ divergence, and $p = 2$ bridges.
- `SimpleGraph.prodSliceRight`, `SimpleGraph.prodSliceLeft`, `SimpleGraph.sum_neighborFinset_boxProd`, `SimpleGraph.boxProd_gamma2_unit_sub_eq_sum_sq`, `SimpleGraph.boxProd_gamma2_unit_ge`, `SimpleGraph.boxProd_satisfiesCDInftyAt_min`: Cartesian product additivity for $\Delta_p$ and $\Gamma_p$, exact classical $\Gamma_2$ excess identity, and $CD(\infty, \cdot)$ stability under box products.
- `SimpleGraph.top_fin2_satisfiesCDAt`, `SimpleGraph.top_fin2_satisfiesCDInftyAt`, `SimpleGraph.top_fin2_not_satisfiesCDpAt_five`, `SimpleGraph.top_fin2_not_satisfiesCDpInftyAt_five`: non-vacuity and non-tautology witnesses on the nontrivial complete graph on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Establishes constant-shift invariance, locality on two-balls, Leibniz identities, unit-weight expansions at leaves and degree-two vertices, equivalence of positive and unrestricted test-function CD_p criteria, Cartesian product additivity and p = 2 superadditivity, and explicit curvature witnesses on K_2. (115 declarations; Bakry & Émery 1985; Liu, Münch & Peyerimhoff 2018; Cushing, Liu & Peyerimhoff 2018; Hua & Wang 2020)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Liu, Münch & Peyerimhoff 2018](https://doi.org/10.1007/s00526-018-1334-x), *Bakry-Émery curvature and diameter bounds on graphs*; [Hua & Wang 2020](https://doi.org/10.1016/j.aim.2020.106997), *Dirichlet p-Laplacian eigenvalues and Cheeger constants on symmetric graphs*; [Cushing, Liu & Peyerimhoff 2018](https://doi.org/10.4153/cjm-2018-015-4), *Bakry-Émery Curvature Functions on Graphs*


### Lin–Lu–Yau Curvature of Conference Graphs and the Conference-Graph Curvature Conjecture

`PaperLib.Combinatorics.GraphCurvature.ConferenceGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/ConferenceGraph.lean) · 13 public theorems · 4 definitions · 540 lines

Flags: states conjecture(s)

This module develops the isomorphism invariance and exclusive-neighborhood matching formula for Lin–Lu–Yau Ricci curvature (`SimpleGraph.linLuYauRicci`), specializes them to strongly regular conference graphs with parameters `(4 * β + 1, 2 * β, β - 1, β)`, states the open conjecture on the exact Lin–Lu–Yau curvature of strongly regular conference graphs (`β ≥ 2`), and establishes concrete base-case and sharpness witnesses on `cycleGraph 5` (`β = 1`) and `cycleGraph 4` (`(4, 2, 0, 2)`).

**Main declarations**

- **Isomorphism invariance of `rwDriftLaplacian` and `linLuYauRicci`**: `SimpleGraph.Iso.rwDriftLaplacian_eq`, `SimpleGraph.Iso.linLuYauRicci_eq`.
- **Exclusive-neighborhood bijection formula for regular graphs and conference graphs**: `SimpleGraph.IsRegularOfDegree.linLuYauRicci_eq_of_neighborEquiv`, `SimpleGraph.IsSRGWith.linLuYauRicci_conference_of_neighborEquiv`, `SimpleGraph.IsSRGWith.half_lt_linLuYauRicci_conference_of_neighborEquiv`.
- **Conference-graph Lin–Lu–Yau curvature conjecture**: `SimpleGraph.ConferenceGraphRicciConjectureAt`, `SimpleGraph.conferenceGraphRicciConjectureAt_iff`, `SimpleGraph.Iso.conferenceGraphRicciConjectureAt_iff`, `SimpleGraph.ConferenceGraphRicciConjecture`, `SimpleGraph.conferenceGraphRicciConjecture_iff`, `SimpleGraph.conferenceGraphRicciConjecture_iff_forall_fintype`, `SimpleGraph.IsSRGWith.half_lt_linLuYauRicci_of_conferenceGraphRicciConjecture`.
- **Base-case and sharpness witnesses**: `SimpleGraph.linLuYauRicci_cycleGraph_five`, `SimpleGraph.not_conferenceGraphRicciConjectureAt_cycleGraph_five`, `SimpleGraph.linLuYauRicci_cycleGraph_four`.

**Literature-linked results**

- *conjecture, exact match* — Parameterized statement at (G, beta) of the open conference-graph curvature conjecture asserting that every edge of a strongly regular graph with parameters (4*beta + 1, 2*beta, beta - 1, beta) has Lin-Lu-Yau Ricci curvature equal to 1/2 + 1/(2*beta). (1 declaration; Bonini, Carroll, Dinh et al. 2020; Lin, Lu & Yau 2011)
- *conjecture, exact match* — Open conjecture of Bonini, Carroll, Dinh, Dye, Frederick, and Pearse asserting that every strongly regular conference graph on 4*beta + 1 vertices with beta >= 2 has constant edge Lin-Lu-Yau Ricci curvature 1/2 + 1/(2*beta). (1 declaration; Bonini, Carroll, Dinh et al. 2020; Lin, Lu & Yau 2011)
- *theorem, close match* — Proves graph-isomorphism invariance of the random-walk drift Laplacian and Lin-Lu-Yau curvature, the exclusive-neighborhood matching formula for regular and strongly regular conference graphs, universe-polymorphic equivalences for the conference-graph conjecture, and exact evaluations on C_5 and C_4. (13 declarations; Bonini, Carroll, Dinh et al. 2020; Lin, Lu & Yau 2011; Cushing, Kamtue, Koolen et al. 2020)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bonini, Carroll, Dinh et al. 2020](https://doi.org/10.2140/involve.2020.13.559), *Condensed Ricci curvature of complete and strongly regular graphs*; [Lin, Lu & Yau 2011](https://doi.org/10.2748/tmj/1325886283), *Ricci curvature of graphs*; [Cushing, Kamtue, Koolen et al. 2020](https://doi.org/10.1016/j.aim.2020.107188), *Rigidity of the Bonnet-Myers inequality for graphs with respect to Ollivier Ricci curvature*


### Forman–Ricci Curvature, Combinatorial Hodge 1-Laplacian, and Cycle Augmentations

`PaperLib.Combinatorics.GraphCurvature.FormanRicci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/FormanRicci.lean) · 56 public theorems · 15 definitions · 1,253 lines

Discrete Ricci curvature theory on finite simple graphs `SimpleGraph V` built on `PaperLib.Combinatorics.GraphCurvature.SimpleCycle`: un-augmented and cycle-augmented Forman–Ricci curvature, the combinatorial Hodge 1-Laplacian $L_1$, Forman's Bochner–Weitzenböck identity and discrete Bochner vanishing theorem, vertex-order independence, the explicit augmentation identity, and quasi-convex, triangle, triangle-free, bipartite, and acyclic specializations.

**Main declarations**

- `SimpleGraph.formanRicciEdge`, `SimpleGraph.formanRicciEdge_of_isRegularOfDegree`, `SimpleGraph.formanRicciEdge_eq_of_degree_sum_eq`, `SimpleGraph.frcCurvature`.
- `SimpleGraph.adjacentEdgeFinset`, `SimpleGraph.nonAdjacentEdgeFinset`, `SimpleGraph.card_adjacentEdgeFinset`, `SimpleGraph.augmentedFormanCurvature`, `SimpleGraph.augmentedFormanFull`, `SimpleGraph.augmentedFormanLengthLe`, `SimpleGraph.afrcCurvature`, `SimpleGraph.afrcLeCurvature`.
- `SimpleGraph.hodgeLaplacianOne`, `SimpleGraph.hodgeLaplacianOne_diag`, `SimpleGraph.abs_hodgeLaplacianOne_of_adjacent`, `SimpleGraph.abs_hodgeLaplacianOne_of_nonAdjacent`, `SimpleGraph.hodgeLaplacianOne_diag_sub_sum_abs_offDiag_eq`, `SimpleGraph.sum_augmentedFormanCurvature_mul_sq_le_hodgeLaplacianOne`, `SimpleGraph.eq_zero_of_harmonic_of_pos_augmentedFormanCurvature`.
- `SimpleGraph.augmentedFormanCurvature_order_independent`, `SimpleGraph.augmentedFormanFull_order_independent`, `SimpleGraph.augmentedFormanLengthLe_order_independent`, `SimpleGraph.afrcCurvature_order_independent`, `SimpleGraph.afrcLeCurvature_order_independent`.
- `SimpleGraph.augmentedFormanCurvature_eq_formanRicciEdge_aug`, `SimpleGraph.sum_adjacent_min_eq_card_sharing_cycle`, `SimpleGraph.two_mul_sum_adjacent_min_le_degree`.
- `SimpleGraph.IsIndependentCycleSet`, `SimpleGraph.augmentedFormanCurvature_of_isIndependentCycleSet`, `SimpleGraph.augmentedFormanCurvature_of_isIndependentCycleSet_by_length`, `SimpleGraph.isIndependentCycleSet_cyclesOfLengthLe_three`, `SimpleGraph.card_three_cycles_containing_edge_eq_commonNeighbors`, `SimpleGraph.augmentedFormanLengthLe_three_eq`, `SimpleGraph.afrcLeCurvature_three_eq`, `SimpleGraph.CliqueFree.augmentedFormanLengthLe_three_eq`, `SimpleGraph.IsBipartite.augmentedFormanLengthLe_three_eq`, `SimpleGraph.IsBipartite.afrcLeCurvature_three_eq_frcCurvature`, `SimpleGraph.augmentedFormanCurvature_empty`, `SimpleGraph.augmentedFormanLengthLe_of_lt_three`, `SimpleGraph.IsAcyclic.augmentedFormanFull_eq`, `SimpleGraph.IsAcyclic.augmentedFormanLengthLe_eq`, `SimpleGraph.IsAcyclic.afrcCurvature_eq_frcCurvature`, `SimpleGraph.IsAcyclic.afrcLeCurvature_eq_frcCurvature`.

**Literature-linked results**

- *theorem, close match* — Proves Forman's Bochner-Weitzenbock quadratic-form inequality and harmonic 1-chain vanishing theorem, independence of augmented Forman curvature from the auxiliary vertex linear order, explicit cycle-augmentation formulas, and specializations to quasi-convex, triangle-augmented, triangle-free, bipartite, and acyclic graphs. (56 declarations; Forman 2003; Samal, Sreejith, Gu et al. 2018; Jost & Liu 2014)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Forman 2003](https://doi.org/10.1007/s00454-002-0743-x), *Bochner's Method for Cell Complexes and Combinatorial Ricci Curvature*; [Samal, Sreejith, Gu et al. 2018](https://doi.org/10.1038/s41598-018-27001-3), *Comparative analysis of two discretizations of Ricci curvature for complex networks*; [Jost & Liu 2014](https://doi.org/10.1007/s00454-013-9558-1), *Ollivier's Ricci Curvature, Local Clustering and Curvature-Dimension Inequalities on Graphs*


### Ollivier–Ricci Curvature on Simple Graphs

`PaperLib.Combinatorics.GraphCurvature.OllivierRicci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/OllivierRicci.lean) · 46 public theorems · 9 definitions · 1,111 lines

Flags: 3 formalization caveats

Ollivier–Ricci curvature on locally finite simple graphs built on `Mathlib.Combinatorics.SimpleGraph.Metric` and `TauCeti.MeasureTheory.OptimalTransport`: extended shortest-path metric wrapper `WithGraphMetric G`, uniform neighbor laws `neighborUniformMeasure` / `neighborUniformPMF`, Ollivier–Ricci curvature `ollivierRicci` and `edgeOllivierRicci` with primal `TauCeti.TransportMatrix` and Kantorovich–Rubinstein duality, Jost–Liu degree lower bound and exact evaluations on acyclic and complete graphs, and concrete non-vacuity witnesses on `Fin 3`, `Fin 4`, and `Fin 5`.

**Main declarations**

- `SimpleGraph.WithGraphMetric`, `SimpleGraph.toGraphMetric`, `SimpleGraph.ofGraphMetric`, `SimpleGraph.instEMetricSpaceWithGraphMetric`, `SimpleGraph.lipschitzWith_one_withGraphMetric_iff`, `SimpleGraph.graphInfPotential`, `SimpleGraph.lipschitz_graphInfPotential`.
- `SimpleGraph.neighborUniformMeasure`, `SimpleGraph.neighborUniformMeasure_singleton`, `SimpleGraph.neighborUniformMeasure_apply_eq_ite`, `SimpleGraph.isProbabilityMeasure_neighborUniformMeasure`, `SimpleGraph.neighborUniformMeasure_eq_zero_of_degree_eq_zero`, `SimpleGraph.neighborUniformPMF`, `SimpleGraph.neighborUniformPMF_apply_eq_ite`, `SimpleGraph.neighborUniformPMF_map_toMeasure`.
- `SimpleGraph.ollivierRicci`, `SimpleGraph.ollivierRicci_comm`, `SimpleGraph.edgeOllivierRicci`, `SimpleGraph.edgeOllivierRicci_mk`, `SimpleGraph.ollivierRicci_of_adj`, `SimpleGraph.wassersteinEDist_neighborUniformMeasure_le_three`, `SimpleGraph.wassersteinEDist_neighborUniformMeasure_toReal_eq_sInf_transportMatrix`, `SimpleGraph.wassersteinEDist_neighborUniformMeasure_toReal_eq_sSup_lipschitz`, `SimpleGraph.jostLiu_lower_bound`, `SimpleGraph.neg_two_le_ollivierRicci_of_adj`, `SimpleGraph.ollivierRicci_le_one_of_adj`.
- `SimpleGraph.ollivierRicci_of_isAcyclic`, `SimpleGraph.ollivierRicci_top`.
- `SimpleGraph.exists_pos_ollivierRicci_finThree`, `SimpleGraph.exists_zero_ollivierRicci_finThree`, `SimpleGraph.ollivierRicci_top_finFour`, `SimpleGraph.exists_neg_ollivierRicci_finFive`.

**Literature-linked results**

- *theorem, close match* — Establishes Kantorovich-Rubinstein duality and primal transport bounds for Ollivier-Ricci curvature, the Jost-Liu triangle lower bound, exact formulas on acyclic and complete graphs, and concrete curvature witnesses on small finite graphs. (46 declarations; Ollivier 2008; Jost & Liu 2014; Lin, Lu & Yau 2011)

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Ollivier 2008](https://doi.org/10.1016/j.jfa.2008.11.001), *Ricci curvature of Markov chains on metric spaces*; [Jost & Liu 2014](https://doi.org/10.1007/s00454-013-9558-1), *Ollivier's Ricci Curvature, Local Clustering and Curvature-Dimension Inequalities on Graphs*; [Lin, Lu & Yau 2011](https://doi.org/10.2748/tmj/1325886283), *Ricci curvature of graphs*


### Power Optimization Functions and Algebraic $p$-Curvature Forms

`PaperLib.Combinatorics.GraphCurvature.PCurvatureForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/PCurvatureForms.lean) · 69 public theorems · 10 definitions · 892 lines

Flags: 10 formalization caveats

Domain-agnostic real-analytic power optimization functions and homogeneous algebraic curvature forms arising from the discrete $p$-Laplacian $\Delta_p$, $p$-carré du champ $\Gamma_p$, and iterated $p$-carré du champ $\Gamma_{2,p}$ on unweighted graphs for $p > 1$.

**Main declarations**

- Power optimization functions: `SimpleGraph.pathAuxG`, `SimpleGraph.pathAuxH`, `SimpleGraph.leafAuxG`, derivative, monotonicity, and global minimum bounds (`SimpleGraph.pathAuxG_ge_min`, `SimpleGraph.pathAuxH_ge_min_of_pos`, `SimpleGraph.pathAuxH_ge_min`, `SimpleGraph.leafAuxG_ge_min`, `SimpleGraph.leafAuxG_pos`), and all-sign two-variable bounds `SimpleGraph.two_var_power_term_ge_of_ne_zero` and `SimpleGraph.two_var_power_term_ge`.
- Path and leaf curvature forms: `SimpleGraph.leafGamma2Form`, `SimpleGraph.pathGamma2Form`, `SimpleGraph.path4LowerBound`, `SimpleGraph.path3RatioFun`, non-negativity for $p \ge 2$ (`SimpleGraph.leafGamma2Form_nonneg`, `SimpleGraph.pathGamma2Form_zero_zero_nonneg`, `SimpleGraph.path4LowerBound_nonneg`, `SimpleGraph.pathGamma2Form_ge_sum_sq`, `SimpleGraph.pathGamma2Form_nonneg`, `SimpleGraph.pathGamma2Form_neg_nonneg`, `SimpleGraph.pathGamma2Form_neg_one_one_neg_one_one`), and subquadratic ($1 < p < 2$) divergence (`SimpleGraph.tendsto_path3RatioFun_nhdsGT_zero_atBot`, `SimpleGraph.tendsto_path4LowerBound_nhdsGT_zero_atBot`, `SimpleGraph.exists_pos_pathGamma2Form_div_lt`, `SimpleGraph.exists_pos_pathGamma2Form_one_neg_one_zero_div_lt`, `SimpleGraph.exists_pos_pathGamma2Form_c4_div_lt`).
- Star-leaf curvature form and formula: `SimpleGraph.starLeafGamma2Form`, `SimpleGraph.starLeafCurvatureFormula`, sharp lower bounds and attainment (`SimpleGraph.starLeafCurvatureFormula_mul_rpow`, `SimpleGraph.starLeafCurvatureFormula_mul_le_starLeafGamma2Form_of_ne_zero`, `SimpleGraph.starLeafCurvatureFormula_mul_le_starLeafGamma2Form`, `SimpleGraph.starLeafGamma2Form_one_const_one_div`), linear decrease, negativity threshold, and $p = 2$ specialization (`SimpleGraph.starLeafCurvatureFormula_succ_sub`, `SimpleGraph.strictAnti_starLeafCurvatureFormula`, `SimpleGraph.starLeafCurvatureFormula_neg_iff`, `SimpleGraph.starLeafCurvatureFormula_two`).
- Cartesian product difference form: `SimpleGraph.cartesianGamma2DiffForm`, strict negativity witness for $p > 2$ (`SimpleGraph.cartesianGamma2DiffForm_one_zero_one_two`, `SimpleGraph.cartesianGamma2DiffForm_one_zero_one_two_lt_zero`), and sum-of-squares non-negativity at $p = 2$ (`SimpleGraph.cartesianGamma2DiffForm_two_eq_add_sq`, `SimpleGraph.cartesianGamma2DiffForm_two_nonneg`).

**Literature-linked results**

- *theorem, close match* — Proves derivative, monotonicity, and global minimum inequalities for the auxiliary power functions, nonnegativity and sharp lower bounds for leaf, path, and star-leaf p-Gamma2 forms, and Cartesian product difference identities. (69 declarations; Bakry & Émery 1985; Liu, Münch & Peyerimhoff 2018; Cushing, Liu & Peyerimhoff 2018; Hua & Wang 2020)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Cushing, Liu & Peyerimhoff 2018](https://doi.org/10.4153/cjm-2018-015-4), *Bakry-Émery Curvature Functions on Graphs*; [Hua & Wang 2020](https://doi.org/10.1016/j.aim.2020.106997), *Dirichlet p-Laplacian eigenvalues and Cheeger constants on symmetric graphs*; [Liu, Münch & Peyerimhoff 2018](https://doi.org/10.1007/s00526-018-1334-x), *Bakry-Émery curvature and diameter bounds on graphs*


### Unoriented Simple Cycles, Edge Ordering, Alignment, and Cycle Count Matrices

`PaperLib.Combinatorics.GraphCurvature.SimpleCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/SimpleCycle.lean) · 91 public theorems · 17 definitions · 1,017 lines

Flags: 2 formalization caveats

This module develops foundational Layer 3 infrastructure on `SimpleGraph V` for unoriented simple cycles, alphabetical edge ordering on `Sym2 V`, signed walk and cycle 1-chains, cycle-edge alignment, and the cycle-alignment count matrix $\Gamma_{\mathcal{C}}(e, e')$.

**Main declarations**

- `SimpleGraph.IsSimpleCycleEdgeSet`, `SimpleGraph.SimpleCycle`, `SimpleGraph.SimpleCycle.ofWalk`, `SimpleGraph.SimpleCycle.ofWalk_eq_ofWalk_iff`, `SimpleGraph.SimpleCycle.card_edges_incident_of_mem`: canonical representation of unoriented simple cycles by their edge sets, dihedral invariance and uniqueness up to rotation and reversal, and the 2-regularity of incident cycle edges at each vertex on the cycle.
- `SimpleGraph.allSimpleCycles`, `SimpleGraph.cyclesOfLengthLe`, `SimpleGraph.IsAcyclic.allSimpleCycles_eq_empty`: finite collections of unoriented simple cycles and length-bounded subcollections.
- `SimpleGraph.edgeLexLt`, `SimpleGraph.edgeLexLinearOrder`: lexicographic ("alphabetical") edge order on `Sym2 V` induced by a linear order on $V$.
- `SimpleGraph.vertexIncidenceSign`, `SimpleGraph.dartOrderSign`, `SimpleGraph.walkSignedChain`, `SimpleGraph.cycleSignedBoundary`, `SimpleGraph.sum_cycleSignedBoundary_incident_eq_zero`, `SimpleGraph.AreAlignedInCycle`, `SimpleGraph.areAlignedInCycle_ofWalk_iff`: signed cellular 1-chains of walks and simple cycles, the cellular boundary identity $\partial_1(\partial_2 \gamma) = 0$, and orientation-invariant alignment of two edges in a cycle.
- `SimpleGraph.cycleCountMatrix`, `SimpleGraph.cycleCountMatrix_add_symm_of_ne`, `SimpleGraph.abs_cycleCountMatrix_sub_eq_abs_sum`: the cycle-alignment count matrix $\Gamma_{\mathcal{C}}(e, e')$ and its symmetric sum and skew-difference identities.

**Literature-linked results**

- *theorem, close match* — Establishes dihedral walk equivalence for unoriented simple cycles, 2-regularity at cycle vertices, cellular boundary identities d_1 d_2 = 0, representative-walk independence of signed boundary products, and algebraic identities for cycle-count matrices. (91 declarations; Forman 2003; Samal, Sreejith, Gu et al. 2018)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Forman 2003](https://doi.org/10.1007/s00454-002-0743-x), *Bochner's Method for Cell Complexes and Combinatorial Ricci Curvature*; [Samal, Sreejith, Gu et al. 2018](https://doi.org/10.1038/s41598-018-27001-3), *Comparative analysis of two discretizations of Ricci curvature for complex networks*


### Tree-Like Edges, Weighted Jost–Liu Bound, and Exact Cycle Curvatures

`PaperLib.Combinatorics.GraphCurvature.TreeLikeEdge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/TreeLikeEdge.lean) · 20 public theorems · 1 definitions · 541 lines

Tree-like edges (edges contained in no simple cycle of length `3`, `4`, or `5`), the weighted Jost–Liu lower bound on general edges, the Münch–Wojciechowski exact weighted Lin–Lu–Yau curvature formula on tree-like and pendant edges, and the exact unweighted Lin–Lu–Yau curvatures of all cycle graphs `C_n` (`n ≥ 3`).

**Main declarations**

- `SimpleGraph.IsTreeLikeEdge`, `SimpleGraph.isTreeLikeEdge_def`, `SimpleGraph.isTreeLikeEdge_iff`, `SimpleGraph.isTreeLikeEdge_iff_no_short_cycle`, `SimpleGraph.Iso.isTreeLikeEdge_iff`, `SimpleGraph.isTreeLikeEdge_of_isBridge`, `SimpleGraph.isTreeLikeEdge_of_isAcyclic`, `SimpleGraph.isTreeLikeEdge_of_degree_eq_one`.
- `SimpleGraph.two_mul_inv_add_inv_sub_two_le_weightedLinLuYau`, `SimpleGraph.weightedLinLuYau_of_isTreeLikeEdge`, `SimpleGraph.weightedLinLuYau_nonneg_iff_of_isTreeLikeEdge`, `SimpleGraph.weightedLinLuYau_eq_zero_iff_of_isTreeLikeEdge`, `SimpleGraph.weightedLinLuYau_of_degree_eq_one`, `SimpleGraph.weightedLinLuYau_pos_of_degree_eq_one`.
- `SimpleGraph.edgeWeightedLinLuYau_cycleGraph_three`, `SimpleGraph.edgeWeightedLinLuYau_cycleGraph_four`, `SimpleGraph.edgeWeightedLinLuYau_cycleGraph_five`, `SimpleGraph.edgeWeightedLinLuYau_cycleGraph_of_six_le`.

**Literature-linked results**

- *theorem, close match* — Proves bridge, acyclic, and pendant-edge criteria for tree-like edges, the weighted Jost-Liu lower bound, the Munch-Wojciechowski exact weighted Lin-Lu-Yau curvature formula on tree-like edges, and exact unweighted Lin-Lu-Yau curvatures for all cycle graphs C_n. (20 declarations; Jost & Liu 2014; Münch & Wojciechowski 2019; Cushing, Kangaslampi, Lipiäinen et al. 2019; Lin, Lu & Yau 2011)

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Jost & Liu 2014](https://doi.org/10.1007/s00454-013-9558-1), *Ollivier's Ricci Curvature, Local Clustering and Curvature-Dimension Inequalities on Graphs*; [Münch & Wojciechowski 2019](https://doi.org/10.1016/j.aim.2019.106759), *Ollivier Ricci curvature for general graph Laplacians: Heat equation, Laplacian comparison, non-explosion and diameter bounds*; [Cushing, Kangaslampi, Lipiäinen et al. 2019](https://doi.org/10.1080/10586458.2019.1660740), *The Graph Curvature Calculator and the Curvatures of Cubic Graphs*; [Lin, Lu & Yau 2011](https://doi.org/10.2748/tmj/1325886283), *Ricci curvature of graphs*


### Lin–Lu–Yau Curvature and Jost–Münch Weighted Augmented Forman Duality

`PaperLib.Combinatorics.GraphCurvature.WeightedForman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/WeightedForman.lean) · 18 public theorems · 19 definitions · 1,052 lines

Flags: 4 formalization caveats

Lin–Lu–Yau Ricci curvature on locally finite simple graphs and the Jost–Münch (2021) duality identifying it with the supremum of weighted augmented Forman curvatures over nonnegative cycle weights through an edge (already attained on cycles of length at most `5`).

**Main declarations**

- `SimpleGraph.rwDriftLaplacian`, `SimpleGraph.rwDriftLaplacian_def`, `SimpleGraph.linLuYauRicci`, `SimpleGraph.linLuYauRicci_def`, `SimpleGraph.ollivierRicci_le_linLuYauRicci`, `SimpleGraph.linLuYauRicci_top`, `SimpleGraph.linLuYauRicci_of_isAcyclic`.
- `SimpleGraph.EdgeCycle`, `SimpleGraph.EdgeCycle.cycleLength`, `SimpleGraph.EdgeCycle.toWalk`, `SimpleGraph.EdgeCycle.isCycle_toWalk`, `SimpleGraph.EdgeCycle.firstNeighbor`, `SimpleGraph.EdgeCycle.lastNeighbor`, `SimpleGraph.EdgeCycle.midDarts`, `SimpleGraph.dartSymmEquiv`.
- `SimpleGraph.cycleWeightAtU`, `SimpleGraph.cycleWeightAtV`, `SimpleGraph.midDartWeight`, `SimpleGraph.weightedAugmentedForman`, `SimpleGraph.weightedAugmentedForman_def`, `SimpleGraph.weightedAugmentedForman_zero`, `SimpleGraph.weightedAugmentedForman_le_linLuYauRicci`, `SimpleGraph.weightedAugmentedForman_of_isAcyclic`, `SimpleGraph.exists_weightedAugmentedForman_eq_linLuYauRicci`, `SimpleGraph.linLuYauRicci_eq_sSup_weightedAugmentedForman`, `SimpleGraph.linLuYauRicci_eq_sSup_weightedAugmentedForman_length_le_five`.

**Literature-linked results**

- *theorem, close match* — Establishes Ollivier-to-Lin-Lu-Yau comparison, exact evaluations on complete and acyclic graphs, weak inequality against weighted augmented Forman curvature, and variational duality attaining Lin-Lu-Yau curvature over nonnegative weights on cycles of length at most 5. (18 declarations; Lin, Lu & Yau 2011; Forman 2003; Münch & Wojciechowski 2019; Jost & Liu 2014)

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lin, Lu & Yau 2011](https://doi.org/10.2748/tmj/1325886283), *Ricci curvature of graphs*; [Forman 2003](https://doi.org/10.1007/s00454-002-0743-x), *Bochner's Method for Cell Complexes and Combinatorial Ricci Curvature*; [Samal, Sreejith, Gu et al. 2018](https://doi.org/10.1038/s41598-018-27001-3), *Comparative analysis of two discretizations of Ricci curvature for complex networks*; [Münch & Wojciechowski 2019](https://doi.org/10.1016/j.aim.2019.106759), *Ollivier Ricci curvature for general graph Laplacians: Heat equation, Laplacian comparison, non-explosion and diameter bounds*; [Jost & Liu 2014](https://doi.org/10.1007/s00454-013-9558-1), *Ollivier's Ricci Curvature, Local Clustering and Curvature-Dimension Inequalities on Graphs*


### Weighted Lin–Lu–Yau Ricci Curvature on Simple Graphs

`PaperLib.Combinatorics.GraphCurvature.WeightedRicci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphCurvature/WeightedRicci.lean) · 65 public theorems · 10 definitions · 1,050 lines

Flags: 5 formalization caveats

Normalized edge-weighted Lin–Lu–Yau Ricci curvature on locally finite simple graphs in the framework of Münch and Wojciechowski (2019), *Adv. Math.* 356, 106759, together with Lin, Lu, and Yau (2011), *Tohoku Math. J.* 63(4), 605–627, and Bourne, Cushing, Liu, Münch, and Peyerimhoff (2018), *SIAM J. Discrete Math.* 32(2), 1408–1424.

**Main declarations**

- `SimpleGraph.IsPosEdgeSetWeight`, `SimpleGraph.edgeWeightFun`, `SimpleGraph.edgeWeightedDegree`, `SimpleGraph.normWeightedLaplacian`: edge-set weights, weighted degrees, and normalized Laplacian.
- `SimpleGraph.weightedLazyWalk`, `SimpleGraph.IsFiniteGraphCoupling`, `SimpleGraph.graphKantorovichDist`, `SimpleGraph.weightedIdlenessRicci`, `SimpleGraph.weightedLinLuYau`, `SimpleGraph.edgeWeightedLinLuYau`: primal `α`-lazy walk, `1`-Wasserstein distance, idleness curvature, and weighted Lin–Lu–Yau curvature.
- `SimpleGraph.weightedIdlenessRicci_div_eq_sInf`, `SimpleGraph.tendsto_weightedIdlenessRicci_div_nhdsWithin`, `SimpleGraph.weightedLinLuYau_eq_sInf_adj`, `SimpleGraph.weightedLinLuYau_eq_sInf_dist`, `SimpleGraph.exists_optimal_potential_weightedLinLuYau`, `SimpleGraph.weightedLinLuYau_const_one`: Münch–Wojciechowski limit-free duality and agreement with `SimpleGraph.linLuYauRicci`.
- `SimpleGraph.weightedLinLuYau_smul`, `SimpleGraph.edgeWeightedLinLuYau_smul`, `SimpleGraph.Iso.weightedLinLuYau_eq`, `SimpleGraph.Iso.edgeWeightedLinLuYau_eq`, `SimpleGraph.locallyLipschitzOn_edgeWeightedLinLuYau`, `SimpleGraph.continuousOn_edgeWeightedLinLuYau`: scale/isomorphism invariance and regularity.

**Literature-linked results**

- *theorem, close match* — Proves scaling invariance, concavity and difference-quotient monotonicity of idleness curvature, existence of the alpha -> 1^- limit, Kantorovich-Rubinstein Lipschitz duality for weighted Lin-Lu-Yau curvature, and consistency with the unweighted Lin-Lu-Yau definition. (65 declarations; Münch & Wojciechowski 2019; Lin, Lu & Yau 2011; Bourne, Cushing, Liu et al. 2018; Bauer, Jost & Liu 2012)

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Münch & Wojciechowski 2019](https://doi.org/10.1016/j.aim.2019.106759), *Ollivier Ricci curvature for general graph Laplacians: Heat equation, Laplacian comparison, non-explosion and diameter bounds*; [Lin, Lu & Yau 2011](https://doi.org/10.2748/tmj/1325886283), *Ricci curvature of graphs*; [Bourne, Cushing, Liu et al. 2018](https://doi.org/10.1137/17m1134469), *Ollivier-Ricci Idleness Functions of Graphs*; [Bauer, Jost & Liu 2012](https://doi.org/10.4310/mrl.2012.v19.n6.a2), *Ollivier-Ricci curvature and the spectrum of the normalized graph Laplace operator*


