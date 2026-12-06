# Geometric Programming

Area `PaperLib.Optimization.GeometricProgramming` of DeepMind's PaperLib: 8 modules, 343 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 44 | Monomials, Posynomials, and Standard-Form Geometric Programs |
| `Coercivity` | 47 | Posynomial Calculus, Strict Convexity, and Coercivity in Exponential Coordinates |
| `Condensation` | 40 | Monomial Condensation and Successive Inner Approximation for Geometric Programming |
| `Defs` | 84 | Geometric Programming: Positive Orthant, Generalized Monomials, Posynomials, and Signomials |
| `Duality` | 7 | Geometric Programming Duality |
| `LogTransform` | 24 | Log-Space Differential Calculus and First-Order Linearization |
| `Posynomial` | 41 | Geometric Programming, Signomials, and Monomial Condensation on the Positive Orthant |
| `SoftMaxAffine` | 56 | Difference-of-Convex Functions, Softmax-Affine Envelopes, and Universal Approximation |

### Monomials, Posynomials, and Standard-Form Geometric Programs

`PaperLib.Optimization.GeometricProgramming.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GeometricProgramming/Basic.lean) · 44 public theorems · 13 definitions · 549 lines

Foundations for geometric programming over an arbitrary finite index type `ι` (`[Fintype ι]`):

1. **Positive orthant and coordinatewise log/exp**: `Optimization.positiveOrthant`, `Optimization.coordExp`, `Optimization.coordLog`, bijectivity between `ι → ℝ` and `Optimization.positiveOrthant ι`, and basic algebraic/order identities.
2. **Monomials and posynomials**: `Optimization.Monomial`, `Optimization.Posynomial`, evaluation (`Monomial.eval`, `Posynomial.eval`), strict positivity on `positiveOrthant ι`, and exact log-space affine and log-sum-exp formulas (`Monomial.log_eval_coordExp`, `Posynomial.log_eval_coordExp`).
3. **Convexity of transformed posynomials and geometric programs**: global convexity of `y ↦ Real.log (p.eval (coordExp y))` (`Posynomial.convexOn_univ_log_eval_coordExp`), convexity of sublevel sets (`Posynomial.convex_sublevel_log_eval_coordExp`), affine hyperplane/half-space convexity for monomials, `Optimization.GeometricProgram`, primal/log-space feasibility and optimality equivalence (`GeometricProgram.isFeasible_coordExp_iff`, `GeometricProgram.isPrimalOpt_coordExp_iff`), and convexity of the transformed GP feasible set (`GeometricProgram.convex_logFeasibleSet`).
4. **Concrete `Fin 2` witnesses**: convexity of a nontrivial two-variable posynomial in log-space and primal non-convexity of a posynomial sublevel set.

**Main declarations**

- `Optimization.positiveOrthant`, `Optimization.positiveOrthant_def`, `Optimization.mem_positiveOrthant_iff`, `Optimization.coordExp`, `Optimization.coordExp_def`, `Optimization.coordExp_apply`, `Optimization.coordExp_mem_positiveOrthant`, `Optimization.coordLog`, `Optimization.coordLog_def`, `Optimization.coordLog_apply`, `Optimization.coordLog_coordExp`, `Optimization.coordExp_coordLog`, `Optimization.coordExp_injective`.
- `Optimization.Monomial`, `Optimization.Monomial.eval`, `Optimization.Monomial.eval_def`, `Optimization.Monomial.eval_pos`, `Optimization.Monomial.eval_coordExp`, `Optimization.Monomial.log_eval_coordExp`, `Optimization.Monomial.eval_coordExp_eq_one_iff`, `Optimization.Monomial.eval_coordExp_le_one_iff`, `Optimization.Monomial.convex_logEqZeroSet`, `Optimization.Monomial.convex_logLeZeroSet`.
- `Optimization.Posynomial`, `Optimization.Posynomial.eval`, `Optimization.Posynomial.eval_def`, `Optimization.Posynomial.eval_pos`, `Optimization.Posynomial.eval_coordExp`, `Optimization.Posynomial.log_eval_coordExp`, `Optimization.Posynomial.log_eval_coordExp_le_iff`, `Optimization.Posynomial.convexOn_univ_log_eval_coordExp`, `Optimization.Posynomial.convex_sublevel_log_eval_coordExp`.
- `Optimization.GeometricProgram`, `Optimization.GeometricProgram.IsFeasible`, `Optimization.GeometricProgram.IsLogFeasible`, `Optimization.GeometricProgram.logFeasibleSet`, `Optimization.GeometricProgram.isFeasible_coordExp_iff`, `Optimization.GeometricProgram.convex_logFeasibleSet`, `Optimization.GeometricProgram.IsPrimalOpt`, `Optimization.GeometricProgram.IsLogOpt`, `Optimization.GeometricProgram.isPrimalOpt_coordExp_iff`.
- `Optimization.exists_nonconvex_primal_posynomial_sublevel_fin2`, `Optimization.exists_convex_log_gp_witness_fin2`.

**Sources**: [Boyd, Kim, Vandenberghe & Hassibi 2007](https://doi.org/10.1007/s11081-007-9001-7), *A tutorial on geometric programming*; [Duffin, Peterson & Zener 1967](https://openalex.org/W1598638350), *Geometric Programming: Theory and Application*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Posynomial Calculus, Strict Convexity, and Coercivity in Exponential Coordinates

`PaperLib.Optimization.GeometricProgramming.Coercivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GeometricProgramming/Coercivity.lean) · 47 public theorems · 1 definitions · 1,258 lines

First- and second-order differential calculus, strict convexity, polar-cone / convex-hull coercivity equivalences, and global minimizer existence/uniqueness for posynomials in exponential coordinates $y \mapsto p(\exp_\iota(y))$ over arbitrary finite index types `ι` and `κ`:

1. **First and second Fréchet derivatives, gradient, and Hessian**:
- `Optimization.dotProductCLM_zero`, `Optimization.dotProductCLM_add`, `Optimization.dotProductCLM_smul`, `Optimization.dotProductCLM_sum`.
- `Optimization.Monomial.contDiff_eval_coordExp`, `Optimization.Monomial.hasFDerivAt_eval_coordExp`, `Optimization.Monomial.fderiv_eval_coordExp`, `Optimization.Monomial.convexOn_univ_eval_coordExp`.
- `Optimization.Posynomial.contDiff_eval_coordExp`, `Optimization.Posynomial.continuous_eval_coordExp`, `Optimization.Posynomial.hasFDerivAt_eval_coordExp`, `Optimization.Posynomial.fderiv_eval_coordExp`, `Optimization.Posynomial.fderiv_eval_coordExp_clm`, `Optimization.Posynomial.fderiv_eval_coordExp_eq_dotProduct`, `Optimization.Posynomial.gradient_eval_coordExp`, `Optimization.Posynomial.hasGradientAt_eval_coordExp_euclidean`, `Optimization.Posynomial.gradient_eval_coordExp_euclidean`, `Optimization.Posynomial.hasFDerivAt_fderiv_eval_coordExp`, `Optimization.Posynomial.fderiv_fderiv_eval_coordExp`, `Optimization.Posynomial.fderiv_fderiv_eval_coordExp_self`, `Optimization.Posynomial.hessian_eval_coordExp_nonneg`, `Optimization.Posynomial.hessian_eval_coordExp_pos_iff`, `Optimization.Posynomial.convexOn_univ_eval_coordExp`.
2. **Strict convexity criterion**:
- `Optimization.Posynomial.strictConvexOn_univ_eval_coordExp_iff`: for finite `κ`, $y \mapsto p(\exp_\iota(y))$ is strictly convex on `Set.univ` if and only if the exponent vectors $\{(p.\mathrm{terms}\,k).\mathrm{exp} \mid k \in \kappa\}$ span $\iota \to \mathbb{R}$.
3. **Polar cone, convex-hull interior, and coercivity equivalence**:
- Finite-family convex-geometric equivalences (`Optimization.polarCone_eq_zero_iff_forall_pos`, `Optimization.polarCone_eq_zero_iff_exists_pos_sup'_dotProduct`, `Optimization.zero_mem_interior_convexHull_iff_polarCone_eq_zero`, `Optimization.zero_mem_interior_convexHull_iff_span_eq_top_and_exists_pos_convex_comb`).
- Posynomial coercivity equivalences (`Optimization.Posynomial.coercive_tfae` and individual equivalences) linking the polar cone $\{z \mid \forall k,\, z \cdot a_k \le 0\} = \{0\}$, origin-in-interior $0 \in \mathrm{int}(\mathrm{conv}\{a_k\})$, cocompact coercivity `Filter.Tendsto (fun y ↦ p.eval (coordExp y)) (Filter.cocompact (ι → ℝ)) Filter.atTop`, norm coercivity `∀ M, ∃ R, ∀ y, R ≤ ‖y‖ → M ≤ p.eval (coordExp y)`, log-space coercivity, exponential radial growth, compact sublevel sets, and existence/uniqueness of unconstrained global minimizers on `Set.univ` and `positiveOrthant ι`.
4. **Concrete `Fin 2` non-vacuity and sharpness witnesses**:
- `Optimization.coercivePosynomialFin2` ($x_0^{-3} + 3 x_0^{-1} x_1^{-2} + x_0 x_1$) and `Optimization.exists_coercive_strictConvex_posynomial_fin2` (strictly convex, coercive, and attaining its unique unconstrained minimum at $y^\star = (\frac{1}{5}\log 6, \frac{1}{5}\log 6)$).
- `Optimization.exists_nonspanning_convex_posynomial_fin2` (rank-1 spanning failure: convex with minimizers, yet neither strictly convex nor coercive).
- `Optimization.exists_spanning_noncoercive_posynomial_fin2` (missing-origin failure: spanning and strictly convex, yet non-coercive with a polar ray along which values converge to $0$).

**Main declarations**

- `Optimization.Posynomial.hasFDerivAt_eval_coordExp`, `Optimization.Posynomial.fderiv_eval_coordExp`, `Optimization.Posynomial.gradient_eval_coordExp`, `Optimization.Posynomial.fderiv_fderiv_eval_coordExp`, `Optimization.Posynomial.fderiv_fderiv_eval_coordExp_self`, `Optimization.Posynomial.convexOn_univ_eval_coordExp`, `Optimization.Posynomial.strictConvexOn_univ_eval_coordExp_iff`.
- `Optimization.zero_mem_interior_convexHull_iff_polarCone_eq_zero`, `Optimization.zero_mem_interior_convexHull_iff_span_eq_top_and_exists_pos_convex_comb`, `Optimization.Posynomial.polarCone_eq_zero_iff_tendsto_cocompact`, `Optimization.Posynomial.zero_mem_interior_convexHull_iff_tendsto_cocompact`, `Optimization.Posynomial.zero_mem_interior_convexHull_iff_norm_coercive`, `Optimization.Posynomial.tendsto_cocompact_atTop_iff_forall_norm_le`, `Optimization.Posynomial.coercive_tfae`, `Optimization.Posynomial.existsUnique_isMinOn_univ_eval_coordExp_of_zero_mem_interior_convexHull`, `Optimization.Posynomial.existsUnique_isMinOn_positiveOrthant_of_zero_mem_interior_convexHull`.
- `Optimization.exists_coercive_strictConvex_posynomial_fin2`, `Optimization.exists_nonspanning_convex_posynomial_fin2`, `Optimization.exists_spanning_noncoercive_posynomial_fin2`.

**Sources**: [Boyd, Kim, Vandenberghe & Hassibi 2007](https://doi.org/10.1007/s11081-007-9001-7), *A tutorial on geometric programming*; [Duffin, Peterson & Zener 1967](https://openalex.org/W1598638350), *Geometric Programming: Theory and Application*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Monomial Condensation and Successive Inner Approximation for Geometric Programming

`PaperLib.Optimization.GeometricProgramming.Condensation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GeometricProgramming/Condensation.lean) · 40 public theorems · 6 definitions · 547 lines

This module formalizes the single-condensation method (weighted arithmetic-geometric mean monomial condensation) for complementary and signomial geometric programming (Duffin (1970); Chiang (2005); Boyd, Kim, Vandenberghe, and Hassibi (2007)):

1. **Weighted AM-GM condensation inequality and proportional-weight tightness**: `Optimization.condensedSum c μ = ∏ k, (μ k / c k) ^ c k` and the anchor weight map `Optimization.condensationWeight μ k = μ k / ∑ l, μ l`, proving the global lower bound `condensedSum c μ ≤ ∑ k, μ k` (`Optimization.condensedSum_le_sum`) and exact equality `condensedSum (condensationWeight μ) μ = ∑ k, μ k` at the proportional weights (`Optimization.condensedSum_condensationWeight`).
2. **Monomial condensation of posynomial denominators**: finite product closure of generalized monomials (`Optimization.IsMonomialFun.finset_prod`, `Optimization.IsMonomialFun.prod`) and the anchor-condensed approximant `Optimization.condensedApprox μ x₀ x`, establishing that `condensedApprox μ x₀` is a single generalized monomial (`Optimization.isMonomialFun_condensedApprox`), globally lower-bounds `∑ k, μ k x` on `StrictPosOrthant ι` (`Optimization.condensedApprox_le_sum`), matches `∑ k, μ k x₀` at the anchor (`Optimization.condensedApprox_self`), turns complementary posynomial ratios `num x / condensedApprox μ x₀ x` into log-convex posynomials (`Optimization.isPosynomialFun_div_condensedApprox`, `Optimization.convexOn_expVec_div_condensedApprox`), and provides a conservative inner approximation (`Optimization.complementary_le_one_of_condensed_le_one`).
3. **Successive condensed-GP feasibility, monotonic descent, and objective convergence**: `Optimization.IsComplementaryGPFeasible` and `Optimization.IsCondensedSubproblemFeasible`, proving inner inclusion (`Optimization.IsCondensedSubproblemFeasible.isComplementaryGPFeasible`), anchor self-feasibility (`Optimization.IsComplementaryGPFeasible.isCondensedSubproblemFeasible_self`), single-step objective descent (`Optimization.obj_le_of_isMinOn_condensedSubproblem`), and all-time feasibility, `Antitone` descent, and objective convergence for successive condensed-GP iterates (`Optimization.condensation_iterates_feasible`, `Optimization.condensation_iterates_antitone`, `Optimization.condensation_iterates_tendsto`, `Optimization.condensation_iterates_tendsto_of_isMinOn`).
4. **Two-variable condensation example**: explicit two-coordinate monomial family `Optimization.twoCoordMonomial` on `Fin 2 → ℝ`, proving exact anchor agreement at `![1, 1]` and off-diagonal evaluation `4` at `![4, 1]`.

**Main declarations**

- `Optimization.condensedSum`, `Optimization.condensedSum_def`, `Optimization.condensedSum_pos`, `Optimization.condensedSum_nonneg`, `Optimization.condensedSum_le_sum`.
- `Optimization.condensationWeight`, `Optimization.condensationWeight_def`, `Optimization.condensationWeight_apply`, `Optimization.condensationWeight_pos`, `Optimization.sum_condensationWeight`, `Optimization.condensedSum_condensationWeight`.
- `Optimization.IsMonomialFun.finset_prod`, `Optimization.IsMonomialFun.prod`, `Optimization.condensedApprox`, `Optimization.condensedApprox_def`, `Optimization.isMonomialFun_condensedApprox`, `Optimization.condensedApprox_pos`, `Optimization.condensedApprox_le_sum`, `Optimization.condensedApprox_self`, `Optimization.div_sum_le_div_condensedApprox`, `Optimization.complementary_le_one_of_condensed_le_one`, `Optimization.condensed_anchor_le_one_iff`, `Optimization.isPosynomialFun_div_condensedApprox`, `Optimization.convexOn_expVec_div_condensedApprox`.
- `Optimization.IsComplementaryGPFeasible`, `Optimization.isComplementaryGPFeasible_def`, `Optimization.isComplementaryGPFeasible_iff`, `Optimization.IsCondensedSubproblemFeasible`, `Optimization.isCondensedSubproblemFeasible_def`, `Optimization.isCondensedSubproblemFeasible_iff`, `Optimization.IsCondensedSubproblemFeasible.isComplementaryGPFeasible`, `Optimization.IsComplementaryGPFeasible.isCondensedSubproblemFeasible_self`, `Optimization.isCondensedSubproblemFeasible_self_iff`, `Optimization.obj_le_of_isMinOn_condensedSubproblem`, `Optimization.condensation_iterates_feasible`, `Optimization.condensation_iterates_antitone`, `Optimization.condensation_iterates_tendsto`, `Optimization.condensation_iterates_antitone_of_isMinOn`, `Optimization.condensation_iterates_tendsto_of_isMinOn`.
- `Optimization.twoCoordMonomial`, `Optimization.twoCoordMonomial_def`, `Optimization.twoCoordMonomial_apply`, `Optimization.isMonomialFun_twoCoordMonomial`, `Optimization.condensationWeight_twoCoordMonomial_ones`, `Optimization.condensedApprox_twoCoordMonomial_ones_self`, `Optimization.condensedApprox_twoCoordMonomial_ones_four_one`.

**Sources**: [Boyd, Kim, Vandenberghe & Hassibi 2007](https://doi.org/10.1007/s11081-007-9001-7), *A tutorial on geometric programming*; [Chiang 2005](https://doi.org/10.1561/9781933019574), *Geometric Programming for Communication Systems*; [Duffin 1970](https://doi.org/10.1137/1012043), *Linearizing Geometric Programs*


### Geometric Programming: Positive Orthant, Generalized Monomials, Posynomials, and Signomials

`PaperLib.Optimization.GeometricProgramming.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GeometricProgramming/Defs.lean) · 84 public theorems · 10 definitions · 906 lines

This module develops the foundational functional hierarchy of geometric and signomial programming on the finite-dimensional strictly positive orthant `StrictPosOrthant ι = {x : ι → ℝ | ∀ i, 0 < x i}` (following Duffin, Peterson, and Zener (1967), Chiang (2005), and Boyd, Kim, Vandenberghe, and Hassibi (2007)):

1. **Strictly positive orthant and logarithmic/exponential homeomorphism**: `Optimization.IsPositiveVec`, `Optimization.StrictPosOrthant`, `Optimization.expVec`, and `Optimization.logVec`, together with exact inversion (`Optimization.logVec_expVec`, `Optimization.expVec_logVec`) and multiplicative/additive transport.
2. **Generalized monomials**: `Optimization.evalMonomial c a x = c * ∏ i, x i ^ a i` and the orthant-level predicate `Optimization.IsMonomialFun`, with positivity, algebraic closure under multiplication, division, positive scaling, and real powers, exponential-affine representation `evalMonomial c a (expVec y) = c * Real.exp (∑ i, a i * y i)`, and log-space convexity `Optimization.convexOn_evalMonomial_expVec`.
3. **Posynomials, strict posynomials, and signomials**: `Optimization.IsPosynomialFun`, `Optimization.IsStrictPosynomialFun`, and `Optimization.IsSignomialFun`, their inclusion hierarchy, semiring/algebra closure operations (`add`, `sum`, `smul_nonneg`, `mul`, `pow`, `div_monomial`, `sub`, `neg`, `smul`), and convexity under exponential reparameterization (`Optimization.IsPosynomialFun.convexOn_expVec`).
4. **Posynomial positivity dichotomy and signomial DC decomposition**: on `StrictPosOrthant ι`, every posynomial is either identically zero or strictly positive everywhere (`Optimization.IsPosynomialFun.eq_zero_or_pos`), yielding the non-posynomiality criterion `Optimization.not_isPosynomialFun_of_eq_zero_of_ne_zero`; every signomial decomposes on `StrictPosOrthant ι` as a difference of two nonnegative posynomials (`Optimization.IsSignomialFun.exists_posynomial_sub`).
5. **Two-variable separation witness**: `Optimization.sqSubTwo x = (x 0 - x 1) ^ 2` on `Fin 2 → ℝ` is a nonnegative polynomial and a 3-term signomial (`Optimization.isSignomialFun_sqSubTwo`) that is not a posynomial (`Optimization.not_isPosynomialFun_sqSubTwo`).

**Main declarations**

- `Optimization.IsPositiveVec`, `Optimization.isPositiveVec_def`, `Optimization.isPositiveVec_iff`, `Optimization.IsPositiveVec.apply`, `Optimization.IsPositiveVec.nonneg`, `Optimization.IsPositiveVec.ne_zero`, `Optimization.isPositiveVec_const`, `Optimization.StrictPosOrthant`, `Optimization.strictPosOrthant_def`, `Optimization.mem_strictPosOrthant_iff`.
- `Optimization.expVec`, `Optimization.expVec_def`, `Optimization.expVec_apply`, `Optimization.logVec`, `Optimization.logVec_def`, `Optimization.logVec_apply`, `Optimization.isPositiveVec_expVec`, `Optimization.expVec_mem_strictPosOrthant`, `Optimization.logVec_expVec`, `Optimization.expVec_logVec`.
- `Optimization.evalMonomial`, `Optimization.evalMonomial_def`, `Optimization.evalMonomial_zero_left`, `Optimization.evalMonomial_zero_exp`, `Optimization.evalMonomial_pos`, `Optimization.evalMonomial_nonneg`, `Optimization.evalMonomial_mul`, `Optimization.evalMonomial_div`, `Optimization.evalMonomial_rpow`, `Optimization.evalMonomial_expVec`, `Optimization.evalMonomial_expVec_eq_exp`, `Optimization.convexOn_evalMonomial_expVec`.
- `Optimization.IsMonomialFun`, `Optimization.isMonomialFun_def`, `Optimization.isMonomialFun_iff`, `Optimization.isMonomialFun_evalMonomial`, `Optimization.isMonomialFun_const`, `Optimization.isMonomialFun_coord_rpow`, `Optimization.isMonomialFun_coord`, `Optimization.IsMonomialFun.pos`, `Optimization.IsMonomialFun.congr`, `Optimization.IsMonomialFun.mul`, `Optimization.IsMonomialFun.div`, `Optimization.IsMonomialFun.smul_pos`, `Optimization.IsMonomialFun.rpow`.
- `Optimization.IsPosynomialFun`, `Optimization.isPosynomialFun_def`, `Optimization.isPosynomialFun_iff`, `Optimization.IsStrictPosynomialFun`, `Optimization.isStrictPosynomialFun_def`, `Optimization.isStrictPosynomialFun_iff`, `Optimization.IsSignomialFun`, `Optimization.isSignomialFun_def`, `Optimization.isSignomialFun_iff`.
- `Optimization.IsMonomialFun.isStrictPosynomialFun`, `Optimization.IsStrictPosynomialFun.isPosynomialFun`, `Optimization.IsMonomialFun.isPosynomialFun`, `Optimization.IsPosynomialFun.isSignomialFun`, `Optimization.IsStrictPosynomialFun.isSignomialFun`, `Optimization.IsMonomialFun.isSignomialFun`.
- `Optimization.IsPosynomialFun.congr`, `Optimization.IsStrictPosynomialFun.congr`, `Optimization.IsSignomialFun.congr`, `Optimization.isPosynomialFun_zero`, `Optimization.isPosynomialFun_const`, `Optimization.isStrictPosynomialFun_const`, `Optimization.isSignomialFun_const`, `Optimization.isPosynomialFun_coord_rpow`, `Optimization.isPosynomialFun_coord`, `Optimization.IsPosynomialFun.nonneg`, `Optimization.IsStrictPosynomialFun.pos`.
- `Optimization.IsPosynomialFun.add`, `Optimization.IsPosynomialFun.sum`, `Optimization.IsPosynomialFun.smul_nonneg`, `Optimization.IsPosynomialFun.mul`, `Optimization.IsPosynomialFun.pow`, `Optimization.IsPosynomialFun.div_monomial`.
- `Optimization.IsSignomialFun.add`, `Optimization.IsSignomialFun.neg`, `Optimization.IsSignomialFun.sub`, `Optimization.IsSignomialFun.smul`, `Optimization.IsSignomialFun.sum`, `Optimization.IsSignomialFun.mul`, `Optimization.IsSignomialFun.pow`, `Optimization.IsSignomialFun.div_monomial`.
- `Optimization.IsPosynomialFun.convexOn_expVec`, `Optimization.IsPosynomialFun.eq_zero_or_pos`, `Optimization.not_isPosynomialFun_of_eq_zero_of_ne_zero`, `Optimization.IsSignomialFun.exists_posynomial_sub`.
- `Optimization.sqSubTwo`, `Optimization.sqSubTwo_def`, `Optimization.sqSubTwo_apply`, `Optimization.isSignomialFun_sqSubTwo`, `Optimization.not_isPosynomialFun_sqSubTwo`.

**Sources**: [Boyd, Kim, Vandenberghe & Hassibi 2007](https://doi.org/10.1007/s11081-007-9001-7), *A tutorial on geometric programming*; [Duffin, Peterson & Zener 1967](https://openalex.org/W1598638350), *Geometric Programming: Theory and Application*; [Chiang 2005](https://doi.org/10.1561/9781933019574), *Geometric Programming for Communication Systems*


### Geometric Programming Duality

`PaperLib.Optimization.GeometricProgramming.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GeometricProgramming/Duality.lean) · 7 public theorems · 6 definitions · 802 lines

Dual formulation, weak duality, and zero-duality-gap optimality characterization for standard-form geometric programs over arbitrary finite index types `ι`:

1. **Posynomial group dual log-objective**: `Optimization.Posynomial.dualLogGroup`, avoiding any `0 / 0` or `0 ^ 0` singularities when weights vanish, together with its positive-weight quotient formula (`Posynomial.dualLogGroup_eq_sum_mul_log_div`), singleton simplification (`Posynomial.dualLogGroup_single`), Fenchel–Young / Gibbs dual bound (`Posynomial.dualLogGroup_add_dotProduct_le`), and softmax equality characterization (`Posynomial.dualLogGroup_add_dotProduct_eq_iff`).
2. **Standard-form GP dual feasibility and dual objective**: `GeometricProgram.IsDualFeasible` (posynomial weight nonnegativity, objective normalization `∑ k, ν₀ k = 1`, and exponent orthogonality), log-dual objective `GeometricProgram.dualLogObj`, dual objective `GeometricProgram.dualObj`, and dual optimality `GeometricProgram.IsDualOpt`.
3. **Weak duality and zero-duality-gap optimality**: `GeometricProgram.dualLogObj_le_log_eval`, weak duality `GeometricProgram.dualObj_le_eval`, exact zero-duality-gap optimality characterization (`GeometricProgram.dualLogObj_eq_log_eval_iff`, `GeometricProgram.dualObj_eq_eval_iff`), and primal/dual optimality certificates (`GeometricProgram.isPrimalOpt_of_dualObj_eq_eval`, `GeometricProgram.isDualOpt_of_dualObj_eq_eval`).
4. **Concrete `Fin 2` examples**: an explicit two-variable geometric program attaining strong duality at a primal-dual optimal pair and a strict weak-duality gap example at a non-optimal primal feasible point.

**Main declarations**

- `Optimization.Posynomial.dualLogGroup`, `Optimization.Posynomial.dualLogGroup_def`, `Optimization.Posynomial.dualLogGroup_zero`, `Optimization.Posynomial.dualLogGroup_eq_zero_of_sum_eq_zero`, `Optimization.Posynomial.dualLogGroup_eq_sum_mul_log_div`, `Optimization.Posynomial.dualLogGroup_unique`, `Optimization.Posynomial.dualLogGroup_single`, `Optimization.Posynomial.dualLogGroup_add_dotProduct_le`, `Optimization.Posynomial.dualLogGroup_add_dotProduct_eq_iff`, `Optimization.Posynomial.dualLogGroup_add_dotProduct_coordLog_le`, `Optimization.Posynomial.dualLogGroup_add_dotProduct_coordLog_eq_iff`.
- `Optimization.GeometricProgram.IsDualFeasible`, `Optimization.GeometricProgram.isDualFeasible_def`, `Optimization.GeometricProgram.isDualFeasible_iff`, `Optimization.GeometricProgram.IsDualFeasible.nonneg_obj`, `Optimization.GeometricProgram.IsDualFeasible.sum_obj_eq_one`, `Optimization.GeometricProgram.IsDualFeasible.nonneg_ineq`, `Optimization.GeometricProgram.IsDualFeasible.orthogonality`, `Optimization.GeometricProgram.IsDualFeasible.isSimplexWeightOn_obj`, `Optimization.GeometricProgram.IsDualFeasible.nonempty_obj`, `Optimization.GeometricProgram.dualLogObj`, `Optimization.GeometricProgram.dualLogObj_def`, `Optimization.GeometricProgram.dualObj`, `Optimization.GeometricProgram.dualObj_def`, `Optimization.GeometricProgram.dualObj_pos`, `Optimization.GeometricProgram.log_dualObj`, `Optimization.GeometricProgram.IsDualOpt`, `Optimization.GeometricProgram.isDualOpt_def`, `Optimization.GeometricProgram.isDualOpt_iff`.
- `Optimization.GeometricProgram.dualLogObj_le_log_eval`, `Optimization.GeometricProgram.dualObj_le_eval`, `Optimization.GeometricProgram.dualLogObj_eq_log_eval_iff`, `Optimization.GeometricProgram.dualObj_eq_eval_iff`, `Optimization.GeometricProgram.isPrimalOpt_of_dualObj_eq_eval`, `Optimization.GeometricProgram.isDualOpt_of_dualObj_eq_eval`.

**Sources**: [Duffin, Peterson & Zener 1967](https://openalex.org/W1598638350), *Geometric Programming: Theory and Application*; [Boyd, Kim, Vandenberghe & Hassibi 2007](https://doi.org/10.1007/s11081-007-9001-7), *A tutorial on geometric programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Log-Space Differential Calculus and First-Order Linearization

`PaperLib.Optimization.GeometricProgramming.LogTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GeometricProgramming/LogTransform.lean) · 24 public theorems · 4 definitions · 413 lines

Differential calculus of the coordinatewise exponential log-space transformation $\tilde{f}(y) = \log(f(\exp(y)))$ over finite index types `ι`:

1. **Coordinatewise exponential derivative**: `Optimization.diagMulCLM`, `Optimization.hasFDerivAt_coordExp`, and `Optimization.fderiv_coordExp`.
2. **Log-space chain rule & gradient formula**: `Optimization.logTransform`, `Optimization.hasFDerivAt_logTransform`, `Optimization.fderiv_logTransform`, `Optimization.fderiv_logTransform_single` (the coordinate formula $\partial \tilde{f} / \partial y_i = (x_i / f(x)) (\partial f / \partial x_i)$), and `Optimization.fderiv_logTransform_eq_dotProduct` (the Hadamard-product inner-product formula $D\tilde{f}(y)(d) = \frac{1}{f(x)} (x \odot \nabla f(x))^\top d$).
3. **First-order log-space linearization**: `Optimization.logLinearization`, exactness on monomials (`Monomial.hasFDerivAt_log_eval_coordExp`, `Monomial.logLinearization_eq`), explicit softmax-weighted derivative of transformed posynomials (`Posynomial.hasFDerivAt_log_eval_coordExp`, `Posynomial.fderiv_log_eval_coordExp`), global supporting-hyperplane lower bound for posynomials (`Posynomial.logLinearization_le_log_eval_coordExp`), feasibility inclusion (`Posynomial.logLinearization_le_zero_of_log_eval_le_zero`), and strict overshoot witness (`Optimization.exists_posynomial_linearization_overshoot_fin2`).

**Main declarations**

- `Optimization.logTransform`, `Optimization.logTransform_def`, `Optimization.logTransform_apply`, `Optimization.diagMulCLM`, `Optimization.diagMulCLM_def`, `Optimization.diagMulCLM_apply`, `Optimization.dotProductCLM`, `Optimization.dotProductCLM_def`, `Optimization.dotProductCLM_apply`, `Optimization.hasFDerivAt_coordExp`, `Optimization.fderiv_coordExp`, `Optimization.hasFDerivAt_logTransform`, `Optimization.fderiv_logTransform`, `Optimization.fderiv_logTransform_single`, `Optimization.fderiv_logTransform_eq_dotProduct`.
- `Optimization.logLinearization`, `Optimization.logLinearization_def`, `Optimization.logLinearization_zero`, `Optimization.logLinearization_eq_of_hasFDerivAt`.
- `Optimization.Monomial.hasFDerivAt_log_eval_coordExp`, `Optimization.Monomial.fderiv_log_eval_coordExp`, `Optimization.Monomial.logLinearization_eq`.
- `Optimization.Posynomial.hasFDerivAt_log_eval_coordExp`, `Optimization.Posynomial.fderiv_log_eval_coordExp`, `Optimization.Posynomial.logLinearization_eq_sum_softmax`, `Optimization.Posynomial.logLinearization_le_log_eval_coordExp`, `Optimization.Posynomial.logLinearization_le_zero_of_log_eval_le_zero`.
- `Optimization.exists_posynomial_linearization_overshoot_fin2`.

**Sources**: [Boyd, Kim, Vandenberghe & Hassibi 2007](https://doi.org/10.1007/s11081-007-9001-7), *A tutorial on geometric programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Geometric Programming, Signomials, and Monomial Condensation on the Positive Orthant

`PaperLib.Optimization.GeometricProgramming.Posynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GeometricProgramming/Posynomial.lean) · 41 public theorems · 10 definitions · 761 lines

This module develops reusable geometric and signomial programming infrastructure on coordinate spaces `ι → ℝ` (`[Fintype ι]`):

1. **Strictly positive orthant and coordinatewise log--exp bijection**: `Optimization.IsPosOrthant`, positivity of coordinatewise `Real.exp`, mutual inversion of coordinatewise `Real.exp` and `Real.log`, and conversion of coordinatewise multiplication into vector addition.
2. **Monomials and posynomials**: `Optimization.gpMonomial` and `Optimization.posynomial` on `ι → ℝ`, positivity on `IsPosOrthant`, multiplicative/quotient/power identities for monomials, and exact log-space reduction of posynomials to `Optimization.smaEnvelope`, yielding global convexity and $C^\infty$ smoothness of $y \mapsto \log p(e^y)$.
3. **Standard-form Geometric Programs**: `Optimization.gpFeasibleSet` and `Optimization.gpLogFeasibleSet`, convexity and closedness of the log-feasible set, and global optimality equivalence (`Optimization.gp_isMinOn_iff_log`).
4. **Signomials, Signomial Programs, and monomial condensation**: `Optimization.signomial`, difference-form vs. posynomial-ratio equivalence (`Optimization.spDiffFeasibleSet_eq_spRatioFeasibleSet`), global smooth DC structure of $\log(p(e^y)/n(e^y))$, geometric monomial condensation `Optimization.condensedMonomial` with tangency and the weighted AM--GM lower bound `Optimization.condensedMonomial_le_posynomial`, and inverse log--log realization of `Optimization.sdmaEnvelope` as a fractional posynomial ratio.

**Main declarations**

- `Optimization.IsPosOrthant`, `Optimization.isPosOrthant_def`, `Optimization.isPosOrthant_iff`, `Optimization.isPosOrthant_exp`, `Optimization.exp_log_eq_of_isPosOrthant`, `Optimization.log_exp_eq`, `Optimization.isPosOrthant_mul`, `Optimization.log_mul_of_isPosOrthant`.
- `Optimization.gpMonomial`, `Optimization.gpMonomial_def`, `Optimization.gpMonomial_pos`, `Optimization.gpMonomial_mul`, `Optimization.gpMonomial_div`, `Optimization.gpMonomial_rpow`, `Optimization.gpMonomial_exp`, `Optimization.log_gpMonomial_exp`.
- `Optimization.posynomial`, `Optimization.posynomial_def`, `Optimization.posynomial_singleton`, `Optimization.posynomial_pos`, `Optimization.posynomial_exp_eq_exp_smaEnvelope`, `Optimization.log_posynomial_exp_eq_smaEnvelope`, `Optimization.convexOn_univ_log_posynomial_exp`, `Optimization.contDiff_log_posynomial_exp`.
- `Optimization.signomial`, `Optimization.signomial_def`, `Optimization.signomial_eq_zero_iff_div_eq_one`, `Optimization.signomial_le_zero_iff_div_le_one`, `Optimization.log_posynomial_div_exp_eq_sdmaEnvelope`, `Optimization.isDC_log_posynomial_div_exp`, `Optimization.contDiff_log_posynomial_div_exp`.
- `Optimization.gpFeasibleSet`, `Optimization.gpLogFeasibleSet`, `Optimization.mem_gpLogFeasibleSet_iff_exp_mem_gpFeasibleSet`, `Optimization.mem_gpFeasibleSet_iff_log_mem_gpLogFeasibleSet`, `Optimization.convex_gpLogFeasibleSet`, `Optimization.isClosed_gpLogFeasibleSet`, `Optimization.gp_isMinOn_iff_log`.
- `Optimization.spDiffFeasibleSet`, `Optimization.spRatioFeasibleSet`, `Optimization.spDiffFeasibleSet_eq_spRatioFeasibleSet`.
- `Optimization.condenseWeight`, `Optimization.condensedMonomial`, `Optimization.condenseWeight_pos`, `Optimization.sum_condenseWeight_eq_one`, `Optimization.condensedMonomial_eq_gpMonomial`, `Optimization.condensedMonomial_self`, `Optimization.condensedMonomial_le_posynomial`, `Optimization.posynomial_div_condensedMonomial_le_one_imp`, `Optimization.exp_sdmaEnvelope_log_eq_div_rpow`, `Optimization.sdmaEnvelope_log_eq_log_div_rpow`.

**Sources**: [Boyd, Kim, Vandenberghe & Hassibi 2007](https://doi.org/10.1007/s11081-007-9001-7), *A tutorial on geometric programming*; [Duffin, Peterson & Zener 1967](https://openalex.org/W1598638350), *Geometric Programming: Theory and Application*; [Duffin 1970](https://doi.org/10.1137/1012043), *Linearizing Geometric Programs*


### Difference-of-Convex Functions, Softmax-Affine Envelopes, and Universal Approximation

`PaperLib.Optimization.GeometricProgramming.SoftMaxAffine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GeometricProgramming/SoftMaxAffine.lean) · 56 public theorems · 6 definitions · 994 lines

This module develops reusable optimization and approximation infrastructure for difference-of-convex (DC) functions and finite max-affine / softmax-affine envelopes on real vector spaces and coordinate spaces `ι → ℝ`:

1. **Difference-of-convex (DC) functions and vector-lattice closure**: `Optimization.IsDCOn` and `Optimization.IsDC` on real vector spaces, closure under convexity, concavity, domain restriction, congruence, addition, negation, subtraction, arbitrary real scalar multiplication, and pointwise `max` and `min`, together with a concrete witness on `ℝ` showing that a DC function need be neither convex nor concave.
2. **MA, DMA, SMA, and SDMA envelopes on `ι → ℝ`**:
- Max-affine envelopes `Optimization.maEnvelope` with order, attainment, global convexity, continuity, and DC regularity.
- Difference-of-max-affine envelopes `Optimization.dmaEnvelope` with DC regularity, continuity, and a concrete witness on `Fin 1 → ℝ` whose epigraph and hypograph both fail to be convex.
- Softmax-affine envelopes `Optimization.smaEnvelope` built directly on `Finset.logSumExp` from `PaperLib.Analysis.GibbsMeasuresAs.LogSumExp`, with exponential recovery, global convexity for `0 < α`, $C^\infty$ smoothness, uniform two-sided smoothing bounds against `maEnvelope`, and global uniform convergence `TendstoUniformly` as `α → +∞`.
- Difference-of-softmax-affine envelopes `Optimization.sdmaEnvelope` with global DC regularity, $C^\infty$ smoothness, and two-sided uniform approximation bounds against `dmaEnvelope`.
3. **Sublattice closure and compact-domain universal approximation**: closure of `Fin`-indexed DMA envelopes under affine functions, negation, addition, `max`, and `min`, yielding uniform universal approximation of every continuous function on a compact set `C ⊆ (ι → ℝ)` by both `Fin`-indexed DMA envelopes and smooth `Fin`-indexed SDMA envelopes via `ContinuousMap.sublattice_closure_eq_top`.

**Main declarations**

- `Optimization.IsDCOn`, `Optimization.isDCOn_def`, `Optimization.isDCOn_iff`, `Optimization.IsDC`, `Optimization.isDC_def`, `Optimization.isDC_iff`, `Optimization.ConvexOn.isDCOn`, `Optimization.ConcaveOn.isDCOn`, `Optimization.IsDCOn.mono`, `Optimization.IsDCOn.congr`, `Optimization.IsDCOn.add`, `Optimization.IsDCOn.neg`, `Optimization.IsDCOn.sub`, `Optimization.IsDCOn.smul`, `Optimization.IsDCOn.sup`, `Optimization.IsDCOn.inf`, `Optimization.ConvexOn.isDC`, `Optimization.ConcaveOn.isDC`, `Optimization.IsDC.add`, `Optimization.IsDC.neg`, `Optimization.IsDC.sub`, `Optimization.IsDC.smul`, `Optimization.IsDC.sup`, `Optimization.IsDC.inf`, `Optimization.exists_isDC_not_convexOn_not_concaveOn`.
- `Optimization.maEnvelope`, `Optimization.maEnvelope_def`, `Optimization.maEnvelope_singleton`, `Optimization.le_maEnvelope`, `Optimization.maEnvelope_le_iff`, `Optimization.exists_mem_maEnvelope_eq`, `Optimization.convexOn_univ_maEnvelope`, `Optimization.continuous_maEnvelope`, `Optimization.isDC_maEnvelope`.
- `Optimization.dmaEnvelope`, `Optimization.dmaEnvelope_def`, `Optimization.isDC_dmaEnvelope`, `Optimization.continuous_dmaEnvelope`, `Optimization.exists_dmaEnvelope_not_convex_not_concave`.
- `Optimization.smaEnvelope`, `Optimization.smaEnvelope_def`, `Optimization.smaEnvelope_singleton`, `Optimization.exp_mul_smaEnvelope`, `Optimization.convexOn_univ_smaEnvelope`, `Optimization.contDiff_smaEnvelope`, `Optimization.maEnvelope_le_smaEnvelope`, `Optimization.smaEnvelope_le_maEnvelope_add_log_card_div`, `Optimization.abs_smaEnvelope_sub_maEnvelope_le`, `Optimization.tendstoUniformly_smaEnvelope_atTop`.
- `Optimization.sdmaEnvelope`, `Optimization.sdmaEnvelope_def`, `Optimization.isDC_sdmaEnvelope`, `Optimization.contDiff_sdmaEnvelope`, `Optimization.sdmaEnvelope_sub_dmaEnvelope_bounds`, `Optimization.abs_sdmaEnvelope_sub_dmaEnvelope_le`.
- `Optimization.exists_dmaEnvelope_fin_affine`, `Optimization.exists_dmaEnvelope_fin_neg`, `Optimization.exists_dmaEnvelope_fin_add`, `Optimization.exists_dmaEnvelope_fin_sup`, `Optimization.exists_dmaEnvelope_fin_inf`, `Optimization.exists_dmaEnvelope_fin_approx_on_isCompact`, `Optimization.exists_sdmaEnvelope_fin_approx_on_isCompact`.

**Sources**: [Le Thi & Pham Dinh 2005](https://doi.org/10.1007/s10479-004-5022-1), *The DC (Difference of Convex Functions) Programming and DCA Revisited with DC Models of Real World Nonconvex Optimization Problems*; [Boyd, Kim, Vandenberghe & Hassibi 2007](https://doi.org/10.1007/s11081-007-9001-7), *A tutorial on geometric programming*; [Hartman 1959](https://doi.org/10.2140/pjm.1959.9.707), *On functions representable as a difference of convex functions*


