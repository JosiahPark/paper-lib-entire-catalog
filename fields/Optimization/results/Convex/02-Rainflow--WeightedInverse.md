# Convex — Rainflow – WeightedInverse

Area `PaperLib.Optimization.Convex` of DeepMind's PaperLib: 110 modules, 4,570 public theorems, 769 definitions. This file is part 2 of 2 (36 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Rainflow/CycleCounting` | 84 | Discrete-Time Four-Point Rainflow Cycle Counting |
| `Rainflow/PlayHysteresis` | 81 | Play-Type Hysteresis Operators, Rainflow Reductions, and Convexity |
| `Rainflow/StressConvexity` | 14 | Quadratic Rainflow Cycle-Stress Convexity and Weighted Aggregation |
| `RelativeInteriorDuality` | 8 | Finite-Dimensional Fenchel–Rockafellar Duality under Relative-Interior Qualification |
| `ReluPolytope/HalfspaceSystem` | 48 | Halfspace Inequality Systems, Redundancy, Sign-Code Polyhedra, and Graph Traversal |
| `ReluPolytope/Multilayer` | 50 | Hierarchical Local Polytopes and Prefix-Passing Traversal for ReLU MLPs |
| `SeparableTariff/Basic` | 32 | Separable Concave Resource Allocation under Two-Threshold Tariffs |
| `SlaterDuality` | 41 | Slater Duality for Inequality-Constrained Convex Programs |
| `SmoothInterpolation/Basic` | 38 | Smooth and Strongly Convex Interpolation |
| `SmoothInterpolation/MoreauEnvelope` | 19 | Moreau–Yosida Envelope for Smooth Strongly Convex Interpolation |
| `SpaceTimeMarket/Basic` | 59 | Core Space-Time Market Clearing Carriers and Primal Formulation |
| `SparseRecovery/Basic` | 87 | Simplicial Support Complexes, Generalized Nullspace Property, and Sparse Recovery |
| `SphereSlab` | 21 | Linear Maximization over Euclidean Ball-Slab Intersections |
| `StateSpace/Barycenter` | 13 | State-Space Barycenters and Cantor Diagonal Subsequence Extraction |
| `StateSpace/CompositeCopy` | 63 | Composite $n$-Copy State Spaces, Symmetries, Marginalization, and Polynomial Lifts |
| `StateSpace/DeFinetti` | 5 | Multipartite and Bipartite GPT De Finetti Representation Theorems |
| `StateSpace/Defs` | 86 | Compact Convex State Spaces, Affine Functionals, and Evaluation Duals |
| `StateSpace/ExchangeableSimplex` | 4 | Exchangeable Finite-Alphabet Weights and Simplex Moment Positivity |
| `StateSpace/MaximalTensor` | 36 | Maximal Tensor Products, Duality, Tensor Powers, and Reordering Isomorphisms |
| `SupportConstraints` | 25 | Support Constraints and Calafiore–Campi Cardinality Bound |
| `SupportVectorRegression` | 125 | Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality |
| `TangentMinorant` | 56 | First-Order Tangent Minorants, Hypograph Inner Approximations, and Alternating Ascent |
| `TensorCompletion/GaugeNorm` | 75 | Sign-Atomic Polytopes, Extreme Points, and the Tensor Gauge Norm |
| `TensorCompletion/PenalizedRecovery` | 62 | Convex-Penalized Gauge-Ball Completion and Restricted-Stability Recovery |
| `Tikhonov/BalancingPrinciple` | 47 | Nonsmooth Tikhonov Regularization and the Balancing Principle |
| `Tikhonov/MatrixRidge` | 18 | Column-Weighted Matrix Ridge Objective, Trace Annihilation, and Gram Positivity |
| `Tikhonov/MatrixRidgeOptimality` | 19 | Fréchet Derivatives and Global Optimality for Column-Weighted Matrix Ridge Regression |
| `TikhonovBall` | 32 | Global Solution of Frobenius-Ball Constrained Least Squares and Right-Tikhonov MMSE |
| `TikhonovSpectral` | 30 | Spectral and Variational Theory of Frobenius-Norm Tikhonov Regularization |
| `TrigEnvelope/CircularArcPolytope` | 37 | Outer Tangent-Intersection Polytopes for Circular Arcs |
| `TrigEnvelope/CosineCurvature` | 49 | Cosine Curvature Regimes and Tangent-Boundary Roots |
| `TrigEnvelope/CurvatureTrigEnvelope` | 13 | Curvature-Aware Polyhedral Trigonometric Convex Envelopes |
| `TrigEnvelope/QCTrigEnvelope` | 20 | Quadratic-Convex (QC) Trigonometric Envelopes |
| `TrigEnvelope/QuadraticMcCormick` | 38 | Quadratic McCormick Envelopes and Box-Lifted Polytope Representations |
| `TrigEnvelope/SymmetricTrigEnvelope` | 17 | Symmetric Trigonometric and Quadratic Convex Envelopes |
| `WeightedInverse` | 34 | Weighted-Norm Local Inverse Localization and Strongly Convex Envelope Differentiation |

### Discrete-Time Four-Point Rainflow Cycle Counting

`PaperLib.Optimization.Convex.Rainflow.CycleCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/Rainflow/CycleCounting.lean) · 84 public theorems · 16 definitions · 1,490 lines

Discrete-time four-point Rainflow cycle-counting operator on finite-horizon dispatch vectors `u : Fin T → ℝ`, constructing the cumulative state profile, turning-point stack filter, four-point cycle-extraction stack, signed Rainflow incidence matrix `rainflowMatrix u`, and half-cycle depth map `halfCycleDepths u = rainflowMatrix u *ᵥ u`, together with stack invariants, play-variation bridge identities, scalar homogeneity, definiteness, and low-horizon closed forms.

**Main definitions**

- `PaperLib.Rainflow.realSign`, `PaperLib.Rainflow.cumulativeProfile`: sign and cumulative state profile.
- `PaperLib.Rainflow.turningPointStep`, `PaperLib.Rainflow.turningPoints`, `PaperLib.Rainflow.fourPointReduce`, `PaperLib.Rainflow.fourPointScan`, `PaperLib.Rainflow.adjacentPairs`, `PaperLib.Rainflow.fullCyclePairs`, `PaperLib.Rainflow.residueStack`, `PaperLib.Rainflow.cyclePairs`: turning-point and four-point stack extraction.
- `PaperLib.Rainflow.intervalRow`, `PaperLib.Rainflow.rainflowMatrix`, `PaperLib.Rainflow.halfCycleDepths`: signed interval incidence rows, `T × T` Rainflow matrix `N(u)`, and half-cycle depths `ν(u) = N(u) *ᵥ u`.

**Main results**

- `PaperLib.Rainflow.playRun_turningPoints`, `PaperLib.Rainflow.isIrreducibleAlternating_residueStack`, `PaperLib.Rainflow.cyclePairs_clipped_sum_eq_playVariation`, `PaperLib.Rainflow.sum_clipped_halfCycleDepths_eq_cyclePairs_sum`: stack invariants and play-variation bridge.
- `PaperLib.Rainflow.rainflowMatrix_smul_pos`, `PaperLib.Rainflow.rainflowMatrix_neg`, `PaperLib.Rainflow.halfCycleDepths_smul`, `PaperLib.Rainflow.sum_sq_halfCycleDepths_smul`, `PaperLib.Rainflow.exists_halfCycleDepths_eq_sup_sub_inf`, `PaperLib.Rainflow.halfCycleDepths_eq_zero_iff`, `PaperLib.Rainflow.rainflowMatrix_two_pos_neg`, `PaperLib.Rainflow.rainflowMatrix_three_benchmark`, `PaperLib.Rainflow.rainflowMatrix_four_benchmark`, `PaperLib.Rainflow.rainflowMatrix_eq_near_four_benchmark`: homogeneity, definiteness, peak-range preservation, benchmarks, and local constancy.

**Sources**: [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*; [Visintin 1994](https://doi.org/10.1007/978-3-662-11557-2), *Differential Models of Hysteresis*; [Johannesson & Thomas 2001](https://doi.org/10.1023/a:1015277305308), *Extrapolation of Rainflow Matrices*; [Dressler, Hack & Krüger 1997](https://doi.org/10.1002/zamm.19970770315), *Stochastic Reconstruction of Loading Histories from a Rainflow Matrix*; [Brokate 1989](https://doi.org/10.1080/00036818908839851), *Some BV properties of the Preisach hysteresis operator*


### Play-Type Hysteresis Operators, Rainflow Reductions, and Convexity

`PaperLib.Optimization.Convex.Rainflow.PlayHysteresis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/Rainflow/PlayHysteresis.lean) · 81 public theorems · 9 definitions · 1,425 lines

Discrete play-type hysteresis operators with deadband width `r ≥ 0` on scalar trajectories `xs : List ℝ`, establishing state-band invariants, translation and reflection symmetries, idempotence and collinear turning-point elimination, the four-point Rainflow cycle-extraction identity, exact evaluation on irreducible alternating residues via unimodal nested intervals, joint continuity on `(Fin n → ℝ) × ℝ`, and convexity on `Fin n → ℝ`.

**Main definitions**

- `PaperLib.Rainflow.playStep`, `PaperLib.Rainflow.IsPlayState`, `PaperLib.Rainflow.playShift`, `PaperLib.Rainflow.playSwap`: single-step play state transition `(v, a, b)`, deadband width invariant `2 * v ≤ a + b ≤ 2 * v + r`, vertical state shift, and reflection swap.
- `PaperLib.Rainflow.playRunAux`, `PaperLib.Rainflow.playRun`, `PaperLib.Rainflow.playVariation`: list fold of the play operator from an arbitrary state, canonical initialization at the first sample `(0, -x₀, x₀)`, and cumulative play total variation.
- `PaperLib.Rainflow.adjacentRangesSum`, `PaperLib.Rainflow.IsIrreducibleAlternating`: deadband-clipped sum of consecutive absolute swings and four-point-irreducible strictly alternating turning-point sequences.

**Main results**

- `PaperLib.Rainflow.playStep_collinear`, `PaperLib.Rainflow.playRun_collinear`, `PaperLib.Rainflow.playStep_fourPoint`, `PaperLib.Rainflow.playRun_fourPoint`, `PaperLib.Rainflow.playVariation_fourPoint`: collinear intermediate-point elimination and four-point Rainflow cycle reduction.
- `PaperLib.Rainflow.playVariation_of_isIrreducibleAlternating`: exact equality between play total variation and `adjacentRangesSum` on irreducible alternating sequences.
- `PaperLib.Rainflow.continuous_playVariation_ofFn`, `PaperLib.Rainflow.convexOn_playVariation_ofFn`: joint continuity in trajectory and deadband width, and convexity in the trajectory vector.

**Sources**: [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*; [Visintin 1994](https://doi.org/10.1007/978-3-662-11557-2), *Differential Models of Hysteresis*; [Brokate 1989](https://doi.org/10.1080/00036818908839851), *Some BV properties of the Preisach hysteresis operator*; [Al Janaideh & Krejčí 2011](https://doi.org/10.1016/j.physb.2011.01.062), *An inversion formula for a Prandtl-Ishlinskii operator with time dependent thresholds*; [Johannesson & Thomas 2001](https://doi.org/10.1023/a:1015277305308), *Extrapolation of Rainflow Matrices*


### Quadratic Rainflow Cycle-Stress Convexity and Weighted Aggregation

`PaperLib.Optimization.Convex.Rainflow.StressConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/Rainflow/StressConvexity.lean) · 14 public theorems · 1 definitions · 397 lines

Quadratic Rainflow cycle-stress functional `J(u) = (1 / 2) * ∑ t, (halfCycleDepths u t) ^ 2` on finite-horizon dispatch vectors `u : Fin T → ℝ`, establishing the Shi–Xu–Tan–Kirschen–Zhang deadband integral representation `J(u) = ∫ r in 0..M, playVariation r (List.ofFn (cumulativeProfile u))`, global convexity and continuity of `J` on `Fin T → ℝ`, scalar quadratic homogeneity and definiteness, and the weighted proportional aggregation inequality with strict equality characterization.

**Main definitions**

- `PaperLib.Rainflow.quadCycleCost`: quadratic Rainflow cycle-stress functional `(1 / 2) * ∑ t, (halfCycleDepths u t) ^ 2`.

**Main results**

- `PaperLib.Rainflow.quadCycleCost_eq_integral_playVariation`: Shi–Xu–Tan–Kirschen–Zhang integral identity expressing `quadCycleCost u` as `∫ r in 0..M, playVariation r (List.ofFn (cumulativeProfile u))`.
- `PaperLib.Rainflow.convexOn_quadCycleCost`, `PaperLib.Rainflow.continuous_quadCycleCost`: global convexity and continuity of `quadCycleCost` on `Fin T → ℝ`.
- `PaperLib.Rainflow.sum_quadCycleCost_div_smul_sub`, `PaperLib.Rainflow.quadCycleCost_div_le_sum_smul`, `PaperLib.Rainflow.quadCycleCost_div_eq_sum_smul_iff`, `PaperLib.Rainflow.quadCycleCost_sum_div_le`: weighted proportional dispatch deficit identity, strict uniqueness of proportional splitting, and subadditive aggregation inequality.

**Sources**: [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Shi, Xu, Tan & Zhang 2018](https://doi.org/10.23919/acc.2018.8431814), *A Convex Cycle-based Degradation Model for Battery Energy Storage Planning and Operation*; [Johannesson & Thomas 2001](https://doi.org/10.1023/a:1015277305308), *Extrapolation of Rainflow Matrices*


### Finite-Dimensional Fenchel–Rockafellar Duality under Relative-Interior Qualification

`PaperLib.Optimization.Convex.RelativeInteriorDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/RelativeInteriorDuality.lean) · 8 public theorems · 2 definitions · 850 lines

In finite-dimensional real inner product spaces, Rockafellar's relative-interior qualification condition `∃ x₀ ∈ intrinsicInterior ℝ {x | f x ≠ ⊤}, A x₀ ∈ intrinsicInterior ℝ {w | g w ≠ ⊤}` (equivalently `intrinsicInterior ℝ (A '' dom f) ∩ intrinsicInterior ℝ (dom g) ≠ ∅`) implies strong Fenchel–Rockafellar duality, dual attainment, exact equality in the Moreau–Rockafellar subdifferential chain and sum rules, and exactness of `(f + g)⋆ = f⋆ □ g⋆` (Rockafellar, *Convex Analysis*, Theorems 31.1 and 23.8).

**Main declarations**

- `ConvexAnalysis.HasRelativeInteriorQualification`: relative-interior qualification `∃ x₀ ∈ intrinsicInterior ℝ {x | f x ≠ ⊤}, A x₀ ∈ intrinsicInterior ℝ {w | g w ≠ ⊤}`.
- `ConvexAnalysis.hasRelativeInteriorQualification_def`, `ConvexAnalysis.hasRelativeInteriorQualification_iff`, `ConvexAnalysis.hasRelativeInteriorQualification_iff_nonempty_inter`: defining formula and characterization via `intrinsicInterior ℝ (A '' dom f) ∩ intrinsicInterior ℝ (dom g) ≠ ∅`.
- `ConvexAnalysis.fenchel_rockafellar_duality_of_relativeInterior`, `ConvexAnalysis.fenchel_rockafellar_duality_id_of_relativeInterior`: finite-dimensional Fenchel–Rockafellar strong duality and dual attainment under relative-interior qualification.
- `ConvexAnalysis.subdifferential_add_comp_eq_of_relativeInterior`, `ConvexAnalysis.subdifferential_add_eq_of_relativeInterior`: Moreau–Rockafellar subdifferential chain and sum rules under relative-interior qualification.
- `ConvexAnalysis.fenchelConjugate_add_eq_infimalConv_of_relativeInterior`: exact conjugate infimal convolution `(f + g)⋆ = f⋆ □ g⋆` with attainment wherever `(f + g)⋆ y ≠ ⊤`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1979](https://doi.org/10.1112/plms/s3-39.2.331), *Directionally Lipschitzian Functions and Subdifferential Calculus*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*


### Halfspace Inequality Systems, Redundancy, Sign-Code Polyhedra, and Graph Traversal

`PaperLib.Optimization.Convex.ReluPolytope.HalfspaceSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/ReluPolytope/HalfspaceSystem.lean) · 48 public theorems · 14 definitions · 956 lines

Optimization and polyhedral geometry infrastructure for real affine halfspace arrangements, redundant inequality identification, sign-code polyhedral partitions, convex-domain one-adjacent graph connectivity, hyperplane pre-screening, and finite-graph breadth-first traversal. All results are proved under standard Lean axioms:

- **Redundant inequalities and boundary hyperplanes**: `PaperLib.Optimization.IsRedundantIneq`, `PaperLib.Optimization.isRedundantIneq_of_flipped_empty` (flipped-inequality emptiness sufficiency via $\tilde{\mathcal{R}} = \mathcal{R} \cup \hat{\mathcal{R}}$), duplicate-inequality sharpness `PaperLib.Optimization.exists_isRedundantIneq_not_flipped_empty`, and boundary hyperplanes `PaperLib.Optimization.IsBoundaryHyperplane`.
- **Sign-code polyhedra and convex-domain connectivity**: `PaperLib.Optimization.signPolytope`, bridges to `TauCeti.polyhedron`, convexity (`PaperLib.Optimization.convex_signPolytope`), closedness (`PaperLib.Optimization.isClosed_signPolytope`), point encoding `PaperLib.Optimization.encodeHalfspaces`, one-adjacency `PaperLib.Optimization.IsOneAdjacentIn`, and the convex-domain hyperplane-crossing theorem `PaperLib.Optimization.exists_oneAdjacent_closer_of_convex` yielding full graph connectedness `PaperLib.Optimization.reachable_oneAdjacentIn_of_convex`.
- **Hyperplane pre-screening and finite-graph BFS**: `PaperLib.Optimization.prescreenHyperplanes`, hypercube boxes `PaperLib.Optimization.hypercubeBox`, one-step soundness `PaperLib.Optimization.mem_prescreenHyperplanes_of_oneAdjacentIn`, well-founded finite-graph BFS `PaperLib.Optimization.bfsTraverse` (`PaperLib.Optimization.mem_bfsTraverse_iff`), and complete convex-domain halfspace traversal `PaperLib.Optimization.bfsTraverseHalfspaces` with cardinality bound `PaperLib.Optimization.card_bfsTraverseHalfspaces_le`.
- **Nontrivial `Fin 2 → ℝ` witnesses**: explicit non-vacuity and separation examples.

**Main declarations**

- `PaperLib.Optimization.IsRedundantIneq`, `PaperLib.Optimization.isRedundantIneq_def`, `PaperLib.Optimization.isRedundantIneq_iff`, `PaperLib.Optimization.isRedundantIneq_of_flipped_empty`, `PaperLib.Optimization.exists_isRedundantIneq_not_flipped_empty`.
- `PaperLib.Optimization.evalAffine`, `PaperLib.Optimization.signedAffine`, `PaperLib.Optimization.signPolytope`, `PaperLib.Optimization.signPolytope_eq_tauCeti_polyhedron`, `PaperLib.Optimization.convex_signPolytope`, `PaperLib.Optimization.isClosed_signPolytope`, `PaperLib.Optimization.encodeHalfspaces`, `PaperLib.Optimization.mem_signPolytope_encodeHalfspaces`, `PaperLib.Optimization.iUnion_signPolytope_eq_univ`.
- `PaperLib.Optimization.flipBit`, `PaperLib.Optimization.IsBoundaryHyperplane`, `PaperLib.Optimization.IsOneAdjacentIn`, `PaperLib.Optimization.exists_oneAdjacent_closer_of_convex`, `PaperLib.Optimization.reachable_oneAdjacentIn_of_convex`.
- `PaperLib.Optimization.hypercubeBox`, `PaperLib.Optimization.convex_hypercubeBox`, `PaperLib.Optimization.isCompact_hypercubeBox`, `PaperLib.Optimization.prescreenHyperplanes`, `PaperLib.Optimization.mem_prescreenHyperplanes_of_oneAdjacentIn`.
- `PaperLib.Optimization.bfsTraverse`, `PaperLib.Optimization.mem_bfsTraverse_iff`, `PaperLib.Optimization.card_bfsTraverse_boolFun_le`, `PaperLib.Optimization.bfsTraverseHalfspaces`, `PaperLib.Optimization.mem_bfsTraverseHalfspaces_iff`, `PaperLib.Optimization.exists_mem_bfsTraverseHalfspaces_mem`, `PaperLib.Optimization.card_bfsTraverseHalfspaces_le`.

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Anderson, Huchette, Ma et al. 2020](https://doi.org/10.1007/s10107-020-01474-5), *Strong mixed-integer programming formulations for trained neural networks*; [Grimstad & Andersson 2019](https://doi.org/10.1016/j.compchemeng.2019.106580), *ReLU networks as surrogate models in mixed-integer linear programs*; [Zaslavsky 1975](https://doi.org/10.1090/memo/0154), *Facing up to arrangements: face-count formulas for partitions of space by hyperplanes*


### Hierarchical Local Polytopes and Prefix-Passing Traversal for ReLU MLPs

`PaperLib.Optimization.Convex.ReluPolytope.Multilayer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/ReluPolytope/Multilayer.lean) · 50 public theorems · 27 definitions · 1,063 lines

Optimization and geometric infrastructure for multilayer ReLU neural networks (`TauCeti.Neuromanifold.MLPSpec ℝ (L + 1)`), their hierarchical polyhedral decompositions, recursive effective affine models, and prefix-passing breadth-first traversal on convex domains. All results are proved under standard Lean axioms:

- **ReLU MLP specification and continuity**: `PaperLib.Optimization.reluSpec`, prefix continuity `PaperLib.Optimization.continuous_evalPrefix_relu`, global continuity `PaperLib.Optimization.continuous_realize_relu`, and prefix activation codes `PaperLib.Optimization.ReluPrefixCode` and `PaperLib.Optimization.ReluCode`.
- **Recursive effective weights and local linear models**: `PaperLib.Optimization.effSystem`, `PaperLib.Optimization.effWeight`, `PaperLib.Optimization.effBias`, `PaperLib.Optimization.maskedWeight`, `PaperLib.Optimization.maskedBias`, `PaperLib.Optimization.localOutWeight`, `PaperLib.Optimization.localOutBias`, hierarchical local polytopes `PaperLib.Optimization.localPolytope` (with convexity `PaperLib.Optimization.convex_localPolytope` and closedness `PaperLib.Optimization.isClosed_localPolytope`), hierarchical point encoding `PaperLib.Optimization.encodeRelu`, and exact local affine representation `PaperLib.Optimization.realize_eq_localOut_of_mem_localPolytope`.
- **Hierarchical adjacency and prefix-passing BFS traversal**: level-wise one-adjacency `PaperLib.Optimization.IsLevelOneAdjacent` with convex-domain prefix connectivity `PaperLib.Optimization.reachable_isLevelOneAdjacent_of_convex`, prefix-passing hierarchical BFS `PaperLib.Optimization.hierarchicalTraverse` with complete convex-domain thoroughness `PaperLib.Optimization.mem_hierarchicalTraverse_iff` and point coverage `PaperLib.Optimization.exists_mem_hierarchicalTraverse_mem`.
- **Non-vacuity witness**: concrete 2-hidden-layer ReLU MLP `example` on `Fin 2 → ℝ` realizing `x ↦ Real.relu (Real.relu (x 0) + Real.relu (x 1) - 1)`.

**Main declarations**

- `PaperLib.Optimization.reluSpec`, `PaperLib.Optimization.continuous_evalPrefix_relu`, `PaperLib.Optimization.continuous_realize_relu`, `PaperLib.Optimization.ReluPrefixCode`, `PaperLib.Optimization.ReluCode`, `PaperLib.Optimization.snocCode`, `PaperLib.Optimization.initCode`, `PaperLib.Optimization.lastCode`.
- `PaperLib.Optimization.maskRows`, `PaperLib.Optimization.maskVec`, `PaperLib.Optimization.effSystem`, `PaperLib.Optimization.effWeight`, `PaperLib.Optimization.effBias`, `PaperLib.Optimization.maskedWeight`, `PaperLib.Optimization.maskedBias`, `PaperLib.Optimization.localOutWeight`, `PaperLib.Optimization.localOutBias`, `PaperLib.Optimization.localPolytope`, `PaperLib.Optimization.convex_localPolytope`, `PaperLib.Optimization.isClosed_localPolytope`, `PaperLib.Optimization.encodeReluPrefix`, `PaperLib.Optimization.encodeRelu`, `PaperLib.Optimization.mem_localPolytope_encodeRelu`, `PaperLib.Optimization.realize_eq_localOut_of_mem_localPolytope`.
- `PaperLib.Optimization.IsLevelOneAdjacent`, `PaperLib.Optimization.isLevelOneAdjacent_symm`, `PaperLib.Optimization.reachable_isLevelOneAdjacent_of_convex`, `PaperLib.Optimization.hierarchicalTraverse`, `PaperLib.Optimization.mem_hierarchicalTraverse_iff`, `PaperLib.Optimization.exists_mem_hierarchicalTraverse_mem`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Anderson, Huchette, Ma et al. 2020](https://doi.org/10.1007/s10107-020-01474-5), *Strong mixed-integer programming formulations for trained neural networks*; [Grimstad & Andersson 2019](https://doi.org/10.1016/j.compchemeng.2019.106580), *ReLU networks as surrogate models in mixed-integer linear programs*


### Separable Concave Resource Allocation under Two-Threshold Tariffs

`PaperLib.Optimization.Convex.SeparableTariff.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SeparableTariff/Basic.lean) · 32 public theorems · 3 definitions · 739 lines

Foundational convex-analytic and variational theory for separable strictly concave resource allocation on box domains under two-threshold piecewise-linear tariffs:

1. **Box Projection / Clamping (`PaperLib.SeparableTariff.clampBox`)**:
- `clampBox`, `clampBox_def`, `clampBox_apply`, `clampBox_mem_Icc`, `clampBox_eq_self`, `clampBox_eq_left`, `clampBox_eq_right`, `monotone_clampBox`, `continuous_clampBox`, and `clampBox_clampBox_eq_inter`.
2. **1D Strictly Concave Surplus Maximization on `[a, b]`**:
- `concaveOn_sub_linear_mul` and `strictConcaveOn_sub_linear_mul`: preservation of concavity and strict concavity under linear price subtraction `x ↦ u x - p * x`.
- `le_add_deriv_mul_sub_of_concaveOn` and `lt_add_deriv_mul_sub_of_strictConcaveOn`: first-order tangent upper bounds on convex sets `C : Set ℝ` via within-set derivatives and midpoint strict concavity.
- `deriv_antitoneOn_of_concaveOn`: antitonicity of within-interval derivatives on `Set.Icc a b`.
- `sub_mul_le_clampBox_of_strictConcaveOn`, `sub_mul_lt_clampBox_of_strictConcaveOn`, and `eq_clampBox_of_isMaxOn_sub_mul`: global optimality, strict suboptimality, and uniqueness of the clamped inverse-marginal-utility response on `Set.Icc a b`.
3. **Separable Product-Box Maximization**:
- `antitone_clampBox_comp` and `continuous_clampBox_comp`: antitonicity and continuity of clamped antitone demand responses.
- `sum_sub_sum_mul_le_clampBox` and `eq_clampBox_of_isMaxOn_sum_sub`: global optimality and uniqueness over product boxes `Set.pi Set.univ fun k ↦ Set.Icc (a k) (b k)`.
4. **Two-Threshold Piecewise-Linear Tariff**:
- `twoThresholdRate`, `twoThresholdRate_def`, `twoThresholdRate_apply`, `twoThresholdCost`, `twoThresholdCost_def`, `twoThresholdCost_apply`, `twoThresholdCost_eq_max`, `convexOn_twoThresholdCost`, `continuous_twoThresholdCost`, and `mul_sub_le_twoThresholdCost_sub`.
5. **Antitone Market-Clearing Root Existence and Summand Uniqueness**:
- `exists_antitone_root_Icc` and `antitone_sum_summand_eq_of_sum_eq`.
6. **Concrete `Fin 2` Witness**:
- `exists_separableTariff_witness_fin2`.

**Main declarations**

- All public declarations below live in `namespace PaperLib.SeparableTariff`:
- `clampBox`, `clampBox_def`, `clampBox_apply`, `clampBox_mem_Icc`, `clampBox_eq_self`, `clampBox_eq_left`, `clampBox_eq_right`, `monotone_clampBox`, `continuous_clampBox`, `clampBox_clampBox_eq_inter`.
- `concaveOn_sub_linear_mul`, `strictConcaveOn_sub_linear_mul`, `le_add_deriv_mul_sub_of_concaveOn`, `lt_add_deriv_mul_sub_of_strictConcaveOn`, `deriv_antitoneOn_of_concaveOn`, `sub_mul_le_clampBox_of_strictConcaveOn`, `sub_mul_lt_clampBox_of_strictConcaveOn`, `eq_clampBox_of_isMaxOn_sub_mul`.
- `antitone_clampBox_comp`, `continuous_clampBox_comp`, `sum_sub_sum_mul_le_clampBox`, `eq_clampBox_of_isMaxOn_sum_sub`.
- `twoThresholdRate`, `twoThresholdRate_def`, `twoThresholdRate_apply`, `twoThresholdCost`, `twoThresholdCost_def`, `twoThresholdCost_apply`, `twoThresholdCost_eq_max`, `convexOn_twoThresholdCost`, `continuous_twoThresholdCost`, `mul_sub_le_twoThresholdCost_sub`.
- `exists_antitone_root_Icc`, `antitone_sum_summand_eq_of_sum_eq`.
- `exists_separableTariff_witness_fin2`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Patriksson 2006](https://doi.org/10.1016/j.ejor.2006.12.006), *A survey on the continuous nonlinear resource allocation problem*; [Brucker 1984](https://doi.org/10.1016/0167-6377(84)90010-5), *An O(n) algorithm for quadratic knapsack problems*


### Slater Duality for Inequality-Constrained Convex Programs

`PaperLib.Optimization.Convex.SlaterDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SlaterDuality.lean) · 41 public theorems · 9 definitions · 840 lines

Flags: 3 formalization caveats

Lagrangian value duality (weak duality, dual attainment without requiring primal minimizer existence, strong zero-duality-gap theorem under Slater's constraint qualification) for finite systems of convex inequality constraints on an arbitrary real vector space, together with the dual concave maximization formulation and strict duality-gap sharpness witnesses.

**Main declarations**

- `Optimization.ineqPrimalVal`, `Optimization.ineqDualFun`, `Optimization.ineqDualDomain`, `Optimization.ineqDualVal`: primal value, Lagrangian dual function, effective nonnegative dual domain, and dual value for convex inequality minimization `inf_{x ∈ C, g x ≤ 0} f₀ x`.
- `Optimization.convex_ineqDualDomain`, `Optimization.concaveOn_ineqDualFun`, `Optimization.ineqDualFun_le_ineqPrimalVal`, `Optimization.ineqDualVal_le_ineqPrimalVal`: convexity of the dual domain, concavity of the dual function, and weak duality.
- `Optimization.exists_ineqDual_attainment_of_hasSlaterCondition`, `Optimization.ineqDualVal_eq_ineqPrimalVal_of_hasSlaterCondition`: Slater dual attainment and zero duality gap without assuming primal minimizer attainment.
- `Optimization.concaveIneqLagrangian`, `Optimization.concaveIneqPrimalVal`, `Optimization.concaveIneqDualFun`, `Optimization.concaveIneqDualDomain`, `Optimization.concaveIneqDualVal`, `Optimization.concaveIneqPrimalVal_le_concaveIneqDualFun`, `Optimization.concaveIneqPrimalVal_le_concaveIneqDualVal`, `Optimization.exists_concaveIneqDual_attainment_of_hasSlaterCondition`, `Optimization.concaveIneqDualVal_eq_concaveIneqPrimalVal_of_hasSlaterCondition`: corresponding weak and strong Slater duality for concave maximization `sup_{x ∈ C, g x ≤ 0} f₀ x`.
- `Optimization.exists_slater_strong_duality_real`, `Optimization.slater_strict_duality_gap_real`: concrete real witnesses for Slater strong duality (including unattained primal infimum) and a strict duality gap when Slater's condition fails.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar 1979](https://doi.org/10.1112/plms/s3-39.2.331), *Directionally Lipschitzian Functions and Subdifferential Calculus*; [Calafiore & Campi 2004](https://doi.org/10.1007/s10107-003-0499-y), *Uncertain convex programs: randomized solutions and confidence levels*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*


### Smooth and Strongly Convex Interpolation

`PaperLib.Optimization.Convex.SmoothInterpolation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SmoothInterpolation/Basic.lean) · 38 public theorems · 2 definitions · 1,015 lines

Flags: 2 formalization caveats

Exact finite-point interpolation conditions of Taylor–Hendrickx–Glineur for globally convex `L`-smooth functions and `μ`-strongly convex `L`-smooth functions on arbitrary real inner product spaces (without completeness or finite-dimensionality assumptions), proved via Hilbert-space Moreau–Yosida regularization and orthogonal subspace projection, together with Gram-matrix positive-semidefinite reformulations and `[Nontrivial]` non-vacuity and sharpness witnesses.

**Main definitions**

- `PaperLib.Optimization.IsSmoothConvexInterpolable`: Taylor–Hendrickx–Glineur `L`-smooth convex interpolation predicate on a real inner product space.
- `PaperLib.Optimization.IsSmoothStronglyConvexInterpolable`: Taylor–Hendrickx–Glineur `(μ, L)`-smooth strongly convex interpolation predicate on a real inner product space.

**Main results**

- `PaperLib.Optimization.eq_of_isSmoothConvexInterpolable`, `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_zero_iff`, `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_iff_shift`, `PaperLib.Optimization.eq_of_isSmoothStronglyConvexInterpolable`, `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_iff_expanded`, and parameter monotonicity / affine, scaling, reindexing, and isometry invariances.
- `PaperLib.Optimization.isSmoothConvexInterpolable_of_convexOn_hasLipschitzGrad`, `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_of_strongConvexOn_hasLipschitzGrad`: necessity on arbitrary real inner product spaces.
- `exists_convexOn_hasLipschitzGrad_of_isSmoothConvexInterpolable`, `exists_strongConvexOn_hasLipschitzGrad_of_isSmoothStronglyConvexInterpolable`, `isSmoothConvexInterpolable_iff_exists_convexOn_hasLipschitzGrad`, `isSmoothStronglyConvexInterpolable_iff_exists_strongConvexOn_hasLipschitzGrad` (in `PaperLib.Optimization`): sufficiency and exact `_iff` extension characterizations.
- `PaperLib.Optimization.exists_euclideanSpace_inner_eq_of_posSemidef_of_rank_le`, `PaperLib.Optimization.exists_euclideanSpace_inner_eq_of_posSemidef`, `PaperLib.Optimization.posSemidef_and_rank_le_iff_exists_euclideanSpace_inner_eq`, `PaperLib.Optimization.posSemidef_iff_exists_euclideanSpace_inner_eq`, `PaperLib.Optimization.isSmoothConvexInterpolable_gram_iff`, `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_gram_iff`.
- `PaperLib.Optimization.exists_nontrivial_isSmoothConvexInterpolable`, `PaperLib.Optimization.exists_nontrivial_isSmoothStronglyConvexInterpolable`, `PaperLib.Optimization.exists_nontrivial_cocoercive_not_isSmoothConvexInterpolable`, `PaperLib.Optimization.exists_nontrivial_not_isSmoothStronglyConvexInterpolable`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Taylor, Hendrickx & Glineur 2016](https://doi.org/10.1007/s10107-016-1009-3), *Smooth strongly convex interpolation and exact worst-case performance of first-order methods*; [Drori & Teboulle 2013](https://doi.org/10.1007/s10107-013-0653-0), *Performance of first-order methods for smooth convex minimization: a novel approach*


### Moreau–Yosida Envelope for Smooth Strongly Convex Interpolation

`PaperLib.Optimization.Convex.SmoothInterpolation.MoreauEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SmoothInterpolation/MoreauEnvelope.lean) · 19 public theorems · 3 definitions · 722 lines

Explicit Moreau–Yosida envelope construction for smooth strongly convex interpolation (`PaperLib.Optimization.IsSmoothStronglyConvexInterpolable` from `PaperLib.Optimization.Convex.SmoothInterpolation.Basic`) over arbitrary—possibly infinite or empty—index types `I` on any real Hilbert space `H`, together with convex conjugate duality and non-vacuity/sharpness witnesses (Drori and Teboulle; Taylor, Hendrickx, and Glineur):

- **Quadratic tilt reduction**: `PaperLib.Optimization.tiltedSmoothBregman_bound`, `PaperLib.Optimization.convexOn_and_hasLipschitzGrad_sub_quad`, `PaperLib.Optimization.strongConvexOn_and_hasLipschitzGrad_add_quad`, and `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_iff_tilted` reducing $(\mu, L)$-strongly convex $L$-smooth functions and data families to $(0, L - \mu)$-convex $(L - \mu)$-smooth ones on any real inner product space.
- **Necessity & co-coercive inequality**: `PaperLib.Optimization.smooth_strongly_convex_bregman_bound`, `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_of_smooth_strongConvex`, and `PaperLib.Optimization.IsSmoothStronglyConvexInterpolable.inner_grad_sub_ge` on arbitrary real inner product spaces (without completeness or finite dimensionality).
- **Explicit Moreau–Yosida interpolating envelope & sufficiency**: `PaperLib.Optimization.smoothConvexBasePotential`, `PaperLib.Optimization.smoothConvexInterpEnvelope`, `PaperLib.Optimization.smoothConvexInterpGrad`, `PaperLib.Optimization.exists_smooth_convex_interpolant_of_zero`, and the full two-way equivalence `PaperLib.Optimization.exists_smooth_strongly_convex_interpolant_iff` on any real Hilbert space $H$ and arbitrary (possibly infinite or empty) index type $I$.
- **Convex conjugate duality**: `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_dual_iff` exchanging $(\mu, L)$-interpolability of $\{(x_i, g_i, f_i)\}_{i \in I}$ with $(L^{-1}, \mu^{-1})$-interpolability of $\{(g_i, x_i, \langle g_i, x_i \rangle - f_i)\}_{i \in I}$ for $0 < \mu < L$.
- **Non-vacuity & sharpness witnesses**: `PaperLib.Optimization.exists_nontrivial_smoothStronglyConvexInterpolable` and `PaperLib.Optimization.exists_naive_bounds_not_smoothStronglyConvexInterpolable` refuting naive supporting-hyperplane plus quadratic-upper-bound conditions on any nontrivial Hilbert space.

**Main definitions**

- `PaperLib.Optimization.smoothConvexBasePotential`: piecewise-affine extended-real base potential.
- `PaperLib.Optimization.smoothConvexInterpEnvelope`: minimal `M`-smooth convex interpolating Moreau–Yosida envelope.
- `PaperLib.Optimization.smoothConvexInterpGrad`: Riesz gradient of the interpolating envelope.

**Main results**

- `PaperLib.Optimization.tiltedSmoothBregman_bound`, `PaperLib.Optimization.convexOn_and_hasLipschitzGrad_sub_quad`, `PaperLib.Optimization.strongConvexOn_and_hasLipschitzGrad_add_quad`, `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_iff_tilted`
- `PaperLib.Optimization.smooth_strongly_convex_bregman_bound`, `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_of_smooth_strongConvex`, `PaperLib.Optimization.IsSmoothStronglyConvexInterpolable.inner_grad_sub_ge`
- `PaperLib.Optimization.exists_smooth_convex_interpolant_of_zero`, `PaperLib.Optimization.exists_smooth_strongly_convex_interpolant_of_interpolable`, `PaperLib.Optimization.exists_smooth_strongly_convex_interpolant_iff`
- `PaperLib.Optimization.isSmoothStronglyConvexInterpolable_dual_iff`
- `PaperLib.Optimization.exists_nontrivial_smoothStronglyConvexInterpolable`, `PaperLib.Optimization.exists_naive_bounds_not_smoothStronglyConvexInterpolable`

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Taylor, Hendrickx & Glineur 2016](https://doi.org/10.1007/s10107-016-1009-3), *Smooth strongly convex interpolation and exact worst-case performance of first-order methods*; [Lemaréchal & Sagastizábal 1997](https://doi.org/10.1137/s1052623494267127), *Practical Aspects of the Moreau--Yosida Regularization: Theoretical Preliminaries*; [Drori & Teboulle 2013](https://doi.org/10.1007/s10107-013-0653-0), *Performance of first-order methods for smooth convex minimization: a novel approach*


### Core Space-Time Market Clearing Carriers and Primal Formulation

`PaperLib.Optimization.Convex.SpaceTimeMarket.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SpaceTimeMarket/Basic.lean) · 59 public theorems · 19 definitions · 802 lines

Core network structures, spatial and temporal market specializations, directed transmission edges, primal linear programming formulation, zero-allocation feasibility, objective boundedness, single-link capacity perturbation operators, and a non-degenerate optimal market witness for space-time electricity market clearing with virtual load-shifting links. All declarations are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `Optimization.SpaceTimeMarket`, `Optimization.VirtualLink`, `Optimization.SpaceTimeMarket.Nonneg`, `Optimization.SpaceTimeMarket.nonneg_def`, `Optimization.SpaceTimeMarket.nonneg_iff`, `Optimization.AreNonnegVirtualLinks`, `Optimization.areNonnegVirtualLinks_def`, `Optimization.areNonnegVirtualLinks_iff`: space-time electricity market network, virtual links, and standing nonnegativity conditions.
- `Optimization.SpaceTimeMarket.ofSpatial`, `Optimization.SpaceTimeMarket.nonneg_ofSpatial_iff`, `Optimization.SpaceTimeMarket.ofTemporal`, `Optimization.SpaceTimeMarket.nonneg_ofTemporal_iff`: single-period spatial and single-bus multi-period temporal market specializations.
- `Optimization.STDirEdge`, `Optimization.stDirSnd`, `Optimization.stDirRec`, `Optimization.stDirBidPrice`, `Optimization.STPrimalSol`, `Optimization.STPrimalSol.zero`, `Optimization.withdrawnLoad`, `Optimization.IsSTInnerFeasible`, `Optimization.IsSTPrimalFeasible`, `Optimization.IsSTPrimalFeasible.to_isSTInnerFeasible`, `Optimization.stPrimalObj`, `Optimization.stSocialSurplus`, `Optimization.IsSTPrimalOptimal`: directed transmission edges and space-time primal market clearing formulation.
- `Optimization.zero_isSTPrimalFeasible`, `Optimization.bddBelow_stPrimalObj`: zero-allocation primal feasibility and lower boundedness of the primal objective.
- `Optimization.expandVirtualLinkCap`, `Optimization.expandVirtualLinkCap_zero`, `Optimization.expandVirtualLinkCap_add`: single-link capacity perturbation operator and additive semigroup laws.
- `Optimization.SpaceTimeMarket.exists_nonneg_primalOptimal`: non-degenerate concrete witness inhabiting `SpaceTimeMarket.Nonneg`, `AreNonnegVirtualLinks`, and `IsSTPrimalOptimal` with strictly positive social surplus.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bertsimas & Tsitsiklis 2023](https://doi.org/10.1142/13457), *Introduction to Linear Optimization*; [Dantzig & Wolfe 1960](https://doi.org/10.1287/opre.8.1.101), *Decomposition Principle for Linear Programs*; [Lübbecke & Desrosiers 2005](https://doi.org/10.1287/opre.1050.0234), *Selected Topics in Column Generation*


### Simplicial Support Complexes, Generalized Nullspace Property, and Sparse Recovery

`PaperLib.Optimization.Convex.SparseRecovery.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SparseRecovery/Basic.lean) · 87 public theorems · 21 definitions · 1,417 lines

Flags: 1 formalization caveat

This module develops generalized sparse recovery over finite coordinate index types $\iota$ and simplicial support complexes $\Delta \subseteq 2^\iota$:

1. **Simplicial support complexes and cardinality complexes**: `PaperLib.Optimization.SimplicialSupportComplex`, its `SetLike` and `PartialOrder` instances, and `PaperLib.Optimization.cardSupportComplex`.
2. **Sparse coordinate cones**: `PaperLib.Optimization.sparseCone`, closure under negation and scalar multiplication, and equivalence with `Matrix.IsSparseVec` on `PaperLib.Optimization.cardSupportComplex`.
3. **Product support complexes**: `PaperLib.Optimization.tupleSupportFaces`, `PaperLib.Optimization.flattenFinset`, `PaperLib.Optimization.fiberFinset`, `PaperLib.Optimization.piSupportOrderIso`, `PaperLib.Optimization.piSupportComplex`, and additive $\ell_1$ decompositions (`PaperLib.Optimization.vecL1Norm_uncurry`, `PaperLib.Optimization.vecL1NormOn_piSupportOrderIso`, `PaperLib.Optimization.vecL1NormCompl_piSupportOrderIso`).
4. **Generalized nullspace property and nullspace constant**: `PaperLib.Optimization.HasGenNullspaceProp`, `PaperLib.Matrix.HasGenNullspaceProp`, `PaperLib.Matrix.HasNullspaceProp`, `PaperLib.Optimization.nullspaceConstant`, `PaperLib.Matrix.nullspaceConstant`, compactness attainment on the $\ell_1$ unit sphere (`PaperLib.Optimization.exists_unit_l1_eq_nullspaceConstant`), and the unconditional equivalence `PaperLib.Optimization.hasGenNullspaceProp_iff_nullspaceConstant_lt`.
5. **Basis Pursuit unique recovery and $\Delta$-injectivity**: `PaperLib.Optimization.IsBasisPursuitUnique`, `PaperLib.Optimization.isBasisPursuitUnique_iff_hasGenNullspaceProp`, `PaperLib.Optimization.isBasisPursuitUnique_iff_unique_argmin`, `PaperLib.Optimization.colSubmatrix`, `PaperLib.Optimization.IsDeltaInjective`, and `PaperLib.Optimization.isDeltaInjective_iff_ker_colSubmatrix`.
6. **Mutual coherence sufficient condition**: `PaperLib.Matrix.hasNullspaceProp_of_mutualCoherence` and `PaperLib.Matrix.HasBoundedMutualCoherence.mutualCoherence_le` (building on `Matrix.mutualCoherence` from `PaperLib.LinearAlgebra.Matrix.Spark`).
7. **Concrete non-vacuity and sharpness witnesses**: `PaperLib.Optimization.nspPosMatrix`, `PaperLib.Optimization.nspTightMatrix`, and `PaperLib.Optimization.unequalNormMatrix`.

**Main declarations**

- `PaperLib.Optimization.SimplicialSupportComplex`, `PaperLib.Optimization.cardSupportComplex`, `PaperLib.Optimization.sparseCone`, `PaperLib.Optimization.piSupportOrderIso`, `PaperLib.Optimization.piSupportComplex`.
- `PaperLib.Optimization.HasGenNullspaceProp`, `PaperLib.Matrix.HasGenNullspaceProp`, `PaperLib.Matrix.HasNullspaceProp`, `PaperLib.Optimization.nullspaceConstant`, `PaperLib.Matrix.nullspaceConstant`, `PaperLib.Optimization.exists_unit_l1_eq_nullspaceConstant`, `PaperLib.Optimization.hasGenNullspaceProp_iff_nullspaceConstant_lt`.
- `PaperLib.Optimization.IsBasisPursuitUnique`, `PaperLib.Optimization.isBasisPursuitUnique_iff_hasGenNullspaceProp`, `PaperLib.Optimization.isBasisPursuitUnique_iff_unique_argmin`, `PaperLib.Optimization.colSubmatrix`, `PaperLib.Optimization.IsDeltaInjective`, `PaperLib.Optimization.isDeltaInjective_iff_ker_colSubmatrix`.
- `PaperLib.Matrix.hasNullspaceProp_of_mutualCoherence`, `PaperLib.Matrix.HasBoundedMutualCoherence.mutualCoherence_le`.
- `PaperLib.Optimization.nspPosMatrix`, `PaperLib.Optimization.nspTightMatrix`, `PaperLib.Optimization.unequalNormMatrix`.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Hastie, Tibshirani & Wainwright 2015](https://doi.org/10.1201/b18401), *Statistical Learning with Sparsity*; [Cohen, Dahmen & DeVore 2008](https://doi.org/10.1090/s0894-0347-08-00610-3), *Compressed sensing and best k-term approximation*; [Donoho & Elad 2003](https://doi.org/10.1073/pnas.0437847100), *Optimally sparse representation in general (nonorthogonal) dictionaries via l1 minimization*; [Baraniuk, Cevher, Duarte & Hegde 2010](https://doi.org/10.1109/tit.2010.2040894), *Model-Based Compressive Sensing*


### Linear Maximization over Euclidean Ball-Slab Intersections

`PaperLib.Optimization.Convex.SphereSlab` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SphereSlab.lean) · 21 public theorems · 5 definitions · 1,087 lines

Flags: 2 formalization caveats

Closed-form linear maximization over the intersection of a closed Euclidean ball and a hyperplane slab in an arbitrary real inner product space, together with trigonometric and algebraic simplifications, constructive attainment without finite-dimensionality or compactness assumptions, and concrete rational Pythagorean witnesses in `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)`.

**Main declarations**

- **Feasible ball-slab set and geometry**: `PaperLib.Optimization.sphereSlabSet`, `PaperLib.Optimization.sphereSlabSet_def`, `PaperLib.Optimization.mem_sphereSlabSet_iff`, `PaperLib.Optimization.norm_le_of_mem_sphereSlabSet`, `PaperLib.Optimization.inner_le_of_mem_sphereSlabSet`, `PaperLib.Optimization.le_inner_of_mem_sphereSlabSet`, `PaperLib.Optimization.convex_sphereSlabSet`, `PaperLib.Optimization.isClosed_sphereSlabSet`, `PaperLib.Optimization.isCompact_sphereSlabSet`, `PaperLib.Optimization.sphereSlabSet_nonempty`.
- **Linear maximization value**: `PaperLib.Optimization.sphereSlabMaxVal`, `PaperLib.Optimization.sphereSlabMaxVal_def`, `PaperLib.Optimization.bddAbove_image_inner_sphereSlabSet`, `PaperLib.Optimization.inner_le_sphereSlabMaxVal`.
- **Directional normalized distance and equivalences**: `PaperLib.Optimization.sphereSlabMaxDir`, `PaperLib.Optimization.sphereSlabMaxDir_def`, `PaperLib.Optimization.sphereSlabMaxDir_eq_trig`, `PaperLib.Optimization.sphereSlabMaxDir_eq_core`, `PaperLib.Optimization.sphereSlabMaxDir_smul_left_of_pos`.
- **Closed-form maximization and attainment**: `PaperLib.Optimization.inner_le_sphereSlabMaxDir_mul_norm`, `PaperLib.Optimization.exists_mem_sphereSlabSet_inner_eq`, `PaperLib.Optimization.sphereSlabMaxVal_eq`, `PaperLib.Optimization.isGreatest_inner_sphereSlabSet`, `PaperLib.Optimization.sphereSlabMaxVal_smul_left_of_nonneg`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*; [Burer & Anstreicher 2013](https://doi.org/10.1137/110826862), *Second-Order-Cone Constraints for Extended Trust-Region Subproblems*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*


### State-Space Barycenters and Cantor Diagonal Subsequence Extraction

`PaperLib.Optimization.Convex.StateSpace.Barycenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/StateSpace/Barycenter.lean) · 13 public theorems · 6 definitions · 386 lines

Barycenter maps on compact convex state spaces and Cantor diagonal subsequence extraction on countable products of compact sets in first-countable topological spaces.

**Main definitions**

- `PaperLib.Optimization.StateSpace.stateBarycenter`: barycenter of a Borel probability measure on a compact convex state space `K` in a finite-dimensional Hausdorff real TVS.
- `PaperLib.Optimization.StateSpace.prodStateBarycenter`: componentwise barycenter on a binary product `K_A × K_B` via marginalization.
- `PaperLib.Optimization.StateSpace.piStateBarycenter`: coordinatewise barycenter on a finite product `∀ i : Fin m, K i` via the `i`-th marginal.

**Main results**

- `PaperLib.Optimization.StateSpace.evalState_stateBarycenter`, `PaperLib.Optimization.StateSpace.eval_stateBarycenter`, `PaperLib.Optimization.StateSpace.stateBarycenter_dirac`, and `PaperLib.Optimization.StateSpace.continuous_stateBarycenter`: affine characterization, Dirac evaluation, and weak-topology continuity of the barycenter map.
- `PaperLib.Optimization.StateSpace.prodStateBarycenter_def`, `PaperLib.Optimization.StateSpace.prodStateBarycenter_fst`, `PaperLib.Optimization.StateSpace.prodStateBarycenter_snd`, and `PaperLib.Optimization.StateSpace.continuous_prodStateBarycenter`: coordinate formulas and weak-topology continuity for binary product state spaces.
- `PaperLib.Optimization.StateSpace.piStateBarycenter_def`, `PaperLib.Optimization.StateSpace.piStateBarycenter_apply`, and `PaperLib.Optimization.StateSpace.continuous_piStateBarycenter`: coordinate evaluation and weak-topology continuity for finite product state spaces.
- `PaperLib.Optimization.StateSpace.exists_diagonal_subseq_tendsto`: Cantor diagonal subsequence extraction in countable products of compact sets in first-countable topological spaces.
- `PaperLib.Optimization.StateSpace.stateBarycenter_stdSimplex`: barycentric coordinate formula on `PaperLib.Optimization.StateSpace.stdSimplex`.

**Literature-linked results**

- *theorem, close match* — Affine-functional expectation identity, Dirac recovery, weak-topology continuity of state barycenters, standard-simplex specialization, and Cantor diagonal subsequence extraction. (13 declarations; Namioka & Phelps 1969; Barrett & Leifer 2009)

**Sources**: [Alfsen 1971](https://doi.org/10.1007/978-3-642-65009-3), *Compact Convex Sets and Boundary Integrals*; [Phelps 2001](https://doi.org/10.1007/b76887), *Lectures on Choquet’s Theorem*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Namioka & Phelps 1969](https://doi.org/10.2140/pjm.1969.31.469), *Tensor products of compact convex sets*; [Barrett & Leifer 2009](https://doi.org/10.1088/1367-2630/11/3/033024), *The de Finetti theorem for test spaces*


### Composite $n$-Copy State Spaces, Symmetries, Marginalization, and Polynomial Lifts

`PaperLib.Optimization.Convex.StateSpace.CompositeCopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/StateSpace/CompositeCopy.lean) · 63 public theorems · 26 definitions · 1,493 lines

Foundational theory for composite multi-copy state spaces, permutation symmetries, partial-trace marginalization, bi-affine and multipartite polynomial tensor lifts, and simplex-distribution isomorphisms.

**Main definitions**

- `PaperLib.Optimization.StateSpace.bipartiteCopyPairing`, `PaperLib.Optimization.StateSpace.bipartiteCopySet`, `PaperLib.Optimization.StateSpace.bipartiteCopySpace`, `PaperLib.Optimization.StateSpace.multipartiteCopyPairing`, `PaperLib.Optimization.StateSpace.multipartiteCopySet`, `PaperLib.Optimization.StateSpace.multipartiteCopySpace`: bipartite and multipartite $n$-copy maximal tensor products and pairings.
- `PaperLib.Optimization.StateSpace.permAction`, `PaperLib.Optimization.StateSpace.bipartitePermAction`, `PaperLib.Optimization.StateSpace.multipartitePermAction`: permutation actions on tensor copies.
- `PaperLib.Optimization.StateSpace.marginalMap`, `PaperLib.Optimization.StateSpace.bipartiteMarginal`, `PaperLib.Optimization.StateSpace.multipartiteMarginal`: marginalization (partial trace) maps.
- `PaperLib.Optimization.StateSpace.IsBiaffineOn`, `PaperLib.Optimization.StateSpace.biaffineTensorLift`, `PaperLib.Optimization.StateSpace.IsMultipartitePolyOn`, `PaperLib.Optimization.StateSpace.polyTensorLift`: bi-affine and polynomial tensor lifts.
- `PaperLib.Optimization.StateSpace.simplexPiTensorEquiv`, `PaperLib.Optimization.StateSpace.simplexMaxTensorEquiv`: simplex-distribution isomorphisms.

**Main results**

- `PaperLib.Optimization.StateSpace.isCompact_bipartiteCopySet`, `PaperLib.Optimization.StateSpace.isCompact_multipartiteCopySet`, `PaperLib.Optimization.StateSpace.multipartiteReorderEquiv_mem_iff`: compactness and reordering.
- `PaperLib.Optimization.StateSpace.bipartiteMarginal_perm_invariant`, `PaperLib.Optimization.StateSpace.multipartiteMarginal_perm_invariant`: symmetry preservation.
- `PaperLib.Optimization.StateSpace.mem_maxTensorPow_stdSimplex_iff`, `PaperLib.Optimization.StateSpace.permAction_stdSimplex_basis`, `PaperLib.Optimization.StateSpace.marginalMap_stdSimplex_basis`, `PaperLib.Optimization.StateSpace.neg_tprodEvalState_notMem_maxTensorPi_stdSimplex`: simplex characterizations and basis formulas.

**Literature-linked results**

- *theorem, close match* — Compactness and convexity of n-copy state spaces, permutation equivariance, partial-trace functoriality, universal polynomial tensor lifting, and classical probability-simplex isomorphisms. (63 declarations; Namioka & Phelps 1969; Barrett & Leifer 2009; Caves, Fuchs & Schack 2002)

**Sources**: [Alfsen 1971](https://doi.org/10.1007/978-3-642-65009-3), *Compact Convex Sets and Boundary Integrals*; [Phelps 2001](https://doi.org/10.1007/b76887), *Lectures on Choquet’s Theorem*; [Namioka & Phelps 1969](https://doi.org/10.2140/pjm.1969.31.469), *Tensor products of compact convex sets*; [Barrett & Leifer 2009](https://doi.org/10.1088/1367-2630/11/3/033024), *The de Finetti theorem for test spaces*; [Caves, Fuchs & Schack 2002](https://doi.org/10.1063/1.1494475), *Unknown quantum states: The quantum de Finetti representation*


### Multipartite and Bipartite GPT De Finetti Representation Theorems

`PaperLib.Optimization.Convex.StateSpace.DeFinetti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/StateSpace/DeFinetti.lean) · 5 public theorems · 21 definitions · 1,448 lines

Partial-trace operators and the multipartite and bipartite de Finetti representation theorems for exchangeable, marginal-compatible state sequences on general compact convex state spaces:

1. **Single-Step Partial Trace**: `PaperLib.Optimization.StateSpace.partialTraceSucc`.
2. **Multipartite and Bipartite GPT De Finetti Theorems**: `PaperLib.Optimization.StateSpace.exists_representingMeasure_multipartite` and `PaperLib.Optimization.StateSpace.exists_representingMeasure_bipartite` (together with their Bochner integral corollaries `eq_integral_tprodEvalState_multipartite` and `eq_integral_tprodEvalState_bipartite`), representing any normalized, positive, permutation- invariant, partial-trace-compatible sequence of composite states as a mixture of independent product evaluation states over a Borel probability measure.

**Main definitions**

- `PaperLib.Optimization.StateSpace.partialTraceSucc`: single-step partial trace evaluating the last tensor factor at `AffineFun.unitEffect K`.

**Main results**

- `PaperLib.Optimization.StateSpace.partialTraceSucc_tprod`: action on elementary product tensors.
- `PaperLib.Optimization.StateSpace.exists_representingMeasure_multipartite`, `PaperLib.Optimization.StateSpace.eq_integral_tprodEvalState_multipartite`: multipartite GPT de Finetti representation and Bochner integral corollary.
- `PaperLib.Optimization.StateSpace.exists_representingMeasure_bipartite`, `PaperLib.Optimization.StateSpace.eq_integral_tprodEvalState_bipartite`: bipartite GPT de Finetti representation and Bochner integral corollary.

**Literature-linked results**

- *theorem, exact match* — Multipartite and bipartite GPT de Finetti representation theorems expressing exchangeable marginal-consistent state sequences as Bochner mixtures of independent product states. (5 declarations; Barrett & Leifer 2009; Caves, Fuchs & Schack 2002; Diaconis & Freedman 1980)

**Sources**: [Alfsen 1971](https://doi.org/10.1007/978-3-642-65009-3), *Compact Convex Sets and Boundary Integrals*; [Phelps 2001](https://doi.org/10.1007/b76887), *Lectures on Choquet’s Theorem*; [Barrett & Leifer 2009](https://doi.org/10.1088/1367-2630/11/3/033024), *The de Finetti theorem for test spaces*; [Caves, Fuchs & Schack 2002](https://doi.org/10.1063/1.1494475), *Unknown quantum states: The quantum de Finetti representation*; [Namioka & Phelps 1969](https://doi.org/10.2140/pjm.1969.31.469), *Tensor products of compact convex sets*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*


### Compact Convex State Spaces, Affine Functionals, and Evaluation Duals

`PaperLib.Optimization.Convex.StateSpace.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/StateSpace/Defs.lean) · 86 public theorems · 18 definitions · 1,081 lines

Foundational theory for compact convex state spaces `K ⊆ X` in real topological vector spaces, their Banach spaces of continuous affine functionals `A(K)`, positive effect cones with interior order unit, and evaluation state embeddings into the dual slice.

**Main definitions**

- `PaperLib.Optimization.StateSpace`: nonempty compact convex subsets of a real topological vector space, together with `PaperLib.Optimization.StateSpace.combo`, `PaperLib.Optimization.StateSpace.singleton`, `PaperLib.Optimization.StateSpace.convexHullFinset`, and `PaperLib.Optimization.StateSpace.stdSimplex`.
- `PaperLib.Optimization.AffineFun`: Banach space `A(K)` of continuous restrictions of affine functionals `X →ᵃ[ℝ] ℝ` equipped with the supremum norm from `C(K, ℝ)`, order unit `PaperLib.Optimization.AffineFun.unitEffect`, and positive effect cone `PaperLib.Optimization.AffineFun.posEffectCone`.
- `PaperLib.Optimization.StateSpace.evalState` and `PaperLib.Optimization.StateSpace.stateDualSlice`: canonical evaluation embedding `K → A(K)^*` and the normalized positive dual slice.
- `PaperLib.Optimization.StateSpace.IsAffineOn`, `PaperLib.Optimization.StateSpace.affineLift`, and `PaperLib.Optimization.StateSpace.affineLiftCLM`: intrinsic affinity on `K` and canonical linear lifts on `A(K)^*`.

**Main results**

- `PaperLib.Optimization.AffineFun.instCompleteSpace` and `PaperLib.Optimization.AffineFun.instFiniteDimensional`: completeness and finite-dimensionality of `A(K)`.
- `PaperLib.Optimization.AffineFun.unitEffect_mem_interior_posEffectCone`, `PaperLib.Optimization.AffineFun.isSalient_posEffectCone`, and `PaperLib.Optimization.AffineFun.isRegular_posEffectCone`: order-unit and cone-regularity properties of `A_+(K)`.
- `PaperLib.Optimization.StateSpace.range_evalState_eq_stateDualSlice`, `PaperLib.Optimization.StateSpace.evalState_injective`, and `PaperLib.Optimization.StateSpace.span_range_evalState_eq_top`: state-dual representation, injectivity, and spanning density of evaluation states.
- `PaperLib.Optimization.StateSpace.IsAffineOn.exists_affineMap`, `PaperLib.Optimization.StateSpace.IsAffineOn.continuous`, `PaperLib.Optimization.StateSpace.affineLift_evalState`, `PaperLib.Optimization.StateSpace.affineLift_unique`, and `PaperLib.Optimization.StateSpace.exists_posEffect_basis_sum_eq_unitEffect`: affine extension, automatic continuity, universal linear lifting, and positive resolutions of the identity.

**Literature-linked results**

- *theorem, close match* — Sup-norm completeness of AffineFun, order-unit cone properties, isometric homeomorphic evaluation embedding onto the state dual slice, continuous affine extension, and positive effect bases. (103 declarations; Namioka & Phelps 1969; Barrett & Leifer 2009)

**Sources**: [Alfsen 1971](https://doi.org/10.1007/978-3-642-65009-3), *Compact Convex Sets and Boundary Integrals*; [Phelps 2001](https://doi.org/10.1007/b76887), *Lectures on Choquet’s Theorem*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Namioka & Phelps 1969](https://doi.org/10.2140/pjm.1969.31.469), *Tensor products of compact convex sets*; [Barrett & Leifer 2009](https://doi.org/10.1088/1367-2630/11/3/033024), *The de Finetti theorem for test spaces*


### Exchangeable Finite-Alphabet Weights and Simplex Moment Positivity

`PaperLib.Optimization.Convex.StateSpace.ExchangeableSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/StateSpace/ExchangeableSimplex.lean) · 4 public theorems · 2 definitions · 745 lines

Classical de Finetti integral representation for exchangeable, projective-consistent weight families on a finite alphabet `D`, together with Bernstein polynomial empirical-frequency $L^2$ concentration on the probability simplex and moment-positivity for linear functionals. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.Optimization.StateSpace.exists_mixingMeasure_of_exchangeableWeights`: represents any nonnegative, normalized, permutation-invariant, marginal-consistent weight family `w n : (Fin n → D) → ℝ` as a mixture of multinomial product distributions `∏ r, q {α r}` over a Borel probability measure `π : ProbabilityMeasure (ProbabilityMeasure D)`.
- `PaperLib.Optimization.StateSpace.multinomial_prob_sum`: total probability mass of the `n`-fold multinomial distribution on `Fin n → Fin d` equals `1`.
- `PaperLib.Optimization.StateSpace.multinomial_emp_sq_bound`: mean squared deviation of the empirical frequency of a symbol in `n` i.i.d. draws from `p` on the simplex is at most `1 / n`.
- `PaperLib.Optimization.StateSpace.ae_nonneg_linear_of_moment_nonneg`: simplex moment-positivity for linear functionals on a probability space.

**Literature-linked results**

- *theorem, close match* — Finite-alphabet exchangeable cylinder-weight de Finetti representation, multinomial empirical-frequency L2 variance bound, and simplex linear-functional positivity from nonnegative moments. (4 declarations; Diaconis & Freedman 1980; Barrett & Leifer 2009; Caves, Fuchs & Schack 2002)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Phelps 2001](https://doi.org/10.1007/b76887), *Lectures on Choquet’s Theorem*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*; [Barrett & Leifer 2009](https://doi.org/10.1088/1367-2630/11/3/033024), *The de Finetti theorem for test spaces*; [Caves, Fuchs & Schack 2002](https://doi.org/10.1063/1.1494475), *Unknown quantum states: The quantum de Finetti representation*


### Maximal Tensor Products, Duality, Tensor Powers, and Reordering Isomorphisms

`PaperLib.Optimization.Convex.StateSpace.MaximalTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/StateSpace/MaximalTensor.lean) · 36 public theorems · 25 definitions · 1,422 lines

Foundational theory for maximal tensor products of compact convex state spaces:

1. Canonical dual pairings `piTensorDualPairing` and `binaryTensorDualPairing`.
2. Maximal tensor products `maxTensorPi` and `maxTensor`, product evaluation states `tprodEvalState` and `tmulEvalState`, nonemptiness, convexity, compactness (`maxTensorPiSpace`, `maxTensorSpace`), and canonical duality (`restrictMaxTensorPiEquiv`, `restrictMaxTensorPiEquiv_mem_posEffectCone_iff`).
3. $n$-fold maximal tensor powers `maxTensorPow` and `maxTensorPowSpace`.
4. Multipartite and bipartite reordering linear equivalences `multipartiteReorderEquiv` and `bipartiteReorderEquiv`.

**Main definitions**

- `PaperLib.Optimization.StateSpace.piTensorDualPairing` and `PaperLib.Optimization.StateSpace.binaryTensorDualPairing`: canonical dual pairings on tensor products of strong duals and affine function spaces.
- `PaperLib.Optimization.StateSpace.maxTensorPi`, `PaperLib.Optimization.StateSpace.maxTensor`, `PaperLib.Optimization.StateSpace.tprodEvalState`, `PaperLib.Optimization.StateSpace.tmulEvalState`, `PaperLib.Optimization.StateSpace.maxTensorPiSpace`, and `PaperLib.Optimization.StateSpace.maxTensorSpace`: multipartite and binary maximal tensor products and product evaluation states.
- `PaperLib.Optimization.StateSpace.restrictMaxTensorPiEquiv` and `PaperLib.Optimization.StateSpace.maxTensorPiDualEquiv`: canonical affine-functional and dual identifications for maximal tensor products.
- `PaperLib.Optimization.StateSpace.maxTensorPow` and `PaperLib.Optimization.StateSpace.maxTensorPowSpace`: $n$-fold maximal tensor powers.
- `PaperLib.Optimization.StateSpace.multipartiteReorderEquiv` and `PaperLib.Optimization.StateSpace.bipartiteReorderEquiv`: multipartite and bipartite reordering linear equivalences.

**Main results**

- `PaperLib.Optimization.StateSpace.isCompact_maxTensorPi`, `PaperLib.Optimization.StateSpace.isCompact_maxTensor`, and `PaperLib.Optimization.StateSpace.isCompact_maxTensorPow`: compactness of maximal tensor products and tensor powers in finite-dimensional Hausdorff ambient spaces.
- `PaperLib.Optimization.StateSpace.restrictMaxTensorPiEquiv_mem_posEffectCone_iff`: characterization of the positive effect cone of a maximal tensor product as the conic hull of product positive effects.
- `PaperLib.Optimization.StateSpace.multipartiteReorderEquiv_mem_maxTensorPow_iff`: characterization of membership in `maxTensorPow (maxTensorPiSpace K) n` under multipartite reordering.

**Literature-linked results**

- *theorem, exact match* — Nonemptiness, convexity, and compactness of maximal tensor-product state spaces, conic-hull effect duality, pure-tensor evaluation membership, and multipartite reordering isomorphisms. (36 declarations; Namioka & Phelps 1969; Barrett & Leifer 2009)

**Sources**: [Alfsen 1971](https://doi.org/10.1007/978-3-642-65009-3), *Compact Convex Sets and Boundary Integrals*; [Phelps 2001](https://doi.org/10.1007/b76887), *Lectures on Choquet’s Theorem*; [Namioka & Phelps 1969](https://doi.org/10.2140/pjm.1969.31.469), *Tensor products of compact convex sets*; [Barrett & Leifer 2009](https://doi.org/10.1088/1367-2630/11/3/033024), *The de Finetti theorem for test spaces*


### Support Constraints and Calafiore–Campi Cardinality Bound

`PaperLib.Optimization.Convex.SupportConstraints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SupportConstraints.lean) · 25 public theorems · 2 definitions · 502 lines

General theory of convex optimization feasibility sets, support constraints, active-constraint properties, and the Calafiore–Campi support-constraint cardinality bound on arbitrary finite-dimensional real vector spaces:

1. **Convex program feasible sets**: `Optimization.convexProgramFeasibleSet` (`X ∩ ⋂ i ∈ s, C i`), membership characterization, empty index set, antitonicity, and convexity.
2. **Support constraints**: `Optimization.IsSupportConstraint` (removing constraint `k ∈ s` allows strictly improving the optimal objective value), optimal-value characterizations via `IsMinOn`, strict-minimizer criterion, and the active-constraint theorem `Optimization.eq_zero_of_isSupportConstraint` showing that a convex functional support constraint must hold with equality at every optimal solution.
3. **Calafiore–Campi cardinality bound**: `Optimization.card_le_finrank_of_convexProgram_support` and `Optimization.card_filter_isSupportConstraint_le_finrank`, proving via Radon's affine-dependence partition theorem that the number of support constraints of a convex program on a finite-dimensional real vector space `E` is at most `Module.finrank ℝ E`, together with specializations to linear objectives, `Fin n → ℝ`, functional convex inequalities, and unique subproblem minimizers.

**Main declarations**

- `Optimization.convexProgramFeasibleSet`, `Optimization.convex_convexProgramFeasibleSet`.
- `Optimization.IsSupportConstraint`, `Optimization.isSupportConstraint_iff_of_isMinOn`, `Optimization.eq_zero_of_isSupportConstraint`.
- `Optimization.card_le_finrank_of_convexProgram_support`, `Optimization.card_filter_isSupportConstraint_le_finrank`, `Optimization.card_filter_isSupportConstraint_linear_le_finrank`, `Optimization.card_filter_isSupportConstraint_fin_le`, `Optimization.card_filter_isSupportConstraint_linear_fin_le`, `Optimization.card_filter_isSupportConstraint_func_le_finrank`, `Optimization.card_support_subset_le_finrank_of_unique`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Calafiore & Campi 2004](https://doi.org/10.1007/s10107-003-0499-y), *Uncertain convex programs: randomized solutions and confidence levels*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*


### Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality

`PaperLib.Optimization.Convex.SupportVectorRegression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/SupportVectorRegression.lean) · 125 public theorems · 22 definitions · 1,393 lines

Coordinate-free, dimension-independent mathematical foundations of Vapnik's $\varepsilon$-insensitive Support Vector Regression ($\varepsilon$-SVR; Vapnik 1995; Smola and Schölkopf 2004) over arbitrary real inner product feature spaces `H` (requiring zero finite-dimensionality assumptions on `H`) and finite sample index types `ι`:

1. **Vapnik's $\varepsilon$-insensitive loss & two-sided tube slacks**: `epsInsensitiveLoss`, symmetry, vanishing locus (`|u| ≤ ε`), antitonicity in `ε`, perturbation subadditivity, `LipschitzWith 1`, continuity, convexity on `ℝ`, two-sided tube slack characterization `IsEpsTubeSlack`, minimal slacks `posTubeSlack` and `negTubeSlack`, epigraph optimality, and slack complementarity (`posTubeSlack_mul_negTubeSlack`).
2. **Primal $\varepsilon$-SVR in a real inner product feature space**: affine predictor `svrLinearPredictor`, unconstrained regularized risk `svrRegularizedRisk`, slack feasibility `IsSVRPrimalFeasible` / `svrPrimalFeasibleSet`, slack objective `svrPrimalSlackObj`, exact norm curvature identity and strict convexity of `w ↦ (1 / 2) * ‖w‖ ^ 2`, joint convexity, exact equivalence between unconstrained risk minimization and slack-constrained minimization for `0 ≤ C` and `0 ≤ ε`, and uniqueness of the optimal feature weight `w*`.
3. **Kernel Gram dual quadratic program & global attainment**: sample Gram matrix `svrGramMatrix`, positive semidefiniteness from feature maps (`posSemidef_svrGramMatrix_of_inner_eq`), net dual vector `svrNetDual`, kernel predictor `svrKernelPredictor`, dual box-hyperplane polytope `IsSVRDualFeasible` / `svrDualFeasibleSet` (convexity, closedness, compactness, and emptiness for `C < 0`), dual objective `svrDualObj`, stacked minimization objective `svrDualMinObj`, exact block-QP reduction (`svrDualMinObj_eq_qpObj`) to `Optimization.qpObj` with `svrDualHessian` and `svrDualLinearVec`, dual convexity/concavity, and Weierstrass attainment.
4. **Representer formula, exact primal-dual gap identity, weak duality & KKT optimality**: dual weight `svrDualWeight`, squared-norm Gram identity (`norm_svrDualWeight_sq`), representer predictor identity (`svrLinearPredictor_svrDualWeight`), unconditional 5-term primal-dual gap decomposition (`svrPrimalSlackObj_sub_svrDualObj_eq`), weak duality, zero-gap equivalence with `IsSVRKKT`, simultaneous primal/dual/risk optimality, multiplier disjointness (`0 < ε`), exact minimal KKT slacks (`0 < C`), and kernel intercept recovery at unbounded support vectors.
5. **Concrete `Fin 2` witnesses & sharpness counterexamples**: active soft-margin KKT witness on `EuclideanSpace ℝ (Fin 1)` with nonzero `w`, net duals, and slacks; non-unique intercept `b` inside a positive `ε`-tube; and sharpness of `0 ≤ C` and `0 ≤ ε`.

**Main declarations**

- `PaperLib.Optimization.epsInsensitiveLoss`, `PaperLib.Optimization.IsEpsTubeSlack`, `PaperLib.Optimization.posTubeSlack`, `PaperLib.Optimization.negTubeSlack`, `PaperLib.Optimization.lipschitzWith_epsInsensitiveLoss`, `PaperLib.Optimization.convexOn_epsInsensitiveLoss`, `PaperLib.Optimization.posTubeSlack_add_negTubeSlack`, `PaperLib.Optimization.posTubeSlack_mul_negTubeSlack`.
- `PaperLib.Optimization.svrLinearPredictor`, `PaperLib.Optimization.svrRegularizedRisk`, `PaperLib.Optimization.IsSVRPrimalFeasible`, `PaperLib.Optimization.svrPrimalFeasibleSet`, `PaperLib.Optimization.svrPrimalSlackObj`, `PaperLib.Optimization.convexOn_svrRegularizedRisk`, `PaperLib.Optimization.convex_svrPrimalFeasibleSet`, `PaperLib.Optimization.convexOn_svrPrimalSlackObj`, `PaperLib.Optimization.isMinOn_svrRegularizedRisk_iff_svrPrimalSlackObj`, `PaperLib.Optimization.eq_fst_of_isMinOn_svrRegularizedRisk`.
- `PaperLib.Optimization.svrGramMatrix`, `PaperLib.Optimization.posSemidef_svrGramMatrix_of_inner_eq`, `PaperLib.Optimization.svrNetDual`, `PaperLib.Optimization.svrKernelPredictor`, `PaperLib.Optimization.IsSVRDualFeasible`, `PaperLib.Optimization.svrDualFeasibleSet`, `PaperLib.Optimization.isCompact_svrDualFeasibleSet`, `PaperLib.Optimization.svrDualObj`, `PaperLib.Optimization.svrDualMinObj`, `PaperLib.Optimization.svrDualHessian`, `PaperLib.Optimization.svrDualLinearVec`, `PaperLib.Optimization.svrDualMinObj_eq_qpObj`, `PaperLib.Optimization.posSemidef_svrDualHessian_iff`, `PaperLib.Optimization.convexOn_svrDualMinObj_of_posSemidef`, `PaperLib.Optimization.exists_isMaxOn_svrDualObj`.
- `PaperLib.Optimization.svrDualWeight`, `PaperLib.Optimization.norm_svrDualWeight_sq`, `PaperLib.Optimization.svrLinearPredictor_svrDualWeight`, `PaperLib.Optimization.svrPrimalSlackObj_sub_svrDualObj_eq`, `PaperLib.Optimization.svrDualObj_le_svrPrimalSlackObj`, `PaperLib.Optimization.svrDualObj_le_svrRegularizedRisk`, `PaperLib.Optimization.IsSVRKKT`, `PaperLib.Optimization.svrPrimalSlackObj_eq_svrDualObj_iff_isSVRKKT`, `PaperLib.Optimization.IsSVRKKT.isMinOn_svrPrimalSlackObj`, `PaperLib.Optimization.IsSVRKKT.isMaxOn_svrDualObj`, `PaperLib.Optimization.IsSVRKKT.isMinOn_svrRegularizedRisk`, `PaperLib.Optimization.IsSVRKKT.alphaPos_mul_alphaNeg_eq_zero`, `PaperLib.Optimization.IsSVRKKT.bias_eq_of_alphaPos_mem_Ioo`.
- `PaperLib.Optimization.exists_svr_kkt_witness_fin2`, `PaperLib.Optimization.exists_svr_nonunique_bias_witness_fin2`, `PaperLib.Optimization.svr_negative_parameter_sharpness_fin2`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in Convex.SupportVectorRegression (Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality). (15 declarations; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Convex.SupportVectorRegression (Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality). (15 declarations; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Convex.SupportVectorRegression (Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality). (15 declarations; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Convex.SupportVectorRegression (Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality). (15 declarations; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Convex.SupportVectorRegression (Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality). (15 declarations; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Convex.SupportVectorRegression (Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality). (15 declarations; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Convex.SupportVectorRegression (Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality). (15 declarations; Smola & Schölkopf 2004; Rockafellar 1970)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Convex.SupportVectorRegression (Epsilon-Insensitive Support Vector Regression, Kernel Gram Dual QPs, and KKT Optimality). (15 declarations; Smola & Schölkopf 2004; Rockafellar 1970)
- … 1 more in `data/results.jsonl.gz`

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Suykens, Van Gestel, De Brabanter et al. 2002](https://doi.org/10.1142/9789812776655), *Least Squares Support Vector Machines*; [Smola & Schölkopf 2004](https://doi.org/10.1023/b:stco.0000035301.49549.88), *A tutorial on support vector regression*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### First-Order Tangent Minorants, Hypograph Inner Approximations, and Alternating Ascent

`PaperLib.Optimization.Convex.TangentMinorant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TangentMinorant.lean) · 56 public theorems · 4 definitions · 854 lines

Flags: 2 formalization caveats

Reusable convex-analytic foundations under standard Lean axioms for first-order supporting-tangent minorants, hypograph inner approximations, and alternating two-block monotone convergence on real normed and inner product spaces:

1. **First-order supporting-tangent bounds (`ConvexOn`, `ConcaveOn`)**:
- `ConvexOn.add_mul_le_of_hasDerivAt` and `ConcaveOn.le_add_mul_of_hasDerivAt`: scalar first-order supporting-tangent bounds on arbitrary convex subsets of `ℝ`.
- `ConvexOn.add_fderiv_le_of_hasFDerivAt`, `ConvexOn.add_inner_le_of_mem_of_hasFDerivAt`, and `ConcaveOn.le_add_inner_of_mem_of_hasFDerivAt`: Fréchet and inner-product supporting-hyperplane bounds on arbitrary convex subsets of real normed and inner product spaces.
2. **Elementary convex/concave building blocks and affine minorants (`Optimization`)**:
- Rate-saturation concave utility `u ↦ 1 - (1 + u)⁻¹` on `[0, ∞)`: monotonicity (`Optimization.monotoneOn_one_sub_inv_one_add`, `Optimization.strictMonoOn_one_sub_inv_one_add`), strict and weak concavity (`Optimization.strictConcaveOn_one_sub_inv_one_add`, `Optimization.concaveOn_one_sub_inv_one_add`), and tangent upper bound (`Optimization.one_sub_inv_one_add_le_tangent`).
- Exponential-affine composition `θ ↦ Real.exp (a * θ + b)`: global convexity (`Optimization.convexOn_exp_affine`) and first-order affine minorant `Optimization.expAffineTaylor` (`Optimization.expAffineTaylor_le_exp`).
- Inverse-argument arctangent extension `Optimization.invArctanExt` extending `r ↦ Real.arctan (H / r)` continuously to `r = 0` with value `π / 2`: convexity on `(0, ∞)` via second derivative (`Optimization.convexOn_arctan_div_Ioi`), right-limit continuity at `0` (`Optimization.tendsto_arctan_div_nhdsGT_zero`, `Optimization.continuousOn_invArctanExt_Ici`), strict and weak convexity on `[0, ∞)` (`Optimization.strictConvexOn_invArctanExt_Ici`, `Optimization.convexOn_invArctanExt_Ici`), antitonicity (`Optimization.antitoneOn_invArctanExt_Ici`, `Optimization.strictAntiOn_invArctanExt_Ici`), and first-order Taylor minorant `Optimization.invArctanTaylor` (`Optimization.invArctanTaylor_le`, `Optimization.invArctanTaylor_le_arctan`).
- Euclidean distance affine minorant `Optimization.normSubTaylor` and global lower bound (`Optimization.normSubTaylor_le`) via Fréchet gradient (`Optimization.hasFDerivAt_norm_sub`).
3. **Hypograph inner approximations, sublevel outer relaxations, and alternating convergence**:
- Convexity of hypographs of concave and affine minorants (`Optimization.convex_hypograph_minorant`, `Optimization.convex_hypographOn_minorant`, `Optimization.concaveOn_const_add_linear`, `Optimization.convex_hypograph_affine`, `Optimization.convex_hypograph_inner_minorant`), conservative hypograph inner inclusion (`Optimization.hypograph_minorant_subset`, `Optimization.convex_hypograph_tangent_innerApprox`), and dual sublevel outer inclusion (`Optimization.sublevel_minorant_subset`).
- Monotone convergence of bounded alternating two-block ascent and descent sequences (`Optimization.alternatingBlock_monotone`, `Optimization.alternatingBlock_monotone_tendsto`, `Optimization.alternatingBlock_antitone_tendsto`).
4. **Non-vacuity and sharpness witnesses**:
- Concrete witnesses verifying all inequalities (`Optimization.taylor_lower_bound_witness`, `Optimization.one_sub_inv_one_add_witness`, `Optimization.expAffineTaylor_witness`, `Optimization.invArctanTaylor_witness`, `Optimization.normSubTaylor_witness`, `Optimization.alternatingBlock_witness`), plus a strict sublevel relaxation sharpness witness (`Optimization.normSubTaylor_sublevel_ssubset_witness`) demonstrating that replacing a convex norm sublevel `{v | ‖v - u‖ ≤ r}` by its affine minorant sublevel `{v | normSubTaylor u v₀ v ≤ r}` strictly enlarges rather than inner-approximates the set.

**Main declarations**

- `ConvexOn.add_mul_le_of_hasDerivAt`, `ConcaveOn.le_add_mul_of_hasDerivAt`, `ConvexOn.add_fderiv_le_of_hasFDerivAt`, `ConvexOn.add_inner_le_of_mem_of_hasFDerivAt`, `ConcaveOn.le_add_inner_of_mem_of_hasFDerivAt`.
- `Optimization.monotoneOn_one_sub_inv_one_add`, `Optimization.strictMonoOn_one_sub_inv_one_add`, `Optimization.hasDerivAt_one_sub_inv_one_add`, `Optimization.strictConcaveOn_one_sub_inv_one_add`, `Optimization.concaveOn_one_sub_inv_one_add`, `Optimization.one_sub_inv_one_add_le_tangent`.
- `Optimization.convexOn_exp_affine`, `Optimization.expAffineTaylor`, `Optimization.expAffineTaylor_def`, `Optimization.expAffineTaylor_self`, `Optimization.hasDerivAt_exp_affine`, `Optimization.expAffineTaylor_le_exp`.
- `Optimization.invArctanExt`, `Optimization.invArctanExt_def`, `Optimization.invArctanExt_of_ne_zero`, `Optimization.invArctanExt_of_pos`, `Optimization.invArctanExt_zero_of_pos`, `Optimization.invArctanExt_zero_of_nonpos`, `Optimization.hasDerivAt_arctan_div`, `Optimization.hasDerivAt_invArctanExt`, `Optimization.convexOn_arctan_div_Ioi`, `Optimization.tendsto_arctan_div_nhdsGT_zero`, `Optimization.continuousOn_invArctanExt_Ici`, `Optimization.strictConvexOn_invArctanExt_Ici`, `Optimization.convexOn_invArctanExt_Ici`, `Optimization.antitoneOn_invArctanExt_Ici`, `Optimization.strictAntiOn_invArctanExt_Ici`, `Optimization.invArctanTaylor`, `Optimization.invArctanTaylor_def`, `Optimization.invArctanTaylor_self`, `Optimization.invArctanTaylor_le`, `Optimization.invArctanTaylor_le_arctan`.
- `Optimization.normSubTaylor`, `Optimization.normSubTaylor_def`, `Optimization.normSubTaylor_self`, `Optimization.hasFDerivAt_norm_sub`, `Optimization.normSubTaylor_le`.
- `Optimization.convex_hypograph_minorant`, `Optimization.convex_hypographOn_minorant`, `Optimization.concaveOn_const_add_linear`, `Optimization.convex_hypograph_affine`, `Optimization.convex_hypograph_inner_minorant`, `Optimization.hypograph_minorant_subset`, `Optimization.sublevel_minorant_subset`, `Optimization.convex_hypograph_tangent_innerApprox`.
- `Optimization.alternatingBlock_monotone`, `Optimization.alternatingBlock_monotone_tendsto`, `Optimization.alternatingBlock_antitone_tendsto`.
- `Optimization.taylor_lower_bound_witness`, `Optimization.one_sub_inv_one_add_witness`, `Optimization.expAffineTaylor_witness`, `Optimization.invArctanTaylor_witness`, `Optimization.normSubTaylor_witness`, `Optimization.alternatingBlock_witness`, `Optimization.normSubTaylor_sublevel_ssubset_witness`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Lobo, Vandenberghe, Boyd & Lebret 1998](https://doi.org/10.1016/s0024-3795(98)10032-0), *Applications of second-order cone programming*; [Kelley 1960](https://doi.org/10.1137/0108053), *The Cutting-Plane Method for Solving Convex Programs*


### Sign-Atomic Polytopes, Extreme Points, and the Tensor Gauge Norm

`PaperLib.Optimization.Convex.TensorCompletion.GaugeNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TensorCompletion/GaugeNorm.lean) · 75 public theorems · 10 definitions · 1,251 lines

This module develops sign-atomic rank-one sets, sign-atomic gauge polytopes, and the tensor gauge norm on real multiway coordinate arrays `((k : Fin d) → Fin (n k)) → ℝ` inside `namespace PaperLib.Matrix`.

**Main declarations**

- `PaperLib.Matrix.IsSignFactorFamily`, `PaperLib.Matrix.signRankOneSet`: mode factor families with entries in `{-1, 1}` and scaled sign-atomic rank-one sets `{A | cpRank A = 1 ∧ ∀ I, A I = -lam ∨ A I = lam}`, together with positive dilation invariance, negation symmetry, finiteness, and outer-product characterization.
- `PaperLib.Matrix.signGaugePolytope`, `PaperLib.Matrix.outerProd_mem_signGaugePolytope_one`, `PaperLib.Matrix.extremePoints_signGaugePolytope`, `PaperLib.Matrix.exists_mem_signRankOneSet_frobeniusInner_le`: convex hull `C_lam = conv(S_lam)`, compactness, balancedness, unit-box outer-product inclusion, standard-basis and `ℓ₁`-ball inclusion, neighborhood-of-zero absorbency, exact extreme-point equality `ext(C_lam) = S_lam`, and linear-optimization attainment on `S_lam`.
- `PaperLib.Matrix.signGaugeNorm`, `PaperLib.Matrix.signGaugeNorm_eq_gauge`, `PaperLib.Matrix.signGaugeNorm_le_iff_mem_smul`, `PaperLib.Matrix.signGaugeNorm_outerProd`, `PaperLib.Matrix.HasBoundedCPFactors`, `PaperLib.Matrix.signGaugeNorm_le_cpRank_mul_norm`: the tensor gauge norm, identification with Mathlib's Minkowski `gauge`, continuity, closed-ball attainment, norm axioms, `‖·‖` vs `ℓ₁` sandwich bounds, exact rank-one identity, and bounded-factor CP-rank upper bound.
- `PaperLib.Matrix.hadamardSliceTensor222`, `PaperLib.Matrix.norm_hadamardSliceTensor222`, `PaperLib.Matrix.cpRank_hadamardSliceTensor222`, `PaperLib.Matrix.hasBoundedCPFactors_hadamardSliceTensor222`, `PaperLib.Matrix.signGaugeNorm_hadamardSliceTensor222`: explicit `2 × 2 × 2` Hadamard-slice tensor witnessing strict separation `1 = ‖H‖ < signGaugeNorm H = 2 = cpRank H * ‖H‖`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Chandrasekaran, Recht, Parrilo & Willsky 2010](https://openalex.org/W3124617746), *The Convex Geometry of Linear Inverse Problems*; [Yuan & Zhang 2015](https://doi.org/10.1007/s10208-015-9269-5), *On Tensor Completion via Nuclear Norm Minimization*; [Gandy, Recht & Yamada 2011](https://doi.org/10.1088/0266-5611/27/2/025010), *Tensor completion and low-n-rank tensor recovery via convex optimization*


### Convex-Penalized Gauge-Ball Completion and Restricted-Stability Recovery

`PaperLib.Optimization.Convex.TensorCompletion.PenalizedRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TensorCompletion/PenalizedRecovery.lean) · 62 public theorems · 15 definitions · 1,113 lines

This module develops convex-penalized tensor completion over closed sign-atomic gauge balls, dynamic penalty weight ratios, stacked Euclidean residual operators, deterministic Frobenius estimation error bounds under restricted stability, the affine injectivity criterion for global restricted stability, and missing-slice failure vs cross-slice restoration benchmarks inside `namespace PaperLib.Matrix`.

**Main declarations**

- `PaperLib.Matrix.maskedFrobeniusResidual`, `PaperLib.Matrix.penalizedGaugeObjective`, `PaperLib.Matrix.signGaugeBall`, `PaperLib.Matrix.IsPenalizedGaugeOptimal`, `PaperLib.Matrix.penaltyWeightRatio`, `PaperLib.Matrix.quadraticResidualPenalty`: masked Frobenius data-fidelity loss, static convex-penalized objective, closed gauge ball, global optimality predicate, dynamic penalty weight ratio, and quadratic auxiliary residual penalty.
- `PaperLib.Matrix.stackedResidualMap`, `PaperLib.Matrix.stackedTargetVec`, `PaperLib.Matrix.signGaugePerturbationSet`, `PaperLib.Matrix.IsRestrictedStableWith`, `PaperLib.Matrix.IsRestrictedStable`: column-major stacked observation and auxiliary residual map into `EuclideanSpace ℝ (Fin (∏ k, n k) ⊕ Fin q)`, stacked target vector, feasible perturbation set, and restricted stability predicates.
- `PaperLib.Matrix.convexOn_maskedFrobeniusResidual`, `PaperLib.Matrix.convexOn_quadraticResidualPenalty`, `PaperLib.Matrix.convexOn_penalizedGaugeObjective`, `PaperLib.Matrix.signGaugeBall_eq_smul_signGaugePolytope_one`, `PaperLib.Matrix.isCompact_signGaugeBall`, `PaperLib.Matrix.exists_isPenalizedGaugeOptimal`, `PaperLib.Matrix.penaltyWeightRatio_nonneg`, `PaperLib.Matrix.penaltyWeightRatio_le_one`: convexity, continuity, compactness of closed gauge balls, Weierstrass global minimizer existence, and `[0, 1]` dynamic ratio bounds.
- `PaperLib.Matrix.sq_norm_stackedResidualMap_sub_stackedTargetVec`, `PaperLib.Matrix.sq_norm_stackedResidualMap_sub_eq_penalizedGaugeObjective`, `PaperLib.Matrix.frobeniusNorm_sub_le_of_isPenalizedGaugeOptimal`, `PaperLib.Matrix.eq_of_isPenalizedGaugeOptimal_of_zero_noise_mismatch`, `PaperLib.Matrix.exists_restrictedStable_of_affine_injective`: exact stacked squared-norm identity, deterministic Frobenius estimation error bound, noiseless exact recovery, and global restricted stability from affine joint injectivity.
- `PaperLib.Matrix.not_isRestrictedStable_one_of_zero_entry`, `PaperLib.Matrix.not_isRestrictedStable_one_of_unobserved_slice`, `PaperLib.Matrix.halfSliceMask22`, `PaperLib.Matrix.crossSliceCouplingLinear22`, `PaperLib.Matrix.crossSliceCouplingMap22`, `PaperLib.Matrix.isRestrictedStable_crossSliceCoupling22`, `PaperLib.Matrix.eq_of_isPenalizedGaugeOptimal_crossSliceCoupling22`: failure of restricted stability at `α = 1` under unobserved entries/slices and restoration on `2 × 2` arrays with an unobserved column via cross-slice affine coupling for all `α ∈ (0, 1)`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Candès & Recht 2009](https://doi.org/10.1007/s10208-009-9045-5), *Exact Matrix Completion via Convex Optimization*; [Yuan & Zhang 2015](https://doi.org/10.1007/s10208-015-9269-5), *On Tensor Completion via Nuclear Norm Minimization*; [Negahban & Wainwright 2010](https://doi.org/10.48550/arxiv.1009.2118), *Restricted strong convexity and weighted matrix completion: Optimal bounds with noise*; [Gandy, Recht & Yamada 2011](https://doi.org/10.1088/0266-5611/27/2/025010), *Tensor completion and low-n-rank tensor recovery via convex optimization*


### Nonsmooth Tikhonov Regularization and the Balancing Principle

`PaperLib.Optimization.Convex.Tikhonov.BalancingPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/Tikhonov/BalancingPrinciple.lean) · 47 public theorems · 7 definitions · 1,210 lines

General variational theory of (possibly nonsmooth and nonconvex) Tikhonov regularization `J_λ(z) = Φ(z) + λ Ψ(z)` over an arbitrary feasible set `S : Set α`, together with the Balancing Principle `γ λ* Ψ(z*) = Φ(z*)` and fixed-point monotone convergence theory of Ito, Jin, and Takeuchi (*SIAM J. Sci. Comput.* **33**(3), 2011, 1415–1438):

1. **Tikhonov functional, value function, concavity, and two-point monotonicity**: `PaperLib.Optimization.tikhonovObj`, optimal value function `PaperLib.Optimization.tikhonovVal`, lower boundedness, attainment at `IsMinOn` minimizers, concave supergradient inequalities, monotonicity and concavity on `Set.Ici 0`, unconditional two-point antitonicity of the penalty (`PaperLib.Optimization.penalty_le_of_isMinOn_lt`) and monotonicity of the fidelity (`PaperLib.Optimization.fidelity_le_of_isMinOn_lt`), zero-level barrier positivity (`PaperLib.Optimization.penalty_pos_of_isMinOn_of_lt_zero_level`), and feasible reference-point bounds.
2. **Balancing Principle and Ito–Jin–Takeuchi monotone convergence**: `PaperLib.Optimization.balancingRatio`, `PaperLib.Optimization.IsBalancingSol`, optimal value decomposition, order-preserving property of `balancingRatio` across arbitrary minimizer selections (`PaperLib.Optimization.balancingRatio_le_of_isMinOn_lt`), selector-induced fixed-point step map `PaperLib.Optimization.balancingStepMap`, parameter sequence `PaperLib.Optimization.balancingStepSeq`, relational trajectory `PaperLib.Optimization.IsBalancingIterSeq`, trapping interval forward invariance and monotone/antitone convergence, compact-sublevel cluster-point optimality (`PaperLib.Optimization.exists_isBalancingSol_of_tendsto_isBalancingIterSeq`), Weierstrass Tikhonov subproblem attainment (`PaperLib.Optimization.exists_isMinOn_tikhonovObj`, `PaperLib.Optimization.exists_isMinOn_tikhonovObj_of_isCompact_sublevel`, `PaperLib.Optimization.exists_isMinOn_tikhonovObj_of_isCompact_penalty_sublevel`), and the Ito–Jin–Takeuchi existence and unique-parameter global monotone convergence theorems (`PaperLib.Optimization.exists_isBalancingSol_on_Icc`, `PaperLib.Optimization.existsUnique_isBalancingSol_param_and_tendsto`).
3. **Closed-form one-dimensional characterization and sharpness counterexamples**: closed-form characterization (`PaperLib.Optimization.quadLasso_closed_form_characterization`), degenerate zero-penalty collapse for `lam ≥ 2` (`PaperLib.Optimization.quadLasso_zero_collapse_counterexample`), and repelling fixed-point escape on `[1, 3 / 2]` for `η = 1 / 12` when trapping bounds are omitted (`PaperLib.Optimization.quadLasso_untrapped_escape_counterexample`).

**Main definitions**

- `PaperLib.Optimization.tikhonovObj`, `PaperLib.Optimization.tikhonovVal`.
- `PaperLib.Optimization.balancingRatio`, `PaperLib.Optimization.IsBalancingSol`.
- `PaperLib.Optimization.balancingStepMap`, `PaperLib.Optimization.balancingStepSeq`, `PaperLib.Optimization.IsBalancingIterSeq`.

**Main results**

- `PaperLib.Optimization.bddBelow_image_tikhonovObj`, `PaperLib.Optimization.tikhonovVal_nonneg`, `PaperLib.Optimization.tikhonovVal_le_apply`, `PaperLib.Optimization.tikhonovVal_eq_of_isMinOn`, `PaperLib.Optimization.tikhonovVal_le_add_mul_sub`, `PaperLib.Optimization.tikhonovVal_le_tikhonovVal_add_mul_sub`, `PaperLib.Optimization.monotoneOn_tikhonovVal`, `PaperLib.Optimization.concaveOn_tikhonovVal`.
- `PaperLib.Optimization.penalty_le_of_isMinOn_lt`, `PaperLib.Optimization.fidelity_le_of_isMinOn_lt`, `PaperLib.Optimization.penalty_pos_of_isMinOn_of_lt_zero_level`, `PaperLib.Optimization.fidelity_le_of_isMinOn`, `PaperLib.Optimization.penalty_le_add_div_of_isMinOn`.
- `PaperLib.Optimization.isBalancingSol_iff_eq_balancingRatio`, `PaperLib.Optimization.IsBalancingSol.tikhonovVal_eq_one_add_mul`, `PaperLib.Optimization.IsBalancingSol.tikhonovVal_eq_one_add_inv_mul`, `PaperLib.Optimization.IsBalancingSol.param_nonneg`, `PaperLib.Optimization.IsBalancingSol.param_pos`, `PaperLib.Optimization.balancingRatio_le_of_isMinOn_lt`.
- `PaperLib.Optimization.balancingStepSeq_eq_iterate`, `PaperLib.Optimization.monotoneOn_balancingStepMap`, `PaperLib.Optimization.balancingStepSeq_mem_Icc`, `PaperLib.Optimization.isBalancingIterSeq_balancingStepSeq`, `PaperLib.Optimization.monotone_balancingStepSeq_of_le`, `PaperLib.Optimization.antitone_balancingStepSeq_of_le`, `PaperLib.Optimization.monotone_or_antitone_balancingStepSeq`, `PaperLib.Optimization.exists_tendsto_balancingStepSeq`.
- `PaperLib.Optimization.isBalancingSol_of_mapClusterPt`, `PaperLib.Optimization.exists_isBalancingSol_of_tendsto_isBalancingIterSeq`, `PaperLib.Optimization.exists_isMinOn_tikhonovObj`, `PaperLib.Optimization.exists_isMinOn_tikhonovObj_of_isCompact_sublevel`, `PaperLib.Optimization.exists_isMinOn_tikhonovObj_of_isCompact_penalty_sublevel`, `PaperLib.Optimization.exists_isBalancingSol_on_Icc`, `PaperLib.Optimization.existsUnique_isBalancingSol_param_and_tendsto`.
- `PaperLib.Optimization.quadLasso_closed_form_characterization`, `PaperLib.Optimization.quadLasso_zero_collapse_counterexample`, `PaperLib.Optimization.quadLasso_untrapped_escape_counterexample`.

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Math & Pereverzev 2003](https://doi.org/10.1088/0266-5611/19/3/319), *Geometry of linear ill-posed problems in variable Hilbert scales*; [De Vito, Pereverzyev & Rosasco 2010](https://doi.org/10.1007/s10208-010-9064-2), *Adaptive Kernel Methods Using the Balancing Principle*


### Column-Weighted Matrix Ridge Objective, Trace Annihilation, and Gram Positivity

`PaperLib.Optimization.Convex.Tikhonov.MatrixRidge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/Tikhonov/MatrixRidge.lean) · 18 public theorems · 5 definitions · 254 lines

This module defines the column-weighted matrix ridge regression objective, Frobenius matrix gradient, regularized normal matrix, and closed-form estimator on finite-dimensional real matrix spaces equipped with the Frobenius inner product (`open scoped Matrix.Norms.Frobenius` from `TauCeti.Analysis.Matrix.Frobenius`), together with trace-annihilation identities and positive-(semi)definiteness and invertibility results for regularized Gram operators, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.matrixColNormSq`: squared Euclidean norm of column `j` of a real matrix.
- `PaperLib.Optimization.weightedRidgeObj`: column-weighted matrix ridge regression objective `J_d(W) = (1 / 2) ‖W X - Y‖_F^2 + (1 / 2) ∑ j, d j * ‖W[:, j]‖₂²`.
- `PaperLib.Optimization.weightedRidgeGrad`: Frobenius matrix gradient `(W X - Y) Xᵀ + W diag(d)`.
- `PaperLib.Optimization.weightedRidgeNormal`: regularized normal matrix `X Xᵀ + diag(d)`.
- `PaperLib.Optimization.weightedRidgeSol`: closed-form matrix ridge estimator `Y Xᵀ (X Xᵀ + diag(d))⁻¹`.

**Main results**

- **Trace identity and bilinear annihilation**: `PaperLib.Optimization.frobenius_norm_sq_eq_sum_matrixColNormSq`, `PaperLib.Optimization.sum_mul_matrixColNormSq_eq_trace`, `PaperLib.Optimization.sum_mul_matrixColNormSq_nonneg`, `PaperLib.Optimization.sum_mul_matrixColNormSq_eq_zero_iff`.
- **Regularized Gram positivity and invertibility**: `PaperLib.Optimization.isSymm_weightedRidgeNormal`, `PaperLib.Optimization.posSemidef_weightedRidgeNormal`, `PaperLib.Optimization.posDef_weightedRidgeNormal`, `PaperLib.Optimization.isUnit_weightedRidgeNormal`, `PaperLib.Optimization.posDef_weightedRidgeNormal_add_smul_one`, `PaperLib.Optimization.isUnit_weightedRidgeNormal_add_smul_one`.

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hoerl & Kennard 1970](https://doi.org/10.1080/00401706.1970.10488634), *Ridge Regression: Biased Estimation for Nonorthogonal Problems*; [Math & Pereverzev 2003](https://doi.org/10.1088/0266-5611/19/3/319), *Geometry of linear ill-posed problems in variable Hilbert scales*


### Fréchet Derivatives and Global Optimality for Column-Weighted Matrix Ridge Regression

`PaperLib.Optimization.Convex.Tikhonov.MatrixRidgeOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/Tikhonov/MatrixRidgeOptimality.lean) · 19 public theorems · 4 definitions · 606 lines

This module establishes $C^\infty$ smoothness, the exact Frobenius Fréchet derivative (bridging `TauCeti`'s scoped Frobenius inner product with `Matrix.module` via `PaperLib.Optimization.frobeniusDualCLM`), first-order stationarity equivalence, the exact quadratic excess identity, global optimality and uniqueness of `PaperLib.Optimization.weightedRidgeSol` (and unconditional global optimality of the Moore--Penrose pseudoinverse estimator `PaperLib.Optimization.weightedRidgePinvSol` even for singular normal matrices), together with private concrete $2 \times 2$ positive and non-optimal witnesses.

**Main definitions**

- `PaperLib.Optimization.weightedRidgePinvSol`: Moore--Penrose pseudoinverse matrix ridge estimator $W_d^+ = Y X^\top (X X^\top + \mathrm{diag}(d))^+$.
- `PaperLib.Optimization.frobeniusDualCLM`: continuous linear functional $H \mapsto \langle G, H \rangle_{\mathbb{R}}$ on `Matrix m n ℝ` with the Frobenius norm.

**Main results**

- `PaperLib.Optimization.weightedRidgePinvSol_def`, `PaperLib.Optimization.weightedRidgePinvSol_eq_weightedRidgeSol`, `PaperLib.Optimization.frobeniusDualCLM_def`, `PaperLib.Optimization.frobeniusDualCLM_apply`: defining equations, inner-product evaluation, and agreement with `weightedRidgeSol` when the normal matrix is invertible.
- `PaperLib.Optimization.frobenius_real_inner_mul_left`, `PaperLib.Optimization.frobenius_real_inner_mul_right`, `PaperLib.Optimization.weightedRidgeObj_add_eq`: Frobenius adjoint identities and exact quadratic increment identity for `PaperLib.Optimization.weightedRidgeObj`.
- `PaperLib.Optimization.contDiff_weightedRidgeObj`, `PaperLib.Optimization.hasFDerivAt_weightedRidgeObj`, `PaperLib.Optimization.fderiv_weightedRidgeObj_apply`, `PaperLib.Optimization.weightedRidgeGrad_eq_zero_iff`, `PaperLib.Optimization.weightedRidgeObj_sub_eq_of_normal_eq`: $C^k$ smoothness, exact Fréchet differentiability, first-order stationarity equivalence, and quadratic excess identity.
- `PaperLib.Optimization.weightedRidgeSol_mul_normal`, `PaperLib.Optimization.weightedRidgeObj_ge_weightedRidgeSol`, `PaperLib.Optimization.isMinOn_weightedRidgeSol`, `PaperLib.Optimization.eq_weightedRidgeSol_of_weightedRidgeObj_eq`: global optimality and uniqueness of `PaperLib.Optimization.weightedRidgeSol`.
- `PaperLib.Optimization.weightedRidgePinvSol_mul_normal`, `PaperLib.Optimization.weightedRidgeObj_ge_weightedRidgePinvSol`, `PaperLib.Optimization.isMinOn_weightedRidgePinvSol`: normal equation and unconditional global optimality of `PaperLib.Optimization.weightedRidgePinvSol` without invertibility hypotheses.

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hoerl & Kennard 1970](https://doi.org/10.1080/00401706.1970.10488634), *Ridge Regression: Biased Estimation for Nonorthogonal Problems*; [De Vito, Pereverzyev & Rosasco 2010](https://doi.org/10.1007/s10208-010-9064-2), *Adaptive Kernel Methods Using the Balancing Principle*


### Global Solution of Frobenius-Ball Constrained Least Squares and Right-Tikhonov MMSE

`PaperLib.Optimization.Convex.TikhonovBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TikhonovBall.lean) · 32 public theorems · 2 definitions · 606 lines

Flags: 1 formalization caveat

Global optimality, Lagrange multiplier existence/uniqueness, and right-multiplication Tikhonov/MMSE duality building on `PaperLib.Optimization.Convex.TikhonovSpectral`:

1. **Global solution of Frobenius ball-constrained least squares**:
- Slack regime (`‖A.pinv * W‖_F^2 ≤ P`): global optimality of `A.pinv * W` (`PaperLib.Optimization.isMinOn_ball_pinv_mul_of_norm_sq_le`), minimum-norm uniqueness (`PaperLib.Optimization.norm_sq_pinv_mul_le_of_isMinOn_ball`), boundary and full-column-rank uniqueness (`PaperLib.Optimization.eq_pinv_mul_of_isMinOn_ball_of_norm_sq_eq`, `PaperLib.Optimization.eq_pinv_mul_of_isMinOn_ball_of_mul_injective`), and nonsingular closed form (`PaperLib.Optimization.pinv_eq_inv_conjTranspose_mul`, `PaperLib.Optimization.pinv_mul_eq_inv_conjTranspose_mul`).
- Active constraint regime (`0 < P < ‖A.pinv * W‖_F^2`): unique Lagrange multiplier `lam ∈ Set.Ioc 0 √(‖Aᴴ * W‖_F^2 / P)` (`PaperLib.Optimization.existsUnique_multiplier_frobeniusBall`, `PaperLib.Optimization.existsUnique_pos_multiplier_frobeniusBall`) and KKT unique global optimality on `{X | ‖X‖_F^2 ≤ P}` (`PaperLib.Optimization.isMinOn_ball_frobeniusTikhonovLeftSol`, `PaperLib.Optimization.eq_frobeniusTikhonovLeftSol_of_isMinOn_ball`, `PaperLib.Optimization.isMinOn_ball_iff_eq_frobeniusTikhonovLeftSol`).
2. **Right-multiplication Tikhonov / MMSE least squares**:
- Objective `PaperLib.Optimization.frobeniusTikhonovRightObj`, closed-form solution `PaperLib.Optimization.frobeniusTikhonovRightSol`, positive definiteness and invertibility of `B * Bᴴ + sigmaSq I`, conjugate-transpose and push-through dualities, completing-the-square expansion (`PaperLib.Optimization.frobeniusTikhonovRightObj_eq_add`), unique unconstrained optimality for `0 < sigmaSq`, and slack/active Frobenius ball optimality (`PaperLib.Optimization.isMinOn_ball_mul_pinv_of_norm_sq_le`, `PaperLib.Optimization.isMinOn_ball_frobeniusTikhonovRightSol`, `PaperLib.Optimization.eq_frobeniusTikhonovRightSol_of_isMinOn_ball`).

**Main declarations**

- `PaperLib.Optimization.frobenius_norm_mul_sub_sq_eq_pinv_add`, `PaperLib.Optimization.isMinOn_ball_pinv_mul_of_norm_sq_le`, `PaperLib.Optimization.norm_sq_pinv_mul_le_of_isMinOn_ball`, `PaperLib.Optimization.eq_pinv_mul_of_isMinOn_ball_of_norm_sq_eq`, `PaperLib.Optimization.eq_pinv_mul_of_isMinOn_ball_of_mul_injective`, `PaperLib.Optimization.pinv_eq_inv_conjTranspose_mul`, `PaperLib.Optimization.pinv_mul_eq_inv_conjTranspose_mul`, `PaperLib.Optimization.existsUnique_multiplier_frobeniusBall`, `PaperLib.Optimization.existsUnique_pos_multiplier_frobeniusBall`, `PaperLib.Optimization.isMinOn_ball_frobeniusTikhonovLeftSol`, `PaperLib.Optimization.eq_frobeniusTikhonovLeftSol_of_isMinOn_ball`, `PaperLib.Optimization.isMinOn_ball_iff_eq_frobeniusTikhonovLeftSol`.
- `PaperLib.Optimization.frobeniusTikhonovRightObj`, `PaperLib.Optimization.frobeniusTikhonovRightObj_def`, `PaperLib.Optimization.frobeniusTikhonovRightObj_zero_param`, `PaperLib.Optimization.frobeniusTikhonovRightObj_at_zero`, `PaperLib.Optimization.frobeniusTikhonovRightObj_zero_right`, `PaperLib.Optimization.frobeniusTikhonovRightSol`, `PaperLib.Optimization.frobeniusTikhonovRightSol_def`, `PaperLib.Optimization.frobeniusTikhonovRightSol_zero_left`, `PaperLib.Optimization.frobeniusTikhonovRightSol_zero_right`, `PaperLib.Optimization.frobeniusTikhonovRightSol_zero_param`, `PaperLib.Optimization.posDef_mul_conjTranspose_add_smul_one`, `PaperLib.Optimization.isUnit_mul_conjTranspose_add_smul_one`, `PaperLib.Optimization.frobeniusTikhonovRightObj_eq_left`, `PaperLib.Optimization.frobeniusTikhonovRightSol_eq_left`, `PaperLib.Optimization.stationary_eq_frobeniusTikhonovRightSol`, `PaperLib.Optimization.frobeniusTikhonovRightObj_eq_add`, `PaperLib.Optimization.isMinOn_univ_frobeniusTikhonovRightSol`, `PaperLib.Optimization.eq_frobeniusTikhonovRightSol_of_isMinOn`, `PaperLib.Optimization.isMinOn_ball_mul_pinv_of_norm_sq_le`, `PaperLib.Optimization.isMinOn_ball_frobeniusTikhonovRightSol`, `PaperLib.Optimization.eq_frobeniusTikhonovRightSol_of_isMinOn_ball`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_eq_conjTranspose_mul_inv`.

**Literature-linked results**

- *theorem, close match* — Slack/active KKT global optimality and unique Lagrange multiplier for Frobenius-ball least squares, plus left/right Tikhonov push-through duality. (32 declarations; Gander 1980; Moré 1978; Golub, Hansen & O'Leary 1999; Penrose 1955)

**Sources**: [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Gander 1980](https://doi.org/10.1007/bf01396656), *Least squares with a quadratic constraint*; [Moré 1978](https://doi.org/10.1007/bfb0067700), *The Levenberg-Marquardt algorithm: Implementation and theory*; [Golub, Hansen & O'Leary 1999](https://doi.org/10.1137/s0895479897326432), *Tikhonov Regularization and Total Least Squares*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*


### Spectral and Variational Theory of Frobenius-Norm Tikhonov Regularization

`PaperLib.Optimization.Convex.TikhonovSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TikhonovSpectral.lean) · 30 public theorems · 2 definitions · 745 lines

Flags: 1 formalization caveat

Variational and spectral theory of left-multiplication Frobenius-norm Tikhonov regularization over `ℂ` (and `RCLike`):

1. **Left-multiplication Tikhonov regularization**: objective `PaperLib.Optimization.frobeniusTikhonovLeftObj`, closed-form solution `PaperLib.Optimization.frobeniusTikhonovLeftSol`, positive definiteness and invertibility of `Aᴴ * A + λ I` (`0 < λ`), completing-the-square identity `PaperLib.Optimization.frobeniusTikhonovLeftObj_eq_add`, and unique global optimality on `Set.univ`.
2. **Spectral norm formula, monotonicity, upper bound, and pseudoinverse limit**: spectral formula `PaperLib.Optimization.frobeniusTikhonovLeftSol_norm_sq_eq_spectral_sum`, trace diagonal identity `PaperLib.Optimization.spectralWeight_eq_re_diag`, continuity, antitonicity, and strict antitonicity (`Aᴴ * W ≠ 0`) on `Set.Ioi 0`, explicit upper bound `PaperLib.Optimization.frobeniusTikhonovLeftSol_norm_sq_le_of_upperBound`, spectral formula `PaperLib.Optimization.pinv_eq_spectral` for `Matrix.pinv`, and zero-regularization limit `PaperLib.Optimization.tendsto_frobeniusTikhonovLeftSol_norm_sq_nhdsWithin_zero`.

**Main declarations**

- `PaperLib.Optimization.frobeniusTikhonovLeftObj`, `PaperLib.Optimization.frobeniusTikhonovLeftObj_def`, `PaperLib.Optimization.frobeniusTikhonovLeftObj_zero_param`, `PaperLib.Optimization.frobeniusTikhonovLeftObj_at_zero`, `PaperLib.Optimization.frobeniusTikhonovLeftObj_zero_left`, `PaperLib.Optimization.frobeniusTikhonovLeftObj_nonneg`.
- `PaperLib.Optimization.frobeniusTikhonovLeftSol`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_def`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_zero_left`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_zero_right`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_zero_param`.
- `PaperLib.Optimization.posDef_conjTranspose_mul_add_smul_one`, `PaperLib.Optimization.isUnit_conjTranspose_mul_add_smul_one`, `PaperLib.Optimization.stationary_eq_frobeniusTikhonovLeftSol`, `PaperLib.Optimization.frobeniusTikhonovLeftObj_eq_add`, `PaperLib.Optimization.frobeniusTikhonovLeftObj_sub_sol`, `PaperLib.Optimization.isMinOn_univ_frobeniusTikhonovLeftSol`, `PaperLib.Optimization.eq_frobeniusTikhonovLeftSol_of_isMinOn`, `PaperLib.Optimization.isMinOn_univ_frobeniusTikhonovLeftObj_iff`.
- `PaperLib.Optimization.spectralWeight_eq_re_diag`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_norm_sq_eq_spectral_sum`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_norm_sq_eq_spectral_sum_re`, `PaperLib.Optimization.continuousOn_frobeniusTikhonovLeftSol_norm_sq`, `PaperLib.Optimization.antitoneOn_frobeniusTikhonovLeftSol_norm_sq`, `PaperLib.Optimization.strictAntiOn_frobeniusTikhonovLeftSol_norm_sq`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_norm_sq_le_div_sq`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_norm_sq_le_of_upperBound`, `PaperLib.Optimization.spectralCoeff_eq_zero_of_eigenvalue_eq_zero`, `PaperLib.Optimization.pinv_eq_spectral`, `PaperLib.Optimization.pinv_mul_norm_sq_eq_spectral_sum`, `PaperLib.Optimization.tendsto_frobeniusTikhonovLeftSol_norm_sq_nhdsWithin_zero`, `PaperLib.Optimization.frobeniusTikhonovLeftSol_norm_sq_le_pinv_mul`.

**Literature-linked results**

- *theorem, close match* — Unconstrained global optimality, spectral filter-sum norm identity, strict antitonicity in the regularization parameter, and zero-regularization pseudoinverse limit. (30 declarations; Golub, Hansen & O'Leary 1999; Hoerl & Kennard 1970; Penrose 1955)

**Sources**: [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub, Hansen & O'Leary 1999](https://doi.org/10.1137/s0895479897326432), *Tikhonov Regularization and Total Least Squares*; [Hoerl & Kennard 1970](https://doi.org/10.1080/00401706.1970.10488634), *Ridge Regression: Biased Estimation for Nonorthogonal Problems*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*


### Outer Tangent-Intersection Polytopes for Circular Arcs

`PaperLib.Optimization.Convex.TrigEnvelope.CircularArcPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TrigEnvelope/CircularArcPolytope.lean) · 37 public theorems · 5 definitions · 976 lines

Polyhedral outer relaxations of unit-circle arcs `{(cos x, sin x) | x ∈ [L, U]}` via tangent intersections, together with soundness, radial and half-space bounds, excess-area monotonicity, asymptotic convergence, and sharpness witnesses:

1. **Unit-circle tangent intersections**: `PaperLib.Optimization.circleTangentPoint`, unit-circle tangent equations at both endpoints, and unique linear-system characterization on intervals of length strictly between `0` and `π`.
2. **Subdivision nodes and outer polytope vertices**: `PaperLib.Optimization.arcSubdivNode` and `PaperLib.Optimization.arcPolytopeVertices` combining the `N` consecutive tangent intersections with the two arc endpoints `(cos L, sin L)` and `(cos U, sin U)`.
3. **Enclosure and dual bounds**: triangular sub-arc containment, interior node midpoint identity, full circular-arc enclosure in `convexHull ℝ (Set.range (arcPolytopeVertices L U N))`, tangent half-space inequalities (on spans `U - L ≤ 2 * π`), and the secant-squared radial bound.
4. **Excess area monotonicity and convergence**: `PaperLib.Optimization.arcPolytopeExcessArea` and `PaperLib.Optimization.arcPolytopeChordArea`, strict positivity, strict antitonicity in `N`, and convergence to `0` as `N → ∞`.
5. **Sharpness and span guard**: indispensability of including arc endpoints on `[0, π / 2]` and a counterexample when `U - L > 2 * π`.

**Main definitions**

- `PaperLib.Optimization.circleTangentPoint`: intersection of two unit-circle tangents at angles `a` and `b`.
- `PaperLib.Optimization.arcSubdivNode`: uniform subdivision nodes on `[L, U]` with `N` segments.
- `PaperLib.Optimization.arcPolytopeVertices`: the `N + 2` vertices of the outer tangent- intersection polytope (the `N` consecutive tangent intersections plus the two arc endpoints).
- `PaperLib.Optimization.arcPolytopeExcessArea`: excess area between the `N`-segment outer tangent polytope and the unit-circle sector on `[L, U]`.
- `PaperLib.Optimization.arcPolytopeChordArea`: chord-referenced polygon area of the `N`-segment outer tangent polytope on `[L, U]`.

**Main results**

- `PaperLib.Optimization.circleTangentPoint_def`, `PaperLib.Optimization.circleTangentPoint_apply`, `PaperLib.Optimization.circleTangentPoint_self`, `PaperLib.Optimization.cos_mul_fst_add_sin_mul_snd_eq_one_left`, `PaperLib.Optimization.cos_mul_fst_add_sin_mul_snd_eq_one_right`, `PaperLib.Optimization.circleTangentPoint_eq_of_tangent_eq`, `PaperLib.Optimization.tangent_eq_iff_eq_circleTangentPoint`, `PaperLib.Optimization.existsUnique_tangent_eq`.
- `PaperLib.Optimization.arcSubdivNode_def`, `PaperLib.Optimization.arcSubdivNode_zero`, `PaperLib.Optimization.arcSubdivNode_self`, `PaperLib.Optimization.arcSubdivNode_mem_Icc`, `PaperLib.Optimization.arcSubdivNode_succ_sub`, `PaperLib.Optimization.arcSubdivNode_sub_pred`, `PaperLib.Optimization.arcSubdivNode_le_of_le`.
- `PaperLib.Optimization.arcPolytopeVertices_def`, `PaperLib.Optimization.arcPolytopeVertices_castAdd`, `PaperLib.Optimization.arcPolytopeVertices_natAdd_zero`, `PaperLib.Optimization.arcPolytopeVertices_natAdd_one`.
- `PaperLib.Optimization.arcPoint_mem_convexHull_triangle`, `PaperLib.Optimization.arcSubdivNode_midpoint_circleTangentPoint`, `PaperLib.Optimization.arcSubdivNode_eq_midpoint_arcPolytopeVertices`, `PaperLib.Optimization.arcSubdivNode_mem_convexHull_arcPolytopeVertices`, `PaperLib.Optimization.arcPoint_mem_convexHull_arcPolytopeVertices`, `PaperLib.Optimization.tangent_halfspace_le_of_mem_convexHull_arcPolytopeVertices`, `PaperLib.Optimization.tangent_halfspace_le_of_mem_convexHull_arcPolytopeVertices_of_le_two`, `PaperLib.Optimization.sq_add_sq_le_sec_sq_of_mem_convexHull_arcPolytopeVertices`.
- `PaperLib.Optimization.arcPolytopeExcessArea_def`, `PaperLib.Optimization.arcPolytopeExcessArea_apply`, `PaperLib.Optimization.arcPolytopeChordArea_def`, `PaperLib.Optimization.arcPolytopeChordArea_apply`, `PaperLib.Optimization.arcPolytopeChordArea_eq_excessArea_add`, `PaperLib.Optimization.arcPolytopeExcessArea_le_arcPolytopeChordArea`, `PaperLib.Optimization.arcPolytopeExcessArea_pos`, `PaperLib.Optimization.arcPolytopeExcessArea_strictAnti`, `PaperLib.Optimization.tendsto_arcPolytopeExcessArea_zero`.
- `PaperLib.Optimization.not_forall_tangent_halfspace_le_of_step_lt_pi`: counterexample showing necessity of the `U - L ≤ 2 * π` span bound for `N ≥ 3`. Non-vacuity and sharpness witnesses on the quarter-circle are also verified as `private` theorems.

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hijazi, Coffrin & Van Hentenryck 2016](https://doi.org/10.1007/s12532-016-0112-z), *Convex quadratic relaxations for mixed-integer nonlinear programs in power systems*; [Coffrin, Hijazi & Van Hentenryck 2015](https://doi.org/10.1109/tpwrs.2015.2463111), *The QC Relaxation: A Theoretical and Computational Study on Optimal Power Flow*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*


### Cosine Curvature Regimes and Tangent-Boundary Roots

`PaperLib.Optimization.Convex.TrigEnvelope.CosineCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TrigEnvelope/CosineCurvature.lean) · 49 public theorems · 7 definitions · 890 lines

Reusable curvature-classification and tangent-boundary infrastructure for `Real.cos` on intervals `[L, U]` of length `U - L ≤ π`.

**Main definitions**

- `PaperLib.Optimization.cosTangent`, `PaperLib.Optimization.cosSecant`, `PaperLib.Optimization.unifGrid`: cosine tangent line, secant chord, and uniform grid primitives.
- `PaperLib.Optimization.IsCosConvexConcave`, `PaperLib.Optimization.IsCosConcaveConvex`: convex-then-concave and concave-then-convex inflection-point predicates.
- `PaperLib.Optimization.cosUpperBoundRoot`, `PaperLib.Optimization.cosLowerBoundRoot`: unique upper- and lower-envelope tangent-boundary roots in the convex-then-concave inflection regime.

**Main results**

- `PaperLib.Optimization.cosTangent_self`, `PaperLib.Optimization.cosTangent_neg`, `PaperLib.Optimization.cosSecant_left`, `PaperLib.Optimization.cosSecant_right`, `PaperLib.Optimization.cosSecant_neg`, `PaperLib.Optimization.unifGrid_mem_Icc`, `PaperLib.Optimization.unifGrid_zero`, `PaperLib.Optimization.unifGrid_last`, `PaperLib.Optimization.unifGrid_neg_rev`: endpoint, containment, and reflection symmetries.
- `PaperLib.Optimization.strictConcaveOn_cos_of_nonneg`, `PaperLib.Optimization.strictConvexOn_cos_of_nonpos`, `PaperLib.Optimization.cos_eq_zero_unique_of_sub_le_pi`, `PaperLib.Optimization.isCosConvexConcave_iff_sign`, `PaperLib.Optimization.isCosConcaveConvex_iff_sign`, `PaperLib.Optimization.isCosConcaveConvex_neg_iff`, `PaperLib.Optimization.cos_curvature_classification`, and mutual exclusivity lemmas: exhaustive four-regime curvature classification of `Real.cos` on `[L, U]` (`U - L ≤ π`).
- `PaperLib.Optimization.cos_le_cosTangent_of_concaveOn`, `PaperLib.Optimization.cosTangent_le_cos_of_convexOn`, `PaperLib.Optimization.cos_le_affine_of_convexOn`, `PaperLib.Optimization.affine_le_cos_of_concaveOn`, `PaperLib.Optimization.existsUnique_cosUpperBoundRoot`, `PaperLib.Optimization.cos_le_cosTangent_of_mem_Icc_cosUpperBoundRoot`, `PaperLib.Optimization.cos_le_cosSecant_of_convexConcave`, `PaperLib.Optimization.existsUnique_cosLowerBoundRoot`, `PaperLib.Optimization.cosTangent_le_cos_of_mem_Icc_cosLowerBoundRoot`, `PaperLib.Optimization.cosSecant_le_cos_of_convexConcave`, `PaperLib.Optimization.existsUnique_cosUpperBoundRoot_concaveConvex`, `PaperLib.Optimization.existsUnique_cosLowerBoundRoot_concaveConvex`: existence, uniqueness, and full-interval tangent and secant envelope inequalities across inflection points.

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Hijazi, Coffrin & Van Hentenryck 2016](https://doi.org/10.1007/s12532-016-0112-z), *Convex quadratic relaxations for mixed-integer nonlinear programs in power systems*; [Coffrin, Hijazi & Van Hentenryck 2015](https://doi.org/10.1109/tpwrs.2015.2463111), *The QC Relaxation: A Theoretical and Computational Study on Optimal Power Flow*


### Curvature-Aware Polyhedral Trigonometric Convex Envelopes

`PaperLib.Optimization.Convex.TrigEnvelope.CurvatureTrigEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TrigEnvelope/CurvatureTrigEnvelope.lean) · 13 public theorems · 2 definitions · 598 lines

Curvature-aware polyhedral convex envelopes `PaperLib.Optimization.InPolyCosEnvelope` and `PaperLib.Optimization.InPolySinEnvelope` for univariate cosine and sine functions on arbitrary intervals `[L, U]` with `L < U` and `U - L ≤ π`, including intervals containing an interior inflection point.

**Main definitions**

- `PaperLib.Optimization.InPolyCosEnvelope`: curvature-aware polyhedral cosine envelope membership on `[L, U]` with `Ntan` tangent lines.
- `PaperLib.Optimization.InPolySinEnvelope`: curvature-aware polyhedral sine envelope membership on `[L, U]` via the phase shift `x ↦ x - π / 2`.

**Main results**

- `PaperLib.Optimization.inPolyCosEnvelope_neg_iff`, `PaperLib.Optimization.inPolyCosEnvelope_iff_of_nonneg`, `PaperLib.Optimization.inPolyCosEnvelope_iff_of_nonpos`, `PaperLib.Optimization.inPolyCosEnvelope_iff_of_convexConcave`, `PaperLib.Optimization.inPolyCosEnvelope_iff_of_concaveConvex`, `PaperLib.Optimization.inPolySinEnvelope_iff`: reflection symmetry and regime reductions.
- `PaperLib.Optimization.cos_mem_inPolyCosEnvelope`, `PaperLib.Optimization.convex_setOf_inPolyCosEnvelope`, `PaperLib.Optimization.convex_inPolyCosEnvelope`, `PaperLib.Optimization.sin_mem_inPolySinEnvelope`, `PaperLib.Optimization.convex_inPolySinEnvelope`: pointwise soundness and planar convexity of the polyhedral cosine and sine envelopes.

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hijazi, Coffrin & Van Hentenryck 2016](https://doi.org/10.1007/s12532-016-0112-z), *Convex quadratic relaxations for mixed-integer nonlinear programs in power systems*; [Coffrin, Hijazi & Van Hentenryck 2015](https://doi.org/10.1109/tpwrs.2015.2463111), *The QC Relaxation: A Theoretical and Computational Study on Optimal Power Flow*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*


### Quadratic-Convex (QC) Trigonometric Envelopes

`PaperLib.Optimization.Convex.TrigEnvelope.QCTrigEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TrigEnvelope/QCTrigEnvelope.lean) · 20 public theorems · 6 definitions · 675 lines

Domain-agnostic quadratic-convex (QC) relaxation envelopes for `Real.cos` and `Real.sin` on subintervals `[xLo, xHi] ⊆ [-π / 2, π / 2]`, together with soundness, convexity in `ℝ × ℝ`, exact interval value bounds for trilinear lifting, and non-vacuity and sharpness witnesses.

**Main definitions**

- `PaperLib.Optimization.InQCCosEnvelope`: quadratic-convex (QC) cosine envelope predicate on `[xLo, xHi]`, bounded below by the secant chord and above by the symmetric quadratic cap.
- `PaperLib.Optimization.InQCSinEnvelope`: quadratic-convex (QC) sine envelope predicate on `[xLo, xHi]`, combining symmetric tangent-shifted lines when `0 ∈ [xLo, xHi]` with one-sided secant bounds on nonnegative or nonpositive intervals.
- `PaperLib.Optimization.qcCosMin`, `PaperLib.Optimization.qcCosMax`: exact interval lower and upper bounds on the QC cosine envelope over `[xLo, xHi]`.
- `PaperLib.Optimization.qcSinMin`, `PaperLib.Optimization.qcSinMax`: exact interval lower and upper bounds on the QC sine envelope over `[xLo, xHi]`.

**Main results**

- `PaperLib.Optimization.inQCCosEnvelope_def`, `PaperLib.Optimization.inQCCosEnvelope_iff`, `PaperLib.Optimization.inQCSinEnvelope_def`, `PaperLib.Optimization.inQCSinEnvelope_iff`.
- `PaperLib.Optimization.cos_mem_inQCCosEnvelope`, `PaperLib.Optimization.sin_mem_inQCSinEnvelope`: pointwise soundness of the QC cosine and sine envelopes on `[xLo, xHi] ⊆ [-π / 2, π / 2]`.
- `PaperLib.Optimization.convex_inQCCosEnvelope`, `PaperLib.Optimization.convex_inQCSinEnvelope`: convexity of the restricted QC envelope regions in `ℝ × ℝ`.
- `PaperLib.Optimization.qcCosMin_def`, `PaperLib.Optimization.qcCosMax_def`, `PaperLib.Optimization.qcSinMin_def`, `PaperLib.Optimization.qcSinMax_def`, `PaperLib.Optimization.qcCosMin_le_of_inQCCosEnvelope`, `PaperLib.Optimization.le_qcCosMax_of_inQCCosEnvelope`, `PaperLib.Optimization.qcCosMin_le_cos`, `PaperLib.Optimization.cos_le_qcCosMax`, `PaperLib.Optimization.qcCosMin_le_qcCosMax`, `PaperLib.Optimization.qcSinMin_le_sin`, `PaperLib.Optimization.sin_le_qcSinMax`, `PaperLib.Optimization.qcSinMin_le_qcSinMax`.
- Non-vacuity and sharpness witnesses on `[-π / 3, π / 3]` are verified as `private` theorems.

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Coffrin, Hijazi & Van Hentenryck 2015](https://doi.org/10.1109/tpwrs.2015.2463111), *The QC Relaxation: A Theoretical and Computational Study on Optimal Power Flow*; [Hijazi, Coffrin & Van Hentenryck 2016](https://doi.org/10.1007/s12532-016-0112-z), *Convex quadratic relaxations for mixed-integer nonlinear programs in power systems*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*


### Quadratic McCormick Envelopes and Box-Lifted Polytope Representations

`PaperLib.Optimization.Convex.TrigEnvelope.QuadraticMcCormick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TrigEnvelope/QuadraticMcCormick.lean) · 38 public theorems · 5 definitions · 675 lines

Domain-agnostic convex-optimization infrastructure for the scalar quadratic McCormick envelope on a compact interval, finite extreme-point convex-hull representations, multilinear box-lift vertices in `ℝ⁶` and `ℝ⁴`, and factorized-weight marginal linking identities.

**Main definitions**

- `PaperLib.Optimization.IsQuadEnvelope`: scalar quadratic convex envelope predicate on `[xLo, xHi]`.
- `PaperLib.Optimization.IsExtremePointRep`: finite extreme-point convex-hull representation over a family `v : ι → E`.
- `PaperLib.Optimization.boxEndpoint`: binary endpoint selector `Fin 2 → ℝ` for `[a, b]`.
- `PaperLib.Optimization.boxLiftVertex`: `4|ι|` box-lifted polytope vertices in `ℝ⁶`.
- `PaperLib.Optimization.trilinearBoxVertex`: eight-corner trilinear box-lift vertices in `ℝ⁴`.

**Main results**

- **Quadratic McCormick convex envelope**: `PaperLib.Optimization.isQuadEnvelope_def`, `PaperLib.Optimization.isQuadEnvelope_iff`, `PaperLib.Optimization.IsQuadEnvelope.sq_le`, `PaperLib.Optimization.IsQuadEnvelope.le_secant`, `PaperLib.Optimization.IsQuadEnvelope.nonneg`, `PaperLib.Optimization.isQuadEnvelope_self`, `PaperLib.Optimization.IsQuadEnvelope.min_sq_le`, `PaperLib.Optimization.IsQuadEnvelope.le_max_sq`, `PaperLib.Optimization.IsQuadEnvelope.sq_le_and_le_sq_of_nonneg`, `PaperLib.Optimization.IsQuadEnvelope.sq_le_and_le_sq_of_nonpos`, `PaperLib.Optimization.convex_isQuadEnvelope`, `PaperLib.Optimization.convexHull_quadGraph_eq`.
- **Extreme-point representations**: `PaperLib.Optimization.isExtremePointRep_def`, `PaperLib.Optimization.isExtremePointRep_iff`, `PaperLib.Optimization.isExtremePointRep_self`, `PaperLib.Optimization.convex_isExtremePointRep`, `PaperLib.Optimization.isExtremePointRep_iff_mem_convexHull`.
- **Box endpoints, box-lifted vertices, and trilinear envelopes**: `PaperLib.Optimization.boxEndpoint_def`, `PaperLib.Optimization.boxEndpoint_zero`, `PaperLib.Optimization.boxEndpoint_one`, `PaperLib.Optimization.boxEndpoint_mem_Icc`, `PaperLib.Optimization.isExtremePointRep_boxEndpoint_iff`, `PaperLib.Optimization.boxLiftVertex_def`, `PaperLib.Optimization.boxLiftVertex_apply`, `PaperLib.Optimization.boxLiftVertex_factorized_sum`, `PaperLib.Optimization.exists_factorized_boxLiftVertex_rep`, `PaperLib.Optimization.boxLiftVertex_rep`, `PaperLib.Optimization.convex_convexHull_boxLiftVertex`, `PaperLib.Optimization.trilinearBoxVertex_def`, `PaperLib.Optimization.trilinearBoxVertex_apply`, `PaperLib.Optimization.trilinearBoxVertex_factorized_sum`, `PaperLib.Optimization.exists_factorized_trilinearBoxVertex_rep`, `PaperLib.Optimization.trilinearBoxVertex_rep`, `PaperLib.Optimization.convex_convexHull_trilinearBoxVertex`, `PaperLib.Optimization.boxLift_marginal_linking_eq_zero`, `PaperLib.Optimization.trilinearBox_marginal_linking_eq_zero`.
- **Sharpness and counterexamples**: `PaperLib.Optimization.not_min_sq_le_at_zero`, `PaperLib.Optimization.quadEnvelope_min_sq_counterexample` (additional non-vacuity and sharpness witnesses are verified as `private` theorems).

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Al-Khayyal & Falk 1983](https://doi.org/10.1287/moor.8.2.273), *Jointly Constrained Biconvex Programming*


### Symmetric Trigonometric and Quadratic Convex Envelopes

`PaperLib.Optimization.Convex.TrigEnvelope.SymmetricTrigEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/TrigEnvelope/SymmetricTrigEnvelope.lean) · 17 public theorems · 1 definitions · 371 lines

Reusable real convex-envelope infrastructure bridging bilinear McCormick envelopes (`PaperLib.Optimization.IsBoxMcCormick`, `PaperLib.Optimization.IsBilinearMcCormick`), univariate quadratic envelopes (`PaperLib.Optimization.IsQuadEnvelope`), and symmetric trigonometric envelopes on `[-θMax, θMax]` up to `θMax ≤ Real.pi` for nonlinear optimization and AC optimal power flow:

1. **Bilinear and quadratic envelope bridges**: exact unit-box bridge `PaperLib.Optimization.isBoxMcCormick_iff_isBilinearMcCormick` from `PaperLib.Optimization.IsBoxMcCormick` on `[0, 1] × [uLo, uHi]` to `PaperLib.Optimization.IsBilinearMcCormick`; endpoint exactness (`PaperLib.Optimization.IsQuadEnvelope.eq_sq_of_eq_lo`, `PaperLib.Optimization.IsQuadEnvelope.eq_sq_of_eq_hi`), interval recovery (`PaperLib.Optimization.IsQuadEnvelope.mem_Icc`), comparison `PaperLib.Optimization.IsQuadEnvelope.isBoxMcCormick` showing tightness over diagonal McCormick, and joint convexity `PaperLib.Optimization.convex_isQuadEnvelope_set` for `PaperLib.Optimization.IsQuadEnvelope`.
2. **Symmetric sine envelope and cosine-relaxation extensions**: the symmetric tangent-shifted strip `PaperLib.Optimization.IsSinEnvelope` for `sin θ` on `[-θMax, θMax]` (`PaperLib.Optimization.isSinEnvelope_neg`, `PaperLib.Optimization.convex_isSinEnvelope`, and unconditional validity `PaperLib.Optimization.isSinEnvelope_sin` for `0 ≤ θMax ≤ Real.pi`), together with parity (`PaperLib.Optimization.isCosineRelaxed_neg`) and degenerate-boundary validity (`PaperLib.Optimization.isCosineRelaxed_cos_of_nonneg` for `0 ≤ θMax ≤ Real.pi`) for canonical `PaperLib.Optimization.IsCosineRelaxed`.
3. **Sharpness and out-of-bounds results**: general out-of-interval exclusion (`PaperLib.Optimization.not_isQuadEnvelope_of_lt_or_gt`) and concrete sharpness witnesses for `PaperLib.Optimization.IsQuadEnvelope` and `PaperLib.Optimization.IsSinEnvelope`.

**Main definitions**

- `PaperLib.Optimization.IsSinEnvelope`: symmetric polyhedral strip convex envelope for `s = Real.sin θ` on `[-θMax, θMax]`.

**Main results**

- **Bilinear & quadratic envelope bridges**: `PaperLib.Optimization.isBoxMcCormick_iff_isBilinearMcCormick`, `PaperLib.Optimization.IsQuadEnvelope.eq_sq_of_eq_lo`, `PaperLib.Optimization.IsQuadEnvelope.eq_sq_of_eq_hi`, `PaperLib.Optimization.IsQuadEnvelope.mem_Icc`, `PaperLib.Optimization.IsQuadEnvelope.isBoxMcCormick`, `PaperLib.Optimization.convex_isQuadEnvelope_set`.
- **Symmetric sine envelope & `PaperLib.Optimization.IsCosineRelaxed` extensions**: `PaperLib.Optimization.isSinEnvelope_def`, `PaperLib.Optimization.isSinEnvelope_iff`, `PaperLib.Optimization.isSinEnvelope_neg`, `PaperLib.Optimization.convex_isSinEnvelope`, `PaperLib.Optimization.isSinEnvelope_sin`, `PaperLib.Optimization.isCosineRelaxed_neg`, `PaperLib.Optimization.isCosineRelaxed_cos_of_nonneg`.
- **Sharpness & out-of-bounds results**: `PaperLib.Optimization.not_isQuadEnvelope_of_lt_or_gt`, `PaperLib.Optimization.not_isQuadEnvelope_sq_outside`, `PaperLib.Optimization.not_isSinEnvelope_sin_outside`, `PaperLib.Optimization.not_isSinEnvelope_sin_above_pi`.

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hijazi, Coffrin & Van Hentenryck 2016](https://doi.org/10.1007/s12532-016-0112-z), *Convex quadratic relaxations for mixed-integer nonlinear programs in power systems*; [Coffrin, Hijazi & Van Hentenryck 2015](https://doi.org/10.1109/tpwrs.2015.2463111), *The QC Relaxation: A Theoretical and Computational Study on Optimal Power Flow*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*


### Weighted-Norm Local Inverse Localization and Strongly Convex Envelope Differentiation

`PaperLib.Optimization.Convex.WeightedInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/WeightedInverse.lean) · 34 public theorems · 0 definitions · 982 lines

Two reusable analytical pillars for second-order and bilevel/minimax optimization:

1. **Weighted ellipsoid geometry and local inverse localization (`Matrix`)**: On `EuclideanSpace ℝ d` (`[Fintype d] [DecidableEq d]`), positive-definite weighted-norm duality and Cauchy–Schwarz via `CFC.sqrt H`, Loewner comparison and two-sided inverse bounds, ellipsoid–ball inclusion, and the quantitative weighted-norm local inverse localization theorem for strongly convex potentials.
2. **Strongly convex envelope (Danskin) and elementary implicit differentiation (`TauCeti`)**: On real Hilbert spaces `E, F`, local/global Lipschitz stability of strongly convex minimizers, an elementary sandwich proof of Danskin's theorem with envelope smoothness, and elementary Fréchet differentiation of implicit minimizers with the bilevel hypergradient chain rule.

**Main declarations**

- `Matrix.weightedNorm_inv_sq_eq_inner`, `Matrix.weightedNorm_eq_norm_sqrt`, `Matrix.weightedNorm_inv_eq_norm_inv_sqrt`, `Matrix.abs_inner_le_weightedNorm_inv_mul_weightedNorm`, `Matrix.inner_le_weightedNorm_inv_mul_weightedNorm`, `Matrix.weightedNorm_le_of_le`, `Matrix.weightedDist_le_of_le`, `Matrix.weightedClosedBall_subset_of_le`, `Matrix.inv_le_and_le_inv_of_loewner`, `Matrix.weightedNorm_inv_le_of_le`, `Matrix.weightedNorm_smul_one`, `Matrix.weightedClosedBall_subset_closedBall_of_smul_one_le`.
- `Matrix.weightedNorm_sub_le_of_weighted_monotone`, `Matrix.existsUnique_weightedLocalInverse_of_pos`, `Matrix.existsUnique_weightedLocalInverse`, `Matrix.existsUnique_weightedLocalInverse_sub`, `Matrix.existsUnique_weightedLocalInverse_at`.
- `TauCeti.iInf_eq_of_isMinOn`, `TauCeti.lipschitzOn_argMin_of_strongConvexOn`, `TauCeti.lipschitz_argMin_of_strongConvexOn`, `TauCeti.lipschitzWith_argMin_of_strongConvexOn`, `TauCeti.hasGradientAt_iInf_of_isMinOn`, `TauCeti.hasGradientAt_iInf_of_strongConvexOn`, `TauCeti.hasLipschitzGrad_iInf_of_strongConvexOn`.
- `TauCeti.hasFDerivAt_implicit_of_equiv`, `TauCeti.norm_ringInverse_le_of_coercive`, `TauCeti.hasFDerivAt_implicit_of_coercive`, `TauCeti.hasFDerivAt_comp_implicit_of_equiv`, `TauCeti.hasFDerivAt_comp_implicit_of_coercive`, `TauCeti.hasGradientAt_comp_implicit_of_coercive`, `TauCeti.hasGradientAt_comp_implicit_of_coercive_selfAdjoint`.
- `Matrix.weightedLocalInverse_witness_fin_two`, `TauCeti.danskin_quadratic_witness_real`, `TauCeti.implicit_hypergradient_witness_real`.

**Sources**: [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Deuflhard 2011](https://doi.org/10.1007/978-3-642-23899-4), *Newton Methods for Nonlinear Problems*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*; [Hiriart-Urruty, Strodiot & Nguyen 1984](https://doi.org/10.1007/bf01442169), *Generalized Hessian matrix and second-order optimality conditions for problems with C1,1 data*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*


