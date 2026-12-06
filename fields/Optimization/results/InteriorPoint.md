# Interior Point

Area `PaperLib.Optimization.InteriorPoint` of DeepMind's PaperLib: 11 modules, 575 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CanonicalBarrier` | 52 | Logarithmically Homogeneous Canonical Cone Barriers |
| `InfeasibleComplexity` | 31 | Infeasible Path-Following Complexity and Inexact Neighbourhood Preservation |
| `InverseBarrier` | 58 | Inverse Barrier Smoothness and First-Order Descent Recurrences |
| `LogBarrier` | 37 | Piecewise $C^1$ Quadratic-Extended Logarithmic Barriers |
| `LogCentralPath` | 27 | Central-Path Existence, Uniqueness, Stability, and Newton Direction Bounds for LDIPM |
| `LogDomainConvergence` | 17 | Global Convergence and Finite Termination of the Guarded Longstep LDIPM |
| `LogDomainQP` | 35 | Log-Domain Interior-Point Method for Convex Quadratic Programming |
| `LogPenalty` | 40 | Vector Quadratic-Extended Logarithmic Penalties, $C^2$ Regularity, and Indicator Convergence |
| `SelfConcordant` | 106 | Nesterov–Nemirovskii Self-Concordant Functions, Dikin Ellipsoids, and Descent Bounds |
| `SemidefiniteNT` | 74 | Nesterov--Todd Scaling via Cholesky--SVD, Schur Complement Matrices, and DIMACS SDP Measures |
| `StandardFormQP` | 98 | Standard-Form Primal–Dual Convex Quadratic Programming Interior-Point Foundations |

### Logarithmically Homogeneous Canonical Cone Barriers

`PaperLib.Optimization.InteriorPoint.CanonicalBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/CanonicalBarrier.lean) · 52 public theorems · 7 definitions · 929 lines

Flags: 2 formalization caveats

Normed-space theory of Nesterov–Nemirovskii `ν`-canonical barriers on proper cones (`ProperCone`), together with canonical logarithmic barriers on the nonnegative orthant and the symmetric positive semidefinite cone:

1. **Cone interior geometry and `ProperCone.IsCanonicalBarrier`**: positive-dilation invariance `smul_mem_interior`, cone absorption `add_mem_interior_left` / `add_mem_interior_right`, convexity `convex_interior`, `IsSalient.zero_notMem_interior`, and `IsCanonicalBarrier`.
2. **Euler differential identities, `1 ≤ ν`, and continuous linear pullback**: homogeneity of `fderiv`, directional Hessian identities, gradient Cauchy–Schwarz bound `abs_fderiv_le`, unconditional `0 ∉ interior K`, `one_le_nu`, `nu_unique`, and Slater pullback `comp_continuousLinearMap`.
3. **Cone monotonicity and local-norm bounds on `K`**: `fderiv_nonpos_of_mem`, `fderiv_sub_self_le`, `localNorm_le_neg_fderiv_of_mem`, and `localNorm_sub_self_le`.
4. **Canonical orthant and semidefinite logarithmic barriers**: `ProperCone.orthantLogBarrier` on `EuclideanSpace ℝ ι` and `ProperCone.psdLogBarrier` on `Matrix.SymmFrobenius n`, with explicit derivative formulas, canonical barrier theorems, and nontrivial `Fin 2` / `[Nontrivial E]` witnesses.

**Main declarations**

- Cone interior & definition: `ProperCone.smul_mem_interior`, `ProperCone.smul_mem_interior_iff`, `ProperCone.add_mem_interior_left`, `ProperCone.add_mem_interior_right`, `ProperCone.convex_interior`, `ProperCone.IsSalient.zero_notMem_interior`, `ProperCone.IsCanonicalBarrier`, `ProperCone.isCanonicalBarrier_def`, `ProperCone.isCanonicalBarrier_iff`.
- Differential identities, `1 ≤ ν` & pullback: `ProperCone.IsCanonicalBarrier.fderiv_smul`, `ProperCone.IsCanonicalBarrier.fderiv_self`, `ProperCone.IsCanonicalBarrier.hessianForm_self_right`, `ProperCone.IsCanonicalBarrier.hessianForm_self_left`, `ProperCone.IsCanonicalBarrier.hessianForm_self`, `ProperCone.IsCanonicalBarrier.localNorm_self`, `ProperCone.IsCanonicalBarrier.abs_fderiv_le`, `ProperCone.IsCanonicalBarrier.zero_notMem_interior`, `ProperCone.IsCanonicalBarrier.one_le_nu`, `ProperCone.IsCanonicalBarrier.nu_unique`, `ProperCone.interior_comap_eq_preimage_interior`, `ProperCone.isSolid_comap`, `ProperCone.IsCanonicalBarrier.comp_continuousLinearMap`.
- Cone monotonicity & local-norm bounds: `ProperCone.IsCanonicalBarrier.fderiv_nonpos_of_mem`, `ProperCone.IsCanonicalBarrier.fderiv_sub_self_le`, `ProperCone.IsCanonicalBarrier.localNorm_le_neg_fderiv_of_mem`, `ProperCone.IsCanonicalBarrier.localNorm_sub_self_le`, `ProperCone.IsCanonicalBarrier.max_nu_neg_fderiv_eq`, `ProperCone.IsCanonicalBarrier.localNorm_sub_self_le_add_fderiv`.
- Orthant & SDP logarithmic barriers and witnesses: `ProperCone.orthantLogBarrier`, `ProperCone.fderiv_orthantLogBarrier`, `ProperCone.hessianForm_orthantLogBarrier`, `ProperCone.isClosedSelfConcordantOn_orthantLogBarrier`, `ProperCone.isCanonicalBarrier_orthantLogBarrier`, `ProperCone.psdLogBarrier`, `ProperCone.fderiv_psdLogBarrier`, `ProperCone.hessianForm_psdLogBarrier`, `ProperCone.hessianForm_psdLogBarrier_self`, `ProperCone.thirdDerivForm_psdLogBarrier_self`, `ProperCone.isClosedSelfConcordantOn_psdLogBarrier`, `ProperCone.isCanonicalBarrier_psdLogBarrier`, `ProperCone.isCanonicalBarrier_orthantLogBarrier_fin_two`, `ProperCone.isCanonicalBarrier_psdLogBarrier_fin_two`, `ProperCone.not_isCanonicalBarrier_orthantLogBarrier_one`, `ProperCone.not_isCanonicalBarrier_top`, `ProperCone.not_isCanonicalBarrier_bot`, `ProperCone.exists_isCanonicalBarrier_of_nontrivial`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Nesterov & Todd 1997](https://doi.org/10.1287/moor.22.1.1), *Self-Scaled Barriers and Interior-Point Methods for Convex Programming*; [Nesterov & Todd 1998](https://doi.org/10.1137/s1052623495290209), *Primal-Dual Interior-Point Methods for Self-Scaled Cones*


### Infeasible Path-Following Complexity and Inexact Neighbourhood Preservation

`PaperLib.Optimization.InteriorPoint.InfeasibleComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/InfeasibleComplexity.lean) · 31 public theorems · 4 definitions · 1,453 lines

Reusable central-path neighbourhood preservation and polynomial iteration-complexity theory for primal–dual interior-point methods, complementing `StandardFormQP`:

1. **Inexact-direction neighbourhood preservation**: explicit minimum stepsize `minInexactStepsize`, positivity/upper bounds (`minInexactStepsize_pos`, `minInexactStepsize_le_one`, `minInexactStepsize_lt_inv`), relative-ratio quadratic bounds (`abs_mul_le_of_relRatio_le`, `abs_dotProduct_le_of_relRatio_le`), and full-step neighbourhood/Armijo/lower-complementarity preservation (`inexact_step_inequalities`).
2. **Wright Chapter 6 infeasible LP complexity**: orthogonal ray alignment (`infeasible_ray_orthogonality`), iterate `ℓ₁` norm bound `wrightC1` (`wright_lemma_6_3`), scaled Newton-direction norm and second-order bounds `wrightC2` (`wright_lemma_6_5`), and infeasible neighbourhood preservation and complementarity decrease for `wrightMinStepsize` (`wright_lemma_6_7`).
3. **Generic starting-point `O(n³)` bound & geometric Armijo complexity**: explicit box-start bounds `generic_start_wrightC1_le`, `generic_start_wrightC2_le`, and `generic_start_wrightMinStepsize_ge`, geometric decay `armijo_geometric_decay`, logarithmic iteration complexity `armijo_geometric_iter_bound`, and concrete `Fin 2` non-vacuity and sharpness witnesses.

**Main declarations**

- Inexact-direction stepsize & neighbourhood preservation: `Optimization.InteriorPoint.minInexactStepsize`, `Optimization.InteriorPoint.minInexactStepsize_def`, `Optimization.InteriorPoint.minInexactStepsize_pos`, `Optimization.InteriorPoint.minInexactStepsize_le_one`, `Optimization.InteriorPoint.minInexactStepsize_lt_inv`, `Optimization.InteriorPoint.abs_mul_le_of_relRatio_le`, `Optimization.InteriorPoint.abs_dotProduct_le_of_relRatio_le`, `Optimization.InteriorPoint.inexact_step_inequalities`.
- Wright Chapter 6 infeasible LP lemmas: `Optimization.InteriorPoint.wrightC1`, `Optimization.InteriorPoint.wrightC1_def`, `Optimization.InteriorPoint.wrightC2`, `Optimization.InteriorPoint.wrightC2_def`, `Optimization.InteriorPoint.infeasible_ray_orthogonality`, `Optimization.InteriorPoint.wright_lemma_6_3`, `Optimization.InteriorPoint.wright_lemma_6_5`, `Optimization.InteriorPoint.wrightMinStepsize`, `Optimization.InteriorPoint.wrightMinStepsize_def`, `Optimization.InteriorPoint.wrightMinStepsize_pos`, `Optimization.InteriorPoint.wrightMinStepsize_le_one`, `Optimization.InteriorPoint.wright_lemma_6_7`.
- Generic starting-point `O(n³)` & Armijo geometric complexity: `Optimization.InteriorPoint.generic_start_wrightC1_le`, `Optimization.InteriorPoint.generic_start_wrightC2_le`, `Optimization.InteriorPoint.generic_start_wrightMinStepsize_ge`, `Optimization.InteriorPoint.armijo_geometric_decay`, `Optimization.InteriorPoint.armijo_geometric_iter_bound`.
- Concrete witnesses: `Optimization.InteriorPoint.exists_inexact_step_fin_two`, `Optimization.InteriorPoint.exists_not_inexact_step_of_sigma_ge_fin_two`, `Optimization.InteriorPoint.exists_wright_step_fin_two`, `Optimization.InteriorPoint.exists_not_wright_step_beyond_minStepsize_fin_two`, `Optimization.InteriorPoint.exists_armijo_geometric_iter_bound`, `Optimization.InteriorPoint.exists_not_armijo_geometric_before_bound`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Nesterov & Todd 1998](https://doi.org/10.1137/s1052623495290209), *Primal-Dual Interior-Point Methods for Self-Scaled Cones*


### Inverse Barrier Smoothness and First-Order Descent Recurrences

`PaperLib.Optimization.InteriorPoint.InverseBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/InverseBarrier.lean) · 58 public theorems · 5 definitions · 828 lines

Flags: 2 formalization caveats

This module develops real-Hilbert-space optimization infrastructure for inverse barrier potentials `x ↦ -(g x)⁻¹` and first-order descent recurrences: smooth quadratic descent, convex smooth Bregman co-coercivity, interior local Lipschitz gradient bounds, Engel / harmonic squared-norm inequalities, sublevel Bregman co-coercivity for single and finite-sum inverse barriers, telescoping / Nesterov `O(1/k)` / geometric contraction recurrences, Davis's `o(1/k)` running-minimum rate, and a convexity sharpness counterexample.

**Main declarations**

- `TauCeti.le_add_inner_add_div_two_mul_norm_sq`, `TauCeti.norm_grad_sub_sq_div_two_mul_le_bregman`, `TauCeti.inner_add_norm_grad_sub_sq_div_two_mul_le_sub`, `TauCeti.norm_le_of_hasGradientAt_of_dist_le_on`, `TauCeti.norm_le_of_hasGradientAt_of_lipschitzOnWith`: smoothness, Bregman co-coercivity, and local Lipschitz gradient bounds via `HasGradientAt`.
- `TauCeti.norm_add_sq_div_add_le`, `TauCeti.norm_sum_sq_div_sum_le`: Engel / harmonic squared-norm inequalities on seminormed additive groups.
- `TauCeti.invBarrier`, `TauCeti.invBarrierGrad`, `TauCeti.hasGradientAt_invBarrier`, `TauCeti.convexOn_invBarrier`, `TauCeti.invBarrier_sub_sub_inner_nonneg`, `TauCeti.invBarrier_bregman_ge_of_sublevel_sharp`, `TauCeti.invBarrier_bregman_ge_of_sublevel`: single-constraint inverse barrier calculus and sublevel Bregman co-coercivity.
- `TauCeti.sumInvBarrier`, `TauCeti.sumInvBarrierGrad`, `TauCeti.hasGradientAt_sumInvBarrier`, `TauCeti.convexOn_sumInvBarrier`, `TauCeti.sumInvBarrier_nonneg_of_neg`, `TauCeti.invBarrier_le_sumInvBarrier_of_neg`, `TauCeti.sumInvBarrier_bregman_ge_of_sublevel_sharp`, `TauCeti.sumInvBarrier_bregman_ge_of_sublevel`: finite-sum inverse barrier calculus and sublevel Bregman co-coercivity.
- `TauCeti.summable_of_succ_sub_le_neg_mul`, `TauCeti.tsum_le_div_of_succ_sub_le_neg_mul`, `TauCeti.tendsto_zero_of_succ_sub_le_neg_mul`, `TauCeti.le_div_one_add_mul_of_succ_le_sub_mul_sq`, `TauCeti.le_inv_mul_of_succ_le_sub_mul_sq`, `TauCeti.le_one_sub_pow_mul_of_succ_le`, `TauCeti.one_sub_pow_mul_le_of_div_mul_log_le`, `TauCeti.runningMin`, `TauCeti.tendsto_mul_runningMin_atTop_zero_of_summable`, `TauCeti.isLittleO_runningMin_one_div_of_summable`, `TauCeti.isLittleO_runningMin_one_div_of_succ_sub_le_neg_mul`: first-order descent recurrences and Davis's `o(1/k)` running-minimum rate.
- `TauCeti.not_convexOn_invBarrier_id`: convexity sharpness counterexample when the constraint changes sign.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Bazaraa, Sherali & Shetty 2005](https://doi.org/10.1002/0471787779), *Nonlinear Programming*; [Fiacco & McCormick 1968](https://openalex.org/W2014746566), *Nonlinear Programming: Sequential Unconstrained Minimization Techniques*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Piecewise $C^1$ Quadratic-Extended Logarithmic Barriers

`PaperLib.Optimization.InteriorPoint.LogBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/LogBarrier.lean) · 37 public theorems · 3 definitions · 637 lines

This module develops the one-dimensional piecewise $C^1$ quadratic-extended logarithmic barrier potential and its multi-constraint maximum over finite constraint families:

1. **Piecewise $C^1$ quadratic-extended log-barrier**: `Optimization.quadLogBarrier` and `Optimization.quadLogBarrierDeriv` splice the classical logarithmic barrier $h \mapsto -\varepsilon \log h$ on $(l, \infty)$ with a matching quadratic polynomial on $(-\infty, l]$, yielding a globally $C^1$ function on $\mathbb{R}$ for every threshold $l > 0$ (`Optimization.hasDerivAt_quadLogBarrier`, `Optimization.contDiff_one_quadLogBarrier`).
2. **Monotonicity, convexity, and global $L$-smoothness**: for $\varepsilon \ge 0$ and $l > 0$, the barrier is antitone (strictly antitone for $\varepsilon > 0$), convex (strictly convex for $\varepsilon > 0$), satisfies the boundary lower bound $-\varepsilon \log l + \frac{3}{2}\varepsilon$ on $(-\infty, 0]$, and has a globally $(\varepsilon / l^2)$-Lipschitz derivative (`Optimization.lipschitzWith_quadLogBarrierDeriv`), contrasting with the classical logarithmic barrier $h \mapsto -\varepsilon \log h$ whose derivative blows up near $0$ (`Optimization.not_lipschitzOnWith_neg_mul_log_Ioi`).
3. **Multi-constraint maximum barrier**: `Optimization.maxQuadLogBarrier` aggregates a finite nonempty family of constraint values via `Finset.sup'`, equals the barrier evaluated at `Finset.inf'` for $\varepsilon \ge 0$ and $l > 0$, preserves continuity, preserves convexity when composed with concave constraint functions on a convex set, and is invariant under index permutations.
4. **Non-vacuity and sharpness witnesses**: concrete evaluations at $\varepsilon = 1, l = 1$ and counterexamples at $\varepsilon = -1, l = 1$ showing that convexity and antitonicity fail without $\varepsilon \ge 0$.

**Main declarations**

- `Optimization.quadLogBarrier`, `Optimization.quadLogBarrier_def`, `Optimization.quadLogBarrier_of_lt`, `Optimization.quadLogBarrier_of_le`, `Optimization.quadLogBarrier_at_threshold`, `Optimization.quadLogBarrier_zero_eps`, `Optimization.quadLogBarrier_mul`.
- `Optimization.quadLogBarrierDeriv`, `Optimization.quadLogBarrierDeriv_def`, `Optimization.quadLogBarrierDeriv_of_lt`, `Optimization.quadLogBarrierDeriv_of_le`, `Optimization.quadLogBarrierDeriv_at_threshold`.
- `Optimization.hasDerivAt_quadLogBarrier`, `Optimization.deriv_quadLogBarrier`, `Optimization.continuous_quadLogBarrierDeriv`, `Optimization.contDiff_one_quadLogBarrier`, `Optimization.continuous_quadLogBarrier`.
- `Optimization.quadLogBarrierDeriv_nonpos`, `Optimization.quadLogBarrierDeriv_neg`, `Optimization.antitone_quadLogBarrier`, `Optimization.strictAnti_quadLogBarrier`, `Optimization.monotone_quadLogBarrierDeriv`, `Optimization.convexOn_univ_quadLogBarrier`, `Optimization.strictConvexOn_univ_quadLogBarrier`, `Optimization.lipschitzWith_quadLogBarrierDeriv`, `Optimization.not_lipschitzOnWith_neg_mul_log_Ioi`, `Optimization.quadLogBarrier_ge_of_nonpos`.
- `Optimization.maxQuadLogBarrier`, `Optimization.maxQuadLogBarrier_def`, `Optimization.le_maxQuadLogBarrier`, `Optimization.maxQuadLogBarrier_le_iff`, `Optimization.maxQuadLogBarrier_eq_quadLogBarrier_inf'`, `Optimization.continuous_maxQuadLogBarrier`, `Optimization.convexOn_maxQuadLogBarrier_of_concaveOn`, `Optimization.maxQuadLogBarrier_comp_equiv`.
- `Optimization.quadLogBarrier_one_one_one`, `Optimization.quadLogBarrierDeriv_one_one_one`, `Optimization.quadLogBarrier_one_one_zero`, `Optimization.not_convexOn_univ_quadLogBarrier_neg_one`, `Optimization.not_antitone_quadLogBarrier_neg_one`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Ben-Tal & Zibulevsky 1997](https://doi.org/10.1137/s1052623493259215), *Penalty/Barrier Multiplier Methods for Convex Programming Problems*; [Polyak 1992](https://doi.org/10.1007/bf01586050), *Modified barrier functions (theory and methods)*; [Fiacco & McCormick 1968](https://openalex.org/W2014746566), *Nonlinear Programming: Sequential Unconstrained Minimization Techniques*


### Central-Path Existence, Uniqueness, Stability, and Newton Direction Bounds for LDIPM

`PaperLib.Optimization.InteriorPoint.LogCentralPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/LogCentralPath.lean) · 27 public theorems · 5 definitions · 952 lines

Foundational central-path and potential-reduction theory for the log-domain interior-point method (LDIPM) on inequality-constrained convex quadratic programs:

- Hyperbolic-cosine central-path potential `Optimization.InteriorPoint.coshPotential` ($\psi(x) = e^x + e^{-x} - 2$) and vector potential `Optimization.InteriorPoint.centralPathPotential` ($\Psi(\gamma, \gamma^*) = \sum_i \psi(\gamma_i - \gamma^*_i)$).
- Existence and uniqueness of the log-domain central path $(z^*(\eta), \gamma^*(\eta))$ for every $\eta > 0$ under $H \succeq 0$, strict primal feasibility, bounded feasible sublevel sets, and $A^\top A + H \succ 0$ (`Optimization.InteriorPoint.exists_isLogDomainCentralPath`, `Optimization.InteriorPoint.unique_isLogDomainCentralPath`, `Optimization.InteriorPoint.existsUnique_isLogDomainCentralPath`).
- Exact algebraic $\eta$-stability (`Optimization.InteriorPoint.centralPathPotential_change_le`, `Optimization.InteriorPoint.norm_sub_centralPath_le`, `Optimization.InteriorPoint.centralPathPotential_change_shift_le`).
- Quadratic residual identity and norm bound for the log-domain Newton direction (`Optimization.InteriorPoint.centralPath_newtonDir_identity`, `Optimization.InteriorPoint.centralPath_newtonDir_sum_le_zero`, `Optimization.InteriorPoint.norm_newtonDir_le_of_potential`, `Optimization.InteriorPoint.norm_newtonDir_le_half_of_potential`).

**Public declarations** (extracted from source; the module docstring lists none)

`coshPotential`, `coshPotential_def`, `coshPotential_neg`, `coshPotential_eq_sq`, `coshPotential_eq_zero_iff`, `sq_le_coshPotential`, `sinh_sq_eq_coshPotential`, `real_sinh_sq_eq_coshPotential`, `coshPotential_add_le`, `centralPathPotential`, `centralPathPotential_def`, `centralPathPotential_comm`, `centralPathPotential_eq_zero_iff`, `coshPotential_le_centralPathPotential`, `sq_sub_le_centralPathPotential`, `exists_isLogDomainCentralPath`, `centralPathPotential_change_le`, `unique_isLogDomainCentralPath`, `existsUnique_isLogDomainCentralPath`, `norm_sub_centralPath_le`, `centralPathPotential_change_shift_le`, `centralPath_newtonDir_identity`, `centralPath_newtonDir_sum_le_zero`, `norm_newtonDir_le_of_potential`, `norm_newtonDir_le_half_of_potential`

**Sources**: [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Permenter 2023](https://doi.org/10.1007/s11590-022-01952-z), *Log-domain interior-point methods for convex quadratic programming*


### Global Convergence and Finite Termination of the Guarded Longstep LDIPM

`PaperLib.Optimization.InteriorPoint.LogDomainConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/LogDomainConvergence.lean) · 17 public theorems · 6 definitions · 1,328 lines

Flags: 1 formalization caveat

Convergence analysis and finite termination of the guarded longstep log-domain interior-point method (LDIPM) for inequality-constrained convex quadratic programs on canonical `Matrix` carriers:

- Pointwise scalar descent inequality `Optimization.InteriorPoint.coshPotential_damped_step_le` and damped Newton central-path potential contraction `Optimization.InteriorPoint.centralPathPotential_damped_newton_le`.
- Euclidean and $\ell_\infty$ norm bounds on the constant Newton direction component `Optimization.InteriorPoint.sum_sq_logDomainNewtonDirConst_le` and `Optimization.InteriorPoint.norm_logDomainNewtonDirConst_le`, together with the guaranteed $\eta$-reduction ratio `Optimization.InteriorPoint.longstepDropRatio` and `Optimization.InteriorPoint.exists_le_mul_norm_logDomainNewtonDir_le_one`.
- Explicit zero-floor counterexample `Optimization.InteriorPoint.longstepStep_eq_zero_counterexample` showing that the unguarded `Optimization.InteriorPoint.longstepStep` can collapse $\eta$ to $0$ in a single step.
- Guarded longstep update `Optimization.InteriorPoint.longstepGuardedStep`, trajectory `Optimization.InteriorPoint.longstepGuardedIter`, stopping-time selector `Optimization.InteriorPoint.longstepGuardedStopIter`, global finite termination theorem `Optimization.InteriorPoint.longstepGuardedIter_terminates`, and constructive output guarantee `Optimization.InteriorPoint.longstepGuardedStopIter_spec`.

**Public declarations** (extracted from source; the module docstring lists none)

`coshPotential_damped_step_le`, `centralPathPotential_damped_newton_le`, `sum_sq_logDomainNewtonDirConst_le`, `norm_logDomainNewtonDirConst_le`, `longstepDropRatio`, `longstepDropRatio_def`, `norm_logDomainNewtonDir_drop_le_one`, `exists_le_mul_norm_logDomainNewtonDir_le_one`, `longstepStep_eq_zero_counterexample`, `longstepGuardedStep`, `longstepGuardedStep_def`, `longstepGuardedIter`, `longstepGuardedIter_add_of_stopped`, `longstepGuardedIter_terminates`, `longstepGuardedStopIter`, `longstepGuardedStopIter_def`, `longstepGuardedStopIter_spec`

**Sources**: [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Permenter 2023](https://doi.org/10.1007/s11590-022-01952-z), *Log-domain interior-point methods for convex quadratic programming*


### Log-Domain Interior-Point Method for Convex Quadratic Programming

`PaperLib.Optimization.InteriorPoint.LogDomainQP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/LogDomainQP.lean) · 35 public theorems · 13 definitions · 839 lines

Flags: 1 formalization caveat

Foundational definitions and theorems for the log-domain interior-point method (LDIPM) of Permenter (2021) for inequality-constrained convex quadratic programs $\min_{z} \frac{1}{2} z^\top H z + c^\top z$ subject to $A z + b \ge 0$ over canonical `Matrix` carriers on $\mathbb{R}$:

- Positive-definite diagonal log-domain scaling `Optimization.InteriorPoint.logDomainScaling` ($\Phi(\gamma) = \mathrm{diag}(e^{2\gamma})$) and normal-equation matrix `Optimization.InteriorPoint.logDomainNormalMatrix` ($A^\top \Phi(\gamma) A + H$).
- Log-domain central-path equations `Optimization.InteriorPoint.IsLogDomainCentralPath` and linearized log-domain Newton step equations `Optimization.InteriorPoint.IsLogDomainNewtonStep`.
- Closed-form Newton primal iterate `Optimization.InteriorPoint.logDomainNewtonPrimal` and Newton direction `Optimization.InteriorPoint.logDomainNewtonDir`, with existence, uniqueness, and equivalence (`Optimization.InteriorPoint.isLogDomainNewtonStep_iff_eq`).
- Primal-dual feasibility, complementarity residual identity $\lVert s \circ \lambda \rVert_1 = \eta (m - \lVert d \rVert_2^2)$, and weak-duality suboptimality bound $\frac{1}{2} z^\top H z + c^\top z \le \frac{1}{2} (z')^\top H z' + c^\top z' + m \eta$ whenever $\lVert d \rVert_\infty \le 1$ (`Optimization.InteriorPoint.logDomain_primalDualFeasible_of_norm_le_one`, `Optimization.InteriorPoint.logDomain_suboptimality_bound_of_norm_le_one`).
- Affine parameterization of $d(\gamma, \eta)$ in $\eta^{-1/2}$, exact $2m$-inequality characterization of $\lVert d(\gamma, \eta) \rVert_\infty \le 1$, longstep penalty update `Optimization.InteriorPoint.longstepEtaStar`, and output suboptimality upon termination.

**Main declarations**

- `Optimization.InteriorPoint.logDomainScaling`, `Optimization.InteriorPoint.logDomainNormalMatrix`, `Optimization.InteriorPoint.posDef_logDomainNormalMatrix`.
- `Optimization.InteriorPoint.IsLogDomainCentralPath`, `Optimization.InteriorPoint.IsLogDomainNewtonStep`, `Optimization.InteriorPoint.logDomainNewtonPrimal`, `Optimization.InteriorPoint.logDomainNewtonDir`, `Optimization.InteriorPoint.isLogDomainNewtonStep_iff_eq`.
- `Optimization.InteriorPoint.logDomainDualVar`, `Optimization.InteriorPoint.logDomainPrimalSlack`, `Optimization.InteriorPoint.logDomain_primalDualFeasible_of_norm_le_one`, `Optimization.InteriorPoint.logDomain_suboptimality_bound_of_norm_le_one`.
- `Optimization.InteriorPoint.logDomainNewtonDirConst`, `Optimization.InteriorPoint.logDomainNewtonDirSlope`, `Optimization.InteriorPoint.logDomainNewtonDir_eq_const_add_invSqrt`, `Optimization.InteriorPoint.norm_logDomainNewtonDir_le_one_iff`, `Optimization.InteriorPoint.longstepEtaStar`, `Optimization.InteriorPoint.longstepStep`, `Optimization.InteriorPoint.longstepIter`, `Optimization.InteriorPoint.longstep_output_feasible_and_suboptimal`, `Optimization.InteriorPoint.logDomain_witness_fin2`.

**Sources**: [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Permenter 2023](https://doi.org/10.1007/s11590-022-01952-z), *Log-domain interior-point methods for convex quadratic programming*


### Vector Quadratic-Extended Logarithmic Penalties, $C^2$ Regularity, and Indicator Convergence

`PaperLib.Optimization.InteriorPoint.LogPenalty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/LogPenalty.lean) · 40 public theorems · 2 definitions · 865 lines

This module extends `Optimization.quadLogBarrier` (`PaperLib.Optimization.InteriorPoint.LogBarrier`) with:

1. **Vector extension (`Optimization.vecQuadLogBarrier`)**: coordinatewise sum $\sum_{i=1}^m \phi_{\varepsilon, a}(x_i)$ on `Fin m → ℝ` (and `EuclideanSpace ℝ (Fin m)`), preserving scaling, continuity, $C^1$/$C^2$ smoothness, explicit Fréchet derivatives and Euclidean gradients, and convexity on `Set.univ`.
2. **Symmetric boundary penalty property**: for $\varepsilon \ge 0, a > 0$, $2 \phi_{\varepsilon, a}(0) \le \phi_{\varepsilon, a}(x) + \phi_{\varepsilon, a}(-x)$, with equality iff $x = 0$ when $\varepsilon > 0$ (scalar and vector).
3. **$C^2$ regularity (`Optimization.quadLogBarrierSecondDeriv`, `Optimization.contDiff_two_quadLogBarrier`)**: for $a > 0$, the piecewise second derivative matches across $x = a$, giving global $C^2$ regularity on $\mathbb{R}$, while failing to be three times differentiable at $x = a$.
4. **Asymptotic indicator convergence**: as $\varepsilon_k \to 0$, $a_k \to 0$ ($a_k > 0$), $\varepsilon_k \log a_k \to 0$, and (for negative arguments) $a_k^2 / \varepsilon_k \to 0$ with $\varepsilon_k > 0$, the barrier converges pointwise (scalar and vector) and in trajectory integrals $\int_0^T$ along continuous curves $g \colon [0, T] \to \mathbb{R}^m$ to the indicator of $[0, \infty)^m$, with explicit non-vacuity and rate-sharpness witnesses.

**Main declarations**

- `Optimization.vecQuadLogBarrier`, `Optimization.vecQuadLogBarrier_def`, `Optimization.vecQuadLogBarrier_apply`, `Optimization.vecQuadLogBarrier_zero_eps`, `Optimization.vecQuadLogBarrier_mul`, `Optimization.continuous_vecQuadLogBarrier`, `Optimization.contDiff_one_vecQuadLogBarrier`, `Optimization.contDiff_two_vecQuadLogBarrier`, `Optimization.convexOn_univ_vecQuadLogBarrier`, `Optimization.continuous_vecQuadLogBarrier_euclidean`, `Optimization.contDiff_one_vecQuadLogBarrier_euclidean`, `Optimization.contDiff_two_vecQuadLogBarrier_euclidean`, `Optimization.convexOn_univ_vecQuadLogBarrier_euclidean`, `Optimization.hasFDerivAt_vecQuadLogBarrier`, `Optimization.hasGradientAt_vecQuadLogBarrier_euclidean`, `Optimization.gradient_vecQuadLogBarrier_euclidean`.
- `Optimization.two_mul_quadLogBarrier_zero_le_add_neg`, `Optimization.two_mul_quadLogBarrier_zero_eq_add_neg_iff`, `Optimization.two_mul_vecQuadLogBarrier_zero_le_add_neg`, `Optimization.two_mul_vecQuadLogBarrier_zero_eq_add_neg_iff`.
- `Optimization.quadLogBarrierSecondDeriv`, `Optimization.quadLogBarrierSecondDeriv_def`, `Optimization.quadLogBarrierSecondDeriv_of_lt`, `Optimization.quadLogBarrierSecondDeriv_of_le`, `Optimization.hasDerivAt_quadLogBarrierDeriv`, `Optimization.deriv_quadLogBarrierDeriv`, `Optimization.continuous_quadLogBarrierSecondDeriv`, `Optimization.contDiff_one_quadLogBarrierDeriv`, `Optimization.contDiff_two_quadLogBarrier`.
- `Optimization.tendsto_quadLogBarrier_zero_of_nonneg`, `Optimization.tendsto_quadLogBarrier_atTop_of_neg`, `Optimization.tendsto_vecQuadLogBarrier_zero_of_nonneg`, `Optimization.tendsto_vecQuadLogBarrier_atTop_of_exists_neg`, `Optimization.tendsto_integral_vecQuadLogBarrier_zero_of_nonneg`, `Optimization.tendsto_integral_vecQuadLogBarrier_atTop_of_exists_neg`.
- `Optimization.not_differentiableAt_quadLogBarrierSecondDeriv_one`, `Optimization.not_contDiffAt_three_quadLogBarrier_one`, `Optimization.tendsto_quadLogBarrier_inv_add_two_zero`, `Optimization.tendsto_quadLogBarrier_inv_add_two_one`, `Optimization.tendsto_quadLogBarrier_inv_add_two_neg_one`, `Optimization.tendsto_quadLogBarrier_sq_inv_add_two_neg_one`, `Optimization.not_tendsto_quadLogBarrier_sq_inv_add_two_atTop`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bazaraa, Sherali & Shetty 2005](https://doi.org/10.1002/0471787779), *Nonlinear Programming*; [Ben-Tal & Zibulevsky 1997](https://doi.org/10.1137/s1052623493259215), *Penalty/Barrier Multiplier Methods for Convex Programming Problems*; [Polyak 1992](https://doi.org/10.1007/bf01586050), *Modified barrier functions (theory and methods)*; [Fiacco & McCormick 1968](https://openalex.org/W2014746566), *Nonlinear Programming: Sequential Unconstrained Minimization Techniques*


### Nesterov–Nemirovskii Self-Concordant Functions, Dikin Ellipsoids, and Descent Bounds

`PaperLib.Optimization.InteriorPoint.SelfConcordant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/SelfConcordant.lean) · 106 public theorems · 8 definitions · 1,475 lines

Flags: 2 formalization caveats

Normed-space foundations for Nesterov–Nemirovskii self-concordant optimization:

1. Auxiliary functions `nesterovOmega` / `nesterovOmegaStar`, sharp bounds, Fenchel step identity, and Zhao–Freund quadratic-gap recurrences.
2. Directional forms `hessianForm` and `thirdDerivForm`, `localNorm`, `dikinBall`, and `IsSelfConcordantOn` / `IsClosedSelfConcordantOn`.
3. Dikin inclusion (`dikinBall_one_subset`), universal models (`add_nesterovOmega_le`, `le_add_nesterovOmegaStar`), affine/sum/scaling closure, `-Real.log`, and `[Nontrivial E]` witnesses.

**Main declarations**

- `Optimization.InteriorPoint.nesterovOmega`, `Optimization.InteriorPoint.nesterovOmegaStar`, `Optimization.InteriorPoint.div_two_mul_one_add_le_nesterovOmega`, `Optimization.InteriorPoint.div_three_le_nesterovOmega`, `Optimization.InteriorPoint.div_five_point_three_le_nesterovOmega`, `Optimization.InteriorPoint.div_two_sub_le_nesterovOmegaStar`, `Optimization.InteriorPoint.nesterovOmegaStar_le_div_two_mul_one_sub`, `Optimization.InteriorPoint.fenchel_step_nesterovOmegaStar`, `Optimization.InteriorPoint.zhaoFreund_quad_gap_le`, `Optimization.InteriorPoint.zhaoFreund_inf_gap_le`, `Optimization.InteriorPoint.zhaoFreund_exists_min_gap_le`, `Optimization.InteriorPoint.hessianForm`, `Optimization.InteriorPoint.thirdDerivForm`, `Optimization.InteriorPoint.localNorm`, `Optimization.InteriorPoint.dikinBall`, `Optimization.InteriorPoint.IsSelfConcordantOn`, `Optimization.InteriorPoint.IsClosedSelfConcordantOn`, `Optimization.InteriorPoint.IsSelfConcordantOn.hessianForm_add_smul_ge`, `Optimization.InteriorPoint.IsSelfConcordantOn.add_nesterovOmega_le`, `Optimization.InteriorPoint.IsClosedSelfConcordantOn.dikinBall_one_subset`, `Optimization.InteriorPoint.IsClosedSelfConcordantOn.le_add_nesterovOmegaStar`, `Optimization.InteriorPoint.IsSelfConcordantOn.comp_affine`, `Optimization.InteriorPoint.IsClosedSelfConcordantOn.comp_affine`, `Optimization.InteriorPoint.IsSelfConcordantOn.sum`, `Optimization.InteriorPoint.IsClosedSelfConcordantOn.sum`, `Optimization.InteriorPoint.IsSelfConcordantOn.const_mul`, `Optimization.InteriorPoint.IsClosedSelfConcordantOn.const_mul`, `Optimization.InteriorPoint.isClosedSelfConcordantOn_neg_log`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Sun & Tran-Dinh 2018](https://doi.org/10.1007/s10107-018-1282-4), *Generalized self-concordant functions: a recipe for Newton-type methods*


### Nesterov--Todd Scaling via Cholesky--SVD, Schur Complement Matrices, and DIMACS SDP Measures

`PaperLib.Optimization.InteriorPoint.SemidefiniteNT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/SemidefiniteNT.lean) · 74 public theorems · 20 definitions · 1,419 lines

Flags: 2 formalization caveats

This module develops the computational Nesterov--Todd scaling algebra, the symmetric Schur complement matrix, and the standard primal-max / dual-min semidefinite programming pair with Mittelmann's DIMACS error measures over `Matrix.SymmFrobenius`:

1. **Cholesky/Gram + SVD Nesterov--Todd scaling (`ntSvdFactor`, `ntSvdScaling`)**: explicit scaling factor `ntSvdFactor L_X V σ = L_X * V * diagonal (fun i ↦ (√(σ i))⁻¹)` and metric `ntSvdScaling G = G * Gᵀ`, invertibility (`isUnit_ntSvdFactor`), simultaneous diagonal congruences `Gᵀ * S * G = diagonal σ` (`ntSvdFactor_transpose_mul_mul`) and `G⁻¹ * X * G⁻¹ᵀ = diagonal σ` (`inv_ntSvdFactor_mul_mul_inv_transpose`), positive definiteness (`posDef_ntSvdScaling`), quadratic transport `W * S * W = X` (`ntSvdScaling_mul_mul_ntSvdScaling`), uniqueness identification with `Matrix.sdpNtMatrixW X S` (`ntSvdScaling_eq_sdpNtMatrixW`), and unconditional existence from `X.PosDef` and `S.PosDef` (`exists_ntSvdFactor_of_posDef`).
2. **Schur complement matrix & symmetric Kronecker bridge (`sdpSchurMatrix`)**: symmetry (`sdpSchurMatrix_isSymm`), quadratic form expansion (`dotProduct_sdpSchurMatrix_mulVec`), positive semidefiniteness (`posSemidef_sdpSchurMatrix`), positive definiteness under `LinearIndependent ℝ A` (`posDef_sdpSchurMatrix`), and exact bridge to `Matrix.symmKronecker` via `Matrix.svec` (`sdpSchurMatrix_eq_svec_symmKronecker`).
3. **Standard primal-max / dual-min SDP pair & DIMACS error measures**: linear constraint operator `sdpApply`, adjoint `sdpAdjoint`, adjointness (`inner_sdpApply_eq`), feasibility and optimality (`IsSdpMaxPrimalFeasible`, `IsSdpMinDualFeasible`, `IsSdpPrimalDualOptimal`), weak duality and gap identity (`sdp_weak_duality`, `sdp_gap_eq`), equivalence bridges to `CuttingPlane` (`isSdpMaxPrimalFeasible_iff_matrix`, `isSdpMinDualFeasible_iff_matrix`), empty-guarded minimum eigenvalue `symmMinEigenvalue`, DIMACS error measures `dimacsErr1`--`dimacsErr6` and `dimacsTol`, nonnegativity, exact gap-minus-complementarity decomposition (`sdp_gap_sub_comp_eq`), sharp `|err₅ - err₆|` bound (`abs_dimacsErr5_sub_dimacsErr6_le`), zero-tolerance KKT characterization (`dimacsTol_eq_zero_iff`), and concrete `Fin 2` non-vacuity and sharpness witnesses.

**Main declarations**

- `Optimization.InteriorPoint.ntSvdFactor`, `Optimization.InteriorPoint.ntSvdScaling`, `Optimization.InteriorPoint.isUnit_ntSvdFactor`, `Optimization.InteriorPoint.ntSvdFactor_transpose_mul_mul`, `Optimization.InteriorPoint.inv_ntSvdFactor_mul_mul_inv_transpose`, `Optimization.InteriorPoint.posDef_ntSvdScaling`, `Optimization.InteriorPoint.ntSvdScaling_mul_mul_ntSvdScaling`, `Optimization.InteriorPoint.ntSvdScaling_eq_sdpNtMatrixW`, `Optimization.InteriorPoint.exists_ntSvdFactor_of_posDef`.
- `Optimization.InteriorPoint.sdpSchurMatrix`, `Optimization.InteriorPoint.sdpSchurMatrix_isSymm`, `Optimization.InteriorPoint.dotProduct_sdpSchurMatrix_mulVec`, `Optimization.InteriorPoint.posSemidef_sdpSchurMatrix`, `Optimization.InteriorPoint.posDef_sdpSchurMatrix`, `Optimization.InteriorPoint.sdpSchurMatrix_eq_svec_symmKronecker`.
- `Optimization.InteriorPoint.sdpApply`, `Optimization.InteriorPoint.sdpAdjoint`, `Optimization.InteriorPoint.inner_sdpApply_eq`, `Optimization.InteriorPoint.IsSdpMaxPrimalFeasible`, `Optimization.InteriorPoint.IsSdpMinDualFeasible`, `Optimization.InteriorPoint.IsSdpPrimalDualOptimal`, `Optimization.InteriorPoint.sdp_gap_eq`, `Optimization.InteriorPoint.sdp_weak_duality`, `Optimization.InteriorPoint.isSdpMaxPrimalFeasible_iff_matrix`, `Optimization.InteriorPoint.isSdpMinDualFeasible_iff_matrix`, `Optimization.InteriorPoint.symmMinEigenvalue`, `Optimization.InteriorPoint.dimacsErr1`, `Optimization.InteriorPoint.dimacsErr2`, `Optimization.InteriorPoint.dimacsErr3`, `Optimization.InteriorPoint.dimacsErr4`, `Optimization.InteriorPoint.dimacsErr5`, `Optimization.InteriorPoint.dimacsErr6`, `Optimization.InteriorPoint.dimacsTol`, `Optimization.InteriorPoint.sdp_gap_sub_comp_eq`, `Optimization.InteriorPoint.abs_dimacsErr5_sub_dimacsErr6_le`, `Optimization.InteriorPoint.dimacsTol_eq_zero_iff`.
- Witnesses: `Optimization.InteriorPoint.exists_ntSvd_witness_fin_two`, `Optimization.InteriorPoint.exists_sdpSchurMatrix_witness_fin_two`, `Optimization.InteriorPoint.exists_dimacs_optimal_witness_fin_two`, `Optimization.InteriorPoint.exists_dimacs_feasible_nonoptimal_witness_fin_two`.

**Sources**: [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Mittelmann 2003](https://doi.org/10.1007/s10107-002-0355-5), *An independent benchmarking of SDP and SOCP solvers*; [Todd, Toh & Tütüncü 1998](https://doi.org/10.1137/s105262349630060x), *On the Nesterov–Todd Direction in Semidefinite Programming*; [Nesterov & Todd 1997](https://doi.org/10.1287/moor.22.1.1), *Self-Scaled Barriers and Interior-Point Methods for Convex Programming*; [Nesterov & Todd 1998](https://doi.org/10.1137/s1052623495290209), *Primal-Dual Interior-Point Methods for Self-Scaled Cones*


### Standard-Form Primal–Dual Convex Quadratic Programming Interior-Point Foundations

`PaperLib.Optimization.InteriorPoint.StandardFormQP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InteriorPoint/StandardFormQP.lean) · 98 public theorems · 18 definitions · 1,050 lines

Flags: 2 formalization caveats

Reusable foundations for primal–dual interior-point methods on standard-form convex quadratic programs $\min \{c^\top x + \tfrac{1}{2} x^\top Q x : A x = b,\; x \ge 0\}$ over finite index types `m` and `n`:

1. **Primal–dual convex QP formulation & weak duality**: primal objective `qpStdPrimalObj`, Wolfe/Dorn dual objective `qpStdDualObj`, primal feasibility `IsQPStdPrimalFeasible`, dual feasibility `IsQPStdDualFeasible`, the exact duality-gap identity `qpStdPrimalObj_sub_qpStdDualObj_eq`, and weak duality `qpStdDualObj_le_qpStdPrimalObj` when `Q.PosSemidef`.
2. **Complementarity, residuals, scaling, and Newton system reductions**: guarded complementarity measure `compMeasure`, primal/dual/complementarity residuals (`primalResidual`, `dualResidual`, `compResidual`), diagonal scaling matrices (`ipmScalingDiag`, `ipmScalingInvDiag`), the three equivalent Newton systems (`IsUnreducedNewtonStep`, `augmentedMatrix` / `IsAugmentedNewtonStep`, `normalMatrix` / `IsNormalNewtonStep`), positive-definiteness of `Q + ipmScalingInvDiag x s` and `normalMatrix Q A x s`, exact reduction equivalences, the linear programming specialization `lp_deltaX_eq`, invertibility `isUnit_augmentedMatrix`, and unique solvability `existsUnique_isUnreducedNewtonStep`.
3. **Symmetric central-path neighbourhood and boundary stepsizes**: Euclidean vector norm `vecNorm`, symmetric $\mathcal{N}_\infty(\gamma, \beta)$ neighbourhood `InCentralPathNbhd`, maximum boundary stepsize `stepToBoundary`, strict positivity and coordinatewise preservation lemmas, and concrete `Fin 2` non-vacuity and sharpness witnesses.

**Main declarations**

- Primal–dual formulation & weak duality: `Optimization.InteriorPoint.qpStdPrimalObj`, `Optimization.InteriorPoint.qpStdDualObj`, `Optimization.InteriorPoint.IsQPStdPrimalFeasible`, `Optimization.InteriorPoint.IsQPStdDualFeasible`, `Optimization.InteriorPoint.qpStdPrimalObj_sub_qpStdDualObj_eq`, `Optimization.InteriorPoint.qpStdDualObj_le_qpStdPrimalObj`.
- Residuals, scaling & Newton systems: `Optimization.InteriorPoint.compMeasure`, `Optimization.InteriorPoint.compMeasure_eq_div`, `Optimization.InteriorPoint.compMeasure_pos`, `Optimization.InteriorPoint.primalResidual`, `Optimization.InteriorPoint.dualResidual`, `Optimization.InteriorPoint.compResidual`, `Optimization.InteriorPoint.ipmScalingDiag`, `Optimization.InteriorPoint.ipmScalingInvDiag`, `Optimization.InteriorPoint.ipmScalingDiag_mul_ipmScalingInvDiag`, `Optimization.InteriorPoint.ipmScalingInvDiag_mul_ipmScalingDiag`, `Optimization.InteriorPoint.ipmScalingDiag_posDef`, `Optimization.InteriorPoint.ipmScalingInvDiag_posDef`, `Optimization.InteriorPoint.IsUnreducedNewtonStep`, `Optimization.InteriorPoint.augmentedMatrix`, `Optimization.InteriorPoint.IsAugmentedNewtonStep`, `Optimization.InteriorPoint.normalMatrix`, `Optimization.InteriorPoint.IsNormalNewtonStep`, `Optimization.InteriorPoint.posDef_add_ipmScalingInvDiag`, `Optimization.InteriorPoint.posDef_normalMatrix`, `Optimization.InteriorPoint.isUnreducedNewtonStep_iff_isAugmentedNewtonStep`, `Optimization.InteriorPoint.isAugmentedNewtonStep_iff_isNormalNewtonStep`, `Optimization.InteriorPoint.lp_deltaX_eq`, `Optimization.InteriorPoint.isUnit_augmentedMatrix`, `Optimization.InteriorPoint.existsUnique_isUnreducedNewtonStep`.
- Neighbourhood, boundary stepsize & witnesses: `Optimization.InteriorPoint.vecNorm`, `Optimization.InteriorPoint.vecNorm_nonneg`, `Optimization.InteriorPoint.vecNorm_smul`, `Optimization.InteriorPoint.vecNorm_add_le`, `Optimization.InteriorPoint.vecNorm_eq_zero_iff`, `Optimization.InteriorPoint.InCentralPathNbhd`, `Optimization.InteriorPoint.stepToBoundary`, `Optimization.InteriorPoint.stepToBoundary_pos`, `Optimization.InteriorPoint.stepToBoundary_le_neg_div`, `Optimization.InteriorPoint.add_smul_pos_of_lt_stepToBoundary`, `Optimization.InteriorPoint.add_smul_pos_fraction`, `Optimization.InteriorPoint.exists_isQPStdPrimalFeasible_fin_two`, `Optimization.InteriorPoint.exists_not_isQPStdPrimalFeasible_fin_two`, `Optimization.InteriorPoint.exists_isQPStdDualFeasible_fin_two`, `Optimization.InteriorPoint.exists_not_isQPStdDualFeasible_fin_two`, `Optimization.InteriorPoint.exists_inCentralPathNbhd_fin_two`, `Optimization.InteriorPoint.exists_not_inCentralPathNbhd_fin_two`, `Optimization.InteriorPoint.exists_posDef_normalMatrix_fin_two`, `Optimization.InteriorPoint.exists_not_posDef_add_ipmScalingInvDiag_fin_two`, `Optimization.InteriorPoint.exists_not_posDef_normalMatrix_fin_two`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*


