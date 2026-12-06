# Quasidifferential

Area `PaperLib.Optimization.Quasidifferential` of DeepMind's PaperLib: 7 modules, 432 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 117 | Demyanov–Rubinov Quasidifferentials, Support Calculus, and Inf-Stationarity |
| `Calculus` | 63 | Quasidifferential Calculus Rules and Support-Function Algebra |
| `Defs` | 86 | Quasidifferentials, Weak-* Compactness, Optimality, and Steepest Descent |
| `Integral` | 12 | Quasidifferentials of Integral Functionals and Integral Max–Min Interchange |
| `Minimax` | 33 | Minimax, Compact Envelope, and Piecewise Affine Quasidifferential Calculus |
| `PiecewiseApprox` | 97 | Regulated Piecewise-Continuous Spaces, Dense $L^2$ Duals, and Piecewise-Linear Approximation |
| `Selectors` | 24 | Measurable Selection, $L^2$-Selector Sets, and Weak-* Compactness |

### Demyanov–Rubinov Quasidifferentials, Support Calculus, and Inf-Stationarity

`PaperLib.Optimization.Quasidifferential.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Quasidifferential/Basic.lean) · 117 public theorems · 9 definitions · 1,310 lines

Flags: 3 formalization caveats

First-order nonsmooth and nonconvex quasidifferential calculus on general real inner product spaces following Demyanov and Rubinov:

1. **One-sided directional differentiability and directional derivative**: `HasDirDerivAt`, `IsDirDifferentiableAt`, and `rightDirDeriv`, with uniqueness along `Set.Ioi 0`, positive homogeneity in the direction, linearity in the objective, local congruence, and Fréchet / gradient smooth bridges.
2. **Compact convex support and infimum functionals**: `dirSup` and `dirInf` over `Set E`, with attainment (`IsGreatest` / `IsLeast`), reflection duality, Minkowski sum, difference, and finite-sum additivity, signed scalar multiplication, convex-hull invariance, and projection-based inclusion duality (`A ⊆ B ↔ ∀ g, dirSup A g ≤ dirSup B g`) on any real inner product space without completeness or finite-dimensionality restrictions.
3. **Demyanov–Rubinov quasidifferentials**: `HasQuasidifferentialAt` and `IsQuasidifferentiableAt` pairing nonempty compact convex subdifferentials and superdifferentials, max-plus-min attainment, shift non-uniqueness, and difference-set equivalence.
4. **Smooth functions**: `[ {grad}, {0} ]` and `[ {0}, {grad} ]` quasidifferentials from `HasFDerivAt`, `HasGradientAt`, and `ContDiffAt ℝ 1`.
5. **Demyanov–Rubinov inf-stationarity and local minimality**: `IsInfStationaryPair` and `IsInfStationaryAt`, duality equivalence `-V ⊆ U ↔ ∀ g, 0 ≤ rightDirDeriv Ψ X g`, representation-independence, necessary condition at local minimizers, and strict descent directions at non-inf-stationary points.
6. **Algebraic calculus rules**: Minkowski sum rule, finite-sum rule, nonnegative and negative scalar multiplication (swapping subdifferential and superdifferential for `c < 0`), negation, and difference rule.
7. **Benchmark witnesses**: `x ↦ |x|` (inf-stationary at `0`) and `x ↦ |x| - 2 * x` (non-inf- stationary at `0`) on `ℝ`, inner-product absolute values `x ↦ |⟪u, x⟫|`, and the genuine difference-of-convex saddle cusp `x ↦ |x 0| - |x 1|` on `EuclideanSpace ℝ (Fin 2)` with nontrivial segment subdifferential and superdifferential.

**Main declarations**

- `Optimization.HasDirDerivAt`, `Optimization.IsDirDifferentiableAt`, `Optimization.rightDirDeriv`, `HasFDerivAt.hasDirDerivAt`, `HasGradientAt.hasDirDerivAt`.
- `Optimization.dirSup`, `Optimization.dirInf`, `Optimization.isGreatest_inner_dirSup`, `Optimization.isLeast_inner_dirInf`, `Optimization.dirSup_add`, `Optimization.dirInf_add`, `Optimization.dirSup_sub`, `Optimization.dirInf_sub`, `Optimization.dirSup_convexHull`, `Optimization.dirInf_convexHull`, `Optimization.subset_iff_forall_dirSup_le_of_isBounded`, `Optimization.subset_iff_forall_dirSup_le`.
- `Optimization.HasQuasidifferentialAt`, `Optimization.IsQuasidifferentiableAt`, `Optimization.HasQuasidifferentialAt.exists_max_min_inner`, `Optimization.HasQuasidifferentialAt.shift`, `Optimization.HasQuasidifferentialAt.sub_eq_sub`.
- `Optimization.hasQuasidifferentialAt_singleton_sub_of_hasGradientAt`, `Optimization.hasQuasidifferentialAt_singleton_super_of_hasGradientAt`, `Optimization.hasQuasidifferentialAt_singleton_sub_of_contDiffAt`, `Optimization.hasQuasidifferentialAt_singleton_super_of_contDiffAt`, `Optimization.isQuasidifferentiableAt_of_contDiffAt`.
- `Optimization.IsInfStationaryPair`, `Optimization.IsInfStationaryAt`, `Optimization.hasQuasidifferentialAt_neg_super_subset_sub_iff`, `Optimization.HasQuasidifferentialAt.isInfStationaryAt_iff`, `IsLocalMinOn.neg_super_subset_sub`, `IsLocalMinOn.isInfStationaryAt`, `Optimization.exists_descent_dir_of_not_subset`.
- `Optimization.HasQuasidifferentialAt.add`, `Optimization.HasQuasidifferentialAt.finset_sum`, `Optimization.HasQuasidifferentialAt.smul_of_nonneg`, `Optimization.HasQuasidifferentialAt.smul_of_neg`, `Optimization.HasQuasidifferentialAt.const_smul`, `Optimization.HasQuasidifferentialAt.neg`, `Optimization.HasQuasidifferentialAt.sub`.
- `Optimization.hasQuasidifferentialAt_abs_zero`, `Optimization.isInfStationaryAt_abs_zero`, `Optimization.hasQuasidifferentialAt_abs_sub_two_mul_zero`, `Optimization.not_isInfStationaryAt_abs_sub_two_mul_zero`, `Optimization.hasQuasidifferentialAt_abs_inner_zero`, `Optimization.hasQuasidifferentialAt_abs_coord_sub_fin2`, `Optimization.not_isInfStationaryAt_abs_coord_sub_fin2`.

**Sources**: [Bagirov, Karmitsa & Mäkelä 2014](https://doi.org/10.1007/978-3-319-08114-4), *Introduction to Nonsmooth Optimization*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Demyanov & Rubinov 1983](https://doi.org/10.1080/02331938308842828), *On quasidifferentiable mappings*; [Shapiro 1984](https://doi.org/10.1137/0322037), *On Optimality Conditions in Quasidifferentiable Optimization*; [Rockafellar 1980](https://doi.org/10.4153/cjm-1980-020-7), *Generalized Directional Derivatives and Subgradients of Nonconvex Functions*; [Bagirov 2002](https://doi.org/10.1080/10556780290027837), *A Method for Minimization of Quasidifferentiable Functions*


### Quasidifferential Calculus Rules and Support-Function Algebra

`PaperLib.Optimization.Quasidifferential.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Quasidifferential/Calculus.lean) · 63 public theorems · 1 definitions · 1,411 lines

Algebraic and lattice calculus rules for quasidifferentials in real normed and Hilbert spaces, building on `PaperLib.Optimization.Quasidifferential.Defs`:

1. **Weak-* compact and convex set algebra**: closure of `IsWeakStarCompact` under scalar multiplication, finite Minkowski sums, binary unions of convex hulls, and finite unions of convex hulls via continuous images of simplex products in `WeakDual ℝ E`; support-function identities (`sSup` and `sInf` of evaluation functionals) for singletons, negation, scalar multiplication, addition, subtraction, finite sums, and convex hulls; and convex set arithmetic (`K + K = 2 • K`, `K - (-K) = 2 • K`, `(-K) - K = (-2) • K`).
2. **Normed-space quasidifferential calculus**: rules for Fréchet-differentiable functions, nonnegative and nonpositive scalar multiplication, negation, addition, subtraction, finite sums, finite maxima and minima (`finset_sup'`, `finset_inf'`, binary `max`/`min`), absolute value, and positive part.
3. **Hilbert-space inner quasidifferential calculus**: corresponding `HasInnerQuasidiffAt` rules for `HasFDerivAt`, `HasGradientAt`, scalar multiplication, sums/differences, finite extrema, absolute value, and positive part, transported via `hasQuasidiffAt_toDual_iff_hasInnerQuasidiffAt`.
4. **Non-vacuity witness**: computation of the inner quasidifferential of `x ↦ max (|x 0| - x 1) 0` at `0` on `EuclideanSpace ℝ (Fin 2)` using the calculus rules.

**Main declarations**

- `VariationalAnalysis.IsWeakStarCompact.smul`, `VariationalAnalysis.isWeakStarCompact_finset_sum`, `VariationalAnalysis.isWeakStarCompact_convexHull_union`, `VariationalAnalysis.isWeakStarCompact_convexHull_biUnion`.
- `VariationalAnalysis.sSup_eval_convexHull_biUnion`, `VariationalAnalysis.convex_add_self_eq_two_smul`.
- `HasFDerivAt.hasQuasidiffAt_left`, `HasFDerivAt.hasQuasidiffAt_right`, `HasFDerivAt.hasQuasidiffAt_split`.
- `VariationalAnalysis.HasQuasidiffAt.const_mul_nonneg`, `VariationalAnalysis.HasQuasidiffAt.const_mul_nonpos`, `VariationalAnalysis.HasQuasidiffAt.neg`, `VariationalAnalysis.HasQuasidiffAt.add`, `VariationalAnalysis.HasQuasidiffAt.sub`, `VariationalAnalysis.HasQuasidiffAt.finset_sum`, `VariationalAnalysis.HasQuasidiffAt.finset_sup'`, `VariationalAnalysis.HasQuasidiffAt.finset_inf'`, `VariationalAnalysis.HasQuasidiffAt.abs_zero`, `VariationalAnalysis.HasQuasidiffAt.abs_fderiv_sub_zero`, `VariationalAnalysis.HasQuasidiffAt.posPart_zero`.
- `HasFDerivAt.hasInnerQuasidiffAt_left`, `VariationalAnalysis.HasInnerQuasidiffAt.finset_sup'`, `VariationalAnalysis.HasInnerQuasidiffAt.finset_inf'`, `VariationalAnalysis.HasInnerQuasidiffAt.abs_gradient_sub_zero`, `VariationalAnalysis.HasInnerQuasidiffAt.posPart_zero`.
- `VariationalAnalysis.euclidean_fin_two_posPart_abs_sub_witness`.

**Sources**: [Bagirov, Karmitsa & Mäkelä 2014](https://doi.org/10.1007/978-3-319-08114-4), *Introduction to Nonsmooth Optimization*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Demyanov & Rubinov 1983](https://doi.org/10.1080/02331938308842828), *On quasidifferentiable mappings*; [Shapiro 1984](https://doi.org/10.1137/0322037), *On Optimality Conditions in Quasidifferentiable Optimization*; [Bagirov 2002](https://doi.org/10.1080/10556780290027837), *A Method for Minimization of Quasidifferentiable Functions*


### Quasidifferentials, Weak-* Compactness, Optimality, and Steepest Descent

`PaperLib.Optimization.Quasidifferential.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Quasidifferential/Defs.lean) · 86 public theorems · 9 definitions · 1,397 lines

Flags: 1 formalization caveat

Foundational quasidifferential calculus in real normed, Banach, and inner product spaces under standard Lean axioms:

1. **Right-hand directional derivatives**: `HasRightDirDeriv` and `rightDirDeriv`, uniqueness, Fréchet-derivative specialization, linearity rules, positive homogeneity in the direction, and nonnegativity at local minimizers.
2. **Weak-* compactness and support functionals**: `IsWeakStarCompact` in `StrongDual ℝ E`, weak-* compactness and attainment of directional suprema and infima, weak-* and norm closedness, uniform norm boundedness on Banach spaces via Banach–Steinhaus, and closure under singletons, negation, addition, and finite unions.
3. **Quasidifferentiability definitions and Hilbert equivalence**: `HasQuasidiffAt`, `HasInnerQuasidiffAt`, `HasUnifQuasidiffAt`, `HasAbsUnifQuasidiffOn`, and the canonical homeomorphism `weakSpaceHomeomorphWeakDual` yielding `hasQuasidiffAt_toDual_iff_hasInnerQuasidiffAt`.
4. **Uniformity, Demyanov–Dolgopolik optimality, and Hilbert steepest descent**: uniform quasidifferentiability from local Lipschitz continuity, the necessary and sufficient inclusion `-K_p ⊆ K_m` via Hahn–Banach separation in `WeakDual ℝ E`, strict descent direction construction in arbitrary Hilbert spaces when `-W ⊈ V`, and finite-dimensional max-min steepest descent attainment.
5. **Non-vacuity witnesses**: explicit quasidifferentials on `ℝ` (`|·|` and `-|·|`), in `EuclideanSpace ℝ (Fin 2)` (`|x₀| - |x₁|`), and an absolutely uniformly quasidifferentiable family on `[0, 1]`.

**Main declarations**

- `VariationalAnalysis.HasRightDirDeriv`, `VariationalAnalysis.rightDirDeriv`, `HasFDerivAt.hasRightDirDeriv`, `VariationalAnalysis.HasRightDirDeriv.smul_dir`, `VariationalAnalysis.HasRightDirDeriv.nonneg_of_isLocalMin`.
- `VariationalAnalysis.IsWeakStarCompact`, `VariationalAnalysis.IsWeakStarCompact.isClosed`, `VariationalAnalysis.IsWeakStarCompact.isBounded`, `VariationalAnalysis.IsWeakStarCompact.exists_mem_eval_eq_sSup`, `VariationalAnalysis.IsWeakStarCompact.exists_mem_eval_eq_sInf`.
- `VariationalAnalysis.HasQuasidiffAt`, `VariationalAnalysis.HasInnerQuasidiffAt`, `VariationalAnalysis.weakSpaceHomeomorphWeakDual`, `VariationalAnalysis.hasQuasidiffAt_toDual_iff_hasInnerQuasidiffAt`, `VariationalAnalysis.HasUnifQuasidiffAt`, `VariationalAnalysis.HasAbsUnifQuasidiffOn`.
- `VariationalAnalysis.HasQuasidiffAt.hasUnifQuasidiffAt_of_bounded`, `VariationalAnalysis.HasQuasidiffAt.hasUnifQuasidiffAt_of_lipschitzOn`, `VariationalAnalysis.HasQuasidiffAt.neg_superdiff_subset_subdiff_of_isLocalMin`, `VariationalAnalysis.HasQuasidiffAt.rightDirDeriv_nonneg_of_neg_superdiff_subset`, `VariationalAnalysis.HasInnerQuasidiffAt.rightDirDeriv_descent_le`, `VariationalAnalysis.HasInnerQuasidiffAt.exists_strictDescent_of_not_neg_subset`, `VariationalAnalysis.HasInnerQuasidiffAt.exists_maxMin_descent`.

**Sources**: [Bagirov, Karmitsa & Mäkelä 2014](https://doi.org/10.1007/978-3-319-08114-4), *Introduction to Nonsmooth Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Demyanov & Rubinov 1983](https://doi.org/10.1080/02331938308842828), *On quasidifferentiable mappings*; [Shapiro 1984](https://doi.org/10.1137/0322037), *On Optimality Conditions in Quasidifferentiable Optimization*; [Rockafellar 1980](https://doi.org/10.4153/cjm-1980-020-7), *Generalized Directional Derivatives and Subgradients of Nonconvex Functions*; [Bagirov 2002](https://doi.org/10.1080/10556780290027837), *A Method for Minimization of Quasidifferentiable Functions*


### Quasidifferentials of Integral Functionals and Integral Max–Min Interchange

`PaperLib.Optimization.Quasidifferential.Integral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Quasidifferential/Integral.lean) · 12 public theorems · 1 definitions · 1,463 lines

Quasidifferentiability of integral functionals on `VariationalAnalysis.PiecewiseContIcc` and exact interchange of $L^2$ max–min optimization with timewise integration:

1. **Measurability and integrability of piecewise-continuous compositions**: Borel measurability of `PiecewiseContIcc.extend` (`PiecewiseContIcc.measurable_extend`) and `ContIcc.extend`, plus interval integrability of continuous compositions and inner products with bounded measurable selectors.
2. **Integral quasidifferentiability**:
- Dominated-convergence criterion (`hasQuasidiffAt_integral_of_dominated`): requires only pointwise inner quasidifferentials `[V_m t, V_p t]`, Effros measurability of the trivial extensions, uniform fiber norm bounds, and dominated `IntervalIntegrable` difference quotients (no `HasAbsUnifQuasidiffOn` required).
- Uniform local Lipschitz criterion (`hasQuasidiffAt_integral_of_lipschitz`): specializes domination to integrands continuous on `E × [a, b]` and uniformly locally Lipschitz near `ξ.extend t`.
- Piecewise upper-continuous and everywhere upper-continuous theorems (`hasQuasidiffAt_integral_of_piecewiseUpperContinuous`, `hasQuasidiffAt_integral`), proving that `η ↦ ∫ t in a..b, φ (η.extend t) t` has quasidifferential `[integralDualSelectors V_m a b hab, integralDualSelectors V_p a b hab]`.
3. **Integral max–min interchange and steepest descent**: `sInf_integralLpSelectors_norm_add_sq_eq`, `sSup_sInf_integralLpSelectors_norm_add_sq_eq_integral`, `sSup_sInf_integralDualSelectors_norm_add_sq_eq_integral`, directional descent bounds `rightDirDeriv_integral_approx_le` and `rightDirDeriv_integral_descent_le`, and the non-vacuity witness `integral_abs_add_mul_witness` on `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- `VariationalAnalysis.PiecewiseContIcc.measurable_extend`, `VariationalAnalysis.ContIcc.measurable_extend`.
- `VariationalAnalysis.hasQuasidiffAt_integral_of_dominated`, `VariationalAnalysis.hasQuasidiffAt_integral_of_lipschitz`, `VariationalAnalysis.hasQuasidiffAt_integral_of_piecewiseUpperContinuous`, `VariationalAnalysis.hasQuasidiffAt_integral`.
- `VariationalAnalysis.sInf_integralLpSelectors_norm_add_sq_eq`, `VariationalAnalysis.sSup_sInf_integralLpSelectors_norm_add_sq_eq_integral`, `VariationalAnalysis.sSup_sInf_integralDualSelectors_norm_add_sq_eq_integral`, `VariationalAnalysis.rightDirDeriv_integral_approx_le`, `VariationalAnalysis.rightDirDeriv_integral_descent_le`, `VariationalAnalysis.integral_abs_add_mul_witness`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Aumann 1965](https://doi.org/10.1016/0022-247x(65)90049-1), *Integrals of set-valued functions*; [Rockafellar 1976](https://doi.org/10.1007/bfb0079944), *Integral functionals, normal integrands and measurable selections*; [Demyanov & Rubinov 1983](https://doi.org/10.1080/02331938308842828), *On quasidifferentiable mappings*


### Minimax, Compact Envelope, and Piecewise Affine Quasidifferential Calculus

`PaperLib.Optimization.Quasidifferential.Minimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Quasidifferential/Minimax.lean) · 33 public theorems · 5 definitions · 1,326 lines

Flags: 1 formalization caveat

Pointwise extrema and parametric envelope rules in Demyanov–Rubinov quasidifferential calculus:

1. **Finite pointwise maximum and minimum rules (Property 3)**: `activeMaxSet`, `activeMinSet`, `HasQuasidifferentialAt.finset_sup'`, `IsQuasidifferentiableAt.finset_sup'`, `HasQuasidifferentialAt.sup`, `IsQuasidifferentiableAt.sup`, `HasQuasidifferentialAt.finset_inf'`, and `HasQuasidifferentialAt.abs` (with positive, negative, and zero-kink specializations) on arbitrary real inner product spaces.
2. **Parametric compact-maximum rule (Property 4 / Demyanov–Malozemov / Danskin)**: `compactMaxEnv`, `compactMaxActiveSet`, `HasQuasidifferentialAt.compact_max`, `isInfStationaryAt_compactMaxEnv_iff`, and the uniform Chebyshev absolute-deviation envelope rule `HasQuasidifferentialAt.compact_abs_max` on finite-dimensional real Hilbert spaces over nonempty compact topological parameter spaces.
3. **Affine Leaky ReLU quasidifferential**: `affineLeakyRelu`, `hasQuasidifferentialAt_affineLeakyRelu`, and inf-stationarity characterization across the kink hyperplane `⟪a, x⟫ + b = 0`.

**Main declarations**

- `Optimization.activeMaxSet`, `Optimization.activeMinSet`, `Optimization.HasQuasidifferentialAt.finset_sup'`, `Optimization.IsQuasidifferentiableAt.finset_sup'`, `Optimization.HasQuasidifferentialAt.sup`, `Optimization.HasQuasidifferentialAt.finset_inf'`, `Optimization.HasQuasidifferentialAt.abs`.
- `Optimization.compactMaxEnv`, `Optimization.compactMaxActiveSet`, `Optimization.HasQuasidifferentialAt.compact_max`, `Optimization.isInfStationaryAt_compactMaxEnv_iff`, `Optimization.HasQuasidifferentialAt.compact_abs_max`.
- `Optimization.affineLeakyRelu`, `Optimization.hasQuasidifferentialAt_affineLeakyRelu`, `Optimization.isInfStationaryAt_affineLeakyRelu_iff_of_inner_add_eq_zero`, `Optimization.not_isInfStationaryAt_affineLeakyRelu_of_pos`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Bagirov, Karmitsa & Mäkelä 2014](https://doi.org/10.1007/978-3-319-08114-4), *Introduction to Nonsmooth Optimization*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*; [Demyanov & Rubinov 1983](https://doi.org/10.1080/02331938308842828), *On quasidifferentiable mappings*; [Shapiro 1984](https://doi.org/10.1137/0322037), *On Optimality Conditions in Quasidifferentiable Optimization*


### Regulated Piecewise-Continuous Spaces, Dense $L^2$ Duals, and Piecewise-Linear Approximation

`PaperLib.Optimization.Quasidifferential.PiecewiseApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Quasidifferential/PiecewiseApprox.lean) · 97 public theorems · 23 definitions · 1,475 lines

Flags: 3 formalization caveats

1. **Regulated piecewise-continuous functions**: `IsRegulatedPiecewiseContOn`, algebraic and continuous-composition closure, `AEStronglyMeasurable`, `MemLp` in $L^2$, and `eqOn_Icc_of_ae_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRegulatedPiecewiseContOn`, `eqOn_Icc_of_ae_eq`, `ContIcc`, `extend`, `PiecewiseContIcc`, `extend`, `ofIsRegulated`, `ContIcc.toPiecewise`, `PiecewiseContIcc.toLp`, `PiecewiseContIcc.toLpIsometry`, `ContIcc.toLp`, `ContIcc.toPiecewiseIsometry`, `ContIcc.toLpIsometry`, `ContIcc.toLpIsometry_denseRange`, `PiecewiseContIcc.toLpIsometry_denseRange`, `denseLinearIsometryDualEquiv`, `denseLinearIsometryProdDualEquiv`, `denseLinearIsometryProd3DualEquiv`, `uniformGridNode`, `gridLeft`, `gridRight`, `piecewiseLinearInterp`, `piecewiseLinearInterp_tendsto_L2_of_continuousOn`, `gridCrossingSet`, `piecewiseLinearInterp_tendsto_L2_of_exists_closed_gridCrossing`, `piecewiseLinearInterp_tendsto_L2_of_lusin_grid`, `piecewiseLinearInterp_tendsto_L2_of_piecewiseCont_outside_small`, `stepHalf`, `stepHalfPiecewise`, `stepHalf_piecewiseLinearInterp_tendsto_L2`, `dirichletIndicator`, `not_isRegulatedPiecewiseContOn_dirichlet`, `dirichlet_piecewiseLinearInterp_L2_sq_eq_one`, `not_lusin_grid_dirichlet`

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Rockafellar 1976](https://doi.org/10.1007/bfb0079944), *Integral functionals, normal integrands and measurable selections*; [Aumann 1965](https://doi.org/10.1016/0022-247x(65)90049-1), *Integrals of set-valued functions*


### Measurable Selection, $L^2$-Selector Sets, and Weak-* Compactness

`PaperLib.Optimization.Quasidifferential.Selectors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Quasidifferential/Selectors.lean) · 24 public theorems · 4 definitions · 1,184 lines

Borel measurable selection, $L^2$-selector sets, and weak-$*$ compactness under standard Lean axioms:

1. **Boundedness, Effros measurability, and Borel selectors**: uniform norm boundedness of compact-valued upper-continuous maps on compact intervals (`uniform_norm_bound_of_isUpperContinuousOn`), Effros measurability off finite or countable sets including finite Borel covers (`isEffrosMeasurable_Icc_extension`, `isEffrosMeasurable_Icc_extension_of_cover`), Kuratowski–Ryll-Nardzewski measurable selection (`exists_measurable_selection_of_isUpperContinuousOn_diff_finite`), measurable extremal (`argmax`/`argmin`) selectors for Effros-measurable and piecewise-continuous data (`exists_measurable_argmax_of_isEffrosMeasurable`, `exists_measurable_argmin_of_isEffrosMeasurable`, `exists_measurable_argmax_of_isUpperContinuousOn_diff_finite`, `exists_measurable_argmin_of_isUpperContinuousOn_diff_finite`, `exists_measurable_argmax_piecewiseContIcc`, `exists_measurable_argmin_piecewiseContIcc`), and Borel-measurable convex nearest-point projections via Castaing representations (`exists_measurable_nearest_of_isEffrosMeasurable`).
2. **Integral $L^2$-selector sets and weak-$*$ compactness**: `integralLpSelectors` and `integralDualSelectors` in `StrongDual ℝ (PiecewiseContIcc E a b hab)`, convexity, uniform norm bounds, $L^2$-closedness (`isClosed_integralLpSelectors`), weak compactness in `Lp` (`isCompact_toWeakSpace_integralLpSelectors`), and weak-$*$ compactness in the dual of piecewise-continuous functions (`isWeakStarCompact_integralDualSelectors`).
3. **Continuous linear pullback**: `HasQuasidiffAt.comp_continuousLinearMap`.

**Main declarations**

- `VariationalAnalysis.uniform_norm_bound_of_isUpperContinuousOn`, `VariationalAnalysis.isEffrosMeasurable_Icc_extension`, `VariationalAnalysis.isEffrosMeasurable_Icc_extension_of_cover`, `VariationalAnalysis.exists_measurable_selection_of_isUpperContinuousOn_diff_finite`, `VariationalAnalysis.exists_measurable_argmax_of_isEffrosMeasurable`, `VariationalAnalysis.exists_measurable_argmin_of_isEffrosMeasurable`, `VariationalAnalysis.exists_measurable_argmax_of_isUpperContinuousOn_diff_finite`, `VariationalAnalysis.exists_measurable_argmin_of_isUpperContinuousOn_diff_finite`, `VariationalAnalysis.exists_measurable_argmax_piecewiseContIcc`, `VariationalAnalysis.exists_measurable_argmin_piecewiseContIcc`, `VariationalAnalysis.exists_measurable_nearest_of_isEffrosMeasurable`.
- `VariationalAnalysis.integralLpSelectors`, `VariationalAnalysis.integralDualSelectors`, `VariationalAnalysis.memLp_toLp_mem_integralLpSelectors`, `VariationalAnalysis.eval_integralDualSelectors_eq`, `VariationalAnalysis.convex_integralLpSelectors`, `VariationalAnalysis.norm_le_of_mem_integralLpSelectors`, `VariationalAnalysis.isClosed_integralLpSelectors`, `VariationalAnalysis.isCompact_toWeakSpace_integralLpSelectors`, `VariationalAnalysis.convex_integralDualSelectors`, `VariationalAnalysis.isWeakStarCompact_integralDualSelectors`, `VariationalAnalysis.HasQuasidiffAt.comp_continuousLinearMap`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Wagner 1977](https://doi.org/10.1137/0315056), *Survey of Measurable Selection Theorems*; [Rockafellar 1976](https://doi.org/10.1007/bfb0079944), *Integral functionals, normal integrands and measurable selections*; [Aumann 1965](https://doi.org/10.1016/0022-247x(65)90049-1), *Integrals of set-valued functions*


