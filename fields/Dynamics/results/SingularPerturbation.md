# Singular Perturbation

Area `PaperLib.Dynamics.SingularPerturbation` of DeepMind's PaperLib: 18 modules, 229 public theorems, 68 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 7 | Singular Perturbation Asymptotic Expansions and Contraction Tracking |
| `Basic` | 39 | Singular Perturbation Vector Fields, Fast Normal Hyperbolicity, and Persistence Predicates |
| `Charts` | 13 | Singular Perturbation Time Rescaling, Partial-Graph Topology, and $C^k$ Submanifold Charts |
| `Defs` | 35 | Slow-Fast ODE Systems, Critical Manifolds, Normal Hyperbolicity, and Local Invariance |
| `ExpWeightedSuperposition` | 13 | Compact-Perturbation Derivative Bounds and Exponentially Weighted Superposition Smoothness |
| `FastBranchDecay` | 4 | Fast-Attracting and Fast-Repelling Exponential Decay Along Persisting Slow Manifolds |
| `GreenResolventSmooth` | 10 | Second Resolvent Identity, Green Operator Smoothness, and Affine Scale Bootstrap |
| `HalfLineContraction` | 3 | Forward Half-Line Weighted Contraction and $C^m$ Invariant Trajectory Families |
| `HalfLineGreen` | 34 | Weighted Half-Line Green Kernels and Fast Spectral Decay Bounds |
| `LocalInvariantFoliations` | 3 | Local Invariant Center-Stable and Center-Unstable Foliations for Persisting Slow Manifolds |
| `ParameterDependence` | 3 | Parameter-Lipschitz Sensitivity for Normally Hyperbolic Slow Manifolds |
| `Persistence` | 6 | Fenichel Geometric Singular Perturbation Persistence and Invariant Foliations |
| `ScaleBanachContraction` | 6 | Vanderbauwhede--van Gils Scale-of-Banach-Spaces Smooth Fixed-Point Theory |
| `SlowFlowSmooth` | 10 | Smooth Dependence of Coupled Slow-Fast Weighted Trajectories |
| `SlowManifold` | 27 | Normally Hyperbolic Slow Manifolds via the Lyapunov–Perron Contraction |
| `SlowManifoldPersistence` | 3 | Fenichel Slow-Manifold Persistence and $C^{r+2}$ Regularity |
| `SlowlyVaryingDichotomy` | 8 | Precompact Smooth Cutoffs and Slowly-Varying Hyperbolic Green's Operators |
| `Witnesses` | 5 | Singular Perturbation Base-Case Witnesses and Hypothesis-Sharpness Counterexamples |

### Singular Perturbation Asymptotic Expansions and Contraction Tracking

`PaperLib.Dynamics.SingularPerturbation.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/Asymptotics.lean) · 7 public theorems · 0 definitions · 581 lines

First-order invariance PDE differentiation, uniqueness of the $O(\epsilon)$ graph term, uniform $O(\epsilon^2)$ Taylor bounds on compact base sets, uniform $O(|\epsilon|)$ reduced vector-field bounds, and uniform-in-time Grönwall tracking under linear contraction:

1. **First-order invariance PDE (`Dynamics.deriv_eps_zero_of_invarianceResidualPDE`, `Dynamics.eq_of_firstOrderInvariance_of_zero_notMem_spectrum`)**: differentiating `Dynamics.invarianceResidualPDE` at $\epsilon = 0$ yields the linear first-order equation $\mathrm{d}_x f(h_0(y), y, 0)[\partial_\epsilon h(y, 0)] + \partial_\epsilon f(h_0(y), y, 0) = \mathrm{d}_y h_0(y)[g(h_0(y), y, 0)]$, which uniquely determines $\partial_\epsilon h(y, 0)$ whenever $0 \notin \sigma_{\mathbb{C}}(\mathrm{d}_x f(h_0(y), y, 0))$.
2. **Uniform quadratic Taylor and reduced-field bounds (`Dynamics.exists_uniform_firstOrder_sq_bound_of_isCompact`, `Dynamics.exists_firstOrder_sq_bound_at`, `Dynamics.isBigO_sub_firstOrder_sq`, `Dynamics.exists_uniform_reducedField_bound_of_isCompact`)**: uniform $O(\epsilon^2)$ Taylor remainder estimates on compact subsets $K_s \subseteq V_s$, pointwise `Asymptotics.IsBigO` as $\epsilon \to 0$, and uniform $O(|\epsilon|)$ bounds on $g(h(y, \epsilon), y, \epsilon) - g(h_0(y), y, 0)$.
3. **Uniform linear contraction tracking (`Dynamics.norm_sub_linearDecay_le_of_perturbation`)**: Grönwall tracking bound $\|z(t) - (z^* + e^{-\lambda t}(z(0) - z^*))\| \le \frac{M}{\lambda}(1 - e^{-\lambda t}) \le \frac{M}{\lambda}$ for forced linear decay $\dot z = -\lambda(z - z^*) + r(t)$ with $\|r(t)\| \le M$.

**Main declarations**

- `Dynamics.deriv_eps_zero_of_invarianceResidualPDE`: first-order $\epsilon$-derivative identity from `Dynamics.invarianceResidualPDE`.
- `Dynamics.eq_of_firstOrderInvariance_of_zero_notMem_spectrum`: uniqueness of $\partial_\epsilon h(y, 0)$ when $0 \notin \sigma_{\mathbb{C}}(\mathrm{d}_x f(h_0(y), y, 0))$.
- `Dynamics.exists_uniform_firstOrder_sq_bound_of_isCompact`, `Dynamics.exists_firstOrder_sq_bound_at`, `Dynamics.isBigO_sub_firstOrder_sq`: compact and pointwise $O(\epsilon^2)$ Taylor expansions.
- `Dynamics.exists_uniform_reducedField_bound_of_isCompact`: compact $O(|\epsilon|)$ reduced vector-field approximation bound.
- `Dynamics.norm_sub_linearDecay_le_of_perturbation`: uniform-in-time Grönwall tracking under linear contraction.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Kevorkian & Cole 1996](https://doi.org/10.1007/978-1-4612-3968-0), *Multiple Scale and Singular Perturbation Methods*; [Kokotović, Khalil & O'Reilly 1999](https://doi.org/10.1137/1.9781611971118), *Singular Perturbation Methods in Control: Analysis and Design*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*


### Singular Perturbation Vector Fields, Fast Normal Hyperbolicity, and Persistence Predicates

`PaperLib.Dynamics.SingularPerturbation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/Basic.lean) · 39 public theorems · 14 definitions · 898 lines

Flags: 1 formalization caveat

Foundational definitions and spectral characterizations for finite-dimensional slow-fast systems $\epsilon \dot x = f(x, y, \epsilon)$, $\dot y = g(x, y, \epsilon)$ on $E_f \times E_s$:

1. **Vector fields, partial graphs, and invariance residual (`Dynamics.slowFastRescale`, `Dynamics.slowFastField`, `Dynamics.partialGraphSet`, `Dynamics.invarianceResidualPDE`)**: time-rescaled fast vector field $(f(x, y, \epsilon), \epsilon g(x, y, \epsilon))$, slow-time vector field $(\epsilon^{-1} f(x, y, \epsilon), g(x, y, \epsilon))$, open-domain graphs $\Gamma_V(h)$, and the tangency PDE residual $\epsilon\,\mathrm{d}_y h(y, \epsilon)[g(h(y, \epsilon), y, \epsilon)] - f(h(y, \epsilon), y, \epsilon)$.
2. **Critical manifolds and fast hyperbolicity types (`Dynamics.IsSlowFastCriticalManifold`, `Dynamics.IsNormallyHyperbolicFast`, `Dynamics.IsAttractingSlowFastCritical`, `Dynamics.IsRepellingSlowFastCritical`, `Dynamics.IsSaddleSlowFastCritical`)**: spectral classification via `Dynamics.complexifiedSpectrum` of the fast linearization $\mathrm{d}_x f(h_0(y), y, 0)$, together with complexified spectrum lemmas for eigenvectors, diagonal bases, and rank-one operators $\varphi \otimes v$, plus complementary continuous linear projections `Dynamics.projOfIsCompl`.
3. **Persistence, contraction, and foliation predicates (`Dynamics.IsPersistingSlowManifold`, `Dynamics.HasFastAttractingDecay`, `Dynamics.HasFastRepellingDecay`, `Dynamics.HasLocalInvariantFoliations`)**: reusable predicates formalizing $C^{r+1}$ persisting slow manifolds, uniform fast-time forward/backward exponential contraction, and local $C^{r+1}$ center-stable and center-unstable invariant foliations around compact base sets.

**Main declarations**

- `Dynamics.slowFastRescale`, `Dynamics.slowFastField`, `Dynamics.partialGraphSet`, `Dynamics.invarianceResidualPDE`: fast/slow vector fields, partial graphs, and invariance PDE residual.
- `Dynamics.IsSlowFastCriticalManifold`, `Dynamics.IsNormallyHyperbolicFast`, `Dynamics.IsAttractingSlowFastCritical`, `Dynamics.IsRepellingSlowFastCritical`, `Dynamics.IsSaddleSlowFastCritical`, `Dynamics.IsAttractingSlowFastCritical.isNormallyHyperbolicFast`, `Dynamics.IsRepellingSlowFastCritical.isNormallyHyperbolicFast`: fast-critical hyperbolicity predicates.
- `Dynamics.eq_coe_of_mem_complexifiedSpectrum_smul_id`, `Dynamics.mem_complexifiedSpectrum_of_smul`, `Dynamics.mem_complexifiedSpectrum_iff_of_basis_diagonal`, `Dynamics.apply_coe_mem_complexifiedSpectrum_smulRight`, `Dynamics.eq_zero_or_eq_coe_of_mem_complexifiedSpectrum_smulRight`, `Dynamics.mem_complexifiedSpectrum_smulRight_iff`, `Dynamics.projOfIsCompl`: scalar, diagonal, and rank-one complexified operator spectra and complementary projections.
- `Dynamics.IsPersistingSlowManifold`, `Dynamics.HasFastAttractingDecay`, `Dynamics.HasFastRepellingDecay`, `Dynamics.HasLocalInvariantFoliations`: Fenichel persistence, contraction, and local invariant foliation predicates.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*


### Singular Perturbation Time Rescaling, Partial-Graph Topology, and $C^k$ Submanifold Charts

`PaperLib.Dynamics.SingularPerturbation.Charts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/Charts.lean) · 13 public theorems · 3 definitions · 368 lines

Time-rescaling equivalences, partial-graph homeomorphisms and topological invariants, $C^k$ submanifold charts, tangency PDE characterizations of $C^k$-invariance, and reduced-solution lifting for slow-fast systems on $E_f \times E_s$:

1. **Time-rescaling equivalence (`Dynamics.hasDerivAt_slowFastField_iff_slowFastRescale`)**: exact equivalence between slow-time solutions of `Dynamics.slowFastField` and fast-time solutions of `Dynamics.slowFastRescale` under $t = \epsilon \tau$ ($\epsilon \neq 0$).
2. **Partial-graph topology (`Dynamics.partialGraphHomeomorph`, `Dynamics.partialGraphHomeomorphBetween`, `Dynamics.isCompact_partialGraphSet`, `Dynamics.isSimplyConnected_partialGraphSet_iff`)**: homeomorphism of $\Gamma_V(h)$ with its base $V$, preservation of compactness and simple connectedness, and homeomorphism between partial graphs over a common base.
3. **$C^k$ partial-graph submanifold charts and invariance PDEs (`Dynamics.partialGraphSubmanifoldChart`, `Dynamics.isCkSubmanifold_partialGraphSet`, `Dynamics.mem_geomTangentSubspace_partialGraphSet_iff`, `Dynamics.isCkInvariantSubmanifold_partialGraphSet_iff`, `Dynamics.isCkInvariantSubmanifold_slowFastField_iff`, `Dynamics.isCkInvariantSubmanifold_slowFastRescale_iff`)**: explicit $C^k$ charts for partial graphs over finite-dimensional slow spaces $E_s$, tangent-graph identification, and equivalence between $C^k$-invariance and `Dynamics.invarianceResidualPDE`.
4. **Reduced-solution lifting (`Dynamics.hasDerivAt_lift_of_invarianceResidualPDE`)**: lifting any reduced slow-time trajectory onto an exact full-system trajectory on $\Gamma_{V_s}(h(\cdot, \epsilon))$.

**Main declarations**

- `Dynamics.hasDerivAt_slowFastField_iff_slowFastRescale`: exact slow/fast time-rescaling equivalence.
- `Dynamics.partialGraphHomeomorph`, `Dynamics.partialGraphHomeomorphBetween`, `Dynamics.isCompact_partialGraphSet`, `Dynamics.isSimplyConnected_partialGraphSet_iff`: topological properties of partial graphs.
- `Dynamics.partialGraphSubmanifoldChart`, `Dynamics.isCkSubmanifold_partialGraphSet`, `Dynamics.mem_geomTangentSubspace_partialGraphSet_iff`, `Dynamics.isCkInvariantSubmanifold_partialGraphSet_iff`, `Dynamics.isCkInvariantSubmanifold_slowFastField_iff`, `Dynamics.isCkInvariantSubmanifold_slowFastRescale_iff`, `Dynamics.hasDerivAt_lift_of_invarianceResidualPDE`: $C^k$ submanifold charts, invariance PDE equivalences, and reduced-solution lifting.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*


### Slow-Fast ODE Systems, Critical Manifolds, Normal Hyperbolicity, and Local Invariance

`PaperLib.Dynamics.SingularPerturbation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/Defs.lean) · 35 public theorems · 9 definitions · 613 lines

General definitions and foundational bridges for singularly perturbed slow-fast ordinary differential equations on real normed vector spaces:

1. **Graph and critical manifolds (`Dynamics.graphManifold`, `Dynamics.IsCriticalManifold`)**: the graph `{(h y, y) | y : U} ⊆ V × U` of a map `h : U → V`, and critical manifolds `M₀ ⊆ V × U` on which the fast vector field `f : V × U → V` vanishes identically.
2. **Normal hyperbolicity (`Dynamics.IsNormallyHyperbolicGraph`, `Dynamics.isNormallyHyperbolicGraph_of_scalar_ne_zero`)**: normal hyperbolicity of a critical graph `h₀ : U → V` on `S ⊆ U` requiring `f (h₀ y, y) = 0` and absence of purely imaginary points (`μ.re ≠ 0` on `Dynamics.complexifiedSpectrum`, the algebraic spectrum of the complexified linear map, matching the classical operator spectrum in finite dimensions) for the transverse Fréchet linearization `D_x f(h₀ y, y)`, together with a scalar-fast equivalence and nonzero-derivative bridge for `V = ℝ`.
3. **Local invariance (`Dynamics.IsLocallyInvariantFor`, `Dynamics.isLocallyInvariantFor_of_global`)**: forward and backward local invariance of a set `M ⊆ E` relative to an open neighborhood `V ⊇ M`, formulated along global integral curves (`γ : ℝ → E` satisfying `HasDerivAt γ (F (γ t)) t`), together with the bridge from global invariance.
4. **Fast-time, slow-time, layer, and reduced problems (`Dynamics.fastTimeField`, `Dynamics.IsFastTimeSol`, `Dynamics.IsSlowTimeSol`, `Dynamics.IsLayerSol`, `Dynamics.IsReducedSol`, `Dynamics.isSlowTimeSol_iff_isFastTimeSol`)**: coupled slow-fast ODE solutions in fast (`η`) and slow (`ζ = ε * η`) time variables, singular-limit layer and reduced solutions (`ε = 0`), and the exact time-rescaling equivalence for `ε ≠ 0`.
5. **Illustrative examples**: curved hyperbolic critical parabola vs degenerate non-hyperbolic quadratic critical parabola on `ℝ × ℝ`, locally invariant vs non-locally-invariant manifolds, and an explicit rescaled slow-fast exponential-drift solution pair.

**Main declarations**

- `Dynamics.graphManifold`, `Dynamics.IsCriticalManifold`, `Dynamics.IsNormallyHyperbolicGraph`, `Dynamics.isNormallyHyperbolicGraph_of_scalar_ne_zero`, `Dynamics.isNormallyHyperbolicGraph_scalar_iff`.
- `Dynamics.IsLocallyInvariantFor`, `Dynamics.isLocallyInvariantFor_of_global`.
- `Dynamics.fastTimeField`, `Dynamics.IsFastTimeSol`, `Dynamics.IsSlowTimeSol`, `Dynamics.IsLayerSol`, `Dynamics.IsReducedSol`, `Dynamics.isSlowTimeSol_iff_isFastTimeSol`, `Dynamics.isFastTimeSol_iff_isSlowTimeSol`.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Kokotović, Khalil & O'Reilly 1999](https://doi.org/10.1137/1.9781611971118), *Singular Perturbation Methods in Control: Analysis and Design*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*


### Compact-Perturbation Derivative Bounds and Exponentially Weighted Superposition Smoothness

`PaperLib.Dynamics.SingularPerturbation.ExpWeightedSuperposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/ExpWeightedSuperposition.lean) · 13 public theorems · 8 definitions · 1,419 lines

Global boundedness and Heine--Cantor uniform continuity of iterated Fréchet derivatives for $C^m$ maps on finite-dimensional normed spaces vanishing outside a ball, together with higher-order $C^m$ Fréchet smoothness of the two-sided exponentially weighted Nemytskii superposition map and its partial multiplication operator across strictly nested `Dynamics.ExpWeightedMap` spaces.

**Main declarations**

- `Dynamics.iteratedFDeriv_bdd_and_uniformContinuous_of_eq_zero_outside_ball`, `Dynamics.fderiv_bdd_and_uniformContinuous_of_eq_zero_outside_ball`: global boundedness and uniform continuity of `iteratedFDeriv ℝ k F` (`k ≤ m`) and `fderiv ℝ F` (`1 ≤ m`) for $C^m$ maps vanishing outside a ball on a finite-dimensional normed space.
- `Dynamics.exists_linearGrowth_of_contDiff_one_bdd`, `Dynamics.nemytskiiExpWeighted`, `Dynamics.continuous_nemytskiiExpWeighted`: two-sided exponentially weighted superposition map `(p, γ) ↦ (t ↦ F (p, γ t))` and its $C^0$ continuity for `0 ≤ η_x < η'`.
- `Dynamics.expWeightedMultCLM`, `Dynamics.hasFDerivAt_expWeightedSuperposition`, `Dynamics.contDiff_expWeightedSuperposition_of_pos`, `Dynamics.contDiff_expWeightedSuperposition`, `Dynamics.contDiff_expWeightedMultCLM`: partial `X`-derivative multiplication operator, first Fréchet derivative, $C^m$ superposition smoothness for `(m : ℝ) * η_x < η'`, and companion $C^{m-1}$ operator-valued smoothness for `((m - 1 : ℕ) : ℝ) * η_x + η < η'`.
- `Dynamics.exists_nontrivial_contDiff_expWeightedSuperposition_witness`, `Dynamics.not_differentiableAt_sameWeight_superposition_of_nontrivial`: positive and hypothesis-sharpness `[Nontrivial]` witnesses under standard Lean axioms.

**Sources**: [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Vanderbauwhede & van Gils 1987](https://doi.org/10.1016/0022-1236(87)90086-3), *Center manifolds and contractions on a scale of Banach spaces*


### Fast-Attracting and Fast-Repelling Exponential Decay Along Persisting Slow Manifolds

`PaperLib.Dynamics.SingularPerturbation.FastBranchDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/FastBranchDecay.lean) · 4 public theorems · 0 definitions · 974 lines

Exponential transverse contraction and backward-time expansion along persisting Fenichel slow manifolds on finite-dimensional slow-fast phase spaces $E_f \times E_s$:

1. **Uniform boundary-regular spatial derivative bounds (`Dynamics.exists_fderiv_bound_of_contDiffOn_open_superset`)**: uniform $C^1$ bounds $\|\mathrm{d}_y h(y, \epsilon)\| \le C_1$ on $V_s \times B(0, \epsilon')$ whenever $h$ is $C^1$ on an open superset $W_s \times B(0, \epsilon_0)$ of $\overline{V_s} \times \{0\}$.
2. **Fast-attracting and fast-repelling exponential decay (`Dynamics.exists_hasFastAttractingAndRepellingDecay_of_isPersistingSlowManifold`, `Dynamics.exists_hasFastAttractingAndRepellingDecay_of_contDiffOn_superset`)**: finite-step frozen-base Duhamel--Gr\"onwall contraction and time-reversal duality $(-f, -g)$ on $s \mapsto T - s$ establishing `Dynamics.HasFastAttractingDecay` on fast-attracting critical manifolds and `Dynamics.HasFastRepellingDecay` on fast-repelling critical manifolds.
3. **Domain-authentic `[Nontrivial]` separation witness (`Dynamics.exists_nontrivial_fastAttractingDecay_and_not_repelling`)**: concrete slow-fast system on any nontrivial finite-dimensional fiber $E_f$ satisfying `Dynamics.HasFastAttractingDecay` while refuting `Dynamics.HasFastRepellingDecay`.

**Main declarations**

- `Dynamics.exists_fderiv_bound_of_contDiffOn_open_superset`.
- `Dynamics.exists_hasFastAttractingAndRepellingDecay_of_isPersistingSlowManifold`.
- `Dynamics.exists_hasFastAttractingAndRepellingDecay_of_contDiffOn_superset`.
- `Dynamics.exists_nontrivial_fastAttractingDecay_and_not_repelling`.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Kokotović, Khalil & O'Reilly 1999](https://doi.org/10.1137/1.9781611971118), *Singular Perturbation Methods in Control: Analysis and Design*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*


### Second Resolvent Identity, Green Operator Smoothness, and Affine Scale Bootstrap

`PaperLib.Dynamics.SingularPerturbation.GreenResolventSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/GreenResolventSmooth.lean) · 10 public theorems · 1 definitions · 1,379 lines

Smooth parameter dependence of nonautonomous hyperbolic Green's operators across two-sided exponentially weighted Banach curve spaces `Dynamics.ExpWeightedMap`, together with affine variational scale fixed-point regularity for Fenichel geometric singular perturbation theory:

1. **Weighted operator multiplication and second resolvent identity (`Dynamics.expWeightedApplyCLM`, `Dynamics.greenSecondResolvent_sub_eq`)**: continuous bilinear pointwise application across `η₁ + η₂ ≤ η'` and the nonautonomous second resolvent identity `G₂ ∘ castLE - castLE ∘ G₁ = G₂ ∘ mult(A₂ - A₁) ∘ G₁`.
2. **Lipschitz, Fréchet, and higher-order $C^k$ regularity of slowly-varying Green's operators (`Dynamics.norm_greenCast_sub_le`, `Dynamics.hasFDerivAt_greenCastCLM`, `Dynamics.contDiff_greenCastCLM`)**: operator-valued smoothness of `p ↦ (castLE h₁₂).comp (G_op p η₁ h₁)` up to order `k ≤ m` whenever `η₁ + 4 ^ (k + 1) * η_u ≤ η₂` along a $C^k$ slow curve family `u : P → ExpWeightedMap η_u Es`.
3. **Affine Banach-ladder smooth fixed-point bootstrap (`Dynamics.continuous_affineTwoStepFixedPoint`, `Dynamics.contDiff_affineRungFixedPoint`)**: continuity (`k = 0`) and $C^k$ (`1 ≤ k`) smoothness of fixed points of parameterized affine contractions `W ↦ B p + (A p).comp W` on operator ladders `P →L[ℝ] Y i`.
4. **Domain-authentic `[Nontrivial]` witnesses (`Dynamics.exists_nontrivial_contDiff_greenCastCLM_witness`, `Dynamics.not_continuousAt_sameWeight_greenCLM_of_nontrivial`)**: positive $C^m$ resolvent derivative witness and sharpness of weight shift (`η₁ < η₂`) when `η_u > 0`.

**Main declarations**

- `Dynamics.expWeightedApplyCLM`, `Dynamics.expWeightedApplyCLM_apply`, `Dynamics.norm_expWeightedApplyCLM_le`, `Dynamics.greenSecondResolvent_sub_eq`.
- `Dynamics.norm_greenCast_sub_le`, `Dynamics.hasFDerivAt_greenCastCLM`, `Dynamics.contDiff_greenCastCLM`.
- `Dynamics.continuous_affineTwoStepFixedPoint`, `Dynamics.contDiff_affineRungFixedPoint`.
- `Dynamics.exists_nontrivial_contDiff_greenCastCLM_witness`, `Dynamics.not_continuousAt_sameWeight_greenCLM_of_nontrivial`.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Sakamoto 1990](https://doi.org/10.1017/s0308210500031371), *Invariant manifolds in singular perturbation problems for ordinary differential equations*; [Vanderbauwhede & van Gils 1987](https://doi.org/10.1016/0022-1236(87)90086-3), *Center manifolds and contractions on a scale of Banach spaces*


### Forward Half-Line Weighted Contraction and $C^m$ Invariant Trajectory Families

`PaperLib.Dynamics.SingularPerturbation.HalfLineContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/HalfLineContraction.lean) · 3 public theorems · 12 definitions · 1,195 lines

Weighted forward half-line Banach-space contraction and two-scale $C^m$ regularity for semilinear differential equations $\dot z = A_0 z + N(z)$ on a finite-dimensional real normed space $Z$ whose linear part $A_0$ admits a commuting projection $P_Z$ with bounded forward semigroup on $\mathrm{ran}(P_Z)$ and backward exponential decay on $\mathrm{ran}(I - P_Z)$.

**Main declarations**

- `Dynamics.exists_halfLine_invariant_trajectory_family`: given $(A_0, P_Z, K_0, \alpha_0)$ with $K_0 \ge 1$, $\alpha_0 > 0$, $m \ge 1$, and $\theta \in (0, 1/4]$, there exists a derivative threshold $L_{\max} > 0$ such that every compactly supported $C^m$ nonlinearity $N \colon Z \to Z$ with $\sup_z \|DN(z)\| \le L_{\max}$ admits a forward half-line trajectory family $\gamma \colon Z \to \mathbb{R} \to Z$ whose initial-value map $\xi \mapsto \gamma_\xi(0)$ is globally $C^m$, projects via $P_Z(\gamma_\xi(0)) = P_Z\xi$, satisfies the Lipschitz graph estimate $\|(\gamma_{\xi_1}(0) - P_Z\xi_1) - (\gamma_{\xi_2}(0) - P_Z\xi_2)\| \le 2 K_0 \theta \|\xi_1 - \xi_2\|$, preserves kernels of commuting endomorphisms, solves $\dot\gamma_\xi = A_0 \gamma_\xi + N(\gamma_\xi)$ on $[0, \infty)$, and satisfies $\gamma_\xi(\tau) = \gamma_{\gamma_\xi(\tau)}(0)$ for all $\tau \ge 0$.
- `Dynamics.exists_nontrivial_halfLine_invariant_family`, `Dynamics.not_exists_bounded_halfLine_expanding_family`: positive and negative `[Nontrivial]` witnesses on finite-dimensional real normed spaces.

**Sources**: [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Vanderbauwhede & van Gils 1987](https://doi.org/10.1016/0022-1236(87)90086-3), *Center manifolds and contractions on a scale of Banach spaces*


### Weighted Half-Line Green Kernels and Fast Spectral Decay Bounds

`PaperLib.Dynamics.SingularPerturbation.HalfLineGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/HalfLineGreen.lean) · 34 public theorems · 6 definitions · 1,393 lines

Banach-space building blocks on `ℝ≥0 →ᵇ X` and finite-dimensional spectral semigroup estimates for forward half-line invariant manifolds and singular-perturbation foliations: exponential weight-shift contractions, bilinear pointwise continuous-linear-map evaluation, $C^k$ regularity of compactly supported weighted superposition operators, shifted half-line homogeneous and Lyapunov--Perron Green operators, spectral intertwining vanishing, subspace Duhamel--Grönwall bounds, and uniform fast exponential decay over compact slow base sets.

**Main declarations**

- `Dynamics.decayShiftCLM`, `Dynamics.bcfApplyCLM`: weight-shift contraction $(S_\nu u)(t) = e^{-\nu t} u(t)$ and bilinear evaluation $(\Phi, w) \mapsto (t \mapsto \Phi(t)(w(t)))$ on `ℝ≥0 →ᵇ ·`.
- `Dynamics.compWeighted`, `Dynamics.continuous_compWeighted`, `Dynamics.hasFDerivAt_compWeighted`, `Dynamics.contDiff_compWeighted`: weighted superposition $u \mapsto (t \mapsto e^{-\delta t} g(e^{\eta t} u(t)))$ for compactly supported $g$ and its $C^k$ smoothness when $(k + 1)\eta < \delta$.
- `Dynamics.shiftLinearGen`, `Dynamics.halfHomCLM`, `Dynamics.halfGreenCLM`: shifted linear generator $A_0 - \eta I$ and the associated bounded half-line homogeneous and Lyapunov--Perron Green continuous linear maps with scale-shift intertwining identities.
- `Dynamics.eq_zero_of_intertwining_spectral`, `Dynamics.norm_le_mul_exp_on_subspace`, `Dynamics.exists_uniform_fast_decay_pair`: spectral Sylvester-intertwining vanishing, subspace exponential Grönwall bound, and uniform fast exponential contraction over compact $K_s$.
- `Dynamics.exists_nontrivial_halfHomCLM`, `Dynamics.not_exists_uniform_forward_bound_id_smul`: positive and negative `[Nontrivial]` witnesses.

**Sources**: [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Vanderbauwhede & van Gils 1987](https://doi.org/10.1016/0022-1236(87)90086-3), *Center manifolds and contractions on a scale of Banach spaces*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*


### Local Invariant Center-Stable and Center-Unstable Foliations for Persisting Slow Manifolds

`PaperLib.Dynamics.SingularPerturbation.LocalInvariantFoliations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/LocalInvariantFoliations.lean) · 3 public theorems · 0 definitions · 1,433 lines

Construction of local $C^{r+1}$ center-stable and center-unstable invariant foliation graphs $\sigma_s, \sigma_u$ (`Dynamics.HasLocalInvariantFoliations`) around a $C^{r+2}$ persisting slow manifold $x = h(y, \epsilon)$ of a finite-dimensional normally hyperbolic slow-fast system $\epsilon \dot x = f(x, y, \epsilon)$, $\dot y = g(x, y, \epsilon)$ ($r \ge 1$).

**Main declarations**

- `Dynamics.exists_hasLocalInvariantFoliations_of_contDiff_succ`: given $r \ge 1$, $C^{r+2}$ data $(f, g, h_0)$ with fast normal hyperbolicity over $U_s$, a compact subset $K_s \subseteq U_s$, and a persisting slow manifold $h$ of class $C^{r+2}$ on $V_s \times B(0, \epsilon_0)$, there exist uniform constants $\mu > 0$ and $C_{\mathrm{attr}} \ge 1$ witnessing `Dynamics.HasLocalInvariantFoliations f g Uf Vs Ks h0 h r ε₀ μ Cattr`.
- `Dynamics.exists_nontrivial_hasLocalInvariantFoliations`, `Dynamics.not_hasLocalInvariantFoliations_gt_one`: positive and negative `[Nontrivial]` witnesses establishing existence and sharp spectral decay rate $\mu \le 1$ on $\dot x = -x$.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*; [Sakamoto 1990](https://doi.org/10.1017/s0308210500031371), *Invariant manifolds in singular perturbation problems for ordinary differential equations*


### Parameter-Lipschitz Sensitivity for Normally Hyperbolic Slow Manifolds

`PaperLib.Dynamics.SingularPerturbation.ParameterDependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/ParameterDependence.lean) · 3 public theorems · 0 definitions · 996 lines

This module proves uniform $O(\varepsilon)$ parameter-Lipschitz sensitivity for the invariant slow manifold `Dynamics.slowManifoldGraph` and uniform $O(\varepsilon^2)$ parameter-Lipschitz sensitivity for the first-order asymptotic remainder `Dynamics.slowManifoldRemainder` across systems $(\lambda_1, F_1, G_1)$ and $(\lambda_2, F_2, G_2)$ with uniform contraction rate lower bound $\lambda_0 \le \lambda_1, \lambda_2$ and uniform smallness $4\varepsilon (L_F + L_G) \le \lambda_0$.

**Main declarations**

- `Dynamics.abs_slowManifoldGraph_sub_slowManifoldGraph_le`: uniform $O(\varepsilon)$ sensitivity bound $|h_1(u) - h_2(u)| \le (2(M_G + \lambda_0)/\lambda_0^2)\,\varepsilon\,(d_\lambda + d_F + d_G)$.
- `Dynamics.abs_slowManifoldRemainder_sub_slowManifoldRemainder_le`: uniform $O(\varepsilon^2)$ sensitivity bound $|r_1(u) - r_2(u)| \le C'_{\mathrm{par}}\,\varepsilon^2\,(d_\lambda + d_F + d_G + d_{GL})$ assuming `LipschitzWith d_GL (fun p ↦ G₁ p - G₂ p)`.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Kokotović, Khalil & O'Reilly 1999](https://doi.org/10.1137/1.9781611971118), *Singular Perturbation Methods in Control: Analysis and Design*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*


### Fenichel Geometric Singular Perturbation Persistence and Invariant Foliations

`PaperLib.Dynamics.SingularPerturbation.Persistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/Persistence.lean) · 6 public theorems · 0 definitions · 384 lines

Canonical finite-dimensional Fenichel Geometric Singular Perturbation Theory persistence theorem for $\epsilon \dot x = f(x, y, \epsilon)$, $\dot y = g(x, y, \epsilon)$ on $(U_f \times U_s) \times I$ together with its five standard consequences:

1. **Canonical persistence pillar (`Dynamics.fenichel_slowManifold_persistence`)**: given $r \ge 1$, $C^{r+2}$ maps $(f, g, h_0)$, a compact subset $K_s \subseteq U_s$, and fast normal hyperbolicity along $x = h_0(y)$ over $U_s$, yields a $C^{r+1}$ persisting slow manifold `Dynamics.IsPersistingSlowManifold`, uniform fast-time exponential contraction/expansion (`Dynamics.HasFastAttractingDecay`, `Dynamics.HasFastRepellingDecay`), and local $C^{r+1}$ center-stable and center-unstable invariant foliations (`Dynamics.HasLocalInvariantFoliations`).
2. **Standard specializations**:
- `Dynamics.fenichel_slowManifold_taylor`: combines Fenichel persistence with first-order PDE uniqueness and compact Taylor/reduced-field bounds from `PaperLib.Dynamics.SingularPerturbation.Asymptotics`.
- `Dynamics.fenichel_slowManifold_attracting`: attracting critical manifold specialization.
- `Dynamics.fenichel_slowManifold_repelling`: repelling critical manifold specialization.
- `Dynamics.fenichel_slowManifold_saddle`: local stable and unstable invariant manifold graphs $\sigma_s, \sigma_u$ for saddle and general normally hyperbolic critical manifolds.
- `Dynamics.fenichel_isCkInvariantSubmanifold_partialGraphSet`: bridges $h(\cdot, \epsilon)$ to `Dynamics.IsCkSubmanifold` and `Dynamics.IsCkInvariantSubmanifold` for both `Dynamics.slowFastRescale` and `Dynamics.slowFastField` ($\epsilon \ne 0$).

**Main declarations**

- `Dynamics.fenichel_slowManifold_persistence`: canonical Fenichel GSPT persistence theorem.
- `Dynamics.fenichel_slowManifold_taylor`: uniform $O(\epsilon^2)$ graph expansion and $O(|\epsilon|)$ reduced-field approximation corollary.
- `Dynamics.fenichel_slowManifold_attracting`: fast-attracting persistence and exponential decay corollary.
- `Dynamics.fenichel_slowManifold_repelling`: fast-repelling persistence and backward-decay corollary.
- `Dynamics.fenichel_slowManifold_saddle`: local $C^{r+1}$ stable/unstable manifold graph and $O(|\epsilon|)$ tangent-alignment corollary.
- `Dynamics.fenichel_isCkInvariantSubmanifold_partialGraphSet`: $C^{r+1}$-submanifold and invariance bridge for `Dynamics.partialGraphSet`.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Kokotović, Khalil & O'Reilly 1999](https://doi.org/10.1137/1.9781611971118), *Singular Perturbation Methods in Control: Analysis and Design*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Fenichel 1971](https://doi.org/10.1512/iumj.1972.21.21017), *Persistence and Smoothness of Invariant Manifolds for Flows*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*


### Vanderbauwhede--van Gils Scale-of-Banach-Spaces Smooth Fixed-Point Theory

`PaperLib.Dynamics.SingularPerturbation.ScaleBanachContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/ScaleBanachContraction.lean) · 6 public theorems · 4 definitions · 1,434 lines

Higher-order $C^m$ Fréchet smoothness of parameterized contractions on finite Banach ladders and continuous Banach scales following Vanderbauwhede and van Gils (1987, *J. Funct. Anal.* 72, 209--224), specialized to two-sided exponentially weighted curve spaces `Dynamics.ExpWeightedMap` for Fenichel geometric singular perturbation persistence and invariant manifold theory.

**Main declarations**

- `Dynamics.contDiff_rungFixedPoint`: Vanderbauwhede--van Gils $C^m$ (`1 ≤ m`) fixed-point theorem on a finite ladder of `4 * 2 ^ (m - 1)` Banach spaces with step-$C^m$ contractions and step-$C^{m-1}$ partial derivative operators.
- `Dynamics.contDiff_scaleFixedPoint`: continuous-interval Banach-scale $C^m$ fixed-point theorem on `Set.Icc η_min η_max` when `((m + 1 : ℝ)) ^ (3 * 2 ^ m) * η_min ≤ η_max`.
- `Dynamics.expWeightedScaleFixedPoint`, `Dynamics.expWeightedScaleFixedPoint_eq`, `Dynamics.contDiff_expWeightedFixedPoint`: ready-to-call $C^m$ smoothness of fixed points and time-`0` evaluations for `ExpWeightedMap` contractions `Φ η p γ = T_lin η p + K_lin η (nemytskiiExpWeighted F (p, γ))`.
- `Dynamics.exists_nontrivial_contDiff_expWeightedFixedPoint_witness`, `Dynamics.not_exists_fixedPoint_when_contraction_one_of_nontrivial`: positive and contraction-sharpness `[Nontrivial]` witnesses under standard Lean axioms.

**Sources**: [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Vanderbauwhede & van Gils 1987](https://doi.org/10.1016/0022-1236(87)90086-3), *Center manifolds and contractions on a scale of Banach spaces*


### Smooth Dependence of Coupled Slow-Fast Weighted Trajectories

`PaperLib.Dynamics.SingularPerturbation.SlowFlowSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/SlowFlowSmooth.lean) · 10 public theorems · 3 definitions · 1,445 lines

Zero-generator Duhamel slow integration (`Dynamics.zeroConstCLM`, `Dynamics.zeroDuhamelCLM`), $C^{m+1}$ scale-of-Banach-spaces smoothness (`Dynamics.contDiff_modifiedSlowFast_evalZero`), and `[Nontrivial]` witnesses (`Dynamics.exists_nontrivial_contDiff_modifiedSlowFast_witness`, `Dynamics.not_exists_expWeightedZero_of_const_drift_of_nontrivial`) (`\label{lem:sp-sfs-duhamel}`, `\label{thm:sp-sfs-bootstrap}`, `\label{prop:sp-sfs-witnesses}`).

**Public declarations** (extracted from source; the module docstring lists none)

`zeroConstCLM`, `zeroConstCLM_apply`, `norm_zeroConstCLM_apply_le`, `castLE_zeroConstCLM`, `zeroDuhamelCLM`, `norm_zeroDuhamelCLM_le`, `norm_zeroDuhamelCLM_apply_le`, `eq_zeroConst_add_zeroDuhamel_iff`, `castLE_zeroDuhamelCLM`, `contDiff_modifiedSlowFast_evalZero`, `exists_nontrivial_contDiff_modifiedSlowFast_witness`, `not_exists_expWeightedZero_of_const_drift_of_nontrivial`

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Sakamoto 1990](https://doi.org/10.1017/s0308210500031371), *Invariant manifolds in singular perturbation problems for ordinary differential equations*; [Vanderbauwhede & van Gils 1987](https://doi.org/10.1016/0022-1236(87)90086-3), *Center manifolds and contractions on a scale of Banach spaces*


### Normally Hyperbolic Slow Manifolds via the Lyapunov–Perron Contraction

`PaperLib.Dynamics.SingularPerturbation.SlowManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/SlowManifold.lean) · 27 public theorems · 7 definitions · 1,471 lines

This module constructs and analyzes the globally Lipschitz invariant slow manifold `Dynamics.slowManifoldGraph` for finite-dimensional and Banach-space slow-fast ODE systems with a scalar normally hyperbolic fast variable:

**Main declarations**

- `Dynamics.existsUnique_slowManifoldGraph_integral`, `Dynamics.slowManifoldGraph`, `Dynamics.lipschitzWith_slowGraphField`, `Dynamics.slowManifoldGraph_eq_integral`, `Dynamics.existsUnique_slowManifoldGraph`, `Dynamics.exists_slowManifoldGraph`.
- `Dynamics.norm_slowManifoldGraph_le`, `Dynamics.abs_slowManifoldGraph_le`, `Dynamics.lipschitzWith_slowManifoldGraph`, `Dynamics.abs_slowManifoldGraph_sub_le`.
- `Dynamics.hasDerivAt_slowManifoldGraph_comp`, `Dynamics.hasDerivAt_slowManifoldGraph_comp_slowTime_neg`, `Dynamics.hasDerivAt_slowManifoldGraph_comp_slowTime_pos`, `Dynamics.isLocallyInvariantFor_graphManifold_slowManifoldGraph`.
- `Dynamics.slowManifoldGraph_eq_zero_of_eq_zero`, `Dynamics.slowManifoldRemainder`, `Dynamics.abs_slowManifoldRemainder_le`, `Dynamics.abs_slowManifoldRemainder_le_mul_norm`.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Kokotović, Khalil & O'Reilly 1999](https://doi.org/10.1137/1.9781611971118), *Singular Perturbation Methods in Control: Analysis and Design*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*; [Sakamoto 1990](https://doi.org/10.1017/s0308210500031371), *Invariant manifolds in singular perturbation problems for ordinary differential equations*


### Fenichel Slow-Manifold Persistence and $C^{r+2}$ Regularity

`PaperLib.Dynamics.SingularPerturbation.SlowManifoldPersistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/SlowManifoldPersistence.lean) · 3 public theorems · 0 definitions · 1,449 lines

Core nonlinear existence, $C^{r+2}$ regularity, tangency PDE invariance, and $O(|\epsilon|)$ proximity for Fenichel geometric singular perturbation theory (`\label{thm:sp-smp-persistence}`, `\label{prop:sp-smp-witnesses}` in `SlowManifoldPersistence.tex`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isPersistingSlowManifold_and_contDiff_succ`, `exists_nontrivial_persistingSlowManifold_witness`, `not_exists_persistingSlowManifold_when_zero_spectrum_of_nontrivial`

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Wiggins 1994](https://doi.org/10.1007/978-1-4612-4312-0), *Normally Hyperbolic Invariant Manifolds in Dynamical Systems*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Fenichel 1971](https://doi.org/10.1512/iumj.1972.21.21017), *Persistence and Smoothness of Invariant Manifolds for Flows*; [Sakamoto 1990](https://doi.org/10.1017/s0308210500031371), *Invariant manifolds in singular perturbation problems for ordinary differential equations*


### Precompact Smooth Cutoffs and Slowly-Varying Hyperbolic Green's Operators

`PaperLib.Dynamics.SingularPerturbation.SlowlyVaryingDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/SlowlyVaryingDichotomy.lean) · 8 public theorems · 1 definitions · 1,252 lines

Analytic localization and nonautonomous linear dichotomy foundations for finite-dimensional Fenichel geometric singular perturbation theory on $E_f \times E_s$:

1. **Precompact smooth cutoffs, confinement, radial ball cutoffs, and $C^\infty$ approximation (`Dynamics.mem_of_hasDerivAt_tsupport_smul`, `Dynamics.exists_contDiff_top_ball_cutoff`, `Dynamics.exists_contDiff_top_approx_on_compact`, `Dynamics.exists_precompact_cutoff_and_smooth_approx`)**: nested precompact open neighborhoods $K_s \subseteq V_s \subseteq \overline{V_s} \subseteq W_s \subseteq \overline{W_s} \subseteq U_s$, uniform tubular inclusions into $U_f$, smooth plateau cutoffs $\chi_s \in C^\infty_c(E_s)$ with trajectory confinement inside $W_s$, smooth radial unit-ball cutoffs on $E_f$, and uniform $C^\infty_c(E_s, E_f)$ approximations of continuous critical manifolds on compact sets.
2. **Uniform hyperbolic dichotomy and slowly-varying Green's operators (`Dynamics.exists_hyperbolicDichotomy_of_complexifiedSpectrum_re_ne_zero`, `Dynamics.exists_slowlyVarying_expWeightedGreenCLM`, `Dynamics.castLE_eq_of_hasDerivAt_expWeighted`)**: frozen-time smooth partition of unity and Neumann series inversion yielding bounded two-sided Green's operators $G_u \in \mathcal{L}(C_\eta(\mathbb{R}, E_f))$ solving $z'(\tau) = L(u(\tau)) z(\tau) + \xi(\tau)$ uniquely across $0 \le \eta \le \alpha_0$ along any slowly-varying base curve $u \colon \mathbb{R} \to K_{\mathrm{base}}$ with $\|u'(\tau)\| \le c_{\mathrm{slow}}$.
3. **Domain-authentic `[Nontrivial]` witness (`Dynamics.exists_nontrivial_slowlyVarying_expWeightedGreenCLM`)**: concrete nonautonomous slowly-varying Green's operator on any nontrivial finite-dimensional fiber $E_f$ along an oscillatory slow curve.

**Main declarations**

- `Dynamics.mem_of_hasDerivAt_tsupport_smul`, `Dynamics.exists_contDiff_top_ball_cutoff`, `Dynamics.exists_contDiff_top_approx_on_compact`, `Dynamics.exists_precompact_cutoff_and_smooth_approx`.
- `Dynamics.exists_hyperbolicDichotomy_of_complexifiedSpectrum_re_ne_zero`, `Dynamics.exists_slowlyVarying_expWeightedGreenCLM`, `Dynamics.castLE_eq_of_hasDerivAt_expWeighted`.
- `Dynamics.exists_nontrivial_slowlyVarying_expWeightedGreenCLM`.

**Sources**: [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Sakamoto 1990](https://doi.org/10.1017/s0308210500031371), *Invariant manifolds in singular perturbation problems for ordinary differential equations*; [Palmer 1984](https://doi.org/10.1016/0022-0396(84)90082-2), *Exponential dichotomies and transversal homoclinic points*


### Singular Perturbation Base-Case Witnesses and Hypothesis-Sharpness Counterexamples

`PaperLib.Dynamics.SingularPerturbation.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SingularPerturbation/Witnesses.lean) · 5 public theorems · 0 definitions · 281 lines

Unmarked positive base cases and hypothesis-sharpness counterexamples proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) accompanying `PaperLib.Dynamics.SingularPerturbation.Basic`, `PaperLib.Dynamics.SingularPerturbation.Asymptotics`, and `PaperLib.Dynamics.SingularPerturbation.Persistence`:

1. **Positive base case 1 (`Dynamics.linearFastCoupling_exact_invariance`)**: the coupled linear slow-fast system $\epsilon \dot x = -x + \epsilon y$, $\dot y = -y$ satisfies `Dynamics.IsAttractingSlowFastCritical` along $h_0(y) = 0$ and admits the exact analytic slow manifold $h(y, \epsilon) = \frac{\epsilon}{1 - \epsilon} y$ solving `Dynamics.invarianceResidualPDE` identically on $\mathbb{R} \times B(0, \frac{1}{2})$, with first-order term $h_1(y) = y$ and quadratic remainder bound $2 |y| \epsilon^2$.
2. **Positive base case 2 (`Dynamics.linearSlowTracking_forced_witness`)**: explicit forced contracting trajectory $z(t) = z^* + e^{-\lambda t}(z_0 - z^*) + \frac{\epsilon}{\lambda}(1 - e^{-\lambda t})$ with constant forcing $r(t) = \epsilon$ on $[0, T]$, verifying uniform-in-time $\frac{|\epsilon|}{\lambda}$ tracking via `Dynamics.norm_sub_linearDecay_le_of_perturbation`.
3. **Sharpness counterexample 1 (`Dynamics.not_exists_perturbedSlowManifold_without_hyperbolicity`)**: dropping normal hyperbolicity for $\epsilon \dot x = \epsilon$, $\dot y = 0$ (which satisfies `Dynamics.IsSlowFastCriticalManifold` along $h_0(y) = 0$ with zero fast eigenvalue $0 \in \sigma_{\mathbb{C}}$) destroys persistence of any invariant graph $h(y, \epsilon)$ over any neighborhood of $0$.
4. **Sharpness counterexample 2 (`Dynamics.not_contracting_of_repelling_critical`)**: weakening `Dynamics.IsAttractingSlowFastCritical` to `Dynamics.IsRepellingSlowFastCritical` ($\epsilon \dot x = x$, $\dot y = 0$, $h_0 = 0$) violates uniform forward contraction on arbitrary-horizon trajectories remaining inside $\|x(\tau)\| \le \delta$.

**Main declarations**

- `Dynamics.linearFastCoupling_isAttractingSlowFastCritical`: fast attraction for $(-x + \epsilon y, -\epsilon y)$.
- `Dynamics.linearFastCoupling_exact_invariance`: exact `Dynamics.invarianceResidualPDE`, first-order derivative match, and uniform $O(\epsilon^2)$ Taylor bound on $B(0, \frac{1}{2})$.
- `Dynamics.linearSlowTracking_forced_witness`: uniform $O(|\epsilon|/\lambda)$ forced contraction tracking witness.
- `Dynamics.not_exists_perturbedSlowManifold_without_hyperbolicity`: non-hyperbolic drift obstruction to Fenichel persistence.
- `Dynamics.not_contracting_of_repelling_critical`: failure of uniform forward contraction for fast-repelling critical manifolds.

**Sources**: [Kuehn 2015](https://doi.org/10.1007/978-3-319-12316-5), *Multiple Time Scale Dynamics*; [Kevorkian & Cole 1996](https://doi.org/10.1007/978-1-4612-3968-0), *Multiple Scale and Singular Perturbation Methods*; [Fenichel 1979](https://doi.org/10.1016/0022-0396(79)90152-9), *Geometric singular perturbation theory for ordinary differential equations*; [Jones 1995](https://doi.org/10.1007/bfb0095239), *Geometric singular perturbation theory*


