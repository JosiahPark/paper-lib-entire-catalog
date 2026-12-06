# Bilevel

Area `PaperLib.Optimization.Bilevel` of DeepMind's PaperLib: 32 modules, 1,160 public theorems, 249 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjointLipschitzContraction` | 23 | Adjoint Lipschitz Regularity and Contraction Bounds for Bilevel Hypergradients |
| `BivariateWeakConvexity` | 11 | Bivariate Weak Convexity and Regularizer Specializations |
| `Classical` | 45 | Classical Bilevel Optimization: Formulations, Choice Sets, and Mixed-Integer Relaxations |
| `Decomposition` | 57 | Multiobjective Bilevel Optimization and Bilevel Optimization-Based Decomposition |
| `DualReformulation` | 80 | Single-Level Dual Reformulations of Convex Parametric Bilevel Programs |
| `Existence` | 14 | Existence of Optimistic and Pessimistic Bilevel Optima |
| `HolderianErrorBound` | 31 | Hölderian Error Bounds and Uniform Inverse Continuity for Bilevel Optimization |
| `Hypergradient` | 46 | Parametric Contractive Fixed-Point Hypergradients (ITD and AID) |
| `HypergradientSmoothness` | 32 | Smooth Bilevel Hypergradients and Lipschitz Regularity |
| `HypergradientSmoothnessExt` | 15 | Implicit Hypergradients and Ghadimi–Wang Smoothness for Bilevel Optimization |
| `Hypograph` | 23 | Binary-Domain Hypographs, Convex Hulls, and Valid Cut Inequalities |
| `LayeredDAG` | 52 | Layered Directed Acyclic Multigraphs, Unit Flows, and Longest-Path Potentials |
| `LevelBoundedness` | 18 | Local Uniform Level-Boundedness on a Subset and Fiber Attainment |
| `MoreauEnvelope` | 51 | Parametric Moreau Envelopes, Composite Error Bounds, and Parametric Fenchel Conjugates |
| `NeumannEstimator` | 13 | Truncated Neumann Stochastic Hypergradient Estimator and Exponential Bias Decay |
| `NeumannSmoothness` | 7 | Mean-Square and Expected-Norm Smoothness of Truncated Neumann Hypergradient Estimators |
| `OptimisticCcg` | 107 | Optimistic Bilevel Reduction, Mixed-LP KKT Conditions, and Column-and-Constraint Generation |
| `PartialCalmness` | 59 | Partial Calmness, Exact Penalization, and Bilevel KKT Conditions |
| `PartialHessian` | 17 | Partial Gradients, Partial Hessians, and Surrogate Bilevel Hypergradients |
| `PartialInformation` | 60 | Finite Bilevel Min-Max Network Interdiction and Partial-Information C&CG |
| `PessimisticHyperobjective` | 30 | Pessimistic and Optimistic Bilevel Hyperobjectives |
| `PessimisticValue` | 54 | Pessimistic Bilevel Value Functions, Weak Sharp Minima, and First-Order Optimality |
| `SequentialConvergence` | 27 | Constrained Epiconvergence, Hypoconvergence, and Sequential Minimax Stability |
| `SimpleBilevel` | 25 | Simple Bilevel Programming and Sublevel Approximation |
| `SingleLevelReduction` | 27 | Single-Level Reductions for Bilevel Optimization |
| `SmoothEnvelope` | 14 | Smooth Parametric Envelopes and Danskin Differentiability at Singleton Optima |
| `SmoothStronglyConvex` | 36 | Smooth Strongly-Convex Bilevel Problems and Lower-Level Minimizers |
| `SteepestDescent` | 35 | Auxiliary Steepest-Descent Subproblems for Bilevel Programming |
| `SuperquantileGibbs` | 37 | Superquantile Risk Functionals and Temperature-Parametrized Gibbs Measures |
| `Tilting` | 33 | Coefficient Tilting on Binary-Domain Hypographs |
| `TrajectoryConvergence` | 39 | Trajectory Convergence for Constrained Nonconvex Projected and Accelerated Gradient Methods |
| `ValueNetwork` | 42 | Layered Value-Function Networks, Flow-Polytope Duality, and Network Tilting |

### Adjoint Lipschitz Regularity and Contraction Bounds for Bilevel Hypergradients

`PaperLib.Optimization.Bilevel.AdjointLipschitzContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/AdjointLipschitzContraction.lean) · 23 public theorems · 0 definitions · 872 lines

Coercivity, implicit differentiation of $y^*$, adjoint vector Lipschitz continuity, hyperobjective gradient Lipschitz smoothness, lower-level gradient and Hessian contraction estimates, and positive and sharpness witnesses for `IsSmoothStronglyConvexBilevel` under standard Lean axioms.

**Main declarations**

- `Optimization.Bilevel.norm_upperGradY_le`, `lowerHessYY_coercive`, `norm_lowerHessYY_le`, `norm_lowerCrossHessXY_le`, `norm_ringInverse_lowerHessYY_le`, `norm_adjointArgmin_le`, `lowerHessYY_adjointArgmin_add_upperGradY_eq_zero`, `strongConvex_le_lipschitzGrad`.
- `Optimization.Bilevel.lipschitzWith_lowerArgmin`, `hasFDerivAt_lowerArgmin`, `hasGradientAt_hyperobjective`, `lipschitzWith_adjointArgmin`, `lipschitzWith_implicitHypergradient`, `hasLipschitzGrad_hyperobjective`, `exists_pos_lipschitz_bilevel_constants`.
- `Optimization.Bilevel.norm_sub_smul_lowerGradY_le`, `norm_sub_smul_lowerGradY_le_of_nontrivial`, `opNorm_one_sub_smul_le_of_coercive_selfAdjoint`, `opNorm_one_sub_smul_le_of_coercive_selfAdjoint_of_nontrivial`, `opNorm_one_sub_smul_lowerHessYY_le`, `opNorm_one_sub_smul_lowerHessYY_le_of_nontrivial`.
- `Optimization.Bilevel.exists_nontrivial_smoothStronglyConvexBilevel_avg`, `not_existsUnique_lowerMinimizer_of_flat`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Colson, Marcotte & Savard 2007](https://doi.org/10.1007/s10479-007-0176-2), *An overview of bilevel optimization*; [Ghadimi & Wang 2018](https://doi.org/10.48550/arxiv.1802.02246), *Approximation Methods for Bilevel Programming*; [Ji, Yang & Liang 2020](https://doi.org/10.48550/arxiv.2010.07962), *Bilevel Optimization: Convergence Analysis and Enhanced Design*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*


### Bivariate Weak Convexity and Regularizer Specializations

`PaperLib.Optimization.Bilevel.BivariateWeakConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/BivariateWeakConvexity.lean) · 11 public theorems · 1 definitions · 234 lines

Theory of bivariate `(ρ₁, ρ₂)`-weak convexity on products of sets `X ×ˢ Y` in real inner product spaces `H₁ × H₂`, including secant characterizations, closure under monotonicity, addition, nonnegative scaling, partial slices, the bilinear-convex product theorem `(x, y) ↦ x * P y`, and specializations to the coordinate `ℓ₁` and group `ℓ₂,₁` regularizers.

**Main declarations**

- `IsBivariateWeaklyConvexOn`, `isBivariateWeaklyConvexOn_def`, `isBivariateWeaklyConvexOn_iff`, `isBivariateWeaklyConvexOn_iff_secant`.
- `IsBivariateWeaklyConvexOn.mono`, `IsBivariateWeaklyConvexOn.add`, `IsBivariateWeaklyConvexOn.smul`, `IsBivariateWeaklyConvexOn.isWeaklyConvexOn_left`, `IsBivariateWeaklyConvexOn.isWeaklyConvexOn_right`.
- `isBivariateWeaklyConvexOn_mul_of_convexOn_lipschitz`, `isBivariateWeaklyConvexOn_l1_regularizer`, `isBivariateWeaklyConvexOn_group_l21_regularizer`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*


### Classical Bilevel Optimization: Formulations, Choice Sets, and Mixed-Integer Relaxations

`PaperLib.Optimization.Bilevel.Classical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/Classical.lean) · 45 public theorems · 19 definitions · 600 lines

Reusable foundational structures and choice-mapping theory for classical continuous and mixed-integer bilevel optimization programs $P = (F, f, G, g)$ over decision spaces $U$ and $L$ with upper and lower constraint index types `ιU` and `ιL`, proved under standard Lean axioms:

1. **Formulations and choice mappings**: `BilevelProgram`, `lowerFeasibleSet`, `constraintSet`, `reactionSet`, `inducibleRegion`, `lowerValue`, `lowerValueEReal`, `optimisticChoice`, `pessimisticChoice`, `pessimisticSet`, `pessimisticValue`, `IsOptimisticOptimum`, `IsPessimisticOptimum`, `IsUncoupled`, and `HasLowerMFCQ`.
2. **Uncoupled characterizations and compactness**: equivalence between optimistic optimality and the optimistic-choice formulation, slice compactness of `lowerFeasibleSet` and `reactionSet`, nonemptiness of `optimisticChoice` and `pessimisticChoice`, and pessimistic value-function reformulation under uncoupled upper constraints.
3. **Mixed-integer bilevel programs and Moore–Bard relaxation asymmetry**: `MixedIntBilevelProgram`, `mixedIntReactionSet`, `mixedIntInducibleRegion`, `IsMixedIntOptimisticOptimum` (over canonical `mixedIntPoints`), upper-integrality relaxation lower-bound validity, and the Moore–Bard counterexample showing that lower-integrality relaxation can fail to provide a valid lower bound.

**Main declarations**

- `Optimization.Bilevel.BilevelProgram`, `BilevelProgram.lowerFeasibleSet`, `BilevelProgram.constraintSet`, `BilevelProgram.reactionSet`, `BilevelProgram.inducibleRegion`, `BilevelProgram.lowerValue`, `BilevelProgram.lowerValueEReal`, `BilevelProgram.optimisticChoice`, `BilevelProgram.pessimisticChoice`, `BilevelProgram.pessimisticSet`, `BilevelProgram.pessimisticValue`, `BilevelProgram.IsOptimisticOptimum`, `BilevelProgram.IsPessimisticOptimum`, `BilevelProgram.IsUncoupled`, `BilevelProgram.HasLowerMFCQ`.
- `Optimization.Bilevel.BilevelProgram.isOptimisticOptimum_iff_optimisticChoice_uncoupled`, `BilevelProgram.isCompact_reactionSet_of_uncoupled`, `BilevelProgram.upperObj_eq_pessimisticValue_of_mem_pessimisticChoice`, `BilevelProgram.isPessimisticOptimum_iff_pessimisticValue_uncoupled`.
- `Optimization.Bilevel.MixedIntBilevelProgram`, `Optimization.Bilevel.mixedIntReactionSet`, `Optimization.Bilevel.mixedIntInducibleRegion`, `Optimization.Bilevel.IsMixedIntOptimisticOptimum`, `Optimization.Bilevel.mixedIntInducibleRegion_subset_upperRelax`, `Optimization.Bilevel.sInf_upperRelax_le_sInf_mixedInt`, `Optimization.Bilevel.exists_lowerRelax_invalid_lowerBound`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Colson, Marcotte & Savard 2007](https://doi.org/10.1007/s10479-007-0176-2), *An overview of bilevel optimization*; [Sinha, Malo & Deb 2017](https://doi.org/10.1109/tevc.2017.2712906), *A Review on Bilevel Optimization: From Classical to Evolutionary Approaches and Applications*


### Multiobjective Bilevel Optimization and Bilevel Optimization-Based Decomposition

`PaperLib.Optimization.Bilevel.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/Decomposition.lean) · 57 public theorems · 15 definitions · 731 lines

Reusable foundational theory for two extensions of single-objective continuous bilevel programming, proved under standard Lean axioms:

1. **Multiobjective bilevel optimization and semi-vectorial scalarization**: `MOBilevelProgram`, `paretoReactionSet`, `moInducibleRegion`, `IsOptimisticMOOptimum`, recovery of single-objective bilevel programs on singleton objective index types (`Fin 1` / `[Unique]`), and semi-vectorial weighted-sum scalarization via `Multiobjective.IsEfficient` and `Multiobjective.weightedObj`.
2. **Bilevel Optimization-Based Decomposition (BOBD)**: `BOBDProgram` over canonical `Optimization.NonlinearProgram`, coordinate-splitting equivalence between an inequality-constrained single-level program and its same-objective bilevel reformulation under lower-variable independence of upper-level constraints, lower-slice attainment converse (`IsOptimisticOptimum`), equality of infimal optimal values, and an explicit non-attainment sharpness witness on `ℝ × ℝ`.

**Main declarations**

- `Optimization.Bilevel.MOBilevelProgram`, `MOBilevelProgram.toConstraintBilevel`, `MOBilevelProgram.lowerFeasibleSet`, `MOBilevelProgram.constraintSet`, `MOBilevelProgram.lowerFeasibleSet_eq_bilevelProgram`, `MOBilevelProgram.constraintSet_eq_bilevelProgram`, `MOBilevelProgram.paretoReactionSet`, `MOBilevelProgram.moInducibleRegion`, `MOBilevelProgram.IsOptimisticMOOptimum`.
- `Optimization.Bilevel.MOBilevelProgram.toScalarBilevel`, `MOBilevelProgram.mem_moInducibleRegion_iff_scalar`, `MOBilevelProgram.isOptimisticMOOptimum_iff_scalar`, `MOBilevelProgram.weightedLowerBilevel`, `MOBilevelProgram.weighted_reactionSet_subset_pareto`, `MOBilevelProgram.weighted_inducibleRegion_subset_mo`, `MOBilevelProgram.sInf_mo_le_sInf_weighted`.
- `Optimization.Bilevel.BOBDProgram`, `BOBDProgram.toBilevelProgram`, `BOBDProgram.UpperOnlyConstraints`, `BOBDProgram.sigma_mem_feasibleSet_of_mem_inducibleRegion`, `BOBDProgram.isOptimisticOptimum_of_isGlobalMin`, `BOBDProgram.isOptimisticOptimum_iff_isGlobalMin_of_attained`, `BOBDProgram.sInf_single_eq_sInf_bilevel_of_attained`.
- `Optimization.Bilevel.exists_bobd_failure_without_attainment`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Sinha, Malo & Deb 2017](https://doi.org/10.1109/tevc.2017.2712906), *A Review on Bilevel Optimization: From Classical to Evolutionary Approaches and Applications*; [Eichfelder 2008](https://doi.org/10.1007/s10107-008-0259-0), *Multiobjective bilevel optimization*; [Kleinert, Labbé, Ljubić & Schmidt 2021](https://doi.org/10.1016/j.ejco.2021.100007), *A Survey on Mixed-Integer Programming Techniques in Bilevel Optimization*


### Single-Level Dual Reformulations of Convex Parametric Bilevel Programs

`PaperLib.Optimization.Bilevel.DualReformulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/DualReformulation.lean) · 80 public theorems · 32 definitions · 1,479 lines

General theory for single-level reformulations of bilevel optimization problems with a convex, differentiable, affinely equality-coupled lower-level parametric program:

1. **Parametric lower-level programs & Lagrangian duality**: `ParamProgram`, `IsFollowerFeasible`, `followerFeasibleSet`, `followerOptVal` (in `EReal`), `followerResponse`, `bilevelFeasibleSet`, `lagrangian`, `dualFun` (in `EReal`), `dualOptVal` (in `EReal`), `strongDualSet`, `certifiableSet`, `dualityGap`, weak duality, and Lagrangian convexity/stationarity.
2. **Five single-level reformulations & projection equivalence**: `IsMPCCFeasible`, `IsWDPFeasibleEps`, `IsMDPFeasibleEps`, `IsEMDPFeasibleEps`, `IsLDRFeasibleEps` (and their exact `ε = 0` specializations and `(x, y)`-projection sets), proving that all five exact reformulations project onto the identical certifiable subset `certifiableSet P`.
3. **Certified three-term suboptimality & minimum lifting tolerances**: for `0 ≤ ε`, every feasible point of `ε`-WDP, `ε`-MDP, `ε`-eMDP, or `ε`-LDR certifies finiteness and nonnegativity of follower suboptimality, duality gap, and multiplier suboptimality summing to at most `ε`; `dualityGap` gives the exact lifting threshold for `ε`-LDR and `ε`-WDP (with global infimum attainment under strong convexity).
4. **Planar non-vacuity and sharpness witnesses**: concrete `EuclideanSpace ℝ (Fin 2)` programs exhibiting simultaneous exact lifting, a strictly positive duality gap `τ = 1`, and sharpness of the nonempty-response condition for `certifiableSet = bilevelFeasibleSet → strongDualSet = upperSet`.

**Main declarations**

- `Optimization.Bilevel.ParamProgram`, `Optimization.Bilevel.ParamProgram.IsFollowerFeasible`, `Optimization.Bilevel.ParamProgram.followerFeasibleSet`, `Optimization.Bilevel.ParamProgram.followerOptVal`, `Optimization.Bilevel.ParamProgram.followerResponse`, `Optimization.Bilevel.ParamProgram.bilevelFeasibleSet`, `Optimization.Bilevel.ParamProgram.lagrangian`, `Optimization.Bilevel.ParamProgram.dualFun`, `Optimization.Bilevel.ParamProgram.dualOptVal`, `Optimization.Bilevel.ParamProgram.strongDualSet`, `Optimization.Bilevel.ParamProgram.certifiableSet`, `Optimization.Bilevel.ParamProgram.dualityGap`.
- `Optimization.Bilevel.ParamProgram.IsMPCCFeasible`, `Optimization.Bilevel.ParamProgram.IsWDPFeasibleEps`, `Optimization.Bilevel.ParamProgram.IsMDPFeasibleEps`, `Optimization.Bilevel.ParamProgram.IsEMDPFeasibleEps`, `Optimization.Bilevel.ParamProgram.IsLDRFeasibleEps`, `Optimization.Bilevel.ParamProgram.mpccProj`, `Optimization.Bilevel.ParamProgram.wdpProj`, `Optimization.Bilevel.ParamProgram.mdpProj`, `Optimization.Bilevel.ParamProgram.emdpProj`, `Optimization.Bilevel.ParamProgram.ldrProj`.
- `Optimization.Bilevel.ParamProgram.mpccProj_eq_certifiableSet`, `Optimization.Bilevel.ParamProgram.wdpProj_eq_certifiableSet`, `Optimization.Bilevel.ParamProgram.mdpProj_eq_certifiableSet`, `Optimization.Bilevel.ParamProgram.emdpProj_eq_certifiableSet`, `Optimization.Bilevel.ParamProgram.ldrProj_eq_certifiableSet`, `Optimization.Bilevel.ParamProgram.certifiableSet_eq_bilevelFeasibleSet_iff`, `Optimization.Bilevel.ParamProgram.certifiableSet_eq_bilevelFeasibleSet_iff_strongDualSet`.
- `Optimization.Bilevel.ParamProgram.three_term_suboptimality_of_isWDPFeasibleEps`, `Optimization.Bilevel.ParamProgram.three_term_suboptimality_of_isMDPFeasibleEps`, `Optimization.Bilevel.ParamProgram.three_term_suboptimality_of_isEMDPFeasibleEps`, `Optimization.Bilevel.ParamProgram.three_term_suboptimality_of_isLDRFeasibleEps`.
- `Optimization.Bilevel.ParamProgram.ldr_lift_of_dualityGap_lt`, `Optimization.Bilevel.ParamProgram.not_ldr_lift_of_lt_dualityGap`, `Optimization.Bilevel.ParamProgram.ldr_lift_at_dualityGap_iff`, `Optimization.Bilevel.ParamProgram.not_wdp_lift_of_lt_dualityGap`, `Optimization.Bilevel.ParamProgram.wdp_lift_of_dualityGap_lt_of_attained`, `Optimization.Bilevel.ParamProgram.wdp_lift_at_dualityGap_iff_of_attained`, `Optimization.Bilevel.exists_isMinOn_univ_of_strongConvexOn`, `Optimization.Bilevel.ParamProgram.wdp_lift_of_dualityGap_lt_of_strongConvexOn`, `Optimization.Bilevel.ParamProgram.wdp_lift_at_dualityGap_iff_of_strongConvexOn`, `Optimization.Bilevel.ParamProgram.exact_lifts_of_mem_strongDualSet`.
- `Optimization.Bilevel.exists_strongDual_five_formulations_fin2`, `Optimization.Bilevel.exists_positive_dualityGap_lifting_fin2`, `Optimization.Bilevel.exists_empty_response_certifiable_eq_bilevel_fin2`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Kleinert, Labbé, Ljubić & Schmidt 2021](https://doi.org/10.1016/j.ejco.2021.100007), *A Survey on Mixed-Integer Programming Techniques in Bilevel Optimization*


### Existence of Optimistic and Pessimistic Bilevel Optima

`PaperLib.Optimization.Bilevel.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/Existence.lean) · 14 public theorems · 0 definitions · 874 lines

Reusable foundational existence theory and sharpness counterexamples for continuous and smooth bilevel optimization programs $P = (F, f, G, g)$ under standard Lean axioms:

1. **Optimistic existence under lower-level MFCQ**: Aubin property of `lowerFeasibleSet` via `VariationalAnalysis.hasAubinPropertyAt_of_partialMFCQ`, lower hemicontinuity on `pr₁(Φ)`, closedness and compactness of `inducibleRegion`, and existence of an optimistic bilevel optimum (`exists_isOptimisticOptimum_of_hasLowerMFCQ`).
2. **Pessimistic existence under lower hemicontinuity**: lower semicontinuity of `pessimisticValue` and pessimistic existence for uncoupled upper constraints (`exists_isPessimisticOptimum_of_uncoupled`), together with reaction-graph closedness, `pessimisticSet` closedness, and pessimistic existence for general coupled upper constraints (`exists_isPessimisticOptimum_of_coupled`).
3. **Polynomial sharpness witnesses on `ℝ × ℝ`**:
- `exists_optimistic_failure_joint_mfcq_uncoupled` (uncoupled upper constraints with joint `(x, y)`-MFCQ on all of `Φ`, yet lower-level MFCQ fails at `(0, 2) ∈ Φ` and no optimistic optimum exists),
- `exists_optimistic_failure_without_full_mfcq` (both joint MFCQ and lower-level MFCQ on all of `Φ`, yet lower-level MFCQ fails at `(0, 2) ∈ gph Ω \ Φ` and no optimistic optimum exists),
- `exists_pessimistic_empty_coupled` (coupled upper constraints making `I^p = ∅` despite smooth data, nonempty compact `Φ = I`, and constant `Ψ`),
- `exists_pessimistic_failure_empty_reaction` (coupled upper constraints with nonempty `I^p` and globally lower hemicontinuous `Ψ`, yet `Ψ(0) = ∅` and no pessimistic optimum exists).

**Main declarations**

- `Optimization.Bilevel.BilevelProgram.hasAubinPropertyAt_lowerFeasibleSet_of_hasLowerMFCQ`, `BilevelProgram.lowerHemicontinuousAt_of_forall_hasAubinPropertyAt`, `BilevelProgram.lowerHemicontinuousOn_lowerFeasibleSet_of_hasLowerMFCQ`, `BilevelProgram.isClosed_inducibleRegion_of_hasLowerMFCQ`, `BilevelProgram.exists_isOptimisticOptimum_of_hasLowerMFCQ`.
- `Optimization.Bilevel.BilevelProgram.lowerSemicontinuousOn_pessimisticValue_of_uncoupled`, `BilevelProgram.exists_isPessimisticOptimum_of_uncoupled`, `BilevelProgram.isClosed_reactionGraph_of_lowerHemicontinuousOn`, `BilevelProgram.isClosed_pessimisticSet_of_lowerHemicontinuousOn`, `BilevelProgram.exists_isPessimisticOptimum_of_coupled`.
- `Optimization.Bilevel.exists_optimistic_failure_joint_mfcq_uncoupled`, `Optimization.Bilevel.exists_optimistic_failure_without_full_mfcq`, `Optimization.Bilevel.exists_pessimistic_empty_coupled`, `Optimization.Bilevel.exists_pessimistic_failure_empty_reaction`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Loridan & Morgan 1996](https://doi.org/10.1007/bf00121269), *Weak via strong Stackelberg problem: New results*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*


### Hölderian Error Bounds and Uniform Inverse Continuity for Bilevel Optimization

`PaperLib.Optimization.Bilevel.HolderianErrorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/HolderianErrorBound.lean) · 31 public theorems · 2 definitions · 423 lines

Metric-space regularity predicates and sublevel-localization lemmas for global optimization and bilevel programming:

1. **Metric distance bridges for closed thickenings**: real-valued `Metric.infDist` characterizations of `Metric.cthickening r S`.
2. **Hölderian error bounds (`PaperLib.Optimization.HasHolderianErrorBound`)**: projection and monotonicity API, sublevel-to-thickening containment (`mem_cthickening_of_sub_le`), exterior level-gap lower bounds (`sub_gt_of_notMem_cthickening`), and argmin membership under closedness (`mem_of_le_min`).
3. **Uniform inverse continuity near a target set (`PaperLib.Optimization.HasUniformInverseContinuityOn`)**: projection and monotonicity API, localization of thickened minimizers inside balls around `θStar`, uniform Hölder control, and exterior gap bounds (`sub_gt_of_dist_gt_on`, `HasUniformInverseContinuityOn.sub_gt_of_dist_gt`).
4. **Concrete examples**: quadratic objective `(x - a) ^ 2` on `ℝ` (`hasHolderianErrorBound_sub_sq`), absolute value on `[-1, 1]` (`hasUniformInverseContinuityOn_abs_Icc`), and bounded plateau non-example (`not_hasHolderianErrorBound_trunc_sq`).

**Main definitions**

- `PaperLib.Optimization.HasHolderianErrorBound`: Hölderian error bound around a target set `Θ` with global lower bound `L_min`, scale `η > 0`, exponent `ν > 0`, and sublevel threshold `L_inf > 0`.
- `PaperLib.Optimization.HasUniformInverseContinuityOn`: uniform Hölder inverse continuity of an objective `G` over closed thickenings of `Θ` near a reference point `θStar`.

**Main results**

- `PaperLib.Optimization.mem_cthickening_iff_infDist_le`, `PaperLib.Optimization.infDist_le_of_mem_cthickening`, `PaperLib.Optimization.mem_cthickening_of_infDist_le`: real-valued `Metric.infDist` characterizations of `Metric.cthickening`.
- `PaperLib.Optimization.HasHolderianErrorBound.mem_cthickening_of_sub_le`, `PaperLib.Optimization.HasHolderianErrorBound.sub_gt_of_notMem_cthickening`, `PaperLib.Optimization.HasHolderianErrorBound.mem_of_le_min`: sublevel localization, exterior gap lower bounds, and closed-set minimizer membership.
- `PaperLib.Optimization.sub_gt_of_dist_gt_on`, `PaperLib.Optimization.HasUniformInverseContinuityOn.sub_gt_of_dist_gt`: exterior objective-gap bounds on general sets and thickened level sets.
- `PaperLib.Optimization.hasHolderianErrorBound_sub_sq`, `PaperLib.Optimization.hasUniformInverseContinuityOn_abs_Icc`, `PaperLib.Optimization.not_hasHolderianErrorBound_trunc_sq`: quadratic, absolute-value, and truncated-plateau examples.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Pang 1997](https://doi.org/10.1007/bf02614322), *Error bounds in mathematical programming*; [Bolte, Nguyen, Peypouquet & Suter 2016](https://doi.org/10.1007/s10107-016-1091-6), *From error bounds to the complexity of first-order descent methods for convex functions*


### Parametric Contractive Fixed-Point Hypergradients (ITD and AID)

`PaperLib.Optimization.Bilevel.Hypergradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/Hypergradient.lean) · 46 public theorems · 9 definitions · 972 lines

Reusable optimization infrastructure for parametric contractive fixed-point bilevel problems `min_x E(w*(x), x)` subject to `w*(x) = Φ(w*(x), x)` on real Hilbert spaces `W` and `X`: fixed-point contraction iterates (`lowerIter`), Iterative Differentiation (`itdDerivIter`, `itdObj`), Neumann-series inverse (`oneSubInv`), Approximate Implicit Differentiation (`aidAdjointIter`, `aidHypergrad`), exact implicit hypergradient formulas, Grazzi et al. ITD and AID hypergradient error bounds, iteration-complexity thresholds, and quadratic witnesses on `ℝ × ℝ`.

**Main declarations**

- **Fixed-point and ITD/AID iterates**: `lowerIter`, `lowerIter_zero`, `lowerIter_succ`, `lowerIter_eq_iterate`, `norm_lowerIter_sub_fixedPt_le`, `itdDerivIter`, `itdDerivIter_zero`, `itdDerivIter_succ`, `norm_itdDerivIter_le`, `itdObj`, `itdObj_def`, `hasFDerivAt_lowerIter`, `hasGradientAt_itdObj`.
- **Neumann inverse and AID solver**: `oneSubInv`, `oneSubInv_def`, `oneSubInv_eq_tsum`, `oneSub_comp_oneSubInv`, `oneSubInv_comp_oneSub`, `oneSubInv_eq_one_add_comp`, `norm_oneSubInv_le`, `adjoint_oneSubInv`, `aidAdjointIter`, `aidAdjointIter_zero`, `aidAdjointIter_succ`, `aidAdjointIter_eq_sum`, `aidAdjointIter_sub_exact`, `norm_aidAdjointIter_sub_exact_le`, `norm_aidAdjointIter_sub_exact_le_div`, `aidHypergrad`, `aidHypergrad_def`, `aidHypergrad_zero`.
- **Exact implicit hypergradient**: `fderiv_implicit_fixedPt_eq`, `norm_fderiv_implicit_fixedPt_le`, `hasGradientAt_bilevelObj`.
- **Grazzi et al. ITD/AID error bounds**: `hypergradC1`, `hypergradC1_def`, `hypergradC2`, `hypergradC2_def`, `hypergradC3`, `hypergradC3_def`, `norm_itdDerivIter_sub_exact_le`, `norm_itdHypergrad_sub_exact_le`, `norm_aidHypergrad_sub_exact_le`.
- **Complexity inversions**: `mul_rpow_le_inv_exp_one_mul_log_inv`, `two_mul_pow_add_mul_pow_sub_one_le`, `itd_inexact_bound_of_ge_threshold`, `aid_inexact_bound_of_ge_threshold`.
- **Quadratic witnesses on `ℝ × ℝ`**: `lowerIter_quad_witness`, `itdObj_quad_witness`, `hasGradientAt_exact_quad_witness`, `hasGradientAt_itdObj_quad_witness`, `aidAdjointIter_quad_witness`, `aidHypergrad_quad_witness`, `quad_witness_itd_error_eq`, `quad_witness_error_at_one`.

**Sources**: [Colson, Marcotte & Savard 2007](https://doi.org/10.1007/s10479-007-0176-2), *An overview of bilevel optimization*; [Sinha, Malo & Deb 2017](https://doi.org/10.1109/tevc.2017.2712906), *A Review on Bilevel Optimization: From Classical to Evolutionary Approaches and Applications*; [Franceschi, Frasconi, Salzo et al. 2018](https://doi.org/10.48550/arxiv.1806.04910), *Bilevel Programming for Hyperparameter Optimization and Meta-Learning*; [Grazzi, Franceschi, Pontil & Salzo 2020](https://doi.org/10.48550/arxiv.2006.16218), *On the Iteration Complexity of Hypergradient Computation*


### Smooth Bilevel Hypergradients and Lipschitz Regularity

`PaperLib.Optimization.Bilevel.HypergradientSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/HypergradientSmoothness.lean) · 32 public theorems · 5 definitions · 1,048 lines

Smoothness and Lipschitz stability theory for bilevel hypergradients on real Hilbert spaces `E` and `F` equipped with `WithLp 2 (E × F)` product geometry and `PiLp 2` stacked multi-task geometry.

**Main declarations**

- `Optimization.Bilevel.hypergradAux`, `Optimization.Bilevel.hypergradAuxPoint`, `Optimization.Bilevel.hypergradient`, `Optimization.Bilevel.zStarLipschitzConst`, `Optimization.Bilevel.hypergradientLipschitzConst` (with `_def`, `@[simp]` `_apply`, and nonnegativity lemmas).
- `Optimization.Bilevel.prodL2_norm_eq_sqrt`, `Optimization.Bilevel.norm_fst_le_prodL2`, `Optimization.Bilevel.norm_snd_le_prodL2`, `Optimization.Bilevel.norm_prodL2_pair_sub_le`, `Optimization.Bilevel.lipschitz_comp_pair_of_prodL2`, `Optimization.Bilevel.opNorm_comp_fst_le_of_lipschitz`, `Optimization.Bilevel.opNorm_comp_snd_le_of_lipschitz`, `Optimization.Bilevel.opNorm_fst_snd_le_of_fderiv`, `Optimization.Bilevel.opNorm_fst_le_opNorm_add_comp`, `Optimization.Bilevel.opNorm_snd_le_opNorm_add_comp`, `Optimization.Bilevel.lipschitz_fst_snd_of_jacobian_lipschitz`: `WithLp 2` product norm and partial-derivative operator-norm bridges.
- `Optimization.Bilevel.norm_hypergradAux_le`, `Optimization.Bilevel.lipschitz_yStar_of_strongConvexOn`, `Optimization.Bilevel.lipschitz_hypergradAux`, `Optimization.Bilevel.lipschitz_hypergradAuxPoint`, `Optimization.Bilevel.auxPointLipschitzConst_le_hypergradientLipschitzConst`, `Optimization.Bilevel.lipschitz_hypergradient`, `Optimization.Bilevel.lipschitz_stacked_hypergradAuxPoint`, `Optimization.Bilevel.lipschitz_stacked_hypergradAuxPoint_mul_sqrt_card`, `Optimization.Bilevel.hasLipschitzGrad_hypergradient`: Lipschitz stability and `L`-smoothness of bilevel hypergradients and stacked `PiLp 2` hypergradient estimators.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Ghadimi & Wang 2018](https://doi.org/10.48550/arxiv.1802.02246), *Approximation Methods for Bilevel Programming*; [Ji, Yang & Liang 2020](https://doi.org/10.48550/arxiv.2010.07962), *Bilevel Optimization: Convergence Analysis and Enhanced Design*


### Implicit Hypergradients and Ghadimi–Wang Smoothness for Bilevel Optimization

`PaperLib.Optimization.Bilevel.HypergradientSmoothnessExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/HypergradientSmoothnessExt.lean) · 15 public theorems · 3 definitions · 662 lines

Implicit differentiation and Lipschitz smoothness bounds for reduced unconstrained bilevel objectives `Φ(x) = f(x, y*(x))` over complete real Hilbert spaces `E` and `F` when the lower-level objective `g(x, ·)` is `C²` and `μ_g`-strongly convex (Ghadimi and Wang, *Approximation Methods for Bilevel Programming*, 2018; Dempe, 2002), proved under standard Lean axioms:

1. **Bilevel Lipschitz constants**: `surrogateLipConst`, `argMinLipConst`, and `hypergradLipConst`.
2. **Minimizer stability and implicit hypergradient**: global Lipschitz continuity of `x ↦ y*(x)` (`norm_argMin_sub_le`) and Fréchet differentiability of `x ↦ f(x, y*(x))` with gradient `surrogateHypergrad f g x (yStar x)` (`hasGradientAt_bilevelReduced`, `gradient_bilevelReduced_eq`).
3. **Surrogate and reduced smoothness**: joint Lipschitz continuity of `surrogateHypergrad` (`norm_surrogateHypergrad_sub_le`, `norm_surrogateHypergrad_sub_le_add`), tracking-error bound (`norm_surrogateHypergrad_sub_gradient_le`), reduced-gradient Lipschitzness (`norm_gradient_bilevelReduced_sub_le`, `hasLipschitzGrad_bilevelReduced`), and a concrete quadratic sharpness witness on `ℝ` (`quadratic_bilevelReduced_sharpness_real`).

**Main declarations**

- `Optimization.Bilevel.surrogateLipConst`, `Optimization.Bilevel.argMinLipConst`, `Optimization.Bilevel.hypergradLipConst`.
- `Optimization.Bilevel.norm_argMin_sub_le`, `Optimization.Bilevel.hasGradientAt_bilevelReduced`, `Optimization.Bilevel.gradient_bilevelReduced_eq`.
- `Optimization.Bilevel.norm_surrogateHypergrad_sub_le`, `Optimization.Bilevel.norm_surrogateHypergrad_sub_le_add`, `Optimization.Bilevel.norm_surrogateHypergrad_sub_gradient_le`, `Optimization.Bilevel.norm_gradient_bilevelReduced_sub_le`, `Optimization.Bilevel.hasLipschitzGrad_bilevelReduced`, `Optimization.Bilevel.quadratic_bilevelReduced_sharpness_real`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Ghadimi & Wang 2018](https://doi.org/10.48550/arxiv.1802.02246), *Approximation Methods for Bilevel Programming*; [Hong, Wai, Wang & Yang 2023](https://doi.org/10.1137/20m1387341), *A Two-Timescale Stochastic Algorithm Framework for Bilevel Optimization: Complexity Analysis and Application to Actor-Critic*


### Binary-Domain Hypographs, Convex Hulls, and Valid Cut Inequalities

`PaperLib.Optimization.Bilevel.Hypograph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/Hypograph.lean) · 23 public theorems · 3 definitions · 471 lines

Hypographs, graphs, and valid linear cut inequalities for extended-real-valued functions over binary domains in $\mathbb{R}^\iota$: downward closure, monotonicity under domain and function upper approximations, extreme-face slicing and binary-vector recovery for convex hulls, real-valued graph-to-hypograph representation, linear hypograph cut validity and multiplier nonnegativity, and finite slice attainment.

**Main declarations**

- **Hypograph, graph, and cut predicates**: `Optimization.Bilevel.binaryHypograph`, `Optimization.Bilevel.binaryGraph`, `Optimization.Bilevel.IsHypographCut`, `Optimization.Bilevel.binaryGraph_subset_binaryHypograph`, `Optimization.Bilevel.binaryHypograph_mono`, `Optimization.Bilevel.convexHull_binaryHypograph_mono`, `Optimization.Bilevel.mem_binaryHypograph_of_le`, `Optimization.Bilevel.mem_convexHull_binaryHypograph_of_le`.
- **Extreme-face slicing and binary recovery**: `Optimization.Bilevel.mem_convexHull_binaryHypograph_slice_of_isBinary`, `Optimization.Bilevel.convexHull_binaryHypograph_inter_isBinaryVec`, `Optimization.Bilevel.mem_convexHull_binaryHypograph_of_isBinaryVec_iff`, `Optimization.Bilevel.convexHull_binaryHypograph_eq_graph_sub_nonneg`.
- **Valid hypograph cuts and finite slice attainment**: `Optimization.Bilevel.isHypographCut_convexHull_iff`, `Optimization.Bilevel.isHypographCut_gamma_nonneg`, `Optimization.Bilevel.isHypographCut_binaryHypograph_iff_binaryGraph`, `Optimization.Bilevel.finite_isBinaryVec`, `Optimization.Bilevel.exists_binary_slice_maximizer`.
- **Non-vacuity and sharpness witnesses**: `Optimization.Bilevel.exists_binaryHypograph_ssubset_convexHull_fin2`, `Optimization.Bilevel.exists_isHypographCut_and_not_fin2`, `Optimization.Bilevel.exists_integer_domain_hypograph_counterexample_fin1`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Balas 1998](https://doi.org/10.1016/s0166-218x(98)00136-x), *Disjunctive programming: Properties of the convex hull of feasible points*


### Layered Directed Acyclic Multigraphs, Unit Flows, and Longest-Path Potentials

`PaperLib.Optimization.Bilevel.LayeredDAG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/LayeredDAG.lean) · 52 public theorems · 14 definitions · 664 lines

Definitions and results for layered directed acyclic multigraphs (`LayeredDAG`), unit source-to-sink flows, path convex-combination decompositions via `TauCeti.Combinatorics.Network`, and forward/backward longest-path potentials ($\sigma^\downarrow_u$, $\sigma^\uparrow_u$, $\mu_a$).

**Main declarations**

- `Optimization.Bilevel.Arc`, `Optimization.Bilevel.toAssignment`, `Optimization.Bilevel.ofAssignment`, `Optimization.Bilevel.walkIndicator`, `Optimization.Bilevel.walkLength`, `Optimization.Bilevel.dotProduct_walkIndicator_eq_walkLength`.
- `Optimization.Bilevel.LayeredDAG`, `Optimization.Bilevel.LayeredDAG.IsUnitFlow`, `Optimization.Bilevel.LayeredDAG.exists_convex_decomp_of_isUnitFlow`, `Optimization.Bilevel.LayeredDAG.isUnitFlow_iff_mem_convexHull_walkIndicator`, `Optimization.Bilevel.LayeredDAG.setOf_isUnitFlow_eq_convexHull_walkIndicator`.
- `Optimization.Bilevel.LayeredDAG.downPotential`, `Optimization.Bilevel.LayeredDAG.upPotential`, `Optimization.Bilevel.LayeredDAG.arcMaxPathLength`, `Optimization.Bilevel.LayeredDAG.arcMaxPathLength_eq_downPotential_add_upPotential_add`, `Optimization.Bilevel.LayeredDAG.dotProduct_le_downPotential_sink_of_isUnitFlow`, `Optimization.Bilevel.LayeredDAG.sSup_dotProduct_isUnitFlow_eq_downPotential_sink`, `Optimization.Bilevel.exists_diamond_layeredDAG_witness`.

**Sources**: [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*


### Local Uniform Level-Boundedness on a Subset and Fiber Attainment

`PaperLib.Optimization.Bilevel.LevelBoundedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/LevelBoundedness.lean) · 18 public theorems · 1 definitions · 367 lines

Reusable variational-analysis infrastructure for parametric extended-real functions on real normed spaces:

1. **Subset local uniform level-boundedness (`IsLevelBoundedLocallyUniformlyOn`)**: definitional and norm-radius characterizations, equivalence with `VariationalAnalysis.IsLevelBoundedLocallyUniformly` on `Set.univ`, subset monotonicity, stability under bounded-below and nonnegative perturbations, and the superlevel dual.
2. **Fiber attainment and quadratic Tikhonov regularization**: global minimum attainment under a bounded sublevel set (`exists_isMin_of_bounded_sublevel`), finite-dimensional fiber attainment and finiteness of `⨅ y : F, g (x₀, y)` (`exists_isMin_of_isLevelBoundedLocallyUniformlyOn`), and quadratic Tikhonov regularization (`isLevelBoundedLocallyUniformlyOn_add_quad`).
3. **Concrete witnesses on `ℝ × ℝ`**: bounded-below oscillatory perturbation (`cos (x * y) + (1 / 2) * y ^ 2`), bilinear failure (`x * y`), and the sharp pointwise-coercive non-locally-uniform Rockafellar–Wets example.

**Main declarations**

- `Optimization.Bilevel.IsLevelBoundedLocallyUniformlyOn`, `Optimization.Bilevel.isLevelBoundedLocallyUniformlyOn_def`, `Optimization.Bilevel.isLevelBoundedLocallyUniformlyOn_iff`, `Optimization.Bilevel.isLevelBoundedLocallyUniformlyOn_iff_exists_norm_le`, `Optimization.Bilevel.isLevelBoundedLocallyUniformlyOn_univ_iff`, `Optimization.Bilevel.IsLevelBoundedLocallyUniformlyOn.mono_set`, `Optimization.Bilevel.IsLevelBoundedLocallyUniformlyOn.add_bddBelow`, `Optimization.Bilevel.IsLevelBoundedLocallyUniformlyOn.add_nonneg`, `Optimization.Bilevel.isLevelBoundedLocallyUniformlyOn_neg_iff`.
- `Optimization.Bilevel.exists_isMin_of_bounded_sublevel`, `Optimization.Bilevel.exists_isMin_of_isLevelBoundedLocallyUniformlyOn`, `Optimization.Bilevel.iInf_ne_top_of_isLevelBoundedLocallyUniformlyOn`, `Optimization.Bilevel.iInf_ne_bot_of_isLevelBoundedLocallyUniformlyOn`, `Optimization.Bilevel.isLevelBoundedLocallyUniformlyOn_half_norm_sq`, `Optimization.Bilevel.isLevelBoundedLocallyUniformlyOn_add_quad`, `Optimization.Bilevel.isLevelBoundedLocallyUniformly_add_quad`.
- `Optimization.Bilevel.isLevelBoundedLocallyUniformlyOn_cos_add_quad_witness`, `Optimization.Bilevel.not_isLevelBoundedLocallyUniformlyOn_mul_witness`, `Optimization.Bilevel.not_isLevelBoundedLocallyUniformlyOn_pointwise_coercive_witness`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Parametric Moreau Envelopes, Composite Error Bounds, and Parametric Fenchel Conjugates

`PaperLib.Optimization.Bilevel.MoreauEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/MoreauEnvelope.lean) · 51 public theorems · 5 definitions · 1,464 lines

Flags: 1 formalization caveat

Parametric optimization theory on real inner product and Hilbert spaces `H₁` and `H₂`: parametric Moreau envelopes and proximal solutions (`paramLowerEreal`, `paramMoreauEnv`, `paramProxSol`), strongly convex composite quadratic growth and proximal-gradient residual error bounds, parametric Fenchel conjugates (`paramFenchelConj`, `paramFenchelArgmax`), and a bivariate weak-convexity sharpness example on `ℝ × ℝ`.

**Main declarations**

- **Parametric Moreau envelope**: `paramLowerEreal`, `paramMoreauEnv`, `paramProxSol`, `paramMoreauEnv_eq_eval`, `paramMoreauEnv_add_quad_le`, `paramProxSol_eq_self_iff_isMinOn`, `sub_paramMoreauEnv_eq_zero_iff_isMinOn`, `norm_paramProxSol_sub_le_right`, `norm_paramProxSol_sub_le`, `isWeaklyConvexOn_paramMoreauEnv_left`, `convexOn_paramMoreauEnv_right`, `isBivariateWeaklyConvexOn_paramMoreauEnv`, `hasFDerivWithinAt_paramMoreauEnv`, `hasFDerivWithinAt_paramMoreauEnv_left`, `hasGradientAt_paramMoreauEnv_right`, `continuousOn_paramProxSol`, `continuousOn_paramMoreauEnv_grad`, `neg_paramMoreauEnv_le_left`, `neg_paramMoreauEnv_le_right`.
- **Composite growth & error bound**: `composite_sub_le_div_norm_add_sq`, `norm_sub_isMinOn_le_mul_proxGrad`, `norm_sub_paramProxSol_le_mul_proxGrad`, `norm_sub_paramProxSol_le_mul_proxGrad_global`.
- **Parametric Fenchel conjugate**: `paramFenchelConj`, `paramFenchelArgmax`, `existsUnique_isMaxOn_paramFenchel`, `paramFenchelConj_eq_eval`, `sub_le_paramFenchelConj`, `paramFenchelArgmax_eq_of_hasFDerivWithinAt`, `norm_paramFenchelArgmax_sub_le`, `hasFDerivAt_paramFenchelConj`, `continuous_paramFenchelConj_grad`.
- **Sharpness**: `exists_bivariateWeaklyConvex_and_not`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*


### Truncated Neumann Stochastic Hypergradient Estimator and Exponential Bias Decay

`PaperLib.Optimization.Bilevel.NeumannEstimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/NeumannEstimator.lean) · 13 public theorems · 5 definitions · 714 lines

Measure-theoretic construction, Bochner integrability, closed-form expectation, and exponential bias bound for the `K`-truncated Neumann inverse-Hessian stochastic hypergradient estimator in smooth strongly-convex bilevel optimization (Ghadimi and Wang, 2018; Hong, Wai, Wang, and Yang, 2023; Khanduri, Zeng, Hong, Wai, Wang, and Yang, NeurIPS 2021), proved under standard Lean axioms:

1. **Sample space and product probability law**: `NeumannSample`, `uniformFinMeasure`, `neumannSampleMeasure`, `neumannProdCLM`, and `neumannHypergradEst`.
2. **Expectation and exponential bias decay**: Bochner integrability `integrable_neumannHypergradEst`, closed-form expectation `integral_neumannHypergradEst`, and exponential bias bound `norm_surrogateHypergrad_sub_integral_neumannHypergradEst_le`.
3. **Exact quadratic sharpness witness**: `quadratic_neumann_bias_exact_real` on `ℝ` with non-constant Rademacher stochastic perturbations achieving exact bias equality `c * (1 - 1 / L_g) ^ K`.

**Main declarations**

- `Optimization.Bilevel.NeumannSample`, `Optimization.Bilevel.uniformFinMeasure`, `Optimization.Bilevel.instIsProbabilityMeasureUniformFinMeasure`, `Optimization.Bilevel.isProbabilityMeasure_uniformFinMeasure`, `Optimization.Bilevel.integral_uniformFinMeasure`, `Optimization.Bilevel.neumannSampleMeasure`, `Optimization.Bilevel.instIsProbabilityMeasureNeumannSampleMeasure`, `Optimization.Bilevel.isProbabilityMeasure_neumannSampleMeasure`.
- `Optimization.Bilevel.neumannProdCLM`, `Optimization.Bilevel.neumannHypergradEst`.
- `Optimization.Bilevel.integrable_neumannHypergradEst`, `Optimization.Bilevel.integral_neumannHypergradEst`, `Optimization.Bilevel.norm_surrogateHypergrad_sub_integral_neumannHypergradEst_le`, `Optimization.Bilevel.quadratic_neumann_bias_exact_real`.

**Sources**: [Colson, Marcotte & Savard 2007](https://doi.org/10.1007/s10479-007-0176-2), *An overview of bilevel optimization*; [Sinha, Malo & Deb 2017](https://doi.org/10.1109/tevc.2017.2712906), *A Review on Bilevel Optimization: From Classical to Evolutionary Approaches and Applications*; [Ghadimi & Wang 2018](https://doi.org/10.48550/arxiv.1802.02246), *Approximation Methods for Bilevel Programming*; [Hong, Wai, Wang & Yang 2023](https://doi.org/10.1137/20m1387341), *A Two-Timescale Stochastic Algorithm Framework for Bilevel Optimization: Complexity Analysis and Application to Actor-Critic*


### Mean-Square and Expected-Norm Smoothness of Truncated Neumann Hypergradient Estimators

`PaperLib.Optimization.Bilevel.NeumannSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/NeumannSmoothness.lean) · 7 public theorems · 1 definitions · 832 lines

Mean-square (`L²`) and expected-norm (`L¹`) smoothness bounds for the `K`-truncated Neumann inverse-Hessian stochastic hypergradient estimator in smooth strongly-convex bilevel optimization (Khanduri, Zeng, Hong, Wai, Wang, and Yang, NeurIPS 2021, Lemma 3.2), proved under standard Lean axioms:

1. **Squared smoothness constant**: `neumannLipSqConst` and nonnegativity `neumannLipSqConst_nonneg`.
2. **Mean-square and `L¹` smoothness**: Bochner integrability of the squared estimator difference `integrable_norm_neumannHypergradEst_sub_sq`, mean-square smoothness bound `integral_norm_neumannHypergradEst_sub_sq_le`, and expected-norm bound `integral_norm_neumannHypergradEst_sub_le`.
3. **Random-Hessian joint witness**: `exists_stochastic_bilevel_neumann_witness` on `ℝ` with distinct strongly convex sample Hessians `3 / 2` and `1 / 2` jointly satisfying both the exponential bias bound and the mean-square smoothness bound.

**Main declarations**

- `Optimization.Bilevel.neumannLipSqConst`, `Optimization.Bilevel.neumannLipSqConst_def`, `Optimization.Bilevel.neumannLipSqConst_apply`, `Optimization.Bilevel.neumannLipSqConst_nonneg`.
- `Optimization.Bilevel.integrable_norm_neumannHypergradEst_sub_sq`, `Optimization.Bilevel.integral_norm_neumannHypergradEst_sub_sq_le`, `Optimization.Bilevel.integral_norm_neumannHypergradEst_sub_le`.
- `Optimization.Bilevel.exists_stochastic_bilevel_neumann_witness`.

**Sources**: [Ghadimi & Wang 2018](https://doi.org/10.48550/arxiv.1802.02246), *Approximation Methods for Bilevel Programming*; [Hong, Wai, Wang & Yang 2023](https://doi.org/10.1137/20m1387341), *A Two-Timescale Stochastic Algorithm Framework for Bilevel Optimization: Complexity Analysis and Application to Actor-Critic*; [Ji, Yang & Liang 2020](https://doi.org/10.48550/arxiv.2010.07962), *Bilevel Optimization: Convergence Analysis and Enhanced Design*


### Optimistic Bilevel Reduction, Mixed-LP KKT Conditions, and Column-and-Constraint Generation

`PaperLib.Optimization.Bilevel.OptimisticCcg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/OptimisticCcg.lean) · 107 public theorems · 21 definitions · 1,437 lines

Reusable optimization infrastructure for scenario-indexed sequential two-subproblem optimistic bilevel programs, single-parameter evaluation (`SP1` + `SP2`), mixed equality-inequality linear program Karush–Kuhn–Tucker (KKT) characterizations, Big-$M$ complementarity linearizations, high-point master relaxations for column-and-constraint generation (C&CG), and $\varepsilon$-optimality termination certificates:

1. **Sequential two-subproblem optimistic bilevel reduction**: equivalence between two-level optimistic bilevel optimality (where the lower-level second stage minimizes `f₂ s`) and the reduced single-level-second-stage problem (under `[Nonempty S]` and second-stage attainment), together with an explicit bridge predicate.
2. **Optimistic single-parameter evaluation (`SP1` + `SP2`)**: exact equivalence between `SP2` optimality under the `f₁ v ≤ c₁` cut (where `c₁` is the `SP1` minimum) and both reduced and two-level single-scenario optimistic bilevel evaluation.
3. **Mixed equality-inequality LP KKT & Big-$M$ complementarity**: `IsMixedLPFeasible`, `IsMixedLPOpt`, `IsMixedLPKKT`, and exact KKT necessity/sufficiency via stacked inequality reduction to `Optimization.isQPPrimalOpt_iff_exists_isQPKKT` with zero Hessian, plus exact Big-$M$ complementarity equivalence `IsComplementarityBigM`.
4. **High-point master problem & C&CG bounding**: `IsCcgMasterFeasible`, `ccgMasterObj`, `IsCcgMasterOpt`, valid lower-bound extension `ccgMaster_valid_lowerBound_of_enumerated_feasible`, lower-bound inequalities, complete-enumeration exactness, and `ccg_eps_optimal_of_gap_le` via `PaperLib.Optimization.eps_optimal_of_relativeOptimalityGap_le`.
5. **Witnesses & sharpness counterexamples**: nontrivial `Fin 2` positive witness and three sharpness counterexamples (negative second-stage upper-level weight, insufficient Big-$M$, and continuous-infeasible enumerated binary decision).

**Main declarations**

- `Optimization.Bilevel.twoLevelBilevelObj`, `Optimization.Bilevel.IsTwoLevelBilevelFeasible`, `Optimization.Bilevel.IsReducedBilevelFeasible`, `Optimization.Bilevel.IsBridgeBilevelFeasible`, `Optimization.Bilevel.IsTwoLevelBilevelOpt`, `Optimization.Bilevel.IsReducedBilevelOpt`, `Optimization.Bilevel.IsBridgeBilevelOpt`, `Optimization.Bilevel.isBridgeBilevelFeasible_iff_isTwoLevelBilevelFeasible`, `Optimization.Bilevel.isBridgeBilevelOpt_iff_isTwoLevelBilevelOpt`, `Optimization.Bilevel.isMinOn_secondStage_of_isReducedBilevelOpt`, `Optimization.Bilevel.IsReducedBilevelOpt.isTwoLevelBilevelOpt`, `Optimization.Bilevel.isTwoLevelBilevelOpt_iff_isReducedBilevelOpt`.
- `Optimization.Bilevel.IsSP1Opt`, `Optimization.Bilevel.IsSP2Feasible`, `Optimization.Bilevel.IsSP2Opt`, `Optimization.Bilevel.isSP2Feasible_iff_isMinOn_first`, `Optimization.Bilevel.isSP2Opt_iff_optimistic_eval`, `Optimization.Bilevel.isSP2Opt_iff_twoLevel_eval`, `Optimization.Bilevel.isSP2Opt_iff_isTwoLevelBilevelOpt_unit`.
- `Optimization.Bilevel.IsMixedLPFeasible`, `Optimization.Bilevel.IsMixedLPOpt`, `Optimization.Bilevel.IsMixedLPKKT`, `Optimization.Bilevel.isMixedLPOpt_iff_exists_isMixedLPKKT`, `Optimization.Bilevel.IsComplementarityBigM`, `Optimization.Bilevel.IsComplementarityBigM.mul_eq_zero`, `Optimization.Bilevel.exists_isComplementarityBigM_iff`.
- `Optimization.Bilevel.IsCcgMasterFeasible`, `Optimization.Bilevel.ccgMasterObj`, `Optimization.Bilevel.IsCcgMasterOpt`, `Optimization.Bilevel.ccgMaster_valid_lowerBound_of_enumerated_feasible`, `Optimization.Bilevel.IsCcgMasterOpt.le_of_isReducedBilevelFeasible`, `Optimization.Bilevel.IsCcgMasterOpt.le_of_isTwoLevelBilevelFeasible`, `Optimization.Bilevel.isReducedBilevelFeasible_of_isCcgMasterFeasible_complete`, `Optimization.Bilevel.ccg_eps_optimal_of_gap_le`.
- `Optimization.Bilevel.exists_optimisticCcg_positive_witness_fin2`, `Optimization.Bilevel.exists_neg_secondStage_counterexample_fin2`, `Optimization.Bilevel.exists_insufficient_bigM_counterexample`, `Optimization.Bilevel.exists_infeasible_enum_ccgMaster_counterexample`.

**Sources**: [Kleinert, Labbé, Ljubić & Schmidt 2021](https://doi.org/10.1016/j.ejco.2021.100007), *A Survey on Mixed-Integer Programming Techniques in Bilevel Optimization*; [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Zeng & Zhao 2013](https://doi.org/10.1016/j.orl.2013.05.003), *Solving two-stage robust optimization problems using a column-and-constraint generation method*; [Yue, Gao, Zeng & You 2018](https://doi.org/10.1007/s10898-018-0679-1), *A projection-based reformulation and decomposition algorithm for global optimization of a class of mixed integer bilevel linear programs*


### Partial Calmness, Exact Penalization, and Bilevel KKT Conditions

`PaperLib.Optimization.Bilevel.PartialCalmness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/PartialCalmness.lean) · 59 public theorems · 13 definitions · 1,465 lines

Reusable theory for optimistic bilevel optimization programs $\min_{x, y} \{ F(x, y) \mid G(x, y) \le 0,\ g(x, y) \le 0,\ y \in S(x) \}$ via the lower-level value function (LLVF) reformulation and Ye–Zhu partial calmness:

1. **Optimistic bilevel programs and LLVF**: `OptimisticProgram`, `lowerFeasibleSet`, `lowerOptSet`, `lowerValueFn`, `jointFeasibleSet`, `bilevelFeasibleSet`, `llvfFeasibleSet`.
2. **Partial calmness and Ye–Zhu exact penalization**: `IsPartiallyCalmAt`, `partialPenaltyObj`, and `isPartiallyCalmAt_iff_exists_threshold_isLocalMinOn`.
3. **Bilevel KKT necessity**: `IsFullyConvex`, `HasLowerMFCQ`, `HasUpperMFCQ`, `IsBilevelKKT`, and `exists_bilevelKKT_of_isPartiallyCalmAt`.
4. **Uniform Hoffman bound and MMZ20 theorem**: `exists_uniform_hoffman_bound`, `isPartiallyCalmAt_of_linear_lowerLevel`, and `exists_bilevelKKT_of_isLocalMinOn_linear_lowerLevel`.
5. **Concrete witnesses on `ℝ`**: positive linear lower-level KKT witness and Ye–Zhu non-calmness witness at `(0, 1)`.

**Main declarations**

- `Optimization.Bilevel.OptimisticProgram`, `lowerFeasibleSet`, `lowerOptSet`, `lowerValueFn`, `jointFeasibleSet`, `bilevelFeasibleSet`, `llvfFeasibleSet`, `bilevelFeasibleSet_eq_llvfFeasibleSet_of_bddBelow`
- `IsPartiallyCalmAt`, `partialPenaltyObj`, `isPartiallyCalmAt_of_isLocalMinOn_partialPenaltyObj`, `exists_threshold_isLocalMinOn_of_isPartiallyCalmAt`, `isPartiallyCalmAt_iff_exists_threshold_isLocalMinOn`
- `IsFullyConvex`, `HasLowerMFCQ`, `HasUpperMFCQ`, `IsBilevelKKT`, `exists_bilevelKKT_of_isLocalMinOn_partialPenaltyObj`, `exists_bilevelKKT_of_isPartiallyCalmAt`
- `Optimization.Bilevel.exists_uniform_hoffman_bound`, `isPartiallyCalmAt_of_linear_lowerLevel_of_lipschitz`, `isPartiallyCalmAt_of_linear_lowerLevel`, `exists_bilevelKKT_of_isLocalMinOn_linear_lowerLevel`
- `Optimization.Bilevel.exists_linear_lowerLevel_bilevelKKT_witness`, `Optimization.Bilevel.exists_not_isPartiallyCalmAt_localMin_witness`

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Ye & Zhu 1995](https://doi.org/10.1080/02331939508844060), *Optimality conditions for bilevel programming problems*; [Ye, Zhu & Zhu 1997](https://doi.org/10.1137/s1052623493257344), *Exact Penalization and Necessary Optimality Conditions for Generalized Bilevel Programming Problems*; [Burke 1991](https://doi.org/10.1137/0329054), *An Exact Penalization Viewpoint of Constrained Optimization*


### Partial Gradients, Partial Hessians, and Surrogate Bilevel Hypergradients

`PaperLib.Optimization.Bilevel.PartialHessian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/PartialHessian.lean) · 17 public theorems · 5 definitions · 449 lines

Hilbert-space partial gradient and partial Hessian operators for unconstrained smooth bilevel optimization problems with strongly convex lower-level objectives (Dempe, *Foundations of Bilevel Programming*, 2002; Ghadimi and Wang, 2018), proved under standard Lean axioms:

1. **Partial gradients, partial Hessians, and surrogate hypergradient**: `partialGradX`, `partialGradY`, `partialHessYY`, `partialHessXY`, and `surrogateHypergrad`.
2. **Lower-level Hessian spectrum and contraction**: self-adjointness `adjoint_partialHessYY`, quadratic coercivity `mul_norm_sq_le_inner_partialHessYY`, operator invertibility `isUnit_partialHessYY`, inverse operator-norm bound `norm_ringInverse_partialHessYY_le`, and Richardson step contraction `norm_id_sub_inv_smul_partialHessYY_le`.
3. **Lower-level minimizer existence and uniqueness**: Hilbert-space global minimizer existence and uniqueness `existsUnique_argMin_of_strongConvexOn`, together with an exact quadratic sharpness witness on `ℝ` (`quadratic_partialHessYY_sharpness_real`).

**Main declarations**

- `Optimization.Bilevel.partialGradX`, `Optimization.Bilevel.partialGradY`, `Optimization.Bilevel.partialHessYY`, `Optimization.Bilevel.partialHessXY`, `Optimization.Bilevel.surrogateHypergrad`.
- `Optimization.Bilevel.adjoint_partialHessYY`, `Optimization.Bilevel.mul_norm_sq_le_inner_partialHessYY`, `Optimization.Bilevel.isUnit_partialHessYY`, `Optimization.Bilevel.norm_ringInverse_partialHessYY_le`, `Optimization.Bilevel.norm_id_sub_inv_smul_partialHessYY_le`.
- `Optimization.Bilevel.existsUnique_argMin_of_strongConvexOn`, `Optimization.Bilevel.quadratic_partialHessYY_sharpness_real`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Ghadimi & Wang 2018](https://doi.org/10.48550/arxiv.1802.02246), *Approximation Methods for Bilevel Programming*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*


### Finite Bilevel Min-Max Network Interdiction and Partial-Information C&CG

`PaperLib.Optimization.Bilevel.PartialInformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/PartialInformation.lean) · 60 public theorems · 10 definitions · 961 lines

Reusable optimization infrastructure over `ℝ` for finite bilevel min-max problems (such as network interdiction and defender-recourse models) solved by partial-information column-and- constraint generation (C&CG):

1. **Finite bilevel min-max formulation**: for a finite upper-level decision space `Y`, finite response universe `R`, feasible response family `Z : Y → Set R`, and objective evaluation `val : Y → R → ℝ`, defines the lower-level optimal response value `defenderValue val Z y = sSup ((fun z ↦ val y z) '' Z y)` and the upper-level optimal value `bilevelOptValue val Z = sInf (Set.range (defenderValue val Z))`, together with finite-set attainment theorems (`exists_mem_defenderValue_eq`, `exists_isMaxOn_defenderValue`, `exists_isMinOn_bilevelOptValue`).
2. **Partial-information cut families, lower bounds, and split feasibility**: given an admissible activated sub-plan relation `Allows : Y → R → R → Prop`, defines validity (`IsPartialInfoValid`), self-tightness (`IsPartialInfoTight`), the projected optimality cut `partialInfoCut val Allows y k`, the master recourse envelope `masterVal val Allows K hK y = K.sup' hK (partialInfoCut val Allows y)`, and the master lower bound `partialInfoMasterBound val Allows K hK`, proving lower-bounding of `defenderValue` and `bilevelOptValue`, monotonicity under cut-pool enlargement (`K₁ ⊆ K₂`), and split `y`-independent / `y`-forcing feasibility and monotone sub-plan (`w ≤ z_k`) criteria (`splitFeasible`, `mem_split_of_mem_indep_of_forcing`, `mem_split_of_le_of_forcing`, `isPartialInfoValid_of_split_subplan`, `isPartialInfoTight_of_monotone_subplan`, `isPartialInfoValid_and_tight_of_projection`).
3. **Partial-information C&CG convergence and finite termination**: defines `IsCCGStep` and `IsCCGIteration` using `PaperLib.Optimization.bendersUpperBoundUpdate` from `PaperLib.Optimization.Benders.Basic`, proving lower-bound monotonicity, upper-bound antitonicity, the bound sandwich `L n ≤ bilevelOptValue val Z ≤ U n` (`ccg_bounds_sandwich`), absolute and relative $\varepsilon$-optimality guarantees (`partialInfo_ccg_eps_optimal_of_gap_le`, `ccg_eps_optimal_of_relativeOptimalityGap_le` via `Optimization.relativeOptimalityGap`), non-repetition of suboptimal defender responses termination within `Fintype.card R + 1` iterations (`ccg_exact_termination`, `ccg_finite_termination`), and universal trajectory existence (`exists_isCCGIteration`).
4. **Non-vacuity and sharpness witnesses**: a concrete `Bool × Bool` interdiction instance with strictly positive initial gap `L 0 < bilevelOptValue < U 0` that converges to exact optimality `L 1 = U 1 = bilevelOptValue` in one step (`exists_bool_ccg_one_step_exact`), and a sharpness counterexample showing that dropping `IsPartialInfoValid` breaks `partialInfoMasterBound ≤ bilevelOptValue` even under nonemptiness and `IsPartialInfoTight` (`exists_bool_invalid_partialInfo_bound_fails`).

**Main declarations**

- **Bilevel min-max values & attainment**: `defenderValue`, `defenderValue_def`, `defenderValue_apply`, `le_defenderValue`, `defenderValue_le`, `exists_mem_defenderValue_eq`, `exists_isMaxOn_defenderValue`, `bilevelOptValue`, `bilevelOptValue_def`, `bilevelOptValue_apply`, `bilevelOptValue_le`, `le_bilevelOptValue`, `exists_isMinOn_bilevelOptValue`.
- **Partial-information cuts & split feasibility**: `IsPartialInfoValid`, `isPartialInfoValid_def`, `isPartialInfoValid_iff`, `IsPartialInfoTight`, `isPartialInfoTight_def`, `isPartialInfoTight_iff`, `partialInfoCut`, `partialInfoCut_def`, `partialInfoCut_apply`, `partialInfoCut_le_of_allows`, `le_partialInfoCut_of_mem`, `partialInfoCut_le_defenderValue`, `partialInfoCut_eq_defenderValue_of_isMax`, `masterVal`, `masterVal_def`, `masterVal_apply`, `le_masterVal`, `masterVal_le_iff`, `masterVal_le_defenderValue`, `masterVal_mono`, `partialInfoMasterBound`, `partialInfoMasterBound_def`, `partialInfoMasterBound_apply`, `partialInfoMasterBound_le`, `le_partialInfoMasterBound`, `exists_isMinOn_partialInfoMasterBound`, `partialInfoMasterBound_le_bilevelOptValue`, `partialInfoMasterBound_mono`, `splitFeasible`, `splitFeasible_def`, `mem_splitFeasible_iff`, `mem_split_of_mem_indep_of_forcing`, `mem_split_of_le_of_forcing`, `isPartialInfoValid_of_split_subplan`, `isPartialInfoTight_of_monotone_subplan`, `isPartialInfoValid_and_tight_of_projection`.
- **C&CG algorithm & finite termination**: `IsCCGStep`, `isCCGStep_def`, `isCCGStep_iff`, `IsCCGIteration`, `isCCGIteration_def`, `isCCGIteration_iff`, `IsCCGIteration.nonempty`, `IsCCGIteration.subset_succ`, `ccg_lowerBound_mono`, `ccg_upperBound_anti`, `ccg_bounds_sandwich`, `partialInfo_ccg_eps_optimal_of_gap_le`, `ccg_eps_optimal_of_subproblem_gap_le`, `ccg_eps_optimal_of_relativeOptimalityGap_le`, `ccg_relativeOptimalityGap_antitone`, `ccg_new_plan_not_mem`, `ccg_exact_termination`, `ccg_finite_termination`, `exists_isCCGIteration`.
- **Non-vacuity & sharpness witnesses**: `exists_bool_ccg_one_step_exact`, `exists_bool_invalid_partialInfo_bound_fails`.

**Sources**: [Kleinert, Labbé, Ljubić & Schmidt 2021](https://doi.org/10.1016/j.ejco.2021.100007), *A Survey on Mixed-Integer Programming Techniques in Bilevel Optimization*; [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Wood 1993](https://doi.org/10.1016/0895-7177(93)90236-r), *Deterministic network interdiction*; [Zeng & Zhao 2013](https://doi.org/10.1016/j.orl.2013.05.003), *Solving two-stage robust optimization problems using a column-and-constraint generation method*; [Yue, Gao, Zeng & You 2018](https://doi.org/10.1007/s10898-018-0679-1), *A projection-based reformulation and decomposition algorithm for global optimization of a class of mixed integer bilevel linear programs*


### Pessimistic and Optimistic Bilevel Hyperobjectives

`PaperLib.Optimization.Bilevel.PessimisticHyperobjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/PessimisticHyperobjective.lean) · 30 public theorems · 3 definitions · 487 lines

This module develops the foundational theory of the lower-level minimizer correspondence and the associated pessimistic and optimistic hyperobjectives for parametric bilevel optimization problems of the form \[ \varphi_{\mathrm{pess}}(\theta) = \sup_{x \in S(\theta)} f(\theta, x), \qquad \varphi_{\mathrm{opt}}(\theta) = \inf_{x \in S(\theta)} f(\theta, x), \] where $S(\theta) = \arg\min_{x \in X} g(\theta, x)$ is the set of global minimizers of a lower-level objective $g(\theta, \cdot) : X \to \mathbb{R}$.

**Main definitions**

- `Optimization.Bilevel.lowerMinimizerSet`: the lower-level global minimizer set $S(\theta)$.
- `Optimization.Bilevel.pessimisticHyperObj`: the pessimistic hyperobjective $\sup_{x \in S(\theta)} f(\theta, x)$.
- `Optimization.Bilevel.optimisticHyperObj`: the optimistic hyperobjective $\inf_{x \in S(\theta)} f(\theta, x)$.

**Main results**

- `Optimization.Bilevel.isClosed_lowerMinimizerSet`: continuity of $g(\theta, \cdot)$ implies closedness of $S(\theta)$.
- `Optimization.Bilevel.exists_mem_lowerMinimizerSet_eq_pessimisticHyperObj` and `Optimization.Bilevel.exists_mem_lowerMinimizerSet_eq_optimisticHyperObj`: Weierstrass attainment of the pessimistic and optimistic hyperobjectives over compact nonempty $S(\theta)$.
- `Optimization.Bilevel.abs_pessimisticHyperObj_sub_le_of_hausdorffDist` and `Optimization.Bilevel.abs_optimisticHyperObj_sub_le_of_hausdorffDist`: quantitative Lipschitz stability with respect to parameter perturbations and the Hausdorff distance between lower-level solution sets.
- `Optimization.Bilevel.exists_nonSingleton_pessimisticHyperObj_strict_lt`: non-degenerate witness with a multi-valued lower-level minimizer set exhibiting a strict gap between the optimistic and pessimistic hyperobjectives.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Loridan & Morgan 1996](https://doi.org/10.1007/bf00121269), *Weak via strong Stackelberg problem: New results*; [Wiesemann, Tsoukalas, Kleniati & Rustem 2013](https://doi.org/10.1137/120864015), *Pessimistic Bilevel Optimization*


### Pessimistic Bilevel Value Functions, Weak Sharp Minima, and First-Order Optimality

`PaperLib.Optimization.Bilevel.PessimisticValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/PessimisticValue.lean) · 54 public theorems · 15 definitions · 1,497 lines

Reusable optimization infrastructure for constrained and unconstrained pessimistic (strong/two-level) bilevel programs $$\min_{w \in E_1} \varphi_{p,C}(w), \quad \varphi_{p,C}(w) := \sup_{\theta \in S_C(w)} F(w, \theta), \quad S_C(w) := \arg\min_{\theta' \in C(w)} f(w, \theta'),$$ proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Constrained and unconstrained solution maps, value functions, and saddle points**: `lowerSolutionMapOn`, `lowerSolutionMap`, `lowerValueFnOn`, `lowerValueFn`, `pessimisticSolutionMapOn`, `pessimisticSolutionMap`, `twoLevelValueFnOn`, `twoLevelValueFn`, `IsPessimisticSaddlePointOn`, and `IsPessimisticSaddlePoint`, together with sublevel reformulations and minimax saddle-value equivalences.
2. **Topological inner semicontinuity and lower-level error bounds**: neighborhood-based `IsInnerSemicontinuousAt` on general topological spaces (with monotonicity, graph-closure membership, metric, and first-countable sequential characterizations), together with `HasWeakSharpMinOnAt`, `HasUniformWeakSharpMinOnAt`, `HasUniformWeakSharpMinAt`, and `HasUniformQuadraticGrowthOnAt`.
3. **Stability, exact penalization, and first-order optimality**: lower semicontinuity of `twoLevelValueFnOn` (`lowerSemicontinuousAt_twoLevelValueFnOn`), exact penalization of the inner pessimistic problem under weak sharp minima (`isLocalMaxOn_sub_mul_of_hasWeakSharpMinOn`), non-degenerate constrained smooth KKT and unconstrained nonsmooth subdifferential stationarity (`frechetNormalCone_sub_smul_of_mem_pessimisticSolutionMapOn`, `exists_pos_mem_frechetSubdiff_of_mem_pessimisticSolutionMap`), coderivative and KKT necessary optimality (`coderivative_necessary_optimality_pessimisticOn`, `necessary_optimality_pessimisticOn`, `necessary_optimality_pessimistic_nonsmooth`, `gradient_necessary_optimality_pessimisticOn`), and envelope Fréchet differentiability under locally stable lower-level solution sets (`hasFDerivAt_twoLevelValueFnOn_of_locallyConstant`).

**Main definitions**

- `PaperLib.Optimization.Bilevel.lowerSolutionMapOn`, `PaperLib.Optimization.Bilevel.lowerSolutionMap`, `PaperLib.Optimization.Bilevel.lowerValueFnOn`, `PaperLib.Optimization.Bilevel.lowerValueFn`, `PaperLib.Optimization.Bilevel.pessimisticSolutionMapOn`, `PaperLib.Optimization.Bilevel.pessimisticSolutionMap`, `PaperLib.Optimization.Bilevel.twoLevelValueFnOn`, `PaperLib.Optimization.Bilevel.twoLevelValueFn`, `PaperLib.Optimization.Bilevel.IsPessimisticSaddlePointOn`, `PaperLib.Optimization.Bilevel.IsPessimisticSaddlePoint`.
- `PaperLib.Optimization.Bilevel.IsInnerSemicontinuousAt`, `PaperLib.Optimization.Bilevel.HasWeakSharpMinOnAt`, `PaperLib.Optimization.Bilevel.HasUniformWeakSharpMinOnAt`, `PaperLib.Optimization.Bilevel.HasUniformWeakSharpMinAt`, `PaperLib.Optimization.Bilevel.HasUniformQuadraticGrowthOnAt`.

**Main results**

- `PaperLib.Optimization.Bilevel.lowerSolutionMapOn_eq_sublevel`, `PaperLib.Optimization.Bilevel.isPessimisticSaddlePointOn_iff_min_max_eq`, `PaperLib.Optimization.Bilevel.isInnerSemicontinuousAt_iff_seq`, `PaperLib.Optimization.Bilevel.lowerSemicontinuousAt_twoLevelValueFnOn`, `PaperLib.Optimization.Bilevel.isLocalMaxOn_sub_mul_of_hasWeakSharpMinOn`, `PaperLib.Optimization.Bilevel.frechetNormalCone_sub_smul_of_mem_pessimisticSolutionMapOn`, `PaperLib.Optimization.Bilevel.exists_pos_mem_frechetSubdiff_of_mem_pessimisticSolutionMap`, `PaperLib.Optimization.Bilevel.coderivative_necessary_optimality_pessimisticOn`, `PaperLib.Optimization.Bilevel.necessary_optimality_pessimisticOn`, `PaperLib.Optimization.Bilevel.necessary_optimality_pessimistic_nonsmooth`, `PaperLib.Optimization.Bilevel.gradient_necessary_optimality_pessimisticOn`, `PaperLib.Optimization.Bilevel.hasFDerivAt_twoLevelValueFnOn_of_locallyConstant`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Wiesemann, Tsoukalas, Kleniati & Rustem 2013](https://doi.org/10.1137/120864015), *Pessimistic Bilevel Optimization*; [Burke & Ferris 1993](https://doi.org/10.1137/0331063), *Weak Sharp Minima in Mathematical Programming*; [Loridan & Morgan 1996](https://doi.org/10.1007/bf00121269), *Weak via strong Stackelberg problem: New results*


### Constrained Epiconvergence, Hypoconvergence, and Sequential Minimax Stability

`PaperLib.Optimization.Bilevel.SequentialConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/SequentialConvergence.lean) · 27 public theorems · 2 definitions · 760 lines

This module develops constrained sequential variational convergence for extended-real functionals restricted to subsets `X : Set E` of a topological space `E`, bridging restricted epiconvergence and hypoconvergence to `TauCeti.TendstoGamma` via the extended-real indicator extension `Optimization.Bilevel.indicatorExtend`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Optimization.Bilevel.indicatorExtend`: extended-real indicator extension of `φ : E → EReal` to `X : Set E`, equal to `φ x` on `X` and `⊤` outside `X`.
- `Optimization.Bilevel.TendstoHypoOn`: restricted sequential hypoconvergence on `X`, defined as `TauCeti.TendstoGamma` of the negated indicator extensions.

**Main results**

- **Indicator extension API**: `Optimization.Bilevel.iInf_indicatorExtend_eq`, `Optimization.Bilevel.indicatorExtend_le_indicatorExtend`, `Optimization.Bilevel.isMinOn_indicatorExtend_univ_iff`.
- **Constrained epiconvergence bridge**: `Optimization.Bilevel.tendstoGamma_indicatorExtend_of_on_set`, `Optimization.Bilevel.tendstoGamma_indicatorExtend_of_pointwise_limsup`, `Optimization.Bilevel.tendstoGamma_indicatorExtend_iff`, `Optimization.Bilevel.limsup_iInf_le_of_tendstoGamma_indicatorExtend`, `Optimization.Bilevel.isMinOn_of_subseq_tendsto_of_tendstoGamma_indicatorExtend`, `Optimization.Bilevel.tendsto_iInf_of_subseq_tendsto_of_tendstoGamma_indicatorExtend`, `Optimization.Bilevel.exists_subseq_tendsto_isMinOn_of_isCompact_of_tendstoGamma_indicatorExtend`.
- **Restricted hypoconvergence and minimax convergence**: `Optimization.Bilevel.tendstoHypoOn_iff_on_set`, `Optimization.Bilevel.tendstoHypoOn_of_on_set`, `Optimization.Bilevel.TendstoHypoOn.comp`, `Optimization.Bilevel.TendstoHypoOn.limsup_apply_le`, `Optimization.Bilevel.limsup_iInf_le_of_tendstoHypoOn`, `Optimization.Bilevel.isMinOn_of_subseq_tendsto_of_tendstoHypoOn`, `Optimization.Bilevel.tendsto_iInf_of_subseq_tendsto_of_tendstoHypoOn`, `Optimization.Bilevel.isMinOn_of_subseq_tendsto_of_tendstoHypoOn_of_lsc`, `Optimization.Bilevel.tendsto_iInf_of_subseq_tendsto_of_tendstoHypoOn_of_lsc`.
- **Concrete witnesses on `ℝ`**: `Optimization.Bilevel.exists_tendstoGamma_indicatorExtend_Icc_real_witness`, `Optimization.Bilevel.exists_tendstoHypoOn_not_isMinOn_real_witness`, `Optimization.Bilevel.exists_tendstoHypoOn_reciprocal_minimizer_real_witness`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*


### Simple Bilevel Programming and Sublevel Approximation

`PaperLib.Optimization.Bilevel.SimpleBilevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/SimpleBilevel.lean) · 25 public theorems · 5 definitions · 476 lines

Reusable optimization infrastructure for simple bilevel programs (SBPs), in which an upper-level objective `f : X → ℝ` is minimized over the optimal solution set of a lower-level objective `g : X → ℝ` constrained to a feasible set `C : Set X`.

**Main declarations**

- **Lower-level optimal solution set**: `Optimization.lowerLevelArgminSet`, `Optimization.lowerLevelArgminSet_def`, `Optimization.mem_lowerLevelArgminSet_iff`, `Optimization.lowerLevelArgminSet_subset`, `Optimization.lowerLevelArgminSet_eq_sublevel_of_mem`, `Optimization.isClosed_lowerLevelArgminSet`, `Optimization.convex_lowerLevelArgminSet`, `Optimization.nonempty_lowerLevelArgminSet_of_isCompact`.
- **Simple bilevel solution sets**: `Optimization.simpleBilevelSolSet`, `Optimization.simpleBilevelSolSet_def`, `Optimization.mem_simpleBilevelSolSet_iff`, `Optimization.simpleBilevelSolSet_subset_lowerLevelArgminSet`, `Optimization.nonempty_simpleBilevelSolSet_of_isCompact`, `Optimization.subsingleton_simpleBilevelSolSet_of_strictConvexOn`, `Optimization.simpleBilevelEpsSolSet`, `Optimization.simpleBilevelEpsSolSet_def`, `Optimization.mem_simpleBilevelEpsSolSet_iff`, `Optimization.simpleBilevelSolSet_subset_simpleBilevelEpsSolSet`, `Optimization.simpleBilevelSolSet_eq_simpleBilevelEpsSolSet_zero`.
- **Sublevel approximation and convergence**: `Optimization.sublevelMinSet`, `Optimization.sublevelMinSet_def`, `Optimization.mem_sublevelMinSet_iff`, `Optimization.IsSublevelApproxMin`, `Optimization.isSublevelApproxMin_def`, `Optimization.isSublevelApproxMin_iff`, `Optimization.nonempty_sublevelMinSet_of_isCompact`, `Optimization.nonempty_isSublevelApproxMin_of_strictlyFeasible`, `Optimization.clusterPoint_mem_simpleBilevelSolSet_of_sublevelMinSet`, `Optimization.tendsto_unique_simpleBilevelSol_of_sublevelMinSet`.
- **Coercivity of joint sublevel sets**: `Optimization.isBounded_inter_sublevel_of_isBounded_simpleBilevelSolSet`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Sabach & Shtern 2017](https://doi.org/10.1137/16m105592x), *A First Order Method for Solving Convex Bilevel Optimization Problems*


### Single-Level Reductions for Bilevel Optimization

`PaperLib.Optimization.Bilevel.SingleLevelReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/SingleLevelReduction.lean) · 27 public theorems · 6 definitions · 624 lines

Reusable single-level reduction equivalences for optimistic bilevel optimization programs $P = (F, f, G, g)$ under standard Lean axioms:

1. **Value-function single-level reduction**: unconditional `EReal` inducible-region characterization (`mem_inducibleRegion_iff_lowerValueEReal`), bounded-below real characterization (`mem_inducibleRegion_iff_lowerValue`), and global optimistic equivalence (`isOptimisticOptimum_iff_lowerValue`).
2. **Karush–Kuhn–Tucker (KKT) single-level reduction**: parametric `NonlinearProgram` bridge (`toLowerNLP`), `lowerLagrangian`, `IsLowerKKT`, Slater-to-MFCQ criterion (`hasLowerMFCQ_of_slater`), convex KKT sufficiency (`mem_reactionSet_of_isLowerKKT_of_convex`), KKT necessity under lower-level MFCQ (`exists_isLowerKKT_of_mem_reactionSet_of_hasLowerMFCQ`), and global optimistic equivalence (`isOptimisticOptimum_iff_kkt`).
3. **Free-variable LP strong duality reduction**: `LinearBilevelProgram`, variable-splitting strong duality (`exists_dual_eq_of_isLowerOptimal`), inducible-region equivalence (`mem_inducibleRegion_iff_exists_dual`), and global optimistic equivalence (`isOptimisticOptimum_iff_exists_dual`).

**Main declarations**

- `Optimization.Bilevel.BilevelProgram.mem_inducibleRegion_iff_lowerValueEReal`, `BilevelProgram.mem_inducibleRegion_iff_lowerValue`, `BilevelProgram.isOptimisticOptimum_iff_lowerValue`.
- `Optimization.Bilevel.BilevelProgram.toLowerNLP`, `BilevelProgram.lowerLagrangian`, `BilevelProgram.IsLowerKKT`, `BilevelProgram.hasLowerMFCQ_of_slater`, `BilevelProgram.mem_reactionSet_of_isLowerKKT_of_convex`, `BilevelProgram.exists_isLowerKKT_of_mem_reactionSet_of_hasLowerMFCQ`, `BilevelProgram.isOptimisticOptimum_iff_kkt`.
- `Optimization.Bilevel.LinearBilevelProgram`, `LinearBilevelProgram.toBilevelProgram`, `LinearBilevelProgram.IsSingleLevelDualFeasible`, `LinearBilevelProgram.exists_dual_eq_of_isLowerOptimal`, `LinearBilevelProgram.mem_inducibleRegion_iff_exists_dual`, `LinearBilevelProgram.isOptimisticOptimum_iff_exists_dual`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Colson, Marcotte & Savard 2007](https://doi.org/10.1007/s10479-007-0176-2), *An overview of bilevel optimization*; [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Ye & Zhu 1995](https://doi.org/10.1080/02331939508844060), *Optimality conditions for bilevel programming problems*


### Smooth Parametric Envelopes and Danskin Differentiability at Singleton Optima

`PaperLib.Optimization.Bilevel.SmoothEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/SmoothEnvelope.lean) · 14 public theorems · 0 definitions · 677 lines

Reusable optimization infrastructure for parametric extended-real value functions on real normed and inner product spaces:

1. **Danskin's envelope theorem at a singleton minimizer**: nearby infimum attainment and selector convergence `Tendsto yStar (𝓝 x₀) (𝓝 y₀)` without requiring uniqueness of minimizers in a neighborhood of `x₀`, strict Fréchet differentiability `HasStrictFDerivAt` (plus `HasFDerivAt` and `HasGradientAt`) of `x ↦ (⨅ y : F, g (x, y)).toReal`, and chain-rule composition `x ↦ (⨅ y : F, Φ ((x, r x), y)).toReal` with a strictly differentiable inner value function `r : E → ℝ`.
2. **Parametric sup-marginal dual**: dual maximizer convergence, strict Fréchet differentiability, and inner value-function composition for `x ↦ (⨆ y : F, h (x, y)).toReal`.
3. **Concrete Danskin witnesses on `ℝ × ℝ`**: a positive witness with non-unique nearby minimizers (`(y ^ 2 - x) ^ 2 + x`) admitting `HasStrictFDerivAt` at `0`, and a double-well failure when uniqueness at `x₀` fails.

**Main declarations**

- `Optimization.Bilevel.exists_minimizer_near_of_unique`, `Optimization.Bilevel.tendsto_minimizer_of_unique`, `Optimization.Bilevel.hasStrictFDerivAt_iInf_of_unique`, `Optimization.Bilevel.hasFDerivAt_iInf_of_unique`, `Optimization.Bilevel.hasGradientAt_iInf_of_unique`, `Optimization.Bilevel.hasStrictFDerivAt_iInf_of_unique_of_contDiff`, `Optimization.Bilevel.hasStrictFDerivAt_iInf_comp`.
- `Optimization.Bilevel.tendsto_maximizer_of_unique`, `Optimization.Bilevel.hasStrictFDerivAt_iSup_of_unique`, `Optimization.Bilevel.hasFDerivAt_iSup_of_unique`, `Optimization.Bilevel.hasGradientAt_iSup_of_unique`, `Optimization.Bilevel.hasStrictFDerivAt_iSup_comp`.
- `Optimization.Bilevel.hasStrictFDerivAt_iInf_nonunique_near_witness`, `Optimization.Bilevel.not_differentiableAt_iInf_double_well_witness`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*


### Smooth Strongly-Convex Bilevel Problems and Lower-Level Minimizers

`PaperLib.Optimization.Bilevel.SmoothStronglyConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/SmoothStronglyConvex.lean) · 36 public theorems · 7 definitions · 634 lines

Product-$L^2$ Lipschitz continuity, smooth strongly-convex unconstrained bilevel problems in Hilbert spaces, unique lower-level minimizers, canonical unconstrained bilevel program embedding, and implicit hypergradient definitions under standard Lean axioms.

**Main declarations**

- `Optimization.Bilevel.IsProdL2Lipschitz`, `isProdL2Lipschitz_def`, `isProdL2Lipschitz_iff`, `IsProdL2Lipschitz.nonneg`, `norm_le`, `norm_sq_le`, `lipschitz_fst`, `lipschitz_snd`, `continuous`, `mono`, `avg`, `isProdL2Lipschitz_prod_iff`, `prod_norm_sq_add_le`, `prod_fst`, `prod_snd`.
- `Optimization.Bilevel.strongConvexOn_avg`, `IsSmoothStronglyConvexBilevel`, `isSmoothStronglyConvexBilevel_avg`, `toBilevelProgram`.
- `Optimization.Bilevel.lowerArgmin`, `adjointArgmin`, `hyperobjective`, `implicitHypergradient`, `hasLipschitzGrad_lowerObj`, `existsUnique_lowerMinimizer`, `lowerArgmin_isMinOn`, `eq_lowerArgmin_of_isMinOn`, `reactionSet_toBilevelProgram_eq_singleton`, `lowerGradY_lowerArgmin_eq_zero`, `eq_lowerArgmin_iff_lowerGradY_eq_zero`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Ghadimi & Wang 2018](https://doi.org/10.48550/arxiv.1802.02246), *Approximation Methods for Bilevel Programming*; [Ji, Yang & Liang 2020](https://doi.org/10.48550/arxiv.2010.07962), *Bilevel Optimization: Convergence Analysis and Enhanced Design*


### Auxiliary Steepest-Descent Subproblems for Bilevel Programming

`PaperLib.Optimization.Bilevel.SteepestDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/SteepestDescent.lean) · 35 public theorems · 8 definitions · 1,104 lines

Reusable theory of the Savard–Gauvin auxiliary linear-quadratic bilevel subproblem around a lower-level KKT triple `(x, y, λ)` under standard Lean axioms:

1. **Active lower-level Lagrangian and Savard–Gauvin subproblem**: `activeLagrangian`, `SavardGauvinSubproblem`, directional-derivative upper objective `upperObj`, second-order Lagrangian lower objective `quadObj`, unit-box direction predicate `IsUnitBoxDir`, lower linearized feasibility `IsLowerFeasible`, lower optimality `IsLowerOptimal`, and canonical bilevel program embedding `toBilevelProgram`.
2. **Linearized complementarity, tangent validity, and first-order strict descent**: equivalence between the Savard–Gauvin equality constraint and linearized complementarity (`eq_constraint_iff_linearized_compl`, `eq_constraint_iff_termwise_compl`), tangent feasibility along right-differentiable lower-KKT paths (`isLowerFeasible_along_path`), and first-order strict decrease of `F` along negative-directional-derivative paths (`strict_decrease_along_path_of_savardGauvin`).
3. **Lower-level QP optimality and uniqueness along right-differentiable KKT paths**: symmetric second derivatives (`contDiffAt_activeLagrangian`, `isSymmSndFDerivAt_activeLagrangian`, `quadObj_sub_quadObj_of_isSymmSndFDerivAt`), first-principles quadratic optimality along right-differentiable lower-KKT paths under second-order nonnegativity on the strongly active subspace (`isLowerOptimal_of_isSymmSndFDerivAt`, `isLowerOptimal_along_kkt_path`), and uniqueness under strict second-order positivity (`unique_isLowerOptimal_of_pos_def`, `eq_of_isLowerOptimal_of_strict_sosc`).

**Main declarations**

- `Optimization.Bilevel.activeLagrangian`, `Optimization.Bilevel.SavardGauvinSubproblem`, `SavardGauvinSubproblem.upperObj`, `SavardGauvinSubproblem.quadObj`, `SavardGauvinSubproblem.IsUnitBoxDir`, `SavardGauvinSubproblem.IsLowerFeasible`, `SavardGauvinSubproblem.IsLowerOptimal`, `SavardGauvinSubproblem.toBilevelProgram`.
- `Optimization.Bilevel.SavardGauvinSubproblem.toBilevelProgram_lowerFeasibleSet_iff`, `SavardGauvinSubproblem.mem_toBilevelProgram_reactionSet_iff`, `SavardGauvinSubproblem.mem_toBilevelProgram_inducibleRegion_iff`, `SavardGauvinSubproblem.toBilevelProgram_isOptimisticOptimum_iff`.
- `Optimization.Bilevel.SavardGauvinSubproblem.eq_constraint_iff_linearized_compl`, `SavardGauvinSubproblem.eq_constraint_iff_termwise_compl`, `SavardGauvinSubproblem.isLowerFeasible_along_path`, `SavardGauvinSubproblem.strict_decrease_along_path_of_savardGauvin`.
- `Optimization.Bilevel.SavardGauvinSubproblem.isLowerOptimal_of_isSymmSndFDerivAt`, `SavardGauvinSubproblem.isLowerOptimal_along_kkt_path`, `SavardGauvinSubproblem.unique_isLowerOptimal_of_pos_def`, `SavardGauvinSubproblem.eq_of_isLowerOptimal_of_strict_sosc`.

**Sources**: [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*; [Colson, Marcotte & Savard 2007](https://doi.org/10.1007/s10479-007-0176-2), *An overview of bilevel optimization*; [Savard & Gauvin 1994](https://doi.org/10.1016/0167-6377(94)90086-8), *The steepest descent direction for the nonlinear bilevel programming problem*


### Superquantile Risk Functionals and Temperature-Parametrized Gibbs Measures

`PaperLib.Optimization.Bilevel.SuperquantileGibbs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/SuperquantileGibbs.lean) · 37 public theorems · 7 definitions · 653 lines

This module develops the Rockafellar–Uryasev variational superquantile (conditional value-at-risk) functional parametrized by the upper-tail level $\delta \in (0, 1)$, its samplewise excess-loss subgradient structure, and its composition with temperature-parametrized Gibbs measures \[ \frac{\mathrm{d}\pi_{\lambda, g}}{\mathrm{d}\nu}(x) = \frac{\exp(-\lambda^{-1} g(x))}{\int \exp(-\lambda^{-1} g(y))\,\mathrm{d}\nu(y)}. \]

**Main definitions**

- `Optimization.Bilevel.superquantileObj`: the Rockafellar–Uryasev objective $\beta \mapsto \beta + \delta^{-1} \int \max(h(x) - \beta, 0)\,\mathrm{d}\mu(x)$.
- `Optimization.Bilevel.superquantile`: the upper-tail superquantile $\inf_{\beta \in \mathbb{R}} (\beta + \delta^{-1} \int \max(h(x) - \beta, 0)\,\mathrm{d}\mu(x))$.
- `Optimization.Bilevel.sampleSuperquantileObj` and `Optimization.Bilevel.sampleSuperquantileSubgrad`: samplewise excess-loss functional and its canonical subgradient in $\beta$.
- `Optimization.Bilevel.tempGibbsMeasure`: temperature-parametrized Gibbs measure $\pi_{\lambda, g}$ with Radon–Nikodym density proportional to $\exp(-\lambda^{-1} g)$ (built on `MeasureTheory.gibbsMeasure`).
- `Optimization.Bilevel.superquantileGibbsObj` and `Optimization.Bilevel.superquantileGibbs`: superquantile objective and superquantile value under the temperature-parametrized Gibbs measure.

**Main results**

- `Optimization.Bilevel.superquantileObj_eq_rockafellarUryasevObj` and `Optimization.Bilevel.superquantile_eq_rvExpectedShortfall`: exact equivalence with `ProbabilityTheory.rockafellarUryasevObj` and `ProbabilityTheory.rvExpectedShortfall` at confidence level $1 - \delta$.
- `Optimization.Bilevel.convexOn_superquantileObj` and `Optimization.Bilevel.abs_superquantileObj_sub_le`: global convexity and $(1 + \delta^{-1})$-Lipschitz regularity in the auxiliary threshold $\beta$.
- `Optimization.Bilevel.sampleSuperquantileObj_ge_add_subgrad` and `Optimization.Bilevel.abs_sampleSuperquantileSubgrad_le`: subgradient inequality and uniform subgradient bound for the samplewise excess-loss functional.
- `Optimization.Bilevel.exists_twoPoint_superquantileGibbs`: explicit non-degenerate witness on `Bool` evaluating the superquantile-Gibbs functional in closed form.

**Sources**: [Rockafellar & Royset 2013](https://doi.org/10.1287/educ.2013.0111), *Superquantiles and Their Applications to Risk, Random Variables, and Regression*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*


### Coefficient Tilting on Binary-Domain Hypographs

`PaperLib.Optimization.Bilevel.Tilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/Tilting.lean) · 33 public theorems · 5 definitions · 643 lines

Coefficient tilting theory on convex hulls of binary-domain hypographs: induced faces, slice tilting quantities, tilted cuts, validity and dominance on `[0, 1]^ι × ℝ`, strict face-dimension lifting, finite termination, facet generation, and witnesses.

**Main declarations**

- **Defs & algebra**: `inducedFace`, `tiltingQty`, `tiltingQty_le_sub_of_mem`, `exists_attains_tiltingQty`, `tiltingQty_nonneg`, `tiltingQty_eq_zero_of_mem_inducedFace`, `tiltCoeff`, `tiltRhs`, `tiltCoeff_dotProduct_add`.
- **Validity, dominance & lifting**: `isUnitIntervalVec_of_mem_convexHull_binaryHypograph`, `tilted_isHypographCut`, `tilted_cut_tighter_of_isUnitInterval`, `inducedFace_subset_tilted`, `exists_mem_inducedFace_tilted_slice`, `tiltingQty_tilted_eq_zero`, `tilted_inducedFace_empty_of_both_pos`, `tilted_inducedFace_finrank_gt`, `tilted_inducedFace_ssubset`.
- **Iterated tilting & witnesses**: `inducedFace_ssubset_of_gamma_pos`, `finrank_vectorSpan_inducedFace_le`, `tiltingQty_eq_zero_of_finrank_eq_card`, `IsNontrivialTiltingStep`, `iterated_tilting_finrank_ge`, `iterated_tilting_facet`, `exists_terminal_tilted_cut`, `exists_strict_tilting_fin2`, `exists_zero_tilting_not_facet_fin2`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Chvátal, Cook & Espinoza 2013](https://doi.org/10.1007/s12532-013-0052-9), *Local cuts for mixed-integer programming*


### Trajectory Convergence for Constrained Nonconvex Projected and Accelerated Gradient Methods

`PaperLib.Optimization.Bilevel.TrajectoryConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/TrajectoryConvergence.lean) · 39 public theorems · 7 definitions · 875 lines

Hilbert-space nonconvex convergence infrastructure for constrained lower-level optimization trajectories over nonempty closed convex sets `Y : Set H`:

1. **Projected gradient residual and stationarity**: `projGradResidual`, zero-step and continuity APIs, variational characterization of normal-cone stationarity `projGradResidual_eq_zero_iff_mem_normalCone`, and Calamai–Moré residual-norm monotonicity `norm_projGradResidual_mono`.
2. **Variable-step nonconvex projected gradient**: `varProjGradStep`, `varProjGradIter`, feasibility `varProjGradIter_mem`, sufficient-decrease descent `apply_varProjGradStep_le`, and uniform $O(1/\sqrt{K})$ residual rates over `0 ≤ k ≤ K` and `1 ≤ k ≤ K`.
3. **Ghadimi–Lan constrained nonconvex accelerated gradient**: `nonconvexAgdSeq`, `nonconvexAgdU`, `nonconvexAgdV`, `nonconvexAgdY`, feasibility, one-step bound `apply_nonconvexAgdU_succ_sub_le`, and uniform $O(1/\sqrt{K})$ residual rates `exists_norm_projGradResidual_nonconvexAgdY_le` and `exists_norm_projGradResidual_nonconvexAgdY_le_zero`.
4. **Stationary-set fixed-point invariance**: `varProjGradIter_eq_self_of_neg_mem_normalCone` and `nonconvexAgd_eq_self_of_neg_mem_normalCone`.
5. **Nonconvex `ℝ` witnesses**: positive sufficient-decrease witness and constrained stationary non-global fixed-point witness on `Set.Icc (-2 : ℝ) 2`.

**Main declarations**

- `projGradResidual`, `projGradResidual_def`, `projGradResidual_zero_step`, `continuous_projGradResidual`, `projGradResidual_eq_zero_iff_mem_normalCone`, `norm_projGradResidual_mono`.
- `varProjGradStep`, `varProjGradStep_def`, `varProjGradStep_zero_step`, `varProjGradIter`, `varProjGradIter_def`, `varProjGradIter_zero`, `varProjGradIter_succ`, `varProjGradIter_mem`, `apply_varProjGradStep_le`, `exists_norm_projGradResidual_varProjGradIter_le_zero`, `exists_norm_projGradResidual_varProjGradIter_le`.
- `nonconvexAgdSeq`, `nonconvexAgdU`, `nonconvexAgdV`, `nonconvexAgdY`, `nonconvexAgdY_mem`, `nonconvexAgdU_mem`, `nonconvexAgdV_mem`, `apply_nonconvexAgdU_succ_sub_le`, `exists_norm_projGradResidual_nonconvexAgdY_le`, `exists_norm_projGradResidual_nonconvexAgdY_le_zero`.
- `varProjGradIter_eq_self_of_neg_mem_normalCone`, `nonconvexAgd_eq_self_of_neg_mem_normalCone`.
- `exists_nonconvex_projGrad_decrease_witness`, `exists_stationary_nonglobal_fixedPoint_witness`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Ghadimi & Lan 2015](https://doi.org/10.1007/s10107-015-0871-8), *Accelerated gradient methods for nonconvex nonlinear and stochastic programming*


### Layered Value-Function Networks, Flow-Polytope Duality, and Network Tilting

`PaperLib.Optimization.Bilevel.ValueNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Bilevel/ValueNetwork.lean) · 42 public theorems · 20 definitions · 873 lines

Theory of layered value-function networks (`ValueNetwork`) encoding the graph of a real-valued function over a binary domain $D \subseteq \mathbb{R}^\iota$: flow-polytope characterizations of $\mathrm{conv}(\mathrm{gph}_D(f))$ and $\mathrm{conv}(\mathrm{hyp}_D(f))$, LP-duality optimality-cut polyhedron $P(\mathcal{D})$, Farkas feasibility-cut dual cone $Q(\mathcal{D})$, positive-slice and recession-cone duality (`Set.recessionCone`), and longest-path formulas for slice maxima and tilting quantities.

**Main declarations**

- `ValueNetwork`, `flowLeaderVec`, `flowValue`, `pathLeaderVec`, `pathValue`, `EncodesGraph`, `HasUniqueCoordArc`, `mem_convexHull_binaryGraph_iff_exists_unitFlow`, `mem_convexHull_binaryHypograph_iff_exists_unitFlow`.
- `IsOptDual`, `exists_isOptDual`, `optDual_weak_duality`, `IsFeasDual`, `feasDual_weak_duality`, `isFeasDual_pos_iff_isOptDual`, `isFeasDual_zero_iff_mem_recessionCone`, `exists_unitFlow_iff_forall_isFeasDual`, `exists_unitFlow_iff_forall_isOptDual`, `mem_convexHull_binaryHypograph_iff_forall_isOptDual`, `mem_convexHull_binaryHypograph_iff_forall_isFeasDual`, `isOptDual_isHypographCut`, `isFeasDual_isHypographCut`.
- `paramArcLen`, `walkLength_paramArcLen_eq`, `sSup_slice_eq_sSup_arcMaxPathLength`, `sSup_slice_eq_add_sSup_potentials`, `exists_fin1_valueNetwork_witness`.

**Sources**: [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Dempe 2002](https://doi.org/10.1007/b101970), *Foundations of Bilevel Programming*


