# Consensus Based

Area `PaperLib.Optimization.ConsensusBased` of DeepMind's PaperLib: 6 modules, 199 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 65 | Consensus-Based Optimization: Softmin Laplace Principle and Euler–Maruyama Dynamics |
| `Benchmarks` | 46 | Multi-Modal Benchmark Landscapes for Global Optimization |
| `FornasierKlockRiedl` | 9 | Quantitative Global Convergence of Isotropic Consensus-Based Optimization |
| `LaplacePrinciple` | 33 | Localized Gibbs Partition Functions, Consensus Centroids, and the Laplace Principle |
| `SoftQuantileConsensus` | 27 | Soft-Quantile Consensus Mappings and Moment Stability |
| `WeightedCovariance` | 19 | Weighted Empirical Covariance Matrices and Gibbs–Boltzmann Second-Moment Concentration |

### Consensus-Based Optimization: Softmin Laplace Principle and Euler–Maruyama Dynamics

`PaperLib.Optimization.ConsensusBased.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConsensusBased/Basic.lean) · 65 public theorems · 17 definitions · 1,447 lines

Flags: 1 formalization caveat

This module develops the standard Lean axioms analytical and probabilistic foundations of consensus-based optimization (CBO) on Euclidean space `EuclideanSpace ℝ (Fin d)`:

1. **Empirical Gibbs–Boltzmann softmin and zero-temperature centroid limit**: the finite-ensemble consensus point `ConsensusBased.softminPoint`, convex-hull containment, continuity and Borel measurability, the empirical minimizer index set `ConsensusBased.empiricalMinSet` and centroid `ConsensusBased.empiricalMinCentroid`, and convergence as `β → +∞`.
2. **Mean-field Gibbs weighted average, regularity classes, and Laplace principles**: the continuum Gibbs weighted average `ConsensusBased.meanFieldSoftmin`, the nonasymptotic quantitative Laplace principle (`ConsensusBased.norm_meanFieldSoftmin_sub_le`), Fornasier–Klock–Riedl objective regularity (`ConsensusBased.IsFKRRegularObjective`), well-prepared initial laws (`ConsensusBased.IsWellPreparedInitialLaw`), contractive isotropic parameters (`ConsensusBased.IsWellPreparedIsotropicParams`), and the asymptotic Laplace limit (`ConsensusBased.tendsto_meanFieldSoftmin_atTop`).
3. **Diffusion operators, Euler–Maruyama particle trajectories, and law invariance**: isotropic and anisotropic diffusion matrices, general and isotropic multi-step Euler–Maruyama trajectories and their finite-horizon representation `ConsensusBased.isotropicEulerMaruyamaFin`, consensus stationarity, constant-objective reflection symmetry, three-term Markov probability bounds (`ConsensusBased.fkrSuccessProbBound`), and law invariance onto the canonical product measure `ConsensusBased.cboCanonicalLaw`.

**Main declarations**

- `ConsensusBased.softminPoint`, `ConsensusBased.softminPoint_const`, `ConsensusBased.softminPoint_fin_one`, `ConsensusBased.softminPoint_mem_convexHull`, `ConsensusBased.continuous_softminPoint`, `ConsensusBased.measurable_softminPoint`, `ConsensusBased.empiricalMinSet`, `ConsensusBased.empiricalMinCentroid`, `ConsensusBased.tendsto_softminPoint_empiricalMinCentroid`, `ConsensusBased.tendsto_softminPoint_of_unique_empiricalMin`: empirical softmin consensus point and zero-temperature ground-state centroid convergence.
- `ConsensusBased.meanFieldSoftmin`, `ConsensusBased.meanFieldSoftmin_dirac`, `ConsensusBased.norm_meanFieldSoftmin_sub_le`, `ConsensusBased.IsFKRRegularObjective`, `ConsensusBased.isFKRRegularObjective_const_mul_norm_sq`, `ConsensusBased.isFKRRegularObjective_norm_sq`, `ConsensusBased.IsWellPreparedInitialLaw`, `ConsensusBased.isWellPreparedInitialLaw_dirac`, `ConsensusBased.isWellPreparedInitialLaw_stdGaussian`, `ConsensusBased.isWellPreparedInitialLaw_map_add_stdGaussian`, `ConsensusBased.IsWellPreparedIsotropicParams`, `ConsensusBased.exists_horizon_isWellPreparedIsotropicParams`, `ConsensusBased.tendsto_meanFieldSoftmin_atTop`: mean-field Gibbs average, regularity and moment witnesses, and quantitative and asymptotic Laplace principles.
- `ConsensusBased.isotropicDiffusionMatrix`, `ConsensusBased.anisotropicDiffusionMatrix`, `ConsensusBased.eulerMaruyamaStep`, `ConsensusBased.eulerMaruyamaIterates`, `ConsensusBased.isotropicEulerMaruyamaIterates`, `ConsensusBased.isotropicEulerMaruyamaFin`, `ConsensusBased.isotropicEulerMaruyamaIterates_eq_fin`, `ConsensusBased.isotropicEulerMaruyamaFin_const`, `ConsensusBased.isotropicEulerMaruyamaIterates_const`, `ConsensusBased.isotropicEulerMaruyamaFin_fin_one`, `ConsensusBased.continuous_isotropicEulerMaruyamaFin`, `ConsensusBased.isotropicEulerMaruyamaFin_const_obj_reflect`: CBO diffusion matrices and Euler–Maruyama trajectories.
- `ConsensusBased.empiricalMean`, `ConsensusBased.fkrSuccessProbBound`, `ConsensusBased.fkrSuccessProbBound_le_one`, `ConsensusBased.tendsto_fkrSuccessProbBound_atBot`, `ConsensusBased.eventually_fkrSuccessProbBound_neg`, `ConsensusBased.tendsto_fkrSuccessProbBound_linear_atBot`, `ConsensusBased.norm_sub_sq_le_three_mul_add`, `ConsensusBased.fkrSuccessProbBound_le_prob_of_decomposition`, `ConsensusBased.fkrSuccessProbBound_le_prob_of_three_term_errors`, `ConsensusBased.cboCanonicalSpace`, `ConsensusBased.cboCanonicalLaw`, `ConsensusBased.hasLaw_cboCanonicalLaw`, `ConsensusBased.prob_isotropicEulerMaruyamaIterates_eq_canonical`: empirical mean, three-term Markov probability decomposition, canonical product law, and trajectory law invariance.

**Literature-linked results**

- *theorem, exact match* — Empirical and mean-field Gibbs–Boltzmann softmin centroids, zero-temperature minimizer limits, Fornasier–Klock–Riedl regularity predicates, Euler–Maruyama particle dynamics, and law invariance. (65 declarations; Pinnau, Totzeck, Tse & Martin 2017; Fornasier, Klock & Riedl 2024; Carrillo, Jin, Li & Zhu 2021; Ha, Jin & Kim 2020)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Pinnau, Totzeck, Tse & Martin 2017](https://doi.org/10.1142/s0218202517400061), *A consensus-based model for global optimization and its mean-field limit*; [Fornasier, Klock & Riedl 2024](https://doi.org/10.1137/22m1527805), *Consensus-Based Optimization Methods Converge Globally*; [Carrillo, Jin, Li & Zhu 2021](https://doi.org/10.1051/cocv/2020046), *A consensus-based global optimization method for high dimensional machine learning problems*; [Ha, Jin & Kim 2020](https://doi.org/10.1142/s0218202520500463), *Convergence of a first-order consensus-based global optimization algorithm*


### Multi-Modal Benchmark Landscapes for Global Optimization

`PaperLib.Optimization.ConsensusBased.Benchmarks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConsensusBased/Benchmarks.lean) · 46 public theorems · 6 definitions · 735 lines

Canonical global optimization test landscapes on `EuclideanSpace ℝ (Fin d)` and finite multi-modal minimum envelopes over additive groups, providing standard non-convex benchmark objectives for consensus-based and metaheuristic global optimization:

1. **Rastrigin coordinate and dimension-normalized Rastrigin landscape**: `Optimization.rastriginCoord` ($t \mapsto t^2 - 10 \cos(2\pi t)$) and `Optimization.rastriginNormalized` ($x \mapsto \frac{1}{d} \sum_{i=1}^d (x_i^2 - 10 \cos(2\pi x_i))$), with $C^\infty$ regularity, global lower bound $-10$ attained uniquely at $0$ for $d \ge 1$, non-convexity, and strict suboptimal local minima away from the origin.
2. **Standard Ackley landscape**: `Optimization.ackleyStandard`, with continuity in all dimensions, nonnegativity and unique global minimizer at $0$ for $d \ge 1$, conical non-differentiability at the origin, and non-convexity.
3. **Finite multi-modal minimum envelope**: `Optimization.multimodalMin` ($x \mapsto \min_{k \in \iota} F(x - \bar{x}_k)$) over nonempty finite center families in an additive group $E$, characterizing attainment, global minimum value $F(0)$, the exact global minimizer locus $\mathrm{range}(\mathrm{centers})$, cardinality $|\iota|$ under injective centers, continuity on topological additive groups, and concrete specializations to `rastriginNormalized` and `ackleyStandard`.

**Main declarations**

- `Optimization.rastriginCoord`, `Optimization.rastriginCoord_def`, `Optimization.rastriginCoord_zero`, `Optimization.rastriginCoord_neg`, `Optimization.neg_ten_le_rastriginCoord`, `Optimization.rastriginCoord_eq_neg_ten_iff`, `Optimization.contDiff_rastriginCoord`, `Optimization.not_convexOn_rastriginCoord`, `Optimization.exists_isLocalMin_rastriginCoord_Ioo`.
- `Optimization.rastriginNormalized`, `Optimization.rastriginNormalized_def`, `Optimization.rastriginNormalized_neg`, `Optimization.contDiff_rastriginNormalized`, `Optimization.continuous_rastriginNormalized`, `Optimization.rastriginNormalized_zero`, `Optimization.neg_ten_le_rastriginNormalized`, `Optimization.rastriginNormalized_eq_neg_ten_iff`, `Optimization.isMinOn_rastriginNormalized_univ`, `Optimization.not_convexOn_rastriginNormalized`, `Optimization.exists_strict_localMin_rastriginNormalized`.
- `Optimization.ackleyStandard`, `Optimization.ackleyStandard_def`, `Optimization.ackleyStandard_neg`, `Optimization.continuous_ackleyStandard`, `Optimization.ackleyStandard_zero`, `Optimization.ackleyStandard_nonneg`, `Optimization.ackleyStandard_eq_zero_iff`, `Optimization.isMinOn_ackleyStandard_univ`, `Optimization.not_differentiableAt_ackleyStandard_zero`, `Optimization.not_convexOn_ackleyStandard`.
- `Optimization.multimodalMin`, `Optimization.multimodalMin_def`, `Optimization.multimodalMin_le_apply`, `Optimization.exists_eq_multimodalMin`, `Optimization.le_multimodalMin_iff`, `Optimization.multimodalMin_le_iff`, `Optimization.le_multimodalMin_of_forall_le`, `Optimization.apply_zero_le_multimodalMin`, `Optimization.multimodalMin_apply_center`, `Optimization.multimodalMin_eq_zero_val_iff_mem_range`, `Optimization.isMinOn_multimodalMin_univ_iff_mem_range`, `Optimization.setOf_isMinOn_multimodalMin_eq_range`, `Optimization.ncard_globalMin_multimodalMin`, `Continuous.multimodalMin`, `Optimization.multimodalMin_rastriginNormalized_eq_neg_ten_iff`, `Optimization.isMinOn_multimodalMin_rastriginNormalized_iff`, `Optimization.ncard_globalMin_multimodalMin_rastriginNormalized`, `Optimization.multimodalMin_ackleyStandard_eq_zero_iff`, `Optimization.isMinOn_multimodalMin_ackleyStandard_iff`, `Optimization.ncard_globalMin_multimodalMin_ackleyStandard`.

**Literature-linked results**

- *theorem, exact match* — Canonical multi-modal global optimization benchmark landscapes: coordinate and normalized Rastrigin functions, Ackley function, and finite multi-modal minimum envelopes. (46 declarations; Jamil & Yang 2013; Pinnau, Totzeck, Tse & Martin 2017)

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Jamil & Yang 2013](https://doi.org/10.1504/ijmmno.2013.055204), *A literature survey of benchmark functions for global optimisation problems*; [Pinnau, Totzeck, Tse & Martin 2017](https://doi.org/10.1142/s0218202517400061), *A consensus-based model for global optimization and its mean-field limit*


### Quantitative Global Convergence of Isotropic Consensus-Based Optimization

`PaperLib.Optimization.ConsensusBased.FornasierKlockRiedl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConsensusBased/FornasierKlockRiedl.lean) · 9 public theorems · 0 definitions · 629 lines

This module proves the canonical Fornasier–Klock–Riedl quantitative global convergence theorem for isotropic consensus-based optimization (`ConsensusBased.fornasier_klock_riedl_isotropic_cbo`) under standard Lean axioms via discrete-time mean-field convergence (`DiscreteMeanField`) and localized discrete-time propagation of chaos (`PropagationOfChaos`), derives its ergonomic corollaries on arbitrary probability spaces and in the positive-success-probability regime, and establishes base-case theorems and hypothesis-sharpness counterexamples.

**Main declarations**

- `ConsensusBased.fornasier_klock_riedl_isotropic_cbo`: quantitative global convergence theorem formalizing Theorem 3.7 and Corollary 3.8 of Fornasier, Klock, and Riedl (2024) on `cboCanonicalLaw N K ρ₀`.
- `ConsensusBased.exists_fkr_prob_bound_isotropic_cbo`, `ConsensusBased.exists_fkr_prob_bound_unit_drift`, `ConsensusBased.exists_positive_fkr_prob_isotropic_cbo`: transfers to general probability spaces `(Ω, P)`, unit drift `lam = 1`, and strictly positive convergence probability for large `(N, K)`.
- `ConsensusBased.prob_isotropicEulerMaruyamaFin_eq_one_of_dirac`, `ConsensusBased.fkr_prob_bound_fin_one_pure`: base cases (`ρ₀ = δ_{xStar}` and single-particle ensembles `N = 1`).
- `ConsensusBased.not_fkr_bound_of_not_mem_support`, `ConsensusBased.prob_const_obj_shifted_stdGaussian_le_one_half`, `ConsensusBased.not_fkr_bound_of_const_objective`: hypothesis-sharpness counterexamples demonstrating necessity of `xStar ∈ ρ₀.support` and of `invContinuity` (strict unique global minimizer).

**Literature-linked results**

- *theorem, exact match* — Complete proof under standard Lean axioms of the Fornasier–Klock–Riedl quantitative global convergence guarantee for discrete-time Euler–Maruyama isotropic consensus-based optimization. (1 declaration; Fornasier, Klock & Riedl 2024; Pinnau, Totzeck, Tse & Martin 2017; Carrillo, Jin, Li & Zhu 2021)
- *theorem, exact match* — Derived probability-bound corollaries, Dirac/single-particle base cases, and support/constant-objective sharpness counterexamples accompanying the Fornasier–Klock–Riedl isotropic CBO theorem. (8 declarations; Fornasier, Klock & Riedl 2024; Pinnau, Totzeck, Tse & Martin 2017; Carrillo, Jin, Li & Zhu 2021)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Fornasier, Klock & Riedl 2024](https://doi.org/10.1137/22m1527805), *Consensus-Based Optimization Methods Converge Globally*; [Pinnau, Totzeck, Tse & Martin 2017](https://doi.org/10.1142/s0218202517400061), *A consensus-based model for global optimization and its mean-field limit*; [Carrillo, Jin, Li & Zhu 2021](https://doi.org/10.1051/cocv/2020046), *A consensus-based global optimization method for high dimensional machine learning problems*


### Localized Gibbs Partition Functions, Consensus Centroids, and the Laplace Principle

`PaperLib.Optimization.ConsensusBased.LaplacePrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConsensusBased/LaplacePrinciple.lean) · 33 public theorems · 3 definitions · 921 lines

Flags: 1 formalization caveat

Measure-theoretic and functional-analytic foundations of Consensus-Based Optimization (CBO) and localized Laplace-weighted centroids in the `Optimization` namespace:

1. **Gibbs weights and localized partition functions**: `Optimization.gibbsWeight` ($w_\alpha(\mathcal{E}; x) = \exp(-\alpha \mathcal{E}(x))$) and `Optimization.gibbsPartition` ($Z_\alpha(\mu, S, \mathcal{E}) = \int_S \exp(-\alpha \mathcal{E}(x))\,d\mu(x)$), with strict positivity, objective shift scaling, zero-concentration evaluation, and Radon--Nikodym density specialization (`Optimization.gibbsPartition_withDensity_eq`).
2. **Localized consensus centroids and geometric cell invariance**: `Optimization.consensusPoint` ($\hat{c}_\alpha(\mu, S, \mathcal{E}) = Z_\alpha(\mu, S, \mathcal{E})^{-1} \int_S w_\alpha(\mathcal{E}; x)\,x\,d\mu(x)$), objective shift invariance (`Optimization.consensusPoint_add_const`), centered identity (`Optimization.consensusPoint_sub_eq`), ball norm bound (`Optimization.norm_consensusPoint_le`), closed and open affine half-space invariance (`Optimization.apply_consensusPoint_le_of_forall_le`, `Optimization.apply_consensusPoint_lt_of_forall_lt`), and preservation of lexicographic Laguerre/Voronoi cells (`Optimization.consensusPoint_mem_lexLaguerreCell`).
3. **Localized logarithmic Laplace principle**: measure-theoretic convergence $-\alpha^{-1} \log Z_\alpha(\mu, S, \mathcal{E}) \to \underline{\mathcal{E}}_S$ (`Optimization.tendsto_neg_inv_mul_log_gibbsPartition`), continuous-minimizer specialization (`Optimization.tendsto_neg_inv_mul_log_gibbsPartition_of_isMinOn`), and collapse to zero when $\log$ is omitted (`Optimization.tendsto_neg_inv_mul_gibbsPartition_zero_of_pos_min`, `Optimization.not_tendsto_neg_inv_mul_gibbsPartition_of_pos_min`).
4. **Quantitative concentration and minimizer convergence**: Carrillo--Choi--Totzeck--Tse exponential concentration bound (`Optimization.norm_consensusPoint_sub_le_of_gap`), asymptotic convergence to a unique minimizer on $\overline{S}$ (`Optimization.tendsto_consensusPoint_atTop_of_unique_min`), symmetric bimodal stagnation counterexample (`Optimization.consensusPoint_symmetric_bimodal_eq_zero`), and Voronoi-localized well recovery (`Optimization.tendsto_consensusPoint_symmetric_bimodal_Icc_neg`, `Optimization.tendsto_consensusPoint_symmetric_bimodal_Ioc_pos`).

**Main declarations**

- `Optimization.gibbsWeight`, `Optimization.gibbsPartition`, `Optimization.consensusPoint`.
- `Optimization.gibbsWeight_pos`, `Optimization.gibbsWeight_add_const`, `Optimization.gibbsWeight_le_of_le`, `Optimization.gibbsWeight_lt_of_lt`.
- `Optimization.gibbsPartition_pos_of_measure_pos`, `Optimization.gibbsPartition_add_const`, `Optimization.gibbsPartition_zero_alpha`, `Optimization.gibbsPartition_withDensity_eq`.
- `Optimization.consensusPoint_add_const`, `Optimization.consensusPoint_sub_eq`, `Optimization.consensusPoint_zero_alpha`, `Optimization.consensusPoint_withDensity_eq`, `Optimization.norm_consensusPoint_le`.
- `Optimization.apply_consensusPoint_le_of_forall_le`, `Optimization.apply_consensusPoint_lt_of_forall_lt`, `Optimization.consensusPoint_mem_lexLaguerreCell`.
- `Optimization.tendsto_neg_inv_mul_log_gibbsPartition`, `Optimization.tendsto_neg_inv_mul_log_gibbsPartition_of_isMinOn`, `Optimization.tendsto_neg_inv_mul_gibbsPartition_zero_of_pos_min`, `Optimization.not_tendsto_neg_inv_mul_gibbsPartition_of_pos_min`.
- `Optimization.norm_consensusPoint_sub_le_of_gap`, `Optimization.tendsto_consensusPoint_atTop_of_unique_min`, `Optimization.consensusPoint_symmetric_bimodal_eq_zero`, `Optimization.tendsto_consensusPoint_symmetric_bimodal_Icc_neg`, `Optimization.tendsto_consensusPoint_symmetric_bimodal_Ioc_pos`.

**Literature-linked results**

- *theorem, exact match* — Localized Gibbs weights and partition functions, cell-invariant consensus centroids, logarithmic Laplace principle, and quantitative concentration around global minimizers. (33 declarations; Carrillo, Choi, Totzeck & Tse 2018; Pinnau, Totzeck, Tse & Martin 2017; Fornasier, Klock & Riedl 2024)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Carrillo, Choi, Totzeck & Tse 2018](https://doi.org/10.1142/s0218202518500276), *An analytical framework for consensus-based global optimization method*; [Pinnau, Totzeck, Tse & Martin 2017](https://doi.org/10.1142/s0218202517400061), *A consensus-based model for global optimization and its mean-field limit*; [Fornasier, Klock & Riedl 2024](https://doi.org/10.1137/22m1527805), *Consensus-Based Optimization Methods Converge Globally*


### Soft-Quantile Consensus Mappings and Moment Stability

`PaperLib.Optimization.ConsensusBased.SoftQuantileConsensus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConsensusBased/SoftQuantileConsensus.lean) · 27 public theorems · 6 definitions · 1,256 lines

Flags: 1 formalization caveat

Paper-independent theory of soft-quantile weighted probability measures, Gibbs--Laplace soft consensus centroids, fourth-moment stability bounds, and empirical ensemble regularity on normed spaces in the `ConsensusBased` namespace.

**Main declarations**

- **Soft-quantile measure and consensus centroid**: `ConsensusBased.softQuantileWeight`, `ConsensusBased.softQuantileMeasure`, `ConsensusBased.softConsensusDenom`, `ConsensusBased.softConsensusNumer`, `ConsensusBased.softConsensusPoint`, and their `_def` unfolding identities and bridges to `Optimization.gibbsPartition` and `Optimization.consensusPoint`.
- **Measure properties and moment stability**: `ConsensusBased.softQuantileMeasure_le`, `ConsensusBased.isFiniteMeasure_softQuantileMeasure`, `ConsensusBased.softQuantileMeasure_univ`, `ConsensusBased.softQuantileMeasure_real_univ`, `ConsensusBased.integral_softQuantileMeasure`, `ConsensusBased.norm_softConsensusPoint_pow_four_le_integral`.
- **Deterministic numerator and denominator bounds**: `ConsensusBased.softConsensusDenom_ge`, `ConsensusBased.norm_softConsensusNumer_le`, `ConsensusBased.norm_softConsensusPoint_le_of_fourthMoment_le`.
- **Empirical ensemble regularity**: `ConsensusBased.softConsensusEmpLipConst`, `ConsensusBased.softConsensusEmpLipConst_pos`, `ConsensusBased.norm_softConsensusPoint_empirical_sub_le_explicit`, `ConsensusBased.norm_softConsensusPoint_empirical_sub_le`, `ConsensusBased.norm_softConsensusPoint_empirical_le`.
- **Concrete consensus witnesses**: `ConsensusBased.softConsensusPoint_dirac`, `ConsensusBased.softConsensusPoint_two_point_zero`.

**Literature-linked results**

- *theorem, exact match* — Soft-quantile weighted probability measures, Gibbs–Laplace soft consensus centroids, fourth-moment stability, denominator lower bounds, and empirical ensemble Lipschitz regularity. (27 declarations; Pinnau, Totzeck, Tse & Martin 2017; Carrillo, Jin, Li & Zhu 2021; Ha, Jin & Kim 2020)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Pinnau, Totzeck, Tse & Martin 2017](https://doi.org/10.1142/s0218202517400061), *A consensus-based model for global optimization and its mean-field limit*; [Carrillo, Jin, Li & Zhu 2021](https://doi.org/10.1051/cocv/2020046), *A consensus-based global optimization method for high dimensional machine learning problems*; [Ha, Jin & Kim 2020](https://doi.org/10.1142/s0218202520500463), *Convergence of a first-order consensus-based global optimization algorithm*


### Weighted Empirical Covariance Matrices and Gibbs–Boltzmann Second-Moment Concentration

`PaperLib.Optimization.ConsensusBased.WeightedCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConsensusBased/WeightedCovariance.lean) · 19 public theorems · 4 definitions · 439 lines

This module develops the general finite-ensemble theory of weighted empirical means, weighted empirical covariance matrices, their symmetric positive-semidefinite matrix square roots, and quantitative Gibbs–Boltzmann concentration on finite-dimensional Euclidean space `EuclideanSpace ℝ (Fin d)`:

1. **Weighted empirical mean and covariance**: `WeightedCovariance.weightedMean` and `WeightedCovariance.weightedCovariance` for arbitrary real weight families on a finite index type, coordinate evaluation lemmas, symmetry (`WeightedCovariance.isHermitian_weightedCovariance`), positive semidefiniteness for nonnegative weights (`WeightedCovariance.posSemidef_weightedCovariance`), trace-dispersion identity (`WeightedCovariance.trace_weightedCovariance`), and the parallel-axis variance identity (`WeightedCovariance.norm_sq_weightedMean_sub_add_trace_weightedCovariance`) on the simplex.
2. **Gibbs–Boltzmann empirical covariance and square root**: `WeightedCovariance.softmaxCovariance` and its continuous-functional-calculus matrix square root `WeightedCovariance.softmaxCovarianceSqrt`, positive semidefiniteness, square-root factorization (`WeightedCovariance.softmaxCovarianceSqrt_mul_transpose_self`), squared Frobenius norm identity (`WeightedCovariance.frobenius_norm_sq_softmaxCovarianceSqrt`), and Euclidean linear map Frobenius bound (`WeightedCovariance.norm_toEuclideanCLM_le_frobenius`).
3. **Sublevel concentration bounds**: nonasymptotic exponential tail bounds for Gibbs–Boltzmann simplex mass outside sublevel sets (`WeightedCovariance.sum_softmax_neg_mul_le_of_sublevel`) and simultaneous deviation bounds for `ConsensusBased.softminPoint` and `WeightedCovariance.softmaxCovarianceSqrt` (`WeightedCovariance.norm_softminPoint_sub_le` and `WeightedCovariance.frobenius_norm_sq_softmaxCovarianceSqrt_le`).

**Main declarations**

- `WeightedCovariance.weightedMean`, `WeightedCovariance.weightedMean_def`, `WeightedCovariance.weightedMean_apply`
- `WeightedCovariance.weightedCovariance`, `WeightedCovariance.weightedCovariance_def`, `WeightedCovariance.weightedCovariance_apply`, `WeightedCovariance.isHermitian_weightedCovariance`, `WeightedCovariance.posSemidef_weightedCovariance`, `WeightedCovariance.trace_weightedCovariance`, `WeightedCovariance.norm_sq_weightedMean_sub_add_trace_weightedCovariance`
- `WeightedCovariance.softmaxCovariance`, `WeightedCovariance.softmaxCovariance_def`, `WeightedCovariance.posSemidef_softmaxCovariance`, `WeightedCovariance.softmaxCovarianceSqrt`, `WeightedCovariance.softmaxCovarianceSqrt_def`, `WeightedCovariance.softmaxCovarianceSqrt_posSemidef`, `WeightedCovariance.softmaxCovarianceSqrt_mul_transpose_self`, `WeightedCovariance.frobenius_norm_sq_softmaxCovarianceSqrt`, `WeightedCovariance.norm_toEuclideanCLM_le_frobenius`
- `WeightedCovariance.sum_softmax_neg_mul_le_of_sublevel`, `WeightedCovariance.norm_softminPoint_sub_le`, `WeightedCovariance.frobenius_norm_sq_softmaxCovarianceSqrt_le`

**Literature-linked results**

- *theorem, exact match* — Weighted empirical means and PSD covariance matrices, parallel-axis trace-dispersion identity, Gibbs–Boltzmann softmax covariance square roots, and exponential sublevel tail bounds. (19 declarations; Pinnau, Totzeck, Tse & Martin 2017; Carrillo, Jin, Li & Zhu 2021; Boucheron, Lugosi & Massart 2013)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Pinnau, Totzeck, Tse & Martin 2017](https://doi.org/10.1142/s0218202517400061), *A consensus-based model for global optimization and its mean-field limit*; [Carrillo, Jin, Li & Zhu 2021](https://doi.org/10.1051/cocv/2020046), *A consensus-based global optimization method for high dimensional machine learning problems*


