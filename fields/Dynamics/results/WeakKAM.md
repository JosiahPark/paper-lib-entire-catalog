# Weak KAM

Area `PaperLib.Dynamics.WeakKAM` of DeepMind's PaperLib: 17 modules, 433 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Calibration` | 47 | Domination, Calibrated Curves, Subsolution Closure, and Critical Value Min-Max |
| `CauchyComparison` | 3 | Evolutive Hamilton–Jacobi Comparison Principle and Cauchy Uniqueness |
| `CauchyProblem` | 4 | Lax–Oleinik Evolutive Viscosity Solution Theorem |
| `ClosedMeasure` | 48 | Closed Measures and Weak Compactness on the Tangent Bundle |
| `Comparison` | 22 | Comparison Principles, Perron's Method, and Mañé's Critical Value |
| `CurveVelocity` | 15 | Curve Velocity, Differentiability, and Calculus on Riemannian Manifolds |
| `Evolutive` | 7 | Evolutive Viscosity Comparison, Weak KAM Equivalence, and Mañé's Variational Principle |
| `EvolutiveViscosity` | 20 | Evolutive Hamilton–Jacobi Viscosity Solutions and Reflection Duality |
| `LagrangianHamiltonian` | 54 | Fiberwise Convex Superlinear Lagrangians and Hamiltonians on Bundles |
| `LaxOleinik` | 40 | Minimal Action Kernel, Tonelli's Theorem, and the Lax–Oleinik Semigroup |
| `Mather` | 19 | Mather Minimizing Measures and the Mather Set |
| `MinimalAction` | 17 | Curve Action, Tonelli Compactness, and Lower Semicontinuity |
| `Peierls` | 22 | Peierls Barrier and Projected Aubry Set |
| `SmoothAction` | 18 | Bundle Tonelli Lagrangians, Lipschitz Minimizers, and Smooth Action Density |
| `SmoothApprox` | 4 | Smooth Approximation of Viscosity Subsolutions |
| `SupLaxOleinik` | 12 | Supremum Lax–Oleinik Semigroup and Negative-Hamiltonian Cauchy Problem |
| `Viscosity` | 81 | Crandall–Lions Viscosity Solutions on Riemannian Manifolds |

### Domination, Calibrated Curves, Subsolution Closure, and Critical Value Min-Max

`PaperLib.Dynamics.WeakKAM.Calibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/Calibration.lean) · 47 public theorems · 4 definitions · 1,330 lines

This module establishes the variational characterization of stationary Hamilton–Jacobi viscosity subsolutions via the domination inequality, introduces finite-interval and backward infinite calibrated curves together with their subinterval restriction and uniform Lipschitz regularity, proves the closed-measure action lower bound for Mañé's variational principle, derives closure of stationary viscosity subsolutions under equi-Lipschitz infima and convex combinations via quadratic coercification, and proves the smooth min-max characterizations of Mañé's critical value.

**Main declarations**

- `Dynamics.IsDominationSubsolution`: continuous functions dominated by `L + c` along every action-admissible curve.
- `Dynamics.IsStationaryHJSubsolution.sub_le_curveAction_add`, `Dynamics.IsStationaryHJSubsolution.sub_le_curveAction_add_of_lipschitzOnWith`, `Dynamics.isStationaryHJSubsolution_fenchelHamiltonian_of_isDominationSubsolution`, `Dynamics.isStationaryHJSubsolution_of_domination`, `Dynamics.isStationaryHJSubsolution_iff_isDominationSubsolution`, `Dynamics.isStationaryHJSubsolution_iff_domination`: equivalence between stationary viscosity subsolutions of `H (x, d_x u) = c` and domination by `L + c` (`L = fenchelLagrangianBundle I H`).
- `Dynamics.IsCalibratedCurveOn`, `Dynamics.IsBackwardCalibratedCurve`: finite-interval and backward infinite `u`-calibrated curves for `L + c`, with subinterval restriction (`Dynamics.IsCalibratedCurveOn.mono`, `Dynamics.IsBackwardCalibratedCurve.on_Icc`) and uniform a.e. velocity and Lipschitz bounds (`Dynamics.exists_calibrated_lipschitzConst`).
- `Dynamics.le_integral_fenchelLagrangian_add_const_of_isClosedMeasure`, `Dynamics.neg_le_integral_fenchelLagrangian_of_isClosedMeasure`: lower bound half of Mañé's variational principle for closed probability measures on `TangentBundle I M`.
- `Dynamics.isStationaryHJSubsolution_sInf_of_lipschitzWith`, `Dynamics.isStationaryHJSubsolution_sInf_set_of_lipschitzWith`, `Dynamics.isStationaryHJSubsolution_sum_of_lipschitzWith`, `Dynamics.isStationaryHJSubsolution_integral_weight_of_lipschitzWith`, `Dynamics.isStationaryHJSubsolution_integral_of_lipschitzWith`, `Dynamics.isStationaryHJSubsolution_sInf_of_superlinear`, `Dynamics.isStationaryHJSubsolution_sum_of_superlinear`, `Dynamics.isStationaryHJSubsolution_integral_of_superlinear`: closure of stationary viscosity subsolutions under equi-Lipschitz (and superlinear) infima, finite convex combinations, and normalized weight / probability integrals.
- `Dynamics.criticalValue_eq_sInf_sSup_contMDiff_top`, `Dynamics.criticalValue_eq_sInf_sSup_contMDiff_one`: `C^∞` and `C¹` min-max characterizations of Mañé's critical value for continuous fiberwise convex superlinear Hamiltonians.

**Literature-linked results**

- *theorem, exact match* — Equivalence between action domination u prec L + c and stationary Hamilton–Jacobi viscosity subsolutions H(x, du) &lt;= c, infimum/convex stability of subsolutions, and Contreras–Iturriaga–Paternain–Paternain smooth min-max formula c(H) = inf_{u in C^infty} max_x H(x, d_x u). (7 declarations; Fathi 1997)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*


### Evolutive Hamilton–Jacobi Comparison Principle and Cauchy Uniqueness

`PaperLib.Dynamics.WeakKAM.CauchyComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/CauchyComparison.lean) · 3 public theorems · 0 definitions · 881 lines

This module proves the Crandall–Lions comparison principle for continuous evolutive viscosity subsolutions and supersolutions of `∂_t w + H (x, d_x w) = 0` on `M × [0, ∞)` for a continuous fiberwise superlinear Hamiltonian on a compact finite-dimensional smooth Riemannian manifold without boundary, and deduces uniqueness of the Cauchy solution given by `Dynamics.manifoldLaxOleinik`.

**Main declarations**

- `Dynamics.evolutive_comparison_of_time_lipschitz`: comparison principle assuming uniform temporal Lipschitz regularity on compact subintervals of `(0, ∞)` for either the subsolution or the supersolution.
- `Dynamics.evolutive_comparison`: unconditional comparison principle when `H` is also fiberwise convex.
- `Dynamics.eq_manifoldLaxOleinik_of_isEvolutiveHJSolution`: uniqueness of continuous evolutive viscosity solutions of `∂_t w + fenchelHamiltonian I L (x, d_x w) = 0` with prescribed initial datum `f`.

**Literature-linked results**

- *theorem, close match* — Comparison principle u &lt;= v for evolutionary Hamilton–Jacobi viscosity subsolutions and supersolutions on compact manifolds and uniqueness of the Lax–Oleinik semigroup solution. (3 declarations; Crandall & Lions 1983)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity solutions of Hamilton-Jacobi equations*


### Lax–Oleinik Evolutive Viscosity Solution Theorem

`PaperLib.Dynamics.WeakKAM.CauchyProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/CauchyProblem.lean) · 4 public theorems · 0 definitions · 625 lines

This module proves uniform temporal Lipschitz regularity of the backward Lax–Oleinik semigroup `Dynamics.manifoldLaxOleinik` on compact subintervals `[t₀, T] ⊂ (0, ∞)` and shows that `(x, t) ↦ manifoldLaxOleinik I L t f x` is an evolutive Crandall–Lions viscosity solution of `∂_t w + fenchelHamiltonian I L (x, d_x w) = 0` on `M × [0, ∞)` with initial datum `f`.

**Main declarations**

- `Dynamics.exists_lipschitzOnWith_manifoldLaxOleinik_time`: uniform temporal Lipschitz regularity of `manifoldLaxOleinik` on compact subintervals of `(0, ∞)`.
- `Dynamics.isEvolutiveHJSubsolution_manifoldLaxOleinik`, `Dynamics.isEvolutiveHJSupersolution_manifoldLaxOleinik`, `Dynamics.isEvolutiveHJSolution_manifoldLaxOleinik`: Lax–Oleinik evolutive viscosity solution theorems for `∂_t w + fenchelHamiltonian I L (x, d_x w) = 0`.

**Literature-linked results**

- *theorem, close match* — Local time-Lipschitz regularity and evolutionary Hamilton–Jacobi viscosity subsolution, supersolution, and solution properties of the manifold Lax–Oleinik semigroup T_t^- u. (4 declarations; Fathi 1997)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*


### Closed Measures and Weak Compactness on the Tangent Bundle

`PaperLib.Dynamics.WeakKAM.ClosedMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/ClosedMeasure.lean) · 48 public theorems · 4 definitions · 1,454 lines

Differential lifts of $C^1$ test functions, Mañé's closed probability measures on the tangent bundle of a Riemannian manifold, uniform and discounted occupational measures along absolutely continuous and Lipschitz curves, and weak-* compactness of occupational measures with uniformly bounded speed as interval length tends to infinity or discount factor tends to zero.

**Main declarations**

- `Dynamics.isCompact_tangentBundle_norm_le`: compactness of the closed velocity-disc bundle over a compact manifold.
- `Dynamics.differentialLift`, `Dynamics.continuous_differentialLift`, `Dynamics.exists_abs_differentialLift_le_mul_norm`, `Dynamics.integrable_differentialLift`: the bundle lift $(x, v) \mapsto d_x\varphi(v)$ of a $C^1$ function, its continuity, linear fiber bound on compact manifolds, and integrability against finite-first-moment measures.
- `Dynamics.IsClosedMeasure`: closed probability measures on `TangentBundle I M`, closedness of zero-velocity Dirac masses, non-closedness of nonzero-velocity Dirac masses, and closure under convex combinations (`Dynamics.IsClosedMeasure.convexComb`).
- `Dynamics.curveOccupationalMeasure`, `Dynamics.integral_curveOccupationalMeasure`, `Dynamics.integral_differentialLift_curveOccupationalMeasure`, `Dynamics.isClosedMeasure_curveOccupationalMeasure`, `Dynamics.support_curveOccupationalMeasure_subset`: occupational probability measures of absolutely continuous curves, integration and Fundamental Theorem of Calculus identities, closedness for closed curves, and velocity/base support bounds for Lipschitz curves.
- `LipschitzOnWith.absolutelyContinuousOnInterval_Iic`, `Dynamics.discountedOccupationalMeasure`, `Dynamics.support_discountedOccupationalMeasure_subset_norm_le`, `Dynamics.support_discountedOccupationalMeasure_subset`, `Dynamics.integrable_norm_discountedOccupationalMeasure`, `Dynamics.integral_discountedOccupationalMeasure_of_continuous`, `Dynamics.integral_differentialLift_discountedOccupationalMeasure`: discounted occupational probability measures on `(-∞, 0]`, velocity/base support bounds, fiber-norm integrability, exponentially weighted integration formulas, and integration-by-parts identities for $C^1$ test functions.
- `Dynamics.isCompact_probabilityMeasure_subset_compact`, `Dynamics.tendsto_integral_of_support_subset_isCompact`, `Dynamics.isClosedMeasure_of_tendsto_of_support_subset_isCompact`, `Dynamics.exists_subseq_tendsto_isClosedMeasure_of_lipschitz`, `Dynamics.isClosedMeasure_of_tendsto_discountedOccupationalMeasure`, `Dynamics.exists_subseq_tendsto_isClosedMeasure_discountedOccupationalMeasure`: weak-* compactness of compactly supported probability measures and closedness/sequential extraction of weak-* cluster points of uniform and discounted occupational measures.

**Literature-linked results**

- *theorem, close match* — Closedness of periodic curve occupational measures, weak-* stability of closed measures on compact velocity balls, and weak-* accumulation of long-time and discounted occupational measures onto closed measures. (5 declarations; Mañé 1996)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Mañé 1996](https://doi.org/10.1088/0951-7715/9/2/002), *Generic properties and problems of minimizing measures of Lagrangian systems*


### Comparison Principles, Perron's Method, and Mañé's Critical Value

`PaperLib.Dynamics.WeakKAM.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/Comparison.lean) · 22 public theorems · 2 definitions · 1,467 lines

Flags: 2 formalization caveats

Crandall–Ishii–Lions comparison principle and uniqueness for discounted Hamilton–Jacobi equations, Perron's construction of viscosity solutions between barriers for general coercive equations, existence and uniqueness of discounted solutions, existence, uniqueness, and dual variational characterizations of Mañé's critical value `criticalValue I H`, and small-discount asymptotics on compact Riemannian manifolds without boundary.

**Main declarations**

- `Dynamics.discounted_comparison`, `Dynamics.eq_of_isManifoldHJViscositySolution_discounted`: Crandall–Ishii–Lions comparison principle and uniqueness for `δ * u + H (x, d_x u) - f x = 0` (`δ > 0`).
- `Dynamics.perronEnvelope`, `Dynamics.isManifoldHJViscositySolution_perronEnvelope`: Perron envelope and construction of continuous viscosity solutions between sub- and supersolution barriers.
- `Dynamics.existsUnique_isManifoldHJViscositySolution_discounted`: existence and uniqueness of discounted viscosity solutions `u_δ` for `δ > 0`.
- `Dynamics.criticalValue`, `Dynamics.exists_subseq_tendstoUniformly_discounted_sub_sInf`, `Dynamics.exists_isStationaryHJSolution_criticalValue`, `Dynamics.criticalValue_eq_of_isStationaryHJSolution`, `Dynamics.criticalValue_le_of_isStationaryHJSubsolution`, `Dynamics.le_criticalValue_of_isStationaryHJSupersolution`, `Dynamics.criticalValue_eq_sInf_subsolution`, `Dynamics.criticalValue_eq_sSup_supersolution`, `Dynamics.criticalValue_le_sSup_contMDiff`, `Dynamics.criticalValue_mono`, `Dynamics.criticalValue_add_const`, `Dynamics.tendsto_mul_discounted_eq_neg_criticalValue`: Mañé's critical value, its dual characterizations, monotonicity/shift properties, subsequence convergence of minimum-normalized discounted solutions, and uniform convergence `δ • u_δ → -c(H)` as `δ → 0+`.
- `Dynamics.witness_circle_criticalValue`: concrete non-vacuity witness on the unit circle.

**Literature-linked results**

- *theorem, close match* — Comparison principle and Perron existence-uniqueness theorem for the strictly monotone discounted Hamilton–Jacobi equation lambda u + H(x, du) = 0 on compact manifolds. (4 declarations; Crandall, Ishii & Lions 1992)
- *theorem, close match* — Vanishing-discount ergodic limit lambda u_lambda -> -c(H) and Arzelà–Ascoli construction of a global stationary critical Hamilton–Jacobi viscosity solution H(x, du) = c(H) (Fathi weak KAM existence theorem). (5 declarations; Davini, Fathi, Iturriaga & Zavidovique 2016)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Davini, Fathi, Iturriaga & Zavidovique 2016](https://doi.org/10.1007/s00222-016-0648-6), *Convergence of the solutions of the discounted Hamilton-Jacobi equation*


### Curve Velocity, Differentiability, and Calculus on Riemannian Manifolds

`PaperLib.Dynamics.WeakKAM.CurveVelocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/CurveVelocity.lean) · 15 public theorems · 0 definitions · 732 lines

Chart-Lipschitz estimates, almost-everywhere differentiability, Borel/strong measurability of velocity lifts, $L^1$ speed bounds via total variation and Lipschitz constants, and the Fundamental Theorem of Calculus along absolutely continuous and piecewise absolutely continuous curves on smooth Riemannian manifolds.

**Main declarations**

- `Dynamics.exists_lipschitzOnWith_extChartAt`, `Dynamics.exists_lipschitzOnWith_extChartAt_symm`: local Lipschitz bridges for extended charts and their inverses.
- `AbsolutelyContinuousOnInterval.ae_mdifferentiableAt`, `AbsolutelyContinuousOnInterval.aestronglyMeasurable_curveVelocityLift`: almost-everywhere manifold differentiability and measurability of the velocity lift to the tangent bundle.
- `AbsolutelyContinuousOnInterval.intervalIntegrable_norm_curveVelocity`, `AbsolutelyContinuousOnInterval.integral_norm_curveVelocity_le_eVariationOn`, `LipschitzOnWith.ae_norm_curveVelocity_le`: interval integrability of Riemannian speed, comparison with total variation, and essential speed bounds for Lipschitz curves.
- `ContMDiff.lipschitz_of_compact`, `AbsolutelyContinuousOnInterval.intervalIntegrable_mfderiv_curveVelocity`, `AbsolutelyContinuousOnInterval.integral_mfderiv_curveVelocity_eq_sub`: global Lipschitzness of $C^1$ functions on compact Riemannian manifolds and the Fundamental Theorem of Calculus along absolutely continuous curves.
- `Dynamics.absolutelyContinuousOnInterval_piecewise`: concatenation of adjacent absolutely continuous curves matching at the junction.

**Literature-linked results**

- *theorem, close match* — Almost-everywhere manifold differentiability, Bochner measurability and integrability of tangent curve velocity, chain-rule integrability for C^1 functions, and piecewise gluing of absolutely continuous manifold curves. (6 declarations; Sorrentino 2015)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*


### Evolutive Viscosity Comparison, Weak KAM Equivalence, and Mañé's Variational Principle

`PaperLib.Dynamics.WeakKAM.Evolutive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/Evolutive.lean) · 7 public theorems · 0 definitions · 1,448 lines

This module connects the backward Lax–Oleinik semigroup `Dynamics.manifoldLaxOleinik` to Crandall–Lions viscosity solutions of the stationary Hamilton–Jacobi equation `H (x, d_x u) = c`, proving the evolutive comparison principle for viscosity supersolutions, Fathi's Weak KAM–viscosity equivalence and existence of backward infinite calibrated curves, and Mañé's variational principle minimizing the Fenchel Lagrangian action over closed probability measures on `TangentBundle I M`.

**Main declarations**

- `Dynamics.manifoldLaxOleinik_add_le_of_isStationaryHJSupersolution`: evolutive comparison `manifoldLaxOleinik I L T u x + c * T ≤ u x` for stationary viscosity supersolutions.
- `Dynamics.isStationaryHJSolution_iff_manifoldLaxOleinik`: Fathi's equivalence between stationary viscosity solutions of `H (x, d_x u) = c` and Lax–Oleinik invariance `manifoldLaxOleinik I L t u x + c * t = u x` for all `t ≥ 0`.
- `Dynamics.criticalValue_eq_of_manifoldLaxOleinik_add_eq`: uniqueness of the Lax–Oleinik ergodic constant on nonempty compact manifolds.
- `Dynamics.isStationaryHJSolution_iff_exists_isBackwardCalibratedCurve`: characterization of critical stationary viscosity solutions via stationary subsolutions and backward infinite calibrated curves.
- `Dynamics.exists_isClosedMeasure_integral_fenchelLagrangian_eq_neg_criticalValue`, `Dynamics.sInf_integral_fenchelLagrangian_eq_neg_criticalValue`: Mañé's variational principle for the critical value over closed measures.
- `Dynamics.witness_circle_evolutive`: concrete non-vacuity witness on the unit circle.

**Literature-linked results**

- *theorem, exact match* — Fathi weak KAM theorem: u solves H(x, du) = c in the viscosity sense on a compact manifold iff T_t^- u + c t = u for all t > 0 (uniquely forcing c = c(H)), iff every point admits a global backward-calibrated curve. (4 declarations; Fathi 1997)
- *theorem, exact match* — Mañé–Mather variational duality equating -c(H) with the infimum (attained by a minimizing closed measure) of int_{TM} L d mu over all closed probability measures. (2 declarations; Mañé 1996)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*; [Mañé 1996](https://doi.org/10.1088/0951-7715/9/2/002), *Generic properties and problems of minimizing measures of Lagrangian systems*


### Evolutive Hamilton–Jacobi Viscosity Solutions and Reflection Duality

`PaperLib.Dynamics.WeakKAM.EvolutiveViscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/EvolutiveViscosity.lean) · 20 public theorems · 5 definitions · 560 lines

Crandall–Lions viscosity subsolutions, supersolutions, and solutions on `M × (0, ∞)` and `M × [0, ∞)` for the evolutive first-order Hamilton–Jacobi equation `∂_t w + H (x, d_x w) = 0`, together with fiberwise velocity/momentum reflection, sign-negation duality for `∂_t w - H = 0`, and equivalence with global open-cylinder $C^1$ touching test functions.

**Main declarations**

- `Dynamics.IsEvolutiveHJSubsolution`, `Dynamics.IsEvolutiveHJSupersolution`, `Dynamics.IsEvolutiveHJSolution`: Crandall–Lions evolutive viscosity predicates on `M × (0, ∞)` and `M × [0, ∞)`.
- `Dynamics.reverseLagrangian`, `Dynamics.reverseHamiltonian`: fiberwise velocity and momentum reflection on tangent and cotangent bundles.
- `Dynamics.fenchelHamiltonian_reverseLagrangian`, `Dynamics.fenchelLagrangianBundle_reverseHamiltonian`: Fenchel duality under fiberwise reflection.
- `Dynamics.isEvolutiveHJSupersolution_iff_neg`, `Dynamics.isEvolutiveHJSubsolution_neg_iff`, `Dynamics.isEvolutiveHJSolution_neg_iff`: sign-negation duality between `∂_t w + H = 0` and `∂_t (-w) - H(x, -d_x(-w)) = 0`.
- `Dynamics.isEvolutiveHJSubsolution_iff_global_touch`, `Dynamics.isEvolutiveHJSupersolution_iff_global_touch`: equivalence between local-extremum and global open-cylinder touching test functions on `M × (0, ∞)`.

**Literature-linked results**

- *theorem, close match* — Fenchel duality equivariance under velocity/momentum reversal and equivalence between local and global C^1 touching test criteria for evolutionary Hamilton–Jacobi viscosity subsolutions and supersolutions. (4 declarations; Crandall & Lions 1983)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity solutions of Hamilton-Jacobi equations*


### Fiberwise Convex Superlinear Lagrangians and Hamiltonians on Bundles

`PaperLib.Dynamics.WeakKAM.LagrangianHamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/LagrangianHamiltonian.lean) · 54 public theorems · 7 definitions · 1,070 lines

Flags: 2 formalization caveats

This module develops continuous fiberwise convex superlinear Lagrangians on `TangentBundle I M` and Hamiltonians on `CotangentBundle I M` over a finite-dimensional Riemannian manifold `M`, together with their Fenchel conjugates, Young–Fenchel duality, continuity, preservation of convexity and superlinearity, Fenchel–Moreau biconjugation via Hahn–Banach epigraph separation, and sublevel coercivity bounds.

**Main declarations**

- `Dynamics.IsFiberConvexLagrangian`, `Dynamics.IsFiberSuperlinearLagrangian`, `Dynamics.IsFiberConvexHamiltonian`, `Dynamics.IsFiberSuperlinearHamiltonian`: fiberwise convexity and uniform superlinearity predicates with affine lower-bound characterizations.
- `Dynamics.fenchelHamiltonian`, `Dynamics.fenchelLagrangianBundle`: fiberwise Legendre–Fenchel conjugates between `TangentBundle I M` and `CotangentBundle I M`.
- `Dynamics.apply_le_fenchelHamiltonian_add`, `Dynamics.apply_le_fenchelLagrangianBundle_add`, `Dynamics.exists_eq_add_fenchelHamiltonian`, `Dynamics.exists_eq_add_fenchelLagrangianBundle`: Young–Fenchel inequalities and coercive fiber attainment.
- `Dynamics.continuous_fenchelHamiltonian`, `Dynamics.continuous_fenchelLagrangianBundle`, `Dynamics.isFiberConvexHamiltonian_fenchelHamiltonian`, `Dynamics.isFiberSuperlinearHamiltonian_fenchelHamiltonian`, `Dynamics.isFiberConvexLagrangian_fenchelLagrangianBundle`, `Dynamics.isFiberSuperlinearLagrangian_fenchelLagrangianBundle`: continuity and preservation.
- `Dynamics.fenchelLagrangianBundle_fenchelHamiltonian`, `Dynamics.fenchelHamiltonian_fenchelLagrangianBundle`: Fenchel–Moreau biconjugation.
- `Dynamics.coercivityBound`, `Dynamics.bddAbove_norm_setOf_le`, `Dynamics.norm_le_coercivityBound`: sublevel coercivity bounds on `CotangentBundle I M`.

**Literature-linked results**

- *theorem, close match* — Preservation of fiber convexity, continuity, and superlinearity under Fenchel conjugation on TM and T*M, Fenchel–Moreau involutivity L** = L and H** = H, and compactness of Hamiltonian sublevel sets on compact manifolds. (6 declarations; Rockafellar 1970)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*


### Minimal Action Kernel, Tonelli's Theorem, and the Lax–Oleinik Semigroup

`PaperLib.Dynamics.WeakKAM.LaxOleinik` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/LaxOleinik.lean) · 40 public theorems · 3 definitions · 1,447 lines

Flags: 3 formalization caveats

Develops `Dynamics.minimalAction`, Tonelli's existence theorem and uniform $L^1$ speed bound on compact smooth Riemannian manifolds without boundary, min-plus convolution and uniform Lipschitz regularity, and the backward and forward Lax–Oleinik semigroups `Dynamics.manifoldLaxOleinik` and `Dynamics.forwardManifoldLaxOleinik` (semigroup law, monotonicity, constant equivariance, non-expansiveness, equi-Lipschitz regularization, and joint continuity on `[0, ∞) × M`).

**Main declarations**

- `Dynamics.minimalAction`: minimal action `h_t(x, y)` over action-admissible curves on `[0, t]`.
- `Dynamics.exists_minimizer_minimalAction`, `Dynamics.exists_integral_norm_curveVelocity_le_of_minimizer`: Tonelli existence & speed bound.
- `Dynamics.minimalAction_add`, `Dynamics.exists_minimalAction_add_eq`, `Dynamics.minimalAction_add_le`: min-plus convolution identity and attainment.
- `Dynamics.exists_lipschitzWith_minimalAction`, `Dynamics.continuousOn_minimalAction`: uniform Lipschitz regularity on `[t₀, T] × M × M` and joint continuity on `(0, ∞) × M × M`.
- `Dynamics.manifoldLaxOleinik`, `Dynamics.forwardManifoldLaxOleinik`: backward and forward Lax–Oleinik operators `T_t^- u` and `T_t^+ u`.
- `Dynamics.exists_minimizer_manifoldLaxOleinik`, `Dynamics.manifoldLaxOleinik_add`, `Dynamics.manifoldLaxOleinik_mono`, `Dynamics.manifoldLaxOleinik_add_const`, `Dynamics.abs_manifoldLaxOleinik_sub_le`, `Dynamics.exists_lipschitzWith_manifoldLaxOleinik`, `Dynamics.continuousOn_manifoldLaxOleinik`: attainment, semigroup, order/metric, and continuity.

**Literature-linked results**

- *theorem, close match* — Tonelli direct-method existence of absolutely continuous action minimizers for h_t(x, y), dynamic-programming subadditivity h_{s+t}(x, z) &lt;= h_s(x, y) + h_t(y, z), and space-time Lipschitz regularity. (4 declarations; Mather 1991)
- *theorem, exact match* — Non-expansiveness in sup-norm, minimizer attainment, and uniform spatial Lipschitz regularization of the manifold Lax–Oleinik semigroup T_t^- u. (4 declarations; Fathi 1997)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*


### Mather Minimizing Measures and the Mather Set

`PaperLib.Dynamics.WeakKAM.Mather` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/Mather.lean) · 19 public theorems · 4 definitions · 939 lines

Develops Mather minimizing measures `Dynamics.IsMatherMeasure`, the Mather set `Dynamics.matherSet`, and the projected Mather set `Dynamics.projectedMatherSet` on compact finite-dimensional smooth Riemannian manifolds without boundary, establishing existence, uniform compact velocity support, weak-* compactness, and inclusion in the projected Aubry set `Dynamics.projectedAubrySet`.

**Main declarations**

- `Dynamics.IsMatherMeasure`, `Dynamics.matherMeasures`, `Dynamics.matherSet`, `Dynamics.projectedMatherSet`: Mather minimizing measures, Mather set, and projected Mather set.
- `Dynamics.matherMeasures_nonempty`, `Dynamics.exists_support_subset_norm_le_of_isMatherMeasure`, `Dynamics.exists_matherSet_subset_norm_le`, `Dynamics.isCompact_matherSet`, `Dynamics.isCompact_projectedMatherSet`, `Dynamics.isCompact_matherMeasures`, `Dynamics.support_map_proj_subset_projectedAubrySet`, `Dynamics.projectedMatherSet_subset_projectedAubrySet`: existence, uniform velocity support, weak-* compactness, and inclusion in the projected Aubry set.
- `Dynamics.witness_circle_peierls_mather`: non-vacuity and non-tautology witness on `S¹`.

**Literature-linked results**

- *theorem, close match* — Nonemptiness and weak-* compactness of the set of Mather measures, uniform velocity-norm bound and compactness of the Mather set, and inclusion of the projected Mather set inside the projected Aubry set. (5 declarations; Mañé 1996)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Bangert 1988](https://doi.org/10.1007/978-3-322-96656-8_1), *Mather sets for twist maps and geodesics on tori*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*; [Mañé 1996](https://doi.org/10.1088/0951-7715/9/2/002), *Generic properties and problems of minimizing measures of Lagrangian systems*


### Curve Action, Tonelli Compactness, and Lower Semicontinuity

`PaperLib.Dynamics.WeakKAM.MinimalAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/MinimalAction.lean) · 17 public theorems · 2 definitions · 1,477 lines

Flags: 1 formalization caveat

Curve action, finite-action admissibility guards against totalized Bochner integrals, endpoint distance bounds via integrated speed, and pure-`C⁰` Tonelli compactness and lower semicontinuity on compact smooth Riemannian manifolds. The minimal action kernel and Lax–Oleinik semigroup built on these foundations are developed in `PaperLib.Dynamics.WeakKAM.LaxOleinik`.

**Main declarations**

- `Dynamics.curveAction`: action integral `∫ t in a..b, L (curveVelocityLift I γ t)` of a curve.
- `Dynamics.IsActionAdmissibleOn`: admissibility guard combining `AbsolutelyContinuousOnInterval` with `IntervalIntegrable` of the Lagrangian along the velocity lift.
- `Dynamics.dist_le_integral_norm_curveVelocity`: endpoint distance bounded by integrated speed.
- `Dynamics.exists_tendstoUniformlyOn_of_curveAction_le`, `Dynamics.isActionAdmissibleOn_and_curveAction_le_of_tendstoUniformlyOn`: pure-`C⁰` Tonelli compactness and action lower semicontinuity.

**Literature-linked results**

- *theorem, close match* — Piecewise additivity and time-translation invariance of the Lagrangian action, superlinear velocity-L^1 coercivity, Arzelà–Ascoli uniform sublevel precompactness, and Tonelli uniform-convergence lower semicontinuity. (5 declarations; Mather 1991)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*


### Peierls Barrier and Projected Aubry Set

`PaperLib.Dynamics.WeakKAM.Peierls` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/Peierls.lean) · 22 public theorems · 2 definitions · 780 lines

Flags: 1 formalization caveat

Develops the Peierls barrier `Dynamics.peierlsBarrier`, its uniform Lipschitz, triangle, and viscosity properties, the projected Aubry set `Dynamics.projectedAubrySet`, and the Aubry uniqueness / comparison principle at Mañé's critical value on compact finite-dimensional smooth Riemannian manifolds without boundary.

**Main declarations**

- `Dynamics.peierlsBarrier`, `Dynamics.projectedAubrySet`: Peierls barrier and projected Aubry set.
- `Dynamics.exists_lipschitzWith_minimalAction_ge_one`, `Dynamics.exists_abs_minimalAction_add_criticalValue_le`, `Dynamics.isBoundedUnder_ge_minimalAction_add_criticalValue`, `Dynamics.isCoboundedUnder_ge_minimalAction_add_criticalValue`: uniform Lipschitzness, two-sided bounds for $t \ge 1$, and finiteness guards on the defining `liminf`.
- `Dynamics.peierlsBarrier_lipschitzWith_fst`, `Dynamics.peierlsBarrier_lipschitzWith_snd`, `Dynamics.peierlsBarrier_lipschitzWith`, `Dynamics.continuous_peierlsBarrier`, `Dynamics.peierlsBarrier_triangle`, `Dynamics.peierlsBarrier_self_nonneg`, `Dynamics.sub_le_peierlsBarrier_of_isStationaryHJSubsolution`, `Dynamics.isStationaryHJSolution_peierlsBarrier`, `Dynamics.isStationaryHJSubsolution_neg_peierlsBarrier`: analytic and viscosity properties.
- `Dynamics.mem_projectedAubrySet_of_tendsto_isBackwardCalibratedCurve`, `Dynamics.projectedAubrySet_nonempty`, `Dynamics.isClosed_projectedAubrySet`, `Dynamics.isCompact_projectedAubrySet`, `Dynamics.le_of_le_on_projectedAubrySet`: $\alpha$-limit points, non-emptiness, compactness, and the Aubry uniqueness / comparison principle.

**Literature-linked results**

- *theorem, exact match* — Joint Lipschitz continuity, triangle inequality, domination u(y) - u(x) &lt;= h(x, y) for critical subsolutions, stationary weak KAM solution property of y |-> h(x, y), nonemptiness and compactness of the projected Aubry set, and uniqueness comparison from the projected Aubry set. (7 declarations; Fathi 1997)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Mañé 1997](https://doi.org/10.1007/bf01233389), *Lagrangian flows: The dynamics of globally minimizing orbits*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*


### Bundle Tonelli Lagrangians, Lipschitz Minimizers, and Smooth Action Density

`PaperLib.Dynamics.WeakKAM.SmoothAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/SmoothAction.lean) · 18 public theorems · 2 definitions · 1,398 lines

This module develops classical $C^2$ Tonelli Lagrangians on `TangentBundle I M`, Lipschitz regularity of action-minimizing curves for `Dynamics.minimalAction`, and coincidence of minimal action with the infimum of `Dynamics.curveAction` over $C^1$ curves on `[0, t]` and globally $C^\infty$ curves on compact finite-dimensional smooth Riemannian manifolds without boundary, proved under standard Lean axioms.

**Main declarations**

- `Dynamics.IsBundleTonelliLagrangian`, `Dynamics.isBundleTonelliLagrangian_def`, `Dynamics.isBundleTonelliLagrangian_iff`: $C^2$ Lagrangians on `TangentBundle I M` that are fiberwise superlinear and have positive-definite vertical Hessian on every tangent fiber.
- `Dynamics.IsBundleTonelliLagrangian.contDiff_fiber`, `Dynamics.IsBundleTonelliLagrangian.strictConvexOn_fiber`, `Dynamics.IsBundleTonelliLagrangian.isFiberConvex`, `Dynamics.isBundleTonelliLagrangian_kinetic`, `Dynamics.not_isBundleTonelliLagrangian_zero`: vertical $C^2$ regularity, strict fiberwise convexity, fiberwise convexity, and positive/negative kinetic and zero witnesses.
- `Dynamics.lipschitz_of_minimizer_minimalAction`, `Dynamics.exists_lipschitz_minimizer_minimalAction`: every action minimizer of `Dynamics.minimalAction` on a compact smooth Riemannian manifold without boundary has essentially bounded speed and is Lipschitz on `Icc 0 t`.
- `Dynamics.isActionAdmissibleOn_of_contMDiffOn`, `Dynamics.minimalAction_eq_sInf_contMDiff`, `Dynamics.minimalAction_eq_sInf_contMDiffOn`: admissibility of $C^1$ curves on compact intervals and density of $C^\infty$ and $C^1$ curves in `Dynamics.minimalAction`.
- `Dynamics.witness_circle_smoothAction`, `Dynamics.not_isBundleTonelliLagrangian_quartic_real`: concrete non-vacuity and sharpness witnesses on the unit circle and the real line.

**Literature-linked results**

- *theorem, exact match* — Strict fiber convexity of Tonelli Lagrangians, Tonelli–Weierstrass Lipschitz regularity of minimal-action extremals (avoiding the Lavrentiev phenomenon), and equality of the minimal action infimum over AC curves with the infimum over C^infty curves. (6 declarations; Mather 1991)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*


### Smooth Approximation of Viscosity Subsolutions

`PaperLib.Dynamics.WeakKAM.SmoothApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/SmoothApprox.lean) · 4 public theorems · 0 definitions · 1,177 lines

Local Euclidean mollification of Lipschitz functions with Fréchet-derivative integral representations, pointwise differentiability inequalities for Crandall–Lions viscosity subsolutions, and global smooth approximation of stationary viscosity subsolutions on compact Riemannian manifolds without boundary via partition-of-unity gluing and Jensen's inequality.

**Main declarations**

- `Dynamics.le_zero_of_isManifoldHJViscositySubsolution_of_hasMFDerivAt`, `Dynamics.le_of_isStationaryHJSubsolution_of_hasMFDerivAt`: viscosity subsolution differential inequality at any point of manifold Fréchet differentiability.
- `Dynamics.fderiv_normed_convolution_eq_integral`: Fréchet derivative of the convolution of a globally Lipschitz function with a normalized smooth bump as a Bochner integral.
- `Dynamics.exists_contMDiff_approx_of_isStationaryHJSubsolution`: global $C^\infty$ uniform approximation of continuous stationary viscosity subsolutions with $\varepsilon$-approximate subsolution inequality on compact smooth Riemannian manifolds without boundary.

**Literature-linked results**

- *theorem, close match* — Pointwise inequality H(x, d_x u) &lt;= c at differentiability points of viscosity subsolutions and smooth chart-mollification approximation producing C^infty subsolutions at level c + epsilon on compact manifolds. (3 declarations; Bernard 2007)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bernard 2007](https://doi.org/10.1016/j.ansens.2007.01.004), *Existence of C1,1 critical sub-solutions of the Hamilton–Jacobi equation on compact manifolds*


### Supremum Lax–Oleinik Semigroup and Negative-Hamiltonian Cauchy Problem

`PaperLib.Dynamics.WeakKAM.SupLaxOleinik` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/SupLaxOleinik.lean) · 12 public theorems · 1 definitions · 425 lines

Flags: 1 formalization caveat

This module defines the forward/supremum Lax–Oleinik semigroup `Dynamics.manifoldSupLaxOleinik` for a Lagrangian `L : TangentBundle I M → ℝ`, establishes its exact time-reversal duality with `Dynamics.manifoldLaxOleinik` for `Dynamics.reverseLagrangian I L`, proves the semigroup property, deduces existence and uniqueness of evolutive Crandall–Lions viscosity solutions for the negative-Hamiltonian Cauchy problem `∂_t w - fenchelHamiltonian I L (x, d_x w) = 0`, and supplies a non-vacuity and sharpness witness on the unit circle.

**Main declarations**

- `Dynamics.manifoldSupLaxOleinik`, `Dynamics.manifoldSupLaxOleinik_def`, `Dynamics.manifoldSupLaxOleinik_of_nonpos`, `Dynamics.manifoldSupLaxOleinik_zero`, `Dynamics.manifoldSupLaxOleinik_of_pos`: supremum Lax–Oleinik semigroup `(T_t^+ f)(x)`.
- `Dynamics.minimalAction_reverseLagrangian`, `Dynamics.manifoldSupLaxOleinik_eq_neg_manifoldLaxOleinik`, `Dynamics.manifoldSupLaxOleinik_add`: time-reversal symmetry of minimal action, duality with `manifoldLaxOleinik`, and semigroup property on bounded-above data.
- `Dynamics.isEvolutiveHJSubsolution_manifoldSupLaxOleinik`, `Dynamics.isEvolutiveHJSupersolution_manifoldSupLaxOleinik`, `Dynamics.isEvolutiveHJSolution_manifoldSupLaxOleinik`, `Dynamics.eq_manifoldSupLaxOleinik_of_isEvolutiveHJSolution`: existence and uniqueness of evolutive viscosity solutions for `∂_t w - fenchelHamiltonian I L (x, d_x w) = 0`.
- `Dynamics.witness_circle_cauchyProblem`: concrete non-vacuity and sharpness witness on the unit circle.

**Literature-linked results**

- *theorem, exact match* — Time-reversal duality h_t^{L_rev}(x, y) = h_t^L(y, x), involution T_t^+ f = -T_t^-(-f), and unique evolutionary viscosity solution property of T_t^+ f for the reversed Hamilton–Jacobi equation -d_t U + H(x, -d_x U) = 0. (4 declarations; Fathi 1997)

**Sources**: [Sorrentino 2015](https://doi.org/10.1515/9781400866618), *Action-minimizing Methods in Hamiltonian Dynamics: An Introduction to Aubry-Mather Theory*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*


### Crandall–Lions Viscosity Solutions on Riemannian Manifolds

`PaperLib.Dynamics.WeakKAM.Viscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/WeakKAM/Viscosity.lean) · 81 public theorems · 10 definitions · 1,470 lines

Crandall–Lions viscosity solutions, subsolutions, and supersolutions for general first-order Hamilton–Jacobi equations `G (x, d_x u, u x) = 0` and stationary equations `H (x, d_x u) = c` on smooth Riemannian manifolds without boundary.

**Main declarations**

- `Dynamics.IsManifoldHJViscositySubsolution`, `Dynamics.IsManifoldHJViscositySupersolution`, `Dynamics.IsManifoldHJViscositySolution`: Crandall–Lions viscosity predicates for `G : CotangentBundle I M × ℝ → ℝ`.
- `Dynamics.IsStationaryHJSubsolution`, `Dynamics.IsStationaryHJSupersolution`, `Dynamics.IsStationaryHJSolution`: stationary specializations for `H : CotangentBundle I M → ℝ`.
- `Dynamics.coordNormSq`, `Dynamics.chartQuad_contMDiffAt_and_mfderiv_zero`, `Dynamics.exists_pos_forall_sphere_le_coordNormSq`, `Dynamics.exists_compact_chart_ball`, `Dynamics.continuousAt_comp_mk_mfderiv`, `Dynamics.mk_mfderiv_eq_of_sub_eq_const`, `Dynamics.image_ball_mem_nhds`: reusable chart test-function and neighborhood helpers.
- `Dynamics.lipschitzWith_of_isStationaryHJSubsolution`, `Dynamics.lipschitzWith_coercivityBound_of_isStationaryHJSubsolution`: Lipschitz regularity of stationary subsolutions on compact connected Riemannian manifolds.
- `Dynamics.IsManifoldHJViscositySubsolution.of_tendstoUniformly`, `Dynamics.IsManifoldHJViscositySupersolution.of_tendstoUniformly`, `Dynamics.IsManifoldHJViscositySolution.of_tendstoUniformly`, `Dynamics.isManifoldHJViscositySolution_of_tendstoUniformly_on_compacts`, `Dynamics.isStationaryHJSolution_of_tendstoUniformly`: uniform-limit stability.
- `Dynamics.isManifoldHJViscositySubsolution_sSup`, `Dynamics.isManifoldHJViscositySupersolution_sInf`, `Dynamics.isStationaryHJSubsolution_sSup`, `Dynamics.isStationaryHJSupersolution_sInf`: envelope stability.

**Literature-linked results**

- *theorem, exact match* — Equivalence of viscosity and classical satisfaction for C^1 functions, automatic Lipschitz continuity of stationary viscosity subsolutions under Hamiltonian coercivity, stability under locally uniform convergence, and Perron stability under suprema of subsolutions and infima of supersolutions. (9 declarations; Crandall & Lions 1983)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity solutions of Hamilton-Jacobi equations*


