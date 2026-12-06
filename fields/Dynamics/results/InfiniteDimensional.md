# Infinite Dimensional

Area `PaperLib.Dynamics.InfiniteDimensional` of DeepMind's PaperLib: 10 modules, 642 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompleteTrajectory` | 80 | Complete Bounded Trajectories, Backward Limit Sets, and Gradient Attractor Structure |
| `CompletenessDefect` | 37 | Completeness Defect of Linear Functionals and Chebotarev's Projection Inequality |
| `DeterminingFunctionals` | 23 | Asymptotically Determining Functionals and Chueshov's Completeness-Defect Criterion |
| `DeterminingModes` | 85 | Determining Observers, Foias–Prodi Estimates, and Continuous Data Assimilation |
| `InertialManifold` | 76 | Inertial Manifolds, Spectral Gap, and the Hadamard Graph Transform |
| `KuratowskiMeasure` | 57 | Kuratowski Measure of Noncompactness and α-Contractive Semigroups |
| `ProcessRestriction` | 17 | Restriction of Evolution Processes and Pullback Attractors to Closed Invariant Subsets |
| `PullbackAttractor` | 77 | Non-Autonomous Evolution Processes and Pullback Attractors |
| `RandomAttractor` | 63 | Pullback Absorption, Global Random Attractors, and Asymptotic Nullity |
| `RandomDynamicalSystem` | 127 | Random Dynamical Systems, Measurable Flows, and Tempered Random Sets |

### Complete Bounded Trajectories, Backward Limit Sets, and Gradient Attractor Structure

`PaperLib.Dynamics.InfiniteDimensional.CompleteTrajectory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/CompleteTrajectory.lean) · 80 public theorems · 7 definitions · 960 lines

Dissipative partial differential equations generate semiflows $S_t : H \to H$ defined only for nonnegative times $t \ge 0$. On any strictly invariant set $A \subseteq H$ ($S_t(A) = A$ for all $t \ge 0$), surjectivity of $S_1$ lifts every state $x \in A$ to a complete trajectory $\gamma : \mathbb{R} \to A$, identifying every global attractor with the bounded kernel section $\mathcal{K}_b(S)$. When $S$ is a gradient system admitting a global strict Lyapunov functional, backward and forward limit sets along complete trajectories in a compact global attractor consist entirely of stationary points, decomposing the attractor into the unstable set of the equilibrium locus.

**Main declarations**

- `Dynamics.Semigroup.IsCompleteTrajectory`, `Dynamics.Semigroup.boundedKernelSection`, `Dynamics.Semigroup.alphaLimitSet`, `Dynamics.Semigroup.semiflowUnstableSet`, `Dynamics.Semigroup.semiflowPointUnstableSet`.
- `Dynamics.Semigroup.isStrictlyInvariant_iff_forall_exists_isCompleteTrajectory`, `Dynamics.Semigroup.IsGlobalAttractor.eq_boundedKernelSection`, `Dynamics.Semigroup.IsCompactGlobalAttractor.eq_boundedKernelSection`.
- `Dynamics.Semigroup.mem_alphaLimitSet_iff_exists_seq_tendsto_atBot`, `Dynamics.Semigroup.isStrictlyInvariant_alphaLimitSet`, `Dynamics.Semigroup.tendsto_infEDist_alphaLimitSet_atBot`, `Dynamics.Semigroup.continuous_of_isCompleteTrajectory`, `Dynamics.Semigroup.isConnected_alphaLimitSet`.
- `Dynamics.Semigroup.IsGradientSystem.eq_semiflowUnstableSet_stationarySet`, `Dynamics.Semigroup.IsGradientSystem.exists_heteroclinic_isCompleteTrajectory`, `Dynamics.Semigroup.IsGradientSystem.eq_biUnion_semiflowPointUnstableSet`, `Dynamics.Semigroup.semiflowUnstableSet_stationarySet_expContractionFlow`, `Dynamics.Semigroup.planarUnitCircle`, `Dynamics.Semigroup.circleRotationSemiflow`.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*


### Completeness Defect of Linear Functionals and Chebotarev's Projection Inequality

`PaperLib.Dynamics.InfiniteDimensional.CompletenessDefect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/CompletenessDefect.lean) · 37 public theorems · 2 definitions · 879 lines

In the approximation and data assimilation theory of infinite-dimensional dynamical systems (Chebotarev, *Differ. Uravn.* 46 (2010), no. 10, 1495–1503), a finite family of observation functionals $(\ell_i)_{i \in \iota}$ on a normed space $V$ need not be complete in $V$ in order to control trajectories in a target space $H$ embedded via $\iota_{VH} : V \to_L H$. The *completeness defect* $$ \delta_L = \sup \bigl\{ \|\iota_{VH} w\|_H \;\big|\; w \in V,\; (\forall i \in \iota,\; \ell_i(w) = 0),\; \|w\|_V \le 1 \bigr\} $$ quantifies the worst-case $H$-norm lost on the common kernel of $(\ell_i)_{i \in \iota}$. When $\iota$ is finite, Chebotarev's projection inequality yields a constant $C \ge 0$ such that $$ \|\iota_{VH} w\|_H \le C \max_{i \in \iota} |\ell_i(w)| + \delta_L\,\|w\|_V \qquad \text{for all } w \in V, $$ interpolating continuously between total functional recovery ($\delta_L = 0$) and the unmeasured operator bound ($\delta_L = \|\iota_{VH}\|$).

**Main declarations**

- `PaperLib.Dynamics.Semigroup.completenessDefect`, `PaperLib.Dynamics.Semigroup.completenessDefect_def`, `PaperLib.Dynamics.Semigroup.completenessDefect_nonneg`, `PaperLib.Dynamics.Semigroup.completenessDefect_le_opNorm`, `PaperLib.Dynamics.Semigroup.completenessDefect_apply_le`, `PaperLib.Dynamics.Semigroup.completenessDefect_mono`, `PaperLib.Dynamics.Semigroup.completenessDefect_comp_equiv`, `PaperLib.Dynamics.Semigroup.completenessDefect_isEmpty`, `PaperLib.Dynamics.Semigroup.completenessDefect_zero_map`, `PaperLib.Dynamics.Semigroup.completenessDefect_zero_functionals`.
- `PaperLib.Dynamics.Semigroup.functionalMaxSeminorm`, `PaperLib.Dynamics.Semigroup.functionalMaxSeminorm_def`, `PaperLib.Dynamics.Semigroup.functionalMaxSeminorm_nonneg`, `PaperLib.Dynamics.Semigroup.functionalMaxSeminorm_smul`, `PaperLib.Dynamics.Semigroup.functionalMaxSeminorm_add_le`, `PaperLib.Dynamics.Semigroup.abs_apply_le_functionalMaxSeminorm`, `PaperLib.Dynamics.Semigroup.functionalMaxSeminorm_eq_norm_functionalFamilyEval`.
- `PaperLib.Dynamics.Semigroup.exists_le_mul_add_completenessDefect`, `PaperLib.Dynamics.Semigroup.le_mul_add_functionalMaxSeminorm_of_completenessDefect`, `PaperLib.Dynamics.Semigroup.isDeterminingFunctionalFamily_of_completenessDefect_eq_zero`, `PaperLib.Dynamics.Semigroup.isDeterminingFunctionalFamily_of_completenessDefect_lt`.
- `PaperLib.Dynamics.Semigroup.completenessDefect_eq_zero_of_ker_le_ker`, `PaperLib.Dynamics.Semigroup.completenessDefect_eq_zero_iff`, `PaperLib.Dynamics.Semigroup.completenessDefect_eq_zero_iff_of_injective`, `PaperLib.Dynamics.Semigroup.eq_zero_of_completenessDefect_eq_zero_of_injective`, `PaperLib.Dynamics.Semigroup.completenessDefect_id_eq_zero_or_one`, `PaperLib.Dynamics.Semigroup.exists_norm_eq_completenessDefect`.
- `PaperLib.Dynamics.Semigroup.completenessDefect_planarCoordFunctional_zero`, `PaperLib.Dynamics.Semigroup.completenessDefect_planarCoordFunctional_pair`, `PaperLib.Dynamics.Semigroup.exists_not_norm_le_completenessDefect_mul`, `PaperLib.Dynamics.Semigroup.exists_not_le_mul_add_of_lt_completenessDefect`, `PaperLib.Dynamics.Semigroup.exists_infDim_isDeterminingFunctionalFamily`.

**Sources**: [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Chueshov 1998](https://doi.org/10.1070/rm1998v053n04abeh000057), *Theory of functionals that uniquely determine the asymptotic dynamics of infinite-dimensional dissipative systems*; [Chebotarev 2010](https://doi.org/10.1134/s0012266110100149), *Finite-dimensional controllability for systems of Navier-Stokes type*


### Asymptotically Determining Functionals and Chueshov's Completeness-Defect Criterion

`PaperLib.Dynamics.InfiniteDimensional.DeterminingFunctionals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/DeterminingFunctionals.lean) · 23 public theorems · 6 definitions · 1,208 lines

In the asymptotic theory of dissipative infinite-dimensional dynamical systems (I. D. Chueshov, *Uspekhi Mat. Nauk* 53 (1998), no. 4(322), 77–124), a finite family of continuous linear functionals $(\ell_i)_{i \in \iota}$ on a stronger space $V \hookrightarrow H$ is called *asymptotically $(V, H, \mathcal{W})$-determining* if vanishing of the sliding unit-interval mean-square discrepancies $$ \lim_{t \to +\infty} \int_t^{t + 1} |\ell_i(u(\tau)) - \ell_i(v(\tau))|^2 \, \mathrm{d}\tau = 0 \qquad (\forall i \in \iota) $$ for two trajectories $u, v \in \mathcal{W}$ forces $\lim_{t \to +\infty} \|\iota_{VH}(u(t)) - \iota_{VH}(v(t))\|_H = 0$.

**Main declarations**

- `Dynamics.Semigroup.IsAsymptoticallyDeterminingFunctionals`, `Dynamics.Semigroup.isAsymptoticallyDeterminingFunctionals_def`, `Dynamics.Semigroup.isAsymptoticallyDeterminingFunctionals_iff`, `Dynamics.Semigroup.IsAsymptoticallyDeterminingFunctionals.tendsto_norm_sub_zero`, `Dynamics.Semigroup.isAsymptoticallyDeterminingFunctionals_empty`, `Dynamics.Semigroup.IsAsymptoticallyDeterminingFunctionals.mono`, `Dynamics.Semigroup.IsAsymptoticallyDeterminingFunctionals.of_comp`, `Dynamics.Semigroup.isAsymptoticallyDeterminingFunctionals_comp_equiv_iff`, `Dynamics.Semigroup.isDeterminingFunctionalFamily_of_isAsymptoticallyDeterminingFunctionals`.
- `Dynamics.Semigroup.chueshovCompletenessThreshold`, `Dynamics.Semigroup.chueshovCompletenessThreshold_def`, `Dynamics.Semigroup.chueshovCompletenessThreshold_pos`, `Dynamics.Semigroup.chueshovCompletenessThreshold_inv_sq`, `Dynamics.Semigroup.two_mul_mul_rpow_le_sq_add_inv_sq_mul_sq`.
- `HilbertBasis.hilbertScaleNorm_rpow_le`, `HilbertBasis.abs_inner_val_le_norm_mul_hilbertScaleNorm`, `HilbertBasis.inner_val_le_norm_mul_hilbertScaleNorm`, `HilbertBasis.HilbertScale.toAmbientCLM`, `HilbertBasis.HilbertScale.toAmbientCLM_apply`.
- `Dynamics.Semigroup.isAsymptoticallyDeterminingFunctionals_of_hilbertScale`, `Dynamics.Semigroup.isAsymptoticallyDeterminingFunctionals_of_hilbertScale_strong`.
- `Dynamics.Semigroup.stdL2Eigval`, `Dynamics.Semigroup.stdL2Eigval_pos`, `Dynamics.Semigroup.one_le_stdL2Eigval`, `Dynamics.Semigroup.stdL2ExpContractTraj`, `Dynamics.Semigroup.stdL2ModeZeroCLM`, `Dynamics.Semigroup.isAsymptoticallyDeterminingFunctionals_stdL2_firstMode`, `Dynamics.Semigroup.exists_not_isAsymptoticallyDeterminingFunctionals`, `Dynamics.Semigroup.not_isAsymptoticallyDeterminingFunctionals_at_threshold`.

**Sources**: [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Chueshov 1998](https://doi.org/10.1070/rm1998v053n04abeh000057), *Theory of functionals that uniquely determine the asymptotic dynamics of infinite-dimensional dissipative systems*


### Determining Observers, Foias–Prodi Estimates, and Continuous Data Assimilation

`PaperLib.Dynamics.InfiniteDimensional.DeterminingModes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/DeterminingModes.lean) · 85 public theorems · 8 definitions · 1,004 lines

Dissipative partial differential equations exhibit asymptotically finite-dimensional behavior in the sense of Foias and Prodi: whenever two forward trajectories agree asymptotically on a coarse observation map, a finite family of continuous linear functionals, or a Type-I approximating interpolant, their full states synchronize as $t \to +\infty$. Coupling the coarse interpolant discrepancy into an auxiliary evolution with gain $\mu$ yields the Azouani–Olson–Titi continuous data assimilation (feedback nudging) algorithm, synchronizing exponentially in the noise-free regime and up to an explicit noise floor under bounded measurement error.

**Main declarations**

- `Dynamics.Semigroup.IsDeterminingObserver`, `Dynamics.Semigroup.IsDeterminingFunctionalFamily`, `Dynamics.Semigroup.functionalFamilyEval`, `Dynamics.Semigroup.IsTypeOneInterpolant`.
- `Dynamics.Semigroup.isDeterminingFunctionalFamily_iff_isDeterminingObserver_functionalFamilyEval`, `Dynamics.Semigroup.IsDeterminingObserver.injOn_stationarySet_inter`, `Dynamics.Semigroup.tendsto_zero_of_le_mul_add`, `Dynamics.Semigroup.isDeterminingObserver_of_foiasProdi`, `Dynamics.Semigroup.eq_of_isCompleteTrajectory_of_foiasProdi`.
- `Dynamics.Semigroup.le_exp_neg_mul_add_one_sub_of_hasDerivAt`, `Dynamics.Semigroup.foiasProdi_deriv_add_le`, `Dynamics.Semigroup.tendsto_norm_zero_of_foiasProdi_energy`, `Dynamics.Semigroup.norm_sq_le_of_aot_nudging`, `Dynamics.Semigroup.tendsto_zero_of_aot_nudging`, `Dynamics.Semigroup.norm_sq_le_of_aot_nudging_noisy`.
- `Dynamics.Semigroup.planarSaddleFlow`, `Dynamics.Semigroup.euclideanLowModeProj`, `Dynamics.Semigroup.planarNudgedField`, `Dynamics.Semigroup.planarNudgedSol`, `Dynamics.Semigroup.isDeterminingObserver_fst_planarSaddleFlow`, `Dynamics.Semigroup.not_isDeterminingObserver_snd_planarSaddleFlow`, `Dynamics.Semigroup.tendsto_zero_of_hasDerivAt_planarNudgedField_two`, `Dynamics.Semigroup.not_tendsto_planarNudgedSol_zero_e0`.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Chueshov 2015](https://doi.org/10.1007/978-3-319-22903-4), *Dynamics of Quasi-Stable Dissipative Systems*; [Foias & Prodi 1967](https://openalex.org/W1466924688), *Sur le comportement global des solutions non-stationnaires des équations de Navier-Stokes en dimension 2*; [Azouani, Olson & Titi 2014](https://doi.org/10.1007/s00332-013-9189-y), *Continuous Data Assimilation Using General Interpolant Observables*


### Inertial Manifolds, Spectral Gap, and the Hadamard Graph Transform

`PaperLib.Dynamics.InfiniteDimensional.InertialManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/InertialManifold.lean) · 76 public theorems · 12 definitions · 1,034 lines

Flags: 1 formalization caveat

Finite-dimensional Lipschitz invariant graphs $\mathcal{M}_\Phi = \{(p, \Phi(p)) \mid p \in E\} \subseteq E \times F$ attracting bounded sets exponentially fast (*inertial manifolds*) reduce $S$ to $S_\Phi$ on $E$, confine bounded complete trajectories and global attractors, and bound $\overline{\dim}_{\mathrm{B}}(K) \le \dim_{\mathbb{R}} E$. Under a spectral gap, Hadamard's graph transform contracts $\mathcal{G}_\ell \subseteq C_b(E, F)$ to a unique fixed point $\Phi^*$.

**Main declarations**

- `Dynamics.Semigroup.inertialGraph`, `Dynamics.Semigroup.reducedInertialFamily`, `Dynamics.Semigroup.IsInertialManifold`, `Dynamics.Semigroup.boundedLipschitzGraphSet`.
- `Dynamics.Semigroup.hadamardGraphTransform`, `Dynamics.Semigroup.hadamardFixedPoint`, `Dynamics.Semigroup.existsUnique_asymptotic_phase_hadamardFixedPoint`.

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Foias, Sell & Temam 1988](https://doi.org/10.1016/0022-0396(88)90110-6), *Inertial manifolds for nonlinear evolutionary equations*


### Kuratowski Measure of Noncompactness and α-Contractive Semigroups

`PaperLib.Dynamics.InfiniteDimensional.KuratowskiMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/KuratowskiMeasure.lean) · 57 public theorems · 4 definitions · 965 lines

Kuratowski's measure of noncompactness `Metric.eKuratowskiMeasure` (`α_ext(B) ∈ ℝ≥0∞`) and its real projection `Metric.kuratowskiMeasure` (`α(B) ∈ ℝ`) record the infimal diameter threshold at which `B` admits a finite bounded covering (`Metric.HasDiamCover`). We establish their metric and Darbo–Sadovskii normed-space calculus (including Darbo's convex-hull invariance, Riesz's infinite-dimensional closed-ball lower bound, and exact evaluation on `ℓ^∞(ℕ, ℝ)`), Kuratowski's nested intersection theorem with asymmetric Hausdorff semidistance convergence, and Hale's asymptotic smoothness and unique compact global attractor theorems for α-contractive semigroups.

**Main declarations**

- `Metric.eKuratowskiMeasure`, `Metric.kuratowskiMeasure`, `Metric.IsAlphaContractionOn`: extended and real Kuratowski measures of noncompactness and setwise α-contractions.
- `Metric.eKuratowskiMeasure_lt_top_iff_isBounded`, `Metric.eKuratowskiMeasure_union`, `LipschitzWith.eKuratowskiMeasure_image_le`, `Metric.eKuratowskiMeasure_eq_zero_iff`, `Metric.eKuratowskiMeasure_eq_zero_iff_isCompact_closure`: metric calculus and zero criteria.
- `Metric.eKuratowskiMeasure_add_le`, `Metric.eKuratowskiMeasure_vadd`, `Metric.eKuratowskiMeasure_smul`, `Metric.eKuratowskiMeasure_convexHull`, `Metric.kuratowskiMeasure_convexHull`: Darbo–Sadovskii normed calculus and convex hulls.
- `Metric.le_kuratowskiMeasure_closedBall`, `Metric.kuratowskiMeasure_closedBall_le`, `Metric.kuratowskiMeasure_closedBall_pos`, `Metric.kuratowskiMeasure_closedBall_lp_top`: Riesz infinite-dimensional ball bounds and exact `ℓ^∞(ℕ, ℝ)` evaluation.
- `Metric.nonempty_iInter_of_tendsto_eKuratowskiMeasure_zero`, `Metric.isCompact_iInter_of_tendsto_eKuratowskiMeasure_zero`, `Metric.tendsto_hausdorffESemidist_iInter_of_tendsto_eKuratowskiMeasure_zero`, `Metric.kuratowski_nested_iInter`: Kuratowski's nested intersection theorem.
- `Dynamics.Semigroup.IsAlphaContractive`, `Dynamics.Semigroup.isAlphaContractive_of_compact_add_lipschitz`, `Dynamics.Semigroup.IsAlphaContractive.isAsymptoticallySmooth`, `Dynamics.Semigroup.IsAlphaContractive.existsUnique_isCompactGlobalAttractor`, `Dynamics.Semigroup.isAlphaContractive_expContractionFlow`, `Dynamics.Semigroup.not_isAlphaContractive_expContractionFlow_zero`: α-contractive semigroups and Hale's compact global attractor theorem.

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Kuratowski 1930](https://doi.org/10.4064/fm-15-1-301-309), *Sur les espaces complets*; [Darbo 1955](https://openalex.org/W2280985302), *Punti uniti in trasformazioni a codominio non compatto*


### Restriction of Evolution Processes and Pullback Attractors to Closed Invariant Subsets

`PaperLib.Dynamics.InfiniteDimensional.ProcessRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/ProcessRestriction.lean) · 17 public theorems · 1 definitions · 436 lines

Restricting an evolution process $U(t, s) : H \to H$ ($s \le t$) on a metric space $H$ to a forward-invariant subset $Y \subseteq H$ ($U(t, s)(Y) \subseteq Y$ for all $s \le t$) induces an evolution process $U_Y$ on the induced metric subspace $Y$. When $U$ admits a compact bounded-universe pullback attractor $A$ on $H$ and $Y$ is closed in $H$ (with no boundedness assumption on $Y$, allowing positive cones and order intervals), compactness of $A(t)$ combines with closedness of $Y$ to show that $A(t) \cap Y$ pullback attracts every past-bounded family in $Y$ for the subspace metric, yielding a unique compact bounded-universe pullback attractor $A_Y$ on $Y$ consisting of all past-bounded complete trajectories of $U$ confined to $Y$.

**Main declarations**

- `Dynamics.Semigroup.restrictProcess`, `Dynamics.Semigroup.IsEvolutionProcess.restrictProcess`, `Dynamics.Semigroup.isCompleteProcessTrajectory_restrictProcess_iff`, `Dynamics.Semigroup.isPastBoundedFamily_image_val_iff`.
- `Dynamics.Semigroup.IsCompactPullbackAttractor.existsUnique_restrictProcess_of_isClosed`, `Dynamics.Semigroup.IsCompactPullbackAttractor.image_val_restrictProcess_subset_inter`, `Dynamics.Semigroup.IsCompactPullbackAttractor.image_val_restrictProcess_eq_trajectories`, `Dynamics.Semigroup.IsCompactPullbackAttractor.nonempty_restrictProcess_of_nonempty`, `Dynamics.Semigroup.IsCompactPullbackAttractor.exists_completeProcessTrajectory_mem_of_isClosed`.
- `Dynamics.Semigroup.mapsTo_Ici_zero_forcedLinearProcess_two_add_sin`, `Dynamics.Semigroup.existsUnique_isCompactPullbackAttractor_restrictProcess_Ici_zero_two_add_sin`, `Dynamics.Semigroup.not_exists_isCompactPullbackAttractor_restrictProcess_Ioi_zero`.

**Sources**: [Carvalho, Langa & Robinson 2012](https://doi.org/10.1007/978-1-4614-4581-4), *Attractors for infinite-dimensional non-autonomous dynamical systems*; [Chepyzhov & Vishik 2002](https://doi.org/10.1090/coll/049), *Attractors for Equations of Mathematical Physics*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*


### Non-Autonomous Evolution Processes and Pullback Attractors

`PaperLib.Dynamics.InfiniteDimensional.PullbackAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/PullbackAttractor.lean) · 77 public theorems · 11 definitions · 968 lines

Time-dependent forcing or parametric modulation replaces autonomous semigroups $S_t$ by two-parameter evolution processes $U(t, s) : H \to H$ ($s \le t$) obeying the cocycle law $U(t, \tau) \circ U(\tau, s) = U(t, s)$. Pulling initial states back to release times $s = t - \tau$ as $\tau \to +\infty$ stabilizes onto a compact family $A(t) \subseteq H$ satisfying strict cocycle invariance $U(t, s)(A(s)) = A(t)$, uniquely determined within past-bounded subset families.

**Main declarations**

- `Dynamics.Semigroup.IsEvolutionProcess`, `Dynamics.Semigroup.IsProcessForwardInvariant`, `Dynamics.Semigroup.IsProcessStrictlyInvariant`, `Dynamics.Semigroup.IsCompleteProcessTrajectory`.
- `Dynamics.Semigroup.IsPastBoundedFamily`, `Dynamics.Semigroup.PullbackAttracts`, `Dynamics.Semigroup.pullbackOmegaLimit`, `Dynamics.Semigroup.PullbackAbsorbs`, `Dynamics.Semigroup.IsCompactPullbackAttractor`.
- `Dynamics.Semigroup.autonomousProcess`, `Dynamics.Semigroup.isProcessStrictlyInvariant_iff_forall_exists_trajectory`, `Dynamics.Semigroup.mem_pullbackOmegaLimit_iff_seq`, `Dynamics.Semigroup.IsCompactPullbackAttractor.eq_of_isCompactPullbackAttractor`.
- `Dynamics.Semigroup.isCompactPullbackAttractor_pullbackOmegaLimit`, `Dynamics.Semigroup.existsUnique_isCompactPullbackAttractor`, `Dynamics.Semigroup.IsCompactPullbackAttractor.eq_pastBounded_completeTrajectories`, `Dynamics.Semigroup.isCompactPullbackAttractor_const_autonomousProcess_iff`.
- `Dynamics.Semigroup.forcedLinearProcess`, `Dynamics.Semigroup.hasDerivAt_forcedLinearProcess`, `Dynamics.Semigroup.isCompactPullbackAttractor_forcedLinearProcess`, `Dynamics.Semigroup.not_isCompactPullbackAttractor_const_forcedLinearProcess_sin`, `Dynamics.Semigroup.not_isProcessForwardInvariant_const_forcedLinearProcess_sin`, `Dynamics.Semigroup.not_isProcessStrictlyInvariant_const_forcedLinearProcess_sin`, `Dynamics.Semigroup.not_isProcessStrictlyInvariant_const_zero_forcedLinearProcess_sin`.

**Sources**: [Carvalho, Langa & Robinson 2012](https://doi.org/10.1007/978-1-4614-4581-4), *Attractors for infinite-dimensional non-autonomous dynamical systems*; [Chepyzhov & Vishik 2002](https://doi.org/10.1090/coll/049), *Attractors for Equations of Mathematical Physics*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Caraballo, Łukaszewicz & Real 2005](https://doi.org/10.1016/j.na.2005.03.111), *Pullback attractors for asymptotically compact non-autonomous dynamical systems*


### Pullback Absorption, Global Random Attractors, and Asymptotic Nullity

`PaperLib.Dynamics.InfiniteDimensional.RandomAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/RandomAttractor.lean) · 63 public theorems · 8 definitions · 1,455 lines

This module develops pullback absorption, global random attractors over the universe of tempered random sets, Crauel uniqueness, random pullback omega-limit sets, Bates–Lisei–Lu existence under pullback asymptotic compactness, and Han–Shen–Zhou existence on two-sided square-summable lattice spaces under random asymptotic nullity, proved strictly under standard Lean axioms:

1. **Pullback attraction and absorption**: `Dynamics.Random.PullbackAttractsRandom`, `Dynamics.Random.pullbackAttractsRandom_iff_tendsto_hausdorffSemidist`, closure stability of norm radii and tempered random sets, and `Dynamics.Random.IsPullbackAbsorbing`.
2. **Global random attractors and Crauel uniqueness**: `Dynamics.Random.IsGlobalRandomAttractor`, `Dynamics.Random.IsStrictGlobalRandomAttractor`, and `Dynamics.Random.IsGlobalRandomAttractor.ae_eq`.
3. **Random pullback omega-limit set and Bates–Lisei–Lu theorem**: `Dynamics.Random.randomOmegaLimit`, `Dynamics.Random.IsPullbackAsymptoticallyCompactAt`, `Dynamics.Random.isCompactRandomSet_randomOmegaLimit`, `Dynamics.Random.isStrictGlobalRandomAttractor_randomOmegaLimit`, and `Dynamics.Random.exists_isGlobalRandomAttractor_of_asymptoticallyCompact`.
4. **Random asymptotic nullity and Han–Shen–Zhou lattice theorem**: `Dynamics.Random.IsRandomAsymptoticallyNullAt`, `Dynamics.Random.IsRandomAsymptoticallyNull`, `Dynamics.Random.isStrictGlobalRandomAttractor_randomOmegaLimit_lp`, and `Dynamics.Random.exists_isGlobalRandomAttractor_lp_of_asymptoticallyNull`.
5. **Non-vacuity and sharpness witnesses**: absorbing, attracting, and asymptotically null witnesses for `expContractionRDS γ` (`0 < γ`), and non-existence for `expContractionRDS 0`.

**Main declarations**

- `Dynamics.Random.PullbackAttractsRandom`, `Dynamics.Random.IsPullbackAbsorbing`.
- `Dynamics.Random.IsGlobalRandomAttractor`, `Dynamics.Random.IsStrictGlobalRandomAttractor`, `Dynamics.Random.IsGlobalRandomAttractor.ae_eq`.
- `Dynamics.Random.randomOmegaLimit`, `Dynamics.Random.IsPullbackAsymptoticallyCompactAt`, `Dynamics.Random.isStrictGlobalRandomAttractor_randomOmegaLimit`, `Dynamics.Random.exists_isGlobalRandomAttractor_of_asymptoticallyCompact`.
- `Dynamics.Random.IsRandomAsymptoticallyNullAt`, `Dynamics.Random.IsRandomAsymptoticallyNull`, `Dynamics.Random.isStrictGlobalRandomAttractor_randomOmegaLimit_lp`, `Dynamics.Random.exists_isGlobalRandomAttractor_lp_of_asymptoticallyNull`.

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*; [Crauel, Debussche & Flandoli 1997](https://doi.org/10.1007/bf02219225), *Random attractors*; [Bates, Lisei & Lu 2006](https://doi.org/10.1142/s0219493706001621), *Attractors for Stochastic Lattice Dynamical Systems*; [Crauel 1999](https://doi.org/10.1007/bf02505989), *Global random attractors are uniquely determined by attracting deterministic compact sets*; [Wang 2012](https://doi.org/10.1016/j.jde.2012.05.015), *Sufficient and necessary criteria for existence of pullback attractors for non-compact random dynamical systems*


### Random Dynamical Systems, Measurable Flows, and Tempered Random Sets

`PaperLib.Dynamics.InfiniteDimensional.RandomDynamicalSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/InfiniteDimensional/RandomDynamicalSystem.lean) · 127 public theorems · 14 definitions · 1,296 lines

This module develops continuous-time random dynamical systems (RDS), random sets, norm radii, temperedness, and Castaing measurable selection on metric and normed phase spaces:

1. **Measurable flows and metric dynamical systems**: `Dynamics.Random.IsMeasurableFlow`, `Dynamics.Random.IsMetricDynamicalSystem`, invariant full-measure restrictions, and witnesses on `UnitAddCircle`, `Bool`, and `ℝ`.
2. **Continuous random dynamical systems**: `Dynamics.Random.IsContinuousRDS`, cocycle calculus, base/state restrictions, semigroup bridges, `Dynamics.Random.expContractionRDS`, and witnesses.
3. **Random sets, norm radii, and temperedness**: `Dynamics.Random.IsRandomSet`, `Dynamics.Random.IsBoundedRandomSet`, `Dynamics.Random.IsCompactRandomSet`, `Dynamics.Random.IsAECompactRandomSet`, `Dynamics.Random.setNormRadius`, `Dynamics.Random.realSetNormRadius`, `Dynamics.Random.IsTemperedRVAt`, `Dynamics.Random.IsTemperedRV`, `Dynamics.Random.IsTemperedRandomSet`, and witnesses.
4. **Castaing measurable selection theorem**: `Dynamics.Random.IsRandomSet.exists_seq_measurable_selector` and norm-radius measurability.

**Main declarations**

- `Dynamics.Random.IsMeasurableFlow`, `Dynamics.Random.IsMetricDynamicalSystem`, `Dynamics.Random.IsMetricDynamicalSystem.restrict_invariant`, `Dynamics.Random.isMetricDynamicalSystem_unitAddCircle`.
- `Dynamics.Random.IsContinuousRDS`, `Dynamics.Random.IsContinuousSemigroup.isContinuousRDS_const`, `Dynamics.Random.expContractionRDS`, `Dynamics.Random.isContinuousRDS_expContractionRDS`.
- `Dynamics.Random.IsRandomSet`, `Dynamics.Random.isRandomSet_iff_measurable_infDist`, `Dynamics.Random.IsBoundedRandomSet`, `Dynamics.Random.IsCompactRandomSet`, `Dynamics.Random.IsAECompactRandomSet`.
- `Dynamics.Random.setNormRadius`, `Dynamics.Random.realSetNormRadius`, `Dynamics.Random.setNormRadius_ne_top_of_isBounded`, `Dynamics.Random.realSetNormRadius_le`.
- `Dynamics.Random.IsTemperedRVAt`, `Dynamics.Random.IsTemperedRV`, `Dynamics.Random.IsTemperedRandomSet`, `Dynamics.Random.isTemperedRandomSet_const_of_isBounded`, `Dynamics.Random.IsTemperedRandomSet.mono`, `Dynamics.Random.isTemperedRandomSet_closedBall_zero`, `Dynamics.Random.not_isTemperedRV_exp_abs`.
- `Dynamics.Random.IsRandomSet.exists_seq_measurable_selector`, `Dynamics.Random.IsRandomSet.measurable_setNormRadius`.

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*


