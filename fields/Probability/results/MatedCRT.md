# Mated CRT

Area `PaperLib.Probability.MatedCRT` of DeepMind's PaperLib: 3 modules, 131 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrownianPair` | 46 | Two-Sided Correlated Planar Brownian Motion for Mated-CRT Maps |
| `Embedding` | 12 | SLE--LQG Mated-CRT Cell Embedding, Rescaled Disk Bounds, and Sharpness Witnesses (under standard |
| `Map` | 73 | Mated-CRT Planar Graphs, SLE Cell Embeddings, and Disk Triangulation Modifications |

### Two-Sided Correlated Planar Brownian Motion for Mated-CRT Maps

`PaperLib.Probability.MatedCRT.BrownianPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatedCRT/BrownianPair.lean) · 46 public theorems · 5 definitions · 741 lines

Develops the theory (under standard Lean axioms) of two-sided correlated planar Brownian motions $(L_t, R_t)_{t \in \mathbb{R}}$ encoding pairs of continuum random trees in Liouville quantum gravity ($\gamma \in (0, 2)$):

1. **Mated-CRT correlation parameter (`matedCRTCorrelation`)**: $\rho_\gamma = -\cos(\pi \gamma^2 / 4)$, benchmark evaluations at $\gamma \in \{0, \sqrt{2}, 2\}$, evenness, global $[-1, 1]$ bounds, and strict $(-1, 1)$ bounds for $\gamma \in (0, 2)$.
2. **Two-sided Brownian covariance kernel (`twoSidedTimeCov`)**: piecewise covariance kernel $K(s, t)$ equal to $\min(s, t)$ on $[0, \infty)^2$, $\min(-s, -t)$ on $(-\infty, 0]^2$, and $0$ across opposite half-lines, together with symmetry, diagonal $|t|$ identity, reflection invariance, and nonnegative scaling homogeneity.
3. **Correlated two-sided Brownian motion (`IsCorrelatedTwoSidedBrownian`)**: axiomatization combining forward and backward `IsCorrelatedBrownian` halves, joint Gaussianity on `Bool × ℝ`, and vanishing cross-covariance between nonnegative and nonpositive times, with full API covering coordinate symmetry, time reflection, negation, almost-sure path continuity on all of $\mathbb{R}$, all-time covariance formulas, and correlation uniqueness.
4. **Canonical Wiener-space construction (under standard Lean axioms) and sharpness witnesses**: explicit Cholesky gluing (`stdTwoSidedBrownianLeft`, `stdTwoSidedBrownianRight`) on the `Nontrivial` four-coordinate glued Wiener space `Fin 4 → ℕ → C(unitInterval, ℝ)` under `piGluedWienerMeasure (Fin 4)`, proving `isCorrelatedTwoSidedBrownian_std`, `exists_nontrivial_isCorrelatedTwoSidedBrownian`, `exists_nontrivial_matedCRT_brownian`, and the sharpness counterexample `not_isCorrelatedTwoSidedBrownian_one_uncorrelated`.

**Main declarations**

- `ProbabilityTheory.matedCRTCorrelation`, `ProbabilityTheory.matedCRTCorrelation_mem_Icc`, `ProbabilityTheory.matedCRTCorrelation_mem_Ioo`, `ProbabilityTheory.abs_matedCRTCorrelation_lt_one`
- `ProbabilityTheory.twoSidedTimeCov`, `ProbabilityTheory.twoSidedTimeCov_self`, `ProbabilityTheory.twoSidedTimeCov_mul_left`
- `ProbabilityTheory.IsCorrelatedTwoSidedBrownian`, `ProbabilityTheory.IsCorrelatedTwoSidedBrownian.symm`, `ProbabilityTheory.IsCorrelatedTwoSidedBrownian.time_reflect`, `ProbabilityTheory.IsCorrelatedTwoSidedBrownian.ae_continuous_left`, `ProbabilityTheory.IsCorrelatedTwoSidedBrownian.ae_continuous_right`, `ProbabilityTheory.IsCorrelatedTwoSidedBrownian.cov_left_left`, `ProbabilityTheory.IsCorrelatedTwoSidedBrownian.cov_right_right`, `ProbabilityTheory.IsCorrelatedTwoSidedBrownian.cov_left_right`, `ProbabilityTheory.IsCorrelatedTwoSidedBrownian.eq_of_isCorrelatedTwoSidedBrownian`
- `ProbabilityTheory.stdTwoSidedBrownianLeft`, `ProbabilityTheory.stdTwoSidedBrownianRight`, `ProbabilityTheory.isCorrelatedTwoSidedBrownian_std`, `ProbabilityTheory.exists_nontrivial_isCorrelatedTwoSidedBrownian`, `ProbabilityTheory.exists_nontrivial_matedCRT_brownian`, `ProbabilityTheory.not_isCorrelatedTwoSidedBrownian_one_uncorrelated`

**Sources**: [Lawler 2008](https://doi.org/10.1090/surv/114), *Conformally Invariant Processes in the Plane*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Gwynne, Miller & Sheffield 2021](https://doi.org/10.1214/20-aop1487), *The Tutte embedding of the mated-CRT map converges to Liouville quantum gravity*; [Gwynne, Miller & Sheffield 2019](https://doi.org/10.1214/19-ejp325), *Harmonic functions on mated-CRT maps*; [Holden & Sun 2018](https://doi.org/10.1007/s00220-018-3149-1), *SLE as a Mating of Trees in Euclidean Geometry*


### SLE--LQG Mated-CRT Cell Embedding, Rescaled Disk Bounds, and Sharpness Witnesses (under standard

`PaperLib.Probability.MatedCRT.Embedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatedCRT/Embedding.lean) · 12 public theorems · 2 definitions · 627 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

Lean axioms)

**Megatheorems (literature results taken as axioms)**

- `dms_gms_mated_crt_embedding` — Duplantier--Miller--Sheffield and Gwynne--Miller--Sheffield SLE--LQG cell embedding and polynomial diameter--area tail theorem [Gwynne, Miller & Sheffield 2021; Gwynne, Miller & Sheffield 2019; Duplantier & Sheffield 2011]

**Main declarations**

- `ProbabilityTheory.not_satisfiesMatedCRTInfCond_id`, `ProbabilityTheory.matedCRTGraph_id_adj`, `ProbabilityTheory.stripCell`, `ProbabilityTheory.hasCellLineSegmentPaths_matedCRTGraph_id`
- `ProbabilityTheory.matedCRTGraph_zero_eq_top`, `ProbabilityTheory.matedCRTGraph_mesh_zero_eq_top`, `ProbabilityTheory.isEmpty_planarMap_completeGraph_fin5`, `ProbabilityTheory.isEmpty_planarMap_matedCRTGraph_zero_fin5`, `ProbabilityTheory.isEmpty_planarMap_matedCRTGraph_mesh_zero_fin5`
- `ProbabilityTheory.dms_gms_mated_crt_embedding`
- `ProbabilityTheory.exists_matedCRT_unitDisk_model`, `ProbabilityTheory.exists_concrete_matedCRT_unitDisk_model`

**Sources**: [Lawler 2008](https://doi.org/10.1090/surv/114), *Conformally Invariant Processes in the Plane*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Gwynne, Miller & Sheffield 2021](https://doi.org/10.1214/20-aop1487), *The Tutte embedding of the mated-CRT map converges to Liouville quantum gravity*; [Gwynne, Miller & Sheffield 2019](https://doi.org/10.1214/19-ejp325), *Harmonic functions on mated-CRT maps*; [Duplantier & Sheffield 2011](https://doi.org/10.1007/s00222-010-0308-1), *Liouville quantum gravity and KPZ*


### Mated-CRT Planar Graphs, SLE Cell Embeddings, and Disk Triangulation Modifications

`PaperLib.Probability.MatedCRT.Map` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatedCRT/Map.lean) · 73 public theorems · 20 definitions · 818 lines

Develops the standard Lean axioms graph-theoretic and planar-topological infrastructure for mated-CRT random planar maps $\mathcal{G}^\varepsilon(L, R)$ and their SLE--Liouville quantum gravity cell embeddings in $\mathbb{C}$:

1. **Mated-CRT intervals, Brownian infimum adjacency, and multigraph multiplicity**: `matedCRTCellInterval`, `matedCRTBetweenInterval`, `satisfiesMatedCRTInfCondReal`, `satisfiesMatedCRTInfCond`, equivalence with real-time endpoints for $\varepsilon > 0$, positive time-rescaling invariance, multigraph multiplicity `matedCRTEdgeMultiplicity` bounded by $2$, and the connected simple graph `matedCRTGraph` on $\mathbb{Z}$.
2. **Planar cell embeddings and Euclidean line-segment walk translation**: `cellRegionVertices`, complex dilation diameter identity `diam_image_mul_complex`, `IsPlanarCellEmbedding`, walk-cell distance bounds, `HasCellLineSegmentPaths`, and nonzero complex dilation invariance (`IsPlanarCellEmbedding.scale`, `HasCellLineSegmentPaths.scale`).
3. **Three-stage disk modification pipeline and positive-dilation covariance**: biconnected vertex subsets (`IsBiconnectedVertexSet`), core $2$-connected block extraction (`diskCoreBlockVertices`), finite complementary hole filling (`complVertexComponent`, `filledVertexSet`, `diskFilledVertices`), parallel double-edge enclosure removal (`hasMatedCRTDoubleEdge`, `isEnclosedByMatedCRTDoubleEdge`, `reducedMatedCRTVertices`, `diskReducedVertices`, `diskReducedSubgraph`), the combinatorial near-triangulation modification predicate `HasDiskTriangulationModification`, and exact invariance under positive Euclidean dilations (`HasDiskTriangulationModification.scale_pos`).

**Main declarations**

- `ProbabilityTheory.matedCRTCellInterval`, `ProbabilityTheory.matedCRTBetweenInterval`, `ProbabilityTheory.satisfiesMatedCRTInfCondReal`, `ProbabilityTheory.satisfiesMatedCRTInfCond`, `ProbabilityTheory.satisfiesMatedCRTInfCond_iff_real`, `ProbabilityTheory.satisfiesMatedCRTInfCond_comp_mul`, `ProbabilityTheory.matedCRTEdgeMultiplicity`, `ProbabilityTheory.matedCRTEdgeMultiplicity_le_two`, `ProbabilityTheory.matedCRTGraph`, `ProbabilityTheory.matedCRTGraph_adj_consecutive`, `ProbabilityTheory.matedCRTGraph_connected`, `ProbabilityTheory.matedCRTGraph_comp_mul`
- `ProbabilityTheory.cellRegionVertices`, `ProbabilityTheory.cellRegionVertices_scale_ball`, `ProbabilityTheory.diam_image_mul_complex`, `ProbabilityTheory.IsPlanarCellEmbedding`, `ProbabilityTheory.IsPlanarCellEmbedding.scale`, `ProbabilityTheory.HasCellLineSegmentPaths`, `ProbabilityTheory.HasCellLineSegmentPaths.scale`
- `ProbabilityTheory.IsBiconnectedVertexSet`, `ProbabilityTheory.diskCoreBlockVertices`, `ProbabilityTheory.complVertexComponent`, `ProbabilityTheory.filledVertexSet`, `ProbabilityTheory.diskFilledVertices`, `ProbabilityTheory.hasMatedCRTDoubleEdge`, `ProbabilityTheory.isEnclosedByMatedCRTDoubleEdge`, `ProbabilityTheory.reducedMatedCRTVertices`, `ProbabilityTheory.diskReducedVertices`, `ProbabilityTheory.diskReducedSubgraph`, `ProbabilityTheory.HasDiskTriangulationModification`, `ProbabilityTheory.diskCoreBlockVertices_scale_pos`, `ProbabilityTheory.diskFilledVertices_scale_pos`, `ProbabilityTheory.diskReducedVertices_scale_pos`, `ProbabilityTheory.HasDiskTriangulationModification.scale_pos`

**Sources**: [Lawler 2008](https://doi.org/10.1090/surv/114), *Conformally Invariant Processes in the Plane*; [Kallenberg 2002](https://doi.org/10.1007/978-1-4757-4015-8), *Foundations of Modern Probability*; [Gwynne, Miller & Sheffield 2021](https://doi.org/10.1214/20-aop1487), *The Tutte embedding of the mated-CRT map converges to Liouville quantum gravity*; [Gwynne, Miller & Sheffield 2019](https://doi.org/10.1214/19-ejp325), *Harmonic functions on mated-CRT maps*


