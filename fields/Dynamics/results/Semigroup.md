# Semigroup

Area `PaperLib.Dynamics.Semigroup` of DeepMind's PaperLib: 25 modules, 988 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarrierDissipativity` | 27 | Barrier Method for Ultimate Dissipativity |
| `BoxDimension` | 62 | Finite Diameter Coverings and Upper Box-Counting Dimension |
| `CompactPersistence` | 10 | Compact-Semiflow Uniform Persistence and Logistic Witnesses |
| `Defs` | 78 | Continuous Dynamical Semigroups, Dissipativity, and Global Attractors |
| `DichotomyIntegral` | 13 | Naulin–Pinto Dichotomy Integral Inequalities and Two-Sided Bellman–Grönwall Bounds |
| `DiscreteExponentialAttractor` | 34 | Discrete-Time Exponential Attractors and Banach Smoothing-Contraction Construction |
| `EventualSemiflow` | 47 | Connectedness of Omega-Limit Sets, Subset Semiflows, and Eventual Invariant Cores |
| `ExponentialAttraction` | 40 | Continuous-Time Exponential Attraction, Rate Uniformization, and Transitivity |
| `ExponentialAttractor` | 50 | Continuous-Time Exponential Attractors, Hölder Lifting, and Banach Existence |
| `ExponentialDichotomy` | 42 | Exponential Dichotomies and Green Kernels for Strongly Continuous Groups |
| `GlobalAttractor` | 25 | Characterization and Uniqueness of Compact Global Attractors |
| `HausdorffSemidistance` | 72 | Asymmetric Hausdorff Semidistance and Local-Hölder Attraction Transitivity |
| `HilbertSqueezing` | 8 | Hausdorff Dimension Bounds, Hilbert-Space Orthogonal Squeezing, and Uniform Grönwall |
| `Koopman` | 101 | Koopman Composition Operators, Infinitesimal Generators, and $L^2$ Pullback Bounds |
| `LyapunovFunction` | 40 | Stationary Points, Strict Lyapunov Functions, Gradient Systems, and LaSalle's Invariance Principle |
| `OmegaLimit` | 39 | Tail Orbits, Absorbing Tail-Orbit Reduction, and Omega-Limit Sets |
| `OrbitStability` | 22 | Orbit Stability Sets and Godelle's Theorem |
| `Persistence` | 64 | Persistence Theory, Weak Repulsion, and Excursion Recovery |
| `PrecompactPseudometric` | 28 | Sequentially Precompact Pseudometrics and Contractive-Plus-Precompact Smoothness |
| `PsiCriterion` | 30 | The Contractive $\Psi$-Criterion for Asymptotic Smoothness |
| `QuasiStability` | 64 | Compact Seminorms, Quasi-Stability Squeezing, and Second-Order Fractal Dimension |
| `QuasiStableAttractor` | 24 | Quasi-Stable Semigroups, Young-Scaled Reductions, and Compact Global Attractors |
| `Reversible` | 19 | Reversible Continuous Dynamical Semigroups and Concentration on Stationary Points |
| `SmoothCutoff` | 21 | Smooth Unit Bump and Radial Cutoff Maps on Normed Spaces |
| `SqueezingDimension` | 28 | Finite-Dimensional Squeezing and Explicit Upper Box-Counting Dimension Bounds |

### Barrier Method for Ultimate Dissipativity

`PaperLib.Dynamics.Semigroup.BarrierDissipativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/BarrierDissipativity.lean) · 27 public theorems · 2 definitions · 1,453 lines

This module develops the abstract **barrier method** for proving ultimate dissipativity and constructing closed, bounded, forward-invariant absorbing sets for continuous-time dynamical semigroups $(S_t, H)$ on pseudometric spaces, covering both the linear-damping case ($\gamma = 0$) and the nonlinear-damping case ($\gamma > 0$, canonically $0 < \gamma < 1$) with sublinear balancing growth.

**Main declarations**

- `Dynamics.Semigroup.expDecay_of_integral_dissipation`, `Dynamics.Semigroup.barrierDecay_of_integral_ineq`: integral-to-exponential decay bridges for continuous functions satisfying integral dissipation inequalities on $[s, t]$.
- `Dynamics.Semigroup.tendsto_div_rpow_of_tendsto_rpow_div`, `Dynamics.Semigroup.tendsto_div_rpow_of_tendsto_rpow_sub_mul`: equivalent formulations of the sublinear balancing condition $b(\sigma) / \sigma^{1/\gamma - 1} \to 0$.
- `Dynamics.Semigroup.barrierSigma`, `Dynamics.Semigroup.barrierResidual`, `Dynamics.Semigroup.barrierSigma_mem`, `Dynamics.Semigroup.tendsto_barrierResidual_div_atTop`, `Dynamics.Semigroup.barrier_elimination_forall_ge`: monotone barrier scale, residual bound with sublinear asymptotic ratio $\Phi(E)/E \to 0$, and global-in-time barrier elimination.
- `Dynamics.Semigroup.exists_closed_bounded_forwardInvariant_absorbingSet_of_barrier_zero`, `Dynamics.Semigroup.isUltimatelyDissipative_of_barrier_zero`, `Dynamics.Semigroup.exists_closed_bounded_forwardInvariant_absorbingSet_of_barrier_pos`, `Dynamics.Semigroup.isUltimatelyDissipative_of_barrier_pos`, `Dynamics.Semigroup.exists_closed_bounded_forwardInvariant_absorbingSet_of_barrier`, `Dynamics.Semigroup.isUltimatelyDissipative_of_barrier`, `Dynamics.Semigroup.exists_closed_bounded_forwardInvariant_absorbingSet_of_perturbed_barrier`, `Dynamics.Semigroup.isUltimatelyDissipative_of_perturbed_barrier`: linear, nonlinear, unified ($\gamma \ge 0$), and perturbed energy-functional ($V_\varepsilon = E + \varepsilon \Psi$) barrier dissipativity theorems.
- `Dynamics.Semigroup.isUltimatelyDissipative_expContractionFlow_of_barrier`, `Dynamics.Semigroup.not_isUltimatelyDissipative_id`, `Dynamics.Semigroup.not_tendsto_balancing_one`: concrete $\gamma = 1/2$ non-vacuity witness and $\gamma = 1$ sharpness counterexamples.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Pata & Zelik 2006](https://doi.org/10.1088/0951-7715/19/7/001), *Smooth attractors for strongly damped wave equations*


### Finite Diameter Coverings and Upper Box-Counting Dimension

`PaperLib.Dynamics.Semigroup.BoxDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/BoxDimension.lean) · 62 public theorems · 6 definitions · 935 lines

Flags: 2 formalization caveats

Finite bounded-diameter coverings (`Metric.HasDiamCover`), natural-valued diameter-covering numbers (`Metric.diamCoveringNumber`), bridges to Mathlib's covering and packing numbers (`Metric.coveringNumber`, `Metric.externalCoveringNumber`, `Metric.packingNumber`), and extended and real upper box-counting (Minkowski) dimensions (`Metric.eUpperBoxDim`, `Metric.HasFiniteUpperBoxDim`, `Metric.realUpperBoxDim`) in pseudometric spaces.

**Main declarations**

- `Metric.HasDiamCover`, `Metric.diamCoveringNumber`, `Metric.diamCoveringNumber_mono`, `Metric.exists_finset_isSeparated_card_eq_packingNumber`, `Metric.diamCoveringNumber_two_mul_le_packingNumber`: finite diameter coverings and bridges to `Metric.coveringNumber`, `Metric.externalCoveringNumber`, and `Metric.packingNumber`.
- `Metric.boxDimScaleRatio`, `Metric.eUpperBoxDim`, `Metric.HasFiniteUpperBoxDim`, `Metric.realUpperBoxDim`, `Metric.coe_realUpperBoxDim_of_lt_top`, `Metric.hasFiniteUpperBoxDim_closure_iff`: logarithmic scale ratios, upper box-counting dimensions, ball/packing equivalences, closure invariance, and power-law criteria (`Metric.hasFiniteUpperBoxDim_of_hasDiamCover_rpow`, `Metric.realUpperBoxDim_le_of_hasDiamCover_rpow`).
- `Metric.HasFiniteUpperBoxDim.image_of_dist_le_mul_rpow`, `Metric.realUpperBoxDim_image_le_of_dist_le_mul_rpow`, `Metric.HasFiniteUpperBoxDim.prod`, `Metric.realUpperBoxDim_prod_le`, `Metric.realUpperBoxDim_Icc_le_one`, `Metric.realUpperBoxDim_Icc`, `Metric.not_hasFiniteUpperBoxDim_closedBall_lp_top`: Hölder image scaling, product subadditivity, closed-interval bounds and evaluation on `[a, b] ⊆ ℝ`, and non-tautology witness on `ℓ^∞(ℕ, ℝ)`.

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Eden, Foias, Nicolaenko & Temam 1994](https://openalex.org/W1535818806), *Exponential Attractors for Dissipative Evolution Equations*


### Compact-Semiflow Uniform Persistence and Logistic Witnesses

`PaperLib.Dynamics.Semigroup.CompactPersistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/CompactPersistence.lean) · 10 public theorems · 1 definitions · 483 lines

This module establishes uniform $\rho$-persistence criteria from uniform weak $\rho$-persistence under compactness hypotheses, together with positive and sharpness witnesses on the unit interval:

1. A general compactness-subsequence persistence principle (`isUniformlyPersistentOn_of_subseq`, private helper) combining excursion intervals from uniform weak persistence with sequential compactness of boundary-crossing states.
2. Compactness-assisted uniform persistence theorems on closed forward-invariant subsets $X$:
- `Dynamics.Semigroup.isUniformlyPersistentOn_of_compact_closure_image`: when $\overline{S_{t_0}(X)}$ is compact for some $t_0 \ge 0$; and
- `Dynamics.Semigroup.isUniformlyPersistentOn_of_isCompactGlobalAttractorOn`: when $S$ admits a compact global attractor relative to $X$.
3. Concrete witnesses on $[0, 1] \subseteq \mathbb{R}$ with $\rho = \mathrm{id}$: the closed-form logistic flow `Dynamics.Semigroup.logisticUnitFlow` as a positive witness via `Dynamics.Semigroup.isUniformlyPersistentOn_of_compact_closure_image`, and the identity flow `expContractionFlow 0` on $[0, 1]$ showing sharpness of uniform weak persistence.

**Main declarations**

- `Dynamics.Semigroup.isUniformlyPersistentOn_of_compact_closure_image`: uniform persistence from uniform weak persistence and compactness of $\overline{S_{t_0}(X)}$.
- `Dynamics.Semigroup.isUniformlyPersistentOn_of_isCompactGlobalAttractorOn`: uniform persistence from uniform weak persistence and a relative compact global attractor.
- `Dynamics.Semigroup.logisticUnitFlow`: explicit logistic flow $x / (x + (1 - x) e^{-t})$ on $\mathbb{R}$.
- `Dynamics.Semigroup.isUniformlyPersistentOn_logisticUnitFlow`: positive uniform persistence witness for `Dynamics.Semigroup.logisticUnitFlow` on $[0, 1]$.
- `Dynamics.Semigroup.not_isUniformlyPersistentOn_expContractionFlow_zero_unit`: negative sharpness witness for `PaperLib.Dynamics.Semigroup.expContractionFlow` at $\gamma = 0$ on $[0, 1]$.

**Sources**: [Smith & Thieme 2010](https://doi.org/10.1090/gsm/118), *Dynamical Systems and Population Persistence*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Thieme 1993](https://doi.org/10.1137/0524026), *Persistence under Relaxed Point-Dissipativity (with Application to an Endemic Model)*; [Magal & Zhao 2005](https://doi.org/10.1137/s0036141003439173), *Global Attractors and Steady States for Uniformly Persistent Dynamical Systems*


### Continuous Dynamical Semigroups, Dissipativity, and Global Attractors

`PaperLib.Dynamics.Semigroup.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/Defs.lean) · 78 public theorems · 12 definitions · 905 lines

This module develops the foundational definitions and basic properties of continuous-time dissipative dynamical systems on sets, topological spaces, pseudometric spaces, and real normed spaces:

1. Forward invariance (`IsForwardInvariant`), strict invariance (`PaperLib.Dynamics.Semigroup.IsStrictlyInvariant`), continuous dynamical semigroups (`PaperLib.Dynamics.Semigroup.IsContinuousSemigroup`), closure invariance, and bridges from `Flow` and from `TauCeti.Semigroups.StronglyContinuousSemigroup` ($C_0$-semigroups).
2. The canonical linear exponential contraction semigroup `PaperLib.Dynamics.Semigroup.expContractionFlow` ($S_\gamma(t)(x) = e^{-\gamma t} x$) on a real normed space, together with its bundled continuous linear map `PaperLib.Dynamics.Semigroup.expContractionCLM` and continuous linear equivalence `PaperLib.Dynamics.Semigroup.expContractionCLE`.
3. Uniform attraction in the extended Hausdorff semidistance (`PaperLib.Dynamics.Semigroup.UniformlyAttracts`) and its real-valued Hausdorff semidistance characterization on eventually bounded orbits, absorbing sets (`PaperLib.Dynamics.Semigroup.IsAbsorbingSet`), ultimate dissipativity (`PaperLib.Dynamics.Semigroup.IsUltimatelyDissipative`), compact attracting sets (`PaperLib.Dynamics.Semigroup.HasCompactAttractingSet`), asymptotic smoothness (`PaperLib.Dynamics.Semigroup.IsAsymptoticallySmooth`), global attractors (`PaperLib.Dynamics.Semigroup.IsGlobalAttractor`), and compact global attractors (`PaperLib.Dynamics.Semigroup.IsCompactGlobalAttractor`), accompanied by concrete invariance, attraction, and dissipativity examples.

**Main declarations**

- `PaperLib.Dynamics.Semigroup.isForwardInvariant_iff_image_subset`, `PaperLib.Dynamics.Semigroup.IsStrictlyInvariant`, `PaperLib.Dynamics.Semigroup.IsContinuousSemigroup`: forward invariance, strict invariance, and continuous-time dynamical semigroup axioms.
- `PaperLib.Dynamics.Semigroup.StronglyContinuousSemigroup.isContinuousSemigroup_realOperator`, `PaperLib.Dynamics.Semigroup.ContractionSemigroup.isContinuousSemigroup_realOperator`: bridges from linear $C_0$-semigroups and contraction semigroups in `TauCeti` to `PaperLib.Dynamics.Semigroup.IsContinuousSemigroup`.
- `PaperLib.Dynamics.Semigroup.expContractionFlow`, `PaperLib.Dynamics.Semigroup.expContractionCLM`, `PaperLib.Dynamics.Semigroup.expContractionCLE`, `PaperLib.Dynamics.Semigroup.tendsto_const_mul_exp_neg_mul_atTop_nhds_zero`: linear exponential contraction flow, bundled continuous linear equivalence, and exponential decay limit.
- `PaperLib.Dynamics.Semigroup.UniformlyAttracts`, `PaperLib.Dynamics.Semigroup.IsAbsorbingSet`, `PaperLib.Dynamics.Semigroup.IsUltimatelyDissipative`, `PaperLib.Dynamics.Semigroup.HasCompactAttractingSet`, `PaperLib.Dynamics.Semigroup.IsAsymptoticallySmooth`, `PaperLib.Dynamics.Semigroup.IsGlobalAttractor`, `PaperLib.Dynamics.Semigroup.IsCompactGlobalAttractor`: uniform attraction, absorbing sets, ultimate dissipativity, compact attracting sets, asymptotic smoothness, and global attractors.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Ladyzhenskaya 1991](https://doi.org/10.1017/cbo9780511569418), *Attractors for Semigroups and Evolution Equations*


### Naulin–Pinto Dichotomy Integral Inequalities and Two-Sided Bellman–Grönwall Bounds

`PaperLib.Dynamics.Semigroup.DichotomyIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/DichotomyIntegral.lean) · 13 public theorems · 2 definitions · 880 lines

This module formalizes the classical homogeneous Naulin–Pinto dichotomy integral inequalities on compact intervals $[0, s]$ and the half-line $[0, \infty)$ (Naulin and Pinto, *Nonlinear Analysis* 31 (1998), 559–571), two-sided exponential Bellman–Grönwall sensitivity bounds on $\mathbb{R}$, and sharpness of the subcritical threshold $a_3 + a_4 < \alpha$.

**Main declarations**

- `Dynamics.dichotomyRatio`, `Dynamics.dichotomyExponent`: the contraction ratio $\varpi(\alpha, a_3, a_4) = (a_3 + a_4) / \alpha$ and decayed exponent $\alpha_1(\alpha, a_3, a_4) = \alpha - a_3 (1 - \varpi)^{-1}$.
- `Dynamics.naulin_pinto_dichotomy_Icc`, `Dynamics.naulin_pinto_dichotomy_Ici`: finite- and half-line homogeneous Naulin–Pinto dichotomy integral inequalities.
- `Dynamics.bellman_gronwall_two_sided`: two-sided exponential Bellman–Grönwall estimate on $\mathbb{R}$.
- `Dynamics.dichotomy_sharpness_witness`, `Dynamics.not_uniform_dichotomy_bound_of_threshold_eq`: sharpness counterexample $T(t) = 1 + t$ at the critical threshold $a_3 + a_4 = \alpha$.

**Sources**: [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Naulin & Pinto 1998](https://doi.org/10.1016/s0362-546x(97)00423-9), *Admissible perturbations of exponential dichotomy roughness*


### Discrete-Time Exponential Attractors and Banach Smoothing-Contraction Construction

`PaperLib.Dynamics.Semigroup.DiscreteExponentialAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/DiscreteExponentialAttractor.lean) · 34 public theorems · 4 definitions · 844 lines

This module develops discrete-time exponential attractors (inertial sets) for maps $V : H \to H$ on pseudometric spaces, real seminormed spaces, and real normed spaces, culminating in the Efendiev--Miranville--Zelik / Chueshov--Lasiecka Banach two-point smoothing-plus-contraction existence theorem ($0 \le \vartheta < 1 / 2$):

1. Discrete exponential attractors (`Dynamics.Semigroup.IsDiscreteExponentialAttractorOn`) on $B \subseteq H$, packaging inclusion $\mathfrak{E}_{\mathrm{d}} \subseteq B$, compactness, nonemptiness, finite upper box-counting dimension (`Metric.HasFiniteUpperBoxDim`), forward invariance $V(\mathfrak{E}_{\mathrm{d}}) \subseteq \mathfrak{E}_{\mathrm{d}}$, and exponential attraction of iterates $V^{[n]}(B)$ in `Metric.hausdorffESemidist`.
2. Single-scale relative ball-covering contractions (`Dynamics.Semigroup.HasBallContractionCover`), recursive $N_0^n$-point $\gamma^n (\mathrm{diam}(B) + 1)$-nets (`Dynamics.Semigroup.emzNetSeq`), and the explicit discrete exponential attractor `Dynamics.Semigroup.discreteExponentialAttractor` with upper box-counting dimension bound $\frac{\log N_0}{-\log \gamma}$ and real Hausdorff semidistance decay $(\mathrm{diam}(B) + 1) \gamma^n$.
3. Operator seminorm bounds from bounded unit-ball images (`Dynamics.Semigroup.norm_linearMap_le_of_isBounded_image_closedBall`), Lipschitz continuity and ball-covering contraction from two-point smoothing-plus-contraction estimates (`Dynamics.Semigroup.hasBallContractionCover_of_smoothing_contraction`), the Banach discrete exponential attractor theorems (`Dynamics.Semigroup.exists_isDiscreteExponentialAttractorOn_of_decomposition`, `Dynamics.Semigroup.exists_isDiscreteExponentialAttractorOn_of_pure_smoothing`), and positive and `[Nontrivial]` negative witnesses on real normed spaces.

**Main declarations**

- `Dynamics.Semigroup.IsDiscreteExponentialAttractorOn`: discrete exponential attractor predicate $\mathfrak{E}_{\mathrm{d}} \subseteq B$ for iterates $V^{[n]}$ on $B \subseteq H$.
- `Dynamics.Semigroup.HasBallContractionCover`, `Dynamics.Semigroup.emzNetSeq`, `Dynamics.Semigroup.discreteExponentialAttractor`, `Dynamics.Semigroup.upperBoxDim_discreteExponentialAttractor_le`, `Dynamics.Semigroup.hausdorffSemidist_iterate_discreteExponentialAttractor_le`, `Dynamics.Semigroup.isDiscreteExponentialAttractorOn_discreteExponentialAttractor`: metric ball-covering contraction construction of an explicit discrete exponential attractor with explicit upper box-counting dimension and Hausdorff semidistance attraction bounds.
- `Dynamics.Semigroup.norm_linearMap_le_of_isBounded_image_closedBall`, `Dynamics.Semigroup.lipschitzOnWith_of_smoothing_contraction`, `Dynamics.Semigroup.hasBallContractionCover_of_smoothing_contraction`, `Dynamics.Semigroup.exists_isDiscreteExponentialAttractorOn_of_decomposition`, `Dynamics.Semigroup.exists_isDiscreteExponentialAttractorOn_of_pure_smoothing`: Banach two-point smoothing-plus-contraction regularity, ball-covering contraction at factor $(1 + 2 \vartheta) / 2$, and discrete exponential attractor existence.
- `Dynamics.Semigroup.hasBallContractionCover_expContractionFlow`, `Dynamics.Semigroup.isDiscreteExponentialAttractorOn_singleton_zero_expContractionFlow`, `Dynamics.Semigroup.not_isDiscreteExponentialAttractorOn_singleton_zero_id`, `Dynamics.Semigroup.not_hasBallContractionCover_id_closedBall`: positive and `[Nontrivial]` negative witnesses on real normed spaces.

**Sources**: [Eden, Foias, Nicolaenko & Temam 1994](https://openalex.org/W1535818806), *Exponential Attractors for Dissipative Evolution Equations*; [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Efendiev, Miranville & Zelik 2000](https://doi.org/10.1016/s0764-4442(00)00259-7), *Exponential attractors for a nonlinear reaction-diffusion system in R3*; [Chueshov & Lasiecka 2008](https://doi.org/10.1090/memo/0912), *Long-time behavior of second order evolution equations with nonlinear damping*


### Connectedness of Omega-Limit Sets, Subset Semiflows, and Eventual Invariant Cores

`PaperLib.Dynamics.Semigroup.EventualSemiflow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/EventualSemiflow.lean) · 47 public theorems · 4 definitions · 752 lines

This module develops connectedness criteria for $\omega$-limit sets and compact global attractors, continuous semiflows on subsets (`Dynamics.Semigroup.IsSemiflowOn`), restricted subspace semigroups (`Dynamics.Semigroup.restrictSemigroup`), the forward-invariant eventual core reduction (`Dynamics.Semigroup.eventualInvariantCore`) on eventually self-absorbing closed subsets, and compact global attractors relative to a subset (`Dynamics.Semigroup.IsCompactGlobalAttractorOn`):

1. Connectedness of tail orbits (`Dynamics.Semigroup.isConnected_tailOrbit_of_continuousOn`), connectedness of compact sets from connected outer approximations (`Dynamics.Semigroup.isConnected_of_isCompact_of_forall_exists_isConnected`), connectedness of strictly invariant uniformly attracting compact subsets (`Dynamics.Semigroup.isConnected_of_isStrictlyInvariant_of_uniformlyAttracts`), connectedness of $\omega(B)$ under a single continuous forward trajectory (`Dynamics.Semigroup.isConnected_omegaLimit_of_continuousOn_time`), and connectedness of compact global attractors on real seminormed spaces (`Dynamics.Semigroup.IsCompactGlobalAttractor.isConnected`).
2. Restricted subspace semigroups `Dynamics.Semigroup.restrictSemigroup` on forward-invariant subsets, continuous semiflows `Dynamics.Semigroup.IsSemiflowOn` on subsets of topological spaces, and the closed tail-orbit eventual invariant core `Dynamics.Semigroup.eventualInvariantCore` ($C_{t_0}(X) = \overline{\bigcup_{t \ge t_0} S_t(X)}$) together with its forward invariance, subspace semigroup continuity, and $\omega$-limit preservation $\omega(X) = \omega(C_{t_0}(X)) = \iota(\omega_{S_C}(C_{t_0}(X)))$.
3. Compact global attractors relative to a subset (`Dynamics.Semigroup.IsCompactGlobalAttractorOn`), their maximality among strictly invariant subsets, uniqueness, nonemptiness, connectedness, and identification of $\omega(X)$ as the unique relative compact global attractor whenever the restricted semigroup on `Dynamics.Semigroup.eventualInvariantCore` is asymptotically smooth (`Dynamics.Semigroup.isCompactGlobalAttractorOn_omegaLimit_of_eventualInvariantCore`), together with concrete witnesses and `[Nontrivial]` counterexamples for `PaperLib.Dynamics.Semigroup.expContractionFlow`.

**Main declarations**

- `Dynamics.Semigroup.isConnected_of_isCompact_of_forall_exists_isConnected`, `Dynamics.Semigroup.isConnected_of_isStrictlyInvariant_of_uniformlyAttracts`, `Dynamics.Semigroup.isConnected_tailOrbit_of_continuousOn`, `Dynamics.Semigroup.isConnected_omegaLimit_of_continuousOn_time`, `Dynamics.Semigroup.IsCompactGlobalAttractor.isConnected`: connectedness of tail orbits, $\omega$-limit sets, and compact global attractors.
- `Dynamics.Semigroup.restrictSemigroup`, `Dynamics.Semigroup.IsSemiflowOn`, `Dynamics.Semigroup.eventualInvariantCore`, `Dynamics.Semigroup.IsCompactGlobalAttractorOn`: restricted subspace semigroups, subset semiflows, forward-invariant eventual core, and relative compact global attractors.
- `Dynamics.Semigroup.isForwardInvariant_eventualInvariantCore_of_isSemiflowOn`, `Dynamics.Semigroup.isContinuousSemigroup_restrictSemigroup`, `Dynamics.Semigroup.omegaLimit_eventualInvariantCore_of_isSemiflowOn`, `Dynamics.Semigroup.image_val_omegaLimit_restrictSemigroup`: forward invariance, subspace semigroup continuity, and $\omega$-limit preservation on the eventual invariant core.
- `Dynamics.Semigroup.isCompactGlobalAttractorOn_omegaLimit_of_eventualInvariantCore`, `Dynamics.Semigroup.isConnected_omegaLimit_of_eventualInvariantCore`: existence, uniqueness, and connectedness of $\omega(X)$ as the compact global attractor relative to $X$ from asymptotic smoothness on the eventual invariant core.
- `Dynamics.Semigroup.isSemiflowOn_closedBall_expContractionFlow`, `Dynamics.Semigroup.not_isSemiflowOn_const_zero_closedBall`, `Dynamics.Semigroup.isCompactGlobalAttractorOn_singleton_zero_expContractionFlow`, `Dynamics.Semigroup.not_isCompactGlobalAttractorOn_singleton_zero_expContractionFlow_zero`: concrete semiflow and relative global attractor witnesses and counterexamples.

**Sources**: [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Ladyzhenskaya 1991](https://doi.org/10.1017/cbo9780511569418), *Attractors for Semigroups and Evolution Equations*; [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Ball 2004](https://doi.org/10.3934/dcds.2004.10.31), *Global attractors for damped semilinear wave equations*


### Continuous-Time Exponential Attraction, Rate Uniformization, and Transitivity

`PaperLib.Dynamics.Semigroup.ExponentialAttraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/ExponentialAttraction.lean) · 40 public theorems · 2 definitions · 800 lines

This module develops continuous-time exponential attraction at a prescribed rate and exponentially attracting sets for one-parameter dynamical families `S : ℝ → H → H` on pseudometric spaces, seminormed additive commutative groups, and real normed spaces:

1. Forward invariance of direct images under semiconjugacies (`Dynamics.Semigroup.isForwardInvariant_image_of_semiconjugacy`) and two-parameter `t = a + b` exponential decay balancing (`Dynamics.Semigroup.exp_decay_of_add_split_le`, `Dynamics.Semigroup.hausdorffESemidist_le_of_add_split_le`, `Dynamics.Semigroup.exponentiallyAttractsAtRate_of_add_split_le`).
2. Exponential attraction at rate `ω ∈ ℝ` (`Dynamics.Semigroup.ExponentiallyAttractsAtRate`) in the extended asymmetric Hausdorff semidistance `Metric.hausdorffESemidist`, its monotonicity, closure invariance, nonemptiness, uniform attraction bridge, real-valued `Metric.hausdorffSemidist` equivalence on bounded sets, and full forward-orbit boundedness.
3. Exponentially attracting sets (`Dynamics.Semigroup.IsExponentiallyAttractingSet`), closed `infEDist`-neighborhood absorbing sets, ultimate dissipativity, upgrade from set-dependent exponential rates to a single uniform rate (`Dynamics.Semigroup.isExponentiallyAttractingSet_of_forall_isBounded_exists_rate`), absorbing-set extension (`Dynamics.Semigroup.exponentiallyAttractsAtRate_of_isAbsorbingSet`, `Dynamics.Semigroup.isExponentiallyAttractingSet_of_isAbsorbingSet`), pre-entering spatial Hölder bounds, and local-Hölder transitivity of exponential attraction (`Dynamics.Semigroup.isExponentiallyAttractingSet_trans_of_local_holder`).
4. Monotone positive norm-radius and closed-ball characterizations and closed-ball rate uniformization on seminormed additive commutative groups (`Dynamics.Semigroup.isExponentiallyAttractingSet_iff_monotone_radius`, `Dynamics.Semigroup.isExponentiallyAttractingSet_iff_closedBall`, `Dynamics.Semigroup.isExponentiallyAttractingSet_of_forall_closedBall_exists_rate`), together with positive and `[Nontrivial]` negative witnesses via `PaperLib.Dynamics.Semigroup.expContractionFlow`.

**Main declarations**

- `Dynamics.Semigroup.isForwardInvariant_image_of_semiconjugacy`, `Dynamics.Semigroup.exp_decay_of_add_split_le`: semiconjugacy forward invariance and two-parameter `t = a + b` exponential decay balancing.
- `Dynamics.Semigroup.ExponentiallyAttractsAtRate`, `Dynamics.Semigroup.exponentiallyAttractsAtRate_iff_hausdorffSemidist`, `Dynamics.Semigroup.ExponentiallyAttractsAtRate.uniformlyAttracts`, `Dynamics.Semigroup.ExponentiallyAttractsAtRate.isBounded_biUnion_orbit`: exponential attraction at rate `ω`, real Hausdorff semidistance equivalence, uniform attraction, and forward-orbit boundedness.
- `Dynamics.Semigroup.IsExponentiallyAttractingSet`, `Dynamics.Semigroup.IsExponentiallyAttractingSet.isUltimatelyDissipative`, `Dynamics.Semigroup.isExponentiallyAttractingSet_of_forall_isBounded_exists_rate`, `Dynamics.Semigroup.isExponentiallyAttractingSet_of_isAbsorbingSet`, `Dynamics.Semigroup.isExponentiallyAttractingSet_trans_of_local_holder`: exponentially attracting sets, ultimate dissipativity, rate uniformization, absorbing-set extension, and local-Hölder transitivity.
- `Dynamics.Semigroup.isExponentiallyAttractingSet_iff_monotone_radius`, `Dynamics.Semigroup.isExponentiallyAttractingSet_iff_closedBall`, `Dynamics.Semigroup.isExponentiallyAttractingSet_of_forall_closedBall_exists_rate`: monotone norm-radius and closed-ball characterizations and rate upgrade on seminormed groups.
- `Dynamics.Semigroup.exponentiallyAttractsAtRate_singleton_zero_expContractionFlow_closedBall`, `Dynamics.Semigroup.isExponentiallyAttractingSet_singleton_zero_expContractionFlow`, `Dynamics.Semigroup.not_exponentiallyAttractsAtRate_singleton_zero_expContractionFlow_zero`, `Dynamics.Semigroup.not_isExponentiallyAttractingSet_singleton_zero_expContractionFlow_zero`: positive and `[Nontrivial]` negative witnesses on real normed spaces.

**Sources**: [Eden, Foias, Nicolaenko & Temam 1994](https://openalex.org/W1535818806), *Exponential Attractors for Dissipative Evolution Equations*; [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Efendiev, Miranville & Zelik 2000](https://doi.org/10.1016/s0764-4442(00)00259-7), *Exponential attractors for a nonlinear reaction-diffusion system in R3*


### Continuous-Time Exponential Attractors, Hölder Lifting, and Banach Existence

`PaperLib.Dynamics.Semigroup.ExponentialAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/ExponentialAttractor.lean) · 50 public theorems · 3 definitions · 863 lines

This module develops global and relative continuous-time exponential attractors (inertial sets) for one-parameter dynamical families `S : ℝ → H → H` on pseudometric spaces, metric spaces, seminormed additive commutative groups, and real seminormed and normed spaces:

1. Global exponential attractors (`Dynamics.Semigroup.IsExponentialAttractor`) and relative exponential attractors (`Dynamics.Semigroup.IsExponentialAttractorOn`), dissipativity consequences (`Dynamics.Semigroup.IsExponentialAttractor.hasCompactAttractingSet`, `Dynamics.Semigroup.IsExponentialAttractor.isUltimatelyDissipative`), real Hausdorff semidistance equivalences (`Dynamics.Semigroup.isExponentialAttractor_iff_hausdorffSemidist`, `Dynamics.Semigroup.isExponentialAttractorOn_iff_hausdorffSemidist`), and pushforward under Hölder semiconjugacies (`Dynamics.Semigroup.isExponentialAttractor_image_of_holder_semiconjugacy`, `Dynamics.Semigroup.IsExponentialAttractor.upperBoxDim_image_le`).
2. Inclusion $A \subseteq \mathfrak{E}$ and finite upper box-counting dimension inheritance for compact global attractors and relative compact global attractors on metric spaces (`Dynamics.Semigroup.IsCompactGlobalAttractor.subset_of_isExponentialAttractor`, `Dynamics.Semigroup.IsCompactGlobalAttractorOn.subset_of_isExponentialAttractorOn`), plus the monotone norm-radius equivalence (`Dynamics.Semigroup.isExponentialAttractor_iff_monotone_radius`) on seminormed additive commutative groups.
3. Continuous-time lifted exponential attractors `Dynamics.Semigroup.liftedExponentialAttractor` ($\mathfrak{E} = S([a, a + t^*] \times \mathfrak{E}_{\mathrm{d}})$), forward invariance via `Dynamics.Semigroup.semigroup_add_nat_mul_apply`, separate-to-joint $(\alpha, \beta)$-Hölder regularity (`Dynamics.Semigroup.dist_uncurry_le_of_holder_time_space`), compactness, explicit upper box-counting dimension bound (`Dynamics.Semigroup.upperBoxDim_liftedExponentialAttractor_le`), lifting to a relative exponential attractor (`Dynamics.Semigroup.isExponentialAttractorOn_liftedExponentialAttractor`), and global upgrade (`Dynamics.Semigroup.IsExponentialAttractorOn.to_isExponentialAttractor`).
4. The end-to-end Banach continuous-time smoothing-plus-contraction existence theorem on $[t^*, 2t^*]$ (`Dynamics.Semigroup.exists_isExponentialAttractor_of_decomposition`), accompanied by zero-dimensional, positive-dimensional ($[0, 1] \subseteq \mathbb{R}$), and `[Nontrivial]` negative witnesses via `PaperLib.Dynamics.Semigroup.expContractionFlow`.

**Main declarations**

- `Dynamics.Semigroup.IsExponentialAttractor`, `Dynamics.Semigroup.IsExponentialAttractorOn`, `Dynamics.Semigroup.isExponentialAttractor_iff_hausdorffSemidist`, `Dynamics.Semigroup.isExponentialAttractorOn_iff_hausdorffSemidist`, `Dynamics.Semigroup.isExponentialAttractor_image_of_holder_semiconjugacy`, `Dynamics.Semigroup.IsExponentialAttractor.upperBoxDim_image_le`: global and relative exponential attractors, real Hausdorff semidistance characterizations, and Hölder semiconjugacy pushforward.
- `Dynamics.Semigroup.IsCompactGlobalAttractor.subset_of_isExponentialAttractor`, `Dynamics.Semigroup.IsCompactGlobalAttractor.hasFiniteUpperBoxDim_of_isExponentialAttractor`, `Dynamics.Semigroup.IsCompactGlobalAttractor.upperBoxDim_le_of_isExponentialAttractor`, `Dynamics.Semigroup.IsCompactGlobalAttractorOn.subset_of_isExponentialAttractorOn`, `Dynamics.Semigroup.IsCompactGlobalAttractorOn.hasFiniteUpperBoxDim_of_isExponentialAttractorOn`, `Dynamics.Semigroup.IsCompactGlobalAttractorOn.upperBoxDim_le_of_isExponentialAttractorOn`: inclusion and finite upper box-counting dimension inheritance for compact global attractors.
- `Dynamics.Semigroup.isExponentialAttractor_iff_monotone_radius`: monotone norm-radius characterization on seminormed additive commutative groups.
- `Dynamics.Semigroup.liftedExponentialAttractor`, `Dynamics.Semigroup.isForwardInvariant_liftedExponentialAttractor`, `Dynamics.Semigroup.isCompact_liftedExponentialAttractor`, `Dynamics.Semigroup.hasFiniteUpperBoxDim_liftedExponentialAttractor`, `Dynamics.Semigroup.upperBoxDim_liftedExponentialAttractor_le`, `Dynamics.Semigroup.isExponentialAttractorOn_liftedExponentialAttractor`, `Dynamics.Semigroup.IsExponentialAttractorOn.to_isExponentialAttractor`: continuous-time Hölder lifting over $[a, a + t^*]$ and global upgrade.
- `Dynamics.Semigroup.exists_isExponentialAttractor_of_decomposition`: end-to-end Banach continuous-time exponential attractor existence theorem.
- `Dynamics.Semigroup.isExponentialAttractor_singleton_zero_expContractionFlow`, `Dynamics.Semigroup.isExponentialAttractorOn_singleton_zero_expContractionFlow`, `Dynamics.Semigroup.isExponentialAttractor_Icc_expContractionFlow`, `Dynamics.Semigroup.not_isExponentialAttractorOn_singleton_zero_expContractionFlow_zero`, `Dynamics.Semigroup.not_isExponentialAttractor_singleton_zero_expContractionFlow_zero`: positive and `[Nontrivial]` negative witnesses on real normed spaces.

**Sources**: [Eden, Foias, Nicolaenko & Temam 1994](https://openalex.org/W1535818806), *Exponential Attractors for Dissipative Evolution Equations*; [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Efendiev, Miranville & Zelik 2000](https://doi.org/10.1016/s0764-4442(00)00259-7), *Exponential attractors for a nonlinear reaction-diffusion system in R3*


### Exponential Dichotomies and Green Kernels for Strongly Continuous Groups

`PaperLib.Dynamics.Semigroup.ExponentialDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/ExponentialDichotomy.lean) · 42 public theorems · 7 definitions · 968 lines

This module formalizes exponential dichotomies (both subspace-norm and Green-kernel forms) for strongly continuous one-parameter operator groups (`TauCeti.Semigroups.StronglyContinuousGroup`) on real normed and Banach spaces, the associated Green kernel $G_U(t)$, commutation on all of $\mathbb{R}$, triviality of bounded homogeneous orbits (`eq_zero_of_bounded_orbit`), and the improper Bochner Green convolution operator `greenConvolutionBCF` solving $z' = A z + g(t)$ uniquely in $C_b(\mathbb{R}, X)$.

**Main declarations**

- `Dynamics.HasGroupSubspaceDichotomy`: subspace-norm exponential dichotomy $(P, k, \alpha)$ on $P X$ ($t \ge 0$) and $(I_X - P) X$ ($t \le 0$).
- `Dynamics.HasGroupExpDichotomy`: Green-kernel exponential dichotomy $(P, k, \alpha)$ with $\|U(t) P x\| \le k e^{-\alpha t} \|x\|$ ($t \ge 0$) and $\|U(t)(I_X - P) x\| \le k e^{\alpha t} \|x\|$ ($t \le 0$).
- `Dynamics.groupGreenKernel`: Green kernel $G_U(t)$ ($U(t) P$ for $t \ge 0$, $-U(t)(I_X - P)$ for $t < 0$), with `_def`, `_apply_nonneg`, `_apply_neg`, and operator norm bound `norm_groupGreenKernel_le`.
- `Dynamics.HasGroupSubspaceDichotomy.comm_real` / `Dynamics.HasGroupExpDichotomy.comm_real`, `Dynamics.HasGroupExpDichotomy.to_subspaceDichotomy`, `Dynamics.HasGroupSubspaceDichotomy.to_expDichotomy`: commutation on $\mathbb{R}$ and equivalence of the two dichotomy forms.
- `Dynamics.eq_zero_of_bounded_orbit_of_subspaceDichotomy`: any vector with bounded group orbit on $\mathbb{R}$ vanishes under a subspace dichotomy.
- `Dynamics.greenConvolutionFun`, `Dynamics.greenConvolutionBCF`: improper Bochner convolution $(\mathcal{G}_U g)(t) = \int_{-\infty}^\infty G_U(t - s) g(s)\,\mathrm{d}s$ with uniform norm bounds `norm_greenConvolutionBCF_le` ($2 k \alpha^{-1} \|g\|_\infty$, and $k \alpha^{-1} \|g\|_\infty$ when $P = I_X$), mild-solution identity `greenConvolutionBCF_mild`, and uniqueness `eq_greenConvolutionBCF_of_mild`.
- `Dynamics.hasGroupExpDichotomy_expScalarGroup_pos`, `Dynamics.hasGroupExpDichotomy_splitHyperbolicGroup`, `Dynamics.exists_nontrivial_hasGroupExpDichotomy`, `Dynamics.not_hasGroupSubspaceDichotomy_expScalarGroup_zero`: nontrivial positive and negative diagonal/scalar group witnesses.

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Minh, Räbiger & Schnaubelt 1998](https://doi.org/10.1007/bf01203774), *Exponential stability, exponential expansiveness, and exponential dichotomy of evolution equations on the half-line*; [Palmer 1984](https://doi.org/10.1016/0022-0396(84)90082-2), *Exponential dichotomies and transversal homoclinic points*


### Characterization and Uniqueness of Compact Global Attractors

`PaperLib.Dynamics.Semigroup.GlobalAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/GlobalAttractor.lean) · 25 public theorems · 0 definitions · 444 lines

This module establishes the characterization and uniqueness theory for global and compact global attractors of continuous-time dissipative dynamical systems on pseudometric, metric, and real normed spaces:

1. Compactness (`Dynamics.Semigroup.isCompact_omegaLimit_of_uniformlyAttracts`) and uniform attraction (`Dynamics.Semigroup.uniformlyAttracts_omegaLimit_of_uniformlyAttracts`) of $\omega(B)$ on pseudometric spaces when a bounded forward-invariant set $B$ is uniformly attracted by a compact set $K$, showing that every system with a compact attracting set is asymptotically smooth (`Dynamics.Semigroup.isAsymptoticallySmooth_of_hasCompactAttractingSet`).
2. Reduction of global uniform attraction to an absorbing set (`Dynamics.Semigroup.uniformlyAttracts_of_isAbsorbingSet`), inclusion of strictly invariant sets in closed uniformly attracting targets (`Dynamics.Semigroup.subset_of_isStrictlyInvariant_of_uniformlyAttracts`), and uniqueness of global attractors (`Dynamics.Semigroup.IsGlobalAttractor.eq_of_isGlobalAttractor`).
3. Strict invariance $S_t(\omega(B)) = \omega(B)$ on metric spaces (`Dynamics.Semigroup.isStrictlyInvariant_omegaLimit_of_uniformlyAttracts`), identification of the unique compact global attractor as $A = \omega(B_0)$ for any bounded absorbing set $B_0$ (`Dynamics.Semigroup.isCompactGlobalAttractor_omegaLimit_of_isAsymptoticallySmooth`, `Dynamics.Semigroup.IsCompactGlobalAttractor.eq_omegaLimit_of_isBounded_isAbsorbingSet`), and the three-way equivalence between existence of a compact global attractor, having a compact attracting set, and asymptotic smoothness for ultimately dissipative continuous semigroups (`Dynamics.Semigroup.tfae_exists_isCompactGlobalAttractor`).
4. Concrete witnesses and `[Nontrivial]` non-tautology counterexamples for the linear exponential contraction semigroup `PaperLib.Dynamics.Semigroup.expContractionFlow` ($S_\gamma(t)(x) = e^{-\gamma t} x$) on real normed spaces.

**Main declarations**

- `Dynamics.Semigroup.isCompact_omegaLimit_of_uniformlyAttracts`, `Dynamics.Semigroup.isStrictlyInvariant_omegaLimit_of_uniformlyAttracts`, `Dynamics.Semigroup.uniformlyAttracts_omegaLimit_of_uniformlyAttracts`: compactness, strict invariance, and uniform attraction of $\omega(B)$ under uniform attraction by a compact set.
- `Dynamics.Semigroup.isAsymptoticallySmooth_of_hasCompactAttractingSet`, `Dynamics.Semigroup.isCompactGlobalAttractor_omegaLimit_of_isAsymptoticallySmooth`, `Dynamics.Semigroup.isAsymptoticallySmooth_of_isCompactGlobalAttractor`, `Dynamics.Semigroup.exists_isCompactGlobalAttractor_iff_isAsymptoticallySmooth`, `Dynamics.Semigroup.tfae_exists_isCompactGlobalAttractor`: equivalence between compact global attractors, compact attracting sets, and asymptotic smoothness for ultimately dissipative continuous semigroups.
- `Dynamics.Semigroup.IsGlobalAttractor.eq_of_isGlobalAttractor`, `Dynamics.Semigroup.IsCompactGlobalAttractor.eq_of_isCompactGlobalAttractor`, `Dynamics.Semigroup.IsCompactGlobalAttractor.eq_omegaLimit_of_isBounded_isAbsorbingSet`: uniqueness of global attractors and identification $A = \omega(B_0)$.
- `Dynamics.Semigroup.isCompactGlobalAttractor_singleton_zero_expContractionFlow`, `Dynamics.Semigroup.isGlobalAttractor_singleton_zero_expContractionFlow`, `Dynamics.Semigroup.isAbsorbingSet_closedBall_expContractionFlow`, `Dynamics.Semigroup.isUltimatelyDissipative_expContractionFlow`, `Dynamics.Semigroup.not_isUltimatelyDissipative_expContractionFlow_neg`, `Dynamics.Semigroup.not_hasCompactAttractingSet_expContractionFlow_zero`: concrete witnesses and non-tautology counterexamples for `PaperLib.Dynamics.Semigroup.expContractionFlow`.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Ladyzhenskaya 1991](https://doi.org/10.1017/cbo9780511569418), *Attractors for Semigroups and Evolution Equations*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Ball 2004](https://doi.org/10.3934/dcds.2004.10.31), *Global attractors for damped semilinear wave equations*


### Asymmetric Hausdorff Semidistance and Local-Hölder Attraction Transitivity

`PaperLib.Dynamics.Semigroup.HausdorffSemidistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/HausdorffSemidistance.lean) · 72 public theorems · 2 definitions · 759 lines

Flags: 1 formalization caveat

In dissipative dynamical systems and attractor theory, convergence of an evolving set $S_t(D)$ to a target set $K$ is asymmetric: points of $S_t(D)$ approach $K$, whereas $K$ may be strictly larger than any single trajectory image $S_t(D)$. This module develops the asymmetric extended Hausdorff semidistance (directed excess) $d_H^{\mathrm{ext}}(s, t) = \sup_{x \in s} \inf_{y \in t} d^{\mathrm{ext}}(x, y) \in [0, \infty]$ on pseudo-extended-metric spaces (`Metric.hausdorffESemidist`) and its real projection `Metric.hausdorffSemidist` on pseudometric spaces, together with explicit boundedness and nonemptiness guards against the totalized truncation `(⊤ : ℝ≥0∞).toReal = 0`.

**Main declarations**

- `Metric.hausdorffESemidist`: directed extended Hausdorff semidistance `⨆ x ∈ s, Metric.infEDist x t` valued in `ℝ≥0∞`.
- `Metric.hausdorffEDist_eq_max_hausdorffESemidist`, `Metric.hausdorffESemidist_triangle`, `Metric.hausdorffESemidist_eq_zero_iff_subset_closure`, `Metric.hausdorffESemidist_image`: relation to symmetric `Metric.hausdorffEDist`, directed triangle inequality, closure-inclusion zero criterion, and isometry invariance.
- `Metric.hausdorffSemidist`: real-valued Hausdorff semidistance `(hausdorffESemidist s t).toReal`.
- `Metric.hausdorffESemidist_ne_top`, `Metric.ofReal_hausdorffSemidist`, `Metric.infDist_le_hausdorffSemidist`, `Metric.hausdorffSemidist_le_of_forall_le`, `Metric.hausdorffSemidist_eq_zero_iff_subset_closure`: finiteness and real-valued bridges.
- `Metric.semigroup_image_add_eq`, `Metric.semigroup_image_add_subset`, `Metric.holderOnWith_of_dist_le_mul_rpow`, `Metric.continuousOn_of_dist_le_mul_rpow`, `Metric.hausdorffESemidist_image_le_of_dist_le_mul_rpow`, `Metric.holder_transitivity_rate_pos`, `Metric.hausdorffESemidist_exp_attraction_trans_of_holderOn`: semigroup image identities, Hölder distortion, and balanced exponential attraction transitivity.
- `Metric.exists_hausdorffSemidist_ne_comm`, `Metric.hausdorffSemidist_Icc_zero_one_singleton_zero`, `Metric.hausdorffSemidist_singleton_zero_Icc_zero_one`: asymmetry witnesses on nontrivial metric spaces and on `[0, 1] ⊆ ℝ` versus `{0}`.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; Engelking 1989, *General Topology*; [Eden, Foias, Nicolaenko & Temam 1994](https://openalex.org/W1535818806), *Exponential Attractors for Dissipative Evolution Equations*


### Hausdorff Dimension Bounds, Hilbert-Space Orthogonal Squeezing, and Uniform Grönwall

`PaperLib.Dynamics.Semigroup.HilbertSqueezing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/HilbertSqueezing.lean) · 8 public theorems · 0 definitions · 445 lines

This module extends `PaperLib.Dynamics.Semigroup.SqueezingDimension` with three classical ingredients for infinite-dimensional dissipative dynamical systems on Hilbert spaces:

1. Comparison between Hausdorff dimension (`Metric.dimH`) and extended upper box-counting dimension (`Metric.eUpperBoxDim`) on totally bounded subsets of metric spaces (`Metric.dimH_le_eUpperBoxDim_of_totallyBounded`, `Metric.HasFiniteUpperBoxDim.dimH_lt_top`).
2. Ladyzhenskaya's finite-dimensional orthogonal-projection squeezing theorem on real inner product spaces (`Dynamics.Semigroup.hasFiniteUpperBoxDim_of_orthogonalProjection_squeezing`, `Dynamics.Semigroup.dimH_lt_top_of_orthogonalProjection_squeezing`, `Dynamics.Semigroup.upperBoxDim_le_of_orthogonalProjection_squeezing`).
3. The Foias–Prodi–Temam uniform Grönwall inequality for differential inequalities $y'(s) \le g(s) y(s) + h(s)$ on $[t_0, \infty)$ with uniform sliding-window integral bounds (`Dynamics.Semigroup.uniform_gronwall`).

**Main declarations**

- `Metric.dimH_le_eUpperBoxDim_of_totallyBounded`, `Metric.HasFiniteUpperBoxDim.dimH_lt_top`: Hausdorff dimension bounded above by extended upper box-counting dimension on totally bounded sets and finiteness under `Metric.HasFiniteUpperBoxDim`.
- `Dynamics.Semigroup.hasFiniteUpperBoxDim_of_orthogonalProjection_squeezing`, `Dynamics.Semigroup.dimH_lt_top_of_orthogonalProjection_squeezing`, `Dynamics.Semigroup.upperBoxDim_le_of_orthogonalProjection_squeezing`: finite upper box-counting and Hausdorff dimensions under orthogonal complement contraction $\|Q_N(S a_1 - S a_2)\| \le \delta \|a_1 - a_2\|$ on a compact invariant subset.
- `Dynamics.Semigroup.uniform_gronwall`: Foias–Prodi–Temam uniform Grönwall inequality.
- `Dynamics.Semigroup.dimH_Icc_zero_one_lt_top_of_orthogonalProjection`, `Dynamics.Semigroup.uniform_gronwall_const_witness`: concrete positive-dimensional and non-tautology witnesses.

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Eden, Foias, Nicolaenko & Temam 1994](https://openalex.org/W1535818806), *Exponential Attractors for Dissipative Evolution Equations*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Ladyzhenskaya 1991](https://doi.org/10.1017/cbo9780511569418), *Attractors for Semigroups and Evolution Equations*


### Koopman Composition Operators, Infinitesimal Generators, and $L^2$ Pullback Bounds

`PaperLib.Dynamics.Semigroup.Koopman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/Koopman.lean) · 101 public theorems · 12 definitions · 972 lines

Continuous- and discrete-time Koopman composition operators associated with semiflows and measurable maps:

1. **Semiflows and bridges**: `IsSemiflow`, iteration `Φ (n * t) = (Φ t)^[n]`, bridges from `Flow`, `IsContinuousSemigroup`, and `TauCeti.Semigroups.StronglyContinuousSemigroup`, and nontrivial positive/negative witnesses.
2. **Koopman composition operators**: `koopmanOp`, `discreteKoopmanOp`, linear maps `koopmanLinearMap` / `discreteKoopmanLinearMap`, and algebra endomorphisms `koopmanAlgHom` / `discreteKoopmanAlgHom`.
3. **Infinitesimal generators, eigenfunctions, and exponential evolution**: `HasContinuousKoopmanOrbit`, `HasKoopmanGenerator`, `IsKoopmanGenEigenfunction`, Banach-space `iff` exponential characterization `forall_eq_exp_smul_iff`, `[RCLike 𝕜]` modal evolution with finite modal superposition, bridge to `MeasureTheory.IsKoopmanEigenfunction` and `MeasureTheory.koopmanPointSpectrum`, and matrix exponential evolution with discrete iteration.
4. **Bounded $L^2(\mu)$ Koopman pullback**: `HasBoundedKoopmanPullback` (via `eLpNorm`, immune to Bochner integral totalized-zero defaults), exact pushforward-domination equivalence `hasBoundedKoopmanPullback_iff_map_le`, upgrade to arbitrary normed codomains, Bochner integral inequality under `MemLp`, `MeasurePreserving` bridge ($C = 1$), composition/iteration closure, quantitative invariance-residual stability, and concrete `Fin 2` witnesses.

**Main declarations**

- `Dynamics.Semigroup.IsSemiflow`, `Dynamics.Semigroup.IsSemiflow.iterate_eq`, `Flow.isSemiflow`, `Flow.isSemiflow_nnreal`, `Dynamics.Semigroup.IsContinuousSemigroup.isSemiflow`, `TauCeti.Semigroups.StronglyContinuousSemigroup.isSemiflow_realOperator`.
- `Dynamics.Semigroup.koopmanOp`, `Dynamics.Semigroup.discreteKoopmanOp`, `Dynamics.Semigroup.koopmanLinearMap`, `Dynamics.Semigroup.discreteKoopmanLinearMap`, `Dynamics.Semigroup.koopmanAlgHom`, `Dynamics.Semigroup.discreteKoopmanAlgHom`.
- `Dynamics.Semigroup.HasContinuousKoopmanOrbit`, `Dynamics.Semigroup.HasKoopmanGenerator`, `Dynamics.Semigroup.IsKoopmanGenEigenfunction`, `Dynamics.Semigroup.IsSemiflow.forall_eq_exp_smul_iff`, `Dynamics.Semigroup.IsSemiflow.apply_eq_exp_smul_of_isKoopmanGenEigenfunction`, `Dynamics.Semigroup.IsSemiflow.isKoopmanEigenfunction_of_isKoopmanGenEigenfunction`, `Dynamics.Semigroup.IsSemiflow.forall_eq_exp_matrix_mulVec_iff`, `Dynamics.Semigroup.IsSemiflow.eq_exp_matrix_pow_mulVec_of_hasKoopmanGenerator`.
- `Dynamics.Semigroup.HasBoundedKoopmanPullback`, `Dynamics.Semigroup.hasBoundedKoopmanPullback_iff_map_le`, `MeasureTheory.MeasurePreserving.hasBoundedKoopmanPullback`, `Dynamics.Semigroup.HasBoundedKoopmanPullback.eLpNorm_comp_le`, `Dynamics.Semigroup.HasBoundedKoopmanPullback.integral_norm_sq_comp_le`, `Dynamics.Semigroup.HasBoundedKoopmanPullback.eLpNorm_koopman_residual_le`.

**Sources**: [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Koopman 1931](https://doi.org/10.1073/pnas.17.5.315), *Hamiltonian Systems and Transformation in Hilbert Space*; [Mezić 2005](https://doi.org/10.1007/s11071-005-2824-x), *Spectral Properties of Dynamical Systems, Model Reduction and Decompositions*


### Stationary Points, Strict Lyapunov Functions, Gradient Systems, and LaSalle's Invariance Principle

`PaperLib.Dynamics.Semigroup.LyapunovFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/LyapunovFunction.lean) · 40 public theorems · 5 definitions · 544 lines

This module develops stationary points, strict Lyapunov functions, gradient dynamical systems, and LaSalle's invariance principle for continuous-time dynamical semigroups $(S_t, H)$ on sets, topological spaces, pseudometric spaces, metric spaces, and real normed spaces:

1. Stationary points (`Dynamics.Semigroup.IsStationaryPoint`), their characterization via `Function.IsFixedPt`, the stationary set `Dynamics.Semigroup.stationarySet` and its representation $\bigcap_{t \ge 0} \mathrm{Fix}(S_t)$, strict invariance and closedness of the stationary set, and inclusion of all stationary points in any global or compact global attractor.
2. Strict Lyapunov functionals (`Dynamics.Semigroup.IsStrictLyapunovFunction`) on subsets $B \subseteq H$, gradient dynamical systems (`Dynamics.Semigroup.IsGradientSystem`), antitonicity along forward trajectories, and LaSalle's invariance principle identifying $\omega$-limit points of trajectories in closed forward-invariant sets with stationary points.
3. Concrete witnesses and `[Nontrivial]` non-tautology counterexamples: explicit verification of the stationary set, global strict Lyapunov function $\Phi(x) = \|x\|^2$, and gradient-system structure for `PaperLib.Dynamics.Semigroup.expContractionFlow`, together with the planar rotation semigroup `Dynamics.Semigroup.planarRotationFlow` as a continuous dynamical semigroup on $\mathbb{R} \times \mathbb{R}$ that is not a gradient system.

**Main declarations**

- `Dynamics.Semigroup.IsStationaryPoint`, `Dynamics.Semigroup.stationarySet`, `Dynamics.Semigroup.stationarySet_eq_biInter_fixedPoints`, `Dynamics.Semigroup.isStrictlyInvariant_stationarySet`, `Dynamics.Semigroup.isClosed_stationarySet`, `Dynamics.Semigroup.stationarySet_subset_of_isGlobalAttractor`, `Dynamics.Semigroup.stationarySet_subset_of_isCompactGlobalAttractor`: stationary points, strict invariance and closedness of the stationary set, and inclusion in global attractors.
- `Dynamics.Semigroup.IsStrictLyapunovFunction`, `Dynamics.Semigroup.IsGradientSystem`, `Dynamics.Semigroup.IsStrictLyapunovFunction.antitoneOn_orbit`, `Dynamics.Semigroup.lyapunov_eq_of_tendsto_orbit`, `Dynamics.Semigroup.isStationaryPoint_of_tendsto_orbit_of_isStrictLyapunovFunction`, `Dynamics.Semigroup.omegaLimit_singleton_subset_stationarySet_of_isStrictLyapunovFunction`: strict Lyapunov functions, gradient systems, and LaSalle's invariance principle.
- `Dynamics.Semigroup.stationarySet_expContractionFlow`, `Dynamics.Semigroup.isStrictLyapunovFunction_norm_sq_expContractionFlow`, `Dynamics.Semigroup.isGradientSystem_expContractionFlow`, `Dynamics.Semigroup.planarRotationFlow`, `Dynamics.Semigroup.isContinuousSemigroup_planarRotationFlow`, `Dynamics.Semigroup.not_isGradientSystem_planarRotationFlow`: concrete witnesses and non-tautology counterexamples.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [LaSalle 1976](https://doi.org/10.1137/1.9781611970432), *The Stability of Dynamical Systems*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*


### Tail Orbits, Absorbing Tail-Orbit Reduction, and Omega-Limit Sets

`PaperLib.Dynamics.Semigroup.OmegaLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/OmegaLimit.lean) · 39 public theorems · 3 definitions · 646 lines

Flags: 1 formalization caveat

This module develops tail orbits, $\omega$-limit set characterizations, canonical forward-invariant absorbing tail orbits, and sequential cluster-point extraction for continuous-time dynamical semigroups on sets, topological spaces, pseudometric spaces, and real normed spaces:

1. Tail orbits `Dynamics.Semigroup.tailOrbit` ($\gamma_t^+(B) = \bigcup_{\tau \ge t} S_\tau(B)$), monotonicity in $B$, antitonicity in $t$, and equality $\gamma_t^+(B) = S_t(B)$ on forward invariant subsets of continuous semigroups.
2. Topological $\omega$-limit characterizations identifying `omegaLimit` as $t \to +\infty$ in $\mathbb{R}$ with $\bigcap_{t \ge 0} \overline{\gamma_t^+(B)}$, with the $\omega$-limit in $\mathbb{R}_{\ge 0}$, and (on singletons $\{x_0\}$) with `{y | MapClusterPt y atTop (S · x₀)}`, together with forward invariance of tail orbits and sequential cluster-point inclusion in $\omega(B)$.
3. Sequential extraction in $\omega(B)$ on pseudometric spaces, the canonical self-absorption time `Dynamics.Semigroup.selfAbsorptionTime` and forward-invariant bounded absorbing tail orbit `Dynamics.Semigroup.absorbingTailOrbit` ($B_1 = \gamma_{t_0}^+(B_0)$ with $\omega(B_1) = \omega(B_0)$), inclusion $\omega(B) \subseteq K$ in closed uniformly attracting sets, compactness and uniform attraction of $\omega(D)$ from asymptotic sequential compactness, and concrete $\omega$-limit computations and non-vacuity witnesses for `PaperLib.Dynamics.Semigroup.expContractionFlow`.

**Main declarations**

- `Dynamics.Semigroup.tailOrbit`, `Dynamics.Semigroup.omegaLimit_atTop_eq_biInter_tailOrbit`, `Dynamics.Semigroup.omegaLimit_atTop_eq_omegaLimit_nnreal`, `Dynamics.Semigroup.omegaLimit_atTop_singleton_eq_setOf_mapClusterPt`, `Dynamics.Semigroup.isForwardInvariant_tailOrbit`, `Dynamics.Semigroup.mem_omegaLimit_of_tendsto`: tail orbits and topological $\omega$-limit characterizations.
- `Dynamics.Semigroup.exists_seq_tendsto_of_mem_omegaLimit`, `Dynamics.Semigroup.exists_seq_tendsto_of_mem_omegaLimit_singleton`: sequential extraction in $\omega(B)$ and $\omega(\{x_0\})$.
- `Dynamics.Semigroup.selfAbsorptionTime`, `Dynamics.Semigroup.absorbingTailOrbit`, `Dynamics.Semigroup.exists_isForwardInvariant_isAbsorbingSet_of_isAbsorbingSet`: canonical forward-invariant bounded absorbing tail-orbit reduction preserving $\omega(B_0)$.
- `Dynamics.Semigroup.omegaLimit_subset_of_uniformlyAttracts`, `Dynamics.Semigroup.exists_subseq_tendsto_omegaLimit_of_uniformlyAttracts`, `Dynamics.Semigroup.isCompact_omegaLimit_of_seq_compact`, `Dynamics.Semigroup.uniformlyAttracts_omegaLimit_of_seq_compact`: $\omega$-limit inclusion, trajectory subsequence extraction, compactness, and uniform attraction.
- `Dynamics.Semigroup.omegaLimit_closedBall_expContractionFlow`, `Dynamics.Semigroup.omegaLimit_closedBall_one_expContractionFlow`, `Dynamics.Semigroup.exists_mem_not_mem_omegaLimit_closedBall_expContractionFlow`: concrete $\omega$-limit evaluation and `[Nontrivial]` separation witnesses for `PaperLib.Dynamics.Semigroup.expContractionFlow`.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Ladyzhenskaya 1991](https://doi.org/10.1017/cbo9780511569418), *Attractors for Semigroups and Evolution Equations*; [Birkhoff 1927](https://doi.org/10.1090/coll/009), *Dynamical Systems*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Ball 2004](https://doi.org/10.3934/dcds.2004.10.31), *Global attractors for damped semilinear wave equations*


### Orbit Stability Sets and Godelle's Theorem

`PaperLib.Dynamics.Semigroup.OrbitStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/OrbitStability.lean) · 22 public theorems · 4 definitions · 462 lines

This module formalizes the stable and attractive sets of an arbitrary self-map $\phi : A \to A$, their inclusions from `Function.fixedPoints` and `Function.periodicPts`, and Godelle's theorem characterizing when the stable and attractive sets coincide (Eddy Godelle, "The stable set of a self-map", *Adv. in Appl. Math.* 45 (2010), no. 3, 438–448, Sections 2–3):

1. Set-theoretic orbit stability sets `Function.stableSet` and `Function.attractiveSet`, their `@[simp, grind =]` membership characterizations, and the intersection formula $\mathrm{Attr}(\phi) = \bigcap_{i \in \mathbb{N}} \mathrm{im}(\phi^i)$.
2. The inclusion chain $\mathrm{Fix}(\phi) \subseteq \mathrm{Per}(\phi) \subseteq \mathrm{Stab}(\phi) \subseteq \mathrm{Attr}(\phi)$ using Mathlib's `Function.fixedPoints` and `Function.periodicPts`, plus forward invariance of $\mathrm{Stab}(\phi)$ and $\mathrm{Attr}(\phi)$.
3. Godelle's theorem: $\phi(\mathrm{Stab}(\phi)) = \mathrm{Stab}(\phi)$, maximality of $\mathrm{Stab}(\phi)$ among subsets satisfying $\phi(B) = B$, and equality $\mathrm{Stab}(\phi) = \mathrm{Attr}(\phi)$ whenever $\phi$ is surjective, whenever $\phi$ is injective on $\mathrm{im}(\phi^n)$ for some $n \in \mathbb{N}$, or whenever $\phi$ is a linear endomorphism over a field with finite-dimensional kernel.
4. Concrete evaluations on `id` and `Nat.succ` as well as a universe-polymorphic strict separation witness showing $\mathrm{Stab}(\phi) \neq \mathrm{Attr}(\phi)$ in general.

**Main declarations**

- `Function.stableSet`, `Function.attractiveSet`, `Function.attractiveSet_eq_iInter_range`: orbit stability sets and membership API.
- `Function.fixedPoints_subset_periodicPts`, `Function.periodicPts_subset_stableSet`, `Function.stableSet_subset_attractiveSet`: the fundamental inclusion chain.
- `Function.image_stableSet`, `Function.subset_stableSet_of_image_eq`, `Function.stableSet_eq_sUnion_image_eq`: invariance and maximality of the stable set.
- `Function.stableSet_eq_attractiveSet_of_surjective`, `Function.stableSet_eq_attractiveSet_of_injOn_range_iterate`, `LinearMap.stableSet_eq_attractiveSet_of_finiteDimensional_ker`, `LinearMap.stableSet_eq_attractiveSet_of_finiteDimensional`: Godelle's theorem in set-theoretic and linear-algebraic settings.
- `Function.stableSet_id`, `Function.attractiveSet_succ_eq_empty`, `Function.stableSet_succ_eq_empty`, `Function.exists_stableSet_ne_attractiveSet`: concrete computations and strict-inclusion separation witnesses.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Birkhoff 1927](https://doi.org/10.1090/coll/009), *Dynamical Systems*; [Godelle 2010](https://doi.org/10.1016/j.aam.2010.01.007), *The stable set of a self-map*


### Persistence Theory, Weak Repulsion, and Excursion Recovery

`PaperLib.Dynamics.Semigroup.Persistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/Persistence.lean) · 64 public theorems · 8 definitions · 719 lines

Persistence and extinction theory for continuous-time dynamical semigroups and subset semiflows $(S_t, X)$ relative to a persistence functional $\rho : E \to \mathbb{R}$:

1. Persistence/extinction subsets `positivePersistenceSet` ($X_+$) and `extinctionSet` ($X_0$), partitions for $\rho \ge 0$, and `_root_.IsForwardInvariant` / `restrictSemigroup` bridges.
2. Guarded trajectory extrema `trajLimsup` and `trajLiminf` (explicitly guarded against totalized `sInf`/`sSup` defaults in $\mathbb{R}$), persistence and weak repulsion predicates, and `omegaLimit` / implication bridges.
3. Scalar differential comparisons, linear lower/limit bounds, perturbed convergence to $1$, and Smith–Thieme excursion-recovery uniform persistence.
4. Positive, negative, and separation witnesses on `expContractionFlow` ($\gamma \in \{1, 0, -1\}$) and nontrivial real normed spaces.

**Main declarations**

- `Dynamics.Semigroup.positivePersistenceSet`, `Dynamics.Semigroup.extinctionSet`, `IsForwardInvariant.positivePersistenceSet_of_pos`, `IsForwardInvariant.extinctionSet_of_zero`, `Dynamics.Semigroup.isContinuousSemigroup_restrictSemigroup_positivePersistenceSet`
- `Dynamics.Semigroup.trajLimsup`, `Dynamics.Semigroup.trajLiminf`, `Dynamics.Semigroup.IsUniformlyWeaklyPersistentOn`, `Dynamics.Semigroup.IsUniformlyPersistentOn`, `Dynamics.Semigroup.IsWeaklyRhoRepellingPoint`, `Dynamics.Semigroup.IsWeaklyRhoRepellingSet`
- `Dynamics.Semigroup.scalar_linear_lower_bound_of_hasDerivWithinAt`, `Dynamics.Semigroup.one_sub_div_le_trajLiminf_of_eventually_deriv_ge`, `Dynamics.Semigroup.tendsto_one_of_hasDerivWithinAt_linear_perturbed`, `Dynamics.Semigroup.ge_mul_exp_neg_of_excursion_recovery`, `Dynamics.Semigroup.isUniformlyPersistentOn_of_excursion_recovery`

**Sources**: [Smith & Thieme 2010](https://doi.org/10.1090/gsm/118), *Dynamical Systems and Population Persistence*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Thieme 1993](https://doi.org/10.1137/0524026), *Persistence under Relaxed Point-Dissipativity (with Application to an Endemic Model)*; [Magal & Zhao 2005](https://doi.org/10.1137/s0036141003439173), *Global Attractors and Steady States for Uniformly Persistent Dynamical Systems*


### Sequentially Precompact Pseudometrics and Contractive-Plus-Precompact Smoothness

`PaperLib.Dynamics.Semigroup.PrecompactPseudometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/PrecompactPseudometric.lean) · 28 public theorems · 1 definitions · 549 lines

This module develops sequentially precompact pseudometrics on subsets (`Dynamics.Semigroup.IsPrecompactPseudometricOn`), their algebraic closure properties, pullbacks from totally bounded or relatively compact pseudometric images, vanishing iterated sequential lower limits, and the Chueshov–Lasiecka contractive-plus-precompact criteria for asymptotic smoothness and relative compact global attractors on eventual invariant cores:

1. Definition and projection API for sequentially precompact pseudometrics (`Dynamics.Semigroup.IsPrecompactPseudometricOn`), together with stability under subset restriction, map pullbacks, the zero functional, nonnegative scalar multiplication, addition, nonnegative linear combinations, finite sums over arbitrary `Finset`s and `Finset.range`, and Euclidean combinations $\sqrt{d_1^2 + d_2^2}$.
2. Vanishing iterated sequential lower limit (`Dynamics.Semigroup.IsPrecompactPseudometricOn.hasZeroIteratedLiminfOn`) and pullbacks $(z_1, z_2) \mapsto C \cdot d_Y(M z_1, M z_2)$ from totally bounded or relatively compact images in pseudometric spaces (`Dynamics.Semigroup.isPrecompactPseudometricOn_const_mul_dist_of_totallyBounded`, `Dynamics.Semigroup.isPrecompactPseudometricOn_const_mul_dist_of_isCompact_closure`).
3. Two-point iterate bounds (`Dynamics.Semigroup.dist_iterate_le_pow_add_sum_of_isSemiflowOn`), verification of the Khanmamedov–Chueshov–Lasiecka $\Psi$-criterion on the eventual invariant core (`Dynamics.Semigroup.satisfiesPsiCriterion_restrictSemigroup_of_precompactPseudometric`), asymptotic smoothness of the restricted core semigroup under linear or squared contractive-plus-precompact estimates, and existence and connectedness of $\omega(X)$ as the unique compact global attractor relative to $X$.
4. Infinite-dimensional witnesses and counterexamples on the Banach space $\ell^\infty(\mathbb{N}, \mathbb{R})$ (`Dynamics.Semigroup.isPrecompactPseudometricOn_coord_zero_lInfty`, `Dynamics.Semigroup.not_isPrecompactPseudometricOn_dist_lInfty`).

**Main declarations**

- `Dynamics.Semigroup.IsPrecompactPseudometricOn`, `Dynamics.Semigroup.isPrecompactPseudometricOn_sum`, `Dynamics.Semigroup.IsPrecompactPseudometricOn.sqrt_add_sq`, `Dynamics.Semigroup.IsPrecompactPseudometricOn.hasZeroIteratedLiminfOn`: sequentially precompact pseudometrics on subsets, finite-sum and Euclidean closure, and vanishing iterated lower limit.
- `Dynamics.Semigroup.isPrecompactPseudometricOn_const_mul_dist_of_totallyBounded`, `Dynamics.Semigroup.isPrecompactPseudometricOn_const_mul_dist_of_isCompact_closure`: pullbacks of pseudometric distances from totally bounded or relatively compact images.
- `Dynamics.Semigroup.dist_iterate_le_pow_add_sum_of_isSemiflowOn`, `Dynamics.Semigroup.satisfiesPsiCriterion_restrictSemigroup_of_precompactPseudometric`, `Dynamics.Semigroup.isAsymptoticallySmooth_restrictSemigroup_of_precompactPseudometric`, `Dynamics.Semigroup.isAsymptoticallySmooth_restrictSemigroup_of_sq_precompactPseudometric`, `Dynamics.Semigroup.isCompactGlobalAttractorOn_omegaLimit_of_precompactPseudometric`, `Dynamics.Semigroup.isCompactGlobalAttractorOn_omegaLimit_of_sq_precompactPseudometric`, `Dynamics.Semigroup.isConnected_omegaLimit_of_precompactPseudometric`: iterate bounds, $\Psi$-criterion, asymptotic smoothness on the eventual core, and relative compact global attractor existence and connectedness under contractive-plus-precompact estimates.
- `Dynamics.Semigroup.isPrecompactPseudometricOn_coord_zero_lInfty`, `Dynamics.Semigroup.not_isPrecompactPseudometricOn_dist_lInfty`: infinite-dimensional $\ell^\infty(\mathbb{N}, \mathbb{R})$ witnesses and counterexamples.

**Sources**: [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Chueshov & Lasiecka 2010](https://doi.org/10.1007/978-0-387-87712-9), *Von Karman Evolution Equations*; [Chueshov & Lasiecka 2008](https://doi.org/10.1090/memo/0912), *Long-time behavior of second order evolution equations with nonlinear damping*; [Khanmamedov 2006](https://doi.org/10.1016/j.jmaa.2005.05.031), *Global attractors for von Karman equations with nonlinear interior dissipation*


### The Contractive $\Psi$-Criterion for Asymptotic Smoothness

`PaperLib.Dynamics.Semigroup.PsiCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/PsiCriterion.lean) · 30 public theorems · 3 definitions · 555 lines

This module develops the Khanmamedov–Chueshov–Lasiecka contractive $\Psi$-criterion for asymptotic smoothness of continuous-time dynamical semigroups on pseudometric, metric, and complete pseudometric spaces:

1. Two-point functionals `Dynamics.Semigroup.HasZeroIteratedLiminfOn` with vanishing iterated sequential lower limit on a subset $D \subseteq H$ (encoded via nonnegative truncation in the complete lattice $[0, \infty]$), global $\Psi$-contractive functionals `Dynamics.Semigroup.IsPsiContractiveFunctional` on bounded sequences, and the contractive $\Psi$-criterion `Dynamics.Semigroup.SatisfiesPsiCriterion`.
2. Index-pair extraction (`Dynamics.Semigroup.exists_lt_of_hasZeroIteratedLiminfOn`), finite $3\varepsilon$-ball coverings of time-$T$ images $S_T(D)$ (`Dynamics.Semigroup.exists_finite_cover_of_hasZeroIteratedLiminfOn`), total boundedness of asymptotic trajectories (`Dynamics.Semigroup.totallyBounded_range_orbit_of_hasZeroIteratedLiminfOn`), and the theorem that any continuous semigroup on a complete pseudometric space satisfying the $\Psi$-criterion (or the global $\Psi$-contractive functional criterion) is asymptotically smooth (`Dynamics.Semigroup.isAsymptoticallySmooth_of_satisfiesPsiCriterion`, `Dynamics.Semigroup.isAsymptoticallySmooth_of_isPsiContractiveFunctional`).
3. Sharpness on non-totally-bounded sets under the identity semigroup, vanishing iterated lower limit of the distance on compact sets (`IsCompact.hasZeroIteratedLiminfOn_dist`), $\Psi$-contractivity of the metric on proper pseudometric spaces (`Dynamics.Semigroup.isPsiContractiveFunctional_dist`), verification of the $\Psi$-criterion for `PaperLib.Dynamics.Semigroup.expContractionFlow` when $\gamma > 0$, and an unconditional infinite-dimensional counterexample on $\ell^\infty(\mathbb{N}, \mathbb{R})$.

**Main declarations**

- `Dynamics.Semigroup.HasZeroIteratedLiminfOn`, `Dynamics.Semigroup.IsPsiContractiveFunctional`, `Dynamics.Semigroup.SatisfiesPsiCriterion`: vanishing iterated sequential lower limits, $\Psi$-contractive functionals, and the contractive $\Psi$-criterion.
- `Dynamics.Semigroup.exists_lt_of_hasZeroIteratedLiminfOn`, `Dynamics.Semigroup.exists_finite_cover_of_hasZeroIteratedLiminfOn`, `Dynamics.Semigroup.totallyBounded_range_orbit_of_hasZeroIteratedLiminfOn`: pair extraction, finite $3\varepsilon$-ball coverings, and total boundedness of asymptotic trajectories.
- `Dynamics.Semigroup.isAsymptoticallySmooth_of_satisfiesPsiCriterion`, `Dynamics.Semigroup.isAsymptoticallySmooth_of_isPsiContractiveFunctional`: the Khanmamedov–Chueshov–Lasiecka asymptotic smoothness theorem and its global $\Psi$-contractive functional specialization.
- `IsCompact.hasZeroIteratedLiminfOn_dist`, `Dynamics.Semigroup.isPsiContractiveFunctional_dist`, `Dynamics.Semigroup.exists_pos_isPsiContractiveFunctional`, `Dynamics.Semigroup.not_satisfiesPsiCriterion_id_of_not_totallyBounded`, `Dynamics.Semigroup.not_isAsymptoticallySmooth_id_of_not_totallyBounded`, `Dynamics.Semigroup.satisfiesPsiCriterion_expContractionFlow`, `Dynamics.Semigroup.not_satisfiesPsiCriterion_expContractionFlow_zero_lp`: positive proper-metric and contraction-flow witnesses and infinite-dimensional counterexamples.

**Sources**: [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Chueshov & Lasiecka 2010](https://doi.org/10.1007/978-0-387-87712-9), *Von Karman Evolution Equations*; [Khanmamedov 2006](https://doi.org/10.1016/j.jmaa.2005.05.031), *Global attractors for von Karman equations with nonlinear interior dissipation*; [Chueshov & Lasiecka 2008](https://doi.org/10.1090/memo/0912), *Long-time behavior of second order evolution equations with nonlinear damping*


### Compact Seminorms, Quasi-Stability Squeezing, and Second-Order Fractal Dimension

`PaperLib.Dynamics.Semigroup.QuasiStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/QuasiStability.lean) · 64 public theorems · 7 definitions · 1,469 lines

Chueshov (2015) compact-seminorm quasi-stability theory on real normed and Banach spaces: compact seminorms and Ehrling compactness inequalities, packing numbers and one- and two-sided squeezing, the second-order lifted path subspace and stabilizability dimension theorem, time-Lipschitz regularity of complete trajectories, and sharpness counterexamples.

**Main declarations**

- `Dynamics.Semigroup.IsCompactSeminorm`, `Dynamics.Semigroup.IsCompactSeminorm.ehrling`, `Dynamics.Semigroup.isCompactSeminorm_comp_isCompactOperator`, `Dynamics.Semigroup.seminormPackingNumber`.
- `Dynamics.Semigroup.hasFiniteUpperBoxDim_of_compactSeminorm_squeezing`, `Dynamics.Semigroup.hasFiniteUpperBoxDim_of_twoSided_compactSeminorm_squeezing`, `Dynamics.Semigroup.hasFiniteUpperBoxDim_of_sq_twoSided_compactSeminorm_squeezing`.
- `Dynamics.Semigroup.SecondOrderPathSpace`, `Dynamics.Semigroup.pathSupSeminorm`, `Dynamics.Semigroup.hasFiniteUpperBoxDim_of_secondOrder_stabilizability`, `Dynamics.Semigroup.lipschitz_completeTrajectory_of_stabilizability`.

**Sources**: [Chueshov & Lasiecka 2010](https://doi.org/10.1007/978-0-387-87712-9), *Von Karman Evolution Equations*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Chueshov & Lasiecka 2008](https://doi.org/10.1090/memo/0912), *Long-time behavior of second order evolution equations with nonlinear damping*


### Quasi-Stable Semigroups, Young-Scaled Reductions, and Compact Global Attractors

`PaperLib.Dynamics.Semigroup.QuasiStableAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/QuasiStableAttractor.lean) · 24 public theorems · 1 definitions · 623 lines

This module develops the Chueshov–Lasiecka quasi-stability property on subsets of pseudometric spaces (`Dynamics.Semigroup.IsQuasiStableOn`), Young-scaled linear and squared reductions on real seminormed spaces, the Chueshov–Lasiecka asymptotic smoothness theorem for continuous semigroups possessing a (not necessarily closed) bounded quasi-stable absorbing set, the induced compact global attractor $\omega(B)$, and concrete positive and negative witnesses on real normed spaces:

1. Definition and basic API for quasi-stability on a subset (`Dynamics.Semigroup.IsQuasiStableOn`, `Dynamics.Semigroup.isQuasiStableOn_def`, `Dynamics.Semigroup.isQuasiStableOn_iff`, `Dynamics.Semigroup.IsQuasiStableOn.mono`, `Dynamics.Semigroup.isQuasiStableOn_empty`, `Dynamics.Semigroup.isQuasiStableOn_id_of_isCompact_closure`).
2. Young-scaled linear and squared quasi-stability criteria (`Dynamics.Semigroup.isQuasiStableOn_of_sq_dist_le`, `Dynamics.Semigroup.isQuasiStableOn_of_dist_le`) on real seminormed spaces via rescaling the compact-range map, together with direct pseudometric versions for asymptotic smoothness.
3. The Chueshov–Lasiecka asymptotic smoothness and compact global attractor theorems without a closedness assumption on the absorbing set (`Dynamics.Semigroup.satisfiesPsiCriterion_of_isAbsorbingSet_of_precompactPseudometric`, `Dynamics.Semigroup.satisfiesPsiCriterion_of_isAbsorbingSet_of_isQuasiStableOn`, `Dynamics.Semigroup.isAsymptoticallySmooth_of_isAbsorbingSet_of_isQuasiStableOn`, `Dynamics.Semigroup.isCompactGlobalAttractor_omegaLimit_of_isQuasiStableOn`, `Dynamics.Semigroup.isConnected_omegaLimit_of_isQuasiStableOn`).
4. Concrete witnesses and counterexamples: quasi-stability and compact global attractor inhabitation for `PaperLib.Dynamics.Semigroup.expContractionFlow` with $\gamma > 0$, proper-space stationary quasi-stability on closed balls, and failure of quasi-stability for the stationary flow on the closed unit ball of $\ell^\infty(\mathbb{N}, \mathbb{R})$ (`Dynamics.Semigroup.isQuasiStableOn_closedBall_expContractionFlow`, `Dynamics.Semigroup.not_isQuasiStableOn_id_of_not_totallyBounded`, `Dynamics.Semigroup.not_isQuasiStableOn_closedBall_id_lInfty`).

**Main declarations**

- `Dynamics.Semigroup.IsQuasiStableOn`, `Dynamics.Semigroup.isQuasiStableOn_def`, `Dynamics.Semigroup.isQuasiStableOn_iff`, `Dynamics.Semigroup.IsQuasiStableOn.mono`, `Dynamics.Semigroup.isQuasiStableOn_empty`: Chueshov–Lasiecka quasi-stability on a subset and its basic order/empty-set API.
- `Dynamics.Semigroup.isQuasiStableOn_of_sq_dist_le`, `Dynamics.Semigroup.isQuasiStableOn_of_dist_le`: squared and Young-scaled linear quasi-stability criteria on real seminormed spaces.
- `Dynamics.Semigroup.isAsymptoticallySmooth_of_isAbsorbingSet_of_precompactPseudometric`, `Dynamics.Semigroup.isAsymptoticallySmooth_of_isAbsorbingSet_of_dist_le`, `Dynamics.Semigroup.isAsymptoticallySmooth_of_isAbsorbingSet_of_sq_dist_le`, `Dynamics.Semigroup.isAsymptoticallySmooth_of_isAbsorbingSet_of_isQuasiStableOn`: asymptotic smoothness of continuous semigroups from a bounded (not necessarily closed) absorbing set satisfying a contractive-plus-precompact, Young-scaled, or quasi-stable estimate.
- `Dynamics.Semigroup.isCompactGlobalAttractor_omegaLimit_of_isQuasiStableOn`, `Dynamics.Semigroup.isConnected_omegaLimit_of_isQuasiStableOn`: existence and connectedness of the compact global attractor $\omega(B)$ from a bounded quasi-stable absorbing set $B$.
- `Dynamics.Semigroup.isQuasiStableOn_closedBall_expContractionFlow`, `Dynamics.Semigroup.not_isQuasiStableOn_id_of_not_totallyBounded`, `Dynamics.Semigroup.not_isQuasiStableOn_closedBall_id_lInfty`: concrete positive and negative quasi-stability witnesses on real normed spaces and $\ell^\infty(\mathbb{N}, \mathbb{R})$.

**Sources**: [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Chueshov & Lasiecka 2010](https://doi.org/10.1007/978-0-387-87712-9), *Von Karman Evolution Equations*; [Chueshov & Lasiecka 2008](https://doi.org/10.1090/memo/0912), *Long-time behavior of second order evolution equations with nonlinear damping*


### Reversible Continuous Dynamical Semigroups and Concentration on Stationary Points

`PaperLib.Dynamics.Semigroup.Reversible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/Reversible.lean) · 19 public theorems · 5 definitions · 492 lines

This module introduces measure-theoretic reversibility for continuous-time dynamical semigroups $(S_t, E)$ with respect to a Borel measure $\mu$ on $E$, establishes concentration of reversible probability measures on the stationary set $\mathcal{N}(S)$, and records positive, negative, and invariance-versus-reversibility sharpness witnesses.

**Main declarations**

- `Dynamics.Semigroup.IsReversibleSemigroup`, `Dynamics.Semigroup.isReversibleSemigroup_def`, `Dynamics.Semigroup.isReversibleSemigroup_iff`, `Dynamics.Semigroup.IsReversibleSemigroup.integral_eq`, `Dynamics.Semigroup.IsReversibleSemigroup.integral_comp_eq`: reversibility of a dynamical semigroup with respect to a measure $\mu$ and preservation of bounded continuous observables.
- `Dynamics.Semigroup.measure_compl_stationarySet_eq_zero_of_isReversibleSemigroup`, `Dynamics.Semigroup.measure_stationarySet_eq_one_of_isReversibleSemigroup`, `Dynamics.Semigroup.measure_compl_stationarySet_eq_zero_of_isReversibleSemigroup_polish`, `Dynamics.Semigroup.measure_stationarySet_eq_one_of_isReversibleSemigroup_polish`, `Dynamics.Semigroup.not_isReversibleSemigroup_of_stationarySet_empty`, `Dynamics.Semigroup.not_isReversibleSemigroup_of_stationarySet_empty_polish`: concentration of every reversible probability measure for a continuous dynamical semigroup on the stationary set $\mathcal{N}(S)$ on second-countable Borel metric spaces and Polish Borel spaces, and the empty-stationary-set obstruction.
- `Dynamics.Semigroup.isReversibleSemigroup_dirac_of_isStationaryPoint`, `Dynamics.Semigroup.isReversibleSemigroup_expContractionFlow_dirac_zero`, `Dynamics.Semigroup.stationarySet_add_right`, `Dynamics.Semigroup.not_isReversibleSemigroup_add_right`, `Dynamics.Semigroup.circleUniformMeasure`, `Dynamics.Semigroup.integral_planarRotationFlow_circleUniformMeasure`, `Dynamics.Semigroup.stationarySet_planarRotationFlow`, `Dynamics.Semigroup.circleUniformMeasure_stationarySet_planarRotationFlow`, `Dynamics.Semigroup.not_isReversibleSemigroup_planarRotationFlow_circleUniformMeasure`: positive, negative, and invariant-nonreversible sharpness witnesses.

**Sources**: [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; Bogachev 2007, *Measure theory. Vol. I, II*


### Smooth Unit Bump and Radial Cutoff Maps on Normed Spaces

`PaperLib.Dynamics.Semigroup.SmoothCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/SmoothCutoff.lean) · 21 public theorems · 2 definitions · 515 lines

This module defines the canonical $C^\infty$ transition bump function $\psi : \mathbb{R} \to [0, 1]$ satisfying $\psi(t) = 1$ for $t \le 1$, $0 < \psi(t) < 1$ for $t \in (1, 2)$, $\psi(t) = 0$ for $t \ge 2$, and $|\psi'(t)| \le 2$ everywhere, together with the radial cutoff map $\chi_\delta(u) = \psi(\|u\|^2 / \delta^2) u$ on any real normed space $E$ ($\delta > 0$) and its sharp global Lipschitz estimate $\|\chi_\delta(u) - \chi_\delta(\bar{u})\| \le 9 \|u - \bar{u}\|$.

**Main declarations**

- `Dynamics.smoothUnitBump`: $t \mapsto \mathrm{Real.smoothTransition}(2 - t)$, with `_def`, `_apply`, smoothness (`contDiff_smoothUnitBump`), support/range lemmas, and global derivative bound `abs_deriv_smoothUnitBump_le` / `lipschitzWith_smoothUnitBump`.
- `Dynamics.radialCutoff`: $u \mapsto \psi(\|u\|^2 / \delta^2) u$ on any real normed space $E$, with `_def`, `_apply`, identity inside $\|u\| \le \delta$ (`radialCutoff_eq_self`), vanishing outside $\|u\| \ge \sqrt{2}\delta$ (`radialCutoff_eq_zero`), uniform bound `norm_radialCutoff_le`, and global Lipschitz bound `norm_radialCutoff_sub_le` (Lipschitz constant $9$).

**Sources**: [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I. Basic Theory*; Rudin 1991, *Functional Analysis*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*


### Finite-Dimensional Squeezing and Explicit Upper Box-Counting Dimension Bounds

`PaperLib.Dynamics.Semigroup.SqueezingDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Semigroup/SqueezingDimension.lean) · 28 public theorems · 1 definitions · 600 lines

This module develops the finite-dimensional squeezing (quasi-stability) theorem for explicit upper bounds on the upper box-counting dimension (`Metric.realUpperBoxDim`, `Metric.eUpperBoxDim`, and `Metric.HasFiniteUpperBoxDim`) of compact subsets $K \subseteq S_*(K)$ and $\omega$-limit relative global attractors $\omega(X)$ of continuous semiflows on complete metric spaces.

**Main declarations**

- `Dynamics.Semigroup.squeezingDimBound`, `Dynamics.Semigroup.squeezingDimBound_nonneg`, `Dynamics.Semigroup.squeezingDimBound_pos`: explicit squeezing box-dimension bound $D_{\mathrm{sqz}}(d, \theta, L) = d \cdot \frac{\log(1 + 8L / (1 - \theta))}{-\log((1 + \theta)/2)}$.
- `Dynamics.Semigroup.packingNumber_closedBall_le_pow_finrank`, `Dynamics.Semigroup.hasDiamCover_mul_of_squeezing`, `Dynamics.Semigroup.hasDiamCover_pow_of_squeezing`, `Dynamics.Semigroup.exists_hasDiamCover_rpow_of_squeezing`: Haar volume-packing bound on closed balls in finite-dimensional real normed spaces and iterative diameter-cover refinement.
- `Dynamics.Semigroup.hasFiniteUpperBoxDim_of_squeezing`, `Dynamics.Semigroup.eUpperBoxDim_le_squeezingDimBound`, `Dynamics.Semigroup.upperBoxDim_le_squeezingDimBound`, `Dynamics.Semigroup.hasFiniteUpperBoxDim_omegaLimit_of_squeezing`, `Dynamics.Semigroup.upperBoxDim_omegaLimit_le_of_squeezing`: finite upper box-counting dimension and explicit dimension bounds on compact squeezed sets and relative global attractors $\omega(X)$.
- `Dynamics.Semigroup.hasFiniteUpperBoxDim_Icc_zero_one_squeezing`, `Dynamics.Semigroup.one_le_squeezingDimBound_one_zero_one`: concrete positive-dimensional witnesses on $[0, 1] \subseteq \mathbb{R}$.

**Sources**: [Eden, Foias, Nicolaenko & Temam 1994](https://openalex.org/W1535818806), *Exponential Attractors for Dissipative Evolution Equations*; [Ladyzhenskaya 1991](https://doi.org/10.1017/cbo9780511569418), *Attractors for Semigroups and Evolution Equations*; [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*


