# Reversible Diffusion

Area `PaperLib.Probability.ReversibleDiffusion` of DeepMind's PaperLib: 6 modules, 142 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 77 | Symmetric Divergence-Form Diffusions: Euclidean Calculus, Generators, and Realization Interfaces |
| `DDSComparison` | 6 | Brownian Joint Reflection, Two-Window Lower Bounds, and DDS Running-Maximum Coupling |
| `Ergodicity` | 36 | Reversible Divergence-Form Diffusions: Ergodicity, Mixing Rates, and Sharpness |
| `Lyapunov` | 16 | Lyapunov Explosion Criteria and Space-Time Supermartingale Bounds |
| `LyonsZheng` | 3 | Lyons–Zheng Dirichlet-Energy Exit Estimates and Critical Non-Explosion |
| `Realization` | 4 | Symmetric Divergence-Form Diffusions: Realization, Transition Density, and Polynomial Ergodicity |

### Symmetric Divergence-Form Diffusions: Euclidean Calculus, Generators, and Realization Interfaces

`PaperLib.Probability.ReversibleDiffusion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ReversibleDiffusion/Basic.lean) · 77 public theorems · 18 definitions · 1,399 lines

Flags: 2 formalization caveats

Standard Lean axioms for reversible symmetric divergence-form diffusions on `EuclideanSpace ℝ (Fin d)` with generator $\mathcal{L} V = \pi^{-1} \nabla \cdot (\pi a \nabla V) = \langle a \nabla \log \pi + \nabla a, \nabla V \rangle + a \Delta V$:

1. **Euclidean differential operators**: coordinate partials `eucPartial`, Hessians `eucHessian`, Riesz gradient `eucGrad`, divergence `eucDiv`, and Laplacian `eucLaplacian`, with chain rules, product rules, and divergence product identity.
2. **Local Hölder-Hessian and space-time $C^{1, 2}$ regularity**: `IsLocHolderHessian` (closed under post-composition with $C^3$ functions on $(0, \infty)$, in particular real powers $x \mapsto f(x)^\beta$ of positive densities) and `IsC12SpaceTimeOn` (with spatial, exponential time-weighted, and scalar-composition constructors).
3. **Divergence-form drift, generator, and normalized stationary measure**: `divFormDrift`, `divFormGenerator`, divergence identity `divFormGenerator_eq_eucDiv`, and `lebesgueDensityMeasure` with probability-measure certification.
4. **Canonical exit, entry, and explosion times & realization predicates**: `ballExitTime`, `ballExplosionTime`, `closedBallEntryTime`, `IsNonExplosiveProcess`, `diffusionTransitionKernel`, `IsLocalDivFormDiffusion` (with pre-explosion sphere-exit and continuous-time Markov semigroup consequences), `HasPreExplosionTransitionDensity`, and `HasReversibleTransitionDensity`.

**Main declarations**

- `ProbabilityTheory.eucPartial`, `ProbabilityTheory.eucHessian`, `ProbabilityTheory.eucGrad`, `ProbabilityTheory.eucDiv`, `ProbabilityTheory.eucLaplacian`, `ProbabilityTheory.eucLaplacian_comp_scalar`, `ProbabilityTheory.eucDiv_smul`.
- `ProbabilityTheory.IsLocHolderHessian`, `ProbabilityTheory.IsLocHolderHessian.comp_pos`, `ProbabilityTheory.IsLocHolderHessian.rpow_const`, `ProbabilityTheory.IsC12SpaceTimeOn`, `ProbabilityTheory.IsC12SpaceTimeOn.const_time`, `ProbabilityTheory.IsC12SpaceTimeOn.exp_mul_const_time`, `ProbabilityTheory.IsC12SpaceTimeOn.comp_spatial`.
- `ProbabilityTheory.divFormDrift`, `ProbabilityTheory.divFormGenerator`, `ProbabilityTheory.divFormGenerator_eq_eucDiv`, `ProbabilityTheory.lebesgueDensityMeasure`, `ProbabilityTheory.isProbabilityMeasure_lebesgueDensityMeasure`.
- `ProbabilityTheory.ballExitTime`, `ProbabilityTheory.ballExplosionTime`, `ProbabilityTheory.closedBallEntryTime`, `ProbabilityTheory.IsNonExplosiveProcess`, `ProbabilityTheory.diffusionTransitionKernel`, `ProbabilityTheory.IsLocalDivFormDiffusion`, `ProbabilityTheory.IsLocalDivFormDiffusion.exit_lt_explosion_and_mem_sphere`, `ProbabilityTheory.IsLocalDivFormDiffusion.isMarkovSemigroup_diffusionTransitionKernel`, `ProbabilityTheory.HasPreExplosionTransitionDensity`, `ProbabilityTheory.HasReversibleTransitionDensity`, `ProbabilityTheory.HasPreExplosionTransitionDensity.toHasReversibleTransitionDensity`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for symmetric divergence-form diffusion generators, transition kernels, and local martingale problem. (77 declarations; Ma & Röckner 1992; Revuz & Yor 1999)

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Ma & Röckner 1992](https://doi.org/10.1007/978-3-642-77739-4), *Introduction to the Theory of (Non-Symmetric) Dirichlet Forms*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*


### Brownian Joint Reflection, Two-Window Lower Bounds, and DDS Running-Maximum Coupling

`PaperLib.Probability.ReversibleDiffusion.DDSComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ReversibleDiffusion/DDSComparison.lean) · 6 public theorems · 0 definitions · 637 lines

Standard Lean axioms 1D Brownian reflection identities, two-window barrier-and-occupation lower bounds, and Dambis–Dubins–Schwarz running-maximum folded-normal upper couplings for symmetric divergence-form diffusions `IsLocalDivFormDiffusion π a ℱ P X`:

1. **Filtration negation invariance and Bachelier joint reflection**: negation closure `IsFilteredPreBrownianReal.neg`, the joint first-passage and terminal-value reflection identity `P {τ^B_b ≤ T ∧ B_T ≤ c} = P {2 b - c ≤ B_T}` (`b > 0`, `c ≤ b`, `IsFilteredPreBrownianReal.measure_levelPassageTime_le_inter_le_eq`), and the one-sided infimum plus terminal ray identity `P {(∀ u ∈ [0, T], -b < W_u) ∧ a ≤ W_T} = P {W_T ∈ [a, a + 2 b)}` (`IsFilteredPreBrownianReal.measure_gt_inf_inter_Ici_eq_Ico`).
2. **Two-window Brownian lower bound**: product Gaussian lower bound for staying strictly above `-1` on `[0, T₂]` while remaining above `L ≥ -1` throughout `[T₁, T₂]` (`IsFilteredPreBrownianReal.measure_two_window_ge`, `ProbabilityTheory.gaussianReal_Ioo_neg_one_one_pos`).
3. **DDS running-maximum folded-normal upper coupling**: probability-space coupling `(X'_t, S_t)` matching the marginal law `(P x).map (X t)` with a folded-normal variable `S_t ≥ 0` of variance scale `K' t` such that `Φ(X'_t) ≤ Φ(x) + K t + S_t` almost surely (`IsLocalDivFormDiffusion.exists_dds_runningMax_domination`).

**Main declarations**

- `TauCeti.Probability.IsFilteredPreBrownianReal.neg`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.measure_levelPassageTime_le_inter_le_eq`, `TauCeti.Probability.IsFilteredPreBrownianReal.measure_gt_inf_inter_Ici_eq_Ico`.
- `ProbabilityTheory.gaussianReal_Ioo_neg_one_one_pos`, `TauCeti.Probability.IsFilteredPreBrownianReal.measure_two_window_ge`.
- `ProbabilityTheory.IsLocalDivFormDiffusion.exists_dds_runningMax_domination`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Dambis-Dubins-Schwarz time-change comparison bounds for divergence-form diffusions. (6 declarations; Revuz & Yor 1999; Karatzas & Shreve 1998)

**Sources**: [Rogers & Williams 2000](https://doi.org/10.1017/cbo9780511805141), *Diffusions, Markov Processes and Martingales*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


### Reversible Divergence-Form Diffusions: Ergodicity, Mixing Rates, and Sharpness

`PaperLib.Probability.ReversibleDiffusion.Ergodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ReversibleDiffusion/Ergodicity.lean) · 36 public theorems · 2 definitions · 1,404 lines

Standard Lean axioms ergodic theory, convergence rates, polynomial lower bounds, and hypothesis-sharpness counterexamples for reversible symmetric divergence-form diffusions on `EuclideanSpace ℝ (Fin d)`:

1. **Weighted $f$-variation and `weightedTVDist` bridge**: finiteness of `MeasureTheory.efVariationDist` and exact equality `MeasureTheory.fVariationDist W μ ν = ProbabilityTheory.weightedTVDist W μ ν` for nonnegative measurable weights integrable against finite measures `μ` and `ν`.
2. **Reversible stationary measure, skeleton Harris recurrence, total-variation ergodicity, and continuous-time non-confinement**: invariance of `lebesgueDensityMeasure π`, Lebesgue and stationary irreducibility of positive-step skeletons, compact-set Doeblin smallness and Dirac petite minorization (`IsPetiteSet`), global Harris recurrence, uniqueness of invariant probability measures, continuous-time total-variation and transition-density set-integral convergence, and almost-sure radial non-confinement when `0 < d`.
3. **Exponential and uniform exponential ergodicity, and polynomial $f$-variation lower bounds**: weighted exponential ergodicity from semigroup Lyapunov drift with compact sublevels, uniform total-variation exponential ergodicity from uniform ball-entry probabilities, and algebraic lower bounds on weighted variation distances from moment upper bounds and heavy-tail lower bounds.
4. **Sharpness counterexamples (under standard Lean axioms)**: non-existence of pre-explosion transition densities at zero diffusivity (`P x = Measure.dirac x`, `X t ω = e^{-t} • ω`), non-integrability of flat unit density on `EuclideanSpace ℝ (Fin 1)`, and non-existence of invariant probability measures under the 1D heat kernel.

**Main declarations**

- `ProbabilityTheory.efVariationDist_lt_top_of_integrable`, `ProbabilityTheory.fVariationDist_eq_weightedTVDist`.
- `ProbabilityTheory.IsPetiteSet`, `ProbabilityTheory.IsSmallSetDoeblinMinorized.isPetiteSet_dirac`, `ProbabilityTheory.HasReversibleTransitionDensity.invariant_lebesgueDensityMeasure`, `ProbabilityTheory.HasReversibleTransitionDensity.isIrreducible_skeleton_volume`, `ProbabilityTheory.HasReversibleTransitionDensity.isIrreducible_skeleton`, `ProbabilityTheory.HasReversibleTransitionDensity.compact_isSmallSet`, `ProbabilityTheory.HasReversibleTransitionDensity.isHarrisRecurrent_skeleton`, `ProbabilityTheory.HasReversibleTransitionDensity.unique_invariant_probability`, `ProbabilityTheory.HasReversibleTransitionDensity.tendsto_tvDist_lebesgueDensityMeasure`, `ProbabilityTheory.HasReversibleTransitionDensity.tendsto_setIntegral_tdens`, `ProbabilityTheory.HasReversibleTransitionDensity.ae_limsup_norm_eq_top`.
- `HasReversibleTransitionDensity.exists_exponential_fVariation_of_semigroup_drift`, `HasReversibleTransitionDensity.exists_exponential_fVariationDist_of_semigroup_drift`, `HasReversibleTransitionDensity.exists_uniform_exponential_tvDist_of_entry_prob`, `ProbabilityTheory.efVariationDist_ge_of_moment_and_tail`, `ProbabilityTheory.weightedTVDist_ge_of_moment_and_tail`, `ProbabilityTheory.fVariationDist_ge_of_moment_and_tail`.
- `ProbabilityTheory.no_preExplosionTransitionDensity_of_zero_diffusivity`, `ProbabilityTheory.heatKernel1D`, `ProbabilityTheory.not_integrable_const_one_fin1`, `ProbabilityTheory.no_invariant_probability_of_heatKernel_flat_density`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for ergodicity, heat-kernel bounds, and exponential convergence of reversible diffusions. (36 declarations; Roberts & Tweedie 1996; Down, Meyn & Tweedie 1995; Bakry & Émery 1985)

**Sources**: [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Khasminskii 2011](https://doi.org/10.1007/978-3-642-23280-0), *Stochastic Stability of Differential Equations*; [Roberts & Tweedie 1996](https://doi.org/10.2307/3318418), *Exponential Convergence of Langevin Distributions and Their Discrete Approximations*; [Down, Meyn & Tweedie 1995](https://doi.org/10.1214/aop/1176987798), *Exponential and Uniform Ergodicity of Markov Processes*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Lyapunov Explosion Criteria and Space-Time Supermartingale Bounds

`PaperLib.Probability.ReversibleDiffusion.Lyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ReversibleDiffusion/Lyapunov.lean) · 16 public theorems · 0 definitions · 1,219 lines

Standard Lean axioms Lyapunov and space-time supermartingale toolkit for symmetric divergence-form diffusions `IsLocalDivFormDiffusion π a ℱ P X` on `EuclideanSpace ℝ (Fin d)`:

1. **Generator linearity and pre-explosion closed-ball entry**: linearity of `divFormGenerator` on $C^2$ observables, time-perturbation closure `IsC12SpaceTimeOn.add_time`, and the pre-explosion sphere-entry characterization `IsLocalDivFormDiffusion.entry_lt_explosion_and_mem_sphere` dual to `ProbabilityTheory.IsLocalDivFormDiffusion.exit_lt_explosion_and_mem_sphere`.
2. **Khasminskii non-explosion and explosion tests**: global non-explosion under coercive $C^2$ Lyapunov growth $\mathcal{L} V \le K V$ (`IsLocalDivFormDiffusion.isNonExplosive_of_lyapunov`), and upper-bounded mean explosion time $\mathbb{E}_x[\zeta] \le (M - V(x)) / c$ with almost-sure finite-time explosion under $\mathcal{L} V \ge c > 0$ and $V \le M$ (`IsLocalDivFormDiffusion.lintegral_explosionTime_le_of_generator_ge`, `IsLocalDivFormDiffusion.ae_explosionTime_lt_top_of_generator_ge`).
3. **Non-explosive space-time supermartingale Fatou inequality and consequences**: Fatou expectation bound for nonnegative space-time $C^{1, 2}$ supermartingales $(\partial_t + \mathcal{L}) F \le 0$ (`IsLocalDivFormDiffusion.lintegral_ofReal_le_of_spacetime_supermartingale`, `IsLocalDivFormDiffusion.integral_le_of_spacetime_supermartingale`), linear-growth and exponential-decay expectation bounds (`IsLocalDivFormDiffusion.integral_le_linear_growth`, `IsLocalDivFormDiffusion.integral_le_exp_decay_add_const`), reciprocal-logarithmic closed-ball entry and anti-concentration inequalities (`IsLocalDivFormDiffusion.measureReal_closedBallEntryTime_le_of_invLog_lyapunov`, `IsLocalDivFormDiffusion.measureReal_norm_ge_of_invLog_lyapunov`), and exponential hitting-time tail bounds (`IsLocalDivFormDiffusion.measure_lt_closedBallEntryTime_le`, `IsLocalDivFormDiffusion.measure_closedBallEntryTime_le_ge`).

**Main declarations (in `PaperLib.ProbabilityTheory`)**

- `divFormGenerator_add`, `divFormGenerator_const_mul`, `divFormGenerator_add_const`, `IsC12SpaceTimeOn.add_time`.
- `IsLocalDivFormDiffusion.entry_lt_explosion_and_mem_sphere`.
- `IsLocalDivFormDiffusion.isNonExplosive_of_lyapunov`.
- `IsLocalDivFormDiffusion.lintegral_explosionTime_le_of_generator_ge`, `IsLocalDivFormDiffusion.ae_explosionTime_lt_top_of_generator_ge`.
- `IsLocalDivFormDiffusion.lintegral_ofReal_le_of_spacetime_supermartingale`, `IsLocalDivFormDiffusion.integral_le_of_spacetime_supermartingale`, `IsLocalDivFormDiffusion.integral_le_linear_growth`, `IsLocalDivFormDiffusion.integral_le_exp_decay_add_const`, `IsLocalDivFormDiffusion.measureReal_closedBallEntryTime_le_of_invLog_lyapunov`, `IsLocalDivFormDiffusion.measureReal_norm_ge_of_invLog_lyapunov`, `IsLocalDivFormDiffusion.measure_lt_closedBallEntryTime_le`, `IsLocalDivFormDiffusion.measure_closedBallEntryTime_le_ge`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Khasminskii non-explosion criteria and polynomial Foster-Lyapunov drift inequalities. (16 declarations; Meyn & Tweedie 1993; Fort & Roberts 2005; Douc, Fort, Moulines & Soulier 2004)

**Sources**: [Khasminskii 2011](https://doi.org/10.1007/978-3-642-23280-0), *Stochastic Stability of Differential Equations*; [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*; [Fort & Roberts 2005](https://doi.org/10.1214/105051605000000115), *Subgeometric ergodicity of strong Markov processes*; [Douc, Fort, Moulines & Soulier 2004](https://doi.org/10.1214/105051604000000323), *Practical drift conditions for subgeometric rates of convergence*


### Lyons–Zheng Dirichlet-Energy Exit Estimates and Critical Non-Explosion

`PaperLib.Probability.ReversibleDiffusion.LyonsZheng` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ReversibleDiffusion/LyonsZheng.lean) · 3 public theorems · 0 definitions · 527 lines

Standard Lean axioms forward–backward martingale exit estimates and critical non-explosion criteria for symmetric divergence-form diffusions `IsLocalDivFormDiffusion π a ℱ P X` on `EuclideanSpace ℝ (Fin d)`:

1. **Lyons–Zheng $14 T$ Dirichlet-energy ball-exit bound**: localized $\pi$-weighted ball-exit probability bound via the reflected Lyons–Zheng forward–backward martingale decomposition and Doob's $L^2$ maximal inequality along dyadic grids (`IsLocalDivFormDiffusion.lintegral_ballExitTime_le_dirichlet_energy`, `IsLocalDivFormDiffusion.lintegral_ballExitTime_le_lintegral_dirichlet_energy`).
2. **Critical non-explosion from vanishing cutoff Dirichlet energy**: upgrading vanishing cutoff Dirichlet energy and pre-explosion transition densities (`HasPreExplosionTransitionDensity`) to global non-explosion (`IsLocalDivFormDiffusion.isNonExplosive_of_dirichlet_decay`).

**Main declarations**

- `ProbabilityTheory.IsLocalDivFormDiffusion.lintegral_ballExitTime_le_dirichlet_energy`, `ProbabilityTheory.IsLocalDivFormDiffusion.lintegral_ballExitTime_le_lintegral_dirichlet_energy`.
- `ProbabilityTheory.IsLocalDivFormDiffusion.isNonExplosive_of_dirichlet_decay`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Lyons-Zheng forward-backward martingale decomposition for symmetric diffusions. (3 declarations; Wu 1999; Fukushima, Oshima & Takeda 2011)

**Sources**: [Ma & Röckner 1992](https://doi.org/10.1007/978-3-642-77739-4), *Introduction to the Theory of (Non-Symmetric) Dirichlet Forms*; [Chen & Fukushima 2011](https://doi.org/10.23943/princeton/9780691136059.001.0001), *Symmetric Markov Processes, Time Change, and Boundary Theory*; [Wu 1999](https://doi.org/10.1016/s0246-0203(99)80008-9), *Forward-backward martingale decomposition and compactness results for additive functionals of stationary ergodic Markov processes*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*


### Symmetric Divergence-Form Diffusions: Realization, Transition Density, and Polynomial Ergodicity

`PaperLib.Probability.ReversibleDiffusion.Realization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ReversibleDiffusion/Realization.lean) · 4 public theorems · 0 definitions · 832 lines

Flags: **2 megatheorems** (stated, not proved) · 4 results depend on megatheorems

Canonical missing-pillar `megatheorem` declarations and `@[megatheorem_corollary]` ergonomic bundles for reversible symmetric divergence-form diffusions on `EuclideanSpace ℝ (Fin d)` ($d \ge 1$) with coefficients $\pi, a \in C^{2, \gamma}_{\mathrm{loc}}(\mathbb{R}^d)$ satisfying $\pi > 0$ and $a > 0$:

1. **Maximal local diffusion and conormally reflected Lyons–Zheng realization** (`ProbabilityTheory.ikeda_watanabe_divForm_diffusion_realization`): existence of a filtered maximal local strong/martingale realization `IsLocalDivFormDiffusion π a ℱ P X` up to explosion time `ballExplosionTime X`.
2. **Minimal positive reversible pre-explosion transition density** (`ProbabilityTheory.kent_divForm_transition_density`): existence of a jointly continuous, strictly positive fundamental solution `tdens` satisfying `HasPreExplosionTransitionDensity`.
3. **Subgeometric polynomial $f$-variation ergodicity (`@[megatheorem_corollary]`)** (`ProbabilityTheory.douc_fort_guillin_divForm_polynomial_ergodicity`): proved from `kent_divForm_transition_density` and `PaperLib.Probability.efVariationDist_semigroup_invariant_le_of_subgeometric_drift` via the time-shifted concave space-time Lyapunov supermartingale $G(s, y) = (V(y)^q + c q s)^{1/q} + \psi(s)$ ($q = 1 - \alpha$).
4. **Ergonomic realization and real-valued `fVariationDist` corollaries**: `exists_localDivFormDiffusion_with_preExplosionDensity`, `fVariationDist_le_of_dominated_weight_subgeometric_drift`, and `fVariationDist_le_polynomial_of_subgeometric_drift`.

**Megatheorems (literature results taken as axioms)**

- `ikeda_watanabe_divForm_diffusion_realization` — Ikeda–Watanabe Maximal Local Diffusion & Fukushima–Oshima–Takeda Reflected Lyons–Zheng Realization [Ikeda & Watanabe 1981; Fukushima, Oshima & Takeda 2011]
- `kent_divForm_transition_density` — Kent–Ichihara–Kunita–Friedman Minimal Reversible Pre-Explosion Transition Density [Kent 1978; Ichihara & Kunita 1974]

**Main declarations**

- `ProbabilityTheory.ikeda_watanabe_divForm_diffusion_realization`
- `ProbabilityTheory.kent_divForm_transition_density`
- `ProbabilityTheory.douc_fort_guillin_divForm_polynomial_ergodicity`
- `ProbabilityTheory.exists_localDivFormDiffusion_with_preExplosionDensity`
- `ProbabilityTheory.fVariationDist_le_of_dominated_weight_subgeometric_drift`
- `ProbabilityTheory.fVariationDist_le_polynomial_of_subgeometric_drift`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for realization and subgeometric ergodicity of symmetric divergence-form diffusions. (3 declarations; Kent 1978; Ichihara & Kunita 1974; Douc, Fort & Guillin 2008; Fort & Roberts 2005)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem formalizing maximal local symmetric divergence-form diffusion realization and reflected Lyons-Zheng decomposition. (1 declaration; Ikeda & Watanabe 1981; Fukushima, Oshima & Takeda 2011)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem formalizing Kent-Ichihara-Kunita minimal reversible pre-explosion transition density existence and symmetry. (1 declaration; Kent 1978; Ichihara & Kunita 1974)
- *theorem, exact match* — Proved as a megatheorem_corollary from kent_divForm_transition_density and PaperLib.Probability.efVariationDist_semigroup_invariant_le_of_subgeometric_drift via a time-shifted concave space-time Lyapunov supermartingale. (1 declaration; Douc, Fort & Guillin 2008)

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Ma & Röckner 1992](https://doi.org/10.1007/978-3-642-77739-4), *Introduction to the Theory of (Non-Symmetric) Dirichlet Forms*; [Kent 1978](https://doi.org/10.1017/s0001867800031396), *Time-reversible diffusions*; [Ichihara & Kunita 1974](https://doi.org/10.1007/bf00533476), *A classification of the second order degenerate elliptic operators and its probabilistic characterization*; [Douc, Fort & Guillin 2008](https://doi.org/10.1016/j.spa.2008.03.007), *Subgeometric rates of convergence of f-ergodic strong Markov processes*; [Fort & Roberts 2005](https://doi.org/10.1214/105051605000000115), *Subgeometric ergodicity of strong Markov processes*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*


