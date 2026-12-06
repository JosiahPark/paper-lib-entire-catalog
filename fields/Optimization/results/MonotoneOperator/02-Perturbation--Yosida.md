# Monotone Operator — Perturbation – Yosida

Area `PaperLib.Optimization.MonotoneOperator` of DeepMind's PaperLib: 97 modules, 3,864 public theorems, 439 definitions. This file is part 2 of 2 (38 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Perturbation` | 44 | Monotone Operator Perturbations, Weighted Metrics, Inexact Quasi-Fejér, and Halpern Convergence |
| `PerturbedProjection` | 30 | Perturbed Projected Forward Iterations and Product-Space Saddle-Point Operators |
| `PolyhedralErrorBound` | 3 | Small-Residual Polyhedral Subregularity and Projected-Gradient Error Bounds |
| `PolyhedralMultifunction` | 13 | Polyhedral Multifunctions and Robinson's Error Bound Theorem |
| `PositiveConcaveInterference` | 6 | Positive Concave Interference Mappings and Geometric Convergence |
| `PreconditionedForwardBackward` | 29 | Weighted Opial Principle and Preconditioned Forward–Backward Splitting |
| `PreconditionedProximalPoint` | 76 | Preconditioned Proximal Point Algorithms and Proximal ALM |
| `ProjectionConvergence` | 10 | Restricted Demiclosedness, Projection Convergence, Maingé Dichotomy, and Suzuki's Lemma |
| `ProxDouglasRachford` | 26 | Proximal Douglas–Rachford Splitting and Minimal Displacement Theory |
| `PseudoMonotone` | 60 | Set-Valued Pseudo-Monotonicity, Weak Minty Regularity, and Pseudo-Convexity |
| `Pseudomonotone` | 47 | Monotone and Pseudomonotone Operators, Mosco Set Convergence, and Elliptic VIs |
| `PseudomonotoneExt` | 41 | Pseudomonotone and $(S_+)$ Dual Operators and Brézis–Carl–Le–Motreanu Surjectivity |
| `QuasiNonexpansive` | 64 | Quasi-Nonexpansive Operators, Strongly Quasi-Nonexpansive Iterations, and Causal Systems |
| `ReflectedSplitting` | 44 | One-Call Reflection Splittings: Forward-Reflected-Backward and Reflected-Forward-Backward |
| `RelocatedSplitting/DouglasRachford` | 43 | Douglas–Rachford Splitting, Attouch–Théra Duality, Fixed-Point Relocators, and Contractions |
| `RelocatedSplitting/MalitskyTam` | 36 | Relocated Malitsky–Tam Resolvent Splitting |
| `RelocatedSplitting/RelocatedConvergence` | 26 | Fixed-Point Relocators and Convergence of Relocated Fixed-Point Iterations |
| `RelocatedSplitting/ResolventRegularity` | 19 | Joint Resolvent Regularity, Projection Scaling, and Averaged Contractions |
| `ResolventCalculus` | 140 | Set-Valued Resolvent Calculus and Operator-Property Characterizations |
| `SaddleSubdifferential` | 22 | Saddle-Point Subdifferentials and Constrained Cocoercive Monotone Sums |
| `SeegerProjection` | 30 | Support-Function Duality and Seeger's Alternating Projection Theorem |
| `SingularInterval` | 54 | Singular One-Dimensional Maximal Monotone Graphs, Yosida Regularization, and Nemytskii Closedness |
| `SmoothMonotone` | 23 | Smooth Monotone Operators, First-Order Linearizations, and Regularized Subproblems |
| `SpanLowerBound` | 14 | Span-Based Fixed-Point Residual Lower Bounds for Nonexpansive Operators |
| `StandardInterference` | 19 | Standard Interference Functions and Power-Control Fixed-Point Theory |
| `StandardInterference/Basic` | 33 | Standard Interference Extensions and Thompson-Metric Fixed-Point Theory |
| `StandardInterference/MatrixResolvent` | 47 | Nonnegative Matrix Spectral Radius Bounds and Resolvent Neumann Series |
| `StandardInterference/MonomialMax` | 40 | Maximum-of-Monomials Interference Operators, Hinge Penalties, and Autodiff Graphs |
| `StandardInterference/Spectral` | 31 | Concave SIF Jacobians, Geometric Convergence, and Log-Log Convex Operators |
| `SubdifferentialFlow` | 56 | Subdifferential Differential Inclusions, Minimal Selection, and Bruck Asymptotics |
| `SubspaceSplitting` | 23 | Operator Douglas–Rachford Splitting and Subspace-Coupled ADMM |
| `SumRule` | 7 | Rockafellar's Full-Domain Sum Rule and Domain-Closure Resolvent Limit |
| `SumTheorem` | 4 | Rockafellar's Sum Theorem for Full-Domain Maximally Monotone Operators |
| `ThreeOperatorSplitting` | 51 | Extended Averaged Operators and Davis–Yin Three-Operator Splitting |
| `TsengArmijo` | 28 | Maximal Monotone Extensions and Tseng's Armijo–Goldstein Splitting |
| `TsengForwardBackward` | 32 | Tseng's Forward-Backward-Forward Splitting for Strongly Monotone Variational Inequalities |
| `VariableMetricFejer` | 83 | Positive Self-Adjoint Operator Cones, Vigier Convergence, and Variable-Metric Quasi-Fejér |
| `Yosida` | 54 | Yosida Approximations, Set-Valued Strong Monotonicity, and Resolvent Calculus |

### Monotone Operator Perturbations, Weighted Metrics, Inexact Quasi-Fejér, and Halpern Convergence

`PaperLib.Optimization.MonotoneOperator.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/Perturbation.lean) · 44 public theorems · 8 definitions · 1,255 lines

Reusable perturbation, weighted-metric, and convergence theory for maximally monotone and nonexpansive operators on real inner product and Hilbert spaces:

1. **Full-domain Lipschitz sums, strong-monotonicity shifts, and binary products**: Bauschke–Combettes maximal monotonicity of $A + G$ for maximally monotone $A$ and full-domain Lipschitz monotone $G$ (`IsMaximalMonotone.add_ofFun_of_lipschitzWith`), maximality of $A - \mu I$ for $\mu$-strongly monotone maximally monotone $A$ (`IsMaximalMonotone.sub_smul_id_of_isSetStronglyMonotone`), and coordinatewise $L^2$-binary products (`prodPairOp`, `IsMaximalMonotone.prodPairOp`).
2. **Weighted metric-operator monotonicity, firm nonexpansiveness, and preconditioned transfer**: `IsMetricMonotone`, `IsMetricMaximalMonotone`, `IsMetricStronglyMonotone`, `IsMetricFirmlyNonexpansive`, `IsMetricAveraged`, continuous linear invertibility of metric operators (`IsMetricOperator.bijective`, `IsMetricOperator.toContinuousLinearEquiv`), equivalence between `P`-maximal monotonicity and maximal monotonicity of `P ∘ A`, closure under `P`-monotone Lipschitz perturbations and value shifts, and the preconditioned transfer theorem for warped resolvents $K(z - T z) \in M(T z)$ with $W = P K$.
3. **Inexact quasi-Fejér weak convergence and proximal point convergence**: weak-to-strong upgrade in finite dimensions (`tendsto_of_tendsto_toWeakSpace_of_finiteDimensional`), Opial weak convergence for firmly nonexpansive iterations with summable additive errors (`existsUnique_mem_and_tendsto_toWeakSpace_of_inexact_firmlyNonexpansive`), and weak/strong convergence of exact resolvent iterations (`existsUnique_mem_and_tendsto_toWeakSpace_iterate_resolvent`).
4. **Vanishing-input contractions and Halpern–Wittmann strong convergence**: linear contraction with vanishing additive forcing (`tendsto_zero_of_le_mul_add_vanishing`), closedness and convexity of fixed-point sets of $1$-Lipschitz maps, and Halpern–Wittmann strong convergence (`halpernIter`, `tendsto_halpernIter_nearestPointProj`).
5. **Non-vacuity and hypothesis-sharpness witnesses**.

**Main declarations**

- Perturbations & binary products: `IsMaximalMonotone.add_ofFun_of_lipschitzWith`, `IsMaximalMonotone.sub_smul_id_of_isSetStronglyMonotone`, `prodPairOp`, `prodPairOp_def`, `mem_prodPairOp_iff`, `isSetMonotone_prodPairOp`, `IsMaximalMonotone.prodPairOp`.
- Weighted metric monotonicity & transfer: `IsMetricMonotone`, `IsMetricMaximalMonotone`, `IsMetricStronglyMonotone`, `IsMetricFirmlyNonexpansive`, `IsMetricAveraged`, `isMetricFirmlyNonexpansive_iff_two_smul_sub_id_nonexpansive`, `IsMetricFirmlyNonexpansive.isMetricAveraged_half`, `IsMetricOperator.bijective`, `IsMetricOperator.toContinuousLinearEquiv`, `isMetricMaximalMonotone_iff_image`, `isMetricMaximalMonotone_add_ofFun_of_lipschitzWith`, `IsMetricMaximalMonotone.shiftValOp`, `isMetricMaximalMonotone_preimage_of_comp`, `isMetricFirmlyNonexpansive_of_warped_resolvent`, `isMetricAveraged_half_of_warped_resolvent`.
- Inexact quasi-Fejér & proximal point: `tendsto_of_tendsto_toWeakSpace_of_finiteDimensional`, `existsUnique_mem_and_tendsto_toWeakSpace_of_inexact_firmlyNonexpansive`, `existsUnique_mem_and_tendsto_of_inexact_firmlyNonexpansive_of_finiteDimensional`, `existsUnique_mem_and_tendsto_toWeakSpace_iterate_resolvent`, `existsUnique_mem_and_tendsto_iterate_resolvent_of_finiteDimensional`.
- Vanishing-input contraction & Halpern–Wittmann: `tendsto_zero_of_le_mul_add_vanishing`, `isClosed_fixedPoints_of_lipschitzWith_one`, `convex_fixedPoints_of_lipschitzWith_one`, `halpernIter`, `halpernIter_def`, `halpernIter_zero`, `halpernIter_succ`, `tendsto_halpernIter_nearestPointProj`.
- Witnesses: `exists_nontrivial_isMetricMonotone_witness`, `exists_nontrivial_isMetricMaximalMonotone_witness`, `exists_nontrivial_isMetricFirmlyNonexpansive_witness`, `exists_nontrivial_isMetricAveraged_witness`, `vanishing_input_contraction_sharpness_kappa_one`.

**Literature-linked results**

- *theorem, exact match* — Proves maximal monotonicity of full-domain Lipschitz perturbations A + B (in standard and variable metrics) and Halpern's strong convergence to the metric projection onto Fix(T). (5 declarations; Bauschke & Combettes 2017; Brézis 1973; Halpern 1967; Combettes & Vũ 2012)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Brézis 1973](https://doi.org/10.1016/s0304-0208(08)x7125-7), *Opérateurs maximaux monotones et semi-groupes de contractions dans les espaces de Hilbert*; [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Combettes & Vũ 2012](https://doi.org/10.1016/j.na.2012.09.008), *Variable metric quasi-Fejér monotonicity*; [Halpern 1967](https://doi.org/10.1090/s0002-9904-1967-11864-0), *Fixed points of nonexpanding maps*


### Perturbed Projected Forward Iterations and Product-Space Saddle-Point Operators

`PaperLib.Optimization.MonotoneOperator.PerturbedProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/PerturbedProjection.lean) · 30 public theorems · 5 definitions · 965 lines

Quantitative contraction, neighborhood-convergence, and primal-dual saddle-point operator theory for exact and additively perturbed projected forward schemes on real Hilbert spaces, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Affine contraction recurrences & asymptotic neighborhood bounds**: discrete convolution bound, uniform geometric-sum bound, asymptotic `Filter.limsup` neighborhood bound, and exact limit / `Filter.limsup` equality attainment at constant forcing.
2. **Exact projected forward step (Koshal–Nedić–Shanbhag)**: one-step squared-norm contraction towards a Stampacchia variational inequality solution for strongly monotone Lipschitz operators on nonempty closed convex subsets of real Hilbert spaces, and optimal step-size contraction at `γ = μ / L ^ 2`.
3. **Perturbed projected forward step & neighborhood convergence**: parametric Young-inequality contraction bounds under additive operator perturbations, canonical balanced bound (`c₁ = μ / 2`, `c₀ = 1`), feasibility invariance, finite-horizon iterate bound, and asymptotic neighborhood bound for step sizes `2 * γ * L ^ 2 < μ`.
4. **Product-space saddle-point operator bridge**: `L²`-product constraint set `MonotoneOperator.saddleSet` and primal-dual operator `MonotoneOperator.saddleOp` on `WithLp 2 (E × F)`, coordinatewise splitting of `Optimization.metricProj`, strong monotonicity for strongly convex-strongly concave differentiable Lagrangians, variational inequality equivalence with `IsSaddlePointOn`, and unique saddle-point existence.
5. **Bilinear-quadratic saddle-point and sharpness witnesses**: concrete strongly convex-strongly concave bilinearly coupled Lagrangian on `[-1, 1] × [0, ∞)` and constant-forcing sharpness of the affine recurrence `limsup` bound.

**Main definitions**

- `MonotoneOperator.saddleSet`, `MonotoneOperator.saddleOp`
- `MonotoneOperator.bilinearQuadLagrangian`, `MonotoneOperator.bilinearQuadGradX`, `MonotoneOperator.bilinearQuadGradY`

**Main results**

- Affine recurrences: `MonotoneOperator.le_pow_mul_add_sum_of_affine_recurrence`, `MonotoneOperator.le_pow_mul_add_div_of_affine_recurrence`, `MonotoneOperator.limsup_le_of_affine_recurrence`, `MonotoneOperator.limsup_eq_of_affine_recurrence_eq`
- Exact & perturbed projected forward steps: `MonotoneOperator.norm_metricProj_sub_smul_sq_le`, `MonotoneOperator.norm_metricProj_sub_smul_sq_le_opt`, `MonotoneOperator.norm_metricProj_sub_smul_add_sq_le_young_sharp`, `MonotoneOperator.norm_metricProj_sub_smul_add_sq_le_young`, `MonotoneOperator.norm_metricProj_sub_smul_add_sq_le`, `MonotoneOperator.mem_of_perturbed_proj_iter`, `MonotoneOperator.norm_sub_sq_le_of_perturbed_proj_iter`, `MonotoneOperator.limsup_norm_sq_le_of_perturbed_proj_iter`
- Saddle-point operator bridge: `MonotoneOperator.metricProj_saddleSet`, `MonotoneOperator.isStronglyMonotoneOperatorOn_saddleOp`, `MonotoneOperator.isVariationalInequalitySol_saddleOp_iff_isSaddlePointOn_of_convexOn`, `MonotoneOperator.isVariationalInequalitySol_saddleOp_iff_isSaddlePointOn`, `MonotoneOperator.existsUnique_isSaddlePointOn_of_strongConvex_strongConcave`
- Witnesses: `MonotoneOperator.bilinearQuadSaddle_witness`, `MonotoneOperator.affine_recurrence_limsup_sharpness_witness`

**Literature-linked results**

- *theorem, close match* — Proves quantitative contraction and asymptotic neighborhood bounds for perturbed projected forward iterations and unique existence of strongly convex-concave saddle points. (6 declarations; Facchinei & Pang 2004; Bauschke & Combettes 2017)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*


### Small-Residual Polyhedral Subregularity and Projected-Gradient Error Bounds

`PaperLib.Optimization.MonotoneOperator.PolyhedralErrorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/PolyhedralErrorBound.lean) · 3 public theorems · 0 definitions · 302 lines

This module extends Robinson's polyhedral metric subregularity theorem (`PaperLib.Optimization.MonotoneOperator.PolyhedralMultifunction`) to global small-residual neighborhoods and derives the Luo--Tseng local projected-gradient error bound for affine variational inequalities over convex polyhedra in finite-dimensional real inner product spaces.

**Main declarations**

- `MonotoneOperator.exists_norm_lt_metricSubregularity_of_isPolyhedralMultifunction`: global small-residual Robinson error bound `dist(x, zer(F)) ≤ κ * ‖y‖` whenever `y ∈ F x` and `‖y‖ < ε`.
- `MonotoneOperator.exists_projGrad_errorBound_of_isConvexPolyhedron`: Luo--Tseng local projected-gradient error bound `dist(x, VI(D, T)) ≤ ℓ * ‖P_D(x - ρ⁻¹ • T x) - x‖` when `‖P_D(x - ρ⁻¹ • T x) - x‖ < ε`.
- `MonotoneOperator.not_norm_lt_metricSubregular_cube_real`: cubic sharpness counterexample on `ℝ` showing failure of the small-residual bound for the non-polyhedral monotone operator `x ↦ {x^3}`.

**Literature-linked results**

- *theorem, exact match* — Proves Robinson's small-residual metric subregularity for polyhedral multifunctions and the Luo–Tseng local projected-gradient error bound over convex polyhedra. (3 declarations; Robinson 1981; Luo & Tseng 1993; Mangasarian & Shiau 1987; Facchinei & Pang 2004)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Robinson 1981](https://doi.org/10.1007/bfb0120929), *Some continuity properties of polyhedral multifunctions*; [Luo & Tseng 1993](https://doi.org/10.1007/bf02096261), *Error bounds and convergence analysis of feasible descent methods: a general approach*; [Mangasarian & Shiau 1987](https://doi.org/10.1137/0325033), *Lipschitz continuity of solutions of linear inequalities, programs and complementarity problems*


### Polyhedral Multifunctions and Robinson's Error Bound Theorem

`PaperLib.Optimization.MonotoneOperator.PolyhedralMultifunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/PolyhedralMultifunction.lean) · 13 public theorems · 1 definitions · 439 lines

Polyhedral multifunctions (Robinson 1981) on real topological vector and finite-dimensional real inner product spaces, closure properties under affine maps, inversion, sums, products, convex normal cones, indicator subdifferentials, and the composite proximal ALM KKT operator, together with Robinson's local linear metric subregularity error bound and nontrivial sharpness witnesses.

**Main declarations**

- Definition & closure: `IsPolyhedralMultifunction`, `isPolyhedralMultifunction_def`, `isPolyhedralMultifunction_ofFun_continuousAffineMap`, `IsPolyhedralMultifunction.opInv`, `IsPolyhedralMultifunction.add_continuousAffineMap`, `IsPolyhedralMultifunction.prod`, `isPolyhedralMultifunction_convexNormalCone`, `isPolyhedralMultifunction_subdifferential_indicatorEReal`, `isPolyhedralMultifunction_compositeKKTOp`.
- Robinson's Error Bound Theorem (1981): `exists_metricSubregularity_of_isPolyhedralMultifunction`, `exists_infDist_metricSubregularity_of_isPolyhedralMultifunction`.
- Witnesses: `not_metricSubregular_cube_real`, `not_isPolyhedralMultifunction_cube_real`, `exists_nontrivial_isPolyhedralMultifunction_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves polyhedrality of affine maps, polyhedral normal cones, and composite KKT operators, together with Robinson's metric subregularity / error bound theorem. (6 declarations; Robinson 1981; Mangasarian & Shiau 1987; Rockafellar & Wets 1998)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Robinson 1981](https://doi.org/10.1007/bfb0120929), *Some continuity properties of polyhedral multifunctions*; [Mangasarian & Shiau 1987](https://doi.org/10.1137/0325033), *Lipschitz continuity of solutions of linear inequalities, programs and complementarity problems*


### Positive Concave Interference Mappings and Geometric Convergence

`PaperLib.Optimization.MonotoneOperator.PositiveConcaveInterference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/PositiveConcaveInterference.lean) · 6 public theorems · 1 definitions · 412 lines

Flags: 1 formalization caveat

Foundational geometric convergence theory for positive concave mappings on finite-dimensional nonnegative orthants `OrthantMonotone.nonnegOrthant ι`, building on `Optimization.IsPositiveConcave` (`PaperLib.Optimization.MonotoneOperator.ConditionalEigenvalue`), `Optimization.IsStandardInterference` (`PaperLib.Optimization.MonotoneOperator.StandardInterference`), and `Metric.thompsonDist` (`PaperLib.Topology.MetricSpace.ThompsonCone`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Optimization.thompsonRatio`: the symmetric projective Thompson ratio $\mu(x, y) = \max_i \max(x_i / y_i, y_i / x_i)$ for vectors $x, y : \iota \to \mathbb{R}$.

**Main results**

- `Optimization.thompsonRatio_def` and `Optimization.thompsonRatio_eq_exp_thompsonDist`: on the open positive orthant `Metric.PosOrthant ι`, `thompsonRatio x y = Real.exp (Metric.thompsonDist x y)`.
- `Optimization.IsPositiveConcave.thompsonRatio_apply_le`: for a positive concave mapping `D` admitting a fixed point `qStar`, the projective ratio `thompsonRatio (D q) qStar - 1` contracts by `1 - δ` with `δ = Finset.univ.inf' _ (fun i ↦ D 0 i / qStar i) ∈ (0, 1]`.
- `Optimization.IsPositiveConcave.exists_geom_rate_iterate_tendsto`: explicit geometric rate `r ∈ [0, 1)` and constant `C ≥ 0` bounding `‖D^[t] q₀ - qStar‖ ≤ C * r ^ t` for all `t : ℕ` and strictly positive `q₀`, yielding norm convergence `D^[t] q₀ → qStar`.
- `Optimization.exists_positiveConcave_witness_fin2` and `Optimization.exists_not_geom_rate_of_zero_noise_fin2`: two-dimensional affine witness attaining geometric rate `1 / 2` and sharpness example showing convergence fails without positivity.

**Literature-linked results**

- *theorem, close match* — Proves exponential equivalence with Thompson's metric and geometric convergence of positive concave fixed-point iterations on the positive orthant. (4 declarations; Krause & Nussbaum 1993; Zeidler 1989)

**Sources**: [Zeidler 1989](https://openalex.org/W2582171088), *Nonlinear Functional Analysis and Its Applications, II/A: Linear Monotone Operators*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Krause & Nussbaum 1993](https://doi.org/10.1016/0362-546x(93)90074-3), *A limit set trichotomy for self-mappings of normal cones in Banach spaces*


### Weighted Opial Principle and Preconditioned Forward–Backward Splitting

`PaperLib.Optimization.MonotoneOperator.PreconditionedForwardBackward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/PreconditionedForwardBackward.lean) · 29 public theorems · 1 definitions · 872 lines

Flags: 1 formalization caveat

Weighted Browder demiclosedness, Opial weak convergence, Krasnoselskii–Mann convergence in a metric-operator norm `‖·‖_M`, maximal monotonicity of Lipschitz monotone perturbations `A + G`, and convergence of preconditioned forward–backward splitting `precondFBStep` for $0 \in A(x) + B(x)$:

1. **Weighted Browder demiclosedness, Opial lemma, and Krasnoselskii–Mann convergence**: `metric_browder_demiclosed` for `IsMetricNonexpansive` operators, Opial's weak convergence criterion in the $M$-metric (`opial_tendsto_toWeakSpace_of_tendsto_metricNorm_sub`), and Krasnoselskii–Mann weak/strong convergence for operators with cocoercive displacement.
2. **Lipschitz monotone perturbations**: `IsMaximalMonotone.opAdd_ofFun_of_lipschitzWith` showing `opAdd A (ofFun G)` is maximally monotone for maximally monotone `A` and monotone Lipschitz `G`.
3. **Preconditioned forward–backward splitting**: `precondFBStep hM A B σ x := precondResolvent M A σ (x - σ • metricInv hM (B x))`, fixed-point / zero-set identification with `zeroSet (opAdd A (ofFun B))`, $M$-averagedness and one-step quadratic contraction under `0 < σ ≤ 2 * β * lMin`, and weak (resp. finite-dimensional strong) convergence of relaxed and unrelaxed iterations for `0 < σ < 2 * β * lMin`.
4. **Non-vacuity and sharpness witnesses**.

**Main declarations**

- Unless prefixed by a root namespace, declarations live in namespace `MonotoneOperator`:
- Demiclosedness, Opial & KM: `metric_browder_demiclosed`, `IsMetricNonexpansive.isWeaklyDemiclosedAtZero`, `eq_of_tendsto_metricNorm_sub_of_tendsto_subseq_toWeakSpace`, `opial_tendsto_toWeakSpace_of_tendsto_metricNorm_sub`, `metricNorm_krasnoselskiiMann_succ_sub_sq_le`, `existsUnique_tendsto_toWeakSpace_krasnoselskiiMann_of_isMetricCocoercive_id_sub`, `existsUnique_tendsto_toWeakSpace_iterate_of_isMetricCocoercive_id_sub`, `existsUnique_tendsto_iterate_of_isMetricCocoercive_id_sub_of_finiteDimensional`, `IsMaximalMonotone.opAdd_ofFun_of_lipschitzWith`.
- Preconditioned forward–backward: `precondFBStep`, `precondFBStep_def`, `precondFBStep_apply`, `precondFBStep_zero_right`, `IsMaximalMonotone.eq_precondFBStep_iff`, `IsMaximalMonotone.precondFBStep_mem`, `IsMaximalMonotone.isFixedPt_precondFBStep_iff`, `IsMaximalMonotone.fixedPoints_precondFBStep`, `isMetricCocoercive_id_sub_precondFBStep`, `isMetricCocoercive_id_sub_precondFBStep_of_isCocoercive`, `isMetricAveragedIoc_precondFBStep`, `isMetricAveragedIoc_precondFBStep_of_isCocoercive`, `isMetricNonexpansive_precondFBStep_of_isCocoercive`, `metricNorm_precondFBStep_sub_sq_add_le_of_isCocoercive`, `metricNorm_precondFBStep_sub_zero_sq_add_le_of_isCocoercive`, `existsUnique_mem_zeroSet_and_tendsto_toWeakSpace_precondFB_km`, `existsUnique_mem_zeroSet_and_tendsto_toWeakSpace_iterate_precondFB`, `existsUnique_mem_zeroSet_and_tendsto_iterate_precondFB_of_finiteDimensional`.
- Witnesses: `exists_nontrivial_precondFB_convergent_witness`, `exists_nonneg_cone_precondFB_witness`, `exists_precondFBStep_critical_and_divergent_witness`.

**Literature-linked results**

- *theorem, close match* — Proves M-norm Browder demiclosedness, weighted Opial weak convergence, and weak/finite-dimensional strong convergence of preconditioned forward-backward splitting. (6 declarations; Combettes & Vũ 2012; Vũ 2013; Opial 1967; Bauschke & Combettes 2017)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Combettes & Vũ 2012](https://doi.org/10.1016/j.na.2012.09.008), *Variable metric quasi-Fejér monotonicity*; [Vũ 2013](https://doi.org/10.1007/s10444-011-9254-8), *A splitting algorithm for dual monotone inclusions involving cocoercive operators*; [Opial 1967](https://doi.org/10.1090/s0002-9904-1967-11761-0), *Weak convergence of the sequence of successive approximations for nonexpansive mappings*


### Preconditioned Proximal Point Algorithms and Proximal ALM

`PaperLib.Optimization.MonotoneOperator.PreconditionedProximalPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/PreconditionedProximalPoint.lean) · 76 public theorems · 16 definitions · 1,485 lines

Flags: 4 formalization caveats

Preconditioned inexact proximal point theory for maximally monotone operators on real Hilbert spaces (Li–Sun–Toh 2020) and the convex composite proximal augmented Lagrangian (`proxALM`) saddle-operator bridge.

**Main declarations**

- Metric operators & weighted geometry: `IsMetricOperator`, `prodMetricOp`, `metricNorm`, `metricInfDist`, `abs_inner_metric_le`, `metricNorm_add_le`, `metricNorm_sub_sq`, `sqrt_lower_mul_norm_le_metricNorm`, `metricNorm_le_sqrt_upper_mul_norm`, `norm_apply_le_sqrt_upper_mul_metricNorm`, `metricInfDist_triangle`, `sqrt_lower_mul_infDist_le_metricInfDist`, `metricInfDist_le_sqrt_upper_mul_infDist`.
- Resolvent & projection: `precondResolvent`, `IsMaximalMonotone.existsUnique_precondResolvent_mem`, `IsMaximalMonotone.precondResolvent_firm_nonexpansive`, `IsMaximalMonotone.metricNorm_sub_precondResolvent_le`, `metricProj`, `existsUnique_metricProj`.
- Inexact `pPPA`: `pppa_metricInfDist_le`, `pppa_isBounded_range`, `pppa_tendsto_zeroSet`, `pPPAContractionRate`, `pppa_linear_contraction`, `pppa_linear_contraction_of_euc_subregular`, `pppa_linear_contraction_of_euc_subregular_ball`, `pppa_linear_contraction_of_global_subregular`, `metricInfDist_le_sqrt_upper_mul_of_euc_subregular`, `tendsto_pPPAContractionRate_nhds`, `pPPAContractionRate_limit_lt_one`, `tendsto_pPPAContractionRate_atTop`.
- Composite `proxALM`: `CompositeState`, `compositeMetricOp`, `compositePrimalObj`, `compositeDualObj`, `compositeKKTOp`, `isMaximalMonotone_compositeKKTOp`, `isMinOn_compositePrimalObj_of_mem_zeroSet`, `isMinOn_compositeDualObj_of_mem_zeroSet`, `compositeAugLag`, `proxALMSubproblem`, `proxALMDualUpdate`, `hasGradientAt_proxALMSubproblem`, `mem_compositeKKTOp_of_proxALM_step`, `metricNorm_sub_precondResolvent_compositeKKTOp_le`.
- Witnesses: `exists_nontrivial_isMetricOperator_witness`, `exists_metricInfDist_le_and_lt_infDist_of_lower_lt_one`.

**Literature-linked results**

- *theorem, close match* — Proves M-firm nonexpansiveness of preconditioned resolvents, Rockafellar's proximal ALM–pPPA equivalence on the composite KKT operator, and linear error-bound contraction. (5 declarations; Rockafellar 1976; Rockafellar 1976; Bauschke & Combettes 2017)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Rockafellar 1976](https://doi.org/10.1137/0314056), *Monotone Operators and the Proximal Point Algorithm*; [Rockafellar 1976](https://doi.org/10.1287/moor.1.2.97), *Augmented Lagrangians and Applications of the Proximal Point Algorithm in Convex Programming*; [Combettes & Vũ 2012](https://doi.org/10.1016/j.na.2012.09.008), *Variable metric quasi-Fejér monotonicity*


### Restricted Demiclosedness, Projection Convergence, Maingé Dichotomy, and Suzuki's Lemma

`PaperLib.Optimization.MonotoneOperator.ProjectionConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/ProjectionConvergence.lean) · 10 public theorems · 0 definitions · 777 lines

This module provides four reusable Hilbert-space and sequence-convergence tools extending `PaperLib.Analysis.FormalizedPaper.FirmlyNonexpansive` and `PaperLib.Optimization.GameTheory.VariationalInequality`:

1. **Restricted Browder demiclosedness on closed convex subsets**: if $C \subseteq H$ is closed and convex in a real inner product space and $S : H \to H$ is nonexpansive on $C$, then any weakly convergent sequence $(x_n) \subseteq C$ with $x_n \rightharpoonup x^*$ and $x_n - S(x_n) \to y$ satisfies $x^* \in C$ and $x^* - S(x^*) = y$ (in particular, $I - S$ is demiclosed at $0$ on $C$).
2. **Martínez-Yanes–Xu projection convergence principle**: on a real Hilbert space, if $C$ is nonempty closed convex, $u = P_C(v)$, every weak subsequential limit of $(x_n)$ belongs to $C$, and $\|x_n - v\| \le \|u - v\|$ for all $n$, then $x_n \to u$ strongly.
3. **Maingé's ascent-index dichotomy**: any real sequence $(\Gamma_n)$ failing eventual antitonicity admits a monotone divergent index map $\tau : \mathbb{N} \to \mathbb{N}$ such that eventually $\tau(n) \le n$, $\Gamma_{\tau(n)} < \Gamma_{\tau(n)+1}$, and $\Gamma_n \le \Gamma_{\tau(n)+1}$.
4. **Suzuki's asymptotic-regularity lemma**: for bounded sequences $(x_n), (y_n)$ in a real inner product space linked by $x_{n+1} = \beta_n x_n + (1 - \beta_n) y_n$ with $\beta_n \in [a, b] \subset (0, 1)$ and $\limsup (\|y_{n+1} - y_n\| - \|x_{n+1} - x_n\|) \le 0$, one has $\|y_n - x_n\| \to 0$.

**Main declarations**

- `MonotoneOperator.mem_of_tendsto_toWeakSpace_of_isClosed_convex`
- `MonotoneOperator.browder_demiclosed_on`, `MonotoneOperator.isFixedPt_of_tendsto_toWeakSpace_on`, `MonotoneOperator.isFixedPt_subtype_of_tendsto_toWeakSpace`
- `MonotoneOperator.tendsto_nearestPointProj_of_weakCluster_of_norm_le`, `MonotoneOperator.tendsto_hilbertProjection_of_weakCluster_of_norm_le`
- `MonotoneOperator.exists_monotone_tendsto_atTop_of_not_eventually_antitone`
- `MonotoneOperator.tendsto_sub_zero_of_convexCombo_limsup_le`
- `MonotoneOperator.demiclosed_on_unitBall_witness`, `MonotoneOperator.suzuki_sharpness_unbounded_witness`

**Literature-linked results**

- *theorem, exact match* — Proves restricted Browder demiclosedness on closed convex sets, norm convergence to the metric projection under weak cluster bounds, Maingé's sequence dichotomy, and Suzuki's convex-combination convergence lemma. (5 declarations; Browder & Petryshyn 1967; Maingé 2008; Suzuki 2005; Bauschke & Combettes 2017)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Browder & Petryshyn 1967](https://doi.org/10.1016/0022-247x(67)90085-6), *Construction of fixed points of nonlinear mappings in Hilbert space*; [Maingé 2008](https://doi.org/10.1007/s11228-008-0102-z), *Strong Convergence of Projected Subgradient Methods for Nonsmooth and Nonstrictly Convex Minimization*; [Suzuki 2005](https://doi.org/10.1016/j.jmaa.2004.11.017), *Strong convergence of Krasnoselskii and Mann's type sequences for one-parameter nonexpansive semigroups without Bochner integrals*


### Proximal Douglas–Rachford Splitting and Minimal Displacement Theory

`PaperLib.Optimization.MonotoneOperator.ProxDouglasRachford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/ProxDouglasRachford.lean) · 26 public theorems · 3 definitions · 840 lines

Standard and relaxed proximal Douglas–Rachford splitting operators for proper convex lower semicontinuous extended-real functionals on real Hilbert spaces, reflected-proximal nonexpansiveness and Fejér-type descent inequalities, Karush–Kuhn–Tucker fixed-point characterizations, finite-dimensional convergence under exact and summable-error iterations, and minimal displacement vectors with strong hyperplane separation.

**Main declarations**

- Proximal Douglas–Rachford operators: `MonotoneOperator.proxDouglasRachfordOp`, `MonotoneOperator.proxDouglasRachfordOp_def`, `MonotoneOperator.proxDouglasRachfordOp_apply`, `MonotoneOperator.sub_proxDouglasRachfordOp_eq_sub`, `MonotoneOperator.relaxedProxDouglasRachfordOp`, `MonotoneOperator.relaxedProxDouglasRachfordOp_def`, `MonotoneOperator.relaxedProxDouglasRachfordOp_apply`, `MonotoneOperator.relaxedProxDouglasRachfordOp_one`, `MonotoneOperator.relaxedProxDouglasRachfordOp_eq_add_smul_sub`, `MonotoneOperator.sub_relaxedProxDouglasRachfordOp_eq_smul`.
- Nonexpansiveness & Fejér descent inequalities: `MonotoneOperator.lipschitzWith_one_two_smul_proximalMap_sub_id`, `MonotoneOperator.norm_relaxedProxDouglasRachfordOp_sub_sq_add_le`, `MonotoneOperator.norm_proxDouglasRachfordOp_sub_sq_add_le`, `MonotoneOperator.lipschitzWith_one_proxDouglasRachfordOp`, `MonotoneOperator.lipschitzWith_one_relaxedProxDouglasRachfordOp`, `MonotoneOperator.norm_relaxedProxDouglasRachfordOp_sub_fixedPt_sq_add_le`.
- Fixed points & KKT optimality: `MonotoneOperator.isMinOn_add_of_subdifferential_pair`, `MonotoneOperator.mem_fixedPoints_proxDouglasRachfordOp_iff`, `MonotoneOperator.fixedPoints_relaxedProxDouglasRachfordOp`, `MonotoneOperator.mem_fixedPoints_proxDouglasRachfordOp_of_subdifferential_pair`.
- Finite-dimensional convergence: `MonotoneOperator.tendsto_inexact_relaxedProxDouglasRachford`, `MonotoneOperator.tendsto_relaxedProxDouglasRachford`, `MonotoneOperator.tendsto_proxDouglasRachford_iterate`.
- Minimal displacement & strong separation: `MonotoneOperator.isClosed_sub_of_isCompact_isClosed`, `MonotoneOperator.minimalDisplacementVec`, `MonotoneOperator.minimalDisplacementVec_def`, `MonotoneOperator.minimalDisplacementVec_mem_sub`, `MonotoneOperator.minimalDisplacementVec_eq_zero_iff`, `MonotoneOperator.strongly_separating_hyperplane_of_disjoint`.

**Literature-linked results**

- *theorem, exact match* — Proves nonexpansiveness, KKT fixed-point characterization, convergence of proximal Douglas–Rachford iterates, and properties of the minimal displacement vector. (5 declarations; Eckstein & Bertsekas 1992; Bauschke, Combettes & Luke 2004; Bauschke & Combettes 2017)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Eckstein & Bertsekas 1992](https://doi.org/10.1007/bf01581204), *On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators*; [Lions & Mercier 1979](https://doi.org/10.1137/0716071), *Splitting Algorithms for the Sum of Two Nonlinear Operators*; [Bauschke, Combettes & Luke 2004](https://doi.org/10.1016/j.jat.2004.02.006), *Finding best approximation pairs relative to two closed convex sets in Hilbert spaces*


### Set-Valued Pseudo-Monotonicity, Weak Minty Regularity, and Pseudo-Convexity

`PaperLib.Optimization.MonotoneOperator.PseudoMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/PseudoMonotone.lean) · 60 public theorems · 8 definitions · 966 lines

Flags: 1 formalization caveat

Set-valued generalized monotonicity, weak Minty variational regularity, differentiable pseudo-convexity, and domain-Lipschitz composite subdifferential calculus on real inner product and Hilbert spaces:

1. **Generalized monotonicity & weak Minty**: `IsSetPseudoMonotone`, normal-cone sum bridges, `SatisfiesWeakMintyOn`, `IsPowerUniformlyMonotone`, `IsPowerUniformlyPseudoMonotone`, Zălinescu's subdifferential bridge, and `SatisfiesStarPowerMonotoneOn`.
2. **Differentiable pseudo-convexity**: `IsPseudoConvexWithGradOn`, Karamardian–Schaible gradient pseudo-monotonicity, and Borwein–Lewis fractional pseudo-convexity.
3. **Domain-Lipschitz composite subdifferentials & resolvent growth**: Pasch–Hausdorff extension `domainLipschitzExt`, interior-free sum rule $\partial(\iota_D + h_2 \circ L) = N_D + L^* \circ \partial h_2 \circ L$, maximal monotonicity, effective domain $D$, and linear stepsize growth $\|P_D(w) - J_{\gamma C}(P_D(w) - \gamma u)\| \le \gamma(\|u\| + L_h \|L\|)$.
4. **Separation witnesses**: `radialPseudoMonotoneMap` ($x \mapsto (2 / \|x\| - 1) x$) and its unit-ball normal-cone sum separate power-uniform and set-valued pseudo-monotonicity from monotonicity on every nontrivial real inner product space.

**Main declarations**

- `IsSetPseudoMonotone`, `isSetPseudoMonotone_ofFun_iff`, `isSetPseudoMonotone_opAdd_convexNormalCone_of_isPseudoMonotoneOperatorOn`, `SatisfiesWeakMintyOn`, `IsPowerUniformlyMonotone`, `IsPowerUniformlyPseudoMonotone`, `isPowerUniformlyMonotone_two_iff_isSetStronglyMonotone`, `isPowerUniformlyMonotone_subdifferential_of_isUniformlyConvexWith_rpow`, `SatisfiesStarPowerMonotoneOn`, `IsPowerUniformlyPseudoMonotone.subsingleton_zeroSet`
- `IsPseudoConvexWithGradOn`, `IsPseudoConvexWithGradOn.isPseudoMonotoneOperatorOn`, `IsPseudoConvexWithGradOn.isSetPseudoMonotone_opAdd_convexNormalCone`, `isPseudoConvexWithGradOn_div_of_convexOn_concaveOn`, `isPseudoConvexWithGradOn_div_affine_of_convexOn`
- `domainLipschitzExt`, `indicatorEReal_add_comp_eq_domainLipschitzExt`, `subdifferential_indicatorEReal_add_comp_eq_opAdd`, `isMaximalMonotone_convexNormalCone_opAdd_adjoint_subdifferential`, `effectiveDomain_convexNormalCone_opAdd_adjoint_subdifferential`, `norm_nearestPointProj_sub_resolvent_indicator_add_comp_le`
- `radialPseudoMonotoneMap`, `norm_sub_sq_le_inner_radialPseudoMonotoneMap`, `exists_inner_radialPseudoMonotoneMap_sub_eq_neg_quarter`, `not_isMonotoneOperatorOn_radialPseudoMonotoneMap`, `isPowerUniformlyPseudoMonotone_opAdd_normalCone_radialPseudoMonotoneMap`, `not_isSetMonotone_opAdd_normalCone_radialPseudoMonotoneMap`

**Literature-linked results**

- *theorem, close match* — Proves zero-set uniqueness under power-uniform pseudo-monotonicity, gradient characterizations of pseudo-convexity, and strict separation of pseudo-monotone from monotone operators. (5 declarations; Facchinei & Pang 2004; Rockafellar & Wets 1998; Mangasarian 1994)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*


### Monotone and Pseudomonotone Operators, Mosco Set Convergence, and Elliptic VIs

`PaperLib.Optimization.MonotoneOperator.Pseudomonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/Pseudomonotone.lean) · 47 public theorems · 5 definitions · 1,178 lines

This module develops monotone, maximal monotone, strongly monotone, and pseudomonotone operators `A : X → StrongDual ℝ X` on real normed spaces, Mosco set convergence bridged to `TauCeti.TendstoMosco`, and unique solvability of elliptic variational inequalities governed by pseudomonotone strongly monotone operators and convex lower semicontinuous potentials on reflexive real normed spaces (Mosco 1969; Migórski–Ochal–Sofonea 2013, Prop. 3.66 & Thm. 3.69(i); Migórski–Ochal–Sofonea 2018, Thm. 4).

**Main declarations**

- `MonotoneOperator.IsMonotoneOp`, `MonotoneOperator.isMonotoneOp_def`, `MonotoneOperator.isMonotoneOp_iff`, `MonotoneOperator.IsMaximalMonotoneOp`, `MonotoneOperator.isMaximalMonotoneOp_def`, `MonotoneOperator.isMaximalMonotoneOp_iff`, `MonotoneOperator.IsStronglyMonotoneOp`, `MonotoneOperator.isStronglyMonotoneOp_def`, `MonotoneOperator.isStronglyMonotoneOp_iff`, `MonotoneOperator.IsPseudomonotoneOp`, `MonotoneOperator.isPseudomonotoneOp_def`, `MonotoneOperator.isPseudomonotoneOp_iff`.
- `MonotoneOperator.exists_norm_le_of_isBounded_of_tendsto_toWeakSpace`, `MonotoneOperator.isBoundedUnder_le_apply_sub_of_tendsto_toWeakSpace`, `MonotoneOperator.isBoundedUnder_ge_apply_sub_of_tendsto_toWeakSpace`, `MonotoneOperator.isBoundedUnder_le_apply_of_tendsto_toWeakSpace`, `MonotoneOperator.isBoundedUnder_ge_apply_of_tendsto_toWeakSpace`.
- `MonotoneOperator.IsMonotoneOp.isMaximalMonotoneOp_of_hemicontinuous`, `MonotoneOperator.IsMonotoneOp.isMaximalMonotoneOp_of_continuous`, `MonotoneOperator.IsPseudomonotoneOp.tendsto_apply`, `MonotoneOperator.IsPseudomonotoneOp.continuous_apply_sub`, `MonotoneOperator.isPseudomonotoneOp_iff_of_reflexive`, `MonotoneOperator.IsMonotoneOp.isPseudomonotoneOp_of_hemicontinuous`, `MonotoneOperator.IsMonotoneOp.isPseudomonotoneOp_of_continuous`.
- `MonotoneOperator.IsMoscoSetConvergent`, `MonotoneOperator.isMoscoSetConvergent_def`, `MonotoneOperator.isMoscoSetConvergent_iff`, `MonotoneOperator.IsMoscoSetConvergent.tendstoMosco`, `MonotoneOperator.isMoscoSetConvergent_of_tendstoMosco`, `MonotoneOperator.isMoscoSetConvergent_iff_tendstoMosco`.
- `MonotoneOperator.existsUnique_ellipticVI_of_pseudomonotone_of_stronglyMonotone`, `MonotoneOperator.existsUnique_ellipticVI_of_pseudomonotone_of_stronglyMonotone_univ`.
- `MonotoneOperator.exists_nontrivial_hilbert_ellipticVI_witness`, `MonotoneOperator.exists_isPseudomonotoneOp_not_isMonotoneOp`, `MonotoneOperator.ellipticVI_sharpness_without_stronglyMonotone`, `MonotoneOperator.exists_isMoscoSetConvergent_Icc_and_lp_separation`.

**Literature-linked results**

- *theorem, exact match* — Proves maximal monotonicity of hemicontinuous monotone operators, unique solvability of strongly monotone pseudomonotone elliptic variational inequalities, and Mosco convergence witnesses. (4 declarations; Zeidler 1989; Showalter 2013; Barbu 2009)

**Sources**: [Zeidler 1989](https://openalex.org/W2582171088), *Nonlinear Functional Analysis and Its Applications, II/A: Linear Monotone Operators*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*


### Pseudomonotone and $(S_+)$ Dual Operators and Brézis–Carl–Le–Motreanu Surjectivity

`PaperLib.Optimization.MonotoneOperator.PseudomonotoneExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/PseudomonotoneExt.lean) · 41 public theorems · 9 definitions · 1,472 lines

Theory of bounded, coercive, pseudomonotone, $(S_+)$, monotone, and hemicontinuous dual operators $A : X \to X^*$ on real seminormed and Banach spaces:

1. **Core predicates (`IsBoundedDualOp`, `IsCoerciveDualOp`, `IsPseudomonotone`, `IsConditionSPlus`, `IsDualMonotoneOp`, `IsHemicontinuousDualOp`)**: definitions, unfolding characterizations, closed-ball boundedness, coercivity radius bounds, and invariance under additive dual shifts $A - f$.
2. **Structural criteria and demicontinuity**: Minty's trick showing that bounded monotone hemicontinuous operators are pseudomonotone, pseudomonotonicity of norm-continuous $(S_+)$ operators, stability of condition $(S_+)$ under weak-to-norm continuous perturbations and compact operator compositions $x \mapsto L(x) - I^*(N_0(I(x)))$, and sequential norm-to-weak-star demicontinuity of bounded pseudomonotone operators.
3. **Brézis–Carl–Le–Motreanu surjectivity theorem**: every bounded, pseudomonotone, coercive operator $A : X \to X^*$ on a reflexive real Banach space is surjective (`A u = 0` and `A u = f`), proved via Galerkin reduction with Temam's acute-angle zero theorem on finite-dimensional subspaces, weak compactness of closed balls, and Eberlein–Šmulian separable extraction.
4. **Infinite-dimensional non-vacuity and sharpness witnesses**: concrete nonlinear $(S_+)$ existence witness with nonzero solution on $\ell^2(\mathbb{N})$ together with sharpness counterexamples dropping coercivity or pseudomonotonicity/continuity.

**Main declarations**

- **Core predicates & API**: `MonotoneOperator.IsBoundedDualOp` (`_def`, `_iff`, `image_closedBall`), `MonotoneOperator.IsCoerciveDualOp` (`_def`, `_iff`, `exists_pos_forall_le`), `MonotoneOperator.IsPseudomonotone` (`_def`, `_iff`, `isPseudomonotone_iff_of_isBoundedDualOp`), `MonotoneOperator.IsConditionSPlus` (`_def`, `_iff`, `isConditionSPlus_iff_of_isBoundedDualOp`), `MonotoneOperator.IsDualMonotoneOp` (`_def`, `_iff`), `MonotoneOperator.IsHemicontinuousDualOp` (`_def`, `_iff`, `of_continuous`).
- **Structural & surjectivity theorems**: `MonotoneOperator.IsDualMonotoneOp.isPseudomonotone_of_hemicontinuous`, `MonotoneOperator.IsPseudomonotone.of_continuous_of_isConditionSPlus`, `MonotoneOperator.IsConditionSPlus.sub_of_tendsto_norm`, `MonotoneOperator.IsConditionSPlus.sub_of_comp_isCompactOperator`, `MonotoneOperator.IsConditionSPlus.isPseudomonotone_sub_of_comp_isCompactOperator`, `MonotoneOperator.IsPseudomonotone.tendsto_weakDual_of_tendsto`, `MonotoneOperator.exists_zero_of_isBoundedDualOp_isPseudomonotone_isCoercive`, `MonotoneOperator.exists_eq_of_isBoundedDualOp_isPseudomonotone_isCoercive`.
- **Witnesses**: `MonotoneOperator.exists_lpTwo_isConditionSPlus_nonlinear_nonzero_zero`, `MonotoneOperator.exists_lpTwo_pseudomonotone_not_coercive_no_zero`, `MonotoneOperator.exists_lpTwo_continuous_coercive_not_pseudomonotone_no_zero`, `MonotoneOperator.exists_lpTwo_coercive_not_continuous_no_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves Brézis's surjectivity theorem for bounded, coercive, pseudomonotone operators on reflexive Banach spaces, condition-(S₊) implications, and ℓ² sharpness counterexamples. (4 declarations; Zeidler 1989; Showalter 2013; Barbu 2009)

**Sources**: [Zeidler 1989](https://openalex.org/W2582171088), *Nonlinear Functional Analysis and Its Applications, II/A: Linear Monotone Operators*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*


### Quasi-Nonexpansive Operators, Strongly Quasi-Nonexpansive Iterations, and Causal Systems

`PaperLib.Optimization.MonotoneOperator.QuasiNonexpansive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/QuasiNonexpansive.lean) · 64 public theorems · 6 definitions · 964 lines

Flags: 1 formalization caveat

This module extends the firmly nonexpansive, averaged, and Fejér-monotone framework of `PaperLib.Analysis.FormalizedPaper.FirmlyNonexpansive` and `PaperLib.Analysis.FormalizedPaper.FejerMonotone` with three reusable building blocks for monotone-operator splitting methods:

1. **Quasi-nonexpansive, $\alpha$-strongly quasi-nonexpansive, and weakly demiclosed operators**: `MonotoneOperator.IsQuasiNonexpansive`, `MonotoneOperator.IsStronglyQuasiNonexpansive`, and `MonotoneOperator.IsWeaklyDemiclosedAtZero`, together with implication bridges from $1$-Lipschitz, firmly nonexpansive, and $\alpha$-averaged operators as well as Browder's demiclosedness principle.
2. **Krasnosel'skii–Mann iteration for strongly quasi-nonexpansive operators**: the one-step squared-norm descent inequality with relaxation range $[0, 1 + \alpha]$, Fejér monotonicity toward $\mathrm{Fix}(T)$, summability and quantitative `tsum` upper bounds for weighted squared residuals, asymptotic regularity ($z_k - T(z_k) \to 0$ and $z_{k+1} - z_k \to 0$) and ergodic $O(1 / \sqrt{k})$ residual convergence rate under uniform, closed-subinterval, or positive-`liminf` relaxation bounds, and weak convergence to a unique fixed point via Opial's principle.
3. **Causal (strictly lower-triangular) systems and recursive evaluation**: `MonotoneOperator.IsStrictlyLowerTriangular`, well-founded strong recursion `MonotoneOperator.causalEval`, and coordinatewise fixed-point evaluation `MonotoneOperator.causalFixedPt` for implicit lower-triangular resolvent sweeps.

**Main declarations**

- Unless prefixed by a root namespace, declarations live in namespace `MonotoneOperator`:
- `IsQuasiNonexpansive`, `isQuasiNonexpansive_def`, `isQuasiNonexpansive_iff`, `IsQuasiNonexpansive.dist_le`, `isQuasiNonexpansive_id`, `LipschitzWith.isQuasiNonexpansive`, `IsFirmlyNonexpansive.isQuasiNonexpansive`
- `IsStronglyQuasiNonexpansive`, `isStronglyQuasiNonexpansive_def`, `isStronglyQuasiNonexpansive_iff`, `isStronglyQuasiNonexpansive_zero_iff`, `IsStronglyQuasiNonexpansive.mono`, `IsStronglyQuasiNonexpansive.isQuasiNonexpansive`, `IsFirmlyNonexpansive.isStronglyQuasiNonexpansive_one`, `IsAveraged.isStronglyQuasiNonexpansive`
- `IsWeaklyDemiclosedAtZero`, `isWeaklyDemiclosedAtZero_def`, `isWeaklyDemiclosedAtZero_iff`, `LipschitzWith.isWeaklyDemiclosedAtZero`, `isWeaklyDemiclosedAtZero_id`, `IsFirmlyNonexpansive.isWeaklyDemiclosedAtZero`, `IsAveraged.isWeaklyDemiclosedAtZero`
- `norm_krasnoselskiiMann_succ_sub_sq_le_of_isStronglyQuasiNonexpansive`, `isFejerMonotone_krasnoselskiiMann_of_isStronglyQuasiNonexpansive`, `summable_mul_norm_sub_krasnoselskiiMann_sq_of_isStronglyQuasiNonexpansive`, `tsum_mul_norm_sub_krasnoselskiiMann_sq_le_of_isStronglyQuasiNonexpansive`, `summable_norm_sub_krasnoselskiiMann_sq_of_isStronglyQuasiNonexpansive`, `tendsto_sub_krasnoselskiiMann_zero_of_eventually_le`, `tendsto_sub_krasnoselskiiMann_zero_of_isStronglyQuasiNonexpansive`, `tendsto_sub_krasnoselskiiMann_zero_of_mem_Icc`, `tendsto_sub_krasnoselskiiMann_zero_of_pos_of_le_one`, `tendsto_sub_krasnoselskiiMann_zero_of_liminf_pos`, `tendsto_succ_sub_krasnoselskiiMann_zero_of_isStronglyQuasiNonexpansive`, `isBigO_ergodic_sub_krasnoselskiiMann_of_eventually_le`, `isBigO_ergodic_sub_krasnoselskiiMann_of_isStronglyQuasiNonexpansive`, `isBigO_ergodic_sub_krasnoselskiiMann_of_liminf_pos`, `existsUnique_tendsto_toWeakSpace_krasnoselskiiMann_of_eventually_le`, `existsUnique_tendsto_toWeakSpace_krasnoselskiiMann_of_isStronglyQuasiNonexpansive`, `existsUnique_tendsto_toWeakSpace_krasnoselskiiMann_of_liminf_pos`
- `IsStrictlyLowerTriangular`, `isStrictlyLowerTriangular_def`, `isStrictlyLowerTriangular_iff`, `isStrictlyLowerTriangular_zero`, `IsStrictlyLowerTriangular.apply_of_le`, `IsStrictlyLowerTriangular.diag_eq_zero`, `IsStrictlyLowerTriangular.sum_eq_sum_lt`, `IsStrictlyLowerTriangular.sum_congr_lt`
- `causalEval`, `causalEval_def`, `causalEval_eq`, `causalEval_unique`, `eq_causalEval_iff`, `causalFixedPt`, `causalFixedPt_def`, `causalFixedPt_eq`, `causalFixedPt_unique`, `eq_causalFixedPt_iff`, `existsUnique_causalFixedPt`
- Non-vacuity and sharpness witnesses: `isStronglyQuasiNonexpansive_half_smul_id`, `isQuasiNonexpansive_neg_id`, `not_isQuasiNonexpansive_two_smul_id`, `not_isStronglyQuasiNonexpansive_neg_id`, `isWeaklyDemiclosedAtZero_half_smul_id`, `not_isWeaklyDemiclosedAtZero_of_eq_id_ne_zero`, `isStrictlyLowerTriangular_strictUnit_fin2`, `not_isStrictlyLowerTriangular_one_fin2`, `exists_isQuasiNonexpansive_and_not_isQuasiNonexpansive`, `exists_isQuasiNonexpansive_and_not_isStronglyQuasiNonexpansive`, `exists_isWeaklyDemiclosedAtZero_and_not_isWeaklyDemiclosedAtZero`, `exists_isStrictlyLowerTriangular_and_not_isStrictlyLowerTriangular`

**Literature-linked results**

- *theorem, exact match* — Proves asymptotic regularity, weak convergence under weak demiclosedness, and O(1/√n) ergodic residual rates for Krasnosel'skii–Mann iterations of strongly quasi-nonexpansive maps. (3 declarations; Cegielski 2012; Bauschke & Combettes 2017; Opial 1967)

**Sources**: [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Opial 1967](https://doi.org/10.1090/s0002-9904-1967-11761-0), *Weak convergence of the sequence of successive approximations for nonexpansive mappings*


### One-Call Reflection Splittings: Forward-Reflected-Backward and Reflected-Forward-Backward

`PaperLib.Optimization.MonotoneOperator.ReflectedSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/ReflectedSplitting.lean) · 44 public theorems · 5 definitions · 907 lines

Single-evaluation reflection splitting schemes for structured monotone inclusions $0 \in A(x) + B(x)$ in real vector, inner product, and Hilbert spaces, where $A : H \to \mathcal{P}(H)$ is maximally monotone and $B : H \to H$ is single-valued, monotone, and Lipschitz without cocoercivity:

1. **FRB and RFB state-space operators, iterate sequences, and stationarity**: lifted one-step state maps `frbStateStep` (Malitsky–Tam forward-reflected-backward) and `rfbStateStep` (Cevher–Vũ reflected-forward-backward) on $H \times H$, primal iterate sequences `frbIter` and `rfbIter`, two-step recursion formulas, characterization of diagonal fixed points, and stationarity at zeros $x_\star \in \mathrm{zer}(A + B)$.
2. **Exact coincidence for reflection-preserving, affine, and linear operators**: exact identity `rfbStateStep A B lam = frbStateStep A B lam` and `rfbIter A B lam x₀ xPrev k = frbIter A B lam x₀ xPrev k` whenever $B(2u - v) = 2 B(u) - B(v)$, specialized to real affine maps (`H →ᵃ[ℝ] H`), linear maps (`H →ₗ[ℝ] H`), and continuous linear maps (`H →L[ℝ] H`).
3. **Malitsky–Tam Lyapunov descent and unconditional weak convergence**: state-space Lyapunov functional `frbLyapunov`, coercivity lower bound `frbLyapunov_lower_bound`, one-step descent `IsMaximalMonotone.frbLyapunov_step_add_le`, square-summable step differences, asymptotic regularity, boundedness, anchor squared-norm limits, strongly vanishing $(A + B)$ inclusion residuals, unconditional weak convergence on any real Hilbert space for $\lambda \in (0, \frac{1}{2L})$, and strong convergence in finite dimensions.
4. **Non-vacuity and sharpness witnesses**: nontrivial Hilbert-space weak convergence witness, nonlinear monotone operator $B(x) = x^3$ on $\mathbb{R}$ separating RFB and FRB at step $k = 1$, and step-size divergence witness at $\lambda = 1 > \frac{1}{2L}$ on $\mathbb{R}$.

**Main declarations**

- FRB & RFB operators and stationarity: `frbStateStep`, `frbStateStep_def`, `frbStateStep_apply`, `frbIter`, `frbIter_def`, `frbIter_zero`, `frbIter_one`, `frbStateStep_iterate_succ`, `frbIter_add_two`, `rfbStateStep`, `rfbStateStep_def`, `rfbStateStep_apply`, `rfbIter`, `rfbIter_def`, `rfbIter_zero`, `rfbIter_one`, `rfbStateStep_iterate_succ`, `rfbIter_add_two`, `mem_zeroSet_opAdd_ofFun_iff`, `IsMaximalMonotone.resolvent_sub_smul_eq_self_iff`, `IsMaximalMonotone.frbStateStep_eq_self_iff`, `IsMaximalMonotone.rfbStateStep_eq_self_iff`, `IsMaximalMonotone.frbIter_eq_of_mem_zeroSet`, `IsMaximalMonotone.rfbIter_eq_of_mem_zeroSet`.
- Affine & linear coincidence: `rfbStateStep_eq_frbStateStep_of_map_two_smul_sub`, `rfbIter_eq_frbIter_of_map_two_smul_sub`, `rfbStateStep_eq_frbStateStep_affineMap`, `rfbIter_eq_frbIter_affineMap`, `rfbStateStep_eq_frbStateStep_linearMap`, `rfbIter_eq_frbIter_linearMap`, `rfbStateStep_eq_frbStateStep_continuousLinearMap`, `rfbIter_eq_frbIter_continuousLinearMap`.
- Lyapunov analysis & convergence: `frbLyapunov`, `frbLyapunov_def`, `frbLyapunov_lower_bound`, `IsMaximalMonotone.frbLyapunov_step_add_le`, `IsMaximalMonotone.summable_norm_frbIter_succ_sub_sq`, `IsMaximalMonotone.tendsto_frbIter_succ_sub_zero`, `IsMaximalMonotone.isBounded_range_frbIter`, `IsMaximalMonotone.exists_tendsto_norm_frbIter_sub_sq`, `IsMaximalMonotone.frbIter_residual_mem_opAdd`, `IsMaximalMonotone.tendsto_frbIter_residual_zero`, `IsMaximalMonotone.existsUnique_mem_zeroSet_and_tendsto_toWeakSpace_frbIter_of_mul_lt_one`, `IsMaximalMonotone.existsUnique_mem_zeroSet_and_tendsto_toWeakSpace_frbIter`, `IsMaximalMonotone.existsUnique_mem_zeroSet_and_tendsto_frbIter_of_mul_lt_one`, `IsMaximalMonotone.existsUnique_mem_zeroSet_and_tendsto_frbIter`.
- Witnesses: `exists_nontrivial_frbIter_weak_convergence_witness`, `rfbIter_ne_frbIter_cubic_witness`, `frbIter_not_tendsto_zero_stepsize_one_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves affine equivalence of FRB and RFB, weak convergence of Malitsky–Tam FRB under τ L &lt; 1/2 in Hilbert spaces, linear convergence under strong monotonicity, and nonlinear separation. (4 declarations; Malitsky & Tam 2020; Cevher & Vũ 2020)

**Sources**: [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Malitsky & Tam 2020](https://doi.org/10.1137/18m1207260), *A Forward-Backward Splitting Method for Monotone Inclusions Without Cocoercivity*; [Cevher & Vũ 2020](https://doi.org/10.1007/s11228-020-00542-4), *A Reflected Forward-Backward Splitting Method for Monotone Inclusions Involving Lipschitzian Operators*


### Douglas–Rachford Splitting, Attouch–Théra Duality, Fixed-Point Relocators, and Contractions

`PaperLib.Optimization.MonotoneOperator.RelocatedSplitting.DouglasRachford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/RelocatedSplitting/DouglasRachford.lean) · 43 public theorems · 5 definitions · 949 lines

Flags: 1 formalization caveat

Reusable infrastructure for the Attouch–Théra primal–dual problem, the Douglas–Rachford operator, its Atenas–Bauschke–Dao–Tam fixed-point relocator, joint continuity, and uniform Moursi–Vandenberghe contraction bounds:

1. **Attouch–Théra duality and rescaling**: `PaperLib.MonotoneOperator.attouchTheraDualOp`, `mem_zeroSet_attouchTheraDualOp_iff`, `zeroSet_opAdd_opSmul`, `zeroSet_attouchTheraDualOp_opSmul`, `nonempty_zeroSet_attouchTheraDualOp_iff`, and paramonotone closedness and convexity of both zero sets.
2. **Douglas–Rachford operator, fixed points, and relocator**: `PaperLib.MonotoneOperator.douglasRachfordForwardOp`, `PaperLib.MonotoneOperator.douglasRachfordRelocator`, `PaperLib.MonotoneOperator.douglasRachfordLip`, firm nonexpansiveness, `(1 / 2)`-averagedness, joint continuity on `Set.univ ×ˢ Set.Ioi 0`, primal/dual shadow extraction, paramonotone decomposition `Fix (T_γ) = P + (γ • ·) '' D`, general fixed-point nonemptiness, resolvent invariance, cocycle composition, self-relocation, Lipschitz bounds, and `IsFixedPointRelocator` certification on arbitrary `Γ ⊆ Set.Ioi 0`.
3. **Uniform contraction bounds**: `PaperLib.MonotoneOperator.douglasRachfordContractionRate < 1` and `PaperLib.MonotoneOperator.contractingWith_douglasRachfordOp_of_mem_Icc` on `Set.Icc γ_low γ_high`.
4. **Nontrivial witnesses (`[Nontrivial H]`)**: positive contraction witness on `(ofFun id, id)`, moving-fixed-point witness on `(· + v, · - v)` (`v ≠ 0`), and `μ = 0` non-contraction witness.

**Main definitions**

- Declarations live in namespace `PaperLib.MonotoneOperator`:
- `PaperLib.MonotoneOperator.attouchTheraDualOp`
- `PaperLib.MonotoneOperator.douglasRachfordForwardOp`
- `PaperLib.MonotoneOperator.douglasRachfordRelocator`
- `PaperLib.MonotoneOperator.douglasRachfordLip`
- `PaperLib.MonotoneOperator.douglasRachfordContractionRate`

**Main results**

- `PaperLib.MonotoneOperator.mem_zeroSet_attouchTheraDualOp_iff`, `PaperLib.MonotoneOperator.zeroSet_opAdd_opSmul`, `PaperLib.MonotoneOperator.zeroSet_attouchTheraDualOp_opSmul`, `PaperLib.MonotoneOperator.nonempty_zeroSet_attouchTheraDualOp_iff`, `PaperLib.MonotoneOperator.mem_of_mem_zeroSet_opAdd_of_mem_zeroSet_attouchTheraDualOp`
- `PaperLib.MonotoneOperator.IsMaximalMonotone.isClosed_zeroSet_opAdd`, `PaperLib.MonotoneOperator.IsMaximalMonotone.convex_zeroSet_opAdd`, `PaperLib.MonotoneOperator.IsMaximalMonotone.isClosed_zeroSet_attouchTheraDualOp`, `PaperLib.MonotoneOperator.IsMaximalMonotone.convex_zeroSet_attouchTheraDualOp`
- `PaperLib.MonotoneOperator.IsMaximalMonotone.isFirmlyNonexpansive_douglasRachfordOp`, `PaperLib.MonotoneOperator.IsMaximalMonotone.isAveraged_douglasRachfordOp`, `PaperLib.MonotoneOperator.IsMaximalMonotone.continuous_douglasRachfordOp`, `PaperLib.MonotoneOperator.IsMaximalMonotone.continuousOn_douglasRachfordOp_prod`
- `PaperLib.MonotoneOperator.IsMaximalMonotone.resolvent_mem_zeroSet_of_mem_fixedPoints`, `PaperLib.MonotoneOperator.IsMaximalMonotone.fixedPoints_douglasRachfordOp_eq_add_smul`, `PaperLib.MonotoneOperator.IsMaximalMonotone.mem_fixedPoints_douglasRachfordOp_iff`, `PaperLib.MonotoneOperator.IsMaximalMonotone.nonempty_fixedPoints_douglasRachfordOp_iff`
- `PaperLib.MonotoneOperator.IsMaximalMonotone.resolvent_douglasRachfordRelocator_eq`, `PaperLib.MonotoneOperator.IsMaximalMonotone.douglasRachfordRelocator_comp_eq`, `PaperLib.MonotoneOperator.douglasRachfordRelocator_self_eq`, `PaperLib.MonotoneOperator.IsMaximalMonotone.douglasRachfordRelocator_inv_eq`, `PaperLib.MonotoneOperator.IsMaximalMonotone.lipschitzWith_douglasRachfordRelocator`, `PaperLib.MonotoneOperator.IsMaximalMonotone.norm_douglasRachfordRelocator_sub_le`, `PaperLib.MonotoneOperator.IsMaximalMonotone.isFixedPointRelocator_douglasRachford`
- `PaperLib.MonotoneOperator.douglasRachfordContractionRate_nonneg`, `PaperLib.MonotoneOperator.douglasRachfordContractionRate_lt_one`, `PaperLib.MonotoneOperator.contractingWith_douglasRachfordOp_of_mem_Icc`, `PaperLib.MonotoneOperator.contractingWith_douglasRachfordOp`
- `PaperLib.MonotoneOperator.douglasRachfordOp_ofFun_id_id`, `PaperLib.MonotoneOperator.exists_nontrivial_douglasRachfordOp_ofFun_id_contraction`, `PaperLib.MonotoneOperator.exists_nontrivial_douglasRachfordOp_movingFixedPoints`, `PaperLib.MonotoneOperator.douglasRachfordOp_ofFun_zero`, `PaperLib.MonotoneOperator.exists_nontrivial_not_contractingWith_douglasRachfordOp`

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Eckstein & Bertsekas 1992](https://doi.org/10.1007/bf01581204), *On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators*; [Moursi & Vandenberghe 2019](https://doi.org/10.1007/s10957-019-01517-8), *Douglas-Rachford Splitting for the Sum of a Lipschitz Continuous and a Strongly Monotone Operator*; [Attouch & Théra 1996](https://doi.org/10.68381/jca03001), *A General Duality Principle for the Sum of Two Operators*; [He & Yuan 2014](https://doi.org/10.1007/s00211-014-0673-6), *On non-ergodic convergence rate of Douglas–Rachford alternating direction method of multipliers*


### Relocated Malitsky–Tam Resolvent Splitting

`PaperLib.Optimization.MonotoneOperator.RelocatedSplitting.MalitskyTam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/RelocatedSplitting/MalitskyTam.lean) · 36 public theorems · 6 definitions · 1,490 lines

Flags: 1 formalization caveat

Reusable Hilbert-space infrastructure for the Malitsky–Tam resolvent splitting algorithm on `PiLp 2 (fun _ : Fin (N - 1) ↦ H)` (`N ≥ 2`), its variable-stepsize fixed-point relocator, cyclic quadratic dissipation identity, averagedness, and uniform contraction theorems.

**Main definitions**

- `PaperLib.MonotoneOperator.malitskyTamZ`, `PaperLib.MonotoneOperator.malitskyTamResInput`, `PaperLib.MonotoneOperator.malitskyTamOp`, `PaperLib.MonotoneOperator.malitskyTamRelocator`, `PaperLib.MonotoneOperator.malitskyTamLipTight`, `PaperLib.MonotoneOperator.malitskyTamLip`.

**Main results**

- `PaperLib.MonotoneOperator.IsMaximalMonotone.continuousOn_malitskyTamZ_prod`, `PaperLib.MonotoneOperator.IsMaximalMonotone.continuousOn_malitskyTamOp_prod`, `PaperLib.MonotoneOperator.IsMaximalMonotone.mem_fixedPoints_malitskyTamOp_iff`, `PaperLib.MonotoneOperator.IsMaximalMonotone.nonempty_fixedPoints_malitskyTamOp_iff`.
- `PaperLib.MonotoneOperator.norm_malitskyTamRelocator_sub_le_tight`, `PaperLib.MonotoneOperator.norm_malitskyTamRelocator_sub_le`, `PaperLib.MonotoneOperator.IsMaximalMonotone.malitskyTamRelocator_comp_eq`, `PaperLib.MonotoneOperator.IsMaximalMonotone.isFixedPointRelocator_malitskyTam`.
- `PaperLib.MonotoneOperator.norm_malitskyTamOp_sub_sq`, `PaperLib.MonotoneOperator.isAveraged_malitskyTamOp`, `PaperLib.MonotoneOperator.contractingWith_malitskyTamOp_of_last_stronglyMonotone`, `PaperLib.MonotoneOperator.contractingWith_malitskyTamOp_of_init_stronglyMonotone`.

**Sources**: [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Malitsky & Tam 2023](https://doi.org/10.1007/s10107-022-01906-4), *Resolvent splitting for sums of monotone operators with minimal lifting*


### Fixed-Point Relocators and Convergence of Relocated Fixed-Point Iterations

`PaperLib.Optimization.MonotoneOperator.RelocatedSplitting.RelocatedConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/RelocatedSplitting/RelocatedConvergence.lean) · 26 public theorems · 2 definitions · 1,148 lines

When a family of algorithmic operators $(T_\gamma)_{\gamma \in \Gamma}$ depends on a varying stepsize or regularization parameter $\gamma \in \Gamma$, the fixed-point sets $\mathrm{Fix}(T_\gamma)$ generally vary with $\gamma$ and can even be pairwise disjoint, preventing direct application of standard common-fixed-point or Fejér-monotone convergence analyses. Following Atenas–Bauschke–Dao–Tam (2025), a *fixed-point relocator* $(Q_{\delta \leftarrow \gamma})_{\delta,\gamma \in \Gamma}$ coherently transports fixed points between parameter levels so that relocated iterations $x_{n+1} = Q_{\gamma_{n+1} \leftarrow \gamma_n}(T_{\gamma_n}(x_n))$ remain amenable to quasi-Fejér and Opial-type convergence arguments.

**Main definitions**

- Declarations live in namespace `PaperLib.MonotoneOperator`:
- `PaperLib.MonotoneOperator.IsFixedPointRelocator`: fixed-point relocator axioms for a parameterized family of operators.
- `PaperLib.MonotoneOperator.relocatedIter`: recursively defined relocated fixed-point iteration along a parameter schedule.

**Main results**

- `PaperLib.MonotoneOperator.IsFixedPointRelocator.apply_self_eq`, `PaperLib.MonotoneOperator.IsFixedPointRelocator.apply_symm_apply`, `PaperLib.MonotoneOperator.IsFixedPointRelocator.tendsto_apply`, `PaperLib.MonotoneOperator.relocatedIter_eq_of_mem_fixedPoints`
- `PaperLib.MonotoneOperator.isFixedPt_of_tendsto_toWeakSpace_of_varying`
- `PaperLib.MonotoneOperator.summable_norm_sub_relocatedIter_sq`, `PaperLib.MonotoneOperator.tendsto_relocatedIter_sub_zero`
- `PaperLib.MonotoneOperator.exists_tendsto_norm_sub_relocatedIter`, `PaperLib.MonotoneOperator.isBounded_range_relocatedIter`
- `PaperLib.MonotoneOperator.existsUnique_tendsto_toWeakSpace_relocatedIter`, `PaperLib.MonotoneOperator.existsUnique_tendsto_relocatedIter_of_finiteDimensional`
- `PaperLib.MonotoneOperator.relocatedIter_sharpness_not_summable`, `PaperLib.MonotoneOperator.relocatedIter_sharpness_not_tendsto_gamma`, `PaperLib.MonotoneOperator.relocatedIter_sharpness_not_averaged`

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Malitsky & Tam 2023](https://doi.org/10.1007/s10107-022-01906-4), *Resolvent splitting for sums of monotone operators with minimal lifting*; [Eckstein & Bertsekas 1992](https://doi.org/10.1007/bf01581204), *On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators*; [Combettes & Pesquet 2015](https://doi.org/10.1137/140971233), *Stochastic Quasi-Fejér Block-Coordinate Fixed Point Iterations with Random Sweeping*


### Joint Resolvent Regularity, Projection Scaling, and Averaged Contractions

`PaperLib.Optimization.MonotoneOperator.RelocatedSplitting.ResolventRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/RelocatedSplitting/ResolventRegularity.lean) · 19 public theorems · 0 definitions · 626 lines

Reusable Hilbert-space and inner-product-space regularity infrastructure for relocated splitting algorithms:

1. **Hilbert-space projection scaling** (`namespace PaperLib.Metric`): the positive-scaling commutation identity `nearestPointProj ((γ • ·) '' Y) y = γ • nearestPointProj Y (γ⁻¹ • y)` for `0 < γ`, plus a two-point non-convexity sharpness witness.
2. **Averagedness of Banach contractions** (`namespace PaperLib`): every `K`-contraction on a real inner product space (`ContractingWith K T`) is `((K + 1) / 2)`-averaged.
3. **Joint resolvent relocation, Lipschitz bounds, and continuity** (`namespace PaperLib.MonotoneOperator`): the resolvent relocation identity `resolvent A γ x = resolvent A δ ((δ / γ) • x + (1 - δ / γ) • resolvent A γ x)`, joint perturbation and graph-anchor bounds, local Lipschitz continuity on bounded sets with step sizes bounded away from zero and on compact subsets of `H × (0, ∞)`, joint continuity on `H × (0, ∞)`, and continuity of `resolvent A γ` for fixed `γ > 0`.
4. **Nontrivial positive and sharpness witnesses** (`[Nontrivial H]`): joint continuity on `H × [0, ∞)` and `(1 / 2)`-averagedness on `ofFun id`; non-convex failure of firm nonexpansiveness for `nearestPointProj` on a two-point set; and boundary non-extendability to the identity at `γ = 0` for `resolvent` of a normal cone.

**Main results**

- `PaperLib.Metric.nearestPointProj_image_smul`, `PaperLib.Metric.not_isFirmlyNonexpansive_nearestPointProj_neg_pair`, `PaperLib.Metric.not_isFirmlyNonexpansive_nearestPointProj_pair`
- `PaperLib.IsAveraged.of_contractingWith`
- `PaperLib.MonotoneOperator.IsMaximalMonotone.resolvent_relocate_eq`, `PaperLib.MonotoneOperator.IsMaximalMonotone.norm_resolvent_sub_resolvent_joint_le`, `PaperLib.MonotoneOperator.IsMaximalMonotone.norm_sub_resolvent_le_of_mem_graph`, `PaperLib.MonotoneOperator.IsMaximalMonotone.lipschitzOnWith_resolvent_prod_of_mem_graph`, `PaperLib.MonotoneOperator.IsMaximalMonotone.lipschitzOn_resolvent_prod_of_bounds`, `PaperLib.MonotoneOperator.IsMaximalMonotone.lipschitzOn_resolvent_prod_of_isCompact`, `PaperLib.MonotoneOperator.IsMaximalMonotone.continuousOn_resolvent_prod`, `PaperLib.MonotoneOperator.IsMaximalMonotone.continuous_resolvent`
- `PaperLib.MonotoneOperator.continuousOn_resolvent_ofFun_id`, `PaperLib.MonotoneOperator.isAveraged_resolvent_ofFun_id_one`, `PaperLib.MonotoneOperator.exists_nontrivial_isAveraged_resolvent_ofFun_id`, `PaperLib.MonotoneOperator.resolvent_convexNormalCone_singleton`, `PaperLib.MonotoneOperator.tendsto_resolvent_convexNormalCone_singleton_nhdsWithin_zero`, `PaperLib.MonotoneOperator.resolvent_convexNormalCone_singleton_boundary`, `PaperLib.MonotoneOperator.exists_nontrivial_isMaximalMonotone_not_tendsto_resolvent_id`

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Minty 1962](https://doi.org/10.1215/s0012-7094-62-02933-2), *Monotone (nonlinear) operators in Hilbert space*; [Eckstein & Bertsekas 1992](https://doi.org/10.1007/bf01581204), *On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators*


### Set-Valued Resolvent Calculus and Operator-Property Characterizations

`PaperLib.Optimization.MonotoneOperator.ResolventCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/ResolventCalculus.lean) · 140 public theorems · 13 definitions · 1,363 lines

Reusable resolvent calculus and operator-property characterizations for set-valued operators `A : α → Set β` and `A : H → Set H` on real vector, inner product, and Hilbert spaces, extending `PaperLib.Optimization.MonotoneOperator.MaximalMonotone` and `Yosida`.

**Main declarations**

- Domain, range & combinators: `effectiveDomain`, `operatorRange`, `shiftValOp`, `shiftArgOp`, `compSmulOp`, `weightedSumOp`, `opAdd_ofFun_cancel_right`, `IsMaximalMonotone.shiftValOp`, `IsMaximalMonotone.shiftArgOp`, `IsMaximalMonotone.eq_ofFun_id_of_opInv_eq`.
- Set-valued & single-valued resolvent calculus: `setResolvent`, `setResolvent_opSmul`, `setResolvent_shiftValOp`, `setResolvent_shiftArgOp`, `eq_of_setResolvent_eq`, `setResolvent_one_eq_id_sub_opInv`, `setResolvent_opInv_eq_id_sub`, `setResolvent_eq_id_sub_opInv`, `opInv_opAdd_inv_smul_id_eq`, `opInv_opAdd_inv_smul_id_eq_smul_sub`, `eq_opInv_of_opInv_opAdd_eq`, `IsMaximalMonotone.setResolvent_eq_singleton_resolvent`, `IsMaximalMonotone.eq_of_resolvent_eq`, `IsMaximalMonotone.resolvent_opSmul`, `IsMaximalMonotone.resolvent_shiftValOp`, `IsMaximalMonotone.resolvent_shiftArgOp`, `IsMaximalMonotone.graph_eq_range_resolvent`.
- Firmly nonexpansive operators as resolvents: `isMaximalMonotone_opInv_ofFun_sub_id`, `resolvent_opInv_ofFun_sub_id_one`, `resolvent_opSmul_inv_opInv_ofFun_sub_id`, `IsMaximalMonotone.eq_opInv_resolvent_sub_id`, `isFirmlyNonexpansive_iff_exists_isMaximalMonotone_resolvent`.
- Affine identities & convex combinations: `inner_sum_smul_add_half_sum_eq`, `norm_sum_smul_sq_eq`, `lipschitzWith_one_sum_smul`, `isFirmlyNonexpansive_sum_smul`, `sub_eq_sum_smul_sub_of_norm_sq_eq_inner`, `injective_sum_smul_of_isFirmlyNonexpansive`, `sub_eq_sum_smul_sub_of_norm_eq`, `fixedPoints_sum_smul_eq_biInter_of_lipschitzWith_one`, `isWeakSeqContinuous_sum_smul`.
- Operator predicates & characterizations: `IsAtMostSingleValued`, `IsDisjointlyInjective`, `IsStrictlyNonexpansive`, `IsStrictlyFirmlyNonexpansive`, `IsSetStrictlyMonotone`, `HasWeaklySeqClosedGraph`, and their resolvent equivalences on Hilbert spaces.
- Subdifferential bridge: `isMaximalMonotone_subdifferential`, `resolvent_subdifferential_eq_proximalOp`, `setResolvent_subdifferential_eq_singleton_proximalOp`.

**Literature-linked results**

- *theorem, exact match* — Proves Moreau inverse-resolvent identities, maximal monotonicity of (Id - T)⁻¹ - Id for firmly nonexpansive T, and resolvent characterizations of strict monotonicity and single-valuedness. (4 declarations; Bauschke & Combettes 2017; Rockafellar 1976; Brézis 1973)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Brézis 1973](https://doi.org/10.1016/s0304-0208(08)x7125-7), *Opérateurs maximaux monotones et semi-groupes de contractions dans les espaces de Hilbert*; [Rockafellar 1976](https://doi.org/10.1137/0314056), *Monotone Operators and the Proximal Point Algorithm*


### Saddle-Point Subdifferentials and Constrained Cocoercive Monotone Sums

`PaperLib.Optimization.MonotoneOperator.SaddleSubdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SaddleSubdifferential.lean) · 22 public theorems · 9 definitions · 1,263 lines

This module develops two Hilbert-space maximal monotonicity pillars extending `PaperLib.Optimization.MonotoneOperator.MaximalMonotone`, `ResolventCalculus`, and `SmoothMonotone`:

1. **Constrained cocoercive + normal cone sums**: for a nonempty closed convex subset $C \subseteq H$ of a real Hilbert space and an operator $F : H \to H$ that is $\alpha$-cocoercive on $C$ with $\alpha > 0$, the set-valued sum $S_F := F + N_C$ (`opAdd (ofFun F) (VariationalAnalysis.convexNormalCone C)`) is maximally monotone on $H$, proved directly via Banach contraction on $C$ without requiring global cocoercivity or continuity of $F$ off $C$.
2. **Rockafellar's (1970) saddle-subdifferential maximal monotonicity theorem**: for any extended-real bifunction $L : \mathcal{X} \to \mathcal{Y} \to \overline{\mathbb{R}}$ on real Hilbert spaces, the saddle subdifferential operator $T_L(x, y) := \partial_1 L(x, y) \times \partial_2(-L)(x, y)$ on `WithLp 2 (𝒳 × 𝒴)` is monotone, its zero set coincides with the saddle points of $L$ (under properness or finite value), and whenever $L$ is closed and proper (including all convex-concave continuous or separately semicontinuous real saddle functions), $T_L$ is maximally monotone via Rockafellar's parent convex conjugate $F(x, w) = \sup_y (\langle y, w \rangle + \mathrm{cl}_1 L(x, y))$.
3. **Non-vacuity and sharpness witnesses**: concrete `[Nontrivial]` positive witnesses alongside disproofs showing that swapped convex-concavity fails maximal monotonicity and that closedness of $L$ is not necessary for maximal monotonicity of $T_L$.

**Main declarations**

- `MonotoneOperator.isMaximalMonotone_opAdd_ofFun_convexNormalCone`
- `MonotoneOperator.IsSaddlePoint`, `MonotoneOperator.isSaddlePoint_def`, `MonotoneOperator.isSaddlePoint_iff`
- `MonotoneOperator.saddleSubdiff`, `MonotoneOperator.saddleSubdiff_def`, `MonotoneOperator.mem_saddleSubdiff_iff`
- `MonotoneOperator.saddleClosureFst`, `MonotoneOperator.saddleClosureFst_def`, `MonotoneOperator.saddleClosureSnd`, `MonotoneOperator.saddleClosureSnd_def`
- `MonotoneOperator.IsConvexConcave`, `MonotoneOperator.isConvexConcave_def`, `MonotoneOperator.isConvexConcave_iff`, `MonotoneOperator.IsProperSaddle`, `MonotoneOperator.isProperSaddle_def`, `MonotoneOperator.isProperSaddle_iff`, `MonotoneOperator.IsClosedSaddle`, `MonotoneOperator.isClosedSaddle_def`, `MonotoneOperator.isClosedSaddle_iff`, `MonotoneOperator.saddleParent`, `MonotoneOperator.saddleParent_def`
- `MonotoneOperator.isSetMonotone_saddleSubdiff`, `MonotoneOperator.mem_zeroSet_saddleSubdiff_iff`, `MonotoneOperator.IsProperSaddle.mem_zeroSet_saddleSubdiff_iff`, `MonotoneOperator.isMaximalMonotone_saddleSubdiff`, `MonotoneOperator.isMaximalMonotone_saddleSubdiff_of_real`
- `MonotoneOperator.saddleSubdiff_bilinear_witness`, `MonotoneOperator.not_isMaximalMonotone_swapped_saddle`, `MonotoneOperator.nonClosed_isMaximalMonotone_saddle_witness`

**Literature-linked results**

- *theorem, exact match* — Proves maximal monotonicity of constrained cocoercive + normal-cone sums and Rockafellar's theorem that the saddle subdifferential of a closed proper convex-concave function is maximally monotone. (5 declarations; Rockafellar 1970; Rockafellar & Wets 1998; Bauschke & Combettes 2017)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1976](https://doi.org/10.1287/moor.1.2.97), *Augmented Lagrangians and Applications of the Proximal Point Algorithm in Convex Programming*


### Support-Function Duality and Seeger's Alternating Projection Theorem

`PaperLib.Optimization.MonotoneOperator.SeegerProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SeegerProjection.lean) · 30 public theorems · 3 definitions · 1,263 lines

Support-function calculus, recession-cone polarity, normal-cone subdifferential inversion, and Seeger's alternating projection algorithm onto the closure of a Minkowski sum in a real Hilbert space:

1. **Support-function, normal-cone, and recession-cone duality**: topological closure invariance (`VariationalAnalysis.supportFun_closure`), Minkowski-sum additivity (`VariationalAnalysis.supportFun_add`), effective-domain containment in the polar of the recession cone (`VariationalAnalysis.supportFun_ne_top_mem_polarCone_recessionCone`), and exact subdifferential inversion for convex support functions (`MonotoneOperator.subdifferential_supportFun_eq_opInv_convexNormalCone_closure`, `MonotoneOperator.mem_subdifferential_supportFun_iff_mem_convexNormalCone_closure`).
2. **Seeger's alternating projection algorithm**: the coupled alternating projection sequences `MonotoneOperator.seegerLeft`, `MonotoneOperator.seegerRight`, and `MonotoneOperator.seegerSum` satisfying $c_{n+1} = P_C(x - d_n)$ and $d_{n+1} = P_D(x - c_{n+1})$, residual norm-squared descent, square-summability of step differences, and unconditional strong convergence `MonotoneOperator.tendsto_seegerSum_nearestPointProj_closure_add` to $P_{\overline{C + D}}(x)$ without boundedness assumptions on $(c_n)$ or $(d_n)$.
3. **Non-vacuity and sharpness witnesses**: concrete Euclidean examples exhibiting unbounded alternating iterates converging in sum onto a non-closed Minkowski sum, as well as the failure of convergence when convexity or closedness is omitted.

**Main declarations**

- `VariationalAnalysis.supportFun_ne_bot`, `VariationalAnalysis.supportFun_lowerSemicontinuous`, `VariationalAnalysis.supportFun_closure`, `VariationalAnalysis.supportFun_add`, `VariationalAnalysis.supportFun_ne_top_mem_polarCone_recessionCone`.
- `MonotoneOperator.subdifferential_supportFun_eq_opInv_convexNormalCone_closure`, `MonotoneOperator.mem_subdifferential_supportFun_iff_mem_convexNormalCone_closure`.
- `MonotoneOperator.seegerRight`, `MonotoneOperator.seegerLeft`, `MonotoneOperator.seegerSum`, `MonotoneOperator.seeger_norm_sub_sq_add_le`, `MonotoneOperator.antitone_norm_sub_seegerSum_succ`, `MonotoneOperator.tendsto_seegerSum_nearestPointProj_closure_add`.
- `MonotoneOperator.exists_supportFun_recession_polarity_witness`, `MonotoneOperator.exists_seegerSum_tendsto_with_unbounded_iterates`, `MonotoneOperator.exists_seegerSum_not_tendsto_nearestPointProj_of_nonconvex`, `MonotoneOperator.exists_seegerSum_not_tendsto_nearestPointProj_of_not_isClosed`.

**Literature-linked results**

- *theorem, close match* — Proves support-function/normal-cone inversion, recession polarity, and strong norm convergence of Seeger's alternating-projection sums to proj_{cl(A + B)}(x) even when individual iterates diverge. (5 declarations; Bauschke & Borwein 1996; Bauschke & Combettes 2017; Rockafellar 1970)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Bauschke & Borwein 1996](https://doi.org/10.1137/s0036144593251710), *On Projection Algorithms for Solving Convex Feasibility Problems*


### Singular One-Dimensional Maximal Monotone Graphs, Yosida Regularization, and Nemytskii Closedness

`PaperLib.Optimization.MonotoneOperator.SingularInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SingularInterval.lean) · 54 public theorems · 6 definitions · 967 lines

Flags: 1 formalization caveat

One-dimensional maximal monotone graphs $\alpha : \mathbb{R} \to \mathcal{P}(\mathbb{R})$, their effective domains (using `MonotoneOperator.effectiveDomain` from `ResolventCalculus`) and minimal-norm sections $\alpha^0$, order and derivative properties of scalar resolvents and Yosida $\varepsilon$-uniform barriers on open intervals $(a, b)$, convex primitives $\hat\alpha$ and Yosida primitives $\hat\alpha_\varepsilon$ with a scalar AC chain rule, $L^2(\mu)$ weak-strong Nemytskii graph closedness, and logarithmic/multivalued witnesses on $(0, 1)$.

**Main declarations**

- Minimal-norm section (on `effectiveDomain` from `ResolventCalculus`): `minimalSection`, `IsMaximalMonotone.minimalSection_mem`, `IsMaximalMonotone.norm_minimalSection_le`, `IsMaximalMonotone.abs_minimalSection_le`, `IsMaximalMonotone.minimalSection_eq_of_singleton`, `IsMaximalMonotone.monotoneOn_minimalSection`.
- Scalar resolvent & Yosida order/bounds: `IsSetMonotone.le_of_lt_of_mem`, `IsMaximalMonotone.resolvent_mem_effectiveDomain`, `IsMaximalMonotone.monotone_resolvent_real`, `IsMaximalMonotone.monotone_yosidaApprox_real`, `IsMaximalMonotone.ae_deriv_yosidaApprox_nonneg`, `IsMaximalMonotone.ae_deriv_yosidaApprox_le_inv`, `IsMaximalMonotone.abs_yosidaApprox_le_of_mem`, `IsMaximalMonotone.abs_yosidaApprox_le_abs_minimalSection`, signed bounds (`yosidaApprox_le_zero_of_mem_nonpos`, `le_yosidaApprox_of_mem_nonpos`, `zero_le_yosidaApprox_of_mem_nonneg`, `yosidaApprox_le_of_mem_nonneg`), and `IsMaximalMonotone.yosidaApprox_mem_Icc_of_mem_endpoints`.
- Automatic boundary blow-up & uniform barriers on `(a, b)`: `IsMaximalMonotone.exists_mem_Ioo_forall_le`, `IsMaximalMonotone.exists_mem_Ioo_forall_ge`, `IsMaximalMonotone.tendsto_minimalSection_atBot_nhdsGT`, `IsMaximalMonotone.tendsto_minimalSection_atTop_nhdsLT`, `IsMaximalMonotone.exists_barrier_left_yosidaApprox`, `IsMaximalMonotone.exists_barrier_right_yosidaApprox`, `IsMaximalMonotone.yosidaApprox_bdd_on_Icc`.
- Primitives & scalar AC chain rule: `primitiveOnIoo`, `yosidaPrimitive`, `IsMaximalMonotone.hasDerivAt_yosidaPrimitive`, `IsMaximalMonotone.convexOn_yosidaPrimitive`, `IsMaximalMonotone.tendsto_yosidaPrimitive_nhdsGT_zero`, `IsMaximalMonotone.yosidaPrimitive_bdd_on_Icc`, `IsMaximalMonotone.subgradient_primitiveOnIoo`, `IsMaximalMonotone.convexOn_primitiveOnIoo`, `IsMaximalMonotone.continuousOn_primitiveOnIoo`, `IsMaximalMonotone.integral_mul_deriv_eq_sub_primitiveOnIoo`.
- $L^2(\mu)$ Nemytskii graph closedness: `IsMaximalMonotone.ae_mem_of_tendsto_L2_weak_strong`, `IsMaximalMonotone.ae_mem_of_tendsto_yosidaApprox_weak_strong`.
- Witnesses: `logMixingDeriv`, `logMixingGraph`, `effectiveDomain_logMixingGraph`, `strictMonoOn_logMixingDeriv`, `isMaximalMonotone_logMixingGraph`, `primitiveOnIoo_logMixingGraph`, `logMixingJumpGraph`, `effectiveDomain_logMixingJumpGraph`, `isMaximalMonotone_logMixingJumpGraph`, `exists_nontrivial_multivalued_singular_graph`, `exists_nontrivial_setMonotone_effectiveDomain_Ioo_not_maximal`.

**Literature-linked results**

- *theorem, close match* — Proves minimal-section attainment, compact-subinterval boundedness and differentiability of Yosida primitives, and maximal monotonicity of singular endpoint-divergent multivalued graphs. (5 declarations; Brézis 1973; Barbu 2009)

**Sources**: [Brézis 1973](https://doi.org/10.1016/s0304-0208(08)x7125-7), *Opérateurs maximaux monotones et semi-groupes de contractions dans les espaces de Hilbert*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Smooth Monotone Operators, First-Order Linearizations, and Regularized Subproblems

`PaperLib.Optimization.MonotoneOperator.SmoothMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SmoothMonotone.lean) · 23 public theorems · 2 definitions · 519 lines

First-order linearizations of Fréchet-differentiable operators on real normed spaces, quadratic Taylor remainder bounds under Lipschitz Fréchet derivatives, differential monotonicity on arbitrary convex sets without interior assumptions, variational inequality to normal-cone inclusion equivalences, regularized linearized variational inequality subproblems, and nontrivial sharpness witnesses.

**Main declarations**

- First-order linearization: `linearization`, `linearization_def`, `linearization_self`, `linearization_sub`, `norm_linearization_sub_le`.
- Quadratic Taylor remainder: `norm_sub_linearization_le_of_lipschitzOn`, `norm_sub_linearization_le_of_hasFDerivAt_lipschitzOn`, `norm_sub_linearization_le_of_lipschitz`.
- Differential monotonicity on convex sets: `inner_fderiv_nonneg_of_isMonotoneOperatorOn_convex`, `isMonotoneOperatorOn_linearization`.
- VI-to-inclusion equivalence: `isVariationalInequalitySol_iff_zero_mem_opAdd`, `isSetMonotone_opAdd_convexNormalCone`, `zeroSet_opAdd_convexNormalCone`.
- Regularized linearized subproblem: `regLinearizedOp`, `regLinearizedOp_def`, `regLinearizedOp_self`, `regLinearizedOp_sub`, `isStronglyMonotoneOperatorOn_regLinearizedOp`, `lipschitz_regLinearizedOp`, `existsUnique_vi_regLinearizedOp`.
- Nontrivial sharpness & separation witnesses: `hasFDerivAt_sq_witness`, `lipschitz_fderiv_sq_witness`, `norm_sub_linearization_sq_eq`, `exists_nontrivial_isMonotoneOperatorOn_linearization`, `exists_nontrivial_not_isMonotoneOperatorOn_linearization`.

**Literature-linked results**

- *theorem, exact match* — Proves quadratic Taylor remainder bounds, monotonicity of linearizations, normal-cone inclusion equivalence for variational inequalities, and unique solvability of regularized linearized VIs. (5 declarations; Facchinei & Pang 2004; Bauschke & Combettes 2017; Monteiro & Svaiter 2013)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Zeidler 1989](https://openalex.org/W2582171088), *Nonlinear Functional Analysis and Its Applications, II/A: Linear Monotone Operators*; [Monteiro & Svaiter 2013](https://doi.org/10.1137/110833786), *An Accelerated Hybrid Proximal Extragradient Method for Convex Optimization and Its Implications to Second-Order Methods*


### Span-Based Fixed-Point Residual Lower Bounds for Nonexpansive Operators

`PaperLib.Optimization.MonotoneOperator.SpanLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SpanLowerBound.lean) · 14 public theorems · 5 definitions · 709 lines

Exact finite-horizon $O(1 / K)$ fixed-point residual lower bounds for span-respecting iterations on finite-dimensional Euclidean spaces (`EuclideanSpace ℝ (Fin d)`), corresponding to Park and Ryu (*Exact Optimal Accelerated Complexity for Fixed-Point Iterations*, ICML 2022, Theorem 4.6).

**Main declarations**

- `InnerProductSpace.orthoReflection`, `InnerProductSpace.orthoReflection_apply`, `InnerProductSpace.norm_orthoReflection`, `InnerProductSpace.lipschitzWith_one_orthoReflection`, `InnerProductSpace.orthoReflection_map_of_norm_eq`, `InnerProductSpace.orthoReflection_involutive`: Householder reflection in a real inner product space mapping one equal-norm vector to another isometrically and involutively.
- `MonotoneOperator.blockDiagVec`, `MonotoneOperator.blockDiagVec_apply`, `MonotoneOperator.norm_sq_blockDiagVec`: indicator vector of the first `K` coordinates in `EuclideanSpace ℝ (Fin d)`.
- `MonotoneOperator.cyclicSignedShift`, `MonotoneOperator.cyclicSignedShift_apply`, `MonotoneOperator.norm_cyclicSignedShift`, `MonotoneOperator.lipschitzWith_one_cyclicSignedShift`: isometric cyclic signed shift on `EuclideanSpace ℝ (Fin d)` for a block size `K ≤ d`.
- `MonotoneOperator.inner_diag_sub_cyclicSignedShift_pow`: exact binomial orthogonality $\langle w, (I - T_0)^m w \rangle = 0$ for $2 \le m \le K$ and $\langle w, (I - T_0) w \rangle = 2$ along `blockDiagVec K d`.
- `MonotoneOperator.exists_nonexpansive_span_residual_lower_bound_of_fixedPt`, `MonotoneOperator.exists_nonexpansive_span_residual_lower_bound`: exact Park–Ryu $2\|x_0 - x_*\| / K$ lower bound for arbitrary span-respecting iterations on `EuclideanSpace ℝ (Fin d)` ($d \ge K \ge 2$).

**Literature-linked results**

- *theorem, close match* — Proves exact Ω(1/K) fixed-point residual lower bounds on ℝᵈ for span-respecting iterations of nonexpansive operators, matching Lieder's Halpern upper bound. (4 declarations; Ryu & Yin 2022; Lieder 2020; Halpern 1967)

**Sources**: [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Lieder 2020](https://doi.org/10.1007/s11590-020-01617-9), *On the convergence rate of the Halpern-iteration*; [Halpern 1967](https://doi.org/10.1090/s0002-9904-1967-11864-0), *Fixed points of nonexpanding maps*


### Standard Interference Functions and Power-Control Fixed-Point Theory

`PaperLib.Optimization.MonotoneOperator.StandardInterference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/StandardInterference.lean) · 19 public theorems · 3 definitions · 580 lines

Reusable foundations for Yates's standard interference functions on finite-dimensional nonnegative orthants `ι → ℝ`, covering positivity, monotonicity, scalability, continuity on the strictly positive orthant, fixed-point uniqueness, componentwise minimality, and global iterative convergence:

1. **Standard Interference Functions (`Optimization.IsStandardInterference`)**:
- Componentwise positivity `0 < D q i` on the nonnegative orthant, order-preservation `q₂ ≤ q₁ → D q₂ ≤ D q₁`, and strict subhomogeneity `D (c • q) i < c * D q i` for `1 < c`, together with derived bounds `smul_le_of_one_le` (`1 ≤ c`) and `le_smul_inv_of_lt_one` (`0 < c < 1`).
2. **Continuity on the Strictly Positive Orthant**:
- `Optimization.IsStandardInterference.continuousAt_of_pos`: bracketing any point near a strictly positive vector `q` between `(1 - δ) • q` and `(1 + δ) • q` yields continuity at `q`.
3. **Fixed-Point Uniqueness, Minimality, Feasibility, and Global Convergence**:
- `Optimization.IsStandardInterference.fixedPoint_unique`: at most one nonnegative fixed point.
- `Optimization.IsStandardInterference.iterate_nonneg`, `iterate_zero_monotone`, `iterate_zero_le_of_subinvariant`, and `exists_fixedPoint_le_of_subinvariant`: monotone convergence of `D^[t] 0` to the componentwise-minimal fixed point whenever a nonnegative subinvariant vector `D qBar ≤ qBar` exists.
- `Optimization.IsStandardInterference.iterate_tendsto`: global convergence of `D^[t] q₀` to the unique fixed point from every nonnegative initial vector `q₀` via monotone sandwiching.
- `Optimization.IsStandardInterference.feasible_iff_exists_fixedPoint`: equivalence of subinvariant feasibility under an antitone side constraint `P` with fixed-point feasibility.
4. **Canonical Constructors and `Fin 2` Witnesses**:
- `Optimization.affineInterference` and `Optimization.supInterference` preserve the standard interference axioms; `exists_standardInterference_witness_fin2` and `exists_not_fixedPoint_unique_of_zero_noise_fin2` provide concrete `Fin 2` witnesses and sharpness against zero noise.

**Main declarations**

- `Optimization.IsStandardInterference`, `Optimization.isStandardInterference_iff`, `Optimization.IsStandardInterference.smul_le_of_one_le`, `Optimization.IsStandardInterference.le_smul_inv_of_lt_one`.
- `Optimization.IsStandardInterference.continuousAt_of_pos`.
- `Optimization.IsStandardInterference.fixedPoint_unique`, `Optimization.IsStandardInterference.iterate_nonneg`, `Optimization.IsStandardInterference.iterate_zero_monotone`, `Optimization.IsStandardInterference.iterate_zero_le_of_subinvariant`, `Optimization.IsStandardInterference.exists_fixedPoint_le_of_subinvariant`, `Optimization.IsStandardInterference.iterate_tendsto`, `Optimization.IsStandardInterference.feasible_iff_exists_fixedPoint`.
- `Optimization.affineInterference`, `Optimization.affineInterference_def`, `Optimization.affineInterference_apply`, `Optimization.isStandardInterference_affineInterference`, `Optimization.supInterference`, `Optimization.supInterference_def`, `Optimization.supInterference_apply`, `Optimization.isStandardInterference_supInterference`, `Optimization.exists_standardInterference_witness_fin2`, `Optimization.exists_not_fixedPoint_unique_of_zero_noise_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves interior continuity, fixed-point uniqueness, minimal fixed-point existence under feasibility, and global convergence of standard interference iterations from every nonnegative start. (5 declarations; Krause & Nussbaum 1993; Facchinei & Pang 2004)

**Sources**: [Zeidler 1989](https://openalex.org/W2582171088), *Nonlinear Functional Analysis and Its Applications, II/A: Linear Monotone Operators*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Krause & Nussbaum 1993](https://doi.org/10.1016/0362-546x(93)90074-3), *A limit set trichotomy for self-mappings of normal cones in Banach spaces*


### Standard Interference Extensions and Thompson-Metric Fixed-Point Theory

`PaperLib.Optimization.MonotoneOperator.StandardInterference.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/StandardInterference/Basic.lean) · 33 public theorems · 2 definitions · 737 lines

Reusable extensions to `PaperLib.Optimization.MonotoneOperator.StandardInterference` on finite-dimensional orthants and Thompson's part-metric contraction and convergence theory, formalized in Lean with standard Lean axioms:

1. **Orthants and Logarithmic Coordinates**:
- `PaperLib.Optimization.nonnegOrthant` and `Optimization.positiveOrthant`: the closed nonnegative orthant `{p | ∀ i, 0 ≤ p i}` and open strictly positive orthant `{p | ∀ i, 0 < p i}` in `ι → ℝ`, together with convexity and membership API.
- `Optimization.coordExp` and `Optimization.coordLog`: coordinatewise exponential and natural logarithm maps giving the order-isomorphic bijection between `ι → ℝ` and `positiveOrthant ι`.
2. **Monotonicity/Scalability Equivalence, Concavity Criterion, and Positive Restriction**:
- `PaperLib.Optimization.IsStandardInterference.of_mono_scalable` and `PaperLib.Optimization.isStandardInterference_iff_mono_scalable`: monotonicity and strict scalability on `nonnegOrthant ι` automatically imply strict positivity `0 < I p i` (hence upstream `Optimization.IsStandardInterference`).
- `PaperLib.Optimization.IsPosStandardInterference`: restriction of standard interference axioms to `positiveOrthant ι`, with `PaperLib.Optimization.IsStandardInterference.toIsPosStandardInterference`.
- `PaperLib.Optimization.IsStandardInterference.zero_pos` and `PaperLib.Optimization.IsStandardInterference.of_pos_of_concaveOn`: origin positivity and automatic monotonicity/scalability for coordinatewise concave positive maps on `nonnegOrthant ι`.
- `PaperLib.Optimization.IsPosStandardInterference.smul_le_of_one_le`, `PaperLib.Optimization.IsPosStandardInterference.le_smul_of_le_one`, `PaperLib.Optimization.IsStandardInterference.le_smul_of_le_one`, `PaperLib.Optimization.IsPosStandardInterference.abs_sub_le_of_abs_sub_le`, and `PaperLib.Optimization.IsPosStandardInterference.continuousAt`: subhomogeneity, quantitative local Lipschitz bounds, and automatic continuity on `positiveOrthant ι` for finite `ι`.
3. **Thompson Part-Metric Contraction and Bundled Yates Fixed-Point Theorem**:
- Using the canonical Thompson part metric `Metric.thompsonDist` from `PaperLib.Topology.MetricSpace.ThompsonCone`, strict contraction `Metric.thompsonDist (I p) (I q) < Metric.thompsonDist p q` for `p ≠ q` and nonexpansiveness for positive and standard interference functions.
- `PaperLib.Optimization.IsPosStandardInterference.eq_of_fixedPoint`, `PaperLib.Optimization.IsStandardInterference.eq_of_fixedPoint`, `PaperLib.Optimization.IsStandardInterference.fixedPoint_le_of_feasible`, `PaperLib.Optimization.IsStandardInterference.iterate_mono`, `PaperLib.Optimization.IsStandardInterference.existsUnique_fixedPoint_of_feasible`, `PaperLib.Optimization.IsStandardInterference.tendsto_iterate_fixedPoint`, and `PaperLib.Optimization.IsStandardInterference.yates_fixedPoint`: uniqueness, strict positivity, componentwise minimality among feasible vectors, and global convergence of Picard iteration from every nonnegative initial state.

**Main definitions**

- `PaperLib.Optimization.nonnegOrthant`: closed nonnegative orthant `{p : ι → ℝ | ∀ i, 0 ≤ p i}`.
- `PaperLib.Optimization.IsPosStandardInterference`: positive standard interference function on `Optimization.positiveOrthant ι`.

**Main results**

- `PaperLib.Optimization.nonnegOrthant_def`, `PaperLib.Optimization.mem_nonnegOrthant_iff`, `PaperLib.Optimization.zero_mem_nonnegOrthant`, `PaperLib.Optimization.smul_mem_nonnegOrthant`, `PaperLib.Optimization.nonnegOrthant_convex`, `PaperLib.Optimization.positiveOrthant_subset_nonnegOrthant`, `PaperLib.Optimization.mem_nonnegOrthant_of_mem_positiveOrthant`, `PaperLib.Optimization.smul_mem_positiveOrthant`, `PaperLib.Optimization.convex_positiveOrthant`.
- `PaperLib.Optimization.isPosStandardInterference_iff`, `PaperLib.Optimization.isPosStandardInterference_def`.
- `PaperLib.Optimization.IsStandardInterference.zero_pos`, `PaperLib.Optimization.IsStandardInterference.of_mono_scalable`, `PaperLib.Optimization.isStandardInterference_iff_mono_scalable`, `PaperLib.Optimization.IsStandardInterference.toIsPosStandardInterference`, `PaperLib.Optimization.IsStandardInterference.of_pos_of_concaveOn`, `PaperLib.Optimization.IsPosStandardInterference.smul_le_of_one_le`, `PaperLib.Optimization.IsPosStandardInterference.le_smul_of_le_one`, `PaperLib.Optimization.IsStandardInterference.le_smul_of_le_one`, `PaperLib.Optimization.IsPosStandardInterference.abs_sub_le_of_abs_sub_le`, `PaperLib.Optimization.IsPosStandardInterference.continuousAt`.
- `PaperLib.Optimization.IsPosStandardInterference.thompsonDist_lt`, `PaperLib.Optimization.IsPosStandardInterference.thompsonDist_le`, `PaperLib.Optimization.IsStandardInterference.thompsonDist_lt`, `PaperLib.Optimization.IsStandardInterference.thompsonDist_le`.
- `PaperLib.Optimization.IsPosStandardInterference.eq_of_fixedPoint`, `PaperLib.Optimization.IsStandardInterference.eq_of_fixedPoint`, `PaperLib.Optimization.IsPosStandardInterference.fixedPoint_le_of_feasible`, `PaperLib.Optimization.IsStandardInterference.fixedPoint_le_of_feasible`, `PaperLib.Optimization.IsStandardInterference.iterate_mono`, `PaperLib.Optimization.IsStandardInterference.existsUnique_fixedPoint_of_feasible`, `PaperLib.Optimization.IsStandardInterference.tendsto_iterate_fixedPoint`, `PaperLib.Optimization.IsStandardInterference.yates_fixedPoint`.

**Sources**: [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Thompson 1963](https://doi.org/10.1090/s0002-9939-1963-0149237-7), *On Certain Contraction Mappings in a Partially Ordered Vector Space*; [Nussbaum 1988](https://doi.org/10.1090/memo/0391), *Hilbert’s projective metric and iterated nonlinear maps*; [Krause 2001](https://doi.org/10.1016/s0362-546x(01)00281-4), *Concave Perron–Frobenius Theory and applications*; [Zhang, Jiang, Li et al. 2016](https://doi.org/10.1109/vtcspring.2016.7504223), *Energy Efficient Power Allocation in Massive MIMO Systems Based on Standard Interference Function*


### Nonnegative Matrix Spectral Radius Bounds and Resolvent Neumann Series

`PaperLib.Optimization.MonotoneOperator.StandardInterference.MatrixResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/StandardInterference/MatrixResolvent.lean) · 47 public theorems · 3 definitions · 935 lines

Reusable optimization and dynamical-systems infrastructure for entrywise nonnegative real square matrices `A : Matrix n n ℝ` in the Perron–Frobenius spectral radius `ρ(A) < 1` regime:

1. **Real spectral radius wrapper (`PaperLib.Optimization.nonnegSpectralRadius`)**: bridges Mathlib's `ℝ≥0∞`-valued `spectralRadius ℂ (A.map Complex.ofReal)` to `ℝ` via `ENNReal.toReal` and `ENNReal.ofReal`, together with Collatz–Wielandt bounds and entrywise monotonicity.
2. **Sub-invariance characterization of `ρ(A) < 1`**:
- `PaperLib.Optimization.spectralRadius_lt_one_of_mulVec_lt` and `PaperLib.Optimization.nonnegSpectralRadius_lt_one_of_mulVec_lt`: `A ≥ 0` and `∃ v > 0, A *ᵥ v < v` implies `ρ(A) < 1`.
- `PaperLib.Optimization.exists_pos_mulVec_lt_of_spectralRadius_lt_one`: conversely, `A ≥ 0` and `ρ(A) < 1` yields `θ ∈ [0, 1)` and `w > 0` with `A *ᵥ w ≤ θ • w`.
- `PaperLib.Optimization.spectralRadius_lt_one_iff_exists_pos_mulVec_lt`: full equivalence.
3. **Matrix powers, Neumann series, and resolvent positivity**:
- `PaperLib.Optimization.summable_pow_apply_of_spectralRadius_lt_one` and `PaperLib.Optimization.tendsto_pow_apply_zero_of_spectralRadius_lt_one`: entrywise geometric domination `(A ^ k) i j ≤ (w i / w j) * θ ^ k`, summability, and convergence to zero.
- `PaperLib.Optimization.isUnit_one_sub_of_spectralRadius_lt_one`, `PaperLib.Optimization.inv_one_sub_eq_tsum_of_spectralRadius_lt_one`, and `PaperLib.Optimization.inv_one_sub_nonneg_of_spectralRadius_lt_one`: invertibility of `1 - A`, the entrywise Neumann series `((1 - A)⁻¹) i j = ∑' k, (A ^ k) i j`, entrywise nonnegativity `(1 - A)⁻¹ ≥ 0`, and strict positivity `(1 - A)⁻¹ *ᵥ b > 0` for `b > 0`.
4. **Linear and affine iteration convergence**:
- `PaperLib.Optimization.exists_geometric_bound_pow_mulVec_of_spectralRadius_lt_one` and `PaperLib.Optimization.tendsto_pow_mulVec_zero_of_spectralRadius_lt_one`: geometric decay of `A ^ k *ᵥ x₀`.
- `PaperLib.Optimization.tendsto_affine_iterate_of_tendsto_of_spectralRadius_lt_one`: convergence of perturbed affine iterations `x (t + 1) = b t + A t *ᵥ x t` to `(1 - A*)⁻¹ *ᵥ b*` whenever `b t → b*` and `A t → A*` with `A* ≥ 0` and `ρ(A*) < 1`.

**Main definitions**

- `PaperLib.Optimization.nonnegSpectralRadius`: real-valued spectral radius wrapper for a real square matrix.

**Main results**

- `PaperLib.Optimization.nonnegSpectralRadius_def`, `PaperLib.Optimization.nonnegSpectralRadius_nonneg`, `PaperLib.Optimization.nonnegSpectralRadius_zero`, `PaperLib.Optimization.nonnegSpectralRadius_transpose`, `PaperLib.Optimization.nonnegSpectralRadius_of_isEmpty`, `PaperLib.Optimization.ofReal_nonnegSpectralRadius_eq`, `PaperLib.Optimization.spectralRadius_ne_top_of_nonneg`, `PaperLib.Optimization.spectralRadius_lt_iff_nonnegSpectralRadius_lt`, `PaperLib.Optimization.spectralRadius_lt_one_iff_nonnegSpectralRadius_lt_one`, `PaperLib.Optimization.spectralRadius_le_iff_nonnegSpectralRadius_le`, `PaperLib.Optimization.nonnegSpectralRadius_eq_of_mulVec_eq_smul`.
- `PaperLib.Optimization.spectralRadius_le_of_mulVec_le_smul`, `PaperLib.Optimization.nonnegSpectralRadius_le_of_mulVec_le_smul`, `PaperLib.Optimization.le_nonnegSpectralRadius_of_smul_le_mulVec`, `PaperLib.Optimization.spectralRadius_mono_of_nonneg`, `PaperLib.Optimization.nonnegSpectralRadius_mono_of_nonneg`.
- `PaperLib.Optimization.spectralRadius_lt_one_of_mulVec_lt`, `PaperLib.Optimization.nonnegSpectralRadius_lt_one_of_mulVec_lt`, `PaperLib.Optimization.exists_pos_mulVec_lt_of_spectralRadius_lt_one`, `PaperLib.Optimization.exists_pos_mulVec_lt_of_nonnegSpectralRadius_lt_one`, `PaperLib.Optimization.exists_pos_mulVec_strict_lt_of_spectralRadius_lt_one`, `PaperLib.Optimization.spectralRadius_lt_one_iff_exists_pos_mulVec_lt`, `PaperLib.Optimization.nonnegSpectralRadius_lt_one_iff_exists_pos_mulVec_lt`.
- `PaperLib.Optimization.pow_nonneg_of_nonneg`, `PaperLib.Optimization.pow_mono_of_nonneg`, `PaperLib.Optimization.pow_mulVec_le_pow_smul_of_nonneg`, `PaperLib.Optimization.pow_apply_le_of_mulVec_le_smul`, `PaperLib.Optimization.exists_geometric_bound_pow_of_spectralRadius_lt_one`, `PaperLib.Optimization.summable_pow_apply_of_spectralRadius_lt_one`, `PaperLib.Optimization.tendsto_pow_apply_zero_of_spectralRadius_lt_one`, `PaperLib.Optimization.summable_pow_of_spectralRadius_lt_one`, `PaperLib.Optimization.tendsto_pow_zero_of_spectralRadius_lt_one`.
- `PaperLib.Optimization.isUnit_one_sub_of_spectralRadius_lt_one`, `PaperLib.Optimization.inv_one_sub_eq_tsum_pow_of_spectralRadius_lt_one`, `PaperLib.Optimization.inv_one_sub_eq_tsum_of_spectralRadius_lt_one`, `PaperLib.Optimization.inv_one_sub_nonneg_of_spectralRadius_lt_one`, `PaperLib.Optimization.one_le_inv_one_sub_apply_of_spectralRadius_lt_one`, `PaperLib.Optimization.inv_one_sub_mulVec_nonneg`, `PaperLib.Optimization.le_inv_one_sub_mulVec_of_nonneg`, `PaperLib.Optimization.inv_one_sub_mulVec_pos`, `PaperLib.Optimization.inv_one_sub_mono_of_nonneg`, `PaperLib.Optimization.inv_one_sub_mulVec_mono`, `PaperLib.Optimization.eq_inv_one_sub_mulVec_iff`.
- `PaperLib.Optimization.exists_geometric_bound_pow_mulVec_of_spectralRadius_lt_one`, `PaperLib.Optimization.tendsto_pow_mulVec_zero_of_spectralRadius_lt_one`, `PaperLib.Optimization.tendsto_affine_iterate_of_tendsto_of_spectralRadius_lt_one`, `PaperLib.Optimization.tendsto_affine_iterate_of_spectralRadius_lt_one`.

**Sources**: Seneta 2006, *Non-negative Matrices and Markov Chains*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Krause 2001](https://doi.org/10.1016/s0362-546x(01)00281-4), *Concave Perron–Frobenius Theory and applications*; [Nussbaum 1988](https://doi.org/10.1090/memo/0391), *Hilbert’s projective metric and iterated nonlinear maps*; [Thompson 1963](https://doi.org/10.1090/s0002-9939-1963-0149237-7), *On Certain Contraction Mappings in a Partially Ordered Vector Space*


### Maximum-of-Monomials Interference Operators, Hinge Penalties, and Autodiff Graphs

`PaperLib.Optimization.MonotoneOperator.StandardInterference.MonomialMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/StandardInterference/MonomialMax.lean) · 40 public theorems · 4 definitions · 833 lines

Reusable optimization infrastructure for maximum-of-monomials standard interference operators, smooth squared-hinge penalties, and computational-graph automatic differentiation:

1. **Maximum-of-monomials families (`PaperLib.Optimization.MonomialMaxFamily`)**: finite families of nonnegative monomials $p \mapsto \max_{k \in \kappa} c_{kl} \prod_{j \in \iota} p_j^{\theta_{klj}}$ with nonnegativity and coordinatewise monotonicity on the nonnegative orthant.
2. **Feasibility under sub-unit exponent sums**: explicit construction of a strictly positive sub-solution $I(p) \le p$ whenever $\sum_{j \in \iota} \theta_{klj} < 1$ (or with explicit slack $\sum_{j \in \iota} \theta_{klj} + \varepsilon \le 1$ for $\varepsilon > 0$).
3. **Global log-log convexity, positivity, and strict scalability**: global convexity of $y \mapsto \log I_l(\exp(y))$ on $\mathbb{R}^\iota$ whenever coordinate $l$ has at least one positive leading coefficient $c_{kl} > 0$ (allowing zero-coefficient branches alongside a positive branch), strict positivity on the positive orthant, and strict scalability $I_l(\alpha p) < \alpha I_l(p)$ for all $\alpha > 1$ when row exponent sums are below $1$.
4. **Smooth squared-hinge penalty**: global differentiability (`HasDerivAt`) and $C^1$ regularity (`ContDiff ℝ 1`) of $x \mapsto (\max\{0, x\})^2$.
5. **Computational-graph automatic differentiation identities**: partial derivatives of monomial nodes with respect to coefficients, exponents, and positive inputs, chain-rule backward identities, and active-branch neighborhood selection giving exact local derivatives $1$ on the unique maximizing branch and $0$ on inactive branches.

**Main definitions**

- `PaperLib.Optimization.MonomialMaxFamily`: finite family of nonnegative monomials with nonnegative coefficients and exponents.
- `PaperLib.Optimization.MonomialMaxFamily.eval`: pointwise maximum evaluation of a `MonomialMaxFamily`.
- `PaperLib.Optimization.hingeSq`: smooth squared-hinge penalty `x ↦ (max 0 x) ^ 2`.
- `PaperLib.Optimization.monomialTerm`: single monomial node `c * ∏ j, p j ^ θ j`.

**Main results**

- `PaperLib.Optimization.MonomialMaxFamily.eval_nonneg`, `PaperLib.Optimization.MonomialMaxFamily.eval_mono`, `PaperLib.Optimization.MonomialMaxFamily.monotoneOn_eval`.
- `PaperLib.Optimization.MonomialMaxFamily.exists_feasible_of_sum_exponent_add_le`, `PaperLib.Optimization.MonomialMaxFamily.exists_feasible_of_sum_exponent_lt_one`, `PaperLib.Optimization.MonomialMaxFamily.convexOn_univ_log_eval_exp`, `PaperLib.Optimization.MonomialMaxFamily.convex_sublevel_log_eval_exp`, `PaperLib.Optimization.MonomialMaxFamily.pos_of_exists_coeff_pos`, `PaperLib.Optimization.MonomialMaxFamily.scalable_of_pos_of_sum_exponent_lt_one`.
- `PaperLib.Optimization.hasDerivAt_hingeSq`, `PaperLib.Optimization.deriv_hingeSq`, `PaperLib.Optimization.contDiff_hingeSq`.
- `PaperLib.Optimization.hasDerivAt_monomialTerm_coeff`, `PaperLib.Optimization.hasDerivAt_monomialTerm_exponent`, `PaperLib.Optimization.hasDerivAt_monomialTerm_input`, `PaperLib.Optimization.sup'_eventuallyEq_of_strictMax`, `PaperLib.Optimization.hasDerivAt_maxBranch`, `PaperLib.Optimization.sup'_eventuallyEq_monomialTerm_exponent_of_strictMax`, `PaperLib.Optimization.MonomialMaxFamily.eval_eventuallyEq_monomialTerm_of_strictMax`, `PaperLib.Optimization.MonomialMaxFamily.hasDerivAt_eval_input_of_strictMax`, `PaperLib.Optimization.MonomialMaxFamily.hasDerivAt_eval_exponent_of_strictMax`, `PaperLib.Optimization.MonomialMaxFamily.hasDerivAt_eval_coeff_of_strictMax`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Zhang, Jiang, Li et al. 2016](https://doi.org/10.1109/vtcspring.2016.7504223), *Energy Efficient Power Allocation in Massive MIMO Systems Based on Standard Interference Function*; [Krause 2001](https://doi.org/10.1016/s0362-546x(01)00281-4), *Concave Perron–Frobenius Theory and applications*; [Nussbaum 1988](https://doi.org/10.1090/memo/0391), *Hilbert’s projective metric and iterated nonlinear maps*


### Concave SIF Jacobians, Geometric Convergence, and Log-Log Convex Operators

`PaperLib.Optimization.MonotoneOperator.StandardInterference.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/StandardInterference/Spectral.lean) · 31 public theorems · 7 definitions · 708 lines

Differential, spectral, geometric-convergence, and logarithmic operators for differentiable, concave, and log-log convex standard interference functions (SIFs), formalized in Lean under standard Lean axioms:

1. **Coordinate Jacobian Matrix (`PaperLib.Optimization.jacobianMatrix`)**: entrywise Fréchet partial derivatives `fderiv ℝ (fun q ↦ I q i) p (Pi.single j 1)`, coordinate-basis directional derivative expansion, entrywise nonnegativity from monotonicity, concave tangent-plane bounds on `nonnegOrthant ι`, and sub-unit Jacobian spectral radius `ρ(J(p*)) < 1` at fixed points.
2. **Geometric Convergence of Concave Differentiable SIFs (Krause 2001)**: global geometric convergence on `Set.Icc 0 pStar` under a uniform Jacobian bound, and geometric convergence `|(I^[t] q₀) i - pStar i| ≤ C * θ ^ t` (`θ ∈ (0, 1)`) from every `q₀ ∈ nonnegOrthant ι` when `I` is differentiable at `pStar` (in particular, when `I` is `C^1` on `positiveOrthant ι`).
3. **Log-Log Convex Interference Operators (Boche–Schubert 2008)**: `IsLogLogConvexInterference`, `IsPosLogLogConvexInterference`, `logInterferenceMap`, `logResidualOp`, and fixed-point / feasibility characterizations in logarithmic coordinates.

**Main definitions**

- `PaperLib.Optimization.jacobianMatrix`: entrywise coordinate Fréchet Jacobian matrix.
- `PaperLib.Optimization.IsLogLogConvexInterference`: log-log convex standard interference function on `nonnegOrthant ι`.
- `PaperLib.Optimization.IsPosLogLogConvexInterference`: positive log-log convex standard interference function on `positiveOrthant ι`.
- `PaperLib.Optimization.logInterferenceMap`: logarithmic coordinate interference operator `y ↦ coordLog (I (coordExp y))`.
- `PaperLib.Optimization.logResidualOp`: logarithmic residual operator `y ↦ y - coordLog (I (coordExp y))`.

**Main results**

- `PaperLib.Optimization.jacobianMatrix_def`, `PaperLib.Optimization.jacobianMatrix_apply`, `PaperLib.Optimization.fderiv_coord_eq_dotProduct_jacobianMatrix`, `PaperLib.Optimization.jacobianMatrix_mulVec_apply`, `PaperLib.Optimization.jacobianMatrix_nonneg_of_mono`, `PaperLib.Optimization.IsStandardInterference.jacobianMatrix_nonneg`, `PaperLib.Optimization.IsPosStandardInterference.jacobianMatrix_nonneg`, `PaperLib.Optimization.sub_le_jacobianMatrix_mulVec_sub_of_concaveOn`, `PaperLib.Optimization.jacobianMatrix_mulVec_le_sub_zero_of_concaveOn`, `PaperLib.Optimization.jacobianMatrix_mulVec_lt_of_fixedPoint`, `PaperLib.Optimization.spectralRadius_jacobianMatrix_lt_one_of_fixedPoint`, `PaperLib.Optimization.nonnegSpectralRadius_jacobianMatrix_lt_one_of_fixedPoint`.
- `PaperLib.Optimization.IsStandardInterference.sub_le_jacobianMatrix_mulVec_sub_of_concaveOn`, `PaperLib.Optimization.IsStandardInterference.geometric_rate_on_Icc_of_concave`, `PaperLib.Optimization.IsStandardInterference.exists_global_geometric_rate_on_Icc_of_concave`, `PaperLib.Optimization.isOpen_positiveOrthant`, `PaperLib.Optimization.IsStandardInterference.exists_uniform_geometric_rate_of_differentiableAt`, `PaperLib.Optimization.IsStandardInterference.exists_uniform_geometric_rate_of_concave`, `PaperLib.Optimization.IsStandardInterference.exists_geometric_rate_of_differentiableAt`, `PaperLib.Optimization.IsStandardInterference.exists_geometric_rate_of_concave`.
- `PaperLib.Optimization.isLogLogConvexInterference_iff`, `PaperLib.Optimization.isLogLogConvexInterference_def`, `PaperLib.Optimization.isPosLogLogConvexInterference_iff`, `PaperLib.Optimization.isPosLogLogConvexInterference_def`, `PaperLib.Optimization.IsLogLogConvexInterference.toIsPosLogLogConvexInterference`, `PaperLib.Optimization.logInterferenceMap_def`, `PaperLib.Optimization.logInterferenceMap_apply`, `PaperLib.Optimization.logResidualOp_def`, `PaperLib.Optimization.logResidualOp_apply`, `PaperLib.Optimization.IsPosStandardInterference.logResidualOp_eq_zero_iff`, `PaperLib.Optimization.IsPosStandardInterference.logResidualOp_nonneg_iff`.

**Sources**: [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Krause 2001](https://doi.org/10.1016/s0362-546x(01)00281-4), *Concave Perron–Frobenius Theory and applications*; [Nussbaum 1988](https://doi.org/10.1090/memo/0391), *Hilbert’s projective metric and iterated nonlinear maps*; [Zhang, Jiang, Li et al. 2016](https://doi.org/10.1109/vtcspring.2016.7504223), *Energy Efficient Power Allocation in Massive MIMO Systems Based on Standard Interference Function*; [Thompson 1963](https://doi.org/10.1090/s0002-9939-1963-0149237-7), *On Certain Contraction Mappings in a Partially Ordered Vector Space*


### Subdifferential Differential Inclusions, Minimal Selection, and Bruck Asymptotics

`PaperLib.Optimization.MonotoneOperator.SubdifferentialFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SubdifferentialFlow.lean) · 56 public theorems · 4 definitions · 1,468 lines

Hilbert-space subdifferential gradient flows `u'(t) + ∂φ(u(t)) ∋ 0` for proper, lower semicontinuous, convex extended-real functionals `φ : H → EReal` (Brézis 1973, Theorems 3.1 and 3.11; Bruck 1975; Aubin–Cellina, Ch. 3.2):

1. **Metric projection & `Γ₀(H)` bridges**: identification of `TauCeti.minimalSubgradient` with `Optimization.metricProj` onto the subdifferential fiber at `0`, and compatibility between `VariationalAnalysis.InGamma0` and `TauCeti.IsProper`.
2. **Brézis–Komura equivalence (`EVI_0` ↔ subdifferential differential inclusion)**: contraction and uniqueness of solutions to `-u'(t) ∈ ∂φ(u(t))`, derivation of `EVI_λ` from strong subdifferential trajectories for any lower semicontinuous `φ`, and full equivalence `IsSubdifferentialGradientCurve 0 φ u ↔ IsEVISolution 0 φ u` with semigroup representation `u t = eviFlow 0 φ t.toNNReal (u 0)` on Hilbert spaces.
3. **Minimal selection principle, right-continuity & Lipschitz regularity**: instant subdifferential regularization `(∂φ(u t)).Nonempty` for `t > 0`, `‖∂°φ(u t)‖`-Lipschitz continuity on `[t, ∞)`, antitonicity of `s ↦ ‖∂°φ(u s)‖`, right-differentiability `D⁺u(t) = -∂°φ(u t)`, right-continuity of `s ↦ -∂°φ(u s)`, and two-sided differentiability off a countable subset of `(0, ∞)`.
4. **Bruck–Brézis asymptotic convergence**: Fejér antitonicity `AntitoneOn (t ↦ ‖u t - z‖) (Ici 0)` toward minimizers `z`, weak convergence `u(t) ⇀ x* ∈ argmin φ` whenever `argmin φ` is nonempty, and strong convergence `u(t) → x*` in proper (hence finite-dimensional) Hilbert spaces.
5. **Sharpness witnesses**: finite-time extinction and right-derivative jump for `φ(x) = |x|` on `ℝ` (right-continuous, not left-continuous, not differentiable at the hitting time `t = 1`), and unbounded trajectory divergence `u(t) = log(1 + t) → +∞` for `φ(x) = exp(-x)` when `argmin φ = ∅`.

**Main declarations**

- **Metric projection & `Γ₀(H)` bridges** (`\label{prop:subdiff-flow-metric-proj}`): `MonotoneOperator.inGamma0_iff_isProper`, `MonotoneOperator.isProper_of_inGamma0`, `MonotoneOperator.minimalSubgradient_eq_metricProj`, `MonotoneOperator.minimalSubgradient_zero_eq_metricProj`.
- **Contraction, uniqueness & Brézis–Komura equivalence** (`\label{thm:subdiff-flow-brezis-komura}`): `MonotoneOperator.mem_closure_ne_top_zero_of_isSubdifferentialGradientCurve`, `MonotoneOperator.antitoneOn_norm_sub_of_isSubdifferentialGradientCurve`, `MonotoneOperator.eqOn_of_isSubdifferentialGradientCurve`, `MonotoneOperator.isEVISolution_of_isSubdifferentialGradientCurve`, `MonotoneOperator.isEVISolution_zero_of_isSubdifferentialGradientCurve`, `MonotoneOperator.isSubdifferentialGradientCurve_of_isEVISolution`, `MonotoneOperator.isSubdifferentialGradientCurve_zero_iff_isEVISolution`, `MonotoneOperator.isSubdifferentialGradientCurve_zero_iff_isEVISolution_of_inGamma0`, `MonotoneOperator.eq_eviFlow_of_isSubdifferentialGradientCurve`, `MonotoneOperator.existsUnique_isSubdifferentialGradientCurve_of_mem_closure`.
- **Minimal selection, right-continuity & Lipschitz** (`\label{thm:subdiff-flow-minimal-selection}`): `MonotoneOperator.subdifferential_nonempty_of_isEVISolution_pos`, `MonotoneOperator.subdifferential_nonempty_of_isEVISolution_nonneg_of_zero`, `MonotoneOperator.norm_sub_le_norm_minimalSubgradient_mul_of_isEVISolution`, `MonotoneOperator.lipschitzOnWith_Ici_of_isEVISolution`, `MonotoneOperator.lipschitzOnWith_Ici_zero_of_isEVISolution`, `MonotoneOperator.lipschitzOnWith_Ici_of_inGamma0`, `MonotoneOperator.antitoneOn_norm_minimalSubgradient_Ici_of_isEVISolution`, `MonotoneOperator.antitoneOn_norm_minimalSubgradient_Ioi_of_isEVISolution`, `MonotoneOperator.hasDerivWithinAt_Ici_neg_minimalSubgradient_of_isEVISolution`, `MonotoneOperator.derivWithin_Ici_eq_neg_minimalSubgradient_of_isEVISolution`, `MonotoneOperator.hasDerivWithinAt_Ici_of_inGamma0`, `MonotoneOperator.continuousWithinAt_minimalSubgradient_Ici_of_isEVISolution`, `MonotoneOperator.continuousWithinAt_neg_minimalSubgradient_Ici_of_isEVISolution`, `MonotoneOperator.continuousWithinAt_neg_minimalSubgradient_Ici_of_inGamma0`, `MonotoneOperator.continuousAt_minimalSubgradient_of_continuousAt_norm`, `MonotoneOperator.hasDerivAt_neg_minimalSubgradient_of_continuousAt_norm`, `MonotoneOperator.countable_not_hasDerivAt_of_isEVISolution`.
- **Bruck–Brézis asymptotic convergence** (`\label{thm:subdiff-flow-bruck-asymptotics}`): `MonotoneOperator.antitoneOn_norm_sub_of_isMin_of_isEVISolution`, `MonotoneOperator.tendsto_apply_iInf_of_isSubdifferentialGradientCurve`, `MonotoneOperator.existsUnique_tendsto_toWeakSpace_of_isEVISolution`, `MonotoneOperator.exists_tendsto_toWeakSpace_of_isEVISolution`, `MonotoneOperator.exists_tendsto_toWeakSpace_of_inGamma0`, `MonotoneOperator.exists_tendsto_atTop_of_properSpace_of_isEVISolution`, `MonotoneOperator.exists_tendsto_atTop_of_properSpace_of_inGamma0`.
- **Nonsmooth & unattained-minimum witnesses** (`\label{prop:subdiff-flow-witnesses}`): `MonotoneOperator.absPotential`, `MonotoneOperator.absPotential_def`, `MonotoneOperator.absPotential_apply`, `MonotoneOperator.absFlowTrajectory`, `MonotoneOperator.absFlowTrajectory_def`, `MonotoneOperator.absFlowTrajectory_apply`, `MonotoneOperator.inGamma0_absPotential`, `MonotoneOperator.minimalSubgradient_absPotential_pos`, `MonotoneOperator.minimalSubgradient_absPotential_zero`, `MonotoneOperator.isSubdifferentialGradientCurve_absFlowTrajectory`, `MonotoneOperator.isEVISolution_absFlowTrajectory`, `MonotoneOperator.absFlowTrajectory_jump_witness`, `MonotoneOperator.expNegPotential`, `MonotoneOperator.expNegPotential_def`, `MonotoneOperator.expNegPotential_apply`, `MonotoneOperator.expNegFlowTrajectory`, `MonotoneOperator.expNegFlowTrajectory_def`, `MonotoneOperator.expNegFlowTrajectory_apply`, `MonotoneOperator.inGamma0_expNegPotential`, `MonotoneOperator.isSubdifferentialGradientCurve_expNegFlowTrajectory`, `MonotoneOperator.isEVISolution_expNegFlowTrajectory`, `MonotoneOperator.expNegFlowTrajectory_divergence_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves Brézis's existence, uniqueness, and EVI characterization of Hilbert-space subdifferential gradient flows on cl(dom φ), together with Bruck's minimizer-distance monotonicity. (4 declarations; Brézis 1973; Ambrosio, Gigli & Savaré 2005; Bruck 1975)

**Sources**: [Brézis 1973](https://doi.org/10.1016/s0304-0208(08)x7125-7), *Opérateurs maximaux monotones et semi-groupes de contractions dans les espaces de Hilbert*; [Ambrosio, Gigli & Savaré 2005](https://doi.org/10.1007/978-3-7643-8722-8), *Gradient Flows: In Metric Spaces and in the Space of Probability Measures*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Bruck 1975](https://doi.org/10.1016/0022-1236(75)90027-0), *Asymptotic convergence of nonlinear contraction semigroups in Hilbert space*


### Operator Douglas–Rachford Splitting and Subspace-Coupled ADMM

`PaperLib.Optimization.MonotoneOperator.SubspaceSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SubspaceSplitting.lean) · 23 public theorems · 1 definitions · 777 lines

General single-valued two-operator Douglas–Rachford splitting (`PaperLib.MonotoneOperator.opDrsStep`) and Hilbert-space / finite-dimensional convergence of linear-subspace-coupled Alternating Direction Method of Multipliers (ADMM) iterations driven by an arbitrary firmly nonexpansive operator (resolvent of a maximally monotone operator, not restricted to scalar proximity maps), proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.MonotoneOperator.opDrsStep`: single-valued two-operator Douglas–Rachford splitting step `z ↦ z + T₂ (2 • T₁ z - z) - T₁ z`.

**Main results**

- **Operator Douglas–Rachford splitting**: `PaperLib.MonotoneOperator.opDrsStep_def`, `PaperLib.MonotoneOperator.two_smul_opDrsStep_sub`, `PaperLib.MonotoneOperator.isFixedPt_opDrsStep_iff`, `PaperLib.MonotoneOperator.isFirmlyNonexpansive_opDrsStep`, `PaperLib.MonotoneOperator.isAveraged_opDrsStep`, `PaperLib.MonotoneOperator.mem_zeroSet_opAdd_of_isFixedPt_opDrsStep`, `PaperLib.MonotoneOperator.exists_isFixedPt_opDrsStep_of_mem_zeroSet_opAdd`, `PaperLib.MonotoneOperator.fixedPoints_opDrsStep_nonempty_iff`.
- **Linear-range normal cone and least-squares projection**: `PaperLib.MonotoneOperator.injective_of_mul_norm_le_norm`, `PaperLib.MonotoneOperator.isClosed_range_of_mul_norm_le_norm`, `PaperLib.MonotoneOperator.mem_convexNormalCone_range_iff_adjoint_eq_zero`, `PaperLib.MonotoneOperator.norm_apply_sub_sq_sub`, `PaperLib.MonotoneOperator.isMinOn_norm_apply_sub_sq_iff_adjoint_eq_zero`, `PaperLib.MonotoneOperator.eq_nearestPointProj_range_iff_adjoint_eq_zero`, `PaperLib.MonotoneOperator.existsUnique_isMinOn_norm_apply_sub_sq_of_mul_norm_le_norm`, `PaperLib.MonotoneOperator.exists_mul_norm_le_norm_iff_unique_isMinOn`.
- **Subspace-coupled ADMM reduction and convergence**: `PaperLib.MonotoneOperator.admm_subspace_opDrsStep_succ`, `PaperLib.MonotoneOperator.admm_subspace_weak_convergence`, `PaperLib.MonotoneOperator.admm_subspace_strong_convergence`, `PaperLib.MonotoneOperator.admm_subspace_primal_convergence`, `PaperLib.MonotoneOperator.admm_subspace_primal_convergence_of_unique_isMinOn`.
- **Sharpness examples**: `PaperLib.MonotoneOperator.exists_admm_subspace_divergent_of_empty_zeroSet`, `PaperLib.MonotoneOperator.exists_admm_subspace_gamma_inv_scaling_sharp`.

**Literature-linked results**

- *theorem, close match* — Proves firm nonexpansiveness of operator DRS and weak, finite-dimensional strong, and injective primal convergence for linear-subspace-coupled ADMM. (5 declarations; Eckstein & Bertsekas 1992; Hong & Luo 2016; Bauschke & Combettes 2017)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Lions & Mercier 1979](https://doi.org/10.1137/0716071), *Splitting Algorithms for the Sum of Two Nonlinear Operators*; [Eckstein & Bertsekas 1992](https://doi.org/10.1007/bf01581204), *On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators*; [Hong & Luo 2016](https://doi.org/10.1007/s10107-016-1034-2), *On the linear convergence of the alternating direction method of multipliers*


### Rockafellar's Full-Domain Sum Rule and Domain-Closure Resolvent Limit

`PaperLib.Optimization.MonotoneOperator.SumRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SumRule.lean) · 7 public theorems · 0 definitions · 887 lines

This module establishes two foundational theorems of Hilbert-space maximal monotone operator theory together with nontrivial positive and hypothesis-sharpness witnesses:

1. **Rockafellar's full-domain sum rule (Bauschke–Combettes Cor. 25.5(i))**: if $A, B : H \to \mathcal{P}(H)$ are maximally monotone on a real Hilbert space $H$ and $\mathrm{dom}(A) = H$ or $\mathrm{dom}(B) = H$, then $A + B$ is maximally monotone (`IsMaximalMonotone.opAdd_of_effectiveDomain_eq_univ_or`).
2. **Convexity of the domain closure and small-step resolvent projection limit (Bauschke–Combettes Thm. 23.48)**: for every maximally monotone operator $A : H \to \mathcal{P}(H)$ on a real Hilbert space $H$, $\overline{\mathrm{dom}(A)}$ is convex (`IsMaximalMonotone.convex_closure_effectiveDomain`), and for every $x \in H$, $J_{\gamma A}(x) \to P_{\overline{\mathrm{dom}(A)}}(x)$ strongly as $\gamma \to 0^+$ (`IsMaximalMonotone.tendsto_resolvent_nhdsGT_zero_closure`).
3. **Non-vacuity and sharpness witnesses**: strict-domain full-sum witness (`exists_nontrivial_opAdd_isMaximalMonotone_strict_domain`), two-tangent-disks sharpness witness in $\mathbb{R}^2$ (`exists_isMaximalMonotone_opAdd_not_isMaximalMonotone`), non-closed effective-domain resolvent-projection witness (`exists_isMaximalMonotone_not_isClosed_effectiveDomain_tendsto_resolvent`), and non-maximal monotone domain-closure nonconvexity witness (`exists_isSetMonotone_not_convex_closure_effectiveDomain`).

**Main declarations**

- `MonotoneOperator.IsMaximalMonotone.opAdd_of_effectiveDomain_eq_univ_or`.
- `MonotoneOperator.IsMaximalMonotone.convex_closure_effectiveDomain`, `MonotoneOperator.IsMaximalMonotone.tendsto_resolvent_nhdsGT_zero_closure`.
- `MonotoneOperator.exists_nontrivial_opAdd_isMaximalMonotone_strict_domain`, `MonotoneOperator.exists_isMaximalMonotone_opAdd_not_isMaximalMonotone`, `MonotoneOperator.exists_isMaximalMonotone_not_isClosed_effectiveDomain_tendsto_resolvent`, `MonotoneOperator.exists_isSetMonotone_not_convex_closure_effectiveDomain`.

**Literature-linked results**

- *theorem, exact match* — Proves maximal monotonicity of A + B when dom A = H or dom B = H, convexity of cl(dom A), norm convergence J_{γ A}(x) → proj_{cl(dom A)}(x) as γ → 0⁺, and a sum-maximality counterexample. (4 declarations; Bauschke & Combettes 2017; Brézis 1973)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Brézis 1973](https://doi.org/10.1016/s0304-0208(08)x7125-7), *Opérateurs maximaux monotones et semi-groupes de contractions dans les espaces de Hilbert*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Rockafellar's Sum Theorem for Full-Domain Maximally Monotone Operators

`PaperLib.Optimization.MonotoneOperator.SumTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/SumTheorem.lean) · 4 public theorems · 0 definitions · 477 lines

Unconditional Hilbert-space proof under standard Lean axioms of Rockafellar's sum theorem when one of the two maximally monotone operators has full effective domain: if $A, B : H \to \mathcal{P}(H)$ are maximally monotone on a real Hilbert space $H$ and $\mathrm{dom}(A) = H$ (or $\mathrm{dom}(B) = H$), then $A + B$ is maximally monotone. The proof combines full-domain Lipschitz monotone perturbations with Yosida regularization, Minty's surjectivity theorem, the uniform boundedness principle (`banach_steinhaus`), weak compactness of closed balls, and strong-weak demiclosedness.

**Main declarations**

- `MonotoneOperator.IsMaximalMonotone.opAdd_of_effectiveDomain_eq_univ`
- `MonotoneOperator.IsMaximalMonotone.opAdd_of_effectiveDomain_eq_univ_right`
- `MonotoneOperator.exists_nontrivial_opAdd_effectiveDomain_eq_univ`
- `MonotoneOperator.exists_isMaximalMonotone_opAdd_not_isMaximalMonotone_of_inter_nonempty`

**Literature-linked results**

- *theorem, exact match* — Proves Rockafellar's full-domain sum theorem for maximally monotone Hilbert-space operators without separability assumptions, together with a tangential-domain counterexample. (3 declarations; Bauschke & Combettes 2017; Brézis 1973; Browder 1968)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Brézis 1973](https://doi.org/10.1016/s0304-0208(08)x7125-7), *Opérateurs maximaux monotones et semi-groupes de contractions dans les espaces de Hilbert*; [Browder 1968](https://doi.org/10.1007/bf01418765), *Nonlinear maximal monotone operators in Banach space*


### Extended Averaged Operators and Davis–Yin Three-Operator Splitting

`PaperLib.Optimization.MonotoneOperator.ThreeOperatorSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/ThreeOperatorSplitting.lean) · 51 public theorems · 4 definitions · 809 lines

Flags: 3 formalization caveats

Extended averagedness on $(0, 1]$ (including nonexpansive operators at the boundary $\theta = 1$), its equivalence with cocoercivity of $\mathrm{Id} - T$, and the Davis–Yin three-operator splitting method together with its forward-backward, Douglas–Rachford, and resolvent specializations on real Hilbert spaces:

1. **Extended averagedness on $(0, 1]$**: `MonotoneOperator.IsAveragedIoc`, bridging `IsAveraged` on $(0, 1)$, `LipschitzWith 1` at $\theta = 1$, and `IsFirmlyNonexpansive` at $\theta = 1/2$; the Bauschke–Combettes characterization `isAveragedIoc_iff_isCocoercive_id_sub` equating $\theta$-averagedness of $T$ with $\frac{1}{2\theta}$-cocoercivity of $\mathrm{Id} - T$; quantitative contraction (`IsAveragedIoc.norm_sub_sq_add_div_le`), $1$-Lipschitzness, weak demiclosedness at zero, $(1-\theta)/\theta$-strong quasi-nonexpansiveness, $2\theta$-Lipschitz bound for $\mathrm{Id} - T$, and fixed-point inner-product lower bounds.
2. **Davis–Yin three-operator splitting and specializations**: `MonotoneOperator.davisYinOp`, `MonotoneOperator.forwardBackwardOp`, and `MonotoneOperator.douglasRachfordOp`, with algebraic reductions to forward-backward (`B = ofFun 0`), Douglas–Rachford (`C = 0`), and single-operator resolvent (`B = ofFun 0` and `C = 0`).
3. **Fixed-point characterization**: exact identification of `zeroSet (opAdd A (opAdd B (ofFun C)))` with `resolvent B γ '' Function.fixedPoints (davisYinOp A B C γ)` for maximally monotone $A, B$, arbitrary $C : H \to H$, and $\gamma > 0$, plus forward-backward and Douglas–Rachford specializations.
4. **Averagedness and firm nonexpansiveness of splitting operators**: for maximally monotone $A, B$, $\beta$-cocoercive $C$ ($\beta > 0$), and $0 < \gamma \le 2\beta$, `davisYinOp A B C γ` and `forwardBackwardOp A C γ` are `2 * β / (4 * β - γ)`-averaged in the extended sense `IsAveragedIoc` (and `IsAveraged` for $\gamma < 2\beta$), while `douglasRachfordOp A B γ` is firmly nonexpansive and $(1/2)$-averaged for all $\gamma > 0$.
5. **Non-vacuity and sharpness witnesses**: separation at $\theta = 1$ via $x \mapsto -x$, critical-stepsize sharpness of Davis–Yin at $\gamma = 2\beta$ and failure above $2\beta$, and a concrete set-valued normal-cone splitting witness where fixed points and zeros are distinct.

**Main declarations**

- Unless prefixed by a root namespace, declarations live in namespace `MonotoneOperator`:
- `IsAveragedIoc`, `isAveragedIoc_def`, `isAveragedIoc_iff`, `isAveragedIoc_of_isAveraged`, `isAveragedIoc_one_iff`, `isAveragedIoc_iff_isAveraged_of_lt_one`, `isAveragedIoc_of_isFirmlyNonexpansive`, `isFirmlyNonexpansive_iff_isAveragedIoc_one_half`, `isAveragedIoc_iff_isCocoercive_id_sub`, `IsAveragedIoc.isCocoercive_id_sub`, `IsAveragedIoc.norm_sub_sq_add_div_le`, `IsAveragedIoc.lipschitzWith_one`, `IsAveragedIoc.isWeaklyDemiclosedAtZero`, `IsAveragedIoc.isStronglyQuasiNonexpansive`, `IsAveragedIoc.lipschitzWith_id_sub`, `IsAveragedIoc.inner_sub_fixedPt_ge`, `IsAveragedIoc.inner_sub_fixedPt_nonneg`
- `resolvent_ofFun_zero`, `davisYinOp`, `davisYinOp_def`, `davisYinOp_apply`, `forwardBackwardOp`, `forwardBackwardOp_def`, `forwardBackwardOp_apply`, `douglasRachfordOp`, `douglasRachfordOp_def`, `douglasRachfordOp_apply`, `davisYinOp_zero_mid`, `davisYinOp_zero_right`, `davisYinOp_zero_mid_right`, `forwardBackwardOp_zero_right`, `douglasRachfordOp_zero_mid`
- `mem_zeroSet_opAdd_of_isFixedPt_davisYinOp`, `exists_isFixedPt_davisYinOp_of_mem_zeroSet_opAdd`, `zeroSet_opAdd_eq_image_fixedPoints_davisYinOp`, `isFixedPt_forwardBackwardOp_iff`, `zeroSet_opAdd_eq_fixedPoints_forwardBackwardOp`, `mem_zeroSet_opAdd_of_isFixedPt_douglasRachfordOp`, `exists_isFixedPt_douglasRachfordOp_of_mem_zeroSet_opAdd`, `zeroSet_opAdd_eq_image_fixedPoints_douglasRachfordOp`
- `isCocoercive_id_sub_davisYinOp`, `isAveragedIoc_davisYinOp`, `isAveraged_davisYinOp_of_lt`, `isAveragedIoc_forwardBackwardOp`, `isAveraged_forwardBackwardOp_of_lt`, `isFirmlyNonexpansive_douglasRachfordOp`, `isAveragedIoc_douglasRachfordOp`
- `isAveragedIoc_neg_id_one`, `not_isAveragedIoc_neg_id_of_lt_one`, `not_isAveraged_neg_id`, `davisYinOp_zero_zero_id_eq`, `davisYinOp_zero_zero_id_two_eq_neg`, `not_isAveragedIoc_davisYinOp_zero_zero_id_two_of_lt_one`, `not_isAveragedIoc_davisYinOp_zero_zero_id_three`, `exists_nontrivial_davisYinOp_and_douglasRachfordOp_witness`

**Literature-linked results**

- *theorem, exact match* — Proves Davis and Yin's averagedness theorem for three-operator splitting, reduction to forward-backward and Douglas–Rachford splittings, and fixed-point characterization of zeros of A + B + C. (4 declarations; Davis & Yin 2017; Bauschke & Combettes 2017)

**Sources**: [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Davis & Yin 2017](https://doi.org/10.1007/s11228-017-0421-z), *A Three-Operator Splitting Scheme and its Optimization Applications*


### Maximal Monotone Extensions and Tseng's Armijo–Goldstein Splitting

`PaperLib.Optimization.MonotoneOperator.TsengArmijo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/TsengArmijo.lean) · 28 public theorems · 5 definitions · 1,184 lines

Flags: 1 formalization caveat

This module develops monotone-operator extension and continuity results together with Tseng's modified forward–backward (forward–backward–forward) splitting algorithm using Armijo–Goldstein backtracking line search, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Maximal monotone extensions and continuity**: Zorn's-lemma extension of any set-monotone operator on a real inner product space to a maximally monotone operator, maximal monotonicity of hemicontinuous single-valued monotone operators, maximal monotonicity of a continuous monotone operator on a closed convex set plus its normal cone, and local boundedness and automatic continuity of single-valued maximally monotone operators in finite dimensions.
- **Tseng's FBF algorithm with Armijo–Goldstein backtracking**: the Armijo–Goldstein backtracking stepsize predicate and exponent, finite termination at every point, the Hilbert-space one-step Fejér-type descent inequality, and full iterate convergence to a zero of $B + \partial f$ on finite-dimensional real inner product spaces.
- **Non-vacuity and sharpness witnesses**: convergence of Armijo–Goldstein FBF on the non-cocoercive planar quarter-turn rotation and non-uniqueness of maximal monotone extensions from a proper closed interval.

**Main definitions**

- `MonotoneOperator.restrictOp`: domain restriction of a single-valued operator to a subset `C`.
- `MonotoneOperator.IsTsengArmijoCond`: Armijo–Goldstein backtracking acceptance condition.
- `MonotoneOperator.tsengArmijoExp`: minimal accepted backtracking exponent (defaulting to `0`).
- `MonotoneOperator.tsengArmijoStepsize`: Armijo–Goldstein backtracking stepsize $\sigma \beta^i$.
- `MonotoneOperator.IsTsengFBFSeq`: Tseng's forward–backward–forward sequence predicate.

**Main results**

- `MonotoneOperator.exists_isMaximalMonotone_extension`, `MonotoneOperator.isMaximalMonotone_ofFun_of_hemicontinuous`, `MonotoneOperator.opAdd_extension_convexNormalCone_eq`, `MonotoneOperator.isMaximalMonotone_opAdd_restrictOp_convexNormalCone`.
- `MonotoneOperator.locallyBounded_of_isMonotoneOperator`, `MonotoneOperator.continuous_of_isMaximalMonotone_ofFun`.
- `MonotoneOperator.exists_tsengArmijoCond`, `MonotoneOperator.tsengFBF_one_step_norm_sq_le`, `MonotoneOperator.tendsto_of_isTsengFBFSeq_armijo`, `MonotoneOperator.tendsto_of_isTsengFBFSeq_armijo_of_isMaximalMonotone`.
- `MonotoneOperator.exists_nontrivial_tsengFBF_armijo_witness`, `MonotoneOperator.exists_two_maximalMonotone_extensions_unitInterval`.

**Literature-linked results**

- *theorem, exact match* — Proves maximal monotone extension and hemicontinuous maximal monotonicity, finite termination of Armijo backtracking under local continuity, and convergence of Tseng's FBF method. (5 declarations; Tseng 2000; Minty 1962; Bauschke & Combettes 2017)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Tseng 2000](https://doi.org/10.1137/s0363012998338806), *A Modified Forward-Backward Splitting Method for Maximal Monotone Mappings*; [Minty 1962](https://doi.org/10.1215/s0012-7094-62-02933-2), *Monotone (nonlinear) operators in Hilbert space*


### Tseng's Forward-Backward-Forward Splitting for Strongly Monotone Variational Inequalities

`PaperLib.Optimization.MonotoneOperator.TsengForwardBackward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/TsengForwardBackward.lean) · 32 public theorems · 7 definitions · 795 lines

Flags: 1 formalization caveat

Tseng's modified forward-backward (forward-backward-forward) splitting method for monotone inclusions $0 \in G(y) + N_C(y)$ and Stampacchia variational inequalities $\mathrm{VI}(C, G)$ on closed convex subsets $C$ of real Hilbert spaces, establishing linear convergence of iterates, projected midpoints, and inclusion residuals together with logarithmic iteration-complexity bounds for relative-error stopping criteria.

**Main declarations**

- Step operators & sequences: `tsengTildeStep`, `tsengStep`, `tsengNormal`, `tsengSeq`, `tsengTildeSeq`, `tsengNormalSeq`, `tsengContractionRate`, `tsengTildeStep_mem`, `tsengNormal_mem_convexNormalCone`, `tsengStep_eq_sub_smul`, `tsengFixedPoint_of_sol`, `tsengSeq_of_sol`, `tsengContractionRate_pos`, `tsengContractionRate_lt_one`.
- One-step & linear convergence: `tsengStep_one_step_ineq`, `tsengStep_norm_sq_le`, `tsengSeq_norm_sq_le`, `tsengTildeSeq_norm_sub_seq_le`, `tsengTildeSeq_norm_sub_sol_le`, `tsengResidual_norm_le`.
- Relative-error termination: `tseng_relative_error_of_factor_le`, `tseng_relative_error_of_log_le`, `tseng_relative_error_ceil`.
- Witnesses: `exists_nontrivial_tseng_contraction_and_relative_error`, `tseng_not_terminate_of_sigmaHat_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves Tseng's linear contraction, normal-cone certificate inclusion, residual bounds, and logarithmic iteration complexity for strongly monotone variational inequalities. (5 declarations; Tseng 2000; Facchinei & Pang 2004)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ryu & Yin 2022](https://doi.org/10.1017/9781009160865), *Large-Scale Convex Optimization*; [Tseng 2000](https://doi.org/10.1137/s0363012998338806), *A Modified Forward-Backward Splitting Method for Maximal Monotone Mappings*


### Positive Self-Adjoint Operator Cones, Vigier Convergence, and Variable-Metric Quasi-Fejér

`PaperLib.Optimization.MonotoneOperator.VariableMetricFejer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/VariableMetricFejer.lean) · 83 public theorems · 15 definitions · 1,476 lines

Flags: 3 formalization caveats

Reusable Hilbert-space variable-metric theory for monotone inclusions and nonsmooth convex optimization (Kato, Combettes 2001, Combettes–Vũ 2013/2014): Loewner order, $\mathcal{P}_\alpha(H)$, Reid's inequality, and Loewner inversion; renormed Hilbert spaces $H_P$, preconditioned resolvents, and variable-metric proximity operators; Vigier's theorem, Combettes–Vũ perturbed strong operator convergence, and variable-metric $\phi$-quasi-Fejér weak convergence; plus nontrivial witnesses.

**Main declarations & source correspondence**

- `\label{def:vmf-loewner-pos-cone}`, `\label{prop:vmf-loewner-cone-calculus}`: `LoewnerLE`, `loewnerLE_def`, `loewnerLE_iff`, `InPosSelfAdjointCone`, `inPosSelfAdjointCone_def`, `inPosSelfAdjointCone_iff`, `piMetricOp`, `piMetricOp_def`, `piMetricOp_apply`, `loewnerLE_refl`, `loewnerLE_trans`, `loewnerLE_antisymm`, `loewnerLE_antisymm_of_isSelfAdjoint`, `LoewnerLE.smul`, `LoewnerLE.add`, `LoewnerLE.prod`, `LoewnerLE.piLp`, `loewnerLE_opNorm_smul_id`, `InPosSelfAdjointCone.smul_id_loewnerLE`, `InPosSelfAdjointCone.mono`, `InPosSelfAdjointCone.inner_symm`, `inPosSelfAdjointCone_id`, `InPosSelfAdjointCone.smul`, `InPosSelfAdjointCone.add`, `InPosSelfAdjointCone.isMetricOperator`, `InPosSelfAdjointCone.le_opNorm`.
- `\label{lem:vmf-reid-inequality}`, `\label{thm:vmf-loewner-inversion}`: `reid_inequality`, `InPosSelfAdjointCone.isUnit`, `posConeInv`, `posConeInv_def`, `posConeInv_smul_id`, `comp_posConeInv`, `posConeInv_comp`, `apply_posConeInv`, `posConeInv_apply_apply`, `isSelfAdjoint_posConeInv`, `posConeInv_posConeInv`, `metricNorm_posConeInv_apply`, `loewnerLE_inv_of_bounds`, `norm_sq_le_opNorm_mul_inner_posConeInv`, `opNorm_posConeInv_le`, `inPosSelfAdjointCone_posConeInv`.
- `\label{def:vmf-renormed-hilbert-prox}`, `\label{thm:vmf-precond-resolvent-renormed}`: `PosSelfAdjointOp`, `PosSelfAdjointOp.inv`, `RenormedHilbert`, `RenormedHilbert.completeSpace`, `isMaximalMonotone_renormed`, `isCocoercive_one_resolvent_renormed`, `isFirmlyNonexpansive_resolvent_renormed`, `lipschitzWith_one_resolvent_renormed`, `isMetricFirmlyNonexpansive_resolvent_image`, `metricNorm_resolvent_image_sub_le`, `resolvent_smul_image_one_eq`, `opInv_opAdd_posConeInv_eq_singleton_resolvent`, `resolvent_image_eq_precondResolvent`, `metricProx`, `metricProx_def`, `metricProjector`, `metricProjector_def`, `eq_metricProx_iff_isMinOn`, `eq_metricProx_iff_mem_subdifferential`, `metricProx_eq_resolvent_posConeInv_subdifferential`, `metricProx_posConeInv_coe_mul_eq_resolvent_subdifferential`, `metricProx_id_eq_proximalOp`, `metricProx_posConeInv_smul_id_eq_proximalOp`.
- `\label{lem:vmf-combettes-scalar-recurrence}`, `\label{thm:vmf-vigier-combettes-vu}`: `combettes_scalar_recurrence`, `vigier_monotone_tendsto`, `vigier_antitone_tendsto`, `exists_posSelfAdjointCone_tendsto_of_loewnerLE_one_add`, `exists_posConeInv_tendsto_of_bounds`.
- `\label{def:vmf-var-metric-quasi-fejer}`, `\label{prop:vmf-var-metric-quasi-fejer-props}`, `\label{thm:vmf-var-metric-opial}`, `\label{prop:vmf-var-metric-witnesses}`: `IsVarMetricQuasiFejer`, `isVarMetricQuasiFejer_def`, `isVarMetricQuasiFejer_iff`, `IsWeakSeqClusterPt`, `isWeakSeqClusterPt_def`, `isWeakSeqClusterPt_iff`, `IsVarMetricQuasiFejer.tendsto_metricNorm`, `IsVarMetricQuasiFejer.isBounded_range`, `IsVarMetricQuasiFejer.exists_mem_tendsto_toWeakSpace_iff_forall_isWeakSeqClusterPt`, `varMetric_witness_convergent`, `varMetric_witness_discontinuous_phi`, `varMetric_witness_cluster_pt_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Proves Combettes and Vũ's variable-metric quasi-Fejér theorems: boundedness, convergence of weighted distances, and weak convergence iff every weak sequential cluster point lies in the target. (4 declarations; Combettes & Vũ 2012; Combettes 2001; Bauschke & Combettes 2017)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; Rudin 1991, *Functional analysis*; [Combettes & Vũ 2012](https://doi.org/10.1016/j.na.2012.09.008), *Variable metric quasi-Fejér monotonicity*; [Combettes 2001](https://doi.org/10.1016/s1570-579x(01)80010-0), *Quasi-Fejérian Analysis of Some Optimization Algorithms*


### Yosida Approximations, Set-Valued Strong Monotonicity, and Resolvent Calculus

`PaperLib.Optimization.MonotoneOperator.Yosida` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MonotoneOperator/Yosida.lean) · 54 public theorems · 5 definitions · 806 lines

Flags: 1 formalization caveat

Set-valued strong monotonicity, Yosida approximations, closedness and convexity of values and zero sets of maximally monotone operators, Moreau inverse-resolvent identities, strong monotonicity versus resolvent cocoercivity and Banach contraction, asymptotic resolvent and Yosida limits as $\gamma \to 0^+$ and $\gamma \to \infty$, quadratically regularized convex indicator subdifferentials, and the Neumann-series resolvent expansion for linear nonexpansive displacements $I - S$ on Banach and Hilbert spaces.

**Main declarations**

- Strong monotonicity & value geometry: `IsSetStronglyMonotone`, `isSetStronglyMonotone_ofFun_iff`, `isSetStronglyMonotone_iff_sub_smul_id`, `IsSetStronglyMonotone.isSetMonotone`, `IsSetStronglyMonotone.opSmul`, `isSetStronglyMonotone_opInv_ofFun_iff`, `IsMaximalMonotone.isClosed_apply`, `IsMaximalMonotone.convex_apply`, `IsMaximalMonotone.isClosed_zeroSet`, `IsMaximalMonotone.convex_zeroSet`, `IsMaximalMonotone.nearestPointProj_apply_mem`, `IsMaximalMonotone.nearestPointProj_zeroSet_mem`.
- Yosida approximation & Moreau identities: `yosidaApprox`, `yosidaApprox_mem_resolvent`, `IsMaximalMonotone.isCocoercive_yosidaApprox`, `IsMaximalMonotone.lipschitzWith_yosidaApprox`, `IsMaximalMonotone.opInv_resolvent_sub_id`, `IsMaximalMonotone.opInv_resolvent_one_sub_id`, `IsMaximalMonotone.resolvent_opInv_eq`, `IsMaximalMonotone.yosidaApprox_opInv_eq`, `resolvent_opInv_ofFun_clm`, `yosidaApprox_opInv_ofFun_clm`.
- Resolvent cocoercivity, contraction & asymptotics: `IsMaximalMonotone.isSetStronglyMonotone_iff_isCocoercive_resolvent`, `IsMaximalMonotone.tfae_isSetStronglyMonotone_resolvent`, `IsMaximalMonotone.contractingWith_resolvent_of_isSetStronglyMonotone`, `IsMaximalMonotone.not_contractingWith_resolvent_of_two_zeros`, `IsMaximalMonotone.tendsto_resolvent_nhdsGT_zero`, `IsMaximalMonotone.tendsto_yosidaApprox_nhdsGT_zero`, `IsMaximalMonotone.tendsto_resolvent_atTop`.
- Quadratic indicator & Neumann displacement resolvent: `indicatorEReal`, `quadIndicator`, `subdifferential_quadIndicator_eq`, `subdifferential_indicatorEReal_eq_convexNormalCone`, `isUnit_one_add_smul_one_sub`, `displacementResolventCLM`, `hasSum_displacementResolventCLM`, `displacementResolventCLM_eq_tsum`, `isMaximalMonotone_ofFun_one_sub`, `resolvent_ofFun_one_sub_eq`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalences between strong monotonicity and resolvent cocoercivity/contraction, together with small-step (γ → 0⁺) and large-step (γ → +∞) limits of resolvents and Yosida approximations. (5 declarations; Brézis 1973; Bauschke & Combettes 2017; Rockafellar 1976)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Brézis 1973](https://doi.org/10.1016/s0304-0208(08)x7125-7), *Opérateurs maximaux monotones et semi-groupes de contractions dans les espaces de Hilbert*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Rockafellar 1976](https://doi.org/10.1137/0314056), *Monotone Operators and the Proximal Point Algorithm*


