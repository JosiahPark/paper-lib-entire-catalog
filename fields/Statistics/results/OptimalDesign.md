# Optimal Design

Area `PaperLib.Statistics.OptimalDesign` of DeepMind's PaperLib: 16 modules, 486 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AOptimal` | 18 | Locally $A$-Optimal Approximate Designs and Kiefer's Equivalence Theorem |
| `Basic` | 66 | Optimal Experimental Design: Discrete Designs and Information Matrices |
| `BayesianAOptimality` | 28 | Matrix Inversion Calculus and Bayesian $A$-Optimal Experimental Design |
| `BayesianLinear` | 76 | Bayesian Linear-Gaussian Optimal Experimental Design |
| `CaratheodorySupport` | 4 | Carathéodory Support Bounds for Information Matrices and Locally $D$-Optimal Designs |
| `CompoundDesign` | 8 | Convex Pareto Scalarization and Cook–Wong Compound Optimal Designs |
| `EffectiveDimension` | 43 | Regularized $D$-Optimal Approximate Designs and Operator Effective Dimension |
| `HarmanPronzato` | 28 | Harman–Pronzato Support-Point Elimination Criterion for $D$-Optimal Designs |
| `KOptimality` | 28 | Locally $K$-Optimal Designs, Rayleigh-Quotient Certificates, and Orthogonal-Symmetry Reduction |
| `KieferWolfowitz` | 17 | Locally $D$-Optimal Designs, Kiefer–Wolfowitz Equivalence, and Wynn Recursion Bounds |
| `LatinHypercube` | 81 | Latin Hypercube and Symmetric Latin Hypercube Designs |
| `LinearGaussianDesign` | 18 | Linear-Gaussian Bayesian Experimental Design: MMSE Risk and Mutual Information |
| `MeasureKieferWolfowitz` | 32 | General Measure-Valued $D$- and $G$-Optimal Designs and Kiefer–Wolfowitz Equivalence |
| `Multiplicative` | 21 | Multiplicative $D$-Optimality Algorithm, Pukelsheim Bound, and Weighted PSD `log det` Inequality |
| `SamplingApproximation` | 11 | Continuous Information Matrices and Empirical Sampling Convergence |
| `WynnConvergence` | 7 | Convergence of the Adaptive Wynn Algorithm for Locally $D$-Optimal Designs |

### Locally $A$-Optimal Approximate Designs and Kiefer's Equivalence Theorem

`PaperLib.Statistics.OptimalDesign.AOptimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/AOptimal.lean) · 18 public theorems · 1 definitions · 473 lines

Theory of locally $A$-optimal approximate experimental designs, strict convexity and directional calculus of the matrix inverse-trace functional (reusing `Matrix.PosSemidef.trace_nonneg` and `Matrix.PosDef.trace_pos` from Mathlib), Kiefer's $A$-optimality general equivalence theorem, uniqueness of the optimal Fisher information matrix, and existence on compact design spaces.

**Main declarations**

- `Matrix.PosDef.inv_one_sub_smul_add_smul_sub_eq`, `Matrix.PosDef.trace_inv_convex_combination_le`, `Matrix.PosDef.trace_inv_convex_combination_lt`, `Matrix.strictConvexOn_trace_inv_posDef`, `Matrix.convexOn_trace_inv_posDef`, `Matrix.PosDef.trace_inv_sub_trace_inv_mul_le`, `Matrix.PosDef.hasDerivAt_inv_segment`, `Matrix.PosDef.hasDerivAt_trace_inv_segment`.
- `ProbabilityTheory.IsLocallyAOptimal`, `ProbabilityTheory.isLocallyAOptimal_def`, `ProbabilityTheory.isLocallyAOptimal_iff`, `ProbabilityTheory.trace_inv_mul_infoMatrix_mul_inv`, `ProbabilityTheory.trace_inv_mul_infoMatrix_mul_inv_of_isHermitian`, `ProbabilityTheory.sum_quadForm_sq_inv_infoMatrix_eq_trace_inv`, `ProbabilityTheory.isLocallyAOptimal_iff_trace_inv_mul_infoMatrix_inv_le_one`, `ProbabilityTheory.isLocallyAOptimal_iff_quadForm_sq_le_trace_inv`, `ProbabilityTheory.IsLocallyAOptimal.infoMatrix_eq`, `ProbabilityTheory.exists_isLocallyAOptimal_of_compact`, `ProbabilityTheory.exists_isLocallyAOptimal_witnesses`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Silvey 1980](https://doi.org/10.1007/978-94-009-5912-5), *Optimal Design*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Kiefer 1974](https://doi.org/10.1214/aos/1176342810), *General Equivalence Theory for Optimum Designs (Approximate Theory)*


### Optimal Experimental Design: Discrete Designs and Information Matrices

`PaperLib.Statistics.OptimalDesign.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/Basic.lean) · 66 public theorems · 11 definitions · 701 lines

This module develops foundational Layer 3 theory for approximate experimental designs with finite support and Fisher information matrices (using `PaperLib.Analysis.Matrix.LogDet` for the concavity and differential calculus of `log det` on positive-definite matrices):

1. **Elementary information matrices and finite-support approximate designs**: `ProbabilityTheory.DiscreteDesign` bundles a finitely supported probability distribution on an arbitrary space $\mathcal{X}$ with exact finite support, set-mass functional, Dirac designs, convex combinations, empirical designs $\xi_n = n^{-1} \sum_{i=1}^n \delta_{x_i}$, and a canonical probability-measure coercion `DiscreteDesign.toMeasure`.
2. **Design information matrices and spanning criterion**: The rank-one elementary information matrix `elemInfoMatrix` and design information matrix `infoMatrix` satisfy the Wynn rank-one update, the spanning criterion for positive definiteness, and compactness existence of a uniformly positive-definite empirical starting design.

**Main declarations**

- `ProbabilityTheory.elemInfoMatrix`, `ProbabilityTheory.DiscreteDesign`, `ProbabilityTheory.DiscreteDesign.mass`, `ProbabilityTheory.DiscreteDesign.dirac`, `ProbabilityTheory.DiscreteDesign.mix`, `ProbabilityTheory.DiscreteDesign.empirical`, `ProbabilityTheory.DiscreteDesign.toMeasure`, `ProbabilityTheory.infoMatrix`.
- `ProbabilityTheory.infoMatrix_posDef_iff_span_eq_top`, `ProbabilityTheory.exists_empirical_infoMatrix_posDef_of_compact`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Silvey 1980](https://doi.org/10.1007/978-94-009-5912-5), *Optimal Design*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Kiefer 1974](https://doi.org/10.1214/aos/1176342810), *General Equivalence Theory for Optimum Designs (Approximate Theory)*


### Matrix Inversion Calculus and Bayesian $A$-Optimal Experimental Design

`PaperLib.Statistics.OptimalDesign.BayesianAOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/BayesianAOptimality.lean) · 28 public theorems · 3 definitions · 801 lines

This module develops matrix inversion calculus on the positive-definite cone and the theory of Bayesian $A$-optimal approximate experimental designs:

1. **Matrix inversion calculus and Loewner convexity**: Strict trace monotonicity for positive-definite weight matrices, strict Loewner convexity of matrix inversion on the positive-definite cone, algebraic first-order tangent inequality and directional derivative of $A \mapsto \mathrm{tr}(W A^{-1})$, the Loewner resolvent submodularity bound $P^{-1} - (P + M)^{-1} \preceq P^{-1} M P^{-1}$, and exact Sherman–Morrison rank-one posterior covariance and trace/log-det gains.
2. **Bayesian $A$-optimality and Kiefer–Wolfowitz equivalence**: `ProbabilityTheory.bayesInfoMatrix`, `ProbabilityTheory.bayesACriterion`, and `ProbabilityTheory.IsBayesianAOptimal` for discrete designs, with unconditional positive definiteness, the directional-derivative equivalence theorem, uniqueness of the optimal information matrix under `W.PosDef`, existence on compact spaces without spanning hypotheses, and nontrivial `Fin 2` witnesses separating Bayesian $A$-optimality from frequentist $D$-optimality.

**Main declarations**

- `Matrix.trace_mul_lt_of_lt`, `Matrix.PosDef.trace_mul_inv_le_of_le`, `Matrix.PosDef.inv_one_sub_smul_add_smul_ne`, `Matrix.PosDef.strictConvexOn_trace_mul_inv`, `Matrix.PosDef.trace_mul_inv_tangent_le`, `Matrix.PosDef.hasDerivAt_trace_mul_inv_segment`, `Matrix.PosDef.inv_sub_add_inv_le`, `Matrix.PosDef.trace_mul_inv_sub_add_inv_le`.
- `ProbabilityTheory.inv_add_smul_elemInfoMatrix`, `ProbabilityTheory.trace_mul_inv_sub_add_smul_elemInfoMatrix`, `ProbabilityTheory.log_det_add_smul_elemInfoMatrix_sub`.
- `ProbabilityTheory.bayesInfoMatrix`, `ProbabilityTheory.bayesACriterion`, `ProbabilityTheory.IsBayesianAOptimal`, `ProbabilityTheory.isBayesianAOptimal_iff_quadForm_le_trace`, `ProbabilityTheory.isBayesianAOptimal_one_iff_quadForm_le_trace`, `ProbabilityTheory.IsBayesianAOptimal.infoMatrix_eq`, `ProbabilityTheory.exists_isBayesianAOptimal_of_compact`, `ProbabilityTheory.exists_isBayesianAOptimal_witnesses`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Chaloner & Verdinelli 1995](https://doi.org/10.1214/ss/1177009939), *Bayesian Experimental Design: A Review*; [Alexanderian, Petra, Stadler & Ghattas 2014](https://doi.org/10.1137/130933381), *A-Optimal Design of Experiments for Infinite-Dimensional Bayesian Linear Inverse Problems with Regularized l0-Sparsification*; [Kiefer 1974](https://doi.org/10.1214/aos/1176342810), *General Equivalence Theory for Optimum Designs (Approximate Theory)*


### Bayesian Linear-Gaussian Optimal Experimental Design

`PaperLib.Statistics.OptimalDesign.BayesianLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/BayesianLinear.lean) · 76 public theorems · 13 definitions · 1,342 lines

Bayesian optimal experimental design for linear-Gaussian inverse problems $y = K c + \varepsilon$ with prior $c \sim \mathcal{N}(m_0, \Gamma_0)$ and independent noise $\varepsilon \sim \mathcal{N}(0, \Gamma_{\mathrm{n}})$ (Chaloner–Verdinelli 1995; Alexanderian, Gloor, and Ghattas 2016), reusing `PaperLib.Probability.Filtering.KalmanRecursion`, `PaperLib.InformationTheory.KullbackLeibler.MultivariateGaussian`, and `PaperLib.Analysis.Matrix.LogDet`.

**Main declarations**

- `ProbabilityTheory.bayesLinearPostCov`, `ProbabilityTheory.bayesLinearPostMean`, `ProbabilityTheory.bayesLinearPostMeanEuclid`, `ProbabilityTheory.bayesLinearPostCov_eq_kalmanMeasUpdateCov`, `ProbabilityTheory.bayesLinearPostCov_eq_inv_precision`, `ProbabilityTheory.inv_bayesLinearPostCov_eq_precision`, `ProbabilityTheory.bayesLinearPostMean_eq_mulVec_precision`.
- `ProbabilityTheory.stackedObsMatrix`, `ProbabilityTheory.blockDiagNoiseCov`, `ProbabilityTheory.stackedObsVec`, `ProbabilityTheory.seqBayesLinearPostCov`, `ProbabilityTheory.seqBayesLinearPostMean`, `ProbabilityTheory.seqBayesLinearPostCov_eq_stacked`, `ProbabilityTheory.seqBayesLinearPostMean_eq_stacked`.
- `ProbabilityTheory.bayesLinear_neg_log_joint_completion_of_squares`, `ProbabilityTheory.withDensity_multivariateGaussian_bayesLinear_eq_smul`, `ProbabilityTheory.inv_univ_smul_withDensity_multivariateGaussian_bayesLinear`.
- `ProbabilityTheory.bayesAOptCriterion`, `ProbabilityTheory.bayesDOptCriterion`, `ProbabilityTheory.bayesExpectedInfoGain`, `ProbabilityTheory.integral_norm_sq_bayesLinearPostMeanEuclid_eq_bayesAOptCriterion`, `ProbabilityTheory.integral_toReal_klDiv_bayesLinearPost_eq_bayesExpectedInfoGain`.
- `ProbabilityTheory.contDiff_bayesLinearPostCov`, `ProbabilityTheory.contDiff_bayesAOptCriterion_bayesLinearPostCov`, `ProbabilityTheory.contDiff_bayesDOptCriterion_bayesLinearPostCov`, `ProbabilityTheory.contDiff_bayesExpectedInfoGain_bayesLinearPostCov`, `ProbabilityTheory.bayesLinearPostCov_neg`, `ProbabilityTheory.bayesLinearPostCov_stackedObsMatrix_smul`, `ProbabilityTheory.bayesLinearPostCov_smul_sq`, `ProbabilityTheory.exists_coupled_fin_two_bayesLinear_strict_infoGain`, `ProbabilityTheory.exists_fin_two_snr_scaling_zero_counterexample`, `ProbabilityTheory.exists_fin_two_not_posSemidef_sub_of_not_posSemidef`, `ProbabilityTheory.exists_fin_two_inv_blockDiagNoiseCov_singular_ne`.

**Sources**: [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Chaloner & Verdinelli 1995](https://doi.org/10.1214/ss/1177009939), *Bayesian Experimental Design: A Review*; [Alexanderian, Petra, Stadler & Ghattas 2014](https://doi.org/10.1137/130933381), *A-Optimal Design of Experiments for Infinite-Dimensional Bayesian Linear Inverse Problems with Regularized l0-Sparsification*; [Lindley 1956](https://doi.org/10.1214/aoms/1177728069), *On a Measure of the Information Provided by an Experiment*


### Carathéodory Support Bounds for Information Matrices and Locally $D$-Optimal Designs

`PaperLib.Statistics.OptimalDesign.CaratheodorySupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/CaratheodorySupport.lean) · 4 public theorems · 0 definitions · 354 lines

This module establishes Carathéodory-type upper bounds on the number of support points needed to realize the Fisher information matrix of a discrete design under standard Lean axioms:

1. **General information-matrix representation bound**: Because the rank-one matrices `f x (f x)ᵀ` lie in the `p(p + 1) / 2`-dimensional real vector space of `p × p` real symmetric matrices (`p = |ι|`), every discrete design `ξ` admits a sub-design `ξ'` supported in `ξ.support` with the same information matrix and at most `p * (p + 1) / 2 + 1` support points.
2. **Supporting-hyperplane bound for locally $D$-optimal designs**: By the Kiefer–Wolfowitz equivalence theorem, the support of any locally $D$-optimal design `ξ_star` with `p ≥ 1` lies on the supporting hyperplane `trace (M(ξ_star)⁻¹ * A) = p`, which has dimension `p * (p + 1) / 2 - 1`. Applying Carathéodory's theorem inside that hyperplane reduces any locally $D$-optimal design to an equivalent locally $D$-optimal design supported on at most `p * (p + 1) / 2` points (at most `3` points when `p = 2`).

**Main declarations**

- `ProbabilityTheory.exists_infoMatrix_eq_card_le`.
- `ProbabilityTheory.exists_isLocallyDOptimal_card_le_fin`.
- `ProbabilityTheory.exists_isLocallyDOptimal_card_le`.
- `ProbabilityTheory.exists_isLocallyDOptimal_card_le_three`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Silvey 1980](https://doi.org/10.1007/978-94-009-5912-5), *Optimal Design*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Kiefer 1974](https://doi.org/10.1214/aos/1176342810), *General Equivalence Theory for Optimum Designs (Approximate Theory)*


### Convex Pareto Scalarization and Cook–Wong Compound Optimal Designs

`PaperLib.Statistics.OptimalDesign.CompoundDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/CompoundDesign.lean) · 8 public theorems · 2 definitions · 277 lines

Develops two-criterion convex Pareto scalarization under Slater's constraint qualification and instantiates it to Cook–Wong equivalence between constrained and compound optimal experimental designs on finite-support discrete designs.

**Main declarations**

- `Optimization.exists_paretoWeight_of_isMaxOn_constrained`, `Optimization.isMaxOn_constrained_of_compound`.
- `ProbabilityTheory.isConstrainedOptimalDesign`, `ProbabilityTheory.isConstrainedOptimalDesign_def`, `ProbabilityTheory.isConstrainedOptimalDesign_iff`, `ProbabilityTheory.isCompoundOptimalDesign`, `ProbabilityTheory.isCompoundOptimalDesign_def`, `ProbabilityTheory.isCompoundOptimalDesign_iff`.
- `ProbabilityTheory.exists_compoundOptimalDesign_of_constrained`, `ProbabilityTheory.isConstrainedOptimalDesign_of_compound`.

**Sources**: [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Cook & Wong 1994](https://doi.org/10.1080/01621459.1994.10476794), *On the Equivalence of Constrained and Compound Optimal Designs*


### Regularized $D$-Optimal Approximate Designs and Operator Effective Dimension

`PaperLib.Statistics.OptimalDesign.EffectiveDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/EffectiveDimension.lean) · 43 public theorems · 13 definitions · 771 lines

This module builds on `PaperLib.Statistics.OptimalDesign.Basic` and `PaperLib.Analysis.InnerProductSpace.PositivePerturbation` to develop coordinate-free operator foundations for ridge-regularized experimental design in real inner product spaces:

1. **Feature subspace and embedded feature vectors**: `ProbabilityTheory.featureSpan` and `ProbabilityTheory.featureVec`, capturing the finite-dimensional linear span of feature vectors over a finite candidate set `A : Finset X`.
2. **Coordinate-free design moment and ridge-regularized moment operators**: `ProbabilityTheory.designMomentOp` and `ProbabilityTheory.regDesignMomentOp`, their convexity, quadratic-form, subspace-invariance, Loewner lower-bound, strict-positivity, invertibility, and strictly positive determinant properties.
3. **Regularized $D$-optimal designs and compactness existence**: `ProbabilityTheory.regDOptObjective`, `ProbabilityTheory.IsRegDOptimalDesign`, and `ProbabilityTheory.exists_isRegDOptimalDesign_finset` via compactness of the probability simplex over any finite nonempty candidate set `A`.
4. **Operator effective dimension and $G$-optimal minimax design value**: `ProbabilityTheory.opEffectiveDimension` (with nonnegativity and dimension bound `0 ≤ d_eff(M, ρ) ≤ dim E`), `ProbabilityTheory.regDOptimalDesign`, `ProbabilityTheory.regDOptimalMomentOp`, `ProbabilityTheory.effectiveDimension`, `ProbabilityTheory.gOptimalDesignValue`, and explicit two-dimensional Euclidean witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`featureSpan`, `featureSpan_def`, `mem_featureSpan_of_mem`, `finiteDimensional_featureSpan`, `featureVec`, `featureVec_def`, `featureVec_apply`, `designMomentOp`, `designMomentOp_def`, `designMomentOp_apply`, `designMomentOp_eq_sum_of_support_subset`, `designMomentOp_dirac`, `designMomentOp_mix`, `designMomentOp_finsetComb`, `designMomentOp_empiricalFin`, `inner_designMomentOp_self`, `isSelfAdjoint_designMomentOp`, `designMomentOp_nonneg`, `designMomentOp_apply_mem_featureSpan`, `designMomentOp_apply_eq_zero_of_mem_orthogonal`, `regDesignMomentOp`, `regDesignMomentOp_def`, `regDesignMomentOp_apply`, `isSelfAdjoint_regDesignMomentOp`, `smul_one_le_regDesignMomentOp`, `isStrictlyPositive_regDesignMomentOp`, `isUnit_regDesignMomentOp`, `det_regDesignMomentOp_pos`, `regDOptObjective`, `regDOptObjective_def`, `IsRegDOptimalDesign`, `isRegDOptimalDesign_def`, `isRegDOptimalDesign_iff`, `exists_isRegDOptimalDesign_finset`, `opEffectiveDimension`, `opEffectiveDimension_def`, `opEffectiveDimension_zero`, `opEffectiveDimension_nonneg`, `opEffectiveDimension_le_finrank`, `regDOptimalDesign` …

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Caponnetto & De Vito 2006](https://doi.org/10.1007/s10208-006-0196-8), *Optimal Rates for the Regularized Least-Squares Algorithm*


### Harman–Pronzato Support-Point Elimination Criterion for $D$-Optimal Designs

`PaperLib.Statistics.OptimalDesign.HarmanPronzato` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/HarmanPronzato.lean) · 28 public theorems · 3 definitions · 636 lines

Formalizes the Harman–Pronzato (2007) support-point elimination theorem for locally $D$-optimal experimental designs:

1. **Threshold function** `harmanPronzatoConst`: $h_p(\varepsilon) = p\bigl(1 + \varepsilon/2 - \sqrt{\varepsilon(4 + \varepsilon - 4/p)}/2\bigr)$.
2. **Directional-variance excess** `dPricingViolationOn` and `dPricingViolation`: $\varepsilon(f, H) = \max_{x \in \mathcal{X}} \max\bigl(0,\, f(x)^{\top} H f(x) - |\iota|\bigr)$.
3. **Ellipsoid contact bound and support elimination**: For $M = M(\xi) \succ 0$ and $\varepsilon = \varepsilon(f, M^{-1})$, every vector $v$ with $v^{\top} M(\xi^*)^{-1} v = |\iota|$ satisfies $v^{\top} M^{-1} v \ge h_{|\iota|}(\varepsilon)$. Hence any $x$ with $f(x)^{\top} M^{-1} f(x) < h_{|\iota|}(\varepsilon)$ satisfies $\xi^*(x) = 0$ for every locally $D$-optimal design $\xi^*$.

**Public declarations** (extracted from source; the module docstring lists none)

`harmanPronzatoConst`, `harmanPronzatoConst_def`, `harmanPronzatoConst_zero`, `harmanPronzatoConst_one`, `harmanPronzatoConst_apply_zero`, `harmanPronzatoConst_pos`, `harmanPronzatoConst_nonneg`, `harmanPronzatoConst_lt_card`, `harmanPronzatoConst_le_card`, `harmanPronzatoConst_anti`, `dPricingViolationOn`, `dPricingViolation`, `dPricingViolationOn_def`, `dPricingViolation_def`, `dPricingViolationOn_empty`, `dPricingViolationOn_nonneg`, `dPricingViolation_nonneg`, `sub_le_dPricingViolationOn`, `quadForm_le_card_add_dPricingViolationOn`, `dPricingViolationOn_le_iff`, `dPricingViolation_le_iff`, `exists_eq_dPricingViolationOn_of_pos`, `dPricingViolationOn_pos_iff`, `dPricingViolationOn_eq_zero_iff`, `exists_quadForm_ge_card_of_inv_infoMatrix`, `quadForm_ge_harmanPronzatoConst_of_contact`, `quadForm_eq_card_of_mem_support_isLocallyDOptimal`, `eq_zero_of_isLocallyDOptimal_of_lt_harmanPronzatoConst`, `notMem_support_of_isLocallyDOptimal_of_lt_harmanPronzatoConst`, `eq_zero_of_isLocallyDOptimal_of_lt_harmanPronzatoConst_of_le`, `exists_harmanPronzato_elimination_witness`

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Harman & Pronzato 2006](https://doi.org/10.1016/j.spl.2006.05.014), *Improvements on removing nonoptimal support points in D-optimum design algorithms*


### Locally $K$-Optimal Designs, Rayleigh-Quotient Certificates, and Orthogonal-Symmetry Reduction

`PaperLib.Statistics.OptimalDesign.KOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/KOptimality.lean) · 28 public theorems · 4 definitions · 589 lines

This module builds on `PaperLib.Statistics.OptimalDesign.Basic` and `PaperLib.Analysis.Matrix.Perturbation` to develop the theory of locally $K$-optimal approximate experimental designs, which minimize the Euclidean spectral condition number $\kappa_2(M(\xi)) = \lambda_{\max}(M(\xi)) / \lambda_{\min}(M(\xi))$ over finite-support designs with positive-definite Fisher information matrix:

1. **Pushforward designs and finite symmetry averaging**: `ProbabilityTheory.DiscreteDesign.map` pushes a discrete design forward along any map $\sigma : \mathcal{X} \to \mathcal{Y}$ with exact information-matrix functoriality and linear-equivariance congruence $M_g(\sigma_* \xi) = Q M_f(\xi) Q^{\top}$, while `ProbabilityTheory.DiscreteDesign.symmAverage` averages pushforwards uniformly over any finite nonempty index type $G$.
2. **Extended design condition number and locally $K$-optimal designs**: `ProbabilityTheory.designCondNumber` extends `Matrix.l2CondNumber` to `WithTop ℝ` by assigning `⊤` outside the positive-definite cone, guarding Mathlib's singular inverse totalization and characterizing `ProbabilityTheory.IsLocallyKOptimal` via unconditional minimization over all discrete designs.
3. **Spectral `l2CondNumber` bridges via Rayleigh quotients**: Eigenvalue-ratio representation $\kappa_2(A) = \lambda_0(A) / \lambda_{|\iota|-1}(A)$, upper and lower Rayleigh-quotient bounds, exact attainment, and the isotropic characterization $\kappa_2(A) = 1 \iff \exists c > 0,\; A = c I$.
4. **Rayleigh-quotient $K$-optimality certificate, support localization, and orthogonal symmetrization**: Pointwise squared inner-product bounds against extremal unit vectors certify local $K$-optimality and localize the support of every design achieving condition number at most $L / \mu$, while averaging along an orthogonally equivariant group action preserves positive definiteness and never increases $\kappa_2(M(\xi))$.

**Main declarations**

- `ProbabilityTheory.DiscreteDesign.map`, `ProbabilityTheory.DiscreteDesign.symmAverage`, `ProbabilityTheory.infoMatrix_map`, `ProbabilityTheory.infoMatrix_map_of_mulVec`, `ProbabilityTheory.infoMatrix_symmAverage`.
- `ProbabilityTheory.designCondNumber`, `ProbabilityTheory.one_le_designCondNumber`, `ProbabilityTheory.IsLocallyKOptimal`, `ProbabilityTheory.isLocallyKOptimal_iff_designCondNumber_le`.
- `ProbabilityTheory.l2CondNumber_eq_eigenvalues₀_div`, `ProbabilityTheory.l2CondNumber_le_of_rayleigh`, `ProbabilityTheory.le_l2CondNumber_of_rayleigh`, `ProbabilityTheory.l2CondNumber_eq_of_rayleigh_attained`, `ProbabilityTheory.l2CondNumber_eq_one_iff`.
- `ProbabilityTheory.isLocallyKOptimal_of_rayleigh`, `ProbabilityTheory.support_subset_of_l2CondNumber_le_of_rayleigh`, `ProbabilityTheory.support_subset_of_isLocallyKOptimal_of_rayleigh`, `ProbabilityTheory.infoMatrix_symmAverage_posDef`, `ProbabilityTheory.l2CondNumber_infoMatrix_symmAverage_le`, `ProbabilityTheory.IsLocallyKOptimal.symmAverage`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Silvey 1980](https://doi.org/10.1007/978-94-009-5912-5), *Optimal Design*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Locally $D$-Optimal Designs, Kiefer–Wolfowitz Equivalence, and Wynn Recursion Bounds

`PaperLib.Statistics.OptimalDesign.KieferWolfowitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/KieferWolfowitz.lean) · 17 public theorems · 2 definitions · 747 lines

This module builds on `PaperLib.Statistics.OptimalDesign.Basic` to develop:

1. **Locally $D$-optimal designs and the Kiefer–Wolfowitz equivalence theorem**: A finite-support design $\xi^*$ with $M(\xi^*) \succ 0$ is locally $D$-optimal for $f : \mathcal{X} \to \mathbb{R}^{\iota}$ if and only if $f(x)^{\top} M(\xi^*)^{-1} f(x) \le |\iota|$ for every $x \in \mathcal{X}$. The optimal information matrix $M(\xi^*)$ is unique, and a locally $D$-optimal design exists whenever $\mathcal{X}$ is compact and $f$ is continuous with spanning image.
2. **Deterministic Wynn recursion inequalities**: Uniform bounding constants $\gamma, \kappa > 0$ on compact regression families, small-oscillation exclusion for directional-variance maximizers, and the discrete decay-recursion threshold.
3. **Empirical information matrices and the rank-one determinant increment**: The totalized empirical Fisher information matrix `empiricalInfoMatrix`, the rank-one matrix determinant lemma $\det(M + c u u^{\top}) = \det(M) (1 + c \, u^{\top} M^{-1} u)$, and the exact one-step log-determinant increment along empirical updates.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsLocallyDOptimal`, `PaperLib.ProbabilityTheory.isLocallyDOptimal_iff`.
- `PaperLib.ProbabilityTheory.isLocallyDOptimal_iff_quadForm_le_card`, `PaperLib.ProbabilityTheory.IsLocallyDOptimal.infoMatrix_eq`, `PaperLib.ProbabilityTheory.exists_isLocallyDOptimal_of_compact`.
- `PaperLib.ProbabilityTheory.exists_norm_le_and_quadForm_ge_of_compact`, `PaperLib.ProbabilityTheory.notMem_of_isMaxOn_quadForm_of_osc_le`, `PaperLib.ProbabilityTheory.eventually_le_of_decay_step`.
- `PaperLib.ProbabilityTheory.empiricalInfoMatrix`, `PaperLib.ProbabilityTheory.empiricalInfoMatrix_def`, `PaperLib.ProbabilityTheory.empiricalInfoMatrix_eq_infoMatrix`, `PaperLib.ProbabilityTheory.empiricalInfoMatrix_posDef_of_ge`, `PaperLib.ProbabilityTheory.det_add_smul_elemInfoMatrix`, `PaperLib.ProbabilityTheory.log_det_empiricalInfoMatrix_succ_sub`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Silvey 1980](https://doi.org/10.1007/978-94-009-5912-5), *Optimal Design*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Kiefer & Wolfowitz 1960](https://doi.org/10.4153/cjm-1960-030-4), *The Equivalence of Two Extremum Problems*; [Wynn 1970](https://doi.org/10.1214/aoms/1177696809), *The Sequential Generation of $D$-Optimum Experimental Designs*


### Latin Hypercube and Symmetric Latin Hypercube Designs

`PaperLib.Statistics.OptimalDesign.LatinHypercube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/LatinHypercube.lean) · 81 public theorems · 11 definitions · 956 lines

This module develops the combinatorial and geometric theory of Latin hypercube designs (McKay–Beckman–Conover 1979) and symmetric Latin hypercube designs (Ye–Li–Sudjianto 2000) for space-filling computer experiments on hyperrectangles under standard Lean axioms:

1. **Discrete Latin hypercube designs and marginal stratification**: `ProbabilityTheory.IsLatinHypercube` characterizes $N$-run designs $L : \mathrm{Fin}\,N \to \iota \to \mathrm{Fin}\,N$ whose coordinate projections are bijections, with equivalences to coordinate injectivity, surjectivity, unique stratum occupancy, and unit marginal stratum counts, marginal sum invariance `sum_apply_of_isLatinHypercube`, the permutation parametrization `latinHypercubeEquivPerm` of cardinality $(N!)^{|\iota|}$, the two-dimensional rook-placement characterization `isLatinHypercube_fin_two_iff_unique_row_col`, and the decomposition bridge to `IsLatinSquare`.
2. **Symmetric Latin hypercube designs**: `ProbabilityTheory.IsSymmetricLatinHypercube` imposes antipodal index-reversal equivariance $L(\mathrm{rev}(i), j) = \mathrm{rev}(L(i, j))$, equivalent to the index-complement identity $L(\mathrm{rev}(i), j) + L(i, j) = N - 1$. Every run size and dimension admits the canonical `diagonalLatinHypercube`, every odd-run symmetric design places its middle run in the center stratum (`apply_mid_eq_mid_of_isSymmetricLatinHypercube`), and three-run cyclic designs witness strict inclusion inside `IsLatinHypercube`.
3. **Continuous stratified box realizations and minimum pairwise Euclidean separation**: `ProbabilityTheory.stratifiedBoxSample` and `ProbabilityTheory.centeredBoxSample` map discrete designs into $[b_{\min}, b_{\max}] \subseteq \mathbb{R}^{\iota}$, satisfying box containment, exact half-open marginal stratum occupancy, $O(1/N)$ boundary proximity, antipodal reflection symmetry, and exact midpoint sample mean. Using `ProbabilityTheory.minPairwiseSquaredDist`, the four-run knight-move symmetric Latin hypercube design on $[0, 1]^2$ achieves squared separation $5 / 16 > 1 / 8$, strictly dominating the diagonal design and attaining the global maximum over all four-run two-dimensional Latin hypercube designs.

**Main declarations**

- `ProbabilityTheory.IsLatinHypercube`, `ProbabilityTheory.isLatinHypercube_def`, `ProbabilityTheory.isLatinHypercube_iff`, `ProbabilityTheory.isLatinHypercube_iff_existsUnique`, `ProbabilityTheory.sum_apply_of_isLatinHypercube`, `ProbabilityTheory.latinHypercubeEquivPerm`, `ProbabilityTheory.card_latinHypercube`, `ProbabilityTheory.lhsGridIndicator`, `ProbabilityTheory.isLatinHypercube_fin_two_iff_unique_row_col`, `ProbabilityTheory.isLatinSquare_iff_isLatinHypercube`.
- `ProbabilityTheory.IsSymmetricLatinHypercube`, `ProbabilityTheory.isSymmetricLatinHypercube_def`, `ProbabilityTheory.isSymmetricLatinHypercube_iff`, `ProbabilityTheory.isSymmetricLatinHypercube_iff_val_add`, `ProbabilityTheory.diagonalLatinHypercube`, `ProbabilityTheory.isSymmetricLatinHypercube_diagonalLatinHypercube`, `ProbabilityTheory.apply_mid_eq_mid_of_isSymmetricLatinHypercube`, `ProbabilityTheory.exists_isLatinHypercube_not_isSymmetricLatinHypercube`.
- `ProbabilityTheory.stratifiedBoxSample`, `ProbabilityTheory.centeredBoxSample`, `ProbabilityTheory.stratifiedBoxSample_mem_Icc`, `ProbabilityTheory.centeredBoxSample_mem_Icc`, `ProbabilityTheory.existsUnique_mem_stratum_of_isLatinHypercube`, `ProbabilityTheory.exists_dist_lower_le_div_of_isLatinHypercube`, `ProbabilityTheory.exists_dist_upper_le_div_of_isLatinHypercube`, `ProbabilityTheory.centeredBoxSample_rev_add_of_isSymmetricLatinHypercube`, `ProbabilityTheory.mean_centeredBoxSample_of_isLatinHypercube`, `ProbabilityTheory.mean_centeredBoxSample_of_isSymmetricLatinHypercube`.
- `ProbabilityTheory.minPairwiseSquaredDist`, `ProbabilityTheory.minPairwiseSquaredDist_le_norm_sub_sq`, `ProbabilityTheory.minPairwiseSquaredDist_le`, `ProbabilityTheory.minPairwiseSquaredDist_le_five_div_sixteen_of_isLatinHypercube`, `ProbabilityTheory.exists_slhs_gt_lhs_minPairwiseSquaredDist`.

**Sources**: [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [McKay, Beckman & Conover 1979](https://doi.org/10.2307/1268522), *A Comparison of Three Methods for Selecting Values of Input Variables in the Analysis of Output from a Computer Code*; [Ye, Li & Sudjianto 2000](https://doi.org/10.1016/s0378-3758(00)00105-1), *Algorithmic construction of optimal symmetric Latin hypercube designs*


### Linear-Gaussian Bayesian Experimental Design: MMSE Risk and Mutual Information

`PaperLib.Statistics.OptimalDesign.LinearGaussianDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/LinearGaussianDesign.lean) · 18 public theorems · 2 definitions · 1,118 lines

This module connects Bayesian $A$-optimality and $D$-optimality to statistical decision theory and information theory for linear-Gaussian observation models $Y = F \Theta + E$:

1. **Joint Gaussian law and Woodbury posterior equivalence**: `ProbabilityTheory.hasLaw_linearGaussianJoint`, `ProbabilityTheory.linearGaussianJointCov_gaussianCondCov_eq`, and `ProbabilityTheory.linearGaussianJointMean_gaussianCondMean_eq` identify the joint law of $(\Theta, Y)$ and equate its Schur-complement conditional covariance and regression mean with the Woodbury posterior precision $\Lambda_0 + F^{\top} R^{-1} F$ and posterior mean.
2. **MMSE risk equivalence**: `ProbabilityTheory.integral_norm_sub_condExp_gaussianJoint` and `ProbabilityTheory.mmseGiven_linearGaussian_eq_bayesACriterion` prove that the conditional-expectation total mean-square error $\mathbb{E}[\|A \Theta - \mathbb{E}[A \Theta \mid Y]\|^2] = d \cdot \mathrm{mmseGiven}$ equals `bayesACriterion Λ₀ (Aᵀ * A) τ f ξ` (for `d ≥ 1`, and `0` when `d = 0`).
3. **Gaussian mutual information = Bayesian $D$-gain**: building on the closed-form multivariate Gaussian KL divergence in `PaperLib.InformationTheory.KullbackLeibler.MultivariateGaussian`, `InformationTheory.toReal_mutualInfoRV_gaussian` evaluates Gaussian mutual information via the Schur-complement determinant ratio, and `InformationTheory.toReal_mutualInfoRV_linearGaussian_empiricalFin` proves $I(\Theta; Y) = \frac{1}{2} (\log \det M_{\mathrm{post}} - \log \det \Lambda_0)$.

**Main declarations**

- `ProbabilityTheory.linearGaussianJointMean`, `ProbabilityTheory.linearGaussianJointCov`, `ProbabilityTheory.hasLaw_linearGaussianJoint`, `ProbabilityTheory.linearGaussianJointCov_gaussianCondCov_eq`, `ProbabilityTheory.linearGaussianJointMean_gaussianCondMean_eq`.
- `ProbabilityTheory.integral_norm_sub_condExp_gaussianJoint`, `ProbabilityTheory.mmseGiven_gaussianJoint_eq_trace`, `ProbabilityTheory.mmseGiven_linearGaussian_eq_bayesACriterion`, `ProbabilityTheory.mmseGiven_linearGaussian_empiricalFin_eq_bayesACriterion`.
- `InformationTheory.mutualInfoRV_gaussian_ne_top`, `InformationTheory.toReal_mutualInfoRV_gaussian`, `InformationTheory.toReal_mutualInfoRV_linearGaussian_eq`, `InformationTheory.toReal_mutualInfoRV_linearGaussian_empiricalFin`.

**Sources**: [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Lindley 1956](https://doi.org/10.1214/aoms/1177728069), *On a Measure of the Information Provided by an Experiment*; [Chaloner & Verdinelli 1995](https://doi.org/10.1214/ss/1177009939), *Bayesian Experimental Design: A Review*


### General Measure-Valued $D$- and $G$-Optimal Designs and Kiefer–Wolfowitz Equivalence

`PaperLib.Statistics.OptimalDesign.MeasureKieferWolfowitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/MeasureKieferWolfowitz.lean) · 32 public theorems · 11 definitions · 647 lines

Extends `PaperLib.Statistics.OptimalDesign.KieferWolfowitz` with discrete support saturation, locally $c$- and $G$-optimal discrete designs (`IsLocallyCOptimal`, `IsLocallyGOptimal`) and $D$- and $G$-equivalence, and Borel probability-measure Fisher information (`designInfoMatrix`) with measure-valued Kiefer–Wolfowitz equivalence, uniqueness, and existence on compact spaces.

**Main declarations**

- `ProbabilityTheory.isLocallyDOptimal_support_quadForm_eq_card`, `IsLocallyCOptimal*`, `IsLocallyGOptimal*`, `iSup_quadForm_ge_card`, `isLocallyDOptimal_iff_isLocallyGOptimal`.
- `ProbabilityTheory.designInfoMatrix*`, `integrable_elemInfoMatrix_of_continuous`, `trace_mul_designInfoMatrix`, `sum_quadForm_inv_designInfoMatrix_eq_card`.
- `ProbabilityTheory.IsDOptimalMeasure*`, `IsGOptimalMeasure*`, `isDOptimalMeasure_*`, `isDOptimalMeasure_iff_isGOptimalMeasure`, `exists_isDOptimalMeasure_of_compact`, witnesses.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Silvey 1980](https://doi.org/10.1007/978-94-009-5912-5), *Optimal Design*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Kiefer & Wolfowitz 1960](https://doi.org/10.4153/cjm-1960-030-4), *The Equivalence of Two Extremum Problems*; [Kiefer 1974](https://doi.org/10.1214/aos/1176342810), *General Equivalence Theory for Optimum Designs (Approximate Theory)*


### Multiplicative $D$-Optimality Algorithm, Pukelsheim Bound, and Weighted PSD `log det` Inequality

`PaperLib.Statistics.OptimalDesign.Multiplicative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/Multiplicative.lean) · 21 public theorems · 5 definitions · 779 lines

Flags: 2 formalization caveats

Theory for the Silvey–Titterington–Torsney multiplicative $D$-optimality algorithm, Pukelsheim's $D$-efficiency lower bound, and supporting matrix and information-theoretic inequalities.

**Main declarations**

- `Matrix.log_det_sub_log_det_ge_sum_trace_inv_mul_log`, `Matrix.not_log_det_sub_log_det_ge_of_zero_weight`: weighted PSD `log det` inequality and zero-weight sharpness witness.
- `InformationTheory.sum_abs_le_sqrt_two_mul_sum_mul_log`: finite-alphabet real-sum Pinsker bound.
- `ProbabilityTheory.dEfficiency`, `ProbabilityTheory.dEfficiency_def`, `ProbabilityTheory.dEfficiency_nonneg`, `ProbabilityTheory.dEfficiency_self`, `ProbabilityTheory.pukelsheim_dEfficiency_ge_div`: Pukelsheim's $D$-efficiency lower bound.
- `ProbabilityTheory.dOptimalStep`, `ProbabilityTheory.dOptimalStep_of_not`, `ProbabilityTheory.dOptimalStep_apply`, `ProbabilityTheory.dOptimalStep_support_subset`, `ProbabilityTheory.infoMatrix_dOptimalStep_posDef`, `ProbabilityTheory.dOptimalIter`, `ProbabilityTheory.dOptimalIter_zero`, `ProbabilityTheory.dOptimalIter_succ`, `ProbabilityTheory.dOptimalIter_support_subset`, `ProbabilityTheory.infoMatrix_dOptimalIter_posDef`, `ProbabilityTheory.card_mul_sum_dOptimalStep_mul_log_le_sub`, `ProbabilityTheory.log_det_infoMatrix_le_dOptimalStep`, `ProbabilityTheory.monotone_log_det_infoMatrix_dOptimalIter`, `ProbabilityTheory.log_det_infoMatrix_dOptimalIter_le`, `ProbabilityTheory.tendsto_dOptimalIter_l1_diff_zero`, `ProbabilityTheory.dOptimalIter_finTwo_witness`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Silvey 1980](https://doi.org/10.1007/978-94-009-5912-5), *Optimal Design*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Silvey, Titterington & Torsney 1978](https://doi.org/10.1080/03610927808827719), *An algorithm for optimal designs on a design space*


### Continuous Information Matrices and Empirical Sampling Convergence

`PaperLib.Statistics.OptimalDesign.SamplingApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/SamplingApproximation.lean) · 11 public theorems · 4 definitions · 348 lines

General building blocks for continuous experimental design information matrices and empirical sampling approximation in probability:

1. **Finite-sample optimal weight existence**: `ProbabilityTheory.exists_max_det_discreteDesign_fin` proves that for any nonempty finite set of regression vectors `v : Fin N → ι → ℝ` (`0 < N`), the determinant `(infoMatrix v w).det` attains its maximum over `DiscreteDesign (Fin N)` by compactness of the standard simplex.
2. **Continuous information matrices and operator-norm integrability**: `ProbabilityTheory.contInfoMatrix` defines the Fisher information matrix `∫ x, w x • elemInfoMatrix (f x) ∂μ` of a continuous design density `w` against a reference measure `μ` (under `Matrix.Norms.L2Operator`), with entrywise evaluation, symmetry, positive semidefiniteness, the rank-one operator-norm bound `norm_elemInfoMatrix_le_dotProduct`, and the bounded-density integrability criterion `integrable_smul_elemInfoMatrix_of_bounded`.
3. **Banach-space empirical averages and continuous mapping in probability**: `ProbabilityTheory.tendstoInMeasure_empirical_average_of_iid`, `ProbabilityTheory.tendstoInMeasure_continuous_comp_const`, and `ProbabilityTheory.tendstoInMeasure_prodMk` combine Etemadi's strong law of large numbers with continuous mapping in probability at constant limits.
4. **Concrete non-vacuity witness**: `ProbabilityTheory.exists_contInfoMatrix_empirical_witness` inhabits continuous information matrix evaluation and empirical-average convergence in probability on `Bool`.

**Main declarations**

- `ProbabilityTheory.exists_max_det_discreteDesign_fin`.
- `ProbabilityTheory.contInfoMatrix`, `ProbabilityTheory.contInfoMatrix_def`, `ProbabilityTheory.contInfoMatrix_apply`, `ProbabilityTheory.contInfoMatrix_isHermitian`, `ProbabilityTheory.contInfoMatrix_posSemidef`, `ProbabilityTheory.norm_elemInfoMatrix_le_dotProduct`, `ProbabilityTheory.integrable_smul_elemInfoMatrix_of_bounded`.
- `ProbabilityTheory.tendstoInMeasure_empirical_average_of_iid`, `ProbabilityTheory.tendstoInMeasure_continuous_comp_const`, `ProbabilityTheory.tendstoInMeasure_prodMk`, `ProbabilityTheory.exists_contInfoMatrix_empirical_witness`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Convergence of the Adaptive Wynn Algorithm for Locally $D$-Optimal Designs

`PaperLib.Statistics.OptimalDesign.WynnConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/OptimalDesign/WynnConvergence.lean) · 7 public theorems · 1 definitions · 981 lines

This module proves the deterministic and almost-sure convergence of the adaptive Wynn sequential design algorithm (Freise–Gaffke–Schwabe 2019, Corollary 3.2) under standard Lean axioms:

1. **Adaptive Wynn paths**: `ProbabilityTheory.IsAdaptiveWynnPath` characterizes paths $x : \mathbb{N} \to \mathcal{X}$ starting from a uniformly positive-definite initial design of size $n_{\mathrm{st}} \ge 1$ and selecting $x_{n+1} \in \arg\max_{z \in \mathcal{X}} f(\theta_n, z)^{\top} M_n(f(\theta_n), x)^{-1} f(\theta_n, z)$ for all $n \ge n_{\mathrm{st}}$.
2. **Spectral regularization and perturbation bounds**: Spectral expansion of $(A + \varepsilon I)^{-1}$ yields a uniform regularized directional-variance lower bound whenever the smallest eigenvalue of $A$ drops below $\delta > 0$, together with operator-norm quadratic-form perturbation bounds.
3. **Pathwise and almost-sure convergence**: When $\mathcal{X}$ is compact and nonempty, $f : \Theta \times \mathcal{X} \to \mathbb{R}^{\iota}$ is continuous, $\mathrm{span}(\mathrm{range}(f(\bar{\theta}))) = \mathbb{R}^{\iota}$, and $\theta_n \to \bar{\theta}$, every adaptive Wynn path satisfies $M_n(f(\bar{\theta}), x) \to M(\xi^*)$ and $M_n(f(\tilde{\theta}_n), x) \to M(\xi^*)$ for any consistent plug-in sequence $\tilde{\theta}_n \to \bar{\theta}$, where $M(\xi^*)$ is the unique locally $D$-optimal information matrix at $\bar{\theta}$.

**Main declarations**

- `ProbabilityTheory.IsAdaptiveWynnPath`, `ProbabilityTheory.isAdaptiveWynnPath_def`, `ProbabilityTheory.isAdaptiveWynnPath_iff`, `ProbabilityTheory.exists_adaptiveWynnPath`.
- `ProbabilityTheory.tendsto_infoMatrix_empirical_of_isAdaptiveWynnPath`, `ProbabilityTheory.tendsto_plugIn_infoMatrix_of_isAdaptiveWynnPath`, `ProbabilityTheory.ae_tendsto_plugIn_infoMatrix_of_isAdaptiveWynnPath`, `ProbabilityTheory.exists_isAdaptiveWynnPath_witness`.

**Sources**: [Pukelsheim 2006](https://doi.org/10.1137/1.9780898719109), *Optimal Design of Experiments*; [Silvey 1980](https://doi.org/10.1007/978-94-009-5912-5), *Optimal Design*; [Atkinson, Donev & Tobias 2007](https://doi.org/10.1093/oso/9780199296590.001.0001), *Optimum Experimental Designs, with SAS*; [Wynn 1970](https://doi.org/10.1214/aoms/1177696809), *The Sequential Generation of $D$-Optimum Experimental Designs*; [Kiefer & Wolfowitz 1960](https://doi.org/10.4153/cjm-1960-030-4), *The Equivalence of Two Extremum Problems*


