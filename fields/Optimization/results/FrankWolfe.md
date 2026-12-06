# Frank Wolfe

Area `PaperLib.Optimization.FrankWolfe` of DeepMind's PaperLib: 9 modules, 280 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlockCoordinate` | 54 | Block-Coordinate Frank–Wolfe Optimization, Product Curvature, and Expected Sublinear Rates |
| `GapSampling` | 48 | Osokin Non-Uniformity Measure and Gap-Adaptive Block-Coordinate Frank–Wolfe |
| `LineSearch` | 54 | Frank–Wolfe Exact Line Search, Short-Step Rule, Quadratic Coincidence, and Scaling Invariance |
| `Parabolic` | 14 | Luo–Zhang Parabolic Frank–Wolfe Attainment Theorem |
| `ParabolicSection` | 2 | Asymptotic Attainment on Parabolic Sections of Polyhedra |
| `ParametricCone` | 23 | Kummer's Parametric Quadratic Programming Theorem and Motzkin Subspace Slice Lemma |
| `PolyhedralSelection` | 1 | Active-Face Piecewise-Linear Selection for Polyhedral Quadratic Programs |
| `Polynomial` | 35 | Quadratic and Polynomial Functions and the Belousov–Klatte Attainment Theorem |
| `StronglyConvexSet` | 49 | Strongly Convex Sets, Ball Intersections, and Smooth Convex Sets |

### Block-Coordinate Frank–Wolfe Optimization, Product Curvature, and Expected Sublinear Rates

`PaperLib.Optimization.FrankWolfe.BlockCoordinate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/BlockCoordinate.lean) · 54 public theorems · 9 definitions · 1,038 lines

Flags: 2 formalization caveats

Projection-free block-coordinate conditional-gradient optimization over Cartesian products `Set.univ.pi M ⊆ ∀ i : Fin n, E i` of convex subsets in real vector spaces, following Lacoste-Julien, Jaggi, Schmidt, and Pletscher (2013) and Jaggi (2013):

1. **Open-loop block step sizes**: `Optimization.blockFrankWolfeStepSize` (`γ_k = 2n / (k + 2n)`), initial and boundary evaluations, recovery of `TauCeti.frankWolfeStepSize` at `n = 1`, unit-interval bounds, and nonnegativity of the one-step contraction factor `1 - γ_k / n`.
2. **Coordinate-block convex updates and product differentials**: `Optimization.blockConvexUpdate` updating block `i` toward `s ∈ M i` with step size `γ`, single-coordinate perturbation identity `Optimization.blockConvexUpdate_eq_add_smul_single`, product convexity preservation `Optimization.blockConvexUpdate_mem_pi`, and block-sum linear functional `Optimization.productLinearForm`.
3. **Block linearization gap and additive product decomposition**: `Optimization.blockFrankWolfeGap`, exact linear-minimization evaluation `Optimization.blockFrankWolfeGap_eq_of_isLinearMin`, additive product-domain decomposition `Optimization.frankWolfeGap_pi_eq_sum_blockFrankWolfeGap`, and primal suboptimality bound `Optimization.sub_le_sum_block_gap`.
4. **Block and product Jaggi curvature**: `Optimization.HasBlockJaggiCurvatureOn`, exact supremum curvature constants `Optimization.blockJaggiCurvature` and `Optimization.productJaggiCurvature`, sharpness and upper-bound characterizations, and dominance by ambient `TauCeti.HasJaggiCurvatureOn`.
5. **Uniform stochastic trajectory and `O(n / (k + 2n))` expected suboptimality rate**: finite-horizon uniform block-sampling law `Optimization.uniformBCFWPathPMF` on `Fin k → Fin n`, recursive trajectory `Optimization.uniformBCFWIter`, one-step expected recurrence `Optimization.uniformBCFW_one_step_expected_sub_le`, and expected primal suboptimality bound `Optimization.expected_sub_le_of_uniformBCFW` for all `k : ℕ`.
6. **Concrete two-block quadratic witnesses**: exact curvature constant `2` per block (total product curvature `4`), sharpness failure at constant `1`, and instantiated expected convergence bound on `Set.Icc (0 : ℝ) 1` over `Fin 2 → ℝ`.

**Main declarations**

- `Optimization.blockFrankWolfeStepSize`, `Optimization.blockConvexUpdate`, `Optimization.productLinearForm`: open-loop block step size, single-block convex update, and summed product linear functional.
- `Optimization.blockFrankWolfeGap`, `Optimization.frankWolfeGap_pi_eq_sum_blockFrankWolfeGap`, `Optimization.frankWolfeGap_pi_eq_sum_of_isLinearMin`, `Optimization.sub_le_sum_block_gap`: coordinate-block Frank–Wolfe duality gap and additive decomposition over `Set.univ.pi M`.
- `Optimization.HasBlockJaggiCurvatureOn`, `Optimization.blockJaggiCurvature`, `Optimization.productJaggiCurvature`, `Optimization.hasBlockJaggiCurvatureOn_blockJaggiCurvature`, `Optimization.hasBlockJaggiCurvatureOn_of_hasJaggiCurvatureOn`: block-coordinate and total product Jaggi curvature predicates and supremum constants.
- `Optimization.uniformBCFWPathPMF`, `Optimization.integral_uniformBCFWPathPMF`, `Optimization.uniformBCFWIter`, `Optimization.uniformBCFWIter_mem_pi`, `Optimization.uniformBCFW_one_step_expected_sub_le`, `Optimization.expected_sub_le_of_uniformBCFW`: uniform block-sampling path measure, trajectory feasibility, one-step expected recurrence, and global sublinear convergence rate.
- `Optimization.hasBlockJaggiCurvatureOn_fin2_sum_sq`, `Optimization.not_hasBlockJaggiCurvatureOn_fin2_sum_sq_one`, `Optimization.blockJaggiCurvature_fin2_sum_sq`, `Optimization.productJaggiCurvature_fin2_sum_sq`, `Optimization.expected_sq_norm_le_uniformBCFW_fin2`: two-block sharpness and non-vacuity witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, close match* — Additive product gap decomposition, curvature bounds, one-step expected descent recurrence, and O(n / (k + 2n)) expected suboptimality rate. (54 declarations; Lacoste-Julien, Jaggi, Schmidt & Pletscher 2013; Frank & Wolfe 1956; Freund & Grigas 2014)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Lacoste-Julien, Jaggi, Schmidt & Pletscher 2013](https://openalex.org/W2964262905), *Block-Coordinate Frank-Wolfe Optimization for Structural SVMs*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Freund & Grigas 2014](https://doi.org/10.1007/s10107-014-0841-6), *New analysis and results for the Frank–Wolfe method*


### Osokin Non-Uniformity Measure and Gap-Adaptive Block-Coordinate Frank–Wolfe

`PaperLib.Optimization.FrankWolfe.GapSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/GapSampling.lean) · 48 public theorems · 7 definitions · 1,115 lines

Flags: 2 formalization caveats

Gap-adaptive block-coordinate Frank–Wolfe (BCFW) theory on Cartesian products `Set.univ.pi M ⊆ ∀ i : Fin n, E i` of convex subsets in real vector spaces, following Osokin, Alayrac, Lukasewitz, Dokania, and Lacoste-Julien (ICML 2016):

1. **Osokin non-uniformity measure**: `Optimization.l1Normalize` and `Optimization.nonuniformityMeasure`, defined via `ProbabilityTheory.variance` over the uniform probability mass function `ProbabilityTheory.uniformPMF (Fin n)`, together with the discrete uniform variance formula (`Optimization.variance_uniformPMF_fin`), Osokin's `ℓ₂`/`ℓ₁` identity (`Optimization.norm_piLp_two_eq_nonuniformityMeasure_div_sqrt_mul_sum`, `Optimization.nonuniformityMeasure_sq_mul_sum_sq`, `Optimization.nonuniformityMeasure_eq_sqrt_mul_norm_div_sum`), unit-to-`√n` range bounds, constant/spike/scaling properties, and the `n ^ (1 / 6)` threshold equivalence.
2. **Gap-proportional block sampling distribution**: `Optimization.gapSamplingPMF`, normalizing coordinatewise positive parts `max (g i) 0` and falling back to `ProbabilityTheory.uniformPMF` when `∑ j, max (g j) 0 = 0`, with exact probability mass and Bochner expectation formulas.
3. **Gap-rescaled open-loop step sizes and adaptive BCFW convergence**: `Optimization.osokinGapStepSize`, `Optimization.blockLinearGapVec`, general adaptive sample-path iterates `Optimization.adaptiveBCFWIter`, conditional gap-sampling path laws `Optimization.gapBCFWPathPMF`, one-step expected suboptimality recurrence `Optimization.gapBCFW_one_step_expected_sub_le`, and the global convergence theorem `Optimization.expected_sub_le_of_gapBCFW` (with `osokinGapStepSize` and exact block line-search corollaries).
4. **Concrete non-degenerate witnesses and unscaled-step sharpness**: asymmetric two-block spike witnesses on `Fin 2 → ℝ`, instantiated `O(1 / k)` convergence on `[0, 1]^2`, and a four-block quadratic counterexample `Optimization.exists_unscaled_step_gt_osokin_bound` showing failure of the Osokin bound under unscaled `blockFrankWolfeStepSize`.

**Main declarations**

- `Optimization.l1Normalize`, `Optimization.nonuniformityMeasure`, `Optimization.variance_uniformPMF_fin`, `Optimization.norm_piLp_two_eq_nonuniformityMeasure_div_sqrt_mul_sum`, `Optimization.nonuniformityMeasure_sq_mul_sum_sq`, `Optimization.nonuniformityMeasure_eq_sqrt_mul_norm_div_sum`, `Optimization.nonuniformityMeasure_mem_Icc`, `Optimization.nonuniformityMeasure_const`, `Optimization.nonuniformityMeasure_single`, `Optimization.nonuniformityMeasure_smul`, `Optimization.sqrt_div_cube_le_one_iff`, `Optimization.nonuniformityMeasure_div_cube_le_sqrt`: non-uniformity measure and its Euclidean-norm and extremal identities.
- `Optimization.gapSamplingPMF`, `Optimization.gapSamplingPMF_of_sum_eq_zero`, `Optimization.gapSamplingPMF_of_sum_pos`, `Optimization.integral_gapSamplingPMF_of_sum_pos`, `Optimization.integral_gapSamplingPMF_of_sum_eq_zero`: gap-proportional block sampling PMF.
- `Optimization.osokinGapStepSize`, `Optimization.osokinGapStepSize_mem_Icc`, `Optimization.blockLinearGapVec`, `Optimization.adaptiveBCFWIter`, `Optimization.gapBCFWPathPMF`, `Optimization.integral_gapBCFWPathPMF_succ`, `Optimization.adaptiveBCFWIter_mem_pi`, `Optimization.gapBCFW_one_step_expected_sub_le`, `Optimization.expected_sub_le_of_gapBCFW`, `Optimization.expected_sub_le_of_osokinGapStepSize`, `Optimization.expected_sub_le_of_exactLineSearch_gapBCFW`: gap-adaptive BCFW trajectories and expected primal suboptimality bounds.
- `Optimization.nonuniformityMeasure_fin2_asym_eq_sqrt_two`, `Optimization.gapSamplingPMF_fin2_asym_apply_zero`, `Optimization.expected_sq_norm_le_osokinGapBCFW_fin2`, `Optimization.exists_unscaled_step_gt_osokin_bound`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Variance and ℓ₂/ℓ₁ non-uniformity identities, gap-sampling expectation formulas, and O(1 / k) adaptive BCFW expected convergence bounds. (48 declarations; Osokin, Alayrac, Lukasewitz et al. 2016; Lacoste-Julien, Jaggi, Schmidt & Pletscher 2013)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Osokin, Alayrac, Lukasewitz et al. 2016](https://openalex.org/W2416555906), *Minding the Gaps for Block Frank-Wolfe Optimization of Structured SVMs*; [Lacoste-Julien, Jaggi, Schmidt & Pletscher 2013](https://openalex.org/W2964262905), *Block-Coordinate Frank-Wolfe Optimization for Structural SVMs*


### Frank–Wolfe Exact Line Search, Short-Step Rule, Quadratic Coincidence, and Scaling Invariance

`PaperLib.Optimization.FrankWolfe.LineSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/LineSearch.lean) · 54 public theorems · 5 definitions · 780 lines

Flags: 1 formalization caveat

Projection-free conditional-gradient (Frank–Wolfe) trajectories on real inner product spaces with exact segment line search and closed-form `L`-smooth short-step sizes:

1. **Linear-minimization oracle and trajectory predicates**: `Optimization.IsLinearMinOracle`, `Optimization.frankWolfeShortStep`, `Optimization.IsFrankWolfeSeq`, `Optimization.IsExactLineSearchFW`, and `Optimization.IsShortStepFW`, with complete `_def`, `_iff`, and `@[simp]` boundary evaluations.
2. **Feasibility, monotone descent, and compact existence**: convex feasibility of all iterates, unit-interval membership of `frankWolfeShortStep`, monotone objective decrease for exact line search and for short-step trajectories under `TauCeti.HasLipschitzGrad`, and trajectory existence from any initial point in a compact convex domain.
3. **Isotropic quadratic coincidence and affine/scaling invariances**: exact equivalence between `IsExactLineSearchFW` and `IsShortStepFW` on any convex set for isotropic quadratics `z ↦ μ / 2 * ‖z - q‖ ^ 2 + c₀` (`0 < μ`), preimage invariance under adjoint-paired linear equivalences, positive objective rescaling, and closed-ball radius homothety.
4. **Concrete witnesses on `ℝ`**: one-step jump from `-1` to `1` on `Set.Icc (-1) 1` for `z ↦ (z - 1) ^ 2`, contrasted with the stationary non-solution `t ↦ -1` and `L = 0` sharpness.

**Main declarations**

- `Optimization.IsLinearMinOracle`, `Optimization.isLinearMinOracle_def`, `Optimization.isLinearMinOracle_iff`, `Optimization.isLinearMinOracle_zero_iff`, `Optimization.IsLinearMinOracle.inner_sub_nonneg`: linear-minimization oracle predicate and basic inner-product consequences.
- `Optimization.frankWolfeShortStep`, `Optimization.frankWolfeShortStep_def`, `Optimization.frankWolfeShortStep_self`, `Optimization.frankWolfeShortStep_zero_grad`, `Optimization.frankWolfeShortStep_mem_Icc`: `L`-smooth Frank–Wolfe short-step rule on `[0, 1]`.
- `Optimization.IsFrankWolfeSeq`, `Optimization.IsExactLineSearchFW`, `Optimization.IsShortStepFW`: conditional-gradient trajectory predicates with exact segment line search and short-step rule.
- `Optimization.IsFrankWolfeSeq.mem`, `Optimization.IsExactLineSearchFW.mem`, `Optimization.IsShortStepFW.mem`, `Optimization.IsExactLineSearchFW.apply_succ_le`, `Optimization.IsExactLineSearchFW.antitone`, `Optimization.frankWolfeShortStep_sufficient_decrease`, `Optimization.IsShortStepFW.apply_succ_le`, `Optimization.IsShortStepFW.antitone`, `Optimization.exists_isExactLineSearchFW_of_isCompact_continuousOn`, `Optimization.exists_isExactLineSearchFW_of_isCompact`, `Optimization.exists_isShortStepFW_of_isCompact`: feasibility, descent, and compact existence.
- `Optimization.isExactLineSearchFW_iff_isShortStepFW_isotropicQuad`, `Optimization.isExactLineSearchFW_iff_isShortStepFW_norm_sub_sq`: coincidence of exact line search and short-step Frank–Wolfe on isotropic quadratics over any convex set.
- `Optimization.isLinearMinOracle_preimage_iff`, `Optimization.isFrankWolfeSeq_preimage_iff`, `Optimization.isExactLineSearchFW_preimage_iff`, `Optimization.isExactLineSearchFW_const_mul_add_iff`, `Optimization.isExactLineSearchFW_const_mul_iff`, `Optimization.isShortStepFW_const_mul_iff`, `Optimization.isExactLineSearchFW_closedBall_homothety_iff`, `Optimization.isShortStepFW_closedBall_homothety_iff`: linear-equivalence, objective-scaling, and closed-ball homothety invariances.
- `Optimization.isExactLineSearchFW_icc_sq_sub_one`, `Optimization.isShortStepFW_icc_sq_sub_one`, `Optimization.not_isExactLineSearchFW_icc_const_neg_one`, `Optimization.not_isShortStepFW_icc_const_neg_one`, `Optimization.isShortStepFW_zero_icc_const_neg_one`: positive, negative, and `L = 0` sharpness witnesses on `Set.Icc (-1 : ℝ) 1`.

**Literature-linked results**

- *theorem, close match* — Feasibility, monotone descent, compact trajectory existence, isotropic quadratic coincidence of exact line search and short step, and affine/scaling invariances. (54 declarations; Frank & Wolfe 1956; Levitin & Polyak 1966; Dunn 1979; Freund & Grigas 2014)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Levitin & Polyak 1966](https://doi.org/10.1016/0041-5553(66)90114-5), *Constrained minimization methods*; [Dunn 1979](https://doi.org/10.1137/0317015), *Rates of Convergence for Conditional Gradient Algorithms Near Singular and Nonsingular Extremals*; [Freund & Grigas 2014](https://doi.org/10.1007/s10107-014-0841-6), *New analysis and results for the Frank–Wolfe method*


### Luo–Zhang Parabolic Frank–Wolfe Attainment Theorem

`PaperLib.Optimization.FrankWolfe.Parabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/Parabolic.lean) · 14 public theorems · 2 definitions · 1,320 lines

The Luo–Zhang attainment theorem for quadratic functions bounded below on the intersection of a convex polyhedron and a convex quadratic sublevel set (Luo and Zhang, *Comput. Optim. Appl.* 13, 1999, 87–110), together with the $4$-dimensional two-paraboloid sharpness witness showing that intersecting two convex quadratic sublevel sets can destroy quadratic attainment despite closed orthogonal projections, proven under standard Lean axioms.

**Main declarations**

- `Optimization.exists_isMinOn_isQuadFun_of_isConvexPolyhedron_sublevel_quad`: Luo–Zhang parabolic Frank–Wolfe theorem: every quadratic function bounded below on `{x ∈ P | g x ≤ 0}`, where `P` is a convex polyhedron and `g` is a convex quadratic function in a finite-dimensional real inner product space, attains its global minimum on `{x ∈ P | g x ≤ 0}`.
- `Optimization.twoParaboloidSet4`, `Optimization.twoParaboloidObstructionQuad`, and `Optimization.twoParaboloid_obstruction_witness` (with supporting properties): $4$-dimensional two-paraboloid sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Luo–Zhang parabolic Frank–Wolfe attainment theorem on polyhedron–convex-quadric intersections and four-dimensional two-paraboloid sharpness counterexample. (14 declarations; Luo & Zhang 1999; Frank & Wolfe 1956)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Luo & Zhang 1999](https://doi.org/10.1023/a:1008652705980), *On Extensions of the Frank-Wolfe Theorems*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*


### Asymptotic Attainment on Parabolic Sections of Polyhedra

`PaperLib.Optimization.FrankWolfe.ParabolicSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/ParabolicSection.lean) · 2 public theorems · 0 definitions · 1,072 lines

Attainment of the global infimum for quadratic functions and cubic-parabolic section objectives $h(y) = (\tfrac{1}{2} \langle y, Q y \rangle + \langle q_1, y \rangle + c_g) \ell(y) + f_0(y)$ bounded below on closed exterior-complete subsets $S \subseteq P$ of a convex polyhedron $P$ (meaning $P \setminus B(0, R_0) \subseteq S$ for some $R_0 \in \mathbb{R}$), where $Q$ is symmetric positive definite, $\ell$ is affine and nonnegative on $P$, and $f_0$ is quadratic.

**Main declarations**

- `PaperLib.Optimization.exists_isMinOn_quad_of_polyhedron_compl_ball`: global minimum attainment for quadratic functions bounded below on $P$ over closed exterior-complete subsets $S \subseteq P$ of a convex polyhedron $P$.
- `PaperLib.Optimization.exists_isMinOn_parabolic_section`: global minimum attainment for cubic-parabolic section objectives bounded below on closed exterior-complete subsets $S \subseteq P$ of a convex polyhedron $P$.

**Literature-linked results**

- *theorem, close match* — Global infimum attainment for quadratic and cubic-parabolic section objectives bounded below on closed exterior-complete subsets of convex polyhedra. (2 declarations; Luo & Zhang 1999; Frank & Wolfe 1956; Belousov & Klatte 2002)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Luo & Zhang 1999](https://doi.org/10.1023/a:1008652705980), *On Extensions of the Frank-Wolfe Theorems*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Belousov & Klatte 2002](https://doi.org/10.1023/a:1014813701864), *A Frank-Wolfe type theorem for convex polynomial programs*


### Kummer's Parametric Quadratic Programming Theorem and Motzkin Subspace Slice Lemma

`PaperLib.Optimization.FrankWolfe.ParametricCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/ParametricCone.lean) · 23 public theorems · 3 definitions · 1,431 lines

Flags: 1 formalization caveat

Parametric quadratic optimization over finitely generated (polyhedral) pointed convex cones in finite-dimensional real inner product spaces (Kummer 1977; Bank–Guddat–Klatte–Kummer–Tammer 1983, Theorem 5.5.1), attainment for quadratic functions on Minkowski sums `K + D` of compact sets and finitely generated cones, the Motzkin subspace slice lemma, and stability of `K + D` sets under finite intersections, Cartesian products, affine images, and affine preimages.

**Main declarations**

- `Optimization.quadConeDomain`, `Optimization.quadConeDomain_def`, `Optimization.mem_quadConeDomain_iff`, `Optimization.quadConeVal`, `Optimization.quadConeVal_def`: effective domain and optimal value function of `q_c(x) = ⟪c, x⟫_ℝ + (1 / 2) * ⟪x, G x⟫_ℝ` on `D`.
- `Optimization.quadConeDomain_eq_empty_of_exists_neg`: emptiness of `quadConeDomain D G` when `⟪x₀, G x₀⟫_ℝ < 0` for some `x₀ ∈ D`.
- `Optimization.quadConeDomain_eq_setOf_of_forall_nonneg`, `Optimization.exists_fg_pointedCone_quadConeDomain_of_forall_nonneg`, `Optimization.isConvexPolyhedron_quadConeDomain_of_forall_nonneg`: recession characterization and finite generation / polyhedrality of `quadConeDomain D G` when `0 ≤ ⟪x, G x⟫_ℝ` on `D`.
- `Optimization.exists_isMinOn_quad_cone_of_mem_quadConeDomain`, `Optimization.convex_quadConeDomain`, `Optimization.concaveOn_quadConeVal`, `Optimization.continuousOn_quadConeVal`: attainment, concavity, and relative continuity of `quadConeVal D G` on `quadConeDomain D G`.
- `Optimization.exists_isMinOn_isQuadFun_of_isCompact_add_fg`: attainment for quadratic functions bounded below on `K + (D : Set E)` with `K` compact and `D.FG`.
- `Optimization.fg_inf_ofSubmodule`, `Optimization.exists_isCompact_sub_inter_submodule_add_fg`: Motzkin subspace slice decomposition `(K + D) ∩ L = K₀ + (D ∩ L)` with `K₀ ⊆ L` compact.
- `Optimization.IsCompactAddFGPointedCone`, `Optimization.isCompactAddFGPointedCone_def`, `Optimization.isCompactAddFGPointedCone_iff`, `Optimization.isCompactAddFGPointedCone_univ`, `Optimization.IsCompactAddFGPointedCone.inter`, `Optimization.IsCompactAddFGPointedCone.biInter`, `Optimization.IsCompactAddFGPointedCone.prod`, `Optimization.IsCompactAddFGPointedCone.image_affineMap`, `Optimization.IsCompactAddFGPointedCone.preimage_affineMap`: stability of `K + D` sets.
- `Optimization.not_mem_quadConeDomain_lorentzIceCreamCone`: $3$-dimensional Lorentz ice-cream cone sharpness witness using `PaperLib.Geometry.Convex.lorentzIceCreamCone`.

**Literature-linked results**

- *theorem, close match* — Kummer–Bank–Guddat–Klatte–Tammer parametric cone QP attainment/concavity/polyhedrality theorems, Motzkin subspace slice lemma, and K + D stability. (23 declarations; Bank, Guddat, Klatte et al. 1982; Frank & Wolfe 1956; Robinson 1981)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Robinson 1981](https://doi.org/10.1007/bfb0120929), *Some continuity properties of polyhedral multifunctions*


### Active-Face Piecewise-Linear Selection for Polyhedral Quadratic Programs

`PaperLib.Optimization.FrankWolfe.PolyhedralSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/PolyhedralSelection.lean) · 1 public theorems · 0 definitions · 293 lines

Finite family of linear selection maps parameterized by active constraint index subsets solving parametric polyhedral quadratic programs $\min \{ \langle c, w \rangle + \tfrac{1}{2} \langle w, G w \rangle : M w \le r \}$ on finite-dimensional real inner product spaces, proven under standard Lean axioms.

**Main declarations**

- `Optimization.exists_linearMap_selector_polyhedral_qp`: finite family of linear selection maps parameterized by active constraint subsets solving parametric polyhedral quadratic programs $\min \{ \langle c, w \rangle + \tfrac{1}{2} \langle w, G w \rangle : M w \le r \}$.

**Literature-linked results**

- *theorem, close match* — Existence of a finite active-face family of linear selection maps solving parametric polyhedral quadratic programs. (1 declaration; Bank, Guddat, Klatte et al. 1982; Robinson 1981; Bemporad, Morari, Dua & Pistikopoulos 2002; Luo & Zhang 1999)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Robinson 1981](https://doi.org/10.1007/bfb0120929), *Some continuity properties of polyhedral multifunctions*; [Bemporad, Morari, Dua & Pistikopoulos 2002](https://doi.org/10.1016/s0005-1098(01)00174-1), *The explicit linear quadratic regulator for constrained systems*; [Luo & Zhang 1999](https://doi.org/10.1023/a:1008652705980), *On Extensions of the Frank-Wolfe Theorems*


### Quadratic and Polynomial Functions and the Belousov–Klatte Attainment Theorem

`PaperLib.Optimization.FrankWolfe.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/Polynomial.lean) · 35 public theorems · 4 definitions · 1,409 lines

Coordinate-free quadratic and polynomial functions on real modules, operator and Euclidean matrix characterizations, univariate and multivariate ray rigidity, the Belousov–Klatte convex polynomial attainment and sublevel projection theorem, and low-dimensional positive and sharpness benchmarks.

**Main declarations**

- `Optimization.IsQuadFun`: coordinate-free real quadratic functions `f x = (1 / 2) * B x x + ℓ x + c` for symmetric bilinear `B`, with `isQuadFun_def`, `isQuadFun_iff`, `isQuadFun_iff_exists_bilinear`, `isQuadFun_iff_exists_isSymmetric`, `isQuadFun_euclideanSpace_iff`, algebraic and affine-composition closure, `isQuadFun_norm_sq_affineMap`, and `IsQuadFun.continuous`.
- `Optimization.IsPolynomialFun`: coordinate-free real polynomial functions `f x = MvPolynomial.eval (φ x) p` along linear coordinate maps `φ : E →ₗ[ℝ] (Fin n → ℝ)`, with `isPolynomialFun_def`, `isPolynomialFun_iff`, `isPolynomialFun_euclideanSpace_iff`, `isPolynomialFun_real_iff`, ring and affine-composition closure, `IsQuadFun.isPolynomialFun`, and `IsPolynomialFun.continuous`.
- `Optimization.eval_eq_eval_zero_of_bddBelow_of_bddAbove_Ici`, `Optimization.exists_affine_of_convexOn_of_bddAbove_Ici`, `Optimization.eq_zero_of_isPolynomialFun_of_isOpen`: univariate ray rigidity for bounded and upper-bounded convex polynomials on `[0, ∞)`, and the open-set identity theorem for `IsPolynomialFun`.
- `Optimization.exists_isMinOn_isPolynomialFun_of_forall_isClosed_starProjection`, `Optimization.isClosed_starProjection_polynomial_sublevel`: Belousov–Klatte attainment and closed-projection sublevel stability for convex polynomials on sets whose orthogonal projections are all closed.
- `Optimization.quartic_sublevel_and_min_euclideanSpace`, `Optimization.exp_coord_not_isPolynomialFun_and_no_min`: planar quartic attainment witness vs. transcendental convex exponential non-attainment witness.

**Literature-linked results**

- *theorem, exact match* — Ray rigidity of bounded-above convex polynomials and the Belousov–Klatte attainment and closed-projection theorem for convex polynomial programs. (35 declarations; Belousov & Klatte 2002; Frank & Wolfe 1956; Luo & Zhang 1999)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Belousov & Klatte 2002](https://doi.org/10.1023/a:1014813701864), *A Frank-Wolfe type theorem for convex polynomial programs*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Luo & Zhang 1999](https://doi.org/10.1023/a:1008652705980), *On Extensions of the Frank-Wolfe Theorems*


### Strongly Convex Sets, Ball Intersections, and Smooth Convex Sets

`PaperLib.Optimization.FrankWolfe.StronglyConvexSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FrankWolfe/StronglyConvexSet.lean) · 49 public theorems · 3 definitions · 754 lines

Supporting-ball geometry of `α`-strongly convex sets, `α`-ball-intersection sets, and `β`-smooth convex sets in real inner product spaces following Vial (1983), Polovinkin (1996), and Goncharov and Ivanov (2017), together with closed Euclidean ball characterizations and two-dimensional positive and negative benchmark witnesses.

**Main declarations**

- `Optimization.IsStronglyConvexSet`, `Optimization.isStronglyConvexSet_def`, `Optimization.isStronglyConvexSet_iff`, `Optimization.IsStronglyConvexSet.{pos,nonneg,isClosed,convex,subset_closedBall,mono}`: outer supporting-ball definition of `α`-strongly convex sets (`X ⊆ B_α(x - α • n)` for every `x ∈ frontier X` and unit normal `n ∈ PaperLib.Optimization.hilbertNormalCone X x`) and outer-radius monotonicity.
- `Optimization.IsBallIntersectionSet`, `Optimization.isBallIntersectionSet_def`, `Optimization.isBallIntersectionSet_iff`, `Optimization.IsBallIntersectionSet.{pos,nonneg,exists_centers,isClosed,convex, isStronglyConvexSet}`, `Optimization.IsStronglyConvexSet.isBallIntersectionSet`, `Optimization.isStronglyConvexSet_iff_isBallIntersectionSet`: representation `X = ⋂ c ∈ C, Metric.closedBall c α` (`C.Nonempty`) and Hilbert-projection equivalence with bounded `α`-strongly convex sets in nontrivial complete real inner product spaces.
- `Optimization.IsSmoothConvexSet`, `Optimization.isSmoothConvexSet_def`, `Optimization.isSmoothConvexSet_iff`, `Optimization.IsSmoothConvexSet.{pos,nonneg,isClosed,convex,closedBall_subset,anti}`: inner supporting-ball definition of `β`-smooth convex sets (`B_β(x - β • n) ⊆ X` for every `x ∈ frontier X` and unit normal `n ∈ PaperLib.Optimization.hilbertNormalCone X x`) and inner-radius antitonicity.
- `Optimization.norm_sub_sub_smul_sq_sub_sq`, `Optimization.mem_closedBall_sub_smul_iff`: quadratic characterization of supporting-ball membership.
- `Optimization.sub_eq_smul_of_mem_sphere_hilbertNormalCone_closedBall`, `Optimization.sub_smul_eq_of_mem_sphere_hilbertNormalCone_closedBall`, `Optimization.sub_eq_smul_of_mem_frontier_hilbertNormalCone_closedBall`, `Optimization.sub_smul_eq_of_mem_frontier_hilbertNormalCone_closedBall`, `Optimization.mem_hilbertNormalCone_closedBall_and_norm_eq_one_iff`, `Optimization.isStronglyConvexSet_closedBall`, `Optimization.isBallIntersectionSet_closedBall`, `Optimization.exists_centers_subset_closedBall`, `Optimization.isSmoothConvexSet_closedBall`, `Optimization.diam_closedBall_of_nontrivial`: unit-normal uniqueness on spheres, `R`-strong convexity, `R`-ball-intersection representation, `R`-smoothness, and diameter `2 * R` of closed Euclidean balls `Metric.closedBall c R`.
- `Optimization.isStronglyConvexSet_unitClosedBall_fin2`, `Optimization.isBallIntersectionSet_unitClosedBall_fin2`, `Optimization.isSmoothConvexSet_unitClosedBall_fin2`, `Optimization.diam_unitClosedBall_fin2`, `Optimization.isClosed_unitSquare_fin2`, `Optimization.convex_unitSquare_fin2`, `Optimization.isCompact_unitSquare_fin2`, `Optimization.nonempty_unitSquare_fin2`, `Optimization.not_isStronglyConvexSet_unitSquare_fin2`, `Optimization.not_isSmoothConvexSet_unitSquare_fin2`, `Optimization.unitSquare_fin2_not_stronglyConvex_or_smooth`: domain-authentic two-dimensional witnesses contrasting `Metric.closedBall 0 1` with the closed unit square `[-1, 1]^2` in `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Equivalence of bounded α-strongly convex sets with α-ball intersections, supporting-ball quadratic characterizations, and closed-ball / unit-square witnesses. (49 declarations; Vial 1983; Polovinkin 1996; Goncharov & Ivanov 2017; Levitin & Polyak 1966)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*; [Polovinkin 1996](https://doi.org/10.1070/sm1996v187n02abeh000111), *Strongly convex analysis*; [Goncharov & Ivanov 2017](https://doi.org/10.1007/978-3-319-51500-7_12), *Strong and Weak Convexity of Closed Sets in a Hilbert Space*; [Levitin & Polyak 1966](https://doi.org/10.1016/0041-5553(66)90114-5), *Constrained minimization methods*


