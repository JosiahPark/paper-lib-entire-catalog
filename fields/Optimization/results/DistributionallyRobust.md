# Distributionally Robust

Area `PaperLib.Optimization.DistributionallyRobust` of DeepMind's PaperLib: 4 modules, 88 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaussianBuresQuadratic` | 21 | Gelbrich–Bures Covariance Ambiguity Balls, Frobenius Bounds, and Quadratic Strong Duality |
| `KullbackLeiblerAmbiguity` | 27 | Discrete Kullback–Leibler Ambiguity Sets and Exponential Perspective Duality |
| `PolyhedralTailRisk` | 11 | Worst-Case CVaR Duality under Compact Polyhedral 1-Wasserstein Ambiguity Balls |
| `WassersteinTailRisk` | 29 | Worst-Case CVaR Duality Foundations under 1-Wasserstein Ambiguity Balls |

### Gelbrich–Bures Covariance Ambiguity Balls, Frobenius Bounds, and Quadratic Strong Duality

`PaperLib.Optimization.DistributionallyRobust.GaussianBuresQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DistributionallyRobust/GaussianBuresQuadratic.lean) · 21 public theorems · 5 definitions · 1,175 lines

Reusable distributionally robust optimization infrastructure over Gelbrich–Bures covariance and mean–covariance ambiguity balls on finite-dimensional Euclidean space `EuclideanSpace ℝ ι`:

1. **Bures–Frobenius upper bound (Masarotto–Panaretos–Zemel 2019, Proposition 3)**: `Matrix.gaussianWassersteinSq_le_frobenius_norm_sq` and `Matrix.sqrt_gaussianWassersteinSq_le_frobenius`, showing `TauCeti.gaussianWassersteinSq 0 0 S₁ S₂ ≤ ‖CFC.sqrt S₁ - CFC.sqrt S₂‖_F ^ 2` for arbitrary positive-semidefinite matrices `S₁, S₂`, together with the `W_2` distance bound.
2. **Gelbrich covariance and mean–covariance ambiguity balls**: `ChanceConstrained.gelbrichCovBall S rho` and `ChanceConstrained.gelbrichMeanCovAmbiguitySet m S rho`, monotonicity in `rho`, self-membership, Frobenius covariance-factor containment, trace-boundedness of `gelbrichCovBall`, and exact mean–covariance compression for quadratic expectations `∫ x, ⟪Q.toEuclideanLin x, x⟫_ℝ ∂ν = (Q * TauCeti.covMatrix ν).trace`.
3. **Gelbrich quadratic expectation strong duality (Nguyen–Kuhn–Esfahani 2021, Theorem 6)**: for any symmetric matrix `Q`, nominal positive-definite covariance `S`, radius `rho > 0`, and threshold `tau : ℝ`, exact equivalence between `(∀ ν ∈ gelbrichMeanCovAmbiguitySet 0 S rho, ∫ x, ⟪Q.toEuclideanLin x, x⟫_ℝ ∂ν ≤ tau)` and the semidefinite feasibility system `∃ gam ≥ 0, ∃ Z, Z.PosSemidef ∧ (fromBlocks (gam • 1 - Q) (gam • CFC.sqrt S) ... Z).PosSemidef` with `gam * (rho ^ 2 - S.trace) + Z.trace ≤ tau`, proved via conic Slater strong duality (`ProperCone.HasPrimalSlater.exists_isDualOptimal_of_bot_lt_primalOptVal`).
4. **Non-vacuity and sharpness witnesses (`Fin 2`)**: strict vs exact Bures–Frobenius comparison and positive/negative Gelbrich quadratic duality witnesses.

**Main declarations**

- `Matrix.gaussianWassersteinSq_mul_transpose_le_frobenius`, `Matrix.gaussianWassersteinSq_le_frobenius_norm_sq`, `Matrix.sqrt_gaussianWassersteinSq_le_frobenius`, `MeasureTheory.wassersteinEDist_toReal_le_frobenius_sqrt`.
- `ChanceConstrained.gelbrichCovBall`, `ChanceConstrained.gelbrichMeanCovAmbiguitySet`, `ChanceConstrained.self_mem_gelbrichCovBall`, `ChanceConstrained.multivariateGaussian_mem_gelbrichMeanCovAmbiguitySet`, `ChanceConstrained.mul_transpose_mem_gelbrichCovBall_of_frobenius_le`, `ChanceConstrained.trace_le_of_mem_gelbrichCovBall`, `ChanceConstrained.forall_gelbrichMeanCovAmbiguitySet_quad_le_iff_gelbrichCovBall`.
- `ChanceConstrained.forall_gelbrichCovBall_trace_mul_le_iff_exists_lmi`, `ChanceConstrained.forall_gelbrichMeanCovAmbiguitySet_quad_le_iff_exists_lmi`, `ChanceConstrained.forall_gelbrichMeanCovAmbiguitySet_inv_quad_le_iff_exists_schur_lmi`.
- `ChanceConstrained.bures_frobenius_strict_and_tight_fin_two`, `ChanceConstrained.gelbrich_quadratic_duality_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DistributionallyRobust.GaussianBuresQuadratic (Gelbrich–Bures Covariance Ambiguity Balls, Frobenius Bounds, and Quadratic Strong Duality). (15 declarations; Masarotto, Panaretos & Zemel 2018; Mohajerin Esfahani & Kuhn 2015; Delage & Ye 2010)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DistributionallyRobust.GaussianBuresQuadratic (Gelbrich–Bures Covariance Ambiguity Balls, Frobenius Bounds, and Quadratic Strong Duality). (6 declarations; Masarotto, Panaretos & Zemel 2018; Mohajerin Esfahani & Kuhn 2015; Delage & Ye 2010)

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Masarotto, Panaretos & Zemel 2018](https://doi.org/10.1007/s13171-018-0130-1), *Procrustes Metrics on Covariance Operators and Optimal Transportation of Gaussian Processes*; [Delage & Ye 2010](https://doi.org/10.1287/opre.1090.0741), *Distributionally Robust Optimization Under Moment Uncertainty with Application to Data-Driven Problems*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*


### Discrete Kullback–Leibler Ambiguity Sets and Exponential Perspective Duality

`PaperLib.Optimization.DistributionallyRobust.KullbackLeiblerAmbiguity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DistributionallyRobust/KullbackLeiblerAmbiguity.lean) · 27 public theorems · 5 definitions · 1,149 lines

Flags: 1 formalization caveat

Reusable distributionally robust optimization theory for discrete forward Kullback–Leibler (KL) ambiguity sets on finite scenario spaces `κ` and the one-dimensional exponential perspective function `(x, y) ↦ x * exp (y / x - 1)`:

1. **Discrete forward-KL ambiguity set**: `Optimization.discreteKLBall`, `Optimization.discreteKLBall_def`, `Optimization.mem_discreteKLBall_iff`, `Optimization.self_mem_discreteKLBall`, `Optimization.nonempty_discreteKLBall`, `Optimization.convex_discreteKLBall`, `Optimization.isCompact_discreteKLBall`, `Optimization.discreteKLBall_mono`, `Optimization.single_mem_discreteKLBall_iff`, `Optimization.discreteKLBall_unique`, and `Optimization.pushforward_mem_discreteKLBall`.
2. **Exponential perspective function & Hessian convexity**: `Optimization.expPerspective`, `Optimization.expPerspective_def`, `Optimization.expPerspective_of_pos`, `Optimization.expPerspective_zero`, `Optimization.expPerspective_of_nonpos`, `Optimization.expPerspective_nonneg`, `Optimization.expPerspective_eq_realPerspective`, `Optimization.strictMonoOn_expPerspective_right`, `Optimization.monotone_expPerspective_right`, `Optimization.convexOn_expPerspective`, and `Optimization.expPerspective_hessian_quadForm_nonneg`.
3. **KL-ball worst-case expectation duality**: `Optimization.klDualObj`, `Optimization.klDualObj_def`, `Optimization.klDualObj_of_pos`, `Optimization.sum_mul_le_klDualObj`, `Optimization.sum_mul_le_klDualObj_of_nonneg`, `Optimization.exists_klDualObj_eq_of_lt_maxRadius`, `Optimization.exists_klDualObj_closure_eq_of_pos`, and `Optimization.klDualObj_sInf_eq_sSup`.

**Main declarations**

- `Optimization.discreteKLBall`, `Optimization.discreteKLBall_def`, `Optimization.mem_discreteKLBall_iff`, `Optimization.self_mem_discreteKLBall`, `Optimization.nonempty_discreteKLBall`, `Optimization.convex_discreteKLBall`, `Optimization.isCompact_discreteKLBall`, `Optimization.discreteKLBall_mono`, `Optimization.single_mem_discreteKLBall_iff`, `Optimization.discreteKLBall_unique`, `Optimization.pushforward_mem_discreteKLBall`.
- `Optimization.expPerspective`, `Optimization.expPerspective_def`, `Optimization.expPerspective_of_pos`, `Optimization.expPerspective_zero`, `Optimization.expPerspective_of_nonpos`, `Optimization.expPerspective_nonneg`, `Optimization.expPerspective_eq_realPerspective`, `Optimization.strictMonoOn_expPerspective_right`, `Optimization.monotone_expPerspective_right`, `Optimization.convexOn_expPerspective`, `Optimization.expPerspective_hessian_quadForm_nonneg`.
- `Optimization.klDualObj`, `Optimization.klDualObj_def`, `Optimization.klDualObj_of_pos`, `Optimization.sum_mul_le_klDualObj`, `Optimization.sum_mul_le_klDualObj_of_nonneg`, `Optimization.exists_klDualObj_eq_of_lt_maxRadius`, `Optimization.exists_klDualObj_closure_eq_of_pos`, `Optimization.klDualObj_sInf_eq_sSup`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DistributionallyRobust.KullbackLeiblerAmbiguity (Discrete Kullback–Leibler Ambiguity Sets and Exponential Perspective Duality). (15 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Wiesemann, Kühn & Sim 2014)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DistributionallyRobust.KullbackLeiblerAmbiguity (Discrete Kullback–Leibler Ambiguity Sets and Exponential Perspective Duality). (12 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Wiesemann, Kühn & Sim 2014)

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Wiesemann, Kühn & Sim 2014](https://doi.org/10.1287/opre.2014.1314), *Distributionally Robust Convex Optimization*


### Worst-Case CVaR Duality under Compact Polyhedral 1-Wasserstein Ambiguity Balls

`PaperLib.Optimization.DistributionallyRobust.PolyhedralTailRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DistributionallyRobust/PolyhedralTailRisk.lean) · 11 public theorems · 1 definitions · 975 lines

Reusable theory completing `PaperLib.Optimization.DistributionallyRobust.WassersteinTailRisk` with compact-polyhedral 1-Wasserstein worst-case Conditional Value-at-Risk ($\mathrm{CVaR}$) duality and concrete `Fin 2` positive and negative witnesses:

1. **Compact-polyhedron 1-Wasserstein worst-case CVaR duality**: `ChanceConstrained.convex_empiricalWassersteinBall`, `ChanceConstrained.exists_shared_cvar_threshold_polyhedron`, `ChanceConstrained.exists_kantorovich_beta_compact`, `ChanceConstrained.sion_farkas_polyhedron_dual`, and `ChanceConstrained.isDRCVaRFeasible_polyhedron_iff_exists_dual`.
2. **Concrete nontrivial witnesses**: positive and negative witnesses on `PiLp 2 (Fin 2 → ℝ)` and `PiLp 1 (Fin 2 → ℝ)` for both unbounded and compact-box ambiguity balls.

**Main declarations**

- `ChanceConstrained.convex_empiricalWassersteinBall`, `ChanceConstrained.exists_shared_cvar_threshold_polyhedron`, `ChanceConstrained.exists_kantorovich_beta_compact`, `ChanceConstrained.sion_farkas_polyhedron_dual`, `ChanceConstrained.isDRCVaRFeasible_polyhedron_iff_exists_dual`.
- `ChanceConstrained.isDRCVaRFeasible_univ_fin2_witness`, `ChanceConstrained.not_isDRCVaRFeasible_univ_fin2_witness`, `ChanceConstrained.unitBoxMatrix`, `ChanceConstrained.isDRCVaRFeasible_box_fin2_witness`, `ChanceConstrained.not_isDRCVaRFeasible_box_fin2_witness`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DistributionallyRobust.PolyhedralTailRisk (Worst-Case CVaR Duality under Compact Polyhedral 1-Wasserstein Ambiguity Balls). (11 declarations; Mohajerin Esfahani & Kuhn 2015; Zhu & Fukushima 2009; Wiesemann, Kühn & Sim 2014)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Wiesemann, Kühn & Sim 2014](https://doi.org/10.1287/opre.2014.1314), *Distributionally Robust Convex Optimization*


### Worst-Case CVaR Duality Foundations under 1-Wasserstein Ambiguity Balls

`PaperLib.Optimization.DistributionallyRobust.WassersteinTailRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DistributionallyRobust/WassersteinTailRisk.lean) · 29 public theorems · 3 definitions · 957 lines

Flags: 1 formalization caveat

Reusable foundations for distributionally robust Conditional Value-at-Risk ($\mathrm{CVaR}$) constraints under 1-Wasserstein ambiguity balls:

1. **Shifted Rockafellar–Uryasev CVaR and Nemirovski–Shapiro approximation**: `ChanceConstrained.cvarShiftObj`, bridge to `ProbabilityTheory.rockafellarUryasevObj` and `ProbabilityTheory.rvExpectedShortfall`, `ChanceConstrained.IsMeasureCVaRFeasible`, `ChanceConstrained.IsDRCVaRFeasible`, and Nemirovski–Shapiro conservative approximation to `ChanceConstrained.IsMeasureJCCFeasible` and `ChanceConstrained.IsDRJCCFeasible`.
2. **Empirical Wasserstein ball finite-moment bridge and `PiLp` dual-norm attainment**: `ChanceConstrained.hasFiniteMoment_of_mem_empiricalWassersteinBall`, `ChanceConstrained.mem_empiricalWassersteinBall_iff_hasFiniteMoment`, `ChanceConstrained.integrable_of_lipschitzWith_of_mem_empiricalWassersteinBall`, `ChanceConstrained.exists_piLp_norm_le_one_dotProduct_eq`, and `ChanceConstrained.isGreatest_dotProduct_closedBall_piLp`.
3. **Unbounded-support 1-Wasserstein worst-case CVaR duality**: `ChanceConstrained.isDRCVaRFeasible_univ_iff_exists_slack`.

**Main declarations**

- `ChanceConstrained.cvarShiftObj`, `ChanceConstrained.cvarShiftObj_eq_rockafellarUryasevObj`, `ChanceConstrained.isLeast_range_cvarShiftObj`, `ChanceConstrained.IsMeasureCVaRFeasible`, `ChanceConstrained.IsDRCVaRFeasible`, `ChanceConstrained.measureJCC_real_of_isMeasureCVaRFeasible`, `ChanceConstrained.isMeasureJCCFeasible_fin_one_of_isMeasureCVaRFeasible`, `ChanceConstrained.drjcc_real_of_isDRCVaRFeasible`, `ChanceConstrained.isDRJCCFeasible_fin_one_of_isDRCVaRFeasible`.
- `ChanceConstrained.hasFiniteMoment_of_mem_empiricalWassersteinBall`, `ChanceConstrained.mem_empiricalWassersteinBall_iff_hasFiniteMoment`, `ChanceConstrained.integrable_of_lipschitzWith_of_mem_empiricalWassersteinBall`, `ChanceConstrained.exists_piLp_norm_le_one_dotProduct_eq`, `ChanceConstrained.isGreatest_dotProduct_closedBall_piLp`.
- `ChanceConstrained.isDRCVaRFeasible_univ_iff_exists_slack`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DistributionallyRobust.WassersteinTailRisk (Worst-Case CVaR Duality Foundations under 1-Wasserstein Ambiguity Balls). (15 declarations; Mohajerin Esfahani & Kuhn 2015; Zhu & Fukushima 2009; Wiesemann, Kühn & Sim 2014)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DistributionallyRobust.WassersteinTailRisk (Worst-Case CVaR Duality Foundations under 1-Wasserstein Ambiguity Balls). (14 declarations; Mohajerin Esfahani & Kuhn 2015; Zhu & Fukushima 2009; Wiesemann, Kühn & Sim 2014)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Wiesemann, Kühn & Sim 2014](https://doi.org/10.1287/opre.2014.1314), *Distributionally Robust Convex Optimization*


