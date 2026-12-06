# Wasserstein DRO

Area `PaperLib.Optimization.WassersteinDRO` of DeepMind's PaperLib: 17 modules, 355 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 25 | Optimal Transport Ambiguity Balls, Pareto Tails, and Nearest-Neighbor Selection |
| `BorelDuality` | 33 | Strong Duality for General Borel-Center Wasserstein Ambiguity Balls |
| `ConcaveDuality` | 12 | Slater Duality and Concave Wasserstein Distributionally Robust Duality |
| `DualNorm` | 11 | Coordinate Dot-Product Functionals and Dual Norm Isometry |
| `Duality` | 18 | Finite-Dimensional Strong Duality for Wasserstein Ambiguity Balls |
| `LinearPushforward` | 36 | Linear Pushforward and Orthomonotone Projection for Translation-Invariant Ambiguity Sets |
| `Polyhedral` | 17 | Polyhedral Support Reformulation and LP Duality for 1-Wasserstein DRO |
| `QuadraticDuality` | 7 | Strong 2-Wasserstein Duality and Discrete Worst-Case Attainment |
| `QuadraticDualityExt` | 21 | Finite-Dimensional Strong Duality for Type-2 Wasserstein Ambiguity Balls |
| `QuadraticForm` | 27 | Quadratic-Bilinear Forms, Moment Inheritance, and Orthogonal PSD Diagonalizations |
| `QuadraticInnerSup` | 16 | Closed-Form Penalized Inner Suprema for Quadratic-Bilinear Forms |
| `QuadraticWeakDuality` | 9 | Weak 2-Wasserstein Duality for Quadratic-Bilinear Forms |
| `Sinkhorn` | 41 | General-Prior Sinkhorn Distance and Ambiguity Ball Correspondences |
| `SinkhornDuality` | 30 | Strong Lagrangian Duality and Zero-Temperature Limit for Sinkhorn DRO |
| `TransportDuality` | 24 | General-Cost Optimal Transport Strong Duality and Power-Law Wasserstein Duality |
| `VariationRegularization` | 12 | Wasserstein Variation Regularization: Lipschitz and Smooth Gradient Bounds |
| `WeakCompactness` | 16 | Weak Compactness, Tightness, and Convexity of Wasserstein Ambiguity Balls |

### Optimal Transport Ambiguity Balls, Pareto Tails, and Nearest-Neighbor Selection

`PaperLib.Optimization.WassersteinDRO.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/Basic.lean) · 25 public theorems · 3 definitions · 554 lines

Reusable infrastructure for general-cost optimal transport distributionally robust optimization (OT-DRO):

1. **General-cost optimal transport ambiguity balls**: `Optimization.transportAmbiguityBall` built on `TauCeti.transportCost`, with radius/support/cost monotonicity, self-membership under vanishing diagonal cost, and exact bridges to `ChanceConstrained.wassersteinAmbiguityBall 1` and finite power-order `p`-Wasserstein balls (`0 < p < ∞`).
2. **Diameter worst-case robust optimization limit**: when the radius `ε` bounds the transport cost across `S ×ˢ S`, every Dirac measure in `S` lies in the ambiguity ball and worst-case suprema/infima over `transportAmbiguityBall` reduce to classical robust extrema over `S`.
3. **One-dimensional Pareto-type tail decay**: `Optimization.realPowerCost` and exact characterizations of shifted Dirac mass `(1 - α) • δ_0 + α • δ_x` and Markov tail bounds `Q.real {y | q ≤ |y|} ≤ ε * q⁻¹ ^ p` from `transportAmbiguityBall`.
4. **Deterministic nearest-neighbor subset selection**: `Optimization.nearestSubset` on finite linearly ordered index types with exact cardinality `min k (Fintype.card ι)` and score separation between selected and unselected indices.
5. **Non-vacuity and sharpness witnesses**: nontrivial witnesses on `ℝ` and `Fin 4` for diameter worst-case attainment, exact Pareto tail saturation vs overshoot, and sorted subset selection.

**Main declarations**

- `Optimization.transportAmbiguityBall`, `Optimization.transportAmbiguityBall_def`, `Optimization.mem_transportAmbiguityBall_iff`, `Optimization.transportAmbiguityBall_mono_radius`, `Optimization.transportAmbiguityBall_mono_support`, `Optimization.transportAmbiguityBall_anti_cost`, `Optimization.self_mem_transportAmbiguityBall`, `Optimization.transportAmbiguityBall_edist_eq_wassersteinAmbiguityBall`, `Optimization.transportAmbiguityBall_edist_rpow_eq_wassersteinAmbiguityBall`.
- `Optimization.dirac_mem_transportAmbiguityBall_of_diam_le`, `Optimization.sSup_integral_transportAmbiguityBall_eq_of_diam_le`, `Optimization.sInf_integral_transportAmbiguityBall_eq_of_diam_le`.
- `Optimization.realPowerCost`, `Optimization.realPowerCost_def`, `Optimization.realPowerCost_apply`, `Optimization.measurable_realPowerCost`, `Optimization.twoPointShift_mem_transportAmbiguityBall_realPowerCost_iff`, `Optimization.le_mul_inv_rpow_of_twoPointShift_mem`, `Optimization.measureReal_abs_ge_le_mul_inv_rpow`, `Optimization.measureReal_ge_le_mul_inv_rpow`.
- `Optimization.nearestSubset`, `Optimization.nearestSubset_def`, `Optimization.card_nearestSubset`, `Optimization.score_le_of_mem_of_notMem_nearestSubset`, `Optimization.nearestSubset_nonempty`.
- `Optimization.diam_limit_interval_witness`, `Optimization.pareto_tail_saturation_and_overshoot_witness`, `Optimization.nearestSubset_fin4_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.Basic` covering general-cost optimal transport ambiguity balls, Pareto heavy-tail integrability counterexamples, and empirical nearest-neighbor transport bounds. (25 declarations; Mohajerin Esfahani & Kuhn 2015; Blanchet & Murthy 2019; Gao & Kleywegt 2023)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Peyré & Cuturi 2019](https://doi.org/10.1561/9781680835519), *Computational Optimal Transport*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*


### Strong Duality for General Borel-Center Wasserstein Ambiguity Balls

`PaperLib.Optimization.WassersteinDRO.BorelDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/BorelDuality.lean) · 33 public theorems · 6 definitions · 996 lines

Duality theory for worst-case expectations over quadratic (`p = 2`) Wasserstein ambiguity balls around a finite-second-moment Borel probability measure `P₀` on a Polish metric space (Gao–Kleywegt, *Math. Oper. Res.* 48(2), 603–655, 2023): extended Lebesgue expectation (`Optimization.extendedIntegral`), finite-moment Wasserstein balls (`Optimization.wassersteinMomentBall`), Lusin universal measurability of the quadratic infimal regularization (`Optimization.wassersteinMoreauEnv`), general Borel-center weak and strong duality with dual attainment and growth-threshold finiteness, and linear/cubic witnesses on `ℝ`.

**Main declarations**

- `Optimization.extendedIntegral`, `Optimization.extendedIntegral_def`, `Optimization.extendedIntegral_zero`, `Optimization.extendedIntegral_dirac`, `Optimization.extendedIntegral_congr_ae`, `Optimization.extendedIntegral_mono_ae`, `Optimization.extendedIntegral_coe_eq_integral`.
- `Optimization.wassersteinMomentBall`, `Optimization.wassersteinMomentBall_def`, `Optimization.mem_wassersteinMomentBall_iff`, `Optimization.wassersteinMomentBall_mono_radius`, `Optimization.self_mem_wassersteinMomentBall`, `Optimization.wassersteinMomentBall_eq_wassersteinAmbiguityBall`, `Optimization.wassersteinMomentBall_zero_eq_singleton`.
- `Optimization.wassersteinMoreauEnv`, `Optimization.wassersteinMoreauEnv_def`, `Optimization.wassersteinMoreauEnv_apply`, `Optimization.wassersteinMoreauEnv_le_neg`, `Optimization.wassersteinMoreauEnv_ne_top`, `Optimization.wassersteinMoreauEnv_eq_iInf_norm`, `Optimization.analyticSet_setOf_wassersteinMoreauEnv_lt`, `Optimization.nullMeasurable_wassersteinMoreauEnv`, `Optimization.lintegral_toENNReal_wassersteinMoreauEnv_ne_top`, `Optimization.extendedIntegral_wassersteinMoreauEnv_le_neg_integral`, `Optimization.extendedIntegral_wassersteinMoreauEnv_ne_top`, `Optimization.bot_lt_extendedIntegral_wassersteinMoreauEnv_iff`, `Optimization.extendedIntegral_wassersteinMoreauEnv_eq_integral_toReal`.
- `Optimization.extendedIntegral_le_sub_wassersteinMoreauEnv`, `Optimization.iSup_extendedIntegral_wassersteinMomentBall_two_le_iInf`, `Optimization.exists_isLeast_dual_wassersteinMomentBall_two_of_lt_top`, `Optimization.sSup_extendedIntegral_wassersteinMomentBall_two_eq_iInf`, `Optimization.iInf_coe_lt_top_iff_exists_bot_lt`, `Optimization.ne_bot_and_ne_top_of_sInf_lt_top`, `Optimization.sSup_integral_wassersteinMomentBall_two_eq_sInf`, `Optimization.borel_duality_linear_real_witness`, `Optimization.borel_duality_cubic_blowup_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.BorelDuality` covering strong Lagrangian duality for worst-case expectations over quadratic Wasserstein ambiguity balls centered at general Borel probability measures on Polish spaces. (33 declarations; Gao & Kleywegt 2023; Blanchet & Murthy 2019)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*


### Slater Duality and Concave Wasserstein Distributionally Robust Duality

`PaperLib.Optimization.WassersteinDRO.ConcaveDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/ConcaveDuality.lean) · 12 public theorems · 1 definitions · 1,222 lines

Flags: 1 formalization caveat

Reusable convex-analytic duality theorems supporting finite-max concave 1-Wasserstein distributionally robust optimization (Mohajerin Esfahani–Kuhn, *Data-driven distributionally robust optimization using the Wasserstein metric*, Theorem 4.2) and Lagrangian strong duality under Slater's condition without primal attainment:

1. **Convex Slater strong duality with dual attainment**: for a convex program over a convex domain `C` in an arbitrary real module (without assuming primal attainment or finite dimension), strict feasibility (`∃ x₀ ∈ C, ∀ j, g j x₀ < 0`) and finite infimum yield nonnegative Lagrange multipliers `ν : Fin k → ℝ` attaining strong duality, together with concave maximization and single-constraint specializations.
2. **Affine minorants and linear growth for concave continuous functions**: every proper lower-semicontinuous convex extended-real function on a normed space admits a continuous affine minorant; consequently every concave function continuous on a nonempty closed convex subset `Ξ` has a linear upper bound `g x ≤ C₁ + C₂ * ‖x‖` on `Ξ`.
3. **Norm-regularized inner Fenchel–Rockafellar supremum duality**: exact equivalence with dual attainment for the inner worst-case concave subproblem `sup_{ξ ∈ Ξ} (l ξ - lam * ‖e.symm ξ - e.symm ζ‖) ≤ s` via Fenchel–Rockafellar duality and the conjugate of a shifted norm.
4. **Finite-max concave 1-Wasserstein DRO duality (Esfahani–Kuhn Theorem 4.2)**: exact feasibility equivalence for positive Wasserstein radius `0 < δ`, together with optimal-value strong duality `sSup = concaveWassersteinDualVal` across all `0 ≤ δ` (without lower semicontinuity for `0 < δ`, and via Fenchel–Moreau affine minorants at `δ = 0`).
5. **Non-degenerate witnesses**: a convex quadratic Slater witness on `ℝ × ℝ` paired with a Slater-failure counterexample, and a two-piece finite-max concave 1-Wasserstein DRO witness on `[0, 2] ⊆ ℝ` separating `δ = 1 / 2` from `δ = 0`.

**Main declarations**

- `Optimization.exists_lagrangeMultiplier_of_slater_inf`, `Optimization.exists_lagrangeMultiplier_of_slater_sup`, `Optimization.exists_lagrangeMultiplier_single_sup`.
- `Optimization.exists_affine_le_of_convex_lsc`, `Optimization.exists_linearGrowth_of_concaveOn_continuousOn`.
- `Optimization.sup_concave_sub_norm_le_iff_exists_dual`.
- `Optimization.concaveWassersteinDualVal`, `Optimization.concaveWassersteinDualVal_def`, `Optimization.esfahani_kuhn_concave_duality_le_iff`, `Optimization.esfahani_kuhn_concave_duality_eq_of_pos`, `Optimization.esfahani_kuhn_concave_duality_eq`.
- `Optimization.slater_duality_quadratic_witness`, `Optimization.esfahani_kuhn_concave_duality_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.ConcaveDuality` covering Slater convex duality without primal attainment and finite-dimensional dual reformulations for finite-max concave 1-Wasserstein distributionally robust optimization. (12 declarations; Mohajerin Esfahani & Kuhn 2015; Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019](https://doi.org/10.1287/educ.2019.0198), *Wasserstein Distributionally Robust Optimization: Theory and Applications in Machine Learning*


### Coordinate Dot-Product Functionals and Dual Norm Isometry

`PaperLib.Optimization.WassersteinDRO.DualNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/DualNorm.lean) · 11 public theorems · 2 definitions · 287 lines

Continuous linear functionals induced by coordinate identifications `e : E ≃ₗ[ℝ] (d → ℝ)` on arbitrary finite-dimensional real normed spaces `E`, together with the isometric dual-norm identification `(PiLp p (fun _ : d ↦ ℝ))^* ≅ PiLp q (fun _ : d ↦ ℝ)` for conjugate exponents `[p.HolderConjugate q]`:

1. **General finite-dimensional coordinate functionals**: `Optimization.coordDotFunctional` with surjectivity onto `StrongDual ℝ E` (`eq_coordDotFunctional`), linearity in coefficient vectors, and automatic `SecondCountableTopology E` from finite dimensionality.
2. **Isometric dual norm formula on `PiLp p`**: `Optimization.piLpDotFunctional`, `eq_piLpDotFunctional`, `norm_piLpDotFunctional_eq` (`‖piLpDotFunctional p a‖ = ‖WithLp.toLp q a‖` across `p = 1`, `p = ∞`, and `1 < p < ∞`), and `exists_vec_eq_and_norm_strongDual_eq`.

**Main declarations**

- `Optimization.coordDotFunctional`, `Optimization.coordDotFunctional_def`, `Optimization.coordDotFunctional_apply`, `Optimization.coordDotFunctional_neg_eq`, `Optimization.coordDotFunctional_sub_eq`, `Optimization.eq_coordDotFunctional`.
- `Optimization.piLpDotFunctional`, `Optimization.piLpDotFunctional_def`, `Optimization.piLpDotFunctional_apply`, `Optimization.piLpDotFunctional_sub_eq`, `Optimization.eq_piLpDotFunctional`, `Optimization.norm_piLpDotFunctional_eq`, `Optimization.exists_vec_eq_and_norm_strongDual_eq`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.DualNorm` covering coordinate dot-product linear functionals on finite-dimensional real normed spaces and Hölder-conjugate dual-norm isometries on l_p spaces. (11 declarations; Mohajerin Esfahani & Kuhn 2015; Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019](https://doi.org/10.1287/educ.2019.0198), *Wasserstein Distributionally Robust Optimization: Theory and Applications in Machine Learning*


### Finite-Dimensional Strong Duality for Wasserstein Ambiguity Balls

`PaperLib.Optimization.WassersteinDRO.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/Duality.lean) · 18 public theorems · 2 definitions · 983 lines

Reusable duality theory for the worst-case expectation problem over a 1-Wasserstein ambiguity ball centered at a finitely weighted empirical distribution `P₀ = MeasureTheory.finiteProbMeasure ξHat w` (Mohajerin Esfahani–Kuhn, *Data-driven distributionally robust optimization using the Wasserstein metric*, Theorem 4.2):

1. **Moment and linear-growth integrability**: probability measures inside `ChanceConstrained.wassersteinAmbiguityBall 1 S P₀ ε` inherit finite first moments from `P₀`, making any measurable function `f` of linear growth on `S` integrable throughout the ambiguity ball and making the worst-case primal supremum bounded above.
2. **One-dimensional Wasserstein Lagrangian dual objective and weak duality**: `Optimization.wassersteinDualObj` with unconditional pointwise and inf–sup weak duality for all radii `0 ≤ ε`, together with triangle-inequality equivalence ensuring boundedness of all sample suprema `ξ ↦ f ξ - lam * ‖ξ - ξHat i‖` on `S` once any single sample index is bounded above.
3. **Strong duality and dual attainment (`0 < ε` and `0 ≤ ε` Lipschitz)**: convex separation in `EuclideanSpace ℝ (Fin 2)` yields dual attainment `lam★ ≥ 0` and zero duality gap for arbitrary measurable linear-growth losses when `0 < ε`, and globally Lipschitz losses for all `0 ≤ ε` (covering zero-radius collapse as well).
4. **Non-vacuity and sharpness witnesses**: concrete `[Nontrivial]` witnesses on `ℝ` and `PiLp 1 (Fin 2 → ℝ)` exhibiting exact dual attainment at `lam★ = 1`, zero-radius collapse, and duality-gap separation when nonnegativity or radius conditions fail.

**Main declarations**

- `Optimization.wassersteinDualObj`, `Optimization.wassersteinDualObj_def`, `Optimization.wassersteinDualObj_apply`.
- `Optimization.hasFiniteMoment_one_of_mem_wassersteinAmbiguityBall`, `Optimization.integrable_of_mem_wassersteinAmbiguityBall_of_linearGrowth`, `Optimization.bddAbove_sub_mul_norm_of_exists`, `Optimization.bddAbove_integral_wassersteinAmbiguityBall_of_linearGrowth`.
- `Optimization.integral_le_wassersteinDualObj`, `Optimization.sSup_integral_le_sInf_wassersteinDualObj`.
- `Optimization.exists_isLeast_wassersteinDualObj_of_pos_of_bddAbove`, `Optimization.exists_isLeast_wassersteinDualObj_of_pos`, `Optimization.sSup_integral_wassersteinAmbiguityBall_eq_sInf`, `Optimization.sInf_integral_wassersteinAmbiguityBall_eq_sSup`, `Optimization.exists_isLeast_wassersteinDualObj_of_lipschitz`, `Optimization.sSup_integral_wassersteinAmbiguityBall_eq_sInf_of_lipschitz`, `Optimization.sInf_integral_wassersteinAmbiguityBall_eq_sSup_of_lipschitz`.
- `Optimization.wasserstein_duality_real_witness`, `Optimization.wasserstein_duality_zero_radius_lipschitz_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.Duality` covering finite-dimensional Lagrangian strong duality for worst-case expectations over empirical 1-Wasserstein ambiguity balls. (18 declarations; Mohajerin Esfahani & Kuhn 2015; Gao & Kleywegt 2023)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*


### Linear Pushforward and Orthomonotone Projection for Translation-Invariant Ambiguity Sets

`PaperLib.Optimization.WassersteinDRO.LinearPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/LinearPushforward.lean) · 36 public theorems · 5 definitions · 1,300 lines

Flags: 1 formalization caveat

Reusable transport theory for linear pushforwards and Moore–Penrose preimage lifts of translation-invariant optimal-transport ambiguity sets on finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι` (Kuhn–Esfahani–Nguyen–Shafieezadeh-Abadeh, *Wasserstein distributionally robust optimization: theory and applications in machine learning*, Proposition 3.4 / Section 3):

1. **Orthomonotonicity**: `Optimization.IsOrthomonotone` on `EuclideanSpace ℝ ι → ℝ` (`0 ≤ c 0` and `c x₁ ≤ c (x₁ + x₂)` whenever `inner ℝ x₁ x₂ = 0`), nonnegativity, orthomonotonicity of the Euclidean norm `‖·‖`, and orthogonal projection inequality `c ((A.pinv * A).toEuclideanLin z) ≤ c z` via the Moore–Penrose Hermitian projection `A.pinv * A`.
2. **Translation-invariant transport discrepancies and ambiguity balls**: `Optimization.translationTransportEDist c p Q P := TauCeti.transportCost (fun z ↦ ENNReal.ofReal (c (z.1 - z.2)) ^ p) Q P ^ (1 / p)` (coinciding with `TauCeti.wassersteinEDist` when `c = norm` and `0 < p`), together with `Optimization.translationAmbiguityBall`, `Optimization.translationAmbiguityBallUniv`, and `Optimization.translationAmbiguityBallMemLpTwo`, monotonicity/antitonicity APIs, and exact shift equivariance under `Measure.map (b + ·)`.
3. **Linear pushforward equality and operator-norm bounds**:
- Universal outer inclusion: `A_\# \mathbb{B}_{\varepsilon, p}^{c, \mathcal{S}}(P) \subseteq \mathbb{B}_{\varepsilon, p}^{c \circ A^\dagger, \mathcal{S}'}(A_\# P)` for orthomonotone measurable `c` and `0 < p` (both on `Univ` and on `MemLp id 2`), proved via the pushforward coupling along `A × A` and `Optimization.IsOrthomonotone.pinv_mul_le`.
- Exact equality for surjective `A` (`Function.Injective A.vecMul`, equivalently `A.rank = Fintype.card κ`) and orthomonotone lower semicontinuous `c`, both on `Univ` and on `MemLp id 2`, proved via optimal coupling attainment on the Polish Borel space `EuclideanSpace ℝ κ`, standard Borel gluing (`MeasureTheory.Measure.exists_glue_of_standardBorel_right`), and the Moore–Penrose preimage lift `(y, y', x) ↦ x + A.pinv (y - A x)`.
- Operator-norm comparison: `‖A‖`-scaled Euclidean Wasserstein ball inclusion `translationAmbiguityBallUniv (norm ∘ A.pinv.toEuclideanLin)` into `translationAmbiguityBallUniv norm` (and on `MemLp id 2`) when `Function.Injective A.vecMul`, together with `‖A‖`-Lipschitz pushforward contraction without rank assumptions.
4. **Non-vacuity and sharpness witnesses**: active `Fin 2 → Fin 1` orthogonal-projection equality witness for `A = !![1, 0]`, strict inclusion counterexample for non-orthomonotone `c x = ‖B x‖`, and failure of equality / squared-norm bound for non-surjective `A = 0` and `A = (1 / 2) • 1`.

**Main declarations**

- `Optimization.IsOrthomonotone`, `Optimization.isOrthomonotone_def`, `Optimization.isOrthomonotone_iff`, `Optimization.IsOrthomonotone.nonneg`, `Optimization.IsOrthomonotone.le_add_of_inner_eq_zero`, `Optimization.isOrthomonotone_norm`, `Optimization.IsOrthomonotone.pinv_mul_le`.
- `Optimization.translationTransportEDist`, `Optimization.translationTransportEDist_def`, `Optimization.translationTransportEDist_apply`, `Optimization.translationTransportEDist_norm_eq_wassersteinEDist`, `Optimization.translationAmbiguityBall`, `Optimization.translationAmbiguityBall_def`, `Optimization.mem_translationAmbiguityBall_iff`, `Optimization.translationAmbiguityBallUniv`, `Optimization.translationAmbiguityBallUniv_def`, `Optimization.mem_translationAmbiguityBallUniv_iff`, `Optimization.translationAmbiguityBallMemLpTwo`, `Optimization.translationAmbiguityBallMemLpTwo_def`, `Optimization.mem_translationAmbiguityBallMemLpTwo_iff`, `Optimization.translationAmbiguityBall_mono_radius`, `Optimization.translationAmbiguityBall_mono_set`, `Optimization.translationAmbiguityBall_anti_cost`, `Optimization.translationTransportEDist_map_add_left`, `Optimization.image_map_add_left_translationAmbiguityBallUniv`, `Optimization.image_map_add_left_translationAmbiguityBallMemLpTwo`.
- `Optimization.mul_pinv_of_vecMul_injective`, `Optimization.l2_opNorm_pos_of_vecMul_injective`, `Optimization.norm_le_l2_opNorm_mul_norm_pinv`, `Optimization.image_map_translationAmbiguityBallUniv_subset`, `Optimization.image_map_translationAmbiguityBallMemLpTwo_subset`, `Optimization.image_map_translationAmbiguityBallUniv_eq`, `Optimization.image_map_translationAmbiguityBallMemLpTwo_eq`, `Optimization.translationAmbiguityBallUniv_pinv_subset_norm`, `Optimization.translationAmbiguityBallMemLpTwo_pinv_subset_norm`, `Optimization.image_map_translationAmbiguityBallUniv_norm_subset`, `Optimization.image_map_translationAmbiguityBallMemLpTwo_norm_subset`.
- `Optimization.orthomonotone_proj_finTwo_witness`, `Optimization.linear_pushforward_equality_finTwo_to_finOne_witness`, `Optimization.linear_pushforward_strict_of_not_orthomonotone_witness`, `Optimization.linear_pushforward_strict_of_not_surjective_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.LinearPushforward` covering linear pushforwards, Moore-Penrose preimage lifts, and orthomonotone projections of translation-invariant optimal-transport ambiguity sets. (36 declarations; Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019; Blanchet & Murthy 2019)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019](https://doi.org/10.1287/educ.2019.0198), *Wasserstein Distributionally Robust Optimization: Theory and Applications in Machine Learning*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*


### Polyhedral Support Reformulation and LP Duality for 1-Wasserstein DRO

`PaperLib.Optimization.WassersteinDRO.Polyhedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/Polyhedral.lean) · 17 public theorems · 0 definitions · 968 lines

Reusable polyhedral Fenchel–Rockafellar dual reformulation for 1-Wasserstein distributionally robust optimization over arbitrary finite-dimensional real normed spaces `(E, ‖·‖)` identified with `d → ℝ` via `e : E ≃ₗ[ℝ] (d → ℝ)` (and specialized to `PiLp p (fun _ : d ↦ ℝ)` with dual norm `‖WithLp.toLp q ·‖`), over nonempty half-space matrix polyhedra `Matrix.matrixPolyhedron C dVec`:

1. **Single-piece polyhedral Fenchel–Rockafellar reformulation**: combining `TauCeti.fenchel_rockafellar_duality_id`, `TauCeti.fenchelConjugate_mul_norm_sub`, and affine Farkas duality (`Matrix.forall_mem_matrixPolyhedron_dotProduct_le_iff`) reduces `sup_{ξ ∈ Ξ} (a ⬝ᵥ ξ + b - lam * ‖e.symm (ξ - ξ₀)‖) ≤ s` to dual multipliers `γ ≥ 0`, `a ⬝ᵥ ξ₀ + b + γ ⬝ᵥ (dVec - C *ᵥ ξ₀) ≤ s`, and `‖coordDotFunctional e (Cᵀ *ᵥ γ - a)‖ ≤ lam`, specializing on `PiLp p` to `‖WithLp.toLp q (Cᵀ *ᵥ γ - a)‖ ≤ lam`.
2. **Finite-max convex and linear programming reformulations (Mohajerin Esfahani–Kuhn Corollary 5.1(i))**: exact equivalence between worst-case expectation bounds over `1`-Wasserstein ambiguity balls on polyhedral supports for pointwise finite maxima of affine functions and finite-dimensional convex programs (`of_linearEquiv` for arbitrary finite-dimensional norms, `PiLp p` conjugate norms, and `p = 1`, `q = ∞` linear programs), together with expected utility / profit infima.
3. **Non-vacuity and sharpness witnesses**: an active `PiLp 1 (Fin 2 → ℝ)` LP witness, a sup-norm `(Fin 2 → ℝ)` witness exercising `of_linearEquiv` outside `PiLp 1`, and an empty-polyhedron separation counterexample showing `Ξ.Nonempty` is essential.

**Main declarations**

- `Optimization.bddAbove_and_sSup_dotProduct_add_sub_norm_matrixPolyhedron_le_iff_of_linearEquiv`, `Optimization.bddAbove_and_sSup_dotProduct_add_sub_norm_matrixPolyhedron_le_iff`, `Optimization.bddAbove_and_sSup_finsetSup_sub_norm_matrixPolyhedron_le_iff_of_linearEquiv`, `Optimization.bddAbove_and_sSup_finsetSup_sub_norm_matrixPolyhedron_le_iff`.
- `Optimization.lipschitzWith_finsetSup_dotProduct_of_linearEquiv`, `Optimization.lipschitzWith_finsetSup_dotProduct`, `Optimization.wassersteinDualObj_finsetSup_matrixPolyhedron_le_iff_of_linearEquiv`, `Optimization.wassersteinDualObj_finsetSup_matrixPolyhedron_le_iff`, `Optimization.sSup_integral_finsetSup_wassersteinAmbiguityBall_le_iff_of_linearEquiv`, `Optimization.sSup_integral_finsetSup_wassersteinAmbiguityBall_le_iff`, `Optimization.sSup_integral_finsetSup_wassersteinAmbiguityBall_l1_le_iff`, `Optimization.le_sInf_integral_neg_finsetSup_wassersteinAmbiguityBall_iff_of_linearEquiv`, `Optimization.le_sInf_integral_neg_finsetSup_wassersteinAmbiguityBall_iff`, `Optimization.le_sInf_integral_neg_finsetSup_wassersteinAmbiguityBall_l1_iff`.
- `Optimization.polyhedral_wdro_l1_fin2_witness`, `Optimization.polyhedral_wdro_sup_fin2_witness`, `Optimization.empty_matrixPolyhedron_singlePiece_not_iff_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.Polyhedral` covering polyhedral support reformulations and Fenchel-Rockafellar linear-programming duality for empirical 1-Wasserstein distributionally robust optimization. (17 declarations; Mohajerin Esfahani & Kuhn 2015; Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019](https://doi.org/10.1287/educ.2019.0198), *Wasserstein Distributionally Robust Optimization: Theory and Applications in Machine Learning*


### Strong 2-Wasserstein Duality and Discrete Worst-Case Attainment

`PaperLib.Optimization.WassersteinDRO.QuadraticDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/QuadraticDuality.lean) · 7 public theorems · 0 definitions · 722 lines

Strong 2-Wasserstein duality, explicit worst-case discrete primal attainment, and concrete `Fin 2` sharpness witnesses for `Optimization.quadBilinForm`:

1. **Extended-real and real strong duality**: `Optimization.sSup_integral_quadBilinForm_eq_sInf_Ici` on `Set.Ici (topDiagEntry D)` in `EReal` and `Optimization.sSup_integral_quadBilinForm_eq_sInf_Ioi` on `Set.Ioi (topDiagEntry D)` in `ℝ` for every `0 ≤ ε`.
2. **Explicit discrete worst-case attainment**: `Optimization.exists_discrete_worstCase_quadBilinForm` for `0 < ε`.
3. **Non-vacuity and sharpness witnesses**: concrete `Fin 2` witnesses for interior attainment, boundary kernel-eigenspace shift, subcritical/boundary `⊤` divergence, and zero-radius collapse.

**Main declarations**

- `Optimization.sSup_integral_quadBilinForm_eq_sInf_Ici`, `Optimization.sSup_integral_quadBilinForm_eq_sInf_Ioi`, `Optimization.exists_discrete_worstCase_quadBilinForm`.
- `Optimization.quadBilin_duality_interior_fin2_witness`, `Optimization.quadBilin_duality_boundary_kernel_fin2_witness`, `Optimization.quadBilin_subcritical_and_boundary_top_fin2_witness`, `Optimization.quadBilin_duality_zero_radius_fin2_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.QuadraticDuality` covering strong 2-Wasserstein duality and discrete worst-case primal attainment for quadratic-bilinear forms. (7 declarations; Blanchet & Murthy 2019; Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*; [Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019](https://doi.org/10.1287/educ.2019.0198), *Wasserstein Distributionally Robust Optimization: Theory and Applications in Machine Learning*


### Finite-Dimensional Strong Duality for Type-2 Wasserstein Ambiguity Balls

`PaperLib.Optimization.WassersteinDRO.QuadraticDualityExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/QuadraticDualityExt.lean) · 21 public theorems · 3 definitions · 1,176 lines

Reusable duality theory for the worst-case expectation problem over the squared-distance optimal transport ambiguity ball `Optimization.transportAmbiguityBall (fun z ↦ edist z.1 z.2 ^ (2 : ℝ)) S (MeasureTheory.finiteProbMeasure ξHat w) ε` (equivalently the type-2 Wasserstein ball `ChanceConstrained.wassersteinAmbiguityBall 2 S (MeasureTheory.finiteProbMeasure ξHat w) √ε`):

1. **Quadratic Wasserstein Lagrangian dual objective and feasible set**: `Optimization.quadWassersteinDualObj` and `Optimization.quadWassersteinDualFeasible`, together with sufficient quadratic-growth and linear-growth upper boundedness criteria for the inner sample suprema `ξ ↦ f ξ - lam * ‖ξ - ξHat i‖ ^ 2` on `S`.
2. **Second-moment inheritance and quadratic-growth integrability**: probability measures inside the squared-distance transport ball inherit `TauCeti.HasFiniteMoment 2` from the empirical center `finiteProbMeasure ξHat w`, making any measurable function `f` with quadratic growth on `S` integrable throughout the ambiguity ball.
3. **Weak duality**: pointwise and inf–sup weak duality for all radii `0 ≤ ε`.
4. **Strong duality, dual attainment, and shadow-cost slope bound (`0 < ε`)**: Hahn–Banach separation in `EuclideanSpace ℝ (Fin 2)` establishes dual attainment `lam★ ≥ 0` and zero duality gap for arbitrary measurable quadratic-growth objectives on arbitrary nonempty supports `S` whenever `0 < ε`, together with exact bridges to `wassersteinAmbiguityBall 2` and the right-slope bound `(v (ε + Δε) - v ε) / Δε ≤ lam★` for any dual minimizer `lam★`.
5. **Non-vacuity and sharpness witnesses**: nontrivial witnesses on `ℝ` exhibiting active outward mass transport on a bounded interval and quadratic threshold criticality on `Set.univ`.

**Main declarations**

- `Optimization.quadWassersteinDualObj`, `Optimization.quadWassersteinDualObj_def`, `Optimization.quadWassersteinDualObj_apply`, `Optimization.quadWassersteinDualFeasible`, `Optimization.quadWassersteinDualFeasible_def`, `Optimization.mem_quadWassersteinDualFeasible_iff`, `Optimization.mem_quadWassersteinDualFeasible_iff_of_pos`.
- `Optimization.bddAbove_sub_mul_norm_sq_of_quadGrowth`, `Optimization.bddAbove_sub_mul_norm_sq_of_linearGrowth`, `Optimization.bddAbove_sub_mul_norm_sq_of_lt`, `Optimization.hasFiniteMoment_two_of_mem_quadTransportBall`, `Optimization.integrable_of_mem_quadTransportBall_of_quadGrowth`, `Optimization.bddAbove_integral_quadTransportBall_of_quadGrowth`.
- `Optimization.integral_le_quadWassersteinDualObj`, `Optimization.sSup_integral_le_sInf_quadWassersteinDualObj`.
- `Optimization.exists_isLeast_quadWassersteinDualObj_of_pos_of_bddAbove`, `Optimization.exists_isLeast_quadWassersteinDualObj_of_pos`, `Optimization.sSup_integral_quadTransportBall_eq_sInf`, `Optimization.sInf_integral_quadTransportBall_eq_sSup`, `Optimization.sSup_integral_quadWassersteinBall_eq_sInf`, `Optimization.quadWasserstein_slope_le_of_dual_attained`.
- `Optimization.quadWasserstein_duality_real_witness`, `Optimization.quadWasserstein_duality_univ_threshold_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.QuadraticDualityExt` covering finite-dimensional strong duality for worst-case expectations over squared-distance type-2 empirical Wasserstein ambiguity balls. (21 declarations; Blanchet & Murthy 2019; Gao & Kleywegt 2023)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*


### Quadratic-Bilinear Forms, Moment Inheritance, and Orthogonal PSD Diagonalizations

`PaperLib.Optimization.WassersteinDRO.QuadraticForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/QuadraticForm.lean) · 27 public theorems · 4 definitions · 326 lines

Flags: 1 formalization caveat

Foundational definitions and integrability infrastructure for quadratic-bilinear objectives over 2-Wasserstein ambiguity balls:

1. **General `p`-moment inheritance**: `Optimization.hasFiniteMoment_of_mem_wassersteinAmbiguityBall` and `Optimization.hasFiniteMoment_of_mem_wassersteinAmbiguityBall_finiteProbMeasure`.
2. **Euclidean matrix operators and `W₂` integrability**: `Optimization.matrixToEuclideanLin`, `Optimization.quadBilinForm`, growth bounds, and `Optimization.integrable_quadBilinForm_of_mem_wassersteinAmbiguityBall`.
3. **Orthogonal PSD diagonalization**: `Optimization.IsOrthDiagPSD`, `Optimization.topDiagEntry`, norm/inner-product preservation under orthogonal coordinate changes, and diagonalized evaluation of `Optimization.quadBilinForm`.

**Main declarations**

- `Optimization.hasFiniteMoment_of_mem_wassersteinAmbiguityBall`, `Optimization.hasFiniteMoment_of_mem_wassersteinAmbiguityBall_finiteProbMeasure`.
- `Optimization.matrixToEuclideanLin`, `Optimization.matrixToEuclideanLin_def`, `Optimization.matrixToEuclideanLin_apply`, `Optimization.matrixToEuclideanLin_one`, `Optimization.matrixToEuclideanLin_mul`, `Optimization.inner_matrixToEuclideanLin_right`.
- `Optimization.quadBilinForm`, `Optimization.quadBilinForm_def`, `Optimization.quadBilinForm_apply`, `Optimization.continuous_quadBilinForm`, `Optimization.measurable_quadBilinForm`, `Optimization.norm_quadBilinForm_le`, `Optimization.integrable_quadBilinForm_of_mem_wassersteinAmbiguityBall`, `Optimization.integrable_quadBilinForm_of_mem_wassersteinAmbiguityBall_finiteProbMeasure`.
- `Optimization.IsOrthDiagPSD`, `Optimization.isOrthDiagPSD_def`, `Optimization.isOrthDiagPSD_iff`, `Optimization.IsOrthDiagPSD.mul_transpose_self`, `Optimization.IsOrthDiagPSD.inner_orth_eq`, `Optimization.IsOrthDiagPSD.norm_sq_orth_eq`, `Optimization.IsOrthDiagPSD.norm_sq_orth_transpose_eq`, `Optimization.IsOrthDiagPSD.norm_sq_orth_shift`, `Optimization.IsOrthDiagPSD.quadBilinForm_orth_eq`, `Optimization.topDiagEntry`, `Optimization.topDiagEntry_def`, `Optimization.topDiagEntry_of_pos`, `Optimization.topDiagEntry_zero`, `Optimization.IsOrthDiagPSD.topDiagEntry_nonneg`, `Optimization.IsOrthDiagPSD.diag_le_topDiagEntry`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.QuadraticForm` covering quadratic-bilinear objectives, p-moment inheritance across Wasserstein balls, and orthogonal positive-semidefinite diagonalizations. (26 declarations; Blanchet & Murthy 2019; Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*; [Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019](https://doi.org/10.1287/educ.2019.0198), *Wasserstein Distributionally Robust Optimization: Theory and Applications in Machine Learning*


### Closed-Form Penalized Inner Suprema for Quadratic-Bilinear Forms

`PaperLib.Optimization.WassersteinDRO.QuadraticInnerSup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/QuadraticInnerSup.lean) · 16 public theorems · 3 definitions · 417 lines

Flags: 1 formalization caveat

Exact evaluation and joint convexity of the penalized inner supremum `ξ ↦ quadBilinForm Q b ξ - lam * ‖ξ - ξ₀‖ ^ 2` under orthogonal PSD diagonalization `Optimization.IsOrthDiagPSD Q L D`:

1. **Penalized and closed-form inner suprema**: `Optimization.quadBilinPenalizedSup`, `Optimization.quadBilinPenalizedESup`, `Optimization.quadBilinClosedSup`, and `Optimization.quadBilinClosedSup_eq_sub_norm_sq`.
2. **Supercritical, critical-boundary, and subcritical evaluations**: `Optimization.bddAbove_quadBilinForm_sub_mul_norm_sq`, `Optimization.quadBilinPenalizedSup_eq_quadBilinClosedSup`, `Optimization.quadBilinPenalizedESup_eq_quadBilinClosedSup`, `Optimization.quadBilinPenalizedESup_eq_of_eq_topDiagEntry`, and `Optimization.quadBilinPenalizedESup_eq_top_of_lt_topDiagEntry`.
3. **Joint convexity**: `Optimization.convexOn_quadBilinClosedSup` on `{p : ℝ × EuclideanSpace ℝ (Fin m) | topDiagEntry D < p.1}`.

**Main declarations**

- `Optimization.quadBilinPenalizedSup`, `Optimization.quadBilinPenalizedSup_def`, `Optimization.quadBilinPenalizedSup_apply`.
- `Optimization.quadBilinPenalizedESup`, `Optimization.quadBilinPenalizedESup_def`, `Optimization.quadBilinPenalizedESup_apply`.
- `Optimization.quadBilinClosedSup`, `Optimization.quadBilinClosedSup_def`, `Optimization.quadBilinClosedSup_apply`, `Optimization.quadBilinClosedSup_eq_sub_norm_sq`, `Optimization.quadBilinForm_shift_eq_closedSup`.
- `Optimization.bddAbove_quadBilinForm_sub_mul_norm_sq`, `Optimization.quadBilinPenalizedSup_eq_quadBilinClosedSup`, `Optimization.quadBilinPenalizedESup_eq_coe_of_bddAbove`, `Optimization.quadBilinPenalizedESup_eq_quadBilinClosedSup`, `Optimization.quadBilinPenalizedESup_eq_of_eq_topDiagEntry`, `Optimization.quadBilinPenalizedESup_eq_top_of_lt_topDiagEntry`, `Optimization.quadBilinPenalizedESup_eq_top_of_not_bddAbove`, `Optimization.convexOn_quadBilinClosedSup`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.QuadraticInnerSup` covering closed-form evaluation and joint convexity of quadratically penalized inner suprema of orthogonally diagonalized quadratic-bilinear forms. (16 declarations; Blanchet & Murthy 2019; Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*; [Kuhn, Mohajerin Esfahani, Nguyen & Shafieezadeh-Abadeh 2019](https://doi.org/10.1287/educ.2019.0198), *Wasserstein Distributionally Robust Optimization: Theory and Applications in Machine Learning*


### Weak 2-Wasserstein Duality for Quadratic-Bilinear Forms

`PaperLib.Optimization.WassersteinDRO.QuadraticWeakDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/QuadraticWeakDuality.lean) · 9 public theorems · 2 definitions · 296 lines

Real-valued and unconditional extended-real 2-Wasserstein Lagrangian weak duality for `Optimization.quadBilinForm Q b` over `ChanceConstrained.wassersteinAmbiguityBall 2 S`:

1. **Dual objectives**: `Optimization.quadBilinWassersteinDualObj` and `Optimization.quadBilinWassersteinEDualObj`, together with closed-form supercritical identities under `Optimization.IsOrthDiagPSD Q L D`.
2. **Weak duality**: pointwise real weak duality (`Optimization.integral_quadBilinForm_le_dualObj`, `Optimization.integral_quadBilinForm_le_dualObj_of_gt`) and unconditional extended-real weak duality (`Optimization.integral_quadBilinForm_le_edualObj`) for all `0 ≤ ε` and `0 ≤ lam`.

**Main declarations**

- `Optimization.quadBilinWassersteinDualObj`, `Optimization.quadBilinWassersteinDualObj_def`, `Optimization.quadBilinWassersteinDualObj_apply`.
- `Optimization.quadBilinWassersteinEDualObj`, `Optimization.quadBilinWassersteinEDualObj_def`, `Optimization.quadBilinWassersteinEDualObj_apply`.
- `Optimization.quadBilinWassersteinDualObj_eq_closed`, `Optimization.coe_quadBilinWassersteinDualObj_eq_edualObj`, `Optimization.integral_quadBilinForm_le_dualObj`, `Optimization.integral_quadBilinForm_le_dualObj_of_gt`, `Optimization.integral_quadBilinForm_le_edualObj`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.QuadraticWeakDuality` covering real-valued and extended-real Lagrangian weak duality for quadratic-bilinear forms over 2-Wasserstein ambiguity balls. (9 declarations; Blanchet & Murthy 2019; Gao & Kleywegt 2023)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*


### General-Prior Sinkhorn Distance and Ambiguity Ball Correspondences

`PaperLib.Optimization.WassersteinDRO.Sinkhorn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/Sinkhorn.lean) · 41 public theorems · 4 definitions · 1,068 lines

Reusable theory of the Sinkhorn optimal transport discrepancy with an arbitrary prior measure `ν` and the associated Sinkhorn distributionally robust ambiguity balls:

1. **General-cost Sinkhorn discrepancy (`Optimization.sinkhornCost`) and Sinkhorn distance (`Optimization.sinkhornEDist`)**: the infimum over couplings `π ∈ Π(μ, ρ)` of `∫⁻ z, c z ∂π + δ * klDiv π (μ.prod ν)`, recovering `TauCeti.transportCost` / `W₁` at `δ = 0`.
2. **Prior-disintegration identity**: for probability measures `μ, ρ, ν` on standard Borel spaces and any coupling `π ∈ Π(μ, ρ)`, `klDiv π (μ.prod ν) = klDiv π (μ.prod ρ) + klDiv ρ ν`, yielding `sinkhornCost c δ ν μ ρ = TauCeti.entropicTransportCost c δ μ ρ + δ * klDiv ρ ν`.
3. **Weak lower semicontinuity, finite moments, attainment, convexity, and weak compactness**: joint weak lower semicontinuity on Polish Borel spaces, finite first-moment inheritance and bounds in `Optimization.sinkhornProbaBall`, optimal coupling attainment, convexity in the second marginal, tightness, and weak compactness.
4. **Continuity in the first marginal along `WassersteinSpace 1`**: gluing `W₁`-optimal plans with `klDiv` data processing gives `Tendsto` of `sinkhornEDist δ ν (μs i) ρ` in `ℝ≥0∞`.
5. **Hemicontinuity of the Sinkhorn ball correspondence**: upper and lower hemicontinuity (and hence `MeasureTheory.IsContinuousCorrespondence`) for continuous `WassersteinSpace 1`-valued center maps.

**Main declarations**

- `InformationTheory.klDiv_coupling_prod_eq_add`: disintegration of `klDiv π (μ.prod ν)`.
- `Optimization.sinkhornCost`, `Optimization.sinkhornEDist`, `Optimization.sinkhornBall`, `Optimization.sinkhornProbaBall` and their APIs (`_def`, `_iff`, `_zero`, monotonicity).
- `Optimization.sinkhornCost_eq_entropicTransportCost_add`, `Optimization.sinkhornEDist_eq_entropicTransportCost_add`.
- `Optimization.lowerSemicontinuous_sinkhornCost`, `Optimization.lowerSemicontinuous_sinkhornEDist`, `Optimization.exists_isCoupling_eq_sinkhornCost`, `Optimization.exists_isCoupling_eq_sinkhornEDist`, `Optimization.sinkhornCost_convex`, `Optimization.sinkhornEDist_convex`.
- `Optimization.hasFiniteMoment_of_mem_sinkhornProbaBall`, `Optimization.lintegral_edist_le_of_mem_sinkhornProbaBall`, `Optimization.integral_dist_le_of_mem_sinkhornProbaBall`, `Optimization.isTightMeasureSet_sinkhornProbaBall`, `Optimization.isTightMeasureSet_sinkhornProbaBall_of_pos`, `Optimization.isCompact_sinkhornProbaBall`, `Optimization.isCompact_sinkhornProbaBall_of_pos`.
- `Optimization.tendsto_sinkhornEDist_of_tendsto_wassersteinSpace`.
- `Optimization.upperHemicontinuous_sinkhornProbaBall`, `Optimization.lowerHemicontinuous_sinkhornProbaBall`, `Optimization.isContinuousCorrespondence_sinkhornProbaBall`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.Sinkhorn` covering entropic Sinkhorn optimal transport discrepancies with general prior measures and Sinkhorn distributionally robust ambiguity balls. (41 declarations; Cuturi 2013; Mohajerin Esfahani & Kuhn 2015)

**Sources**: [Peyré & Cuturi 2019](https://doi.org/10.1561/9781680835519), *Computational Optimal Transport*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Cuturi 2013](https://openalex.org/W2158131535), *Sinkhorn Distances: Lightspeed Computation of Optimal Transport*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*


### Strong Lagrangian Duality and Zero-Temperature Limit for Sinkhorn DRO

`PaperLib.Optimization.WassersteinDRO.SinkhornDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/SinkhornDuality.lean) · 30 public theorems · 5 definitions · 1,475 lines

Flags: 4 formalization caveats

Theory of the Gibbs partition function, adjusted Sinkhorn ambiguity radius, tilted Gibbs Markov kernel, strong Lagrangian duality, and zero-temperature limit for general-prior Sinkhorn distributionally robust optimization.

**Main declarations**

- `Optimization.sinkhornPartition`, `Optimization.sinkhornAdjustedRadius`, `Optimization.gibbsKernel`.
- `Optimization.lintegral_edist_add_mul_klDiv_eq_gibbsKernel`, `Optimization.exists_eq_iInf_sinkhornEDist`, `Optimization.iInf_sinkhornEDist_eq`.
- `Optimization.nonempty_sinkhornProbaBall_iff_adjustedRadius_nonneg`, `Optimization.exists_sinkhornEDist_lt_iff_adjustedRadius_pos`, `Optimization.isContinuousCorrespondence_sinkhornProbaBall_of_adjustedRadius_pos`, `Optimization.exists_temp_forall_adjustedRadius_ge_of_compactSpace`.
- `Optimization.sinkhornDualObjective`, `Optimization.sinkhornDualObjective_eq_gibbs`, `Optimization.sInf_integral_sinkhornProbaBall_eq_sSup_dual`.
- `Optimization.tendsto_sInf_integral_sinkhornProbaBall_nhdsWithin_zero`, `Optimization.not_tendsto_sInf_integral_sinkhornProbaBall_of_dirac_prior`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.SinkhornDuality` covering Gibbs partition functions, tilted Gibbs Markov kernels, strong Lagrangian duality, and zero-temperature limits for Sinkhorn distributionally robust optimization. (31 declarations; Cuturi 2013; Gao & Kleywegt 2023; Blanchet & Murthy 2019)

**Sources**: [Peyré & Cuturi 2019](https://doi.org/10.1561/9781680835519), *Computational Optimal Transport*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Cuturi 2013](https://openalex.org/W2158131535), *Sinkhorn Distances: Lightspeed Computation of Optimal Transport*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*


### General-Cost Optimal Transport Strong Duality and Power-Law Wasserstein Duality

`PaperLib.Optimization.WassersteinDRO.TransportDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/TransportDuality.lean) · 24 public theorems · 3 definitions · 1,116 lines

Reusable finite-dimensional Lagrangian duality theory for worst-case expectation problems over general-cost optimal transport ambiguity balls centered at `P₀ = finiteProbMeasure ξHat w` (Blanchet and Murthy, *Quantifying distributional model risk via optimal transport models*, Mathematics of Operations Research 44 (2019), Remark 1 and Section 2):

1. **General-cost dual objective and weak duality**: `Optimization.generalTransportDualObj` for any measurable nonnegative cost `c : Ξ × Ξ → ℝ`, with pointwise and inf–sup weak duality for all `0 ≤ ε` and arbitrary weight vectors `IsWeightVec w`.
2. **Strong duality for positive budgets (`0 < ε`)**: 2D open convex Hahn–Banach separation in `EuclideanSpace ℝ (Fin 2)` yields dual attainment `lam★ ≥ 0` and zero duality gap whenever `∀ x, c (x, x) = 0` (without triangle inequality), specialized to bounded measurable losses.
3. **Power-law `p`-Wasserstein strong duality (`0 < p < ∞`)**: `Optimization.wassersteinPowerDualObj` specializes `generalTransportDualObj` to `dist x y ^ p.toReal` and budget `ρ ^ p.toReal`, bridging to `ChanceConstrained.wassersteinAmbiguityBall p` for `0 < ρ` for bounded measurable losses and linear-growth losses on normed spaces when `1 ≤ p.toReal`.
4. **Worked examples on `ℝ` (`p = 2`)**: quadratic `W₂` dual attainment at `lam★ = 1 / 2` and a zero-radius (`ε = 0`) linear-loss non-attainment example with asymptotic limit `0`.

**Main declarations**

- `Optimization.generalTransportDualObj`, `Optimization.generalTransportDualObj_def`, `Optimization.generalTransportDualObj_apply`.
- `Optimization.integral_le_generalTransportDualObj`, `Optimization.sSup_integral_le_sInf_generalTransportDualObj`.
- `Optimization.exists_isLeast_generalTransportDualObj_of_pos_of_bddAbove`, `Optimization.integrable_of_mem_transportAmbiguityBall_of_boundedOn`, `Optimization.bddAbove_integral_transportAmbiguityBall_of_boundedOn`, `Optimization.exists_isLeast_generalTransportDualObj_of_pos_of_boundedOn`, `Optimization.sSup_integral_transportAmbiguityBall_eq_sInf`, `Optimization.sInf_integral_transportAmbiguityBall_eq_sSup`.
- `Optimization.wassersteinPowerDualObj`, `Optimization.wassersteinPowerDualObj_def`, `Optimization.wassersteinPowerDualObj_apply`, `Optimization.exists_isLeast_wassersteinPowerDualObj_of_pos_of_boundedOn`, `Optimization.sSup_integral_wassersteinAmbiguityBall_eq_sInf_rpow_of_boundedOn`, `Optimization.sInf_integral_wassersteinAmbiguityBall_eq_sSup_rpow_of_boundedOn`.
- `Optimization.hasFiniteMoment_one_of_mem_wassersteinAmbiguityBall_ge_one`, `Optimization.integrable_of_mem_wassersteinAmbiguityBall_ge_one_of_linearGrowth`, `Optimization.bddAbove_sub_mul_dist_rpow_of_linearGrowth`, `Optimization.bddAbove_integral_wassersteinAmbiguityBall_ge_one_of_linearGrowth`, `Optimization.exists_isLeast_wassersteinPowerDualObj_of_pos`, `Optimization.sSup_integral_wassersteinAmbiguityBall_eq_sInf_rpow`, `Optimization.sInf_integral_wassersteinAmbiguityBall_eq_sSup_rpow`.
- `Optimization.transport_duality_quadratic_witness`, `Optimization.transport_duality_zero_radius_gap_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.TransportDuality` covering finite-dimensional strong Lagrangian duality for general-cost optimal transport ambiguity balls and power-law Wasserstein costs. (24 declarations; Blanchet & Murthy 2019; Gao & Kleywegt 2023)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*


### Wasserstein Variation Regularization: Lipschitz and Smooth Gradient Bounds

`PaperLib.Optimization.WassersteinDRO.VariationRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/VariationRegularization.lean) · 12 public theorems · 0 definitions · 1,044 lines

Exact `1`-Wasserstein Lipschitz variation regularization on normed Borel spaces and quantitative `p`-Wasserstein (`1 < p < ∞`) gradient-norm variation regularization on separable real Hilbert spaces:

1. **Exact `1`-Wasserstein variation regularization** (Mohajerin Esfahani–Kuhn, *Mathematical Programming* 171(1):115–166, 2018, Theorem 6.3): for a Borel probability measure `P` with finite first moment on a real normed space `E`, radius `0 ≤ ε`, and `L`-Lipschitz objective `f : E → ℝ`, the worst-case expectation over `ChanceConstrained.wassersteinAmbiguityBall 1 Set.univ P ε` never exceeds `∫ ξ, f ξ ∂P + ε * L`, and equals `∫ ξ, f ξ ∂P + ε * L` whenever `f` attains asymptotic slope `L` along an unbounded sequence (or unit ray).
2. **`p`-Wasserstein gradient-norm variation regularization** (Gao–Chen–Kleywegt, *Operations Research*, 2022, Lemma 1): on a separable real Hilbert Borel space `H` with conjugate exponents `1 < p` and `1 / p + 1 / q = 1`, any everywhere differentiable `f : H → ℝ` whose gradient is `(p - 1)`-Hölder continuous with constant `L ≥ 0` satisfies the two-sided Taylor–Hölder bound `|f y - f x - ⟪∇f x, y - x⟫_ℝ| ≤ (L / p) * ‖y - x‖ ^ p` and the quantitative variation regularization sandwich `|sup_{Q ∈ B_p(P, ε)} ∫ f dQ - (∫ f dP + ε * ‖∇f‖_{L^q(P)})| ≤ (L / p) * ε ^ p`, together with its quadratic `2`-Wasserstein specialization for `L`-Lipschitz gradients.
3. **Sharpness and counterexample witnesses**: exact evaluations on `ℝ` around `Measure.dirac 0` for `f = abs` (`p = 1`, value `ε`), `f x = x ^ 2 / 2` (`p = 2`, value `(1 / 2) * ε ^ 2` saturating the `(L / p) * ε ^ p` remainder when `∇f = 0` `P`-a.e.), and `f x = min |x| 1` exhibiting a strict gap when the asymptotic Lipschitz slope vanishes.

**Main declarations**

- `Optimization.integral_le_add_lipschitz_of_mem_wassersteinAmbiguityBall_one`, `Optimization.abs_integral_sub_le_lipschitz_of_mem_wassersteinAmbiguityBall_one`, `Optimization.sSup_integral_wassersteinAmbiguityBall_one_le_add_lipschitz`, `Optimization.sSup_integral_wassersteinAmbiguityBall_one_eq_add_lipschitz`, `Optimization.sSup_integral_wassersteinAmbiguityBall_one_eq_add_lipschitz_of_ray`.
- `Optimization.abs_sub_sub_inner_gradient_le`, `Optimization.integrable_norm_gradient_rpow_of_hasFiniteMoment`, `Optimization.abs_sSup_integral_wassersteinAmbiguityBall_sub_le_rpow`, `Optimization.abs_sSup_integral_wassersteinAmbiguityBall_two_sub_le_sq`.
- `Optimization.sSup_integral_wassersteinAmbiguityBall_one_abs_dirac_zero`, `Optimization.sSup_integral_wassersteinAmbiguityBall_two_half_sq_dirac_zero`, `Optimization.sSup_integral_wassersteinAmbiguityBall_one_min_abs_one_lt`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.VariationRegularization` covering exact 1-Wasserstein Lipschitz variation equivalences and quantitative p-Wasserstein gradient-norm variation regularization bounds. (12 declarations; Mohajerin Esfahani & Kuhn 2015; Gao & Kleywegt 2023; Blanchet & Murthy 2019)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*


### Weak Compactness, Tightness, and Convexity of Wasserstein Ambiguity Balls

`PaperLib.Optimization.WassersteinDRO.WeakCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/WassersteinDRO/WeakCompactness.lean) · 16 public theorems · 2 definitions · 630 lines

Reusable topological and convex-analytic foundations for Wasserstein distributionally robust optimization (following Pichler and Xu, 2018), built directly on `ChanceConstrained.wassersteinAmbiguityBall`, `TauCeti.wassersteinEDist`, `MeasureTheory.ProbabilityMeasure`, and Mathlib's Portmanteau and Prokhorov theorems:

1. **Convexity of 1-Wasserstein ambiguity balls**: two-point and finite convex combinations of measures in `ChanceConstrained.wassersteinAmbiguityBall 1 S μ₀ δ` (and its empirical specialization) remain inside the ball.
2. **Dirac-mixture feasibility for positive radius**: for any reference probability law `μ₀` with finite first moment supported on `S`, any `x₀ ∈ S`, and any `δ > 0`, a strictly positive convex mixture `(1 - θ) • μ₀ + θ • δ_{x₀}` lies in the 1-Wasserstein ball of radius `δ` around `μ₀`, with specialization to empirical centers.
3. **Uniform metric-ball tail bounds and tightness**: for every `0 < p < ∞`, coupling-level triangle and Markov inequalities yield a uniform bound on `P (Metric.closedBall x₀ (2 * R))ᶜ` across `ChanceConstrained.wassersteinAmbiguityBall p S μ₀ δ`; on a proper metric space this yields `MeasureTheory.IsTightMeasureSet` for every nonzero exponent `p` (including `p = ∞`).
4. **Weak closedness and weak compactness (Pichler–Xu 2018)**: on a Polish Borel pseudometric space, `Optimization.wassersteinAmbiguityBallProb p S μ₀ δ` is weakly closed whenever `S` is closed; on a proper Borel metric space it is weakly compact for every `p ≠ 0`, with specialization to empirical centers.
5. **Non-degenerate and sharpness witnesses**: a concrete compact empirical 1-Wasserstein ball on `ℝ` containing a shifted Dirac measure distinct from the empirical center, and a sharpness witness showing that omitting closedness of `S` (`S = Set.Ioo (0 : ℝ) 1`) destroys both weak closedness and weak compactness.

**Main declarations**

- `Optimization.mem_wassersteinAmbiguityBall_one_convexComb`, `Optimization.mem_empiricalWassersteinBall_one_convexComb`, `Optimization.finset_convexComb_mem_wassersteinAmbiguityBall_one`.
- `Optimization.diracMixture_mem_wassersteinAmbiguityBall_one`, `Optimization.exists_diracMixture_mem_empiricalWassersteinBall`.
- `Optimization.wassersteinAmbiguityBall_compl_closedBall_le`, `Optimization.isTightMeasureSet_wassersteinAmbiguityBall`.
- `Optimization.wassersteinAmbiguityBallProb`, `Optimization.wassersteinAmbiguityBallProb_def`, `Optimization.mem_wassersteinAmbiguityBallProb_iff`, `Optimization.empiricalWassersteinBallProb`, `Optimization.empiricalWassersteinBallProb_def`, `Optimization.mem_empiricalWassersteinBallProb_iff`, `Optimization.isClosed_wassersteinAmbiguityBallProb`, `Optimization.isCompact_wassersteinAmbiguityBallProb`, `Optimization.isCompact_empiricalWassersteinBallProb`.
- `Optimization.empiricalWassersteinBallProb_fin2_witness`, `Optimization.not_isClosed_wassersteinAmbiguityBallProb_Ioo_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.WassersteinDRO.WeakCompactness` covering Prokhorov tightness, weak compactness, and convexity of Wasserstein distributionally robust ambiguity balls. (16 declarations; Pichler & Xu 2018; Mohajerin Esfahani & Kuhn 2015)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Pichler & Xu 2018](https://doi.org/10.1007/s10107-018-1347-4), *Quantitative stability analysis for minimax distributionally robust risk optimization*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*


