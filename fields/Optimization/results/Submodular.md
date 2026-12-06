# Submodular

Area `PaperLib.Optimization.Submodular` of DeepMind's PaperLib: 15 modules, 570 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArrowVCGGaleShapley/SocialChoiceMatching` | 53 | Arrow, Gibbard–Satterthwaite, VCG Clarke Pivot, and Gale–Shapley Stable Matching |
| `CorrelationGap/Basic` | 92 | Set Distributions, Concave Closure, Pairwise Independent Extension, and Coverage Functions |
| `CorrelationGap/Duality` | 55 | Modular and Quadratic Upper-Envelope Linear-Programming Duality |
| `CorrelationGap/LowDim` | 63 | Correlation Gap, Pairwise Independent Correlation Gap, and Sharp Low-Dimensional Bounds |
| `CorrelationGap/MultilinearCalculus` | 32 | Multilinear Extension Calculus and Submodular Increment Inequalities |
| `CorrelationGap/UniformMatroid` | 13 | Uniform-Matroid Correlation Gap and Bernoulli Level-Set Bounds |
| `CorrelationGap/UniformMatroidAsymptotics` | 11 | Monotonicity and Stirling Asymptotics of Uniform-Matroid Correlation-Gap Constants |
| `DRSubmodularMultilinear/ContinuousGreedyFrank` | 26 | DR-Submodular Multilinear Geometry, Continuous Greedy, Matroid Pipage, and Frank Separation |
| `LPColRowBasisVertexInterop/VertexBasisBridge` | 40 | Linear-Programming Column-Basis, Row-Basis, and Polyhedral Extreme-Point Bridge |
| `LovaszEdmondsGreedy/LovaszEdmondsBase` | 86 | The Lovász Extension, Edmonds' Base Polytope, and Fujishige's Support Characterization |
| `MatroidPipageRounding` | 13 | Constructive Deterministic Matroid Pipage Rounding |
| `PiecewiseContinuousGreedy` | 3 | Piecewise-Differentiable Continuous Greedy ODE Approximation |
| `PolymatroidInterop/MatroidPolymatroidEquiv` | 28 | Matroid–Polymatroid Equivalences, Base Polytopes, Greedy Optimality, and Lovász Convexity |
| `PolymatroidTightness` | 11 | Polymatroid Tight-Set Uncrossing and Monotone Submodular Tightening |
| `Subsampling` | 44 | Submodular Subsampling, Ordered Marginal Gains, and Linear Set Functions |

### Arrow, Gibbard–Satterthwaite, VCG Clarke Pivot, and Gale–Shapley Stable Matching

`PaperLib.Optimization.Submodular.ArrowVCGGaleShapley.SocialChoiceMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/ArrowVCGGaleShapley/SocialChoiceMatching.lean) · 53 public theorems · 29 definitions · 1,404 lines

Develops four pillars of social choice, mechanism design, and matching markets under standard Lean axioms: (1) Geanakoplos's pivotal-voter proof of **Arrow's Impossibility Theorem**; (2) the **Gibbard–Satterthwaite Theorem** via Reny/Sen lifting; (3) **VCG Clarke Pivot Mechanisms** and welfare-submodular monotonicity; and (4) **Gale–Shapley Deferred Acceptance**, Conway's distributive lattice, proposer strategyproofness, and the **Rural Hospitals Theorem**, plus finite non-vacuity and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`SocialWelfareFunction`, `IsWeakPareto`, `isWeakPareto_def`, `isWeakPareto_iff`, `IsIIA`, `isIIA_def`, `isIIA_iff`, `isIIA_iff_both`, `IsSWFDictatorial`, `isSWFDictatorial_def`, `isSWFDictatorial_iff`, `isSWFDictatorial_iff_rel`, `liftSetToTop`, `liftSetToTop_rel_iff`, `liftSetToTop_pair_comm`, `rel_liftSetToTop_of_subset`, `moveToBottom`, `moveToBottom_rel_iff`, `rel_moveToBottom_of_ne`, `not_moveToBottom_rel`, `moveToBottom_rel_iff_of_ne`, `movePairToTop`, `movePairToTop_rel_iff`, `movePairToTop_fst_rel`, `movePairToTop_snd_rel`, `arrow_impossibility_dictator_geThree`, `gibbardSatterthwaite_strategyproof_dictator`, `gibbardSatterthwaite_of_surjective`, `gibbardSatterthwaite_of_range_geThree`, `vcgClarkePivot_dominantStrategy_indivRational`, `vcgClarkePivot_isExPostIROn_nonneg`, `coalitionWelfare`, `coalitionWelfare_def`, `coalitionWelfare_empty`, `sum_le_coalitionWelfare`, `coalitionWelfare_univ_eq`, `clarkeSurplus`, `clarkeSurplus_def`, `clarkeSurplus_of_notMem`, `clarkeSurplus_nonneg` …

**Literature-linked results**

- *theorem, close match* — Pivotal-voter proof of Arrow's impossibility theorem, Gibbard–Satterthwaite theorem, dominant-strategy incentive compatibility and welfare-submodular revenue monotonicity of VCG Clarke pivot, Gale–Shapley stability, distributive lattice structure, and rural hospitals theorem. (54 declarations; Gibbard 1973; Groves 1973; Roth 1986; McVitie & Wilson 1971)

**Sources**: [Border 1985](https://doi.org/10.1017/cbo9780511625756), *Fixed Point Theorems with Applications to Economics and Game Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gibbard 1973](https://doi.org/10.2307/1914083), *Manipulation of Voting Schemes: A General Result*; [Groves 1973](https://doi.org/10.2307/1914085), *Incentives in Teams*; [Roth 1986](https://doi.org/10.2307/1913160), *On the Allocation of Residents to Rural Hospitals: A General Property of Two-Sided Matching Markets*; [McVitie & Wilson 1971](https://doi.org/10.1145/362619.362631), *The stable marriage problem*; [Sen 1977](https://doi.org/10.2307/1913287), *Social Choice Theory: A Re-Examination*


### Set Distributions, Concave Closure, Pairwise Independent Extension, and Coverage Functions

`PaperLib.Optimization.Submodular.CorrelationGap.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/CorrelationGap/Basic.lean) · 92 public theorems · 13 definitions · 1,200 lines

This module develops the set-distribution polyhedra, continuous set-function extensions, and weighted coverage functions underlying correlation gap theory on finite ground sets:

- **Expectations and moments**: linear expectation `setExpectation`, unary marginals `marginalProb`, and binary co-occurrence weights `pairProb` defined on `Finset E → ℝ` without requiring `[DecidableEq E]`, with continuity, monotonicity, and `[DecidableEq E]` sum rewrites.
- **Distribution polytopes**: `marginalDistSet` and `pairwiseIndepDistSet`, linear-order symmetry reduction `mem_pairwiseIndepDistSet_iff_lt`, and measure-theoretic characterizations via `Pairwise` `ProbabilityTheory.IndepFun` and `ProbabilityTheory.IsTuplewiseIndepFun 2` of `memIndicator` under `hθ.toPMF.toMeasure`.
- **Product Bernoulli distribution and geometry**: `indepProdDist`, unconditional normalization and marginal identities, nonemptiness criteria `∀ i, x i ∈ Set.Icc 0 1`, convexity, and compactness.
- **Continuous extensions**: `multilinearExt`, `pairwiseIndepExt`, and `concaveClosure`, compact attainment (`IsGreatest`), sandwich inequalities, concavity of `concaveClosure f` on $[0, 1]^E$, $\{0, 1\}$-indicator agreement, invariance under equivalences and zero-padded embeddings, and zero/positivity equivalence for nonnegative monotone submodular set functions.
- **Coverage functions**: `weightedCoverageFn` and `coverageFn`, monotonicity, submodularity, and polymatroid rank structure (`IsPolymatroidFn`).

**Main declarations**

- `PaperLib.Optimization.setExpectation`, `PaperLib.Optimization.marginalProb`, `PaperLib.Optimization.pairProb`
- `PaperLib.Optimization.marginalDistSet`, `PaperLib.Optimization.pairwiseIndepDistSet`, `PaperLib.Optimization.memIndicator`, `PaperLib.Optimization.mem_pairwiseIndepDistSet_iff_pairwise_indepFun`, `PaperLib.Optimization.mem_pairwiseIndepDistSet_iff_isTuplewiseIndepFun_two`
- `PaperLib.Optimization.indepProdDist`, `PaperLib.Optimization.marginalDistSet_nonempty_iff`, `PaperLib.Optimization.pairwiseIndepDistSet_nonempty_iff`, `PaperLib.Optimization.convex_marginalDistSet`, `PaperLib.Optimization.convex_pairwiseIndepDistSet`, `PaperLib.Optimization.isCompact_marginalDistSet`, `PaperLib.Optimization.isCompact_pairwiseIndepDistSet`
- `PaperLib.Optimization.multilinearExt`, `PaperLib.Optimization.concaveClosure`, `PaperLib.Optimization.pairwiseIndepExt`, `PaperLib.Optimization.exists_mem_marginalDistSet_isGreatest`, `PaperLib.Optimization.exists_mem_pairwiseIndepDistSet_isGreatest`, `PaperLib.Optimization.concaveOn_concaveClosure`, `PaperLib.Optimization.concaveClosure_comp_equiv`, `PaperLib.Optimization.pairwiseIndepExt_comp_equiv`, `PaperLib.Optimization.concaveClosure_extend_zero`, `PaperLib.Optimization.pairwiseIndepExt_extend_zero`, `PaperLib.Optimization.concaveClosure_eq_zero_iff_pairwiseIndepExt_eq_zero`
- `PaperLib.Optimization.weightedCoverageFn`, `PaperLib.Optimization.coverageFn`, `PaperLib.Optimization.isPolymatroidFn_weightedCoverageFn`, `PaperLib.Optimization.isPolymatroidFn_coverageFn`

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*; [Owen & Winter 1992](https://doi.org/10.1016/0899-8256(92)90038-t), *The multilinear extension and the coalition structure value*; [Carreras & Magaña 1994](https://doi.org/10.1016/0165-4896(94)90004-3), *The multilinear extension and the modified Banzhaf-Coleman index*


### Modular and Quadratic Upper-Envelope Linear-Programming Duality

`PaperLib.Optimization.Submodular.CorrelationGap.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/CorrelationGap/Duality.lean) · 55 public theorems · 6 definitions · 956 lines

This module establishes unconditional strong linear-programming duality (valid across all of $[0, 1]^E$, including boundary marginals lacking strict interior Slater points) for `PaperLib.Optimization.concaveClosure` and `PaperLib.Optimization.pairwiseIndepExt`:

- **Modular upper envelopes and concave-closure duality**: `modularEnvelope`, `IsConcaveClosureDualFeasible`, `concaveClosureDualObj`, Fubini identity `setExpectation_modularEnvelope`, complementary slackness, weak and zero-gap LP duality, and strong LP duality (`exists_isConcaveClosureDualFeasible_eq`, `isLeast_concaveClosure`, `sInf_concaveClosureDualObj_eq`).
- **Quadratic upper envelopes and pairwise-independent duality**: `quadEnvelope`, `IsPairwiseIndepDualFeasible`, `pairwiseIndepDualObj`, Fubini moment identity `setExpectation_quadEnvelope`, complementary slackness, weak and zero-gap LP duality, and strong LP duality (`exists_isPairwiseIndepDualFeasible_eq`, `isLeast_pairwiseIndepExt`, `sInf_pairwiseIndepDualObj_eq`).
- **Two-element OR benchmark and witnesses**: positive and negative `Fin 2` witnesses for both dual feasibility predicates and primal–dual certification that $f(S) = \min(1, |S|)$ at $x = (1/2, 1/2)$ satisfies `concaveClosure f x = 1` and `pairwiseIndepExt f x = 3 / 4`.

**Main declarations**

- `PaperLib.Optimization.modularEnvelope`, `PaperLib.Optimization.IsConcaveClosureDualFeasible`, `PaperLib.Optimization.concaveClosureDualObj`, `PaperLib.Optimization.setExpectation_modularEnvelope`, `PaperLib.Optimization.setExpectation_le_concaveClosureDualObj`, `PaperLib.Optimization.concaveClosure_le_of_isConcaveClosureDualFeasible`, `PaperLib.Optimization.concaveClosure_eq_of_mem_of_isConcaveClosureDualFeasible`, `PaperLib.Optimization.exists_isConcaveClosureDualFeasible_eq`, `PaperLib.Optimization.isLeast_concaveClosure`, `PaperLib.Optimization.sInf_concaveClosureDualObj_eq`
- `PaperLib.Optimization.quadEnvelope`, `PaperLib.Optimization.IsPairwiseIndepDualFeasible`, `PaperLib.Optimization.pairwiseIndepDualObj`, `PaperLib.Optimization.setExpectation_quadEnvelope`, `PaperLib.Optimization.setExpectation_le_pairwiseIndepDualObj`, `PaperLib.Optimization.pairwiseIndepExt_le_of_isPairwiseIndepDualFeasible`, `PaperLib.Optimization.pairwiseIndepExt_eq_of_mem_of_isPairwiseIndepDualFeasible`, `PaperLib.Optimization.exists_isPairwiseIndepDualFeasible_eq`, `PaperLib.Optimization.isLeast_pairwiseIndepExt`, `PaperLib.Optimization.sInf_pairwiseIndepDualObj_eq`
- `PaperLib.Optimization.exists_isConcaveClosureDualFeasible_fin2`, `PaperLib.Optimization.exists_not_isConcaveClosureDualFeasible_fin2`, `PaperLib.Optimization.exists_isPairwiseIndepDualFeasible_fin2`, `PaperLib.Optimization.exists_not_isPairwiseIndepDualFeasible_fin2`, `PaperLib.Optimization.concaveClosure_and_pairwiseIndepExt_or_fin2`

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*; [Ramachandra & Natarajan 2023](https://doi.org/10.1137/21m1408294), *Tight Probability Bounds with Pairwise Independence*; [Dantzig & Wolfe 1960](https://doi.org/10.1287/opre.8.1.101), *Decomposition Principle for Linear Programs*


### Correlation Gap, Pairwise Independent Correlation Gap, and Sharp Low-Dimensional Bounds

`PaperLib.Optimization.Submodular.CorrelationGap.LowDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/CorrelationGap/LowDim.lean) · 63 public theorems · 14 definitions · 1,275 lines

Flags: 2 formalization caveats

This module develops the extremal ratio theory comparing `concaveClosure` against `multilinearExt` and `pairwiseIndepExt` for nonnegative monotone submodular set functions on finite ground sets:

- **Correlation gap ratios and conjecture predicates**: `correlationGap`, `pairwiseIndepCorrelationGap`, `PairwiseIndepCorrelationGapBoundAt`, and the $4/3$ predicates `PairwiseIndepCorrelationGapConjectureAt` (open at $n = 4$) and `PairwiseIndepCorrelationGapConjecture`.
- **Equivalences, invariance, and monotonicity**: `1 ≤ c` necessity, division-free equivalences `pairwiseIndepCorrelationGapBoundAt_iff_forall_mul` and `pairwiseIndepCorrelationGapBoundAt_iff_mul`, universe-polymorphic `Fintype` transfer `pairwiseIndepCorrelationGapBoundAt_iff_forall_fintype`, and downward dimension monotonicity `PairwiseIndepCorrelationGapBoundAt.mono`.
- **Sharp bounds for $n \le 3$**: unitary gap on `[Subsingleton E]` ($n \in \{0, 1\}$), the sharp Chekuri–Vondrák–Zenklusen $4/3$ bound for $n = 2$ (`min_one_add_le_four_thirds_or`, `pairwiseIndepCorrelationGapConjectureAt_two`, sharpness on `orFnFinTwo` at `halfVecFinTwo`), and the sharp Ramachandra–Natarajan $4/3$ bound for $n = 3$ via segment parameterization of `pairwiseIndepDistSet x` (`pairwiseDistFinThree`, `pairwiseLowerFinThree`, `pairwiseUpperFinThree`) and eight-generator conical decompositions (`submodGenFinThree`, `thirdOrderDiffFinThree`, `pairwiseIndepCorrelationGapConjectureAt_three`).

**Main declarations**

- `PaperLib.Optimization.correlationGap`, `PaperLib.Optimization.pairwiseIndepCorrelationGap`, `PaperLib.Optimization.PairwiseIndepCorrelationGapBoundAt`, `PaperLib.Optimization.PairwiseIndepCorrelationGapConjectureAt`, `PaperLib.Optimization.PairwiseIndepCorrelationGapConjecture`
- `PaperLib.Optimization.one_le_of_pairwiseIndepCorrelationGapBoundAt`, `PaperLib.Optimization.pairwiseIndepCorrelationGapBoundAt_iff_forall_mul`, `PaperLib.Optimization.pairwiseIndepCorrelationGapBoundAt_iff_mul`, `PaperLib.Optimization.pairwiseIndepCorrelationGapBoundAt_iff_forall_fintype`, `PaperLib.Optimization.PairwiseIndepCorrelationGapBoundAt.mono`
- `PaperLib.Optimization.pairwiseIndepDistSet_eq_marginalDistSet_of_subsingleton`, `PaperLib.Optimization.pairwiseIndepExt_eq_concaveClosure_of_subsingleton`, `PaperLib.Optimization.pairwiseIndepCorrelationGapBoundAt_zero`, `PaperLib.Optimization.pairwiseIndepCorrelationGapBoundAt_one`
- `PaperLib.Optimization.min_one_add_le_four_thirds_or`, `PaperLib.Optimization.pairwiseIndepCorrelationGapConjectureAt_two`, `PaperLib.Optimization.orFnFinTwo`, `PaperLib.Optimization.halfVecFinTwo`, `PaperLib.Optimization.not_pairwiseIndepCorrelationGapBoundAt_two_of_lt`
- `PaperLib.Optimization.pairwiseDistFinThree`, `PaperLib.Optimization.mem_pairwiseIndepDistSet_fin_three_iff`, `PaperLib.Optimization.thirdOrderDiffFinThree`, `PaperLib.Optimization.submodGenFinThree`, `PaperLib.Optimization.pairwiseIndepCorrelationGapConjectureAt_three`, `PaperLib.Optimization.not_pairwiseIndepCorrelationGapBoundAt_three_of_lt`

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Ramachandra & Natarajan 2023](https://doi.org/10.1137/21m1408294), *Tight Probability Bounds with Pairwise Independence*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*


### Multilinear Extension Calculus and Submodular Increment Inequalities

`PaperLib.Optimization.Submodular.CorrelationGap.MultilinearCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/CorrelationGap/MultilinearCalculus.lean) · 32 public theorems · 2 definitions · 1,329 lines

This module develops coordinate-wise differential calculus, monotonicity, diminishing-returns concavity, and independent-union increment bounds for the multilinear extension `PaperLib.Optimization.multilinearExt` of a set function on a finite ground set $E$:

- **Boundary and singleton evaluations**: closed forms `indepProdDist_zero`, `indepProdDist_single`, `multilinearExt_zero`, and `multilinearExt_single` at the origin and coordinate axes.
- **Coordinate affineness and discrete partial derivatives**: conditioning decomposition `multilinearExt_update_eq_sum_filter_notMem`, coordinate affineness `multilinearExt_update`, expansion `multilinearExt_eq_update_zero_add`, step difference `multilinearExt_update_sub_update`, and discrete partial derivative identities `multilinearExt_update_one_sub_zero_eq` and `multilinearExt_update_one_sub_zero_eq_multilinearExt`.
- **Marginal utility**: `multilinearMarginal` with `multilinearMarginal_def`, factorized form `multilinearMarginal_eq_one_sub_mul`, expectation identity `multilinearMarginal_eq_expect_marginalReturn`, and nonnegativity `multilinearMarginal_nonneg` for monotone set functions.
- **Monotonicity, submodularity, and continuity**: `multilinearExt_mono`, antitonicity of discrete partial derivatives `multilinearExt_update_one_sub_zero_antitone`, diminishing returns `multilinearExt_add_sub_le`, ray scaling concavity `multilinearExt_div_nat_ge`, singleton subadditivity `multilinearExt_le_sum_singleton`, directional lower bounds `multilinearExt_add_ge_sum_update_one_sub_zero` and `multilinearExt_add_ge_sum_multilinearMarginal`, and continuity `continuous_multilinearExt`.
- **Independent-union increment bounds**: exact product-union expectation identity `multilinearExt_union_prob_eq` and discrete step increment lower bound `multilinearExt_union_prob_sub_ge` for monotone set functions.

**Main declarations**

- `PaperLib.Optimization.indepProdDist_zero`, `PaperLib.Optimization.indepProdDist_single`
- `PaperLib.Optimization.multilinearExt_zero`, `PaperLib.Optimization.multilinearExt_single`
- `PaperLib.Optimization.multilinearMarginal`, `PaperLib.Optimization.multilinearMarginal_def`, `PaperLib.Optimization.multilinearMarginal_eq_one_sub_mul`, `PaperLib.Optimization.multilinearMarginal_eq_expect_marginalReturn`, `PaperLib.Optimization.multilinearMarginal_nonneg`
- `PaperLib.Optimization.multilinearExt_update_eq_sum_filter_notMem`, `PaperLib.Optimization.multilinearExt_update`, `PaperLib.Optimization.multilinearExt_eq_update_zero_add`, `PaperLib.Optimization.multilinearExt_update_sub_update`, `PaperLib.Optimization.multilinearExt_update_one_sub_zero_eq`, `PaperLib.Optimization.multilinearExt_update_one_sub_zero_nonneg`, `PaperLib.Optimization.multilinearExt_update_zero_le_one`, `PaperLib.Optimization.multilinearExt_update_one_sub_zero_eq_multilinearExt`
- `PaperLib.Optimization.multilinearExt_mono`, `PaperLib.Optimization.multilinearExt_update_one_sub_zero_antitone`, `PaperLib.Optimization.multilinearExt_add_sub_le`, `PaperLib.Optimization.multilinearExt_div_nat_ge`, `PaperLib.Optimization.multilinearExt_le_sum_singleton`, `PaperLib.Optimization.multilinearExt_add_ge_sum_update_one_sub_zero`, `PaperLib.Optimization.multilinearExt_add_ge_sum_multilinearMarginal`, `PaperLib.Optimization.continuous_multilinearExt`
- `PaperLib.Optimization.multilinearExt_union_prob_eq`, `PaperLib.Optimization.multilinearExt_union_prob_sub_ge`
- All results in this module are proved under standard Lean axioms.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Owen & Winter 1992](https://doi.org/10.1016/0899-8256(92)90038-t), *The multilinear extension and the coalition structure value*; [Carreras & Magaña 1994](https://doi.org/10.1016/0165-4896(94)90004-3), *The multilinear extension and the modified Banzhaf-Coleman index*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*


### Uniform-Matroid Correlation Gap and Bernoulli Level-Set Bounds

`PaperLib.Optimization.Submodular.CorrelationGap.UniformMatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/CorrelationGap/UniformMatroid.lean) · 13 public theorems · 3 definitions · 739 lines

This module develops the correlation-gap theory for finite-subset rank functions of uniform matroids (`Matroid.unifOn` and `Matroid.unif`) under product Bernoulli distributions (`PaperLib.Optimization.multilinearExt`), establishing sharp finite-rank lower bounds in terms of `PaperLib.Optimization.correlationGapConst`:

- **Uniform-matroid finite-subset rank**: `PaperLib.Matroid.finsetRk_unifOn`, `PaperLib.Matroid.finsetRk_unifOn_univ`, and `PaperLib.Matroid.finsetRk_unif` identify `Matroid.finsetRk` on uniform matroids with `min S.card k`.
- **Truncated binomial expectation and Robin Hood descent**: `PaperLib.Optimization.binomialTruncExpectation` computes the homogeneous multilinear extension of the rank-$d$ uniform matroid, and permutation invariance together with Robin Hood transfer descent (`TauCeti.robinHood`) reduces general product Bernoulli marginals $q \in [0, 1]^E$ to equal marginals.
- **Concavity and correlation-gap inequality**: concavity and monotonicity of `PaperLib.Optimization.binomialTruncExpectation` on $[0, 1]$ together with the exact evaluation at $p = d / r$ establish the uniform-matroid correlation-gap inequality `PaperLib.Optimization.uniformMatroidCorrelationGap` over arbitrary finite ground sets `E`.
- **Measure-theoretic Bernoulli bounds**: `PaperLib.Optimization.integral_min_sum_bernoulli_ge` and `PaperLib.Optimization.integral_min_card_gt_ge` lift the correlation-gap inequality to jointly independent Bernoulli indicators and level-set counts of independent real random variables on an arbitrary probability space.

**Main declarations**

- `PaperLib.Matroid.finsetRk_unifOn`, `PaperLib.Matroid.finsetRk_unifOn_univ`, `PaperLib.Matroid.finsetRk_unif`
- `PaperLib.Optimization.binomialTruncExpectation`, `PaperLib.Optimization.binomialTruncExpectation_def`
- `PaperLib.Optimization.multilinearExt_finsetRk_unifOn_eq_binomialTruncExpectation`, `PaperLib.Optimization.multilinearExt_finsetRk_unif_comp_perm`
- `PaperLib.Optimization.uniformMatroidMultilinear_robinHood_le`, `PaperLib.Optimization.binomialTruncExpectation_mean_le_multilinearExt`
- `PaperLib.Optimization.binomialTruncExpectation_div_eq`, `PaperLib.Optimization.correlationGapConst_mul_min_le_binomialTruncExpectation`, `PaperLib.Optimization.uniformMatroidCorrelationGap`
- `PaperLib.Optimization.integral_min_sum_bernoulli_ge`, `PaperLib.Optimization.integral_min_card_gt_ge`

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*


### Monotonicity and Stirling Asymptotics of Uniform-Matroid Correlation-Gap Constants

`PaperLib.Optimization.Submodular.CorrelationGap.UniformMatroidAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/CorrelationGap/UniformMatroidAsymptotics.lean) · 11 public theorems · 4 definitions · 511 lines

This module develops the analytic properties of the finite-rank uniform-matroid correlation-gap constants $c_{d, r} = 1 - \binom{r}{d} (d/r)^d (1 - d/r)^{r + 1 - d}$ and their dimension-free Poisson limit $\gamma_d = 1 - e^{-d} d^d / d!$:

- **Monotonicity and Poisson convergence**: for fixed $d \ge 1$, the sequence $r \mapsto c_{d, r}$ is non-increasing for $d < r$ and converges as $r \to \infty$ to $\gamma_d \in (0, 1)$, yielding $0 < \gamma_d \le c_{d, r}$ and $c_{d, r}^{-1} \le \gamma_d^{-1}$.
- **Stirling asymptotics**: using the quantitative complex Stirling bound for the Gamma function, we establish the second-order expansion $\gamma_d^{-1} = 1 + (2\pi d)^{-1/2} + O(d^{-1})$ and its first-order consequence $\gamma_d^{-1} = 1 + O(d^{-1/2})$ as $d \to \infty$.

**Main declarations**

- `PaperLib.Optimization.correlationGapConst`, `PaperLib.Optimization.correlationGapConst_def`: the finite-rank uniform-matroid correlation-gap constant $c_{d, r}$.
- `PaperLib.Optimization.limitingCorrelationGapConst`, `PaperLib.Optimization.limitingCorrelationGapConst_def`: the limiting constant $\gamma_d = 1 - e^{-d} d^d / d!$.
- `PaperLib.Optimization.limitingCorrelationGapConst_lt_one`, `PaperLib.Optimization.limitingCorrelationGapConst_pos`: strict bounds $0 < \gamma_d < 1$ for $d \ge 1$ (and $\gamma_d < 1$ for all $d \in \mathbb{N}$).
- `PaperLib.Optimization.correlationGapConst_ge_succ`, `PaperLib.Optimization.tendsto_correlationGapConst`, `PaperLib.Optimization.limitingCorrelationGapConst_le_correlationGapConst`, `PaperLib.Optimization.correlationGapConst_pos`, `PaperLib.Optimization.inv_correlationGapConst_le_inv_limitingCorrelationGapConst`: rank monotonicity, convergence to $\gamma_d$, positivity, and inverse factor bounds.
- `PaperLib.Optimization.isBigO_inv_limitingCorrelationGapConst_sub_one_add`, `PaperLib.Optimization.isBigO_inv_limitingCorrelationGapConst_sub_one`: Stirling asymptotic expansions of $\gamma_d^{-1}$.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*


### DR-Submodular Multilinear Geometry, Continuous Greedy, Matroid Pipage, and Frank Separation

`PaperLib.Optimization.Submodular.DRSubmodularMultilinear.ContinuousGreedyFrank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/DRSubmodularMultilinear/ContinuousGreedyFrank.lean) · 26 public theorems · 1 definitions · 1,286 lines

This module establishes four foundational results in continuous and discrete submodular optimization, all proved from standard Lean axioms:

1. **Multilinear extension DR-submodularity, up-concavity, negative cross-partials, and swap convexity (`Optimization.ADMMMultilinearNetCode.multilinearExtension_upConcave_crossNeg`)**: unified second-order and directional curvature theorem for `Optimization.multilinearExtension f` of any submodular set function `f : Finset E → ℝ`, together with general continuous DR-submodular directional concavity and gradient domination lemmas.
2. **Downward-closed box polytopes and the continuous greedy `(1 - 1/e)` theorem (`Optimization.ADMMMultilinearNetCode.IsDownwardClosedBoxPolytope`, `Optimization.ADMMMultilinearNetCode.calinescuContinuousGreedy_oneSubInvE`)**: characterization of downward-closed convex polytopes inside `[0, 1]^E` (including capped polymatroids and matroid independence polytopes) and the Calinescu–Chekuri–Pál–Vondrák `(1 - e⁻¹)` continuous greedy differential inequality and endpoint approximation bound over any downward-closed box polytope.
3. **Zero-loss deterministic pipage rounding over any finite matroid base polytope (`Optimization.ADMMMultilinearNetCode.matroidBasePolytope_pipageRounding_zeroLoss`)**: for every finite matroid `M : Matroid E`, submodular `f : Finset E → ℝ`, and fractional point `x` in the matroid base polyhedron `basePolyhedron (fun S ↦ (M.rk (S : Set E) : ℝ))`, there exists a matroid base `B : Finset E` with `Optimization.multilinearExtension f x ≤ f B`, proved by tight-set uncrossing along minimal fractional tight sets and swap convexity.
4. **Frank's discrete separation theorem (`Optimization.ADMMMultilinearNetCode.frankDiscreteSeparation_submodularSup`)**: over any linearly ordered abelian group `K` (with explicit corollaries for `ℝ` and `ℤ`), whenever a normalized supermodular function `g` lies pointwise below a normalized submodular function `h`, there exists an additive modular function `m : E → K` sandwiched between `g` and `h` on every finite subset.

**Main declarations**

- `Optimization.ADMMMultilinearNetCode.drSubmodular_concaveOn_line_nonneg`, `Optimization.ADMMMultilinearNetCode.drSubmodular_gradient_domination_of_le`, `Optimization.ADMMMultilinearNetCode.drSubmodular_gradient_domination_monotone`, `Optimization.ADMMMultilinearNetCode.multilinearExtension_upConcave_crossNeg`.
- `Optimization.ADMMMultilinearNetCode.IsDownwardClosedBoxPolytope`, `Optimization.ADMMMultilinearNetCode.isDownwardClosedBoxPolytope_polymatroid_inter_box`, `Optimization.ADMMMultilinearNetCode.isDownwardClosedBoxPolytope_matroidIndepPolytope`, `Optimization.ADMMMultilinearNetCode.calinescuContinuousGreedy_oneSubInvE`.
- `Optimization.ADMMMultilinearNetCode.matroidBasePolytope_pipageRounding_zeroLoss`.
- `Optimization.ADMMMultilinearNetCode.frankDiscreteSeparation_submodularSup`, `Optimization.ADMMMultilinearNetCode.frankDiscreteSeparation_real`, `Optimization.ADMMMultilinearNetCode.frankDiscreteSeparation_int`.

**Literature-linked results**

- *theorem, close match* — Up-concavity and nonpositive cross-partials of the multilinear extension, continuous-greedy (1 - 1/e) approximation over downward-closed box polytopes, zero-loss matroid pipage rounding, and Frank's discrete submodular-supermodular sandwich theorem. (26 declarations; Filmus & Ward 2012; Lee, Mirrokni, Nagarajan & Sviridenko 2010; Frank 1982; Nemhauser, Wolsey & Fisher 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Filmus & Ward 2012](https://doi.org/10.1109/focs.2012.55), *A Tight Combinatorial Algorithm for Submodular Maximization Subject to a Matroid Constraint*; [Lee, Mirrokni, Nagarajan & Sviridenko 2010](https://doi.org/10.1137/090750020), *Maximizing Nonmonotone Submodular Functions under Matroid or Knapsack Constraints*; [Frank 1982](https://doi.org/10.1016/s0304-0208(08)72446-0), *An Algorithm for Submodular Functions on Graphs*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Linear-Programming Column-Basis, Row-Basis, and Polyhedral Extreme-Point Bridge

`PaperLib.Optimization.Submodular.LPColRowBasisVertexInterop.VertexBasisBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/LPColRowBasisVertexInterop/VertexBasisBridge.lean) · 40 public theorems · 4 definitions · 861 lines

This module builds a bidirectional interoperability layer between column-support basic solutions (`LinearProgramming.IsBasicSolution`, `PaperLib.LinearProgramming.IsBasicFeasible`), active-row bases (`LinearProgramming.IsRowBasis`), polyhedral extreme points (`Set.extremePoints` and `Matrix.halfspacePolyhedron`), matrix row rank, and nondegenerate complementary-slackness uniqueness over arbitrary fields and linearly ordered fields under standard Lean axioms:

1. **Standard-form slack, stacked active-row, and half-space constraint matrices**: `slackAugMatrix` (`[A | I_m]`), `stackedConstraintMatrix` (`[A ; I_n]`), `standardFormHalfspaceMatrix` (`[A ; -A ; -I_n]`), and `standardFormHalfspaceRhs` (`[b ; -b ; 0]`), together with entry evaluation, block matrix–vector products, and exact feasibility equivalences.
2. **Row-basis ↔ column-support basic-solution bridges**: exact equivalences between `LinearProgramming.IsBasicSolution` on `slackAugMatrix A` (and on equality form `A *ᵥ x = b`) and the existence of an active `LinearProgramming.IsRowBasis` of `stackedConstraintMatrix A` (`isRowBasis_standardSlack_isBasicSolution_compat`, `isRowBasis_basicSol_standardSlack_isBasicSolution`, `isBasicSolution_standardSlack_iff_exists_isRowBasis`, `isBasicSolution_iff_exists_isRowBasis_stacked`), plus finiteness of the active row-basis solution set (`finite_setOf_activeRowBasis_stacked`).
3. **Polyhedral extreme-point characterizations and row-rank support sparsity**: exact extreme-point equivalences for standard equality form (`isBasicSolution_nonneg_iff_polyhedronExtreme`, `isBasicSolution_nonneg_iff_halfspacePolyhedron_extreme`) and inequality form with nonnegative variables (`isBasicSolution_standardSlack_nonneg_iff_polyhedronExtreme`, `exists_isRowBasis_stacked_iff_polyhedronExtreme`), equality of matrix rank and row-space dimension (`matrix_rank_eq_rowRank`), and row-rank support sparsity bounds for basic solutions (`isBasicSolution_supportCard_le_rank`, `isBasicSolution_supportCard_le_rowRank`, `isBasicSolution_supportNcard_le_rowRank`).
4. **Nondegenerate complementary-slackness uniqueness**: primal optimal uniqueness under strict complementary slackness at a basic feasible solution (`eq_of_isPrimalOptimal_of_strictComplementarySlackness`, `existsUnique_isPrimalOptimal_of_strictComplementarySlackness`) and dual optimal uniqueness from a nondegenerate positive-support row basis of `Aᵀ` (`eq_of_isDualOptimal_of_nondegenerateRowBasis`, `existsUnique_isDualOptimal_of_nondegenerateBasicOptimal`).

**Main declarations (in `namespace Optimization.LPBasisHoffmanBlockInterop`)**

- `slackAugMatrix`, `slackAugMatrix_mulVec_sumElim`, `isPrimalFeasible_slackAugMatrix_iff`, `stackedConstraintMatrix`, `stackedConstraintMatrix_dotProduct_inl`, `stackedConstraintMatrix_dotProduct_inr`, `standardFormHalfspaceMatrix`, `standardFormHalfspaceRhs`, `mem_halfspacePolyhedron_standardForm_iff`.
- `isRowBasis_standardSlack_isBasicSolution_compat`, `isRowBasis_basicSol_standardSlack_isBasicSolution`, `isBasicSolution_standardSlack_iff_exists_isRowBasis`, `isBasicSolution_iff_exists_isRowBasis_stacked`, `finite_setOf_activeRowBasis_stacked`.
- `isBasicSolution_nonneg_iff_polyhedronExtreme`, `isBasicSolution_nonneg_iff_halfspacePolyhedron_extreme`, `isBasicSolution_standardSlack_nonneg_iff_polyhedronExtreme`, `exists_isRowBasis_stacked_iff_polyhedronExtreme`, `matrix_rank_eq_rowRank`, `isBasicSolution_supportCard_le_rank`, `isBasicSolution_supportCard_le_rowRank`, `isBasicSolution_supportNcard_le_rowRank`.
- `eq_of_isPrimalOptimal_of_strictComplementarySlackness`, `existsUnique_isPrimalOptimal_of_strictComplementarySlackness`, `eq_of_isDualOptimal_of_nondegenerateRowBasis`, `existsUnique_isDualOptimal_of_nondegenerateBasicOptimal`.

**Literature-linked results**

- *theorem, close match* — Bidirectional equivalences between standard-form column-support basic feasible solutions, active row bases, and polyhedral extreme points over linearly ordered fields, plus nondegenerate complementary-slackness uniqueness. (44 declarations; Hoffman 1952; Balas, Ceria & Cornuéjols 1993)

**Sources**: [Dantzig 1963](https://doi.org/10.1515/9781400884179), *Linear Programming and Extensions*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*; [Balas, Ceria & Cornuéjols 1993](https://doi.org/10.1007/bf01581273), *A lift-and-project cutting plane algorithm for mixed 0–1 programs*


### The Lovász Extension, Edmonds' Base Polytope, and Fujishige's Support Characterization

`PaperLib.Optimization.Submodular.LovaszEdmondsGreedy.LovaszEdmondsBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/LovaszEdmondsGreedy/LovaszEdmondsBase.lean) · 86 public theorems · 9 definitions · 1,099 lines

This module develops a real-valued theory of submodular set functions on finite ground sets built on the canonical `lovaszExtension` carrier from `PaperLib.Optimization.Combinatorial.LovaszExtension`, covering Choquet superlevel representations, Edmonds' base polytope and greedy optimization theorem, Fujishige's support-function characterization, Lovász's convexity equivalence, and exact continuous relaxation of submodular minimization over the unit hypercube, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.Submodular.IsSubmodularSetFn`, `PaperLib.Optimization.Submodular.IsModularSetFn`, `PaperLib.Optimization.Submodular.cutFn`: submodular and modular real-valued set functions and directed/undirected graph cut functions.
- `PaperLib.Optimization.Submodular.superlevelPrefix`, `PaperLib.Optimization.Submodular.edmondsGreedyVector`, `PaperLib.Optimization.Submodular.basePolytope`: superlevel prefix chains, Edmonds' greedy vector, and Edmonds' base polytope.
- `PaperLib.Optimization.Submodular.cutFnFinThree`, `PaperLib.Optimization.Submodular.uniformRankFinThree`, `PaperLib.Optimization.Submodular.realCardSqFinTwo`: concrete non-vacuity and sharpness examples on `Fin 3` and `Fin 2`.

**Main results**

- `PaperLib.Optimization.Submodular.isSubmodularSetFn_iff_diminishingReturns`, `PaperLib.Optimization.Submodular.isSubmodularSetFn_cutFn`: diminishing marginal returns characterization, closure operations, and submodularity of graph cut functions.
- `PaperLib.Optimization.Submodular.lovaszExtension_eq_sum_edmondsGreedyVector`, `PaperLib.Optimization.Submodular.lovaszExtension_eq_sum_chain`, `PaperLib.Optimization.Submodular.lovaszExtension_eq_choquet_sum`, `PaperLib.Optimization.Submodular.lovaszExtension_eq_choquet_superlevel_sum`, `PaperLib.Optimization.Submodular.lovaszExtension_mono_left`: Choquet superlevel representations and monotonicity of the Lovász extension.
- `PaperLib.Optimization.Submodular.edmondsGreedyVector_mem_basePolytope`, `PaperLib.Optimization.Submodular.edmondsGreedy_maximizes_basePolytope`, `PaperLib.Optimization.Submodular.lovaszExtension_eq_sSup_basePolytope`, `PaperLib.Optimization.Submodular.mem_basePolytope_iff_forall_dot_le_lovaszExtension`: Edmonds' greedy optimization theorem and Fujishige's support-function characterization.
- `PaperLib.Optimization.Submodular.lovaszExtension_convex_iff_submodular`, `PaperLib.Optimization.Submodular.lovaszExtension_subadditive_iff_submodular`: Lovász's convexity equivalence.
- `PaperLib.Optimization.Submodular.exists_finset_le_lovaszExtension`, `PaperLib.Optimization.Submodular.submodularMin_eq_lovaszCubeMin`, `PaperLib.Optimization.Submodular.sum_min_zero_le_submodularMin`: exact unit-hypercube continuous relaxation and Fujishige–Edmonds negative-part lower bound.

**Literature-linked results**

- *theorem, exact match* — Diminishing-returns equivalence and closure operations for submodular set functions, Choquet superlevel identity, Edmonds greedy maximization over basePolytope, Fujishige support-function characterization, and Lovász convexity equivalence. (86 declarations; Lovász 1983; Edmonds 2003)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*


### Constructive Deterministic Matroid Pipage Rounding

`PaperLib.Optimization.Submodular.MatroidPipageRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/MatroidPipageRounding.lean) · 13 public theorems · 10 definitions · 1,072 lines

This module develops deterministic pipage rounding on arbitrary finite matroid base polyhedra and matroid independent-set polytopes:

**Main definitions**

- `PaperLib.Optimization.Submodular.matroidTightSubspace`: linear span of indicator vectors of tight rank sets and tight coordinate bounds (`0` or `1`) at a fractional point `x : E → ℝ`.
- `PaperLib.Optimization.Submodular.matroidPipageStep`: one deterministic swap step along a minimum-cardinality tight set containing fractional coordinates, choosing the endpoint of the maximal feasible bidirectional swap that does not decrease the multilinear extension.
- `PaperLib.Optimization.Submodular.matroidPipageRound`: constructive deterministic rounding from the matroid base polyhedron `basePolyhedron (fun S ↦ (M.finsetRk S : ℝ))` to a matroid base in at most `Fintype.card E` steps.
- `PaperLib.Optimization.Submodular.matroidRaiseCoord`, `PaperLib.Optimization.Submodular.matroidRaiseToBase`: coordinatewise raising from the matroid independent-set polytope `polymatroid (fun S ↦ (M.finsetRk S : ℝ))` to `basePolyhedron (fun S ↦ (M.finsetRk S : ℝ))`.
- `PaperLib.Optimization.Submodular.matroidPipageRoundPolytope`: deterministic rounding from the matroid independent-set polytope to a matroid base.
- `PaperLib.Optimization.Submodular.cardPipageRound`: uniform-matroid specialization for cardinality-constrained submodular maximization.

**Main results**

- `PaperLib.Optimization.Submodular.matroidPipageStep_mem_basePolyhedron`, `PaperLib.Optimization.Submodular.le_multilinearExtension_matroidPipageStep`, `PaperLib.Optimization.Submodular.finrank_matroidTightSubspace_lt_matroidPipageStep`: feasibility preservation, multilinear-extension monotonicity, and strict dimension growth of the tight-constraint subspace at each non-integral pipage step.
- `PaperLib.Optimization.Submodular.matroidPipageRound_isBase_and_le`: deterministic pipage rounding on `basePolyhedron (fun S ↦ (M.finsetRk S : ℝ))` returns a base `B` with `Optimization.multilinearExtension f x ≤ f B`.
- `PaperLib.Optimization.Submodular.matroidRaiseToBase_mem_basePolyhedron_and_le`, `PaperLib.Optimization.Submodular.matroidPipageRoundPolytope_isBase_and_le`: coordinatewise raising and deterministic rounding on the matroid independent-set polytope without normalization.
- `PaperLib.Optimization.Submodular.cardPipageRound_card_le_and_le`, `PaperLib.Optimization.Submodular.cardExactPipageRound_card_eq_and_le`: cardinality-constrained specializations via `Matroid.unifOn`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Constructive Deterministic Matroid Pipage Rounding. (13 declarations; Calinescu, Chekuri, Pál & Vondrák 2011; Nemhauser, Wolsey & Fisher 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Calinescu, Chekuri, Pál & Vondrák 2011](https://doi.org/10.1137/080733991), *Maximizing a monotone submodular function subject to a matroid constraint*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Piecewise-Differentiable Continuous Greedy ODE Approximation

`PaperLib.Optimization.Submodular.PiecewiseContinuousGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/PiecewiseContinuousGreedy.lean) · 3 public theorems · 0 definitions · 325 lines

This module proves the `(1 - 1 / e)` continuous greedy ordinary differential equation approximation theorem for monotone submodular set functions under piecewise-differentiable trajectories (allowing finitely many switching points `B : Set ℝ` where the greedy velocity jumps, avoiding the Darboux constancy obstruction of everywhere-differentiable indicator velocities).

**Main results**

- `PaperLib.Optimization.Submodular.monotoneOn_of_hasDerivAt_nonneg_diff_finite`: a continuous function on `[a, b]` with nonnegative derivative outside a finite set `B` is monotone on `[a, b]`.
- `PaperLib.Optimization.Submodular.sum_le_of_hasDerivAt_sum_le_diff_finite`: coordinate-sum bound `∑ e, x t e ≤ C * t` for a piecewise-differentiable trajectory starting at `0` whose velocity has coordinate sum at most `C` outside a finite set `B`.
- `PaperLib.Optimization.Submodular.continuousGreedy_piecewise_ode_approx`: `(1 - 1 / e)` multilinear-extension approximation bound for any piecewise-differentiable continuous greedy trajectory with velocity `v t ∈ [0, 1]^E` outside a finite exceptional set `B`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Piecewise-Differentiable Continuous Greedy ODE Approximation. (3 declarations; Calinescu, Chekuri, Pál & Vondrák 2011; Nemhauser, Wolsey & Fisher 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Calinescu, Chekuri, Pál & Vondrák 2011](https://doi.org/10.1137/080733991), *Maximizing a monotone submodular function subject to a matroid constraint*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Matroid–Polymatroid Equivalences, Base Polytopes, Greedy Optimality, and Lovász Convexity

`PaperLib.Optimization.Submodular.PolymatroidInterop.MatroidPolymatroidEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/PolymatroidInterop/MatroidPolymatroidEquiv.lean) · 28 public theorems · 3 definitions · 730 lines

Flags: 1 formalization caveat

Cross-stack interoperability bridges unifying finite matroids, unit-capacity integer polymatroids, signed integer `BasePolymatroid`s, real matroid `BasePolytope`s, Edmonds' polymatroid greedy optimization, Edmonds–Nash-Williams matroid union rank polymatroids, and Lovász's unit-cube submodularity–convexity theorem.

**Main declarations**

- `Optimization.Submodular.PolymatroidInterop.matroidRankToPolymatroid`, `Optimization.Submodular.PolymatroidInterop.matroidRank_toPolymatroid`, `Optimization.Submodular.PolymatroidInterop.matroidRank_isPolymatroidFn`, `Optimization.Submodular.PolymatroidInterop.indexedUnion_toPolymatroid_rank_attainment`: canonical embedding of finite matroids into `Polymatroid α`, real `IsPolymatroidFn` bridge, and attained Edmonds–Nash-Williams rank bounds for indexed matroid unions.
- `Optimization.Submodular.PolymatroidInterop.unitCapPolymatroidEquivMatroid`, `Optimization.Submodular.PolymatroidInterop.unitCapPolymatroid_equiv_matroid`, `Optimization.Submodular.PolymatroidInterop.matroidRank_toPolymatroid_dual`, `Optimization.Submodular.PolymatroidInterop.matroidRank_toPolymatroid_delete`, `Optimization.Submodular.PolymatroidInterop.matroidRank_toPolymatroid_contract`, `Optimization.Submodular.PolymatroidInterop.unitCapPolymatroid_toMatroid_dual`, `Optimization.Submodular.PolymatroidInterop.unitCapPolymatroid_toMatroid_delete`, `Optimization.Submodular.PolymatroidInterop.unitCapPolymatroid_toMatroid_contract`: exact bijection between finite matroids and `{0, 1}`-unit-capacity polymatroids commuting with Whitney/`1`-duality, deletion, and contraction.
- `Optimization.Submodular.PolymatroidInterop.basePolytope_eq_convexHull_toBasePolymatroid`, `Optimization.Submodular.PolymatroidInterop.basePolytope_eq_basePolyhedron`, `Optimization.Submodular.PolymatroidInterop.basePolytope_eq_basePolymatroid_bridge`: exact equality on `[Fintype α]` between the vertex-hull `Matroid.basePolytope`, the convex hull of the integer bases of `Matroid.toBasePolymatroid`, and Edmonds' linear-inequality `basePolyhedron` (proved via geometric Hahn–Banach separation and greedy integrality).
- `Optimization.Submodular.PolymatroidInterop.basePolymatroidGreedyBase`, `Optimization.Submodular.PolymatroidInterop.basePolymatroidGreedyBase_mem_basesFinset`, `Optimization.Submodular.PolymatroidInterop.edmondsGreedy_maximizes_basePolymatroid`, `Optimization.Submodular.PolymatroidInterop.exists_isBase_maximizes_basePolymatroid`: Edmonds' greedy linear-optimization optimality over any signed integer `BasePolymatroid α` (simultaneously over integer bases and over the real base polyhedron).
- `Optimization.Submodular.PolymatroidInterop.lovaszExtension_convex_iff_submodular`, `Optimization.Submodular.PolymatroidInterop.lovaszExtension_convex_unitCube_iff_univ`: Lovász's theorem characterizing submodularity of a normalized set function $f$ by convexity of its Lovász extension $f^L$ on the unit cube $[0, 1]^E$.
- `Optimization.Submodular.PolymatroidInterop.unifTwoThree_basePolytope_interior_witness`, `Optimization.Submodular.PolymatroidInterop.twoPolymatroid_not_unitCap_witness`: fractional base-polytope witness on $U_{2, 3}$ and strict separation between $2$-polymatroids and matroid rank polymatroids.

**Literature-linked results**

- *theorem, exact match* — Bijection between finite matroids and unit-capacity integer polymatroids compatible with duality, deletion, and contraction, Edmonds–Nash-Williams matroid union rank attainment, base-polytope convex-hull equality, greedy optimality, and Lovász convexity. (28 declarations; Edmonds 2003; Lovász 1983)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*


### Polymatroid Tight-Set Uncrossing and Monotone Submodular Tightening

`PaperLib.Optimization.Submodular.PolymatroidTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/PolymatroidTightness.lean) · 11 public theorems · 2 definitions · 524 lines

Under standard Lean axioms, this module formalizes fundamental structural properties of nonnegative submodular set functions and singleton-weighted polymatroid constraints `∑ v ∈ U, x v * f {v} ≤ f U` (`Edmonds 1970`; `Schrijver 2003`, Chapter 44):

1. **Finite-union subadditivity and cover averaging**: for any nonnegative submodular set function `f : Finset V → K` (`TauCeti.IsSubmodular f`) and nonempty finite index set `I`, `f (I.biUnion A) ≤ ∑ i ∈ I, f (A i)` (valid even without `f ∅ = 0`), yielding a pigeonhole maximizer `∃ i ∈ I, f S ≤ I.card • f (A i)` whenever `f` is monotone and `S ⊆ I.biUnion A`.
2. **Tight-set lattice uncrossing**: for any vector `x` satisfying `∑ v ∈ U, x v * f {v} ≤ f U` across subsets `U ⊆ S₀`, the family of tight subsets (`∑ v ∈ U, x v * f {v} = f U`) is closed under binary union, binary intersection, and nonempty finite unions.
3. **Lower-bounded tight polymatroid vector existence**: for any nonnegative monotone submodular `f : Finset V → ℝ`, nonempty `S₀ : Finset V`, and lower bound `0 ≤ δ` with `δ * S₀.card ≤ 1`, coordinatewise greedy tightening produces `x : V → ℝ` supported on `S₀` with `δ ≤ x v ≤ 1` on `S₀`, `∑ v ∈ U, x v * f {v} ≤ f U` for all `U : Finset V`, and exact tightness `∑ v ∈ S₀, x v * f {v} = f S₀` on `S₀`.

**Main definitions**

- `PaperLib.Submodular.IsWeightedPolymatroidOn`: singleton-weighted polymatroid inequality `∀ U ⊆ S₀, ∑ v ∈ U, x v * f {v} ≤ f U`.
- `PaperLib.Submodular.IsTightSubmodularSet`: tightness predicate `∑ v ∈ U, x v * f {v} = f U`.

**Main results**

- `PaperLib.Submodular.isSubmodular_iff_cslib`: equivalence between `TauCeti.IsSubmodular` on `Finset V` and `Cslib.Algorithms.Lean.Submodular.IsSubmodular`.
- `PaperLib.Submodular.map_union_le_add_of_nonneg`, `PaperLib.Submodular.map_biUnion_le_sum_of_nonempty`, `PaperLib.Submodular.exists_mem_card_nsmul_ge_of_subset_biUnion`, `PaperLib.Submodular.exists_mem_div_card_le_of_subset_biUnion`: finite-union subadditivity and cover maximization.
- `PaperLib.Submodular.isTightSubmodularSet_union_and_inter`, `PaperLib.Submodular.isTightSubmodularSet_biUnion`: closure of tight sets under union and intersection.
- `PaperLib.Submodular.exists_tight_weightedPolymatroid_vec`: existence of a `[δ, 1]`-bounded vector on `S₀` tight at `S₀` and satisfying global singleton-weighted polymatroid inequalities.

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*


### Submodular Subsampling, Ordered Marginal Gains, and Linear Set Functions

`PaperLib.Optimization.Submodular.Subsampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Submodular/Subsampling.lean) · 44 public theorems · 5 definitions · 806 lines

This module develops set-level marginal gains, ordered marginal sums along an enumeration, linear (modular) set functions, and the Buchbinder–Feldman–Naor–Schwartz (BFNS14) subsampling lower bound for nonnegative submodular set functions:

- **Set marginal gains and ordered marginal sums**: `PaperLib.Optimization.marginalSet` and its relation to `contractSetFn`, linearity and singleton identities, `PaperLib.Optimization.orderedMarginalSum` along an enumeration `u : Fin n → E`, disjoint union additivity, singleton evaluation, right-set antitonicity under submodularity, and the streaming comparison bound `PaperLib.Optimization.marginalSet_sdiff_le_orderedMarginalSum`.
- **Linear set functions**: `PaperLib.Optimization.IsLinearSetFn`, its additive characterization `PaperLib.Optimization.isLinearSetFn_iff_eq_const_add_sum`, modularity and submodularity, and exact marginal return and set-gain formulas.
- **BFNS14 subsampling lemma**: `PaperLib.Optimization.bfns_subsampling_isProbDist_ge` and `PaperLib.Optimization.bfns_subsampling_expectation_ge` proved via convexity of `lovaszExtension`, `PaperLib.Optimization.bfns_subsampling_expectation_ge_on` on an arbitrary finite subset `N : Finset E` (lifting via subtype `↥N`), the measure-integral versions `PaperLib.Optimization.bfns_subsampling_integral_ge` and `PaperLib.Optimization.bfns_subsampling_integral_ge_on`, and the `OPT`-union bounds `PaperLib.Optimization.bfns_subsampling_union_opt_ge` and `PaperLib.Optimization.bfns_subsampling_union_opt_ge_on`.
- **Tightness and sharpness witnesses on `Fin 2`**: a symmetric nonnegative submodular tightness witness achieving `(1 - q) * g ∅ = E[g(B)]` with `0 < q < 1` and `0 < g ∅`, together with counterexamples showing neither submodularity (via `cardSqFinTwo`) nor nonnegativity (via `1 - 2 * S.card`) can be dropped.

**Main declarations**

- `PaperLib.Optimization.marginalSet`, `PaperLib.Optimization.marginalSet_def`, `PaperLib.Optimization.marginalSet_eq_contractSetFn`, `PaperLib.Optimization.marginalSet_empty_left`, `PaperLib.Optimization.marginalSet_singleton`, `PaperLib.Optimization.marginalSet_add`, `PaperLib.Optimization.marginalSet_neg`, `PaperLib.Optimization.marginalSet_smul`.
- `PaperLib.Optimization.orderedMarginalSum`, `PaperLib.Optimization.orderedMarginalSum_def`, `PaperLib.Optimization.orderedMarginalSum_empty_left`, `PaperLib.Optimization.orderedMarginalSum_union_of_disjoint`, `PaperLib.Optimization.orderedMarginalSum_singleton_of_eq`, `PaperLib.Optimization.orderedMarginalSum_mono_right`, `PaperLib.Optimization.marginalSet_sdiff_le_orderedMarginalSum`.
- `PaperLib.Optimization.IsLinearSetFn`, `PaperLib.Optimization.isLinearSetFn_def`, `PaperLib.Optimization.isLinearSetFn_iff`, `PaperLib.Optimization.isLinearSetFn_iff_eq_const_add_sum`, `PaperLib.Optimization.IsLinearSetFn.isSubmodular`, `PaperLib.Optimization.IsLinearSetFn.marginalReturn_eq`, `PaperLib.Optimization.IsLinearSetFn.marginalSet_eq`.
- `PaperLib.Optimization.bfns_subsampling_isProbDist_ge`, `PaperLib.Optimization.bfns_subsampling_isProbDist_ge_on`, `PaperLib.Optimization.bfns_subsampling_expectation_ge`, `PaperLib.Optimization.bfns_subsampling_expectation_ge_on`, `PaperLib.Optimization.bfns_subsampling_integral_ge`, `PaperLib.Optimization.bfns_subsampling_integral_ge_on`, `PaperLib.Optimization.bfns_subsampling_union_opt_ge`, `PaperLib.Optimization.bfns_subsampling_union_opt_ge_on`.
- `PaperLib.Optimization.exists_bfns_subsampling_tight_fin_two`, `PaperLib.Optimization.exists_not_isSubmodular_bfns_subsampling_fail_fin_two`, `PaperLib.Optimization.exists_not_nonneg_bfns_subsampling_fail_fin_two`.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Lee, Mirrokni, Nagarajan & Sviridenko 2010](https://doi.org/10.1137/090750020), *Maximizing Nonmonotone Submodular Functions under Matroid or Knapsack Constraints*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*


