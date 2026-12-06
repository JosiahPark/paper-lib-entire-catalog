# Transient Center

Area `PaperLib.Dynamics.TransientCenter` of DeepMind's PaperLib: 8 modules, 226 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 61 | Continuous-Time Transient Centers: Basic Definitions and API |
| `EscapeCriteria` | 12 | Finite-Time Escape Criteria for Continuous-Time Transient Centers |
| `HyperbolicTransfer` | 15 | Hyperbolic Equilibrium Transfer of Transient Centers |
| `LocalEscapeCriteria` | 17 | Finite-Time Escape Criteria and Transport Estimates for Maximal Local Flows |
| `LocalFlow` | 40 | Canonical Open-Domain Maximal Local Flow |
| `LocalHyperbolicTransfer` | 6 | Local-Flow Hyperbolic Equilibrium Transfer of Transient Centers |
| `LocalStructure` | 58 | Local-Flow Exit Times, Hitting Times, and Transient-Center Structure |
| `Structure` | 17 | Continuous-Time Transient Centers: Structural Properties and Escape Criteria |

### Continuous-Time Transient Centers: Basic Definitions and API

`PaperLib.Dynamics.TransientCenter.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TransientCenter/Basic.lean) · 61 public theorems · 11 definitions · 798 lines

This module establishes the foundational definitions and basic properties for continuous-time transient centers, reachable transient centers, slow exit times, and auxiliary level hitting times for flows on real normed and topological spaces.

**Main declarations**

- `Dynamics.IsFlowOf`: compatibility predicate stating that every orbit of a continuous-time flow is an integral curve of a vector field $f$.
- `Dynamics.orbitalDeriv`: orbital (Lie) derivative $D v(x) = \mathrm{d}v(x)(f(x))$ of a scalar observable along a vector field, together with algebraic rules, continuity, and the Hilbert-space identity $D v(x) = \langle \nabla v(x), f(x)\rangle$.
- `Dynamics.slowExitTime`: extended nonnegative first exit time $T_s(\xi) = \inf\{t \ge 0 : |g(\varphi_t \xi)| > s\} \in [0, \infty]$ from the $s$-slow regime.
- `Dynamics.IsTransientPoint`, `Dynamics.IsTransientCenter`, `Dynamics.candidateSet`, `Dynamics.IsReachableTransientPoint`, `Dynamics.IsReachableTransientCenter`: transient points, transient centers, the invariant candidate set $\Xi$, and their time-reversible (reachable) counterparts.
- `Dynamics.levelHitTime`: extended nonnegative first hitting time $\tau_\kappa(z) = \inf\{t \ge 0 : \psi(\varphi_t z) \ge \kappa\} \in [0, \infty]$ together with attainment at finite hitting time under continuity.
- `Dynamics.expFlow`, `Dynamics.saddleFlow`, and nontrivial active/negative witnesses separating stationary systems, non-reachable transient centers, and reachable transient centers.

**Literature-linked results**

- *theorem, close match* — Time-reversal symmetry of ODE flows, chain-rule identity d/dt g(phi_t(x)) = &lt;grad g, f>, monotonicity and scaling of exit/hitting times, flow invariance of zero-orbital-derivative loci, and saddle/exponential flow verifications. (7 declarations; Perko 2001)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Finite-Time Escape Criteria for Continuous-Time Transient Centers

`PaperLib.Dynamics.TransientCenter.EscapeCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TransientCenter/EscapeCriteria.lean) · 12 public theorems · 0 definitions · 629 lines

This module develops verifiable finite-time escape criteria and a preliminary transport lemma for identifying continuous-time transient centers along nonequilibrium candidate trajectories in real normed spaces.

**Main declarations**

- `Dynamics.slowExitTime_le_of_alpha_criterion`, `Dynamics.slowExitTime_lt_top_of_alpha_criterion`, `Dynamics.isTransientCenter_of_alpha_criterion`: quantitative exponential escape bound and transient-center criterion when the second orbital derivative factors as $D g = \alpha g$ with $\alpha \ge m > 0$ on a slowly invariant open set.
- `Dynamics.slowExitTime_lt_top_of_comparison_criterion`, `Dynamics.isTransientCenter_of_comparison_criterion`: nonlinear comparison criterion controlling escape through $D(g^2) \ge \chi(g^2)$ for a positive continuous function $\chi$ on $(0, S^2]$.
- `Dynamics.slowExitTime_le_of_auxiliary_criterion`, `Dynamics.slowExitTime_lt_top_of_auxiliary_criterion`, `Dynamics.isTransientCenter_of_auxiliary_criterion`, `Dynamics.notMem_of_auxiliary_criterion`, `Dynamics.mem_frontier_of_auxiliary_criterion`: auxiliary-function escape criterion via an upper-bounded scalar observable $\Lambda$ with strictly positive orbital derivative $D \Lambda \ge c > 0$, together with the boundary placement $x \in \partial W$.
- `Dynamics.min_slowExitTime_levelHitTime_le`, `Dynamics.slowExitTime_lt_top_of_levelHitTime_escape`: transport lemma bounding $\min\{T_S(z_0), \tau_\kappa(z_0)\}$ when an auxiliary function $\psi$ increases at a uniform rate before hitting level $\kappa$, and the resulting finite-time escape bridge.

**Literature-linked results**

- *theorem, close match* — Differential-inequality comparison and auxiliary-observable criteria guaranteeing finite exit times and exclusion from invariant/recurrent sets of ODE flows. (7 declarations; Coppel 1978)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*


### Hyperbolic Equilibrium Transfer of Transient Centers

`PaperLib.Dynamics.TransientCenter.HyperbolicTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TransientCenter/HyperbolicTransfer.lean) · 15 public theorems · 0 definitions · 953 lines

This module establishes the hyperbolic equilibrium transfer theorem for continuous-time transient centers (Theorem 5.8 of Liu et al.): if `0` is a hyperbolic equilibrium of a `C¹` vector field `f` with linearization `A = Df(0)` and `v` is a `C¹` (in particular `C²`) observable satisfying `A† (∇v(0)) ∉ (Eᵘ)⊥` on the unstable subspace `Eᵘ` of `A`, then `0` and every `x* ∈ candidateSet φ f v` whose forward orbit converges to `0` are `v`-transient centers.

**Main declarations**

- `Dynamics.mem_ker_dichotomy_iff_mem_unstableSubspace`, `Dynamics.mem_range_dichotomy_iff_mem_stableSubspace`: identification of the dichotomy splitting with `A.unstableSubspace` and `A.stableSubspace`.
- `Dynamics.hasDiscreteDichotomyWith_expEquiv`: discretization of a continuous exponential dichotomy at any step `τ > 0`.
- `Dynamics.isTransientCenter_zero_of_hyperbolic`, `Dynamics.isTransientCenter_of_tendsto_hyperbolic_zero`, `Dynamics.isTransientCenter_zero_and_of_tendsto_hyperbolic_zero`: Theorem 5.8 of Liu et al.
- `Dynamics.exists_nontrivial_hyperbolic_transfer`, `Dynamics.not_isTransientCenter_hyperbolic_of_ortho_unstable`: `[Nontrivial]` active and hypothesis-sharpness negative witnesses.

**Literature-linked results**

- *theorem, close match* — Characterization of stable and unstable subspaces of a hyperbolic linear operator via discrete exponential dichotomy projections on its time-one exponential. (3 declarations; Chicone & Latushkin 1999)
- *theorem, close match* — Local Hartman–Grobman topological conjugacy for the time-one map of a C^1 flow near a hyperbolic equilibrium and transfer of local escape/unstable-orbit properties. (5 declarations; Hartman 1960)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Hartman 1960](https://doi.org/10.1090/s0002-9939-1960-0121542-7), *A Lemma in the Theory of Structural Stability of Differential Equations*


### Finite-Time Escape Criteria and Transport Estimates for Maximal Local Flows

`PaperLib.Dynamics.TransientCenter.LocalEscapeCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TransientCenter/LocalEscapeCriteria.lean) · 17 public theorems · 0 definitions · 716 lines

This module lifts the sufficient finite-time escape criteria ($\alpha$-criterion, squared-speed comparison criterion, and bounded auxiliary-function criterion) and the level-hitting transport bridge to the canonical open-domain maximal local flow `Dynamics.localFlow` of a vector field `f : E → E`. It also provides reusable slow-invariance non-explosion helpers via compact closure or linear growth inside `Dynamics.regDomain f`, together with concrete finite-time blow-up witnesses on `ℝ` (`x' = x + x ^ 3`) under standard Lean axioms.

**Main declarations**

- `Dynamics.mem_localFlowInterval_and_mem_of_slow_invariant_compact`, `Dynamics.mem_localFlowInterval_and_mem_of_slow_invariant_linearGrowth`: domain-membership and trapping upgrades for slowly invariant open sets `W` with `closure W ⊆ regDomain f`.
- `Dynamics.localSlowExitTime_le_of_alpha_criterion`, `Dynamics.localSlowExitTime_lt_top_of_alpha_criterion`, `Dynamics.isLocalTransientCenter_of_alpha_criterion`: local-flow $\alpha$-criterion.
- `Dynamics.localSlowExitTime_lt_top_of_comparison_criterion`, `Dynamics.isLocalTransientCenter_of_comparison_criterion`: local-flow squared-speed comparison criterion.
- `Dynamics.localSlowExitTime_le_of_auxiliary_criterion`, `Dynamics.localSlowExitTime_lt_top_of_auxiliary_criterion`, `Dynamics.isLocalTransientCenter_of_auxiliary_criterion`, `Dynamics.notMem_of_local_auxiliary_criterion`, `Dynamics.mem_frontier_of_local_auxiliary_criterion`: local-flow auxiliary-function criterion and frontier localization.
- `Dynamics.min_localSlowExitTime_localLevelHitTime_le`, `Dynamics.localSlowExitTime_lt_top_of_localLevelHitTime_escape`: local-flow transport bound and level-hitting escape bridge.
- `Dynamics.not_exists_isFlowOf_add_cube`, `Dynamics.isLocalTransientCenter_add_cube_zero`, `Dynamics.not_isLocalTransientCenter_add_cube_const`: finite-time blow-up witnesses for `x' = x + x ^ 3` under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Completeness of local trajectories under compact containment or linear growth bounds, local orbital-derivative comparison and auxiliary-observable escape criteria, and finite-time blowup obstruction to a global flow for x' = x + x^3. (8 declarations; Coppel 1978)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*


### Canonical Open-Domain Maximal Local Flow

`PaperLib.Dynamics.TransientCenter.LocalFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TransientCenter/LocalFlow.lean) · 40 public theorems · 5 definitions · 618 lines

Flags: 2 formalization caveats

This module constructs the canonical open `C¹` regularity domain and maximal local flow of an arbitrary vector field `f : E → E` on a real normed or Banach space. Viewing `PaperLib.Dynamics.regDomain f = {x | ContDiffAt ℝ 1 f x}` as a boundaryless open submanifold of `E`, we package `TauCeti`'s `maximalIntegralCurveInterval` and `maximalIntegralCurve` into `PaperLib.Dynamics.localFlowInterval` and `PaperLib.Dynamics.localFlow` and establish their complete ODE, cocycle, openness, joint `C¹` smoothness, uniqueness, time-reversal, compact-trapping, and global-flow compatibility APIs.

**Main declarations**

- `PaperLib.Dynamics.regDomain`, `PaperLib.Dynamics.localFlowInterval`, `PaperLib.Dynamics.localFlow`: canonical open `C¹` regularity domain and maximal local flow of any vector field `f : E → E`.
- `PaperLib.Dynamics.hasDerivAt_localFlow`, `PaperLib.Dynamics.hasDerivAt_comp_orbitalDeriv_localFlow`, `PaperLib.Dynamics.localFlow_add`, `PaperLib.Dynamics.mem_localFlowInterval_localFlow_iff`, `PaperLib.Dynamics.localFlow_neg_apply_localFlow`: ODE, observable chain rule, and partial-flow cocycle.
- `PaperLib.Dynamics.isOpen_localFlowDomain`, `PaperLib.Dynamics.contDiffAt_localFlow`, `PaperLib.Dynamics.continuousAt_localFlow`: open natural domain and joint `C¹` smoothness on Banach spaces.
- `PaperLib.Dynamics.subset_and_eqOn_localFlow_of_isOpen_ordConnected`, `PaperLib.Dynamics.Ico_subset_and_eqOn_localFlow`, `PaperLib.Dynamics.Ici_subset_and_eqOn_localFlow`, `PaperLib.Dynamics.Icc_subset_localFlowInterval_of_isCompact`, `PaperLib.Dynamics.Ici_subset_localFlowInterval_of_isCompact`, `PaperLib.Dynamics.localFlowInterval_eq_univ_of_isCompact`: uniqueness, forward comparison, and compact trapping.
- `PaperLib.Dynamics.localFlowInterval_eq_univ_of_isFlowOf`, `PaperLib.Dynamics.localFlow_eq_of_isFlowOf`: global-flow compatibility.
- `PaperLib.Dynamics.localFlow_id_eq_exp`, `PaperLib.Dynamics.not_mem_regDomain_abs_zero_and_localFlowInterval_eq_empty`: explicit examples for `x' = x` (global exponential flow) and `y ↦ |y|` at `0` (empty existence interval at a non-`C¹` point).

**Literature-linked results**

- *theorem, close match* — Openness of the local flow domain, ODE satisfaction and local group inversion law, smooth dependence on (t, x), completeness on compact invariant sets, and coincidence with global flows. (8 declarations; Perko 2001)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Local-Flow Hyperbolic Equilibrium Transfer of Transient Centers

`PaperLib.Dynamics.TransientCenter.LocalHyperbolicTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TransientCenter/LocalHyperbolicTransfer.lean) · 6 public theorems · 0 definitions · 592 lines

This module extends the hyperbolic equilibrium transfer theorem (Theorem 5.8 of Liu et al.) from global flows `Flow ℝ E` to canonical open-domain maximal local flows `Dynamics.localFlow` of vector fields `f : E → E` on finite-dimensional real inner product spaces. Requiring only `ContDiffAt ℝ 1 f 0` (with `f 0 = 0`, hyperbolic `Df(0)`, and `Df(0)† (∇v(0)) ∉ (Eᵘ)⊥`), we cut off `f` on a ball inside `regDomain f` via a smooth radial bump to obtain a globally Lipschitz `C¹` vector field generating a global flow `φCut`, confine the discrete Hartman--Grobman shadow orbits and backward unstable manifold segment inside the cutoff ball, transfer `IsLocalTransientCenter` to a late tail point `xp = localFlow f Tx xStar`, and pull back along `[0, Tx]` via `Dynamics.IsLocalTransientCenter.of_localFlow_nonneg`.

**Main declarations**

- `Dynamics.exists_contDiff_cutoff_flow_closedBall`: smooth radial bump cutoff extending `f` from `closedBall 0 r ⊂ ball 0 R` to a globally `C¹` vector field with global flow `φCut`.
- `Dynamics.isLocalTransientCenter_of_tendsto_hyperbolic_zero`, `Dynamics.isLocalTransientCenter_zero_of_hyperbolic`, `Dynamics.isLocalTransientCenter_zero_and_of_tendsto_hyperbolic_zero`: local-flow hyperbolic equilibrium transfer theorems without global smoothness or completeness of `f`.
- `Dynamics.exists_nontrivial_local_hyperbolic_transfer_blowup`, `Dynamics.not_isLocalTransientCenter_hyperbolic_of_ortho_unstable`: concrete active blow-up saddle witness `(x + x^2, -y)` on `ℝ²` (admitting no global `Flow ℝ ℝ²`) and orthogonal sharpness witness under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Smooth cutoff extension of locally defined vector fields to global Lipschitz flows and local hyperbolic transfer near equilibria, including blowup-outside-ball witnesses. (4 declarations; Hartman 1960)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Hartman 1960](https://doi.org/10.1090/s0002-9939-1960-0121542-7), *A Lemma in the Theory of Structural Stability of Differential Equations*


### Local-Flow Exit Times, Hitting Times, and Transient-Center Structure

`PaperLib.Dynamics.TransientCenter.LocalStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TransientCenter/LocalStructure.lean) · 58 public theorems · 7 definitions · 850 lines

This module lifts exit times, level hitting times, transient centers, and reachable transient centers from global flows `Flow ℝ E` to the canonical open-domain maximal local flow `Dynamics.localFlow` of `f : E → E` on normed and Banach spaces. Uniform local slowness and hitting-time attainment require observable continuity only on `Dynamics.regDomain f`.

**Main declarations**

- `Dynamics.localSlowExitTime`, `Dynamics.IsLocalTransientPoint`, `Dynamics.IsLocalTransientCenter`, `Dynamics.localCandidateSet`, `Dynamics.IsLocalReachableTransientPoint`, `Dynamics.IsLocalReachableTransientCenter`, `Dynamics.localLevelHitTime`: local-flow exit/hitting times, (reachable) transient centers, and global-flow compatibility bridges.
- `Dynamics.exists_nhds_forall_ofReal_lt_localSlowExitTime`, `Dynamics.localLevelHitTime_attained`: uniform local slowness on `regDomain f` and attainment of finite local level hitting times.
- `Dynamics.isLocalTransientCenter_of_forall_nhds_localSlowExitTime_lt_top`, `Dynamics.isLocalTransientCenter_iff_exists_forall_localSlowExitTime_lt_top`, `Dynamics.IsLocalTransientCenter.apply_nonneg`, `Dynamics.IsLocalTransientCenter.of_localFlow_nonneg`, `Dynamics.IsLocalTransientCenter.apply_of_forall_neg_eq_zero`, `Dynamics.IsLocalTransientCenter.mem_closure_orbit`, `Dynamics.IsLocalReachableTransientCenter.apply_all`, `Dynamics.IsLocalReachableTransientCenter.mem_closure_orbit`, `Dynamics.isLocalReachableTransientCenter_iff_exists_forall_localSlowExitTime_lt_top`: finite-time escape characterizations and structural propagation theorems.
- `Dynamics.isLocalTransientCenter_id_zero`, `Dynamics.not_isLocalTransientCenter_zero_field`: concrete active and negative witnesses (under standard Lean axioms).

**Literature-linked results**

- *theorem, close match* — Coincidence of local and global exit-time invariants for globally smooth vector fields, vanishing of orbital derivatives at local transient center points, orbit-closure invariance, and time-reversal symmetry. (6 declarations; Perko 2001)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Continuous-Time Transient Centers: Structural Properties and Escape Criteria

`PaperLib.Dynamics.TransientCenter.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TransientCenter/Structure.lean) · 17 public theorems · 0 definitions · 494 lines

This module establishes the finite-time escape characterizations and structural properties of continuous-time transient centers and reachable transient centers on real normed spaces.

**Main declarations**

- `Dynamics.isClosed_candidateSet`: the candidate set $\Xi$ is closed whenever the orbital derivative is continuous.
- `Dynamics.slowExitTime_apply_add_of_forall_abs_le`: exact additivity of the slow exit time under a nonnegative shift along which the observable speed stays within the threshold.
- `Dynamics.exists_nhds_forall_ofReal_lt_slowExitTime`: uniform local slowness on a compact time interval around a trajectory along which the observable speed vanishes.
- `Dynamics.isTransientCenter_iff_exists_forall_slowExitTime_lt_top`: finite-time escape characterization of transient centers inside the candidate set $\Xi$.
- `Dynamics.orbitalDeriv_apply_eq_zero_of_isTransientCenter`, `Dynamics.orbitalDeriv_eq_zero_of_isTransientCenter`: vanishing of the orbital derivative along the forward orbit of any transient center.
- `Dynamics.IsTransientCenter.apply_nonneg`, `Dynamics.IsTransientCenter.apply_of_forall_neg_eq_zero`, `Dynamics.IsTransientCenter.affine_observable`, `Dynamics.IsTransientCenter.mem_closure_orbit`: invariance of transient centers under forward flow, full flow under backward vanishing, nondegenerate affine observable changes, and orbit closures inside $\Xi$.
- `Dynamics.IsReachableTransientCenter.isTransientCenter_and_reverse`, `Dynamics.IsReachableTransientCenter.mem_candidateSet`, `Dynamics.IsReachableTransientCenter.apply_all`, `Dynamics.IsReachableTransientCenter.reverse`, `Dynamics.IsReachableTransientCenter.affine_observable`, `Dynamics.IsReachableTransientCenter.mem_closure_orbit`: structural properties of reachable transient centers.
- `Dynamics.isReachableTransientCenter_iff_exists_forall_slowExitTime_lt_top`: two-sided finite-time escape characterization of reachable transient centers inside $\Xi$.

**Literature-linked results**

- *theorem, close match* — Closedness of the zero-orbital-derivative candidate set, neighborhood finite-exit characterization of non-center points, vanishing of orbital derivatives, affine-observable invariance, and orbit-closure stability. (7 declarations; Perko 2001)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


