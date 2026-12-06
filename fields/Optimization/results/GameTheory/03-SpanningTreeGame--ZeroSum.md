# Game Theory — SpanningTreeGame – ZeroSum

Area `PaperLib.Optimization.GameTheory` of DeepMind's PaperLib: 157 modules, 7,771 public theorems, 1,755 definitions. This file is part 3 of 3 (19 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SpanningTreeGame` | 20 | Minimum Cost Spanning Tree Games |
| `StableMatching` | 28 | Two-Sided Stable Matchings, Gale–Shapley Deferred Acceptance, and Rural Hospitals |
| `StochasticMooreMachine` | 41 | Stochastic Moore Machines in Repeated Normal-Form Games |
| `StrongEquilibrium` | 35 | Strong Equilibria, Price of Anarchy, Constrained ESS, and Goodman's Criterion |
| `StrongPseudomonotonicity` | 43 | Strong Pseudomonotonicity and Kim–Vuong–Khanh Variational Inequalities |
| `SuperStableMatching` | 44 | Partial Preference Rankings, Super-Stable Matchings, and Spieker's Intersection Theorem |
| `SupermodularGame` | 37 | Supermodular Games, Increasing Differences, and Sublattices |
| `SymmetricGame` | 55 | Permutation-Invariant Strategic-Form Games and Symmetric Profiles |
| `SymplecticGradient` | 53 | Symplectic Gradient Preconditioning and Skew Perturbation Bounds |
| `TikhonovRegularization` | 46 | Monotone Solution-Set Convexity and Tikhonov Regularization |
| `Topkis` | 31 | Topkis's Monotonicity Theorem, Extremal Nash Equilibria, and Best-Response Convergence |
| `VariationalInequality` | 49 | Hilbert Metric Projections and Hartman–Stampacchia–Lions Variational Inequalities |
| `VickreyAuction` | 18 | Vickrey's Second-Price Auction and Clarke-Pivot VCG Reduction |
| `VickreyClarkeGroves` | 59 | Vickrey–Clarke–Groves Mechanisms and Clarke Pivot Auctions |
| `VonNeumannMorgenstern` | 26 | The von Neumann–Morgenstern Expected Utility Theorem on Convex Spaces |
| `WeightedMajority` | 25 | Multiplicative Weights, Freund–Schapire Regret Bounds, and Matrix Game Perturbation |
| `WeightedVoting` | 180 | Weighted Voting Games, Multi-Quota Systems, and Banzhaf Power Indices |
| `WellSupportedNash` | 40 | Well-Supported Approximate Nash Equilibria, Simplex Moments, and DGP Pruning |
| `ZeroSum` | 53 | Two-Player Zero-Sum Games, Saddle-Point Duality, and von Neumann's Minimax Theorem |

### Minimum Cost Spanning Tree Games

`PaperLib.Optimization.GameTheory.SpanningTreeGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/SpanningTreeGame.lean) · 20 public theorems · 3 definitions · 1,357 lines

Flags: 1 formalization caveat

This module develops minimum cost spanning tree (MCST) cooperative cost games and proves Granot–Huberman's Theorem 2:

- **MCST cost function**: `SimpleGraph.mcstCost`, spanning-tree attainment (`SimpleGraph.exists_isSpanningTree_mcstCost`), singleton/pair/star upper bounds, and rooted MCST cost functions `SimpleGraph.rootedMcstCost` and `SimpleGraph.rootedVertexMcstCost`.
- **Granot–Huberman Theorem 2**: cut-optimality exchange along a rooted global minimum spanning tree proves `SimpleGraph.rootedVertexMcstCost_isPermutationallyConvexCost` and `SimpleGraph.mcstCost_rooted_isPermutationallyConvexCost`, yielding nonemptiness of both the MCST cost core and the MCST savings-game core.
- **Concrete witness**: a four-vertex positive-weight MCST game whose cost core is nonempty and which is permutationally convex yet not cost-submodular (`SimpleGraph.exists_fin4_mcst_permutationallyConvex_not_submodular`).

**Main declarations**

- `SimpleGraph.mcstCost`, `SimpleGraph.mcstCost_le_sum_of_isSpanningTree`, `SimpleGraph.exists_isSpanningTree_mcstCost`, `SimpleGraph.mcstCost_singleton`, `SimpleGraph.mcstCost_pair`, `SimpleGraph.mcstCost_insert_le_add_of_adj`, `SimpleGraph.mcstCost_le_sum_star`.
- `SimpleGraph.rootedMcstCost`, `SimpleGraph.rootedVertexMcstCost`, `SimpleGraph.rootedVertexMcstCost_eq_mcstCost_of_mem`.
- `SimpleGraph.rootedVertexMcstCost_isPermutationallyConvexCost`, `SimpleGraph.mcstCost_rooted_isPermutationallyConvexCost`, `SimpleGraph.rootedMcstCost_costCore_nonempty`, `SimpleGraph.rootedVertexMcstCost_costCore_nonempty`, `SimpleGraph.mcst_savingsGame_core_nonempty`, `SimpleGraph.exists_fin4_mcst_permutationallyConvex_not_submodular`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Roth 1988](https://doi.org/10.1017/cbo9780511528446), *The Shapley Value*; [Granot & Huberman 1981](https://doi.org/10.1007/bf01584227), *Minimum cost spanning tree games*; [Granot & Huberman 1982](https://doi.org/10.1137/0603029), *The Relationship Between Convex Games and Minimum Cost Spanning Tree Games: A Case for Permutationally Convex Games*


### Two-Sided Stable Matchings, Gale–Shapley Deferred Acceptance, and Rural Hospitals

`PaperLib.Optimization.GameTheory.StableMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/StableMatching.lean) · 28 public theorems · 13 definitions · 798 lines

This module develops classical two-sided one-to-one stable matching theory directly on canonical `Mathlib` partial bijections `U ≃. A` (`PEquiv U A`) and family-of-linear-orders rankings `(Fu : U → LinearOrder A)` and `(Fa : A → LinearOrder U)` (`a < b` meaning `b` is strictly preferred over `a`):

1. **Blocking pairs and stability**: `GameTheory.userStrictlyPrefers`, `GameTheory.armStrictlyPrefers`, `GameTheory.IsBlockingPair`, `GameTheory.IsStableMatching`, and `GameTheory.stableMatchings`, together with `PEquiv.symm` duality exchanging `(Fu, Fa)` with `(Fa, Fu)`.
2. **Gale–Shapley deferred acceptance**: `GameTheory.userOptimalMatching` and `GameTheory.armOptimalMatching`, proving existence of stable matchings on finite markets (`GameTheory.isStableMatching_userOptimalMatching`, `GameTheory.nonempty_stableMatchings`), user-optimality and arm-pessimality of `userOptimalMatching`, and user-pessimality and arm-optimality of `armOptimalMatching`.
3. **Rural Hospitals / Lone Wolf invariance**: `GameTheory.isSome_eq_of_isStableMatching` and `GameTheory.symm_isSome_eq_of_isStableMatching` prove that the set of matched users and matched arms is invariant across all stable matchings; `GameTheory.isSome_of_isStableMatching_of_card_le` proves that every user is matched whenever `Fintype.card U ≤ Fintype.card A`.
4. **Multiplicity benchmark**: `GameTheory.exists_fin_two_userOptimal_ne_armOptimal` exhibits a strict ranking on `Fin 2` where `userOptimalMatching` and `armOptimalMatching` are distinct.

**Main declarations**

- `GameTheory.userStrictlyPrefers`, `GameTheory.armStrictlyPrefers`, `GameTheory.IsBlockingPair`, `GameTheory.IsStableMatching`, `GameTheory.stableMatchings`.
- `GameTheory.userOptimalMatching`, `GameTheory.armOptimalMatching`, `GameTheory.isStableMatching_userOptimalMatching`, `GameTheory.isStableMatching_armOptimalMatching`, `GameTheory.nonempty_stableMatchings`.
- `GameTheory.userOptimalMatching_optimal`, `GameTheory.userOptimalMatching_armPessimal`, `GameTheory.armOptimalMatching_userPessimal`, `GameTheory.armOptimalMatching_optimal`.
- `GameTheory.isSome_eq_of_isStableMatching`, `GameTheory.symm_isSome_eq_of_isStableMatching`, `GameTheory.isSome_of_isStableMatching_of_card_le`, `GameTheory.exists_fin_two_userOptimal_ne_armOptimal`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Gale & Shapley 1962](https://doi.org/10.1080/00029890.1962.11989827), *College Admissions and the Stability of Marriage*; [Roth 1986](https://doi.org/10.2307/1913160), *On the Allocation of Residents to Rural Hospitals: A General Property of Two-Sided Matching Markets*


### Stochastic Moore Machines in Repeated Normal-Form Games

`PaperLib.Optimization.GameTheory.StochasticMooreMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/StochasticMooreMachine.lean) · 41 public theorems · 21 definitions · 980 lines

This module formalizes finite-state **Stochastic Moore Machines** interacting in repeated two-player normal-form games (`Cslib.GameTheory.BimatrixGame`), proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Optimization.GameTheory.StochasticMooreMachine`: universe-polymorphic finite-state Stochastic Moore Machine over `(Q, Act, OppAct)` with an arbitrary Markov transition kernel `transProb : Q → OppAct → Q → ℝ`.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.deterministic`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.reactive`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.stationaryReactive`: canonical constructors for deterministic Moore automata, reactive stochastic strategies, and stationary reactive embeddings of mixed strategies.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.emitStrategy`: mixed action strategy on `Act` induced by a state distribution on `Q`.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.stepStateDist`: one-step Markov update of the state distribution against an opponent mixed strategy.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.stagePayoff₁`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.stagePayoff₂`: state-factored expected stage payoffs against an opponent mixed strategy.
- `PaperLib.Optimization.GameTheory.FactoredStochasticMooreMachine`: factored specialization `(nextNode, stayProb, exploreDist)` and its embedding `toStochasticMooreMachine`.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.meanFieldStep`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.meanFieldStateDist`: decoupled mean-field product-marginal evolution of two interacting Stochastic Moore Machines.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.jointInitDist`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.jointTransProb`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.jointStep`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.jointStateDist`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.marginal₁`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.marginal₂`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.jointStagePayoff₁`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.jointStagePayoff₂`: true joint Markov evolution on `Q₁ × Q₂`, state marginals, and joint expected stage payoffs.

**Main results**

- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.transProb_nonneg`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.sum_transProb_eq_one`: entrywise nonnegativity and unit row sums of `transProb`.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.isMixedStrategy_emitStrategy`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.emitStrategy_of_equiv`: simplex invariance of emitted strategies and explicit inversion under state-action bijections.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.isMixedStrategy_stepStateDist`: simplex invariance of the one-step state distribution update.
- `PaperLib.Optimization.GameTheory.FactoredStochasticMooreMachine.isMixedStrategy_transProb`, `PaperLib.Optimization.GameTheory.FactoredStochasticMooreMachine.stepStateDist_eq_factored`: Markov kernel validity and factored single-pass decomposition for `FactoredStochasticMooreMachine`.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.stagePayoff₁_eq_payoff₁`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.stagePayoff₂_eq_payoff₂`: identity between state-factored stage payoffs and `Cslib.GameTheory.BimatrixGame.payoff₁` / `payoff₂`.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.isMixedStrategy_meanFieldStateDist`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.isMixedStrategy_jointStateDist`: simplex invariance of `K`-step mean-field and joint Markov state distributions.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.marginal₁_jointStep_prod`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.marginal₂_jointStep_prod`: one-step marginal agreement between the joint Markov step on a product distribution and `stepStateDist`.
- `PaperLib.Optimization.GameTheory.StochasticMooreMachine.isNash_meanField_of_reactive`, `PaperLib.Optimization.GameTheory.StochasticMooreMachine.isNash_joint_of_reactive`: stationary reactive machines encoding a Nash equilibrium `(x, y)` maintain constant product distributions, emit `(x, y)` at every horizon `K`, and achieve the Nash equilibrium payoffs under both mean-field and true joint Markov dynamics.

**Sources**: [Paz 1971](https://doi.org/10.1016/c2013-0-11297-4), *Introduction to Probabilistic Automata*


### Strong Equilibria, Price of Anarchy, Constrained ESS, and Goodman's Criterion

`PaperLib.Optimization.GameTheory.StrongEquilibrium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/StrongEquilibrium.lean) · 35 public theorems · 10 definitions · 907 lines

Flags: 3 formalization caveats

This module extends `PaperLib.Optimization.GameTheory` with coalitional equilibrium refinements, efficiency ratios, constrained evolutionary stability, and Goodman's second-order diagonal strict concavity criterion:

- **Coalition, $k$-strong, and strong equilibria**: `PaperLib.GameTheory.coalitionProfile`, `PaperLib.GameTheory.IsCoalitionStrongEquilibriumOn`, `PaperLib.GameTheory.IsKStrongEquilibriumOn`, and `PaperLib.GameTheory.IsStrongEquilibriumOn` on general coupled or product strategy sets `F`, together with equivalence with `IsNashEquilibriumOn` for singleton coalitions on product sets and Pareto efficiency (`Multiobjective.IsEfficient`) for grand-coalition deviations.
- **Social welfare, Price of Anarchy, and Price of Stability**: `PaperLib.GameTheory.socialWelfare`, `PaperLib.GameTheory.optimalSocialWelfare`, `PaperLib.GameTheory.priceOfAnarchy`, and `PaperLib.GameTheory.priceOfStability`, establishing $100\%$ efficiency criteria and the ordering $\mathrm{PoA} \le \mathrm{CSPoA} \le \mathrm{PoS}$.
- **Constrained Evolutionary Stable Strategies (ESS)**: `PaperLib.GameTheory.IsConstrainedESS` for symmetric multi-player continuous-action games (`2 ≤ m`) with coupled or product feasibility constraints, proving convexity sufficiency and Nash equilibrium compatibility under continuity.
- **Goodman's second-derivative diagonal strict concavity theorem**: `PaperLib.GameTheory.goodmanQuadraticForm`, `PaperLib.GameTheory.goodmanQuadraticForm_neg`, and `PaperLib.GameTheory.isDiagonallyStrictlyConcaveOn_of_goodman` for smooth concave games with convex cross-player dependence and concave weighted welfare.

**Main declarations**

- `PaperLib.GameTheory.coalitionProfile`, `PaperLib.GameTheory.IsCoalitionStrongEquilibriumOn`, `PaperLib.GameTheory.IsKStrongEquilibriumOn`, `PaperLib.GameTheory.IsStrongEquilibriumOn`, `PaperLib.GameTheory.isStrongEquilibriumOn_iff_forall_isKStrongEquilibriumOn`, `PaperLib.GameTheory.isOneStrongEquilibriumOn_pi_iff_isNashEquilibriumOn`, `PaperLib.GameTheory.IsStrongEquilibriumOn.isEfficient`: coalitional and strong equilibria and Pareto efficiency.
- `PaperLib.GameTheory.socialWelfare`, `PaperLib.GameTheory.optimalSocialWelfare`, `PaperLib.GameTheory.priceOfAnarchy`, `PaperLib.GameTheory.priceOfStability`, `PaperLib.GameTheory.priceOfAnarchy_eq_one_of_forall_eq`, `PaperLib.GameTheory.priceOfStability_eq_one_of_exists_max_eq`: efficiency metrics for decentralized equilibria.
- `PaperLib.GameTheory.IsConstrainedESS`, `PaperLib.GameTheory.isConstrainedESS_of_forall_Ioo_one`, `PaperLib.GameTheory.isConstrainedESS_pi_of_forall_Ioo_one`, `PaperLib.GameTheory.IsConstrainedESS.payoff_le_of_continuousOn`, `PaperLib.GameTheory.IsConstrainedESS.isNashEquilibriumOn_pi`: constrained evolutionary stable strategies and Nash compatibility.
- `PaperLib.GameTheory.goodmanQuadraticForm`, `PaperLib.GameTheory.goodmanQuadraticForm_neg`, `PaperLib.GameTheory.isDiagonallyStrictlyConcaveOn_of_goodman`: Goodman's negative-definiteness and diagonal strict concavity theorem.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Border 1985](https://doi.org/10.1017/cbo9780511625756), *Fixed Point Theorems with Applications to Economics and Game Theory*; [Goodman 1980](https://doi.org/10.2307/1912028), *A Note on Existence and Uniqueness of Equilibrium Points for Concave N-Person Games*; [Rosen 1965](https://doi.org/10.2307/1911749), *Existence and Uniqueness of Equilibrium Points for Concave N-Person Games*


### Strong Pseudomonotonicity and Kim–Vuong–Khanh Variational Inequalities

`PaperLib.Optimization.GameTheory.StrongPseudomonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/StrongPseudomonotonicity.lean) · 43 public theorems · 3 definitions · 974 lines

This module develops strong pseudomonotonicity, finite-dimensional weak continuity, and the Kim–Vuong–Khanh existence, uniqueness, sensitivity, and projected-residual error bound theory for Stampacchia variational inequalities on real inner product and Hilbert spaces, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Strong pseudomonotonicity and weighted hierarchy**: `γ`-strongly pseudomonotone operators on a subset `K` (`PaperLib.GameTheory.IsStronglyPseudoMonotoneOperatorOn`), hereditary domain restriction, congruence under equality on `K`, modulus monotonicity, nonnegative scalar scaling, inclusion between strong monotonicity and pseudo-monotonicity, `(M * μ)`-strong pseudomonotonicity of positively weighted strongly monotone operators `y ↦ a y • G y`, and the globally Lipschitz radial truncation `PaperLib.GameTheory.truncatedWeightedOp` on closed balls.
2. **Finite-dimensional weak continuity**: continuity of restrictions to `K ∩ V` into `WeakSpace ℝ E` for all finite-dimensional subspaces `V` (`PaperLib.GameTheory.IsFinDimWeaklyContinuousOn`), Fréchet–Riesz equivalence with scalar inner-product continuity on Hilbert spaces, and automatic satisfaction by norm-continuous and Lipschitz operators.
3. **Minty equivalence, sensitivity, and Kim–Vuong–Khanh theorems**: equivalence between Stampacchia and Minty variational inequalities under pseudo-monotonicity and finite-dimensional weak continuity on convex sets, operator-perturbation sensitivity `γ * ‖y₁ - y₂‖ ≤ ‖F₁ y₂ - F₂ y₂‖` and solution uniqueness, Kim–Vuong–Khanh unique solvability on arbitrary nonempty closed convex subsets of a real Hilbert space, and the Kim–Vuong–Khanh projected-residual error bound `‖y - yStar‖ ≤ ((L + 1) / γ + 1) * ‖y - P_K(y - F y)‖`.
4. **Separation and sharpness witnesses**: `y ↦ (2 + Real.sin y) * y` on `[0, 3π / 2]` is `1`-strongly pseudomonotone with unique variational inequality solution `0` yet is not monotone, while at `γ = 0` the zero operator on `[0, 1]` admits multiple solutions and the constant drift `-1` on `[0, ∞)` admits no solution.

**Main definitions**

- `PaperLib.GameTheory.IsStronglyPseudoMonotoneOperatorOn`, `PaperLib.GameTheory.isStronglyPseudoMonotoneOperatorOn_def`, `PaperLib.GameTheory.isStronglyPseudoMonotoneOperatorOn_iff`, `PaperLib.GameTheory.IsStronglyPseudoMonotoneOperatorOn.mono`, `PaperLib.GameTheory.IsStronglyPseudoMonotoneOperatorOn.congr`, `PaperLib.GameTheory.IsStronglyPseudoMonotoneOperatorOn.mono_modulus`, `PaperLib.GameTheory.IsStronglyPseudoMonotoneOperatorOn.smul`: `γ`-strongly pseudomonotone operators on subsets and basic closure properties.
- `PaperLib.GameTheory.IsFinDimWeaklyContinuousOn`, `PaperLib.GameTheory.isFinDimWeaklyContinuousOn_def`, `PaperLib.GameTheory.isFinDimWeaklyContinuousOn_iff`, `PaperLib.GameTheory.IsFinDimWeaklyContinuousOn.mono`, `PaperLib.GameTheory.IsFinDimWeaklyContinuousOn.congr`, `PaperLib.GameTheory.IsFinDimWeaklyContinuousOn.continuousOn_inner`, `PaperLib.GameTheory.isFinDimWeaklyContinuousOn_iff_continuousOn_inner`, `PaperLib.GameTheory.isFinDimWeaklyContinuousOn_of_continuousOn`, `PaperLib.GameTheory.isFinDimWeaklyContinuousOn_of_continuous`, `PaperLib.GameTheory.isFinDimWeaklyContinuousOn_of_lipschitzOnWith`, `PaperLib.GameTheory.isFinDimWeaklyContinuousOn_of_lipschitzWith`: finite-dimensional weak continuity, inner-product characterization, and sufficient conditions.
- `PaperLib.GameTheory.truncatedWeightedOp`, `PaperLib.GameTheory.truncatedWeightedOp_def`: globally Lipschitz radial truncation of positively weighted affine operators on bounded domains.

**Main results**

- `PaperLib.GameTheory.IsStronglyMonotoneOperatorOn.isStronglyPseudoMonotoneOperatorOn`, `PaperLib.GameTheory.IsStronglyPseudoMonotoneOperatorOn.isPseudoMonotoneOperatorOn`, `PaperLib.GameTheory.IsStronglyPseudoMonotoneOperatorOn.isQuasiMonotoneOperatorOn`, `PaperLib.GameTheory.isStronglyPseudoMonotoneOperatorOn_smul_of_isStronglyMonotoneOperatorOn`: hierarchy inclusions and positive scalar weighting of strongly monotone operators.
- Minty equivalence, sensitivity, uniqueness, Kim–Vuong–Khanh existence, and projected residual bounds in `PaperLib.GameTheory`: `isVariationalInequalitySol_congr`, `isVariationalInequalitySol_iff_minty_of_isPseudoMonotoneOperatorOn`, `mul_norm_sub_le_of_isVariationalInequalitySol_of_isStronglyPseudoMonotoneOperatorOn`, `norm_sub_le_of_isVariationalInequalitySol_of_isStronglyPseudoMonotoneOperatorOn`, `eq_of_isVariationalInequalitySol_of_isStronglyPseudoMonotoneOperatorOn`, `existsUnique_isVariationalInequalitySol_of_isStronglyPseudoMonotoneOperatorOn`, `existsUnique_isVariationalInequalitySol_of_isStronglyPseudoMonotoneOperatorOn_of_continuousOn`, `existsUnique_isVariationalInequalitySol_of_isStronglyPseudoMonotoneOperatorOn_of_lipschitzWith`, `norm_sub_le_projected_residual_of_isStronglyPseudoMonotoneOperatorOn`.
- `PaperLib.GameTheory.truncatedWeightedOp_eq_of_mem_closedBall`, `PaperLib.GameTheory.eqOn_truncatedWeightedOp`, `PaperLib.GameTheory.isStronglyPseudoMonotoneOperatorOn_truncatedWeighted`, `PaperLib.GameTheory.lipschitzWith_truncatedWeighted`, `PaperLib.GameTheory.existsUnique_isVariationalInequalitySol_of_pos_weighted_affine`: truncation properties and unique solvability for positively weighted affine operators.
- `PaperLib.GameTheory.isStronglyPseudoMonotoneOperatorOn_Ici_two_add_sin_mul`, `PaperLib.GameTheory.isStronglyPseudoMonotoneOperatorOn_Icc_two_add_sin_mul`, `PaperLib.GameTheory.not_isMonotoneOperatorOn_Icc_two_add_sin_mul`, `PaperLib.GameTheory.isVariationalInequalitySol_Icc_two_add_sin_mul_iff`, `PaperLib.GameTheory.isStronglyPseudoMonotoneOperatorOn_zero_zero`, `PaperLib.GameTheory.exists_ne_isVariationalInequalitySol_Icc_zero`, `PaperLib.GameTheory.isStronglyPseudoMonotoneOperatorOn_zero_const`, `PaperLib.GameTheory.not_exists_isVariationalInequalitySol_Ici_const_neg_one`: nontrivial separation and sharpness witnesses on `ℝ`.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Khanh & Vuong 2013](https://doi.org/10.1007/s10898-013-0042-5), *Modified projection method for strongly pseudomonotone variational inequalities*; [Karamardian & Schaible 1990](https://doi.org/10.1007/bf00940531), *Seven kinds of monotone maps*


### Partial Preference Rankings, Super-Stable Matchings, and Spieker's Intersection Theorem

`PaperLib.Optimization.GameTheory.SuperStableMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/SuperStableMatching.lean) · 44 public theorems · 15 definitions · 682 lines

This module develops Irving's super-stability theory for two-sided one-to-one matching markets with incomplete / tied preferences represented directly on canonical acyclic digraph families `(Pu : U → Digraph A)` and `(Pa : A → Digraph U)` (`GameTheory.IsPartialRank`), together with Spieker's characterization of super-stable matchings as the intersection of stable matchings across all compatible strict linear extensions:

1. **Partial preference rankings and compatibility**: `GameTheory.IsPartialRank` requires every agent's preference digraph to be acyclic (`Digraph.IsAcyclic`), inducing strict partial orders `GameTheory.userStrictPref` and `GameTheory.armStrictPref` via `Relation.TransGen`. `GameTheory.strictToDigraph` embeds strict linear orders as acyclic preference digraphs. `GameTheory.IsCompatible`, `GameTheory.IsCompatibleFullRank`, and `GameTheory.compatibleFullRanks` formalize non-contradictory refinements and compatible full linear extensions, proved nonempty on arbitrary types via Szpilrajn's extension theorem (`GameTheory.nonempty_compatibleFullRanks`).
2. **Weak blocking pairs and super-stability**: `GameTheory.IsWeakBlockingPair` and `GameTheory.IsSuperStableMatching` (`GameTheory.superStableMatchings`) formalize Irving's super-stability condition (no pair `(i, j)` outside `M` where neither side strictly prefers its current partner over the other).
3. **Spieker's intersection theorem and admissible partial rankings**: `GameTheory.superStableMatchings_eq_iInter_compatibleFullRanks` proves on arbitrary `U A : Type*` that `superStableMatchings Pu Pa = ⋂ F ∈ compatibleFullRanks Pu Pa, stableMatchings F.1 F.2`. `GameTheory.IsAdmissiblePartialRank` and `GameTheory.admissiblePartialRanks` formalize admissible partial rankings for true strict rankings `(Fu, Fa)`, with sound inclusion `GameTheory.superStableMatchings_subset_stableMatchings_of_mem_admissible`.
4. **Benchmarks**: `Fin 2` witnesses demonstrating both empty and nonempty super-stable matching sets (`GameTheory.exists_fin_two_superStable_nonempty_and_empty`).

**Main declarations**

- `GameTheory.IsPartialRank`, `GameTheory.strictToDigraph`, `GameTheory.userStrictPref`, `GameTheory.armStrictPref`.
- `GameTheory.IsCompatible`, `GameTheory.IsCompatibleFullRank`, `GameTheory.compatibleFullRanks`, `GameTheory.isCompatibleFullRank_iff`, `GameTheory.nonempty_compatibleFullRanks`, `GameTheory.compatibleFullRanks_anti`.
- `GameTheory.userWeaklyPrefers`, `GameTheory.armWeaklyPrefers`, `GameTheory.IsWeakBlockingPair`, `GameTheory.IsSuperStableMatching`, `GameTheory.superStableMatchings`, `GameTheory.superStableMatchings_strictToDigraph`.
- `GameTheory.superStableMatchings_eq_iInter_compatibleFullRanks`, `GameTheory.superStableMatchings_mono`, `GameTheory.IsAdmissiblePartialRank`, `GameTheory.admissiblePartialRanks`, `GameTheory.superStableMatchings_subset_stableMatchings_of_mem_compatibleFullRanks`, `GameTheory.superStableMatchings_subset_stableMatchings_of_mem_admissible`, `GameTheory.strictToDigraph_mem_admissible`, `GameTheory.exists_fin_two_superStable_nonempty_and_empty`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Irving 1994](https://doi.org/10.1016/0166-218x(92)00179-p), *Stable marriage and indifference*; [Spieker 1995](https://doi.org/10.1016/0166-218x(94)00080-w), *The set of super-stable marriages forms a distributive lattice*


### Supermodular Games, Increasing Differences, and Sublattices

`PaperLib.Optimization.GameTheory.SupermodularGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/SupermodularGame.lean) · 37 public theorems · 6 definitions · 564 lines

This module develops order-theoretic and differential foundations for supermodular strategic-form games over preordered and lattice-ordered strategy spaces:

- **Increasing differences**: `HasIncreasingDifferencesOn f S T` for $f : X \to Y \to \beta$ on $S \times T$, together with definitional and difference characterizations (`hasIncreasingDifferencesOn_def`, `hasIncreasingDifferencesOn_iff`, `hasIncreasingDifferencesOn_iff_sub`), algebraic closure properties (`HasIncreasingDifferencesOn.swap`, `HasIncreasingDifferencesOn.add`, `HasIncreasingDifferencesOn.smul_of_nonneg`, `HasIncreasingDifferencesOn.mono`), and first- and second-order calculus criteria on compact real boxes (`hasIncreasingDifferencesOn_Icc_of_monotoneOn_deriv`, `hasIncreasingDifferencesOn_Icc_of_deriv2_nonneg`).
- **Sublattices and supermodular functions**: `IsSublatticeOn` and `IsSupermodularOn` on lattice-ordered spaces, closedness of intervals (`isSublatticeOn_Icc`), algebraic closure rules, and automatic supermodularity on linear orders (`isSupermodularOn_of_linearOrder`).
- **Supermodular games and coordinate interpolation**: `IsSupermodularGameOn S u` requiring each strategy set $S_i$ to be a sublattice, each unilateral payoff $y \mapsto u_i(y, x_{-i})$ to be supermodular on $S_i$, and every distinct player pair $i \ne j$ to satisfy increasing differences on $S_i \times S_j$, together with the finite-player profile interpolation inequality (`IsSupermodularGameOn.increasingDifferences_profile`).
- **Coordination and anti-coordination witnesses**: a concrete two-player continuous coordination game on $[0, 1]^2$ (`bilinearCoordinationPayoff`, `isSupermodularGameOn_bilinearCoordinationPayoff`) contrasted with bilinear anti-coordination (`bilinearAntiCoordinationPayoff`, `exists_not_hasIncreasingDifferencesOn`, `not_isSupermodularGameOn_bilinearAntiCoordinationPayoff`).

**Main declarations**

- `GameTheory.HasIncreasingDifferencesOn`, `GameTheory.hasIncreasingDifferencesOn_def`, `GameTheory.hasIncreasingDifferencesOn_iff`, `GameTheory.hasIncreasingDifferencesOn_iff_sub`, `GameTheory.HasIncreasingDifferencesOn.swap`, `GameTheory.HasIncreasingDifferencesOn.add`, `GameTheory.HasIncreasingDifferencesOn.smul_of_nonneg`, `GameTheory.hasIncreasingDifferencesOn_Icc_of_monotoneOn_deriv`, `GameTheory.hasIncreasingDifferencesOn_Icc_of_deriv2_nonneg`: increasing differences and smooth partial-derivative criteria.
- `GameTheory.IsSublatticeOn`, `GameTheory.isSublatticeOn_Icc`, `GameTheory.IsSupermodularOn`, `GameTheory.isSupermodularOn_of_linearOrder`: sublattices and supermodular functions.
- `GameTheory.IsSupermodularGameOn`, `GameTheory.isSupermodularGameOn_def`, `GameTheory.isSupermodularGameOn_iff`, `GameTheory.IsSupermodularGameOn.increasingDifferences_profile`: supermodular games and profile-level increasing differences.
- `GameTheory.bilinearCoordinationPayoff`, `GameTheory.isSupermodularGameOn_bilinearCoordinationPayoff`, `GameTheory.exists_not_hasIncreasingDifferencesOn`: two-player coordination and anti-coordination witnesses.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Topkis 1979](https://doi.org/10.1137/0317054), *Equilibrium Points in Nonzero-Sum n -Person Submodular Games*; [Milgrom & Roberts 1990](https://doi.org/10.2307/2938316), *Rationalizability, Learning, and Equilibrium in Games with Strategic Complementarities*


### Permutation-Invariant Strategic-Form Games and Symmetric Profiles

`PaperLib.Optimization.GameTheory.SymmetricGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/SymmetricGame.lean) · 55 public theorems · 5 definitions · 604 lines

This module develops symmetry and player-permutation invariance for strategic-form games over a common action type `A` and arbitrary player index type `ι`, extending `PaperLib.Optimization.GameTheory.Basic`:

- **Profile permutations**: the right action `permuteProfile π x := x ∘ π` of `Equiv.Perm ι` on strategy profiles `ι → A`, its group-action identities (`permuteProfile_one`, `permuteProfile_mul`, `permuteProfile_symm_self`, `permuteProfile_self_symm`), bijectivity, preservation of constant product sets `Set.pi Set.univ (fun _ ↦ S)`, and equivariance with unilateral coordinate updates (`permuteProfile_update`, `permuteProfile_update_symm`).
- **Permutation-invariant games and symmetric profiles**: the invariance predicate `IsPermInvariant u` (`u i (permuteProfile π x) = u (π i) x`) and the constant-profile predicate `IsSymmetricProfile x` (`∀ i j, x i = x j`), together with characterizations via constant profiles (`isSymmetricProfile_iff_exists_const_eq`) and permutation fixed points (`isSymmetricProfile_iff_forall_permuteProfile_eq`).
- **Equivariance of solution concepts**: invariance of constrained and unconstrained best responses (`isBestResponseOn_permuteProfile_iff`, `isBestResponse_permuteProfile_iff`), $\varepsilon$-Nash and pure Nash equilibria (`isEpsNashEquilibriumOn_permuteProfile_iff`, `isNashEquilibriumOn_permuteProfile_iff`, `isNashEquilibrium_permuteProfile_iff`), strict dominance (`strictlyDominatesOn_permuteProfile_iff`, `strictlyDominatesOn_iff_of_isPermInvariant`), and Nikaido–Isoda bifunction and regrets (`nikaidoIsoda_permuteProfile`, `playerRegretOn_permuteProfile`, `nikaidoIsodaRegretOn_permuteProfile`).
- **Symmetric-profile reduction and anonymous games**: single-player Nash characterization for constant profiles (`isNashEquilibriumOn_const_iff_of_isPermInvariant`, `isNashEquilibrium_const_iff_of_isPermInvariant`) and permutation-invariance constructors for aggregate and empirical-sum games (`isPermInvariant_of_permInvariant_aggregate`, `isPermInvariant_of_empirical_sum`).
- **Concrete nontrivial witnesses**: a two-player symmetric anti-coordination game (`antiCoordinationPayoff`) exhibiting permutation of asymmetric pure Nash equilibria and an asymmetric target game (`asymmetricTargetPayoff`) separating permutation invariance from arbitrary strategic games on `Fin 2`.

**Main declarations**

- `GameTheory.permuteProfile`, `GameTheory.permuteProfile_def`, `GameTheory.permuteProfile_apply`, `GameTheory.permuteProfile_one`, `GameTheory.permuteProfile_mul`, `GameTheory.permuteProfile_symm_self`, `GameTheory.permuteProfile_update`: player-permutation action on profiles and coordinate-update equivariance.
- `GameTheory.IsPermInvariant`, `GameTheory.isPermInvariant_def`, `GameTheory.isPermInvariant_iff`, `GameTheory.IsPermInvariant.apply_symm`: permutation-invariant strategic-form games.
- `GameTheory.IsSymmetricProfile`, `GameTheory.isSymmetricProfile_def`, `GameTheory.isSymmetricProfile_iff`, `GameTheory.isSymmetricProfile_iff_exists_const_eq`, `GameTheory.isSymmetricProfile_iff_forall_permuteProfile_eq`: symmetric strategy profiles.
- `GameTheory.isBestResponseOn_permuteProfile_iff`, `GameTheory.isBestResponse_permuteProfile_iff`, `GameTheory.isEpsNashEquilibriumOn_permuteProfile_iff`, `GameTheory.isNashEquilibriumOn_permuteProfile_iff`, `GameTheory.isNashEquilibrium_permuteProfile_iff`, `GameTheory.strictlyDominatesOn_permuteProfile_iff`, `GameTheory.nikaidoIsoda_permuteProfile`, `GameTheory.playerRegretOn_permuteProfile`, `GameTheory.nikaidoIsodaRegretOn_permuteProfile`: invariance of game-theoretic solution concepts and Nikaido–Isoda regret under player permutations.
- `GameTheory.isNashEquilibriumOn_const_iff_of_isPermInvariant`, `GameTheory.isNashEquilibrium_const_iff_of_isPermInvariant`, `GameTheory.isPermInvariant_of_permInvariant_aggregate`, `GameTheory.isPermInvariant_of_empirical_sum`: symmetric-profile equilibrium simplification and anonymous / mean-field game constructors.
- `GameTheory.antiCoordinationPayoff`, `GameTheory.asymmetricTargetPayoff`, `GameTheory.isPermInvariant_antiCoordinationPayoff`, `GameTheory.not_isPermInvariant_asymmetricTargetPayoff`: nontrivial two-player symmetry and asymmetry witnesses.

**Sources**: [Border 1985](https://doi.org/10.1017/cbo9780511625756), *Fixed Point Theorems with Applications to Economics and Game Theory*; [Kuhn & Tucker 1953](https://doi.org/10.1515/9781400881970), *Contributions to the Theory of Games (AM-28), Volume II*; [Nash 1951](https://doi.org/10.2307/1969529), *Non-Cooperative Games*; [Broom, Cannings & Vickers 1997](https://doi.org/10.1007/bf02460000), *Multi-player matrix games*


### Symplectic Gradient Preconditioning and Skew Perturbation Bounds

`PaperLib.Optimization.GameTheory.SymplecticGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/SymplecticGradient.lean) · 53 public theorems · 7 definitions · 1,189 lines

This module develops matrix-algebraic and spectral foundations for symplectic gradient preconditioning of noncooperative games and monotone affine operators $H = S + A$, where $S = \frac{1}{2}(H + H^{\top})$ is the symmetric part and $A = \frac{1}{2}(H - H^{\top})$ is the antisymmetric part:

1. **Symmetric and antisymmetric matrix decompositions**: `GameTheory.symPart` and `GameTheory.skewPart` on square real matrices, entrywise and transpose characterizations, orthogonal vanishing of skew quadratic forms (`GameTheory.dotProduct_skew_mulVec_self_eq_zero`), and quadratic-form reduction to the symmetric part (`GameTheory.dotProduct_mulVec_eq_symPart`).
2. **Block-skew matrices and exact $\ell^2$ operator norms**: block-skew matrices `GameTheory.blockSkewMatrix` on `p ⊕ q` for coupling blocks `C : Matrix p q ℝ` and `GameTheory.blockSkewFin` on `Fin (m + n)` for `C : Matrix (Fin m) (Fin n) ℝ`, skew-symmetry (`GameTheory.transpose_blockSkewMatrix`, `GameTheory.transpose_blockSkewFin`), and exact operator-norm preservation (`GameTheory.l2_opNorm_blockSkewMatrix`, `GameTheory.l2_opNorm_blockSkewFin`).
3. **Invertibility and equilibrium preservation under skew preconditioning**: for any antisymmetric preconditioner $K^{\top} = -K$ and step parameter $\tau \in \mathbb{R}$, the preconditioning matrix $I - \tau K$ preserves Euclidean inner products along the diagonal (`GameTheory.dotProduct_one_sub_smul_skew_mulVec`), has trivial kernel (`GameTheory.one_sub_smul_skew_mulVec_eq_zero_iff`), is invertible (`GameTheory.isUnit_one_sub_smul_skew`), and preserves linear and affine equilibria (`GameTheory.one_sub_smul_skew_mul_mulVec_eq_zero_iff`, `GameTheory.one_sub_smul_skew_mulVec_add_eq_zero_iff`).
4. **Skew-preconditioned symmetric-part identity and spectral contraction**: the commutator and anticommutator identity `GameTheory.symPart_one_sub_smul_skew_mul`, the Rayleigh coercivity lower bound `GameTheory.dotProduct_one_sub_smul_skew_mul_ge` with perturbation error $\Delta = K - A$, operator-norm and complex spectral-radius contraction bounds (`GameTheory.l2_opNorm_one_sub_smul_skew_precond_lt_one`, `GameTheory.l2_opNorm_map_complex_le`, `GameTheory.spectralRadius_one_sub_smul_skew_precond_lt_one`), uniform $\delta$-ball perturbation corollaries (`GameTheory.mul_lt_two_mul_iff_lt_div`, `GameTheory.skewPerturbBound_pos`, `GameTheory.skewPerturbBound_pos_of_norm_pos`, `GameTheory.skewPerturbNorm_le`, `GameTheory.spectralRadius_one_sub_smul_skew_precond_lt_one_of_norm_sub_le`), and Rayleigh lower bounds for positive definite matrices (`GameTheory.PosDef.rayleigh_lower_bound`).
5. **Non-commuting `Fin 2` witnesses and sharpness counterexamples**: commuting positive-definiteness persistence (`GameTheory.posDef_symPart_one_sub_smul_skew_mul_of_commute`), a non-commuting $2 \times 2$ witness with inexact skew preconditioning (`GameTheory.exists_finTwo_symplecticPrecond_witness`), and a sharpness counterexample (`GameTheory.exists_finTwo_symplecticPrecond_nonPosDef_of_large_tau`) showing loss of positive definiteness for large $\tau$.

**Main definitions**

- `GameTheory.symPart`, `GameTheory.skewPart`: symmetric and antisymmetric parts of a real square matrix.
- `GameTheory.blockSkewMatrix`, `GameTheory.blockSkewFin`: block-skew matrices on `p ⊕ q` and `Fin (m + n)`.

**Main results**

- `GameTheory.symPart_add_skewPart`, `GameTheory.isSymm_symPart`, `GameTheory.transpose_symPart`, `GameTheory.transpose_skewPart`, `GameTheory.symPart_transpose`, `GameTheory.skewPart_transpose`, `GameTheory.symPart_eq_self_iff`, `GameTheory.skewPart_eq_self_iff`, `GameTheory.dotProduct_symPart_mulVec`, `GameTheory.dotProduct_skew_mulVec_self_eq_zero`, `GameTheory.dotProduct_mulVec_eq_symPart`: symmetric/antisymmetric decompositions and quadratic-form identities.
- `GameTheory.transpose_blockSkewMatrix`, `GameTheory.transpose_blockSkewFin`, `GameTheory.l2_opNorm_blockSkewMatrix`, `GameTheory.l2_opNorm_blockSkewFin`: skew-symmetry and exact $\ell^2$ operator norms for block-skew matrices.
- `GameTheory.dotProduct_one_sub_smul_skew_mulVec`, `GameTheory.one_sub_smul_skew_mulVec_eq_zero_iff`, `GameTheory.isUnit_one_sub_smul_skew`, `GameTheory.one_sub_smul_skew_mul_mulVec_eq_zero_iff`, `GameTheory.one_sub_smul_skew_mulVec_add_eq_zero_iff`: invertibility and equilibrium preservation of skew preconditioners $I - \tau K$.
- `GameTheory.symPart_one_sub_smul_skew_mul`, `GameTheory.dotProduct_one_sub_smul_skew_mul_ge`, `GameTheory.l2_opNorm_one_sub_smul_skew_precond_lt_one`, `GameTheory.l2_opNorm_map_complex_le`, `GameTheory.spectralRadius_one_sub_smul_skew_precond_lt_one`, `GameTheory.mul_lt_two_mul_iff_lt_div`, `GameTheory.skewPerturbBound_pos`, `GameTheory.skewPerturbBound_pos_of_norm_pos`, `GameTheory.skewPerturbNorm_le`, `GameTheory.spectralRadius_one_sub_smul_skew_precond_lt_one_of_norm_sub_le`, `GameTheory.PosDef.rayleigh_lower_bound`: skew-preconditioned symmetric-part identity, perturbation coercivity, spectral contraction, and Rayleigh lower bounds.
- `GameTheory.posDef_symPart_one_sub_smul_skew_mul_of_commute`, `GameTheory.exists_finTwo_symplecticPrecond_witness`, `GameTheory.exists_finTwo_symplecticPrecond_nonPosDef_of_large_tau`: commuting persistence, non-commuting $2 \times 2$ witness, and large-$\tau$ indefiniteness counterexample.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Mazumdar, Ratliff & Sastry 2020](https://doi.org/10.1137/18m1231298), *On Gradient-Based Learning in Continuous Games*; [Nemirovski 2004](https://doi.org/10.1137/s1052623403425629), *Prox-Method with Rate of Convergence O(1/t) for Variational Inequalities with Lipschitz Continuous Monotone Operators and Smooth Convex-Concave Saddle Point Problems*; [Fiedler & Pták 1966](https://doi.org/10.1007/bf02166034), *Some generalizations of positive definiteness and monotonicity*


### Monotone Solution-Set Convexity and Tikhonov Regularization

`PaperLib.Optimization.GameTheory.TikhonovRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/TikhonovRegularization.lean) · 46 public theorems · 4 definitions · 1,072 lines

This module extends `PaperLib.Optimization.GameTheory.CoerciveInequality` with Minty convexity of monotone variational inequality solution sets, coercive strongly convex equilibrium selection, Tikhonov regularization and hierarchical convergence, a global $O(\beta)$ convergence rate for interior symmetric positive-semidefinite affine variational inequalities, and concrete sharpness witnesses:

1. **Minty convexity of monotone VI solution sets**: half-space intersection formula and convexity of `viSolSet K F` for continuous monotone operators on convex subsets of real inner product spaces (`viSolSet_eq_inter_minty_of_isMonotoneOperatorOn`, `convex_viSolSet_of_isMonotoneOperatorOn`).
2. **Coercive strongly convex equilibrium selection**: unique global minimizer on nonempty closed convex sets in finite dimensions without differentiability or Lipschitz-gradient hypotheses (`existsUnique_isMinOn_of_closed_strongConvexOn`), specialization to `viSolSet K F` (`existsUnique_isMinOn_viSolSet`), and hierarchical VI bridges (`isMinOn_viSolSet_iff_isVariationalInequalitySol`, `existsUnique_isVariationalInequalitySol_viSolSet_grad`).
3. **Tikhonov regularization and hierarchical convergence**: `tikhonovOperator F G β`, `(β * μ)` strong monotonicity (`isStronglyMonotoneOperatorOn_tikhonovOperator`), monotonicity-canceling inequality (`inner_reg_nonneg_of_tikhonov`), uniform bound `‖xβ - xStar‖ ≤ ‖G xStar‖ / μ` (`norm_sub_le_of_tikhonov`), unique solvability, and convergence as `β → 0⁺` to the unique hierarchical solution (`tendsto_of_isVariationalInequalitySol_tikhonovOperator`, `tendsto_of_isVariationalInequalitySol_tikhonov_grad`).
4. **Global $O(\beta)$ rate for interior symmetric PSD affine VIs**: interior stationarity, positive Rayleigh quotient on `(ker L)ᗮ`, and global linear error bound `‖xβ - xStar‖ ≤ M * β` for all `0 < β` (`exists_norm_tikhonov_sub_le_mul_beta_of_symm_psd`, `exists_norm_tikhonov_sub_le_mul_beta_of_lipschitzOnWith`).
5. **Sharpness witnesses**: `hingeQuad` on `[0, 2] ⊆ ℝ` exhibiting exact `Θ(√β)` convergence at interior `xStar = 1` (`not_exists_lipschitz_rate_tikhonov_hingeQuad`), and `planarDiffOp` with `planarShiftId` on `EuclideanSpace ℝ (Fin 2)` showing spectral sensitivity of the `O(β)` constant (`gt_mul_norm_of_tikhonov_planarDiffOp`).

**Main definitions**

- `GameTheory.tikhonovOperator`: Tikhonov-regularized operator `x ↦ F x + β • G x`.
- `GameTheory.hingeQuad`: degenerate $C^1$ monotone scalar operator `x ↦ (max 0 (x - 1)) ^ 2`.
- `GameTheory.planarDiffOp`, `GameTheory.planarShiftId`: symmetric PSD difference operator and shifted identity regularizer on `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- `GameTheory.viSolSet_eq_inter_minty_of_isMonotoneOperatorOn`, `GameTheory.convex_viSolSet_of_isMonotoneOperatorOn`: Minty intersection formula and convexity of monotone VI solution sets.
- `GameTheory.existsUnique_isMinOn_of_closed_strongConvexOn`, `GameTheory.existsUnique_isMinOn_viSolSet`, `GameTheory.mem_viSolSet_and_isMinOn_iff_isVariationalInequalitySol`, `GameTheory.isMinOn_viSolSet_iff_isVariationalInequalitySol`, `GameTheory.existsUnique_isVariationalInequalitySol_viSolSet_grad`: coercive strongly convex selection and first-order hierarchical VI characterization.
- `GameTheory.isStronglyMonotoneOperatorOn_tikhonovOperator`, `GameTheory.inner_reg_nonneg_of_tikhonov`, `GameTheory.norm_sub_le_of_tikhonov`, `GameTheory.existsUnique_isVariationalInequalitySol_tikhonovOperator`, `GameTheory.existsUnique_isVariationalInequalitySol_viSolSet`, `GameTheory.tendsto_of_isVariationalInequalitySol_tikhonovOperator`, `GameTheory.tendsto_of_isVariationalInequalitySol_tikhonov_grad`, `GameTheory.existsUnique_isMinOn_viSolSet_and_tendsto_tikhonov_grad`: Tikhonov regularization solvability, uniform trajectory bound, and convergence as `β → 0⁺`.
- `GameTheory.apply_eq_zero_of_isVariationalInequalitySol_of_ball_subset`, `GameTheory.isMonotoneOperatorOn_affine_of_psd`, `GameTheory.exists_pos_rayleigh_orthogonal_ker_of_symm_psd`, `GameTheory.exists_norm_tikhonov_sub_le_mul_beta_of_symm_psd`, `GameTheory.exists_norm_tikhonov_sub_le_mul_beta_of_lipschitzOnWith`: positive Rayleigh quotient on `(ker L)ᗮ` and global $O(\beta)$ error bound for interior symmetric PSD affine VIs.
- `GameTheory.sqrt_div_two_le_sub_one_of_tikhonov_hingeQuad`, `GameTheory.not_exists_lipschitz_rate_tikhonov_hingeQuad`, `GameTheory.gt_mul_norm_of_tikhonov_planarDiffOp`: rate and spectral-constant sharpness witnesses.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Golub, Hansen & O'Leary 1999](https://doi.org/10.1137/s0895479897326432), *Tikhonov Regularization and Total Least Squares*; [Lions & Stampacchia 1967](https://doi.org/10.1002/cpa.3160200302), *Variational inequalities*; [Hartman & Stampacchia 1966](https://doi.org/10.1007/bf02392210), *On some non-linear elliptic differential-functional equations*


### Topkis's Monotonicity Theorem, Extremal Nash Equilibria, and Best-Response Convergence

`PaperLib.Optimization.GameTheory.Topkis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/Topkis.lean) · 31 public theorems · 7 definitions · 856 lines

Flags: 2 formalization caveats

This module develops the core equilibrium and algorithmic theory of supermodular strategic-form games under standard Lean axioms:

- **Topkis's monotonicity theorem**: lattice comparative statics for constrained best responses (`IsBestResponseOn.inf_mem_and_sup_mem`), sublattice closure of individual best-response sets (`IsBestResponseOn.inf_mem_of_same`, `IsBestResponseOn.sup_mem_of_same`), and monotonicity of single-valued best-response selections (`IsSupermodularGameOn.le_of_isBestResponseOn_of_unique`, `IsSupermodularGameOn.bestResponse_mono_of_unique`).
- **Topkis–Tarski existence and extremal Nash equilibria**: existence, closedness, and extremal selections of best responses on compact real boxes (`leastBestResponse`, `greatestBestResponse`, `isLeast_leastBestResponse_Icc`, `isGreatest_greatestBestResponse_Icc`, `monotoneOn_leastBestResponse_Icc`, `monotoneOn_greatestBestResponse_Icc`), and application of Knaster–Tarski's fixed-point theorem (`OrderHom.lfp`, `OrderHom.gfp`) on $\prod_i [a_i, b_i]$ to construct the least and greatest pure Nash equilibria $x_* \le x^*$ bounding all pure Nash equilibria (`IsSupermodularGameOn.exists_least_greatest_isNashEquilibriumOn_Icc`, `IsSupermodularGameOn.exists_isNashEquilibriumOn_Icc`).
- **Monotone convergence of best-response dynamics**: closed-graph continuity of constrained best responses (`isBestResponseOn_of_tendsto`) and monotone convergence from the bottom corner $a$ and top corner $b$ to pure Nash equilibria for both simultaneous best-response iteration (`simultaneousBRSeq`, `IsSupermodularGameOn.tendsto_simultaneousBR_of_unique`, `IsSupermodularGameOn.tendsto_simultaneousBR_top_of_unique`) and two-player alternating Gauss–Seidel best-response iteration (`alternatingBRStep`, `alternatingBRSeq`, `IsSupermodularGameOn.tendsto_alternatingBR_of_unique`, `IsSupermodularGameOn.tendsto_alternatingBR_top_of_unique`).
- **Damped coordination witness**: a concrete two-player game on $[0, 1]^2$ with unique best responses (`dampedCoordinationPayoff`, `dampedCoordinationBR`) instantiating extremal Nash equilibria and monotone best-response convergence.

**Main definitions**

- `GameTheory.leastBestResponse`, `GameTheory.greatestBestResponse`: extremal constrained best-response selections on real strategy sets.
- `GameTheory.simultaneousBRSeq`, `GameTheory.alternatingBRStep`, `GameTheory.alternatingBRSeq`: simultaneous and two-player alternating Gauss–Seidel best-response dynamics.
- `GameTheory.dampedCoordinationPayoff`, `GameTheory.dampedCoordinationBR`: concrete two-player damped quadratic coordination game and its unique best-response operator.

**Main results**

- `GameTheory.IsBestResponseOn.inf_mem_and_sup_mem`, `GameTheory.IsBestResponseOn.inf_mem_of_same`, `GameTheory.IsBestResponseOn.sup_mem_of_same`, `GameTheory.IsSupermodularGameOn.le_of_isBestResponseOn_of_unique`, `GameTheory.IsSupermodularGameOn.bestResponse_mono_of_unique`: Topkis's monotonicity theorem and sublattice structure of best responses.
- `GameTheory.isLeast_leastBestResponse_Icc`, `GameTheory.isGreatest_greatestBestResponse_Icc`, `GameTheory.monotoneOn_leastBestResponse_Icc`, `GameTheory.monotoneOn_greatestBestResponse_Icc`: extremal best-response selections and monotonicity on compact real boxes.
- `GameTheory.IsSupermodularGameOn.exists_least_greatest_isNashEquilibriumOn_Icc`, `GameTheory.IsSupermodularGameOn.exists_isNashEquilibriumOn_Icc`: Topkis–Tarski existence of least and greatest pure Nash equilibria.
- `GameTheory.isBestResponseOn_of_tendsto`, `GameTheory.IsSupermodularGameOn.tendsto_simultaneousBR_of_unique`, `GameTheory.IsSupermodularGameOn.tendsto_simultaneousBR_top_of_unique`, `GameTheory.IsSupermodularGameOn.tendsto_alternatingBR_of_unique`, `GameTheory.IsSupermodularGameOn.tendsto_alternatingBR_top_of_unique`: closed-graph continuity and monotone convergence of simultaneous and alternating best-response dynamics.
- `GameTheory.isSupermodularGameOn_dampedCoordinationPayoff`, `GameTheory.isBestResponseOn_dampedCoordinationBR`, `GameTheory.eq_dampedCoordinationBR_of_isBestResponseOn`, `GameTheory.tendsto_simultaneousBR_dampedCoordinationPayoff`: supermodularity, unique best responses, and convergence for the damped coordination game.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Border 1985](https://doi.org/10.1017/cbo9780511625756), *Fixed Point Theorems with Applications to Economics and Game Theory*; [Topkis 1979](https://doi.org/10.1137/0317054), *Equilibrium Points in Nonzero-Sum n -Person Submodular Games*; [Milgrom & Roberts 1990](https://doi.org/10.2307/2938316), *Rationalizability, Learning, and Equilibrium in Games with Strategic Complementarities*


### Hilbert Metric Projections and Hartman–Stampacchia–Lions Variational Inequalities

`PaperLib.Optimization.GameTheory.VariationalInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/VariationalInequality.lean) · 49 public theorems · 6 definitions · 763 lines

This module develops metric projections onto complete convex sets in real inner product spaces and the existence, uniqueness, compactness, and fixed-point theory of Stampacchia variational inequalities:

1. **Hilbert metric projection onto complete convex sets**: for any nonempty complete convex subset `K` of a real inner product space `E`, `GameTheory.hilbertProjection` selects the unique distance-minimizing point in `K`, characterized by the obtuse-angle variational inequality `inner ℝ (z - p) (y - p) ≤ 0` for all `y ∈ K`, and satisfies idempotence, firm non-expansiveness, `1`-Lipschitz continuity, and continuity.
2. **Variational inequalities and operator monotonicity**: Stampacchia variational inequality solutions (`GameTheory.IsVariationalInequalitySol`), monotone, strictly monotone, and `α`-strongly monotone operators on subsets (`GameTheory.IsMonotoneOperatorOn`, `GameTheory.IsStrictlyMonotoneOperatorOn`, `GameTheory.IsStronglyMonotoneOperatorOn`), the projected-gradient fixed-point reformulation `hilbertProjection K _ _ _ (x - γ • G x) = x` for `0 < γ`, and Minty's dual variational inequality characterization for continuous monotone operators on convex sets.
3. **Hartman–Stampacchia and Lions–Stampacchia theorems**: existence of variational inequality solutions for continuous operators on nonempty compact convex subsets of finite-dimensional real inner product spaces via Brouwer's fixed-point theorem (`TauCeti.brouwerFixedPoint_compactConvex`), compactness of the solution set on compact domains, uniqueness under strict monotonicity, strict contraction of the forward-backward operator at step size `α / L ^ 2`, and unique existence on arbitrary nonempty complete convex sets for strongly monotone Lipschitz operators via the Banach contraction mapping theorem.
4. **Nontrivial separation witnesses**: concrete positive and negative witnesses on `EuclideanSpace ℝ (Fin 2)` and `ℝ` separating monotone and `1`-Lipschitz operators from strictly and strongly monotone operators via the planar rotation `(x₀, x₁) ↦ (-x₁, x₀)`, demonstrating failure of existence for monotone `0`-Lipschitz constant drift `-1` on unbounded `ℝ` (and unit drift on `EuclideanSpace ℝ (Fin 2)`), and characterizing the exact three-point solution set `{-1, 0, 1}` of the continuous non-monotone map `x ↦ -x` on `[-1, 1]`.

**Main declarations**

- `GameTheory.hilbertProjection`, `GameTheory.hilbertProjection_def`, `GameTheory.hilbertProjection_mem`, `GameTheory.norm_sub_hilbertProjection_eq_iInf`, `GameTheory.inner_hilbertProjection_le_zero`, `GameTheory.eq_hilbertProjection_iff`, `GameTheory.hilbertProjection_eq_self`, `GameTheory.hilbertProjection_idem`, `GameTheory.norm_hilbertProjection_sub_sq_le_inner`, `GameTheory.lipschitzWith_one_hilbertProjection`, `GameTheory.continuous_hilbertProjection`: metric projection onto nonempty complete convex sets and its analytic properties.
- `GameTheory.IsVariationalInequalitySol`, `GameTheory.isVariationalInequalitySol_def`, `GameTheory.isVariationalInequalitySol_iff`, `GameTheory.IsVariationalInequalitySol.mem`, `GameTheory.IsVariationalInequalitySol.inner_nonneg`, `GameTheory.IsMonotoneOperatorOn`, `GameTheory.isMonotoneOperatorOn_def`, `GameTheory.isMonotoneOperatorOn_iff`, `GameTheory.IsStrictlyMonotoneOperatorOn`, `GameTheory.isStrictlyMonotoneOperatorOn_def`, `GameTheory.isStrictlyMonotoneOperatorOn_iff`, `GameTheory.IsStrictlyMonotoneOperatorOn.isMonotoneOperatorOn`, `GameTheory.IsStronglyMonotoneOperatorOn`, `GameTheory.isStronglyMonotoneOperatorOn_def`, `GameTheory.isStronglyMonotoneOperatorOn_iff`, `GameTheory.IsStronglyMonotoneOperatorOn.isStrictlyMonotoneOperatorOn`, `GameTheory.IsStronglyMonotoneOperatorOn.isMonotoneOperatorOn`, `GameTheory.isVariationalInequalitySol_iff_hilbertProjection_eq`, `GameTheory.isVariationalInequalitySol_iff_minty`: variational inequality solutions, operator monotonicity hierarchy, projected fixed-point equivalence, and Minty's lemma.
- `GameTheory.exists_isVariationalInequalitySol_of_compact_convex`, `GameTheory.isCompact_setOf_isVariationalInequalitySol`, `GameTheory.eq_of_isVariationalInequalitySol_of_isStrictlyMonotoneOperatorOn`, `GameTheory.norm_hilbertProjection_sub_smul_le`, `GameTheory.existsUnique_isVariationalInequalitySol_of_stronglyMonotone`: Hartman–Stampacchia existence, solution-set compactness, strict-monotonicity uniqueness, and Lions–Stampacchia contraction unique existence.
- `GameTheory.planarSkew`, `GameTheory.planarSkew_def`, `GameTheory.planarSkew_apply_zero`, `GameTheory.planarSkew_apply_one`, `GameTheory.norm_planarSkew`, `GameTheory.lipschitzWith_one_planarSkew`, `GameTheory.lipschitzOnWith_one_planarSkew`, `GameTheory.isMonotoneOperatorOn_planarSkew`, `GameTheory.not_isStrictlyMonotoneOperatorOn_closedBall_planarSkew`, `GameTheory.not_isStronglyMonotoneOperatorOn_closedBall_planarSkew`, `GameTheory.isVariationalInequalitySol_closedBall_planarSkew_iff`, `GameTheory.isStronglyMonotoneOperatorOn_id`, `GameTheory.isStrictlyMonotoneOperatorOn_id`, `GameTheory.isMonotoneOperatorOn_univ_const_neg_one`, `GameTheory.lipschitzWith_zero_const_neg_one`, `GameTheory.not_exists_isVariationalInequalitySol_real_univ_const_neg_one`, `GameTheory.not_exists_isVariationalInequalitySol_univ_const`, `GameTheory.not_isMonotoneOperatorOn_Icc_neg`, `GameTheory.isVariationalInequalitySol_Icc_neg_iff`, `GameTheory.exists_ne_isVariationalInequalitySol_closedBall_neg`: nontrivial separation and sharpness witnesses on `EuclideanSpace ℝ (Fin 2)` and `ℝ`.

**Sources**: [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Hartman & Stampacchia 1966](https://doi.org/10.1007/bf02392210), *On some non-linear elliptic differential-functional equations*; [Lions & Stampacchia 1967](https://doi.org/10.1002/cpa.3160200302), *Variational inequalities*


### Vickrey's Second-Price Auction and Clarke-Pivot VCG Reduction

`PaperLib.Optimization.GameTheory.VickreyAuction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/VickreyAuction.lean) · 18 public theorems · 2 definitions · 291 lines

This module develops Vickrey's (1961) classical single-item second-price sealed-bid auction over a finite nonempty linearly ordered bidder set $\iota$ and proves its equivalence with the general Vickrey–Clarke–Groves Clarke pivot mechanism (Clarke 1971; Groves 1973). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MechanismDesign.vickreyPay`: Vickrey second-price payment rule.
- `MechanismDesign.singleItemWelfareAlloc`: utilitarian welfare-maximizing single-item allocation rule induced by deterministic `MechanismDesign.highestBidder` tie-breaking.

**Main results**

- `MechanismDesign.vickreyPay_nonneg_of_nonneg`: payment nonnegativity against nonnegative rival bids.
- `MechanismDesign.singleItemUtility_vickrey_le_max`, `MechanismDesign.singleItemUtility_vickrey_truthful_eq_max`, `MechanismDesign.singleItemUtility_vickrey_truthful_nonneg`, `MechanismDesign.singleItemUtility_vickrey_truthful_le_of_nonneg`: indirect utility bounds and ex-post individual rationality under `vickreyPay`.
- `MechanismDesign.isDominantBid_vickrey`, `MechanismDesign.isDominantBidOn_vickrey_Ici`, `MechanismDesign.isSingleItemDSIC_vickrey`, `MechanismDesign.isSingleItemDSICOn_vickrey_Ici`: Vickrey's dominant-strategy truthfulness theorem on $\mathbb{R}$ and on $[0, \infty)$.
- `MechanismDesign.maximizesWelfare_singleItemWelfareAlloc`, `MechanismDesign.singleItemWelfareAlloc_singleItemProfile`, `MechanismDesign.clarkePayment_singleItemProfile_eq_vickreyPay`, `MechanismDesign.quasilinearUtility_clarkePayment_singleItemProfile`: Clarke-pivot VCG reduction to the Vickrey second-price auction.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Myerson 1981](https://doi.org/10.1287/moor.6.1.58), *Optimal Auction Design*; [Groves 1973](https://doi.org/10.2307/1914085), *Incentives in Teams*


### Vickrey–Clarke–Groves Mechanisms and Clarke Pivot Auctions

`PaperLib.Optimization.GameTheory.VickreyClarkeGroves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/VickreyClarkeGroves.lean) · 59 public theorems · 17 definitions · 921 lines

Foundational mechanism-design infrastructure for quasi-linear Vickrey–Clarke–Groves (VCG) mechanisms with Clarke pivot transfers and reverse procurement auction specializations. All results are proved under standard Lean axioms:

1. **General VCG mechanisms (`Optimization.VCGMechanism`)**: finite agent set `I`, finite feasible outcome set `feasible : Finset α`, principal valuation `principalVal : α → ℝ`, private agent type spaces `TypeSpace : I → Type*`, valuations `agentVal`, and nonempty agent-independent outside-option sets `outsideFeasible i ⊆ feasible` on which agent `i` has zero valuation.
2. **Social welfare and efficient allocations**: real-valued `Optimization.socialWelfare`, `WithBot ℝ`-valued `Optimization.extendedSocialWelfare`, efficiency predicate `Optimization.IsWelfareMaximizing`, and canonical welfare-maximizing allocation rule `Optimization.canonicalAlloc`.
3. **Clarke pivot transfers and fundamental VCG theorems**: counterfactual welfare `Optimization.counterfactualWelfare`, Clarke pivot transfer `Optimization.clarkeTransfer`, quasi-linear agent utility `Optimization.agentUtility`, dominant-strategy incentive compatibility (`Optimization.IsWelfareMaximizing.dsic`), allocative efficiency (`Optimization.IsWelfareMaximizing.allocativeEfficiency` and `Optimization.IsWelfareMaximizing.extendedSocialWelfare_le`), and individual rationality (`Optimization.IsWelfareMaximizing.individualRationality`).
4. **Reverse procurement auction specialization (`Optimization.ReverseProcurementVCG`)**: item partition `Optimization.sellerItems` across sellers `I`, normalized bundle costs, embedding `Optimization.ReverseProcurementVCG.toVCGMechanism`, procurement payment rule `Optimization.ReverseProcurementVCG.procurementPayment`, exact identification with the Clarke pivot transfer (`Optimization.ReverseProcurementVCG.procurementPayment_eq_clarkeTransfer`), DSIC, efficiency, individual rationality, non-negative information rent, and a concrete two-seller witness (`Optimization.twoSellerProcurementWitness`).

**Main definitions**

- `Optimization.VCGMechanism`, `Optimization.TypeProfile`, `Optimization.socialWelfare`, `Optimization.extendedSocialWelfare`, `Optimization.IsWelfareMaximizing`, `Optimization.canonicalAlloc`.
- `Optimization.counterfactualWelfare`, `Optimization.clarkeTransfer`, `Optimization.agentUtility`.
- `Optimization.sellerItems`, `Optimization.ReverseProcurementVCG`, `Optimization.ReverseProcurementVCG.sellerItems`, `Optimization.ReverseProcurementVCG.toVCGMechanism`, `Optimization.ReverseProcurementVCG.procurementPayment`.
- `Optimization.twoSellerProcurementWitness`, `Optimization.twoSellerCostProfile`.

**Main results**

- `Optimization.feasible_nonempty`, `Optimization.isWelfareMaximizing_canonicalAlloc`, `Optimization.counterfactualWelfare_spec`, `Optimization.counterfactualWelfare_update`, `Optimization.clarkeTransfer_eq_welfare_sub`, `Optimization.agentUtility_eq_mixedWelfare_sub`.
- `Optimization.IsWelfareMaximizing.dsic`, `Optimization.IsWelfareMaximizing.allocativeEfficiency`, `Optimization.IsWelfareMaximizing.extendedSocialWelfare_le`, `Optimization.IsWelfareMaximizing.individualRationality`, `Optimization.IsWelfareMaximizing.individualRationality_self`, `Optimization.canonicalAlloc_dsic`, `Optimization.canonicalAlloc_allocativeEfficiency`, `Optimization.canonicalAlloc_extendedSocialWelfare_le`, `Optimization.canonicalAlloc_individualRationality`, `Optimization.canonicalAlloc_individualRationality_self`.
- `Optimization.ReverseProcurementVCG.procurementPayment_eq_clarkeTransfer`, `Optimization.ReverseProcurementVCG.procurement_dsic`, `Optimization.ReverseProcurementVCG.procurement_allocativeEfficiency`, `Optimization.ReverseProcurementVCG.procurement_individualRationality`, `Optimization.ReverseProcurementVCG.procurement_individualRationality_self`, `Optimization.ReverseProcurementVCG.procurement_informationRent_nonneg`, `Optimization.ReverseProcurementVCG.procurement_reportedCost_le_payment`, `Optimization.ReverseProcurementVCG.procurementPayment_nonneg`.
- `Optimization.twoSellerProcurementWitness_alloc_eq`, `Optimization.twoSellerProcurementWitness_positive_informationRent`, `Optimization.twoSellerProcurementWitness_payment_eq`, `Optimization.twoSellerProcurementWitness_cost_lt_payment`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Dantzig 1963](https://doi.org/10.1515/9781400884179), *Linear Programming and Extensions*; [Groves 1973](https://doi.org/10.2307/1914085), *Incentives in Teams*; [Green & Laffont 1977](https://doi.org/10.2307/1911219), *Characterization of Satisfactory Mechanisms for the Revelation of Preferences for Public Goods*


### The von Neumann–Morgenstern Expected Utility Theorem on Convex Spaces

`PaperLib.Optimization.GameTheory.VonNeumannMorgenstern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/VonNeumannMorgenstern.lean) · 26 public theorems · 9 definitions · 984 lines

This module formalizes the von Neumann–Morgenstern (and Herstein–Milnor) expected utility representation theorem and strategic equivalence up to positive affine transformation on arbitrary real convex spaces (`Convexity.ConvexSpace ℝ M`), together with the finite-support lottery specialization on `Convexity.StdSimplex ℝ X`.

**Main declarations**

- `GameTheory.IsIndependentPref`, `GameTheory.IsContinuousPref`, `GameTheory.IsVNMPreference`: the independence (substitution) axiom, the Archimedean continuity axiom, and the full von Neumann–Morgenstern preference axioms on a real convex space.
- `GameTheory.StrategicallyEquivalent`, `GameTheory.strategicallyEquivalent_iff_exists_pos_affine`: strategic equivalence of real-valued utility functions and its characterization by positive affine transformations for affine utilities.
- `GameTheory.isAffineMap_iff_map_convexCombPair`, `GameTheory.isAffineMap_stdSimplex_iff_eq_iConvexComb`: equivalence between full `Convexity.IsAffineMap ℝ`, binary mixture affinity, and expected-utility representation on `Convexity.StdSimplex ℝ X`.
- `GameTheory.isVNMPreference_of_representsPreference_of_isAffineMap`, `GameTheory.exists_utility_of_isVNMPreference`, `GameTheory.vnm_utility_theorem`, `GameTheory.vnm_utility_theorem_expect`, `GameTheory.vnm_utility_unique_pos_affine`: existence, expected-utility form, and positive-affine uniqueness of von Neumann–Morgenstern utility representations.
- `GameTheory.exists_nontrivial_isVNMPreference`, `GameTheory.exists_isPreferenceRel_not_isIndependentPref`: non-vacuity and sharpness witnesses on `Convexity.StdSimplex ℝ (Fin 2)`.

**Sources**: [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Herstein & Milnor 1953](https://doi.org/10.2307/1905540), *An Axiomatic Approach to Measurable Utility*; [von Neumann 1928](https://doi.org/10.1007/bf01448847), *Zur Theorie der Gesellschaftsspiele*


### Multiplicative Weights, Freund–Schapire Regret Bounds, and Matrix Game Perturbation

`PaperLib.Optimization.GameTheory.WeightedMajority` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/WeightedMajority.lean) · 25 public theorems · 7 definitions · 486 lines

Flags: 2 formalization caveats

This module formalizes finite standard-simplex constructors (`GameTheory.mkStdSimplex`, `GameTheory.normalizeWeights`, `GameTheory.empiricalStrategy`), the Freund–Schapire Weighted Majority Algorithm (`GameTheory.wmaWeightSeq`, `GameTheory.wmaStrategy`, `GameTheory.wmaBeta`, `GameTheory.wmaRegretBound`, `GameTheory.wma_cumulative_loss_le_general`, `GameTheory.wma_cumulative_loss_le`), and entrywise monotonicity, $\ell_\infty$ perturbation stability, and positive scaling invariance for two-player zero-sum matrix games (`GameTheory.matrixBilinearPayoff_mono`, `GameTheory.maximinValue_matrixBilinearPayoff_mono`, `GameTheory.maximinValue_matrixBilinearPayoff_le_add_of_entrywise_le`, `GameTheory.abs_maximinValue_matrixBilinearPayoff_sub_le_of_entrywise_le`, `GameTheory.matrixBilinearPayoff_smul`, `GameTheory.isSaddlePointOn_matrixBilinearPayoff_smul`, `GameTheory.maximinValue_matrixBilinearPayoff_smul`).

**Public declarations** (extracted from source; the module docstring lists none)

`mkStdSimplex`, `mkStdSimplex_def`, `weights_mkStdSimplex_apply`, `normalizeWeights`, `normalizeWeights_def`, `weights_normalizeWeights_apply`, `empiricalStrategy`, `empiricalStrategy_def`, `weights_empiricalStrategy_apply`, `wmaBeta`, `wmaBeta_def`, `wmaBeta_pos`, `wmaRegretBound`, `wmaRegretBound_def`, `wmaWeightSeq`, `wmaWeightSeq_zero`, `wmaWeightSeq_succ`, `wmaWeightSeq_eq_inv_card_mul_rpow`, `wmaWeightSeq_pos`, `sum_wmaWeightSeq_zero`, `wmaStrategy`, `wmaStrategy_def`, `weights_wmaStrategy_apply`, `wma_cumulative_loss_le_general`, `wma_cumulative_loss_le`, `matrixBilinearPayoff_mono`, `maximinValue_matrixBilinearPayoff_mono`, `maximinValue_matrixBilinearPayoff_le_add_of_entrywise_le`, `abs_maximinValue_matrixBilinearPayoff_sub_le_of_entrywise_le`, `matrixBilinearPayoff_smul`, `isSaddlePointOn_matrixBilinearPayoff_smul`, `maximinValue_matrixBilinearPayoff_smul`

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Arora, Hazan & Kale 2005](https://doi.org/10.1109/sfcs.2005.35), *Fast algorithms for approximate semidefinite programming using the multiplicative weights update method*; [Hart & Mas-Colell 2000](https://doi.org/10.1111/1468-0262.00153), *A Simple Adaptive Procedure Leading to Correlated Equilibrium*; [von Neumann 1928](https://doi.org/10.1007/bf01448847), *Zur Theorie der Gesellschaftsspiele*


### Weighted Voting Games, Multi-Quota Systems, and Banzhaf Power Indices

`PaperLib.Optimization.GameTheory.WeightedVoting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/WeightedVoting.lean) · 180 public theorems · 29 definitions · 1,377 lines

Flags: 4 formalization caveats

This module defines single-quota (`WeightedVotingGame`) and multi-quota (`MultiWeightedVotingGame`) weighted voting games over arbitrary player index types `ι`, together with coalition weights (`coalitionWeight`), winning coalitions (`IsWinning`), critical players (`IsCritical`, formulated without `[DecidableEq ι]`, alongside `isCritical_iff_erase`), critical coalition finsets and counts (`criticalCoalitions`, `criticalCount`, `totalCriticalCount`), absolute and normalized Banzhaf power indices (`absBanzhafIndex`, `normBanzhafIndex`), `Equiv` reindexing (`reindex`), the `k = 1` equivalence (`WeightedVotingGame.equivMulti`), uniform and coordinatewise positive scaling invariance (`scale`, `scaleVec`), dummy-player vanishing, bounds, exact identification with cooperative-game `GameTheory.Coalition.banzhafValue`, and canonical benchmark witnesses (`majorityThreeGame`, `dictatorGame`, `dualQuotaThreeGame`).

**Main declarations**

- `GameTheory.WeightedVotingGame`, `GameTheory.MultiWeightedVotingGame`: single-quota and `k`-quota weighted voting game structures.
- `GameTheory.WeightedVotingGame.coalitionWeight`, `GameTheory.WeightedVotingGame.IsWinning`, `GameTheory.WeightedVotingGame.IsCritical`, `GameTheory.WeightedVotingGame.isCritical_iff_erase`, `GameTheory.WeightedVotingGame.criticalCoalitions`, `GameTheory.WeightedVotingGame.criticalCount`, `GameTheory.WeightedVotingGame.totalCriticalCount`, `GameTheory.WeightedVotingGame.absBanzhafIndex`, `GameTheory.WeightedVotingGame.normBanzhafIndex`: single-quota Banzhaf power index API.
- `GameTheory.MultiWeightedVotingGame.coalitionWeight`, `GameTheory.MultiWeightedVotingGame.IsWinning`, `GameTheory.MultiWeightedVotingGame.IsCritical`, `GameTheory.MultiWeightedVotingGame.isCritical_iff_erase`, `GameTheory.MultiWeightedVotingGame.criticalCoalitions`, `GameTheory.MultiWeightedVotingGame.criticalCount`, `GameTheory.MultiWeightedVotingGame.totalCriticalCount`, `GameTheory.MultiWeightedVotingGame.absBanzhafIndex`, `GameTheory.MultiWeightedVotingGame.normBanzhafIndex`: multi-quota Banzhaf power index API.
- `GameTheory.WeightedVotingGame.reindex`, `GameTheory.MultiWeightedVotingGame.reindex`, `GameTheory.WeightedVotingGame.toMulti`, `GameTheory.MultiWeightedVotingGame.toSingle`, `GameTheory.WeightedVotingGame.equivMulti`, `GameTheory.WeightedVotingGame.scale`, `GameTheory.MultiWeightedVotingGame.scaleVec`, `GameTheory.MultiWeightedVotingGame.scale`: reindexing, `k = 1` equivalence, and scaling invariance.
- `GameTheory.WeightedVotingGame.absBanzhafIndex_eq_coalitionBanzhafValue`, `GameTheory.MultiWeightedVotingGame.absBanzhafIndex_eq_coalitionBanzhafValue`: identification with `GameTheory.Coalition.banzhafValue` on characteristic functions of nonnegative-weight games.
- `GameTheory.majorityThreeGame`, `GameTheory.dictatorGame`, `GameTheory.dualQuotaThreeGame`, `GameTheory.totalCriticalCount_zero_witness`: benchmark and sharpness witnesses.

**Sources**: [Roth 1988](https://doi.org/10.1017/cbo9780511528446), *The Shapley Value*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Dubey & Shapley 1979](https://doi.org/10.1287/moor.4.2.99), *Mathematical Properties of the Banzhaf Power Index*; [Owen 1975](https://doi.org/10.1002/nav.3800220409), *Multilinear extensions and the banzhaf value*; [Laruelle & Valenciano 2001](https://doi.org/10.1287/moor.26.1.89.10589), *Shapley-Shubik and Banzhaf Indices Revisited*


### Well-Supported Approximate Nash Equilibria, Simplex Moments, and DGP Pruning

`PaperLib.Optimization.GameTheory.WellSupportedNash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/WellSupportedNash.lean) · 40 public theorems · 10 definitions · 837 lines

This module builds on `CslibFrontier.GameTheory.Strategic.ApproxNash` and `CslibFrontier.GameTheory.Strategic.Payoff` to develop well-supported $\varepsilon$-Nash equilibria, finite mixed-strategy moments and variance bounds, multilinear $\ell^1$ payoff stability, and the Daskalakis–Goldberg–Papadimitriou (DGP) pruning construction converting an approximate mixed Nash equilibrium into a well-supported approximate Nash equilibrium.

**Main definitions**

- `PaperLib.GameTheory.IsWellSupportedApproxNash`: well-supported $\varepsilon$-Nash equilibrium of a `Cslib.GameTheory.CostGame`.
- `PaperLib.GameTheory.PayoffGame.IsApproxMixedNash`, `PaperLib.GameTheory.PayoffGame.IsWellSupportedApproxNash`: payoff-maximization counterparts bridged directly to `CostGame`.
- `PaperLib.GameTheory.distExpectation`, `PaperLib.GameTheory.distVariance`: finite expectation and variance with respect to a probability vector `p : α → ℝ`.
- `PaperLib.GameTheory.dgpBestAction`, `PaperLib.GameTheory.dgpPrunedSet`, `PaperLib.GameTheory.dgpPrune`: the DGP strategy-pruning transformation.

**Main results**

- `PaperLib.GameTheory.IsWellSupportedApproxNash.isApproxMixedNash`: every well-supported $\varepsilon$-Nash equilibrium is an $\varepsilon$-approximate mixed Nash equilibrium.
- `PaperLib.GameTheory.distVariance_le_of_mem_Icc`: Popoviciu's variance bound on `[a, b]`.
- `PaperLib.GameTheory.distExpectation_sub_sq`, `PaperLib.GameTheory.prod_sub_sq_expectation`: independent squared-difference and three-variable product expectation factorizations.
- `PaperLib.GameTheory.abs_expectedCost_sub_le`, `PaperLib.GameTheory.abs_deviationCost_sub_le`: multilinear $\ell^1$ stability bounds.
- `PaperLib.GameTheory.isWellSupportedApproxNash_dgpPrune`, `PaperLib.GameTheory.exists_isWellSupportedApproxNash_of_isApproxMixedNash`: DGP pruning theorem yielding a well-supported $O(\sqrt{n M \varepsilon})$-Nash equilibrium.

**Sources**: [Daskalakis, Goldberg & Papadimitriou 2009](https://doi.org/10.1137/070699652), *The complexity of computing a Nash equilibrium*


### Two-Player Zero-Sum Games, Saddle-Point Duality, and von Neumann's Minimax Theorem

`PaperLib.Optimization.GameTheory.ZeroSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GameTheory/ZeroSum.lean) · 53 public theorems · 9 definitions · 940 lines

Flags: 2 formalization caveats

This module develops two-player strictly competitive (zero-sum) strategic games, saddle-point duality, Sion-type compact quasiconvex-quasiconcave minimax theory, and von Neumann's bilinear minimax theorem on standard simplices:

- **Two-player zero-sum strategic games and saddle points**: heterogeneous two-player strategy families (`GameTheory.twoPlayerSpace`), constrained sets (`GameTheory.twoPlayerSet`), action profiles (`GameTheory.twoPlayerProfile`), and zero-sum payoff profiles (`GameTheory.zeroSumPayoff`) where player $0$ minimizes `-f` and player $1$ maximizes `f`. Over any ordered additive abelian group, pure Nash equilibria of `zeroSumPayoff f` coincide with Mathlib's `IsSaddlePointOn` (`GameTheory.isNashEquilibriumOn_zeroSumPayoff_iff_isSaddlePointOn`, `GameTheory.isNashEquilibrium_zeroSumPayoff_iff`), and over any partial order saddle points form a rectangular product with a unique saddle value (`GameTheory.isSaddlePointOn_rectangular_value`, `GameTheory.isSaddlePointOn_value_eq`).
- **Guarded real maximin and minimax values**: lower maximin value (`GameTheory.maximinValue`) and upper minimax value (`GameTheory.minimaxValue`) formulated via `sSup`/`sInf` over explicit set images, the weak minimax inequality $\underline{v} \le \overline{v}$ under explicit nonemptiness and slice-boundedness guards (`GameTheory.maximinValue_le_minimaxValue`), and exact saddle-point value identities (`GameTheory.maximinValue_eq_of_isSaddlePointOn`, `GameTheory.minimaxValue_eq_of_isSaddlePointOn`, `GameTheory.maximinValue_eq_minimaxValue_of_isSaddlePointOn`).
- **Compact quasiconvex-quasiconcave minimax theorem**: on nonempty compact subsets $X \subseteq E_1$ and $Y \subseteq E_2$ of finite-dimensional real normed spaces, any jointly continuous kernel $f : E_1 \to E_2 \to \mathbb{R}$ that is quasiconvex in its first argument and quasiconcave in its second argument admits a saddle point $(a^*, b^*) \in X \times Y$ via `kakutani_fixed_point` (`GameTheory.exists_isSaddlePointOn_of_quasiconvexOn_quasiconcaveOn`, `GameTheory.exists_isSaddlePointOn_and_value_of_quasiconvexOn_quasiconcaveOn`) and strong minimax duality (`GameTheory.maximinValue_eq_and_minimaxValue_eq_of_compact_isSaddlePointOn`, `GameTheory.maximinValue_eq_minimaxValue_of_quasiconvexOn_quasiconcaveOn`).
- **von Neumann's bilinear matrix minimax theorem and pure duality gap**: bilinear expected payoffs on `Convexity.StdSimplex ℝ M × Convexity.StdSimplex ℝ N` (`GameTheory.matrixBilinearPayoff`), saddle-point existence and value link (`GameTheory.exists_isSaddlePointOn_matrixBilinearPayoff`, `GameTheory.maximinValue_eq_matrixBilinearPayoff_of_isSaddlePointOn`, `GameTheory.exists_isSaddlePointOn_and_value_matrixBilinearPayoff`), strong minimax equality (`GameTheory.vonNeumann_minimax`), pure-vertex reductions of inner extrema (`GameTheory.sInf_matrixBilinearPayoff_eq_inf'`, `GameTheory.sSup_matrixBilinearPayoff_eq_sup'`), and the Matching Pennies separation witness (`GameTheory.matchingPenniesMatrix`) linked to `GameTheory.matchingPenniesPayoff` and exhibiting a strict pure-strategy duality gap $-1 < 1$ (`GameTheory.pure_duality_gap_matchingPenniesMatrix`) resolved to mixed value $0$ at `(StdSimplex.barycenter, StdSimplex.barycenter)` alongside `[Nontrivial]` existential witnesses.

**Main declarations**

- `GameTheory.twoPlayerSpace`, `GameTheory.twoPlayerSet`, `GameTheory.twoPlayerProfile`, `GameTheory.zeroSumPayoff`: two-player heterogeneous strategic-form representation of a zero-sum kernel $f$.
- `GameTheory.isNashEquilibriumOn_zeroSumPayoff_iff_isSaddlePointOn`, `GameTheory.isNashEquilibrium_zeroSumPayoff_iff`, `GameTheory.isSaddlePointOn_value_eq`, `GameTheory.isSaddlePointOn_rectangular_value`: equivalence between zero-sum Nash equilibria and `IsSaddlePointOn`, rectangularity, and 4-way saddle-value equality.
- `GameTheory.maximinValue`, `GameTheory.minimaxValue`, `GameTheory.maximinValue_le_minimaxValue`, `GameTheory.maximinValue_eq_of_isSaddlePointOn`, `GameTheory.minimaxValue_eq_of_isSaddlePointOn`, `GameTheory.maximinValue_eq_minimaxValue_of_isSaddlePointOn`: guarded lower and upper game values, weak minimax inequality, and saddle-point value identities.
- `GameTheory.maximinValue_eq_and_minimaxValue_eq_of_compact_isSaddlePointOn`, `GameTheory.exists_isSaddlePointOn_of_quasiconvexOn_quasiconcaveOn`, `GameTheory.exists_isSaddlePointOn_and_value_of_quasiconvexOn_quasiconcaveOn`, `GameTheory.maximinValue_eq_minimaxValue_of_quasiconvexOn_quasiconcaveOn`: Sion-type compact quasiconvex-quasiconcave saddle-point existence, value link, and minimax theorem.
- `GameTheory.matrixBilinearPayoff`, `GameTheory.exists_isSaddlePointOn_matrixBilinearPayoff`, `GameTheory.maximinValue_eq_matrixBilinearPayoff_of_isSaddlePointOn`, `GameTheory.exists_isSaddlePointOn_and_value_matrixBilinearPayoff`, `GameTheory.vonNeumann_minimax`, `GameTheory.sInf_matrixBilinearPayoff_eq_inf'`, `GameTheory.sSup_matrixBilinearPayoff_eq_sup'`: von Neumann's bilinear matrix minimax theorem and pure-strategy vertex reductions on `Convexity.StdSimplex`.
- `GameTheory.matchingPenniesMatrix`, `GameTheory.zeroSumPayoff_matchingPenniesMatrix_eq_matchingPenniesPayoff`, `GameTheory.zeroSumPayoff_matchingPenniesMatrix_twoPlayerProfile`, `GameTheory.pure_duality_gap_matchingPenniesMatrix`, `GameTheory.not_exists_isSaddlePointOn_univ_matchingPenniesMatrix`, `GameTheory.isSaddlePointOn_matchingPenniesMatrix_barycenter`, `GameTheory.maximinValue_matrixBilinearPayoff_matchingPenniesMatrix`, `GameTheory.minimaxValue_matrixBilinearPayoff_matchingPenniesMatrix`: Matching Pennies pure duality gap and mixed barycenter resolution.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [von Neumann 1928](https://doi.org/10.1007/bf01448847), *Zur Theorie der Gesellschaftsspiele*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*


