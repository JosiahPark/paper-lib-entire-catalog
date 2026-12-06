# Variational Stability

Area `PaperLib.Optimization.VariationalStability` of DeepMind's PaperLib: 14 modules, 526 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AttouchConvergence` | 25 | Set Convergence, Epigraphical Limits, and Attouch's Theorem |
| `ConvexSampling` | 38 | Convex Sampling, Helly Reduction, Slater Continuity, and Tikhonov Regularization |
| `EpiTightness` | 20 | Epi-Convergence Tightness, Coercive Attainment, and Painlevé–Kuratowski Recovery |
| `ExactPenalization` | 48 | Exact Penalization and Value-Function Calmness |
| `GlobalRelaxation` | 25 | Consistency of Global Relaxations over Probability Measure Families |
| `GraphicalConvergence` | 52 | Painlevé–Kuratowski Set Convergence, Epigraphical Γ-Equivalence, and Graphical Stability |
| `InteriorConvergence` | 17 | Interior Continuous Convergence, Dense Pointwise Criteria, and Subgradient Boundedness |
| `OuterApproximation` | 17 | Outer Approximation Convergence in Variational Analysis |
| `ParametricMinimization` | 30 | Parametric Minimization Stability under Uniform Convergence |
| `StochasticEpiConvergence` | 29 | Stochastic Lower Epi-Convergence and Argmin Consistency |
| `SubdiffStability` | 32 | Quantitative Attouch–Wets Subdifferential Stability and Sharpness |
| `TruncatedExcess` | 64 | Extended Excess, Truncated Hausdorff Distance, and Quantitative Variational Error Bounds |
| `TychonoffWellPosedness` | 93 | Tychonoff Well-Posedness and Topological Variational Principles |
| `WijsmanAttouch` | 36 | Automatic Minorants, Wijsman Conjugate Duality, and Attouch Subdifferential Stability |

### Set Convergence, Epigraphical Limits, and Attouch's Theorem

`PaperLib.Optimization.VariationalStability.AttouchConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/AttouchConvergence.lean) · 25 public theorems · 4 definitions · 894 lines

Painlevé–Kuratowski set convergence (`VariationalAnalysis.TendstoSet`), graphical convergence (`VariationalAnalysis.TendstoGraph`), first-countable equivalence between $\Gamma$-convergence (`TauCeti.TendstoGamma`) and epigraph set convergence, uniform affine minorization, Attouch's graphical convergence theorem for convex subdifferentials in finite-dimensional real Hilbert spaces, closed-convex and nonconvex normal-cone graphical limits, and non-vacuity/sharpness witnesses.

**Main declarations**

- `VariationalAnalysis.TendstoSet`, `VariationalAnalysis.setGraph`, `VariationalAnalysis.TendstoGraph`, `VariationalAnalysis.realEpigraph`.
- `VariationalAnalysis.TendstoSet.isClosed`, `VariationalAnalysis.TendstoSet.mem_of_tendsto_subseq`, `VariationalAnalysis.TendstoSet.exists_tendsto_eventually_mem`, `VariationalAnalysis.tendstoGamma_iff_tendstoSet_realEpigraph`, `VariationalAnalysis.TendstoSet.tendstoGamma_charIndicator`.
- `VariationalAnalysis.exists_uniform_affine_minorant_of_tendstoGamma`, `VariationalAnalysis.tendstoGraph_subdifferential_of_tendstoGamma`, `VariationalAnalysis.TendstoSet.tendstoGraph_innerLimitingNormalCone`, `VariationalAnalysis.isClosed_setGraph_innerLimitingNormalCone`, `VariationalAnalysis.tendstoGraph_const_innerLimitingNormalCone`.
- `VariationalAnalysis.exists_nontrivial_attouch_witness`, `VariationalAnalysis.exists_nonconvex_not_tendstoGraph_subdiff_witness`.

**Literature-linked results**

- *theorem, exact match* — Epigraphical equivalence of Gamma-convergence, uniform affine minorants, and Attouch's graphical subdifferential convergence theorem with nonconvex counterexample. (5 declarations; Attouch 1984; Rockafellar & Wets 1998)

**Sources**: [Attouch 1984](https://openalex.org/W1517403807), *Variational Convergence for Functions and Operators*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*


### Convex Sampling, Helly Reduction, Slater Continuity, and Tikhonov Regularization

`PaperLib.Optimization.VariationalStability.ConvexSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/ConvexSampling.lean) · 38 public theorems · 16 definitions · 1,095 lines

This module develops finite-sample reduction and variational stability results for convex semi-infinite programs (CSIPs) of the form $$\min_{w \in P} J(w) \quad \text{subject to} \quad g(t, w) \in X \quad (t \in S),$$ together with their finite-sample relaxations over sample tuples `T : ι → I` taking values in `S`.

**Main declarations**

- Core definitions and attainment API: `VariationalAnalysis.sampledFeasSet`, `VariationalAnalysis.fullFeasSet`, `VariationalAnalysis.sampledValue`, `VariationalAnalysis.fullValue`, `VariationalAnalysis.sampledFeasSet_isCompact`, `VariationalAnalysis.sampledFeasSet_convex`, `VariationalAnalysis.fullFeasSet_isCompact`, `VariationalAnalysis.fullFeasSet_convex`, `VariationalAnalysis.exists_isMinOn_sampledFeasSet`, `VariationalAnalysis.exists_isMinOn_fullFeasSet`, `VariationalAnalysis.sampledValue_eq_of_isMinOn`, `VariationalAnalysis.fullValue_eq_of_isMinOn`, `VariationalAnalysis.sampledValue_le_fullValue`.
- Unconditional lower semicontinuity: `VariationalAnalysis.lowerSemicontinuousOn_sampledValue`.
- Continuity under an interior Slater point: `VariationalAnalysis.continuousOn_sampledValue_of_slater`.
- Helly finite-sample reduction: `VariationalAnalysis.exists_empty_sampledFeasSet_of_empty_fullFeasSet`, `VariationalAnalysis.exists_lt_sampledValue_of_lt_fullValue`, `VariationalAnalysis.exists_isMaxOn_sampledValue_eq_fullValue`.
- Linear-subspace kernel stabilization: `VariationalAnalysis.exists_sampledFeasSet_eq_fullFeasSet_of_submodule`, `VariationalAnalysis.exists_isMaxOn_sampledValue_eq_fullValue_of_submodule`.
- Tikhonov strict-convexity regularization: `VariationalAnalysis.existsUnique_isMinOn_strictConvexOn`, `VariationalAnalysis.tikhonov_tendsto_of_strictConvexOn`, `VariationalAnalysis.tikhonov_tendsto_of_relaxed_superset`.
- Concrete positive and negative witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Finite-sample exact recovery of feasible sets and values on finite-dimensional subspaces and convergence of Tikhonov-regularized relaxations. (4 declarations; Hettich & Kortanek 1993; Rockafellar 1970; Bonnans & Shapiro 2000)

**Sources**: [Hettich & Kortanek 1993](https://doi.org/10.1137/1035089), *Semi-Infinite Programming: Theory, Methods, and Applications*; [Goberna & López 1998](https://openalex.org/W83112366), *Linear Semi-Infinite Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*


### Epi-Convergence Tightness, Coercive Attainment, and Painlevé–Kuratowski Recovery

`PaperLib.Optimization.VariationalStability.EpiTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/EpiTightness.lean) · 20 public theorems · 1 definitions · 544 lines

This module develops tightness for sequences of extended-real functionals on topological spaces, the fundamental convergence theorems of Γ-convergence for infima and approximate minimizers, compact-sublevel attainment for lower semicontinuous functionals, Painlevé–Kuratowski sequential recovery in pseudometric spaces, and concrete witnesses on $\mathbb{R}$.

**Main declarations**

- `TauCeti.Tight`, `TauCeti.tight_def`, `TauCeti.tight_iff`, `TauCeti.Equicoercive.tight`, `TauCeti.Equicoercive.tight_of_eventually_iInf_le`, `TauCeti.Equicoercive.tight_of_tendstoGamma`, `TauCeti.Tight.comp`, `TauCeti.Tight.of_eventually_exists_isMinOn_mem`: tightness predicate and permanence API.
- `TauCeti.limsup_iInf_le_of_exists_recovery`, `TauCeti.TendstoGamma.le_iInf_add_of_tendsto_of_limsup_le`, `TauCeti.TendstoGamma.isMinOn_of_tendsto_of_tendsto_zero`, `TauCeti.TendstoGamma.tendsto_iInf_of_tendsto_of_tendsto_zero`: upper infimum semicontinuity from recovery sequences, cluster points of approximate minimizers, and infimum convergence along convergent approximate minimizers.
- `TauCeti.TendstoGamma.tendsto_iInf_of_tight`, `TauCeti.TendstoGamma.exists_eventually_epsMinimizer_tendsto`, `TauCeti.TendstoGamma.exists_epsMinimizer_tendsto`, `LowerSemicontinuous.exists_isMinOn_of_isCompact_sublevel`: infimum convergence under tightness, extraction of convergent approximate minimizer sequences, and coercive attainment.
- `TopologicalSpace.exists_mem_tendsto_of_tendsto_infDist`, `TopologicalSpace.exists_mem_tendsto_of_forall_nonempty_tendsto_infDist`: Painlevé–Kuratowski sequential recovery from vanishing `Metric.infDist`.
- `TauCeti.exists_tight_tendstoGamma_real_witness`, `TauCeti.exists_tendstoGamma_not_tight_real_witness`, `TauCeti.exists_equicoercive_not_tight_real_witness`: positive, negative, and sharpness witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Fundamental theorem of Gamma-convergence under tightness: convergence of infima and recovery of minimizers via approximate minimizers. (4 declarations; Rockafellar & Wets 1998; Dal Maso 1993)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*; [Attouch 1984](https://openalex.org/W1517403807), *Variational Convergence for Functions and Operators*


### Exact Penalization and Value-Function Calmness

`PaperLib.Optimization.VariationalStability.ExactPenalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/ExactPenalization.lean) · 48 public theorems · 6 definitions · 547 lines

Value-function calmness, local calmness, and exact distance penalization for parametric constrained optimization problems of the form $$\inf_{y \in Y} \{g(x, y) \mid H(x, y) \in D\}$$ over general parameter, decision, and constraint spaces `(E₁, E₂, Q)`:

- **Perturbed and penalized value functions (`pertValueFn`, `penaltyValueFn`)**: extended-real parametric infimal value under right-hand-side constraint perturbations $H(x, y) + u \in D$ and its $\ell_1$-type exact penalty relaxation $g(x, y) + \lambda\,\mathrm{dist}(H(x, y), D)$.
- **Pointwise and local calmness (`IsCalmAtWith`, `IsCalmAt`, `IsLocallyCalmAtWith`, `IsLocallyCalmAt`)**: calmness with penalty threshold $\lambda \ge 0$ at a point $x$ and uniformly on a closed ball $\overline{B}(x_0, \rho)$ with radius $\rho > 0$.
- **Exact penalization characterization (`isCalmAtWith_iff_penaltyValueFn_eq`)**: when $D \neq \emptyset$ and $\lambda \ge 0$, calmness with threshold $\lambda$ holds if and only if `penaltyValueFn Y D g H x λ = pertValueFn Y D g H x 0`, and persists for all larger penalty parameters (`penaltyValueFn_eq_of_isCalmAtWith_of_le`).
- **Lipschitz and metric error bound criterion (`isCalmAtWith_of_lipschitzOn_errorBound`, `isCalmAtWith_of_lipschitzOnWith_errorBound`)**: Lipschitz continuity of $g(x, \cdot)$ on $Y$ with constant $\kappa_1$ together with the metric error bound $\mathrm{infEDist}(y, \{z \in Y \mid H(x, z) \in D\}) \le \kappa_2\,\mathrm{dist}(H(x, y), D)$ yields calmness with penalty threshold $\kappa_1 \kappa_2$.
- **Concrete witnesses on `ℝ`**: quadratic-constraint examples exhibiting both calmness with threshold $0$ and failure of calmness.

**Main declarations**

- `VariationalAnalysis.pertValueFn`, `VariationalAnalysis.penaltyValueFn`, `VariationalAnalysis.IsCalmAtWith`, `VariationalAnalysis.IsCalmAt`, `VariationalAnalysis.IsLocallyCalmAtWith`, `VariationalAnalysis.IsLocallyCalmAt`.
- `VariationalAnalysis.penaltyValueFn_mono_right`, `VariationalAnalysis.penaltyValueFn_le_pertValueFn_zero`, `VariationalAnalysis.isCalmAtWith_iff_penaltyValueFn_eq`, `VariationalAnalysis.penaltyValueFn_eq_of_isCalmAtWith_of_le`, `VariationalAnalysis.isCalmAtWith_of_lipschitzOn_errorBound`, `VariationalAnalysis.isCalmAtWith_of_lipschitzOnWith_errorBound`.
- `VariationalAnalysis.isCalmAtWith_zero_const_sq_witness`, `VariationalAnalysis.not_isCalmAt_id_sq_witness`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between value-function calmness and exact distance penalization, plus error-bound sufficiency and non-calm witness. (4 declarations; Clarke 1990; Burke 1991; Scholtes & Stöhr 1999)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Burke 1991](https://doi.org/10.1137/0329054), *An Exact Penalization Viewpoint of Constrained Optimization*; [Scholtes & Stöhr 1999](https://doi.org/10.1137/s0363012996306121), *Exact Penalization of Mathematical Programs with Equilibrium Constraints*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Consistency of Global Relaxations over Probability Measure Families

`PaperLib.Optimization.VariationalStability.GlobalRelaxation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/GlobalRelaxation.lean) · 25 public theorems · 4 definitions · 751 lines

This module formalizes the consistency of global probabilistic relaxations for minimizing a real-valued objective `f : Ω → ℝ` over a metric space `Ω` with a unique global minimizer `xStar`, following Müller–Glasmachers (2021, Corollary 3.1.1).

**Main declarations**

- `Optimization.IsGlobalRelaxationFamily`, `Optimization.isGlobalRelaxationFamily_def`, `Optimization.isGlobalRelaxationFamily_iff`, `Optimization.IsGlobalRelaxationFamily.nonempty`, `Optimization.IsGlobalRelaxationFamily.le_integral`: predicate and basic API for global relaxation families.
- `Optimization.sInf_integral_eq_of_globalRelaxation`, `Optimization.IsGlobalRelaxationFamily.sInf_integral_eq`: equality between the relaxed infimum and `f xStar`.
- `Optimization.integral_eq_of_isMin_globalRelaxation`, `Optimization.IsGlobalRelaxationFamily.integral_eq_of_isMin`: attainment of `f xStar` at a minimizing parameter `θStar`.
- `Optimization.measure_eq_dirac_of_isMin_globalRelaxation`, `Optimization.IsGlobalRelaxationFamily.measure_eq_dirac_of_isMin`: collapse of a minimizing measure `P θStar` to `Measure.dirac xStar`.
- `Optimization.pmf_eq_pure_of_isMin_globalRelaxation`, `Optimization.IsGlobalRelaxationFamily.pmf_eq_pure_of_isMin`, `Optimization.pmf_eq_pure_of_isMin_fintype`: `PMF` specializations yielding `P θStar = PMF.pure xStar`.
- Concrete witnesses on `ℝ` and `Fin 2`: `Optimization.uniformIntervalMeasure`, `Optimization.uniformIntervalMeasure_def`, `Optimization.uniformIntervalMeasure_apply`, `Optimization.isProbabilityMeasure_uniformIntervalMeasure`, `Optimization.diracMixMeasure`, `Optimization.diracMixMeasure_def`, `Optimization.diracMixMeasure_apply`, `Optimization.isProbabilityMeasure_diracMixMeasure`, `Optimization.globalRelaxation_uniformInterval_isGlobalRelaxationFamily`, `Optimization.globalRelaxation_uniformInterval_sInf_eq`, `Optimization.globalRelaxation_diracMix_integral_sq`, `Optimization.globalRelaxation_diracMix_eq_dirac`, `Optimization.globalRelaxation_nonInjective_param_sharpness`, and `Optimization.globalRelaxation_nonUniqueMin_sharpness`.

**Literature-linked results**

- *theorem, close match* — Exact infimum consistency and weak concentration witnesses for uniform and Dirac-mixture relaxations, plus non-unique-minimizer sharpness. (4 declarations; Shapiro, Dentcheva & Ruszczyński 2009; Rockafellar & Wets 1998)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Painlevé–Kuratowski Set Convergence, Epigraphical Γ-Equivalence, and Graphical Stability

`PaperLib.Optimization.VariationalStability.GraphicalConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/GraphicalConvergence.lean) · 52 public theorems · 3 definitions · 850 lines

This module develops Painlevé–Kuratowski sequential set convergence (`TopologicalSpace.TendstoPK`), its bridges with extended-real Γ-convergence (`TauCeti.TendstoGamma`) via characteristic indicators, real epigraphs, and sublevel sets, and graphical convergence (`VariationalAnalysis.TendstoGraphical`) of set-valued maps together with outer stability and separable inner recovery of generalized-equation solution sets.

**Main declarations**

- `TopologicalSpace.TendstoPK`, `TopologicalSpace.tendstoPK_def`, `TopologicalSpace.tendstoPK_iff`, `TopologicalSpace.TendstoPK.seqSetLiminf_eq`, `TopologicalSpace.TendstoPK.seqSetLimsup_eq`, `TopologicalSpace.TendstoPK.isClosed`, `TopologicalSpace.TendstoPK.unique`, `TopologicalSpace.TendstoPK.congr`, `TopologicalSpace.TendstoPK.comp`, `TopologicalSpace.tendstoPK_const_closure`, `IsClosed.tendstoPK_const`, `TopologicalSpace.tendstoPK_closure`, `TopologicalSpace.tendstoPK_iff_forall_subseq_and_exists_tendsto`, `TopologicalSpace.TendstoPK.prod`: Painlevé–Kuratowski sequential set convergence and permanence.
- `TauCeti.TendstoGamma.congr`, `VariationalAnalysis.tendstoGamma_congr`, `VariationalAnalysis.tendstoGamma_const_iff_lowerSemicontinuous`, `VariationalAnalysis.tendstoGamma_charIndicator_iff`, `VariationalAnalysis.tendstoGamma_iff_tendstoPK_realEpigraph`, `TauCeti.TendstoGamma.seqSetLimsup_sublevel_subset`, `TauCeti.TendstoGamma.seqSetLimsup_realSublevel_subset`, `TauCeti.TendstoGamma.strictSublevel_subset_seqSetLiminf`, `TauCeti.TendstoGamma.sublevel_subset_seqSetLiminf_of_lt`, `TauCeti.TendstoGamma.exists_tendsto_realSublevel_tendstoPK`: congruence, indicator and real epigraph equivalences, and sublevel set inclusions for Γ-convergence.
- `VariationalAnalysis.setValuedGraph`, `VariationalAnalysis.TendstoGraphical`, `VariationalAnalysis.TendstoGraphical.isClosed_graph`, `VariationalAnalysis.TendstoGraphical.unique`, `VariationalAnalysis.TendstoGraphical.seqSetLimsup_solution_subset`, `VariationalAnalysis.TendstoGraphical.seqSetLimsup_approxSolution_subset`, `VariationalAnalysis.TendstoGraphical.exists_tendsto_zero_subset_seqSetLiminf`, `VariationalAnalysis.TendstoGraphical.exists_tendsto_zero_tendstoPK`: set-valued graphs, graphical convergence, and generalized-equation solution set stability and recovery.
- `TopologicalSpace.exists_tendstoPK_real_witness`, `TopologicalSpace.exists_not_tendstoPK_real_witness`, `VariationalAnalysis.exists_tendstoGraphical_real_witness`, `VariationalAnalysis.exists_not_tendstoGraphical_real_witness`: positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Gamma-convergence with Painleve-Kuratowski convergence of real epigraphs and characteristic indicators, plus sublevel-set inclusions. (4 declarations; Rockafellar & Wets 1998; Beer 1993)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Attouch 1984](https://openalex.org/W1517403807), *Variational Convergence for Functions and Operators*; [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*


### Interior Continuous Convergence, Dense Pointwise Criteria, and Subgradient Boundedness

`PaperLib.Optimization.VariationalStability.InteriorConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/InteriorConvergence.lean) · 17 public theorems · 0 definitions · 884 lines

On a finite-dimensional real normed space `E`, extended-real functionals with convex real epigraphs upgrade Γ-convergence (`TauCeti.TendstoGamma`) on the interior of the limit effective domain `interior {x : E | f x < ⊤}` to eventual local finiteness, uniform boundedness, and uniform Lipschitz continuity on balls, continuous convergence along arbitrary sequences `u n → x₀`, uniform convergence on compact subsets of `interior {x : E | f x < ⊤}`, and norm boundedness of dual and Hilbert primal subgradients. Conversely, for finite convex functions on `E`, pointwise convergence on any dense subset upgrades to continuous convergence, uniform convergence on compact sets, and Γ-convergence. A sharpness counterexample on `ℝ` shows that interiority `x₀ ∈ interior (dom f)` cannot be weakened to membership `x₀ ∈ dom f`.

**Main declarations**

- `TauCeti.TendstoGamma.exists_lipschitzOnWith_ball_of_mem_interior`: eventual local finiteness, uniform bound, and uniform Lipschitz constant on a ball around `x₀ ∈ interior {x | f x < ⊤}`.
- `TauCeti.TendstoGamma.tendsto_toReal_of_mem_interior`, `TauCeti.TendstoGamma.tendsto_apply_of_mem_interior`, `TauCeti.TendstoGamma.tendsto_toReal_of_ne_top`, `TauCeti.TendstoGamma.tendsto_apply_of_ne_top`, `TauCeti.TendstoGamma.tendstoUniformlyOn_of_isCompact_subset_interior`: continuous convergence and compact uniform convergence on `interior {x | f x < ⊤}`.
- `TauCeti.TendstoGamma.exists_eventually_norm_subdifferential_le_of_mem_interior`, `TauCeti.TendstoGamma.isBounded_range_subdifferential_of_mem_interior`, `TauCeti.TendstoGamma.exists_eventually_norm_innerLimitingSubdiff_le_of_mem_interior`, `TauCeti.TendstoGamma.isBounded_range_innerLimitingSubdiff_of_mem_interior`, `TauCeti.TendstoGamma.isBounded_range_innerSubdifferential_of_mem_interior`: dual and Hilbert primal subgradient norm boundedness along sequences converging to an interior domain point.
- `VariationalAnalysis.exists_lipschitzOnWith_ball_of_convexOn_of_dense`, `VariationalAnalysis.tendsto_apply_of_convexOn_of_dense`, `VariationalAnalysis.tendsto_pointwise_of_convexOn_of_dense`, `VariationalAnalysis.tendstoGamma_coe_of_convexOn_of_dense`, `VariationalAnalysis.tendstoUniformlyOn_of_convexOn_of_dense`: dense pointwise criteria for finite convex functions.
- `VariationalAnalysis.exists_boundary_not_tendsto_apply_real_witness`: boundary sharpness witness on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Local subdifferential boundedness under convex Gamma-convergence and upgrade of dense pointwise convergence of convex functions to uniform and Gamma-convergence. (5 declarations; Rockafellar & Wets 1998; Rockafellar 1970)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Attouch 1984](https://openalex.org/W1517403807), *Variational Convergence for Functions and Operators*


### Outer Approximation Convergence in Variational Analysis

`PaperLib.Optimization.VariationalStability.OuterApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/OuterApproximation.lean) · 17 public theorems · 2 definitions · 499 lines

This module develops a general outer-approximation convergence framework for semi-infinite constrained optimization problems of the form $$\min_{w \in C} \psi_0(w) \quad \text{subject to} \quad \psi_i(w) \le 0 \quad (i \in S)$$ on a pseudometric space `W`. Given a family of constraint functions `ψ : I → W → ℝ` that is equicontinuous on `C` across `i ∈ S` (`IsEquicontinuousFamilyOn`) and a sequence of outer approximations `(Sseq k, w k, z k, ε k, δ k)` satisfying `IsOuterApproxSeq`, every cluster point `w₀` of `(w k)` along a strictly monotone subsequence `φ` is feasible (`w₀ ∈ C` and `∀ i ∈ S, ψ i w₀ ≤ 0`), minimizes `ψ₀` on the feasible set when `ψ₀` is continuous on `C`, and drives the objective values along the subsequence to both `ψ₀ w₀` and the extended-real optimal value `⨅ w' ∈ {w' ∈ C | ∀ i ∈ S, ψ i w' ≤ 0}, (ψ₀ w' : EReal)`.

**Main declarations**

- `VariationalAnalysis.IsEquicontinuousFamilyOn`, `VariationalAnalysis.isEquicontinuousFamilyOn_def`, `VariationalAnalysis.isEquicontinuousFamilyOn_iff`, `VariationalAnalysis.isEquicontinuousFamilyOn_iff_equicontinuous`, `VariationalAnalysis.isEquicontinuousFamilyOn_of_lipschitzOnWith`.
- `VariationalAnalysis.IsOuterApproxSeq`.
- `VariationalAnalysis.IsOuterApproxSeq.mem_and_forall_le_zero_of_tendsto`, `VariationalAnalysis.IsOuterApproxSeq.isMinOn_of_tendsto`, `VariationalAnalysis.IsOuterApproxSeq.iInf_ereal_eq_of_tendsto`, `VariationalAnalysis.IsOuterApproxSeq.tendsto_obj_of_tendsto`.
- Positive and negative witnesses on `ℝ` (`outerApprox_real_pos_equicontinuous`, `outerApprox_real_pos_isOuterApproxSeq`, `outerApprox_real_pos_isMinOn`, `outerApprox_real_neg_not_equicontinuous`, `outerApprox_real_neg_isOuterApproxSeq`, `outerApprox_real_neg_violates_limit`).

**Literature-linked results**

- *theorem, close match* — Feasibility, global optimality, and optimal-value convergence of cluster points of outer-approximation sequences, with non-equicontinuous counterexample. (4 declarations; Hettich & Kortanek 1993; Kelley 1960; Duran & Grossmann 1986)

**Sources**: [Hettich & Kortanek 1993](https://doi.org/10.1137/1035089), *Semi-Infinite Programming: Theory, Methods, and Applications*; [Kelley 1960](https://doi.org/10.1137/0108053), *The Cutting-Plane Method for Solving Convex Programs*; [Duran & Grossmann 1986](https://doi.org/10.1007/bf02592064), *An outer-approximation algorithm for a class of mixed-integer nonlinear programs*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*


### Parametric Minimization Stability under Uniform Convergence

`PaperLib.Optimization.VariationalStability.ParametricMinimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/ParametricMinimization.lean) · 30 public theorems · 3 definitions · 517 lines

Flags: 1 formalization caveat

This module develops parametric minimization stability (Berge / Bank–Guddat–Klatte–Kummer–Tammer stability) on pseudometric and metric spaces, structured cleanly into quantitative $(\varepsilon, \delta)$ perturbation estimates and general filter convergence under uniform convergence on a compact containment set `K ⊆ U`:

- **One-sided excess distance, minimizer sets, and minimum values** (`oneSidedDist`, `argminSet`, `minVal`): directed real excess $e(A, B) = \sup_{x \in A} \mathrm{dist}(x, B)$, exact global minimizer set $\mathrm{argmin}_U(f) = \{u \in U \mid \forall v \in U,\ f(u) \le f(v)\}$, and optimal value $v^*(U, f) = \inf_{u \in U} f(u)$, together with Hausdorff-distance identities (`hausdorffDist_eq_max_oneSidedDist`, `hausdorffDist_singleton_eq_oneSidedDist`), closedness and level-set characterization of minimizers (`isClosed_argminSet`, `argminSet_eq_setOf_eq_sInf`), and subset invariance when $\mathrm{argmin}_U(f) \subseteq K \subseteq U$ (`minVal_eq_minVal_subset`, `argminSet_eq_argminSet_subset`).
- **Quantitative $(\varepsilon, \delta)$ perturbation stability**: uniform optimal-value bound (`abs_minVal_sub_le_of_forall_abs_sub_le`), pointwise distance-to-minimizers stability (`exists_pos_forall_infDist_argminSet_lt`), one-sided excess stability (`exists_pos_oneSidedDist_argminSet_le`), and unique-minimizer Hausdorff stability (`exists_pos_hausdorffDist_argminSet_singleton_le`). These quantitative estimates directly support both almost-sure and in-probability stochastic convergence arguments.
- **Filter stability under uniform convergence**: for any filter `l : Filter ι` and family `fSeq : ι → α → ℝ` converging uniformly to `f` on `K`, convergence of minimum values (`tendsto_minVal_of_tendstoUniformlyOn`), vanishing one-sided excess distance (`tendsto_oneSidedDist_argminSet_of_tendstoUniformlyOn`), and under uniqueness `argminSet U f = {u₀}` both Hausdorff convergence (`tendsto_hausdorffDist_argminSet_of_tendstoUniformlyOn_unique`) and convergence of minimizer selections (`tendsto_of_mem_argminSet_of_tendstoUniformlyOn_unique`).

**Main declarations**

- `VariationalAnalysis.oneSidedDist`, `VariationalAnalysis.oneSidedDist_def`, `VariationalAnalysis.oneSidedDist_empty_left`, `VariationalAnalysis.oneSidedDist_nonneg`, `VariationalAnalysis.oneSidedDist_le_of_forall_infDist_le`, `VariationalAnalysis.infDist_le_oneSidedDist`, `VariationalAnalysis.hausdorffDist_eq_max_oneSidedDist`, `VariationalAnalysis.hausdorffDist_singleton_eq_oneSidedDist`.
- `VariationalAnalysis.argminSet`, `VariationalAnalysis.argminSet_def`, `VariationalAnalysis.mem_argminSet_iff`, `VariationalAnalysis.argminSet_subset`, `VariationalAnalysis.argminSet_eq_setOf_eq_sInf`, `VariationalAnalysis.isClosed_argminSet`.
- `VariationalAnalysis.minVal`, `VariationalAnalysis.minVal_def`, `VariationalAnalysis.minVal_eq_of_mem_argminSet`, `VariationalAnalysis.minVal_le_of_mem`, `VariationalAnalysis.minVal_eq_minVal_subset`, `VariationalAnalysis.argminSet_eq_argminSet_subset`.
- `VariationalAnalysis.abs_minVal_sub_le_of_forall_abs_sub_le`, `VariationalAnalysis.exists_pos_forall_infDist_argminSet_lt`, `VariationalAnalysis.exists_pos_oneSidedDist_argminSet_le`, `VariationalAnalysis.exists_pos_hausdorffDist_argminSet_singleton_le`.
- `VariationalAnalysis.tendsto_minVal_of_tendstoUniformlyOn`, `VariationalAnalysis.tendsto_oneSidedDist_argminSet_of_tendstoUniformlyOn`, `VariationalAnalysis.tendsto_hausdorffDist_argminSet_of_tendstoUniformlyOn_unique`, `VariationalAnalysis.tendsto_of_mem_argminSet_of_tendstoUniformlyOn_unique`.

**Literature-linked results**

- *theorem, exact match* — Continuity of optimal values, upper semicontinuity of argmin sets in excess distance, and unique-minimizer convergence under uniform convergence. (4 declarations; Bank, Guddat, Klatte et al. 1982; Bonnans & Shapiro 2000)

**Sources**: [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Stochastic Lower Epi-Convergence and Argmin Consistency

`PaperLib.Optimization.VariationalStability.StochasticEpiConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/StochasticEpiConvergence.lean) · 29 public theorems · 3 definitions · 721 lines

This module develops lower semicontinuous approximation in probability and stochastic epi-convergence for sample-based optimization problems on topological and pseudometric spaces, following Vogel and Lachout (2003, Parts I and II) and Rockafellar and Wets (2009, Chapter 7).

**Main declarations**

- **Scalar lower approximation in probability**: `VariationalAnalysis.TendstoLowerInProb`, `VariationalAnalysis.tendstoLowerInProb_def`, `VariationalAnalysis.tendstoLowerInProb_iff`, `VariationalAnalysis.tendstoLowerInProb_iff_lt`, `VariationalAnalysis.tendstoLowerInProb_of_tendstoInMeasure`, `VariationalAnalysis.TendstoLowerInProb.mono_ae`, `VariationalAnalysis.TendstoLowerInProb.add`.
- **Pointwise and setwise lower approximation in probability**: `VariationalAnalysis.TendstoLowerInProbAt`, `VariationalAnalysis.tendstoLowerInProbAt_iff_ball`, `VariationalAnalysis.tendstoLowerInProbAt_iff_csInf_ball`, `VariationalAnalysis.TendstoLowerInProbOn`, `VariationalAnalysis.bddBelow_image_of_lowerSemicontinuousOn`, `VariationalAnalysis.tendstoLowerInProbOn_iff_csInf`.
- **Argmin attainment and variational convergence** (using canonical `Optimization.argminOn`): `VariationalAnalysis.isCompact_argminOn`, `VariationalAnalysis.nonempty_argminOn`, `VariationalAnalysis.csInf_image_eq_of_mem_argminOn`, `VariationalAnalysis.exists_mem_argminOn_dist_eq_infDist`, `VariationalAnalysis.tendstoLowerInProbAt_of_localInf`, `VariationalAnalysis.tendstoLowerInProbOn_of_forall_at`, `VariationalAnalysis.tendsto_measure_infDist_argminOn_gt_zero_of_approx`, `VariationalAnalysis.tendsto_measure_infDist_argminOn_gt_zero`, `VariationalAnalysis.tendsto_measure_infDist_argminOn_gt_zero_of_tendstoInMeasure`, `VariationalAnalysis.tendsto_measureReal_infDist_argminOn_gt_zero`, `VariationalAnalysis.tendstoInMeasure_sInf_of_tendstoLowerInProbOn`, `VariationalAnalysis.tendstoInMeasure_sInf_of_tendstoInMeasure`.
- **Uniform base case and concrete witnesses**: `VariationalAnalysis.tendstoLowerInProbOn_of_uniform_tendstoInMeasure`, `VariationalAnalysis.tendstoLowerInProbOn_real_pos_witness`, `VariationalAnalysis.exists_tendstoLowerInProbOn_not_argmin_consistent`.

**Literature-linked results**

- *theorem, close match* — Argmin consistency and optimal-value convergence in measure from stochastic lower epi-convergence and uniform convergence in measure. (4 declarations; Vogel & Lachout 2003; Vogel & Lachout 2003)

**Sources**: [Vogel & Lachout 2003](https://openalex.org/W2295117481), *On continuous convergence and epi-convergence of random functions. Part I: Theory and relations*; [Vogel & Lachout 2003](https://openalex.org/W2185289098), *On continuous convergence and epi-convergence of random functions. Part II: Sufficient conditions and applications*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Quantitative Attouch–Wets Subdifferential Stability and Sharpness

`PaperLib.Optimization.VariationalStability.SubdiffStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/SubdiffStability.lean) · 32 public theorems · 2 definitions · 815 lines

Quantitative Attouch–Wets Hölder stability for convex subdifferentials in $\Gamma_0(H)$ on real Hilbert spaces $H$, one-sided excess stability for a fixed target $g \in \Gamma_0(H)$ without conjugate bounds on $f$, and one-dimensional sharpness counterexamples:

1. **Convex and $\Gamma_0(H)$ subdifferential-graph bridges**: `VariationalAnalysis.setValuedGraph_innerLimitingSubdiff_eq_of_convex_epigraph` and `VariationalAnalysis.InGamma0.setValuedGraph_innerLimitingSubdiff_eq` identify the graph of `VariationalAnalysis.innerLimitingSubdiff` with the graph of `TauCeti.subdifferential (innerₗ H)` whenever `epigraph f` is convex.
2. **Two-sided quantitative Attouch–Wets stability**: universal `ρ`-only constants `VariationalAnalysis.attouchWetsRadius` and `VariationalAnalysis.attouchWetsConst` control the `ρ`-truncated Hausdorff distance between subdifferential graphs at rate $O(\sqrt{\hat{d}})$ when origin distances to `epigraph f`, `epigraph g`, `epigraph f⋆`, and `epigraph g⋆` are `< ρ`.
3. **One-sided excess stability for fixed $g \in \Gamma_0(H)$**: constants $(\alpha, \bar{\rho})$ depending only on $(\rho, g)$ bound the `ρ`-truncated excess of $\mathrm{gph}\,\partial f$ over $\mathrm{gph}\,\partial g$ for all $f \in \Gamma_0(H)$ with origin epigraph distances `< ρ`.
4. **Sharpness counterexamples on $\mathbb{R}$**: $f_n(z) = -(n + 1)z$ vs $g(z) = 0$ refutes $f$-independent two-sided bounds, while $g(z) = -M$ and $f(z) = -M + \frac{1}{2}z$ achieve zero $\bar{\rho}$-truncated epigraphical distance with $1$-truncated subdifferential excess $1 / 2$.

**Main declarations**

- `VariationalAnalysis.setValuedGraph_innerLimitingSubdiff_eq_of_convex_epigraph`, `VariationalAnalysis.InGamma0.setValuedGraph_innerLimitingSubdiff_eq`.
- `VariationalAnalysis.attouchWetsRadius`, `VariationalAnalysis.attouchWetsConst`, `VariationalAnalysis.truncEdistExcess_graph_innerLimitingSubdiff_le`, `VariationalAnalysis.truncHausdorffEDist_graph_innerLimitingSubdiff_le`, `VariationalAnalysis.attouch_wets_subdiff_stability`, `VariationalAnalysis.truncHausdorffEDist_graph_innerLimitingSubdiff_le_ofReal_sqrt`, `VariationalAnalysis.truncHausdorffEDist_graph_innerLimitingSubdiff_coe_le_iSup`, `VariationalAnalysis.truncHausdorffEDist_graph_innerLimitingSubdiff_coe_le_ofReal_sqrt`.
- `VariationalAnalysis.exists_truncEdistExcess_graph_innerLimitingSubdiff_le`, `VariationalAnalysis.exists_truncEdistExcess_graph_innerLimitingSubdiff_le_ofReal_sqrt`, `VariationalAnalysis.exists_truncEdistExcess_graph_innerLimitingSubdiff_coe_le_ofReal_sqrt`.
- `VariationalAnalysis.attouchWets_sharpness_twoSided_seq`, `VariationalAnalysis.not_exists_truncHausdorffEDist_graph_bound_without_conjugate`, `VariationalAnalysis.attouchWets_sharpness_oneSided_of_le`, `VariationalAnalysis.attouchWets_sharpness_oneSided`, `VariationalAnalysis.not_exists_truncEdistExcess_graph_bound_without_conjugate`.

**Literature-linked results**

- *theorem, exact match* — Square-root Attouch-Wets graphical stability bounds for convex subdifferentials and necessity of conjugate-bound hypotheses. (4 declarations; Attouch & Wets 1991; Attouch & Wets 1993; Rockafellar & Wets 1998)

**Sources**: [Attouch & Wets 1991](https://doi.org/10.1090/s0002-9947-1991-1018570-0), *Quantitative stability of variational systems. I. The epigraphical distance*; [Attouch & Wets 1993](https://doi.org/10.1137/0803016), *Quantitative Stability of Variational Systems II. A Framework for Nonlinear Conditioning*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*


### Extended Excess, Truncated Hausdorff Distance, and Quantitative Variational Error Bounds

`PaperLib.Optimization.VariationalStability.TruncatedExcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/TruncatedExcess.lean) · 64 public theorems · 3 definitions · 726 lines

This module develops asymmetric extended excess (`Metric.edistExcess`), truncated asymmetric excess (`Metric.truncEdistExcess`), and truncated Hausdorff distance (`Metric.truncHausdorffEDist`) on pseudometric and pseudo-emetric spaces, preserving the canonical `ℝ≥0∞` variational boundary conventions $\mathrm{dist}(x, \emptyset) = \infty$, $\mathrm{exs}(\emptyset; D) = 0$, and $\mathrm{exs}(C; \emptyset) = \infty$ for $C \neq \emptyset$.

**Main declarations**

- `Metric.edistExcess`, `Metric.edistExcess_trichotomy`, `Metric.edistExcess_triangle`, `Metric.edistExcess_eq_zero_iff_subset_closure`, `IsClosed.edistExcess_eq_zero_iff`, `Metric.exists_edist_le_edistExcess`: asymmetric extended excess and attainment calculus.
- `Metric.truncEdistExcess`, `Metric.truncHausdorffEDist`, `Metric.truncHausdorffEDist_le_iff`, `Metric.truncHausdorffEDist_mono_radius`, `Metric.truncHausdorffEDist_le_hausdorffEDist`: truncated excess and truncated Hausdorff distance relative to `closedBall 0 ρ`.
- `Metric.truncEdistExcess_dom_le_of_lt`, `Metric.truncEdistExcess_dom_dist_le_of_lt`, `Metric.truncEdistExcess_dom_le_of_isClosed`, `Metric.truncEdistExcess_dom_dist_le_of_isClosed`, `Metric.truncEdistExcess_zeroMem_le_of_isClosed`: quantitative solution-set error bounds.
- `Metric.truncHausdorffEDist_epigraph_le`, `Metric.truncHausdorffEDist_epigraph_le_ofReal`, `Metric.truncHausdorffEDist_epigraph_ereal_le_ofReal`: epigraphical uniform-supremum bounds.
- `Metric.exists_edistExcess_ne_hausdorffEDist_witness`, `Metric.exists_truncHausdorffEDist_lt_top_hausdorffEDist_eq_top_witness`: `[Nontrivial]` asymmetry and unbounded-ray truncation witnesses on real normed spaces.

**Literature-linked results**

- *theorem, exact match* — Closure characterization, supremal infDist formula, and monotonicity properties of extended and truncated excesses. (4 declarations; Attouch & Wets 1991; Rockafellar & Wets 1998)

**Sources**: [Attouch & Wets 1991](https://doi.org/10.1090/s0002-9947-1991-1018570-0), *Quantitative stability of variational systems. I. The epigraphical distance*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*


### Tychonoff Well-Posedness and Topological Variational Principles

`PaperLib.Optimization.VariationalStability.TychonoffWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/TychonoffWellPosedness.lean) · 93 public theorems · 11 definitions · 1,146 lines

Tychonoff well-posedness of optimization problems on general topological spaces and the Kenderov–Revalski topological and strong topological variational principles, together with their converse characterizations of completely regular ($T_{3\frac{1}{2}}$) and first-countable $T_{3\frac{1}{2}}$ spaces:

- **Complete regularity and closure separation**: equivalence of $T_{3\frac{1}{2}}$ spaces with Hausdorff completely regular spaces (`t35Space_iff_t2Space_and_completelyRegularSpace`) and Cullen's closure-separation characterization (`completelyRegularSpace_iff_not_mem_closure_image`, `t35Space_iff_t2Space_and_not_mem_closure_image`).
- **Effective domain, properness, and real bounds**: `VariationalAnalysis.finiteDom`, `VariationalAnalysis.IsFiniteProper`, `VariationalAnalysis.IsRealBoundedBelow`, and `VariationalAnalysis.IsRealBoundedAbove` for extended-real functionals $f : X \to [-\infty, +\infty]$, with finiteness of $\inf_X f$ and $\sup_X f$ and negation duality.
- **Minimizing/maximizing sequences, strong extrema, and Tychonoff well-posedness**: `VariationalAnalysis.IsMinimizingSeq`, `VariationalAnalysis.IsMaximizingSeq`, `VariationalAnalysis.IsStrongMinAt`, `VariationalAnalysis.IsStrongMaxAt`, `VariationalAnalysis.IsTychonoffWellPosedMin`, and `VariationalAnalysis.IsTychonoffWellPosedMax`, including automatic uniqueness of global extrema in $T_1$ spaces (`VariationalAnalysis.isStrongMinAt_iff_of_t1Space`) and real benchmark witnesses ($x^2$, $0$, $e^x$).
- **Kenderov–Revalski topological variational principles**: exact-norm bounded continuous perturbations securing global minima on completely regular spaces (`VariationalAnalysis.exists_boundedContinuous_isMinOn_norm_lt_and_eq`, `VariationalAnalysis.exists_boundedContinuous_isMinOn_norm_eq`), strict continuous bumps at points with countably generated neighborhoods (`VariationalAnalysis.exists_boundedContinuous_pos_and_tendsto_of_nhds_countablyGenerated`), and strong minima on $T_{3\frac{1}{2}}$ spaces (`VariationalAnalysis.exists_boundedContinuous_isStrongMinAt`, `VariationalAnalysis.exists_boundedContinuous_isStrongMinAt_of_lt_iInf_add`).
- **Converse topological characterizations**: closed-set $\{0, 1\}$-indicators (`VariationalAnalysis.closedZeroOneIndicator`) and two-way variational characterizations of $T_{3\frac{1}{2}}$ spaces (`VariationalAnalysis.t35Space_iff_variational_principle`) and first-countable $T_{3\frac{1}{2}}$ spaces (`VariationalAnalysis.t35Space_and_firstCountable_iff_strong_variational`).

**Main declarations**

- `t35Space_iff_t2Space_and_completelyRegularSpace`, `completelyRegularSpace_iff_not_mem_closure_image`, `t35Space_iff_t2Space_and_not_mem_closure_image`.
- `VariationalAnalysis.finiteDom`, `VariationalAnalysis.IsFiniteProper`, `VariationalAnalysis.IsRealBoundedBelow`, `VariationalAnalysis.IsRealBoundedAbove`, `VariationalAnalysis.coe_toReal_iInf`, `VariationalAnalysis.coe_toReal_iSup`, `VariationalAnalysis.isRealBoundedBelow_iff_iInf_ne_bot`, `VariationalAnalysis.isRealBoundedAbove_iff_iSup_ne_top`.
- `VariationalAnalysis.IsMinimizingSeq`, `VariationalAnalysis.IsMaximizingSeq`, `VariationalAnalysis.IsStrongMinAt`, `VariationalAnalysis.IsStrongMaxAt`, `VariationalAnalysis.IsTychonoffWellPosedMin`, `VariationalAnalysis.IsTychonoffWellPosedMax`, `VariationalAnalysis.isStrongMinAt_iff_of_t1Space`, `VariationalAnalysis.isStrongMaxAt_iff_of_t1Space`.
- `VariationalAnalysis.isStrongMinAt_sq_zero`, `VariationalAnalysis.isTychonoffWellPosedMin_sq`, `VariationalAnalysis.not_isTychonoffWellPosedMin_const_zero`, `VariationalAnalysis.not_isTychonoffWellPosedMin_exp`.
- `VariationalAnalysis.exists_boundedContinuous_isMinOn_norm_lt_and_eq`, `VariationalAnalysis.exists_boundedContinuous_isMinOn_norm_eq`, `VariationalAnalysis.exists_boundedContinuous_pos_and_tendsto_of_nhds_countablyGenerated`, `VariationalAnalysis.exists_boundedContinuous_isStrongMinAt`, `VariationalAnalysis.exists_boundedContinuous_isStrongMinAt_of_lt_iInf_add`.
- `VariationalAnalysis.closedZeroOneIndicator`, `VariationalAnalysis.t35Space_of_closedIndicator_variational`, `VariationalAnalysis.t35Space_of_variational_principle`, `VariationalAnalysis.t35Space_iff_variational_principle`, `VariationalAnalysis.t35Space_and_firstCountable_of_strong_variational`, `VariationalAnalysis.t35Space_and_firstCountable_iff_strong_variational`.

**Literature-linked results**

- *theorem, exact match* — Ill-posedness witnesses and existence of arbitrarily small bounded continuous perturbations attaining strong minima on Tychonoff spaces. (4 declarations; Dontchev & Zolezzi 1993; Kenderov & Revalski 1993)

**Sources**: [Dontchev & Zolezzi 1993](https://doi.org/10.1007/bfb0084195), *Well-Posed Optimization Problems*; [Kenderov & Revalski 1993](https://doi.org/10.1090/s0002-9939-1993-1137224-0), *The Banach-Mazur Game and Generic Existence of Solutions to Optimization Problems*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*


### Automatic Minorants, Wijsman Conjugate Duality, and Attouch Subdifferential Stability

`PaperLib.Optimization.VariationalStability.WijsmanAttouch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalStability/WijsmanAttouch.lean) · 36 public theorems · 0 definitions · 1,004 lines

For proper, convex, lower-semicontinuous functionals (`VariationalAnalysis.InGamma0`) on real Hilbert and finite-dimensional spaces, this module establishes Mosco congruence and convex permanence, automatic uniform radial affine minorants and minorant-free Moreau–Yosida and proximal stability, Wijsman's Legendre–Fenchel conjugate duality theorem, and Attouch's subdifferential and normal-cone graphical convergence theorems.

**Main declarations**

- `VariationalAnalysis.tendstoMosco_congr`, `VariationalAnalysis.tendstoMosco_congr_iff`, `VariationalAnalysis.tendstoMosco_const_of_convex_epigraph`, `VariationalAnalysis.InGamma0.tendstoMosco_const`, `VariationalAnalysis.exists_tendstoMosco_nontrivial_witness`, `VariationalAnalysis.exists_not_tendstoMosco_nontrivial_witness`.
- `VariationalAnalysis.exists_uniform_radial_minorant_of_tendstoMosco`, `VariationalAnalysis.tendsto_moreauYosida_of_tendstoMosco`, `VariationalAnalysis.tendsto_toReal_moreauYosida_of_tendstoMosco`, `VariationalAnalysis.tendsto_proximalOp_of_tendstoMosco`, `VariationalAnalysis.tendsto_proximalOp_of_tendstoMosco_of_tendsto`, `VariationalAnalysis.tendsto_toReal_moreauYosida_of_tendstoMosco_of_tendsto`, `VariationalAnalysis.tendsto_moreauYosida_of_tendstoMosco_of_tendsto`.
- `VariationalAnalysis.tendstoMosco_fenchelConjugate`, `VariationalAnalysis.tendstoMosco_fenchelConjugate_iff`, `TauCeti.TendstoGamma.fenchelConjugate`, `VariationalAnalysis.tendstoGamma_fenchelConjugate_iff`.
- `VariationalAnalysis.innerLimitingSubdiff_eq_subdifferential_of_convex_epigraph`, `VariationalAnalysis.InGamma0.innerLimitingSubdiff_eq_subdifferential`, `VariationalAnalysis.tendstoGraphical_subdifferential_of_tendstoMosco`, `VariationalAnalysis.tendstoGraphical_innerLimitingSubdiff_of_tendstoMosco`, `TopologicalSpace.TendstoPK.tendstoGraphical_innerLimitingSubdiff_charIndicator`, `TopologicalSpace.TendstoPK.tendstoGraphical_convexNormalCone`, `TopologicalSpace.TendstoPK.tendstoGraphical_innerLimitingNormalCone`.

**Literature-linked results**

- *theorem, exact match* — Mosco and epi-convergence bicontinuity of Fenchel conjugation and Attouch graphical convergence of convex subdifferentials. (5 declarations; Mosco 1969; Attouch 1984; Beer 1993)

**Sources**: [Mosco 1969](https://doi.org/10.1016/0001-8708(69)90009-7), *Convergence of convex sets and of solutions of variational inequalities*; [Attouch 1984](https://openalex.org/W1517403807), *Variational Convergence for Functions and Operators*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


