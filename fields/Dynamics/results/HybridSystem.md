# Hybrid System

Area `PaperLib.Dynamics.HybridSystem` of DeepMind's PaperLib: 21 modules, 1,083 public theorems, 167 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasicCondition` | 177 | Set-Valued Semicontinuity, Hybrid Basic Conditions, and $\rho$-Enlargements |
| `Caratheodory` | 48 | Carathéodory Hybrid Solutions, Shifted Hybrid Domains, and Perturbation Enlargements |
| `HybridArc` | 104 | Hybrid Inclusions, Hybrid Arcs, and Bouncing-Ball Zeno Dynamics |
| `ImpactMap` | 81 | Transverse Guard Crossings, Hybrid Poincaré Maps, and Impulsive Limit Cycles |
| `InputStability` | 62 | Hybrid Inclusions with Inputs and Exponential Input-to-State Lyapunov Bounds |
| `Lyapunov` | 72 | Hybrid Lyapunov Functions, Average Dwell-Time Stability, and Multiple Lyapunov Functions |
| `OmegaLimit` | 42 | Reachable Sets, Omega-Limit Sets, and Strict Comparison Upgrades for Hybrid Inclusions |
| `PiecewiseLinearCone` | 18 | Continuous Two-Zone Piecewise Linear Systems and Homogeneous Invariant Cones |
| `PracticalStability` | 26 | Semiglobal and Uniform Practical Stability for Parameterized Hybrid Inclusions |
| `Preisach/ExtremumStack` | 44 | Alternating Extremum Stack and Online Transition |
| `Preisach/Grid` | 47 | Preisach Threshold Triangle, Discrete Grid, and Triangular Cells |
| `Preisach/Relay` | 26 | Delayed Bistable Relay and Continuous Preisach Operator |
| `Preisach/StackBounds` | 18 | Extremum Stack Depth Bounds and Amortized Update Complexity |
| `Preisach/StackTrajectory` | 32 | Extremum Stack Evaluation, Online Trajectories, and Order-Embedding Naturality |
| `Preisach/Staircase` | 17 | Staircase Active Region and Mayergoyz's Wiping-Out Theorem |
| `Preisach/StaircaseUniqueness` | 11 | Extremum Stack Uniqueness, Indicator Decoder, Finiteness, and Canonical Words |
| `Preisach/Word` | 49 | Nonempty Finite Input Words for Discrete-Time Hysteresis |
| `RobustStability` | 7 | Graphical Prefix Compactness and Semiglobal Practical Robust $\mathcal{KL}$-Stability |
| `Stability` | 83 | Hybrid Stability, Proper Indicators, Relaxed Class $\mathcal{KL}$, and Lyapunov UGpAS |
| `TimeDomain` | 102 | Hybrid Time Domains, Event Schedules, and Average Dwell Time |
| `VanishingPerturbation` | 17 | Time-Varying and Finite-Time Vanishing Hybrid Perturbations and Sharpness Counterexamples |

### Set-Valued Semicontinuity, Hybrid Basic Conditions, and $\rho$-Enlargements

`PaperLib.Dynamics.HybridSystem.BasicCondition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/BasicCondition.lean) · 177 public theorems · 18 definitions · 1,437 lines

Regularity theory for set-valued mappings and hybrid inclusions:

1. **Outer semicontinuity and closed graphs**: `Dynamics.IsOuterSemicontinuousWithinAt`, `Dynamics.IsOuterSemicontinuousAt`, and `Dynamics.IsOuterSemicontinuousOn` formalize sequential outer semicontinuity relative to a domain $D$, proving closedness of values, closed-graph equivalence over first-countable spaces (`Dynamics.isOuterSemicontinuousOn_iff_isClosed_graph`), the direct equivalence with `ODE.HasClosedGraphSetValued`, and closure under continuous singletons, Cartesian products, continuous pre-composition, and homeomorphism images.
2. **Local boundedness relative to a domain**: `Dynamics.IsLocallyBoundedSetValuedWithinAt` and `Dynamics.IsLocallyBoundedSetValuedOn` capture neighborhood boundedness of $\bigcup_{z \in U \cap D} M(z)$, bridging directly to `ODE.IsLocallyBoundedSetValued` and establishing preservation under continuous singletons, products, continuous pre-composition, and Lipschitz post-composition.
3. **Upper/lower semicontinuity, continuity, and OSC/USC equivalence**: `Dynamics.IsUpperSemicontinuousSetValuedWithinAt`, `Dynamics.IsLowerSemicontinuousSetValuedWithinAt`, and `Dynamics.IsContinuousSetValuedWithinAt` (with `At`/`On` variants) establish unconditional equivalence between open-thickening, closed-thickening, and Minkowski closed-ball upper semicontinuity (`Dynamics.isUpperSemicontinuousSetValuedAt_iff_smul_closedBall`), prove the outer/upper semicontinuity bridge (`Dynamics.IsUpperSemicontinuousSetValuedWithinAt.isOuterSemicontinuousWithinAt`, `Dynamics.IsOuterSemicontinuousWithinAt.isUpperSemicontinuousSetValuedWithinAt`), characterize local boundedness of upper semicontinuous maps by boundedness of `M x`, and exhibit sharpness counterexamples.
4. **Hybrid basic conditions and $\rho$-enlargements**: `Dynamics.HybridInclusion.SatisfiesBasicConditions` formalizes the Hybrid Basic Conditions on `Dynamics.HybridInclusion`, with constructors from `ODE.IsMarchaudMap`, deterministic systems (`Dynamics.HybridInclusion.satisfiesBasicConditions_ofDeterministic`, and its characterization on proper spaces), Cartesian products (`Dynamics.HybridInclusion.prod`), continuous linear equivalences (`Dynamics.HybridInclusion.mapEquiv`), and the bouncing ball (`Dynamics.satisfiesBasicConditions_bouncingBallInclusion`). `Dynamics.HybridInclusion.enlarge` constructs the $\rho$-enlargement $\mathcal{H}_\rho = (C_\rho, F_\rho, D_\rho, G_\rho)$ with monotonicity, convexity, `Metric.cthickening` / `ODE.setValuedEnlargement` bridges, and solution inclusion (`Dynamics.HybridInclusion.IsSolution.enlarge`).
5. **Non-vacuity and non-tautology witnesses**: `[Nontrivial]` positive and negative witnesses on $\mathbb{R}$ and $\mathbb{R} \times \mathbb{R}$ for every new predicate.

**Main declarations**

- `Dynamics.IsOuterSemicontinuousWithinAt`, `Dynamics.IsOuterSemicontinuousAt`, `Dynamics.IsOuterSemicontinuousOn`, `Dynamics.isOuterSemicontinuousOn_iff_isClosed_graph`, `Dynamics.hasClosedGraphSetValued_iff_isOuterSemicontinuousOn_univ`: sequential outer semicontinuity and closed-graph equivalences.
- `Dynamics.IsLocallyBoundedSetValuedWithinAt`, `Dynamics.IsLocallyBoundedSetValuedOn`, `Dynamics.isLocallyBoundedSetValued_iff_on_univ`: domain-relative local boundedness and bridge to `ODE.IsLocallyBoundedSetValued`.
- `Dynamics.IsUpperSemicontinuousSetValuedWithinAt`, `Dynamics.IsUpperSemicontinuousSetValuedAt`, `Dynamics.IsUpperSemicontinuousSetValuedOn`, `Dynamics.IsLowerSemicontinuousSetValuedWithinAt`, `Dynamics.IsLowerSemicontinuousSetValuedAt`, `Dynamics.IsLowerSemicontinuousSetValuedOn`, `Dynamics.IsContinuousSetValuedWithinAt`, `Dynamics.IsContinuousSetValuedAt`, `Dynamics.IsContinuousSetValuedOn`: set-valued semicontinuity and continuity predicates.
- `Dynamics.IsUpperSemicontinuousSetValuedWithinAt.isOuterSemicontinuousWithinAt`, `Dynamics.IsOuterSemicontinuousWithinAt.isUpperSemicontinuousSetValuedWithinAt`, `Dynamics.isOuterSemicontinuousWithinAt_iff_isUpperSemicontinuous`, `Dynamics.IsUpperSemicontinuousSetValuedWithinAt.isLocallyBounded_iff_isBounded`: outer/upper semicontinuity equivalence and boundedness characterization.
- `Dynamics.HybridInclusion.SatisfiesBasicConditions`, `Dynamics.HybridInclusion.prod`, `Dynamics.HybridInclusion.mapEquiv`, `Dynamics.HybridInclusion.enlarge`, `Dynamics.HybridInclusion.IsSolution.enlarge`: hybrid basic conditions and $\rho$-enlargement.

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Goebel & Teel 2006](https://doi.org/10.1016/j.automatica.2005.12.019), *Solutions to hybrid inclusions via set and graphical convergence with stability theory applications*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Aubin & Cellina 1984](https://doi.org/10.1007/978-3-642-69512-4), *Differential Inclusions*


### Carathéodory Hybrid Solutions, Shifted Hybrid Domains, and Perturbation Enlargements

`PaperLib.Dynamics.HybridSystem.Caratheodory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Caratheodory.lean) · 48 public theorems · 7 definitions · 1,310 lines

Carathéodory solution theory, hybrid-time shift invariance, jointly continuous relaxed class-$\mathcal{KL}$ envelopes, and classical/deterministic/enlargement bridges for hybrid inclusions:

1. **Shifted hybrid domains and jointly continuous $\mathcal{KL}$ envelopes**: `Dynamics.shiftHybridDomain`, `Dynamics.IsHybridTimeDomain.shiftHybridDomain`, and `Dynamics.IsHybridArc.shiftHybridDomain` establish autonomous time-and-jump shift invariance of hybrid time domains and hybrid arcs. `Dynamics.exists_continuousOn_isRelaxedClassKL_ge` dominates any relaxed class-$\mathcal{KL}$ function on $[0, \infty)^2$ by a jointly continuous relaxed class-$\mathcal{KL}$ function.
2. **Carathéodory hybrid solutions, stability, and window-Lyapunov UGpAS**: `Dynamics.HybridInclusion.IsCaratheodorySolution` formalizes Carathéodory hybrid solutions using `ODE.IsAbsolutelyContinuousOn` on compact slice subintervals and almost-everywhere derivative inclusions, together with `Dynamics.HybridInclusion.IsCompleteCaratheodorySolution`, `Dynamics.HybridInclusion.caratheodoryBasinOfPreAttraction`, `Dynamics.HybridInclusion.IsCaratheodoryKLStableOn`, `Dynamics.HybridInclusion.IsCaratheodoryUGpAS`, `Dynamics.HybridInclusion.IsCaratheodoryUGpAS.exists_continuousOn_isRelaxedClassKL`, and `Dynamics.HybridInclusion.isCaratheodoryUGpAS_of_nonincreasing_window_lyapunov`.
3. **Classical bridges, zero enlargement, and state-dependent enlargements**: We prove classical-to-Carathéodory inclusion (`IsSolution.isCaratheodorySolution`, `IsSolution.isCaratheodorySolution_enlarge`), exact equivalence for continuous deterministic systems (`isCaratheodorySolution_ofDeterministic_iff`, `isCaratheodoryUGpAS_ofDeterministic_iff`), zero-enlargement recovery under `SatisfiesBasicConditions` (`enlarge_zero_sets_and_maps`, `isCaratheodorySolution_enlarge_zero_iff`), and state-dependent enlargements `Dynamics.HybridInclusion.enlargeState` (`IsCaratheodorySolution.enlarge_of_enlargeState`, `IsSolution.enlarge_of_enlargeState`).
4. **Non-vacuity and non-tautology witnesses**: `[Nontrivial]` positive and negative witnesses on `ℝ` for every new Carathéodory solution and stability predicate.

**Main declarations**

- `Dynamics.shiftHybridDomain`, `Dynamics.IsHybridTimeDomain.shiftHybridDomain`, `Dynamics.IsHybridArc.shiftHybridDomain`, `Dynamics.exists_continuousOn_isRelaxedClassKL_ge`.
- `Dynamics.HybridInclusion.IsCaratheodorySolution`, `Dynamics.HybridInclusion.IsCompleteCaratheodorySolution`, `Dynamics.HybridInclusion.caratheodoryBasinOfPreAttraction`, `Dynamics.HybridInclusion.IsCaratheodoryKLStableOn`, `Dynamics.HybridInclusion.IsCaratheodoryUGpAS`, `Dynamics.HybridInclusion.IsCaratheodoryUGpAS.exists_continuousOn_isRelaxedClassKL`, `Dynamics.HybridInclusion.isCaratheodoryUGpAS_of_nonincreasing_window_lyapunov`.
- `Dynamics.HybridInclusion.IsSolution.isCaratheodorySolution`, `Dynamics.HybridInclusion.IsSolution.isCaratheodorySolution_enlarge`, `Dynamics.HybridInclusion.isCaratheodorySolution_ofDeterministic_iff`, `Dynamics.HybridInclusion.isCaratheodoryUGpAS_ofDeterministic_iff`, `Dynamics.HybridInclusion.enlarge_zero_sets_and_maps`, `Dynamics.HybridInclusion.isCaratheodorySolution_enlarge_zero_iff`, `Dynamics.HybridInclusion.enlargeState`.

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Aubin & Cellina 1984](https://doi.org/10.1007/978-3-642-69512-4), *Differential Inclusions*; [Goebel & Teel 2006](https://doi.org/10.1016/j.automatica.2005.12.019), *Solutions to hybrid inclusions via set and graphical convergence with stability theory applications*


### Hybrid Inclusions, Hybrid Arcs, and Bouncing-Ball Zeno Dynamics

`PaperLib.Dynamics.HybridSystem.HybridArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/HybridArc.lean) · 104 public theorems · 13 definitions · 976 lines

Trajectory and differential/difference-inclusion theory for hybrid dynamical systems in the Goebel–Sanfelice–Teel framework:

1. **Hybrid arcs and structural operations**: `Dynamics.IsHybridArc` and `Dynamics.IsCompleteHybridArc` formalize slicewise continuous trajectories over hybrid time domains in arbitrary topological spaces, closed under compact sub-interval restriction, continuous post-composition, product pairing over shared time domains, constant trajectories, and canonical pure-flow (`Dynamics.pureFlowArc`) and pure-jump (`Dynamics.pureJumpArc`) embeddings, paired with the concrete intra-slice jump-discontinuity non-witness `Dynamics.stepDiscontinuousCandidate`.
2. **Hybrid inclusions, deterministic hybrid systems, solutions, and forward invariance**: `Dynamics.HybridInclusion` models set-valued hybrid dynamics `(C, F, D, G)`, specialized to single-valued vector fields and resets via `Dynamics.HybridInclusion.ofDeterministic`. Over real normed spaces, `Dynamics.HybridInclusion.IsSolution`, `Dynamics.HybridInclusion.IsCompleteSolution`, and `Dynamics.HybridInclusion.IsForwardInvariant` capture interior differential inclusions, guarded difference inclusions, completeness, and forward set invariance.
3. **Embeddings of autonomous flows, Lipschitz ODEs, discrete cascades, and step invariance**: autonomous continuous-time trajectories embed as complete pure-flow hybrid solutions, bridging directly to globally Lipschitz Banach-space flows `TauCeti.flowOfLipschitz` (`Dynamics.HybridInclusion.isCompleteSolution_pureFlowArc_flowOfLipschitz`, `Dynamics.HybridInclusion.isCompleteSolution_pureFlowArc_flowOfLipschitz_univ`), discrete iterates `g^[j] x₀` embed as complete pure-jump solutions, and hybrid-time induction yields the step-propagation forward-invariance criterion `Dynamics.HybridInclusion.isForwardInvariant_of_step` together with a scalar mean-value barrier criterion `Dynamics.HybridInclusion.isForwardInvariant_Ici_of_nonneg`.
4. **Complete analytical Zeno solution of the inelastic bouncing ball**: `Dynamics.bouncingBallInclusion`, `Dynamics.bouncingBallSchedule`, and `Dynamics.bouncingBallArc` construct the closed-form Zeno trajectory of an inelastic bouncing ball under gravity `γ > 0` and restitution `e ∈ (0, 1)`, proving Zeno accumulation at `2 * v₀ / (γ * (1 - e))`, complete hybrid solution validity from `(0, v₀)`, and post-impact convergence to `(0, 0)`.

**Main declarations**

- `Dynamics.IsHybridArc`, `Dynamics.IsCompleteHybridArc`, `Dynamics.pureFlowArc`, `Dynamics.pureJumpArc`, `Dynamics.stepDiscontinuousCandidate`: hybrid arcs, completeness, canonical pure-flow and pure-jump arcs, and intra-slice discontinuity non-witness.
- `Dynamics.HybridInclusion`, `Dynamics.HybridInclusion.ofDeterministic`, `Dynamics.HybridInclusion.IsSolution`, `Dynamics.HybridInclusion.IsCompleteSolution`, `Dynamics.HybridInclusion.IsForwardInvariant`: set-valued and deterministic hybrid inclusions, hybrid solutions, complete solutions, and forward-invariant sets.
- `Dynamics.HybridInclusion.isCompleteSolution_pureFlowArc_ofDeterministic`, `Dynamics.HybridInclusion.isCompleteSolution_pureFlowArc_flowOfLipschitz`, `Dynamics.HybridInclusion.isCompleteSolution_pureFlowArc_flowOfLipschitz_univ`, `Dynamics.HybridInclusion.isCompleteSolution_pureJumpArc_iterate`, `Dynamics.HybridInclusion.isForwardInvariant_of_step`, `Dynamics.HybridInclusion.isForwardInvariant_Ici_of_nonneg`: embeddings of autonomous ODEs, `TauCeti.flowOfLipschitz` orbits, discrete iterations, and step/barrier forward invariance.
- `Dynamics.bouncingBallInclusion`, `Dynamics.bouncingBallSchedule`, `Dynamics.bouncingBallArc`, `Dynamics.zenoTime_bouncingBallSchedule`, `Dynamics.isCompleteSolution_bouncingBall`, `Dynamics.tendsto_bouncingBallArc_impact`, `Dynamics.bouncingBall_zeno_trajectory`, `Dynamics.HybridInclusion.not_isCompleteSolution_empty`, `Dynamics.isSolution_and_not_isCompleteSolution_bouncingBallInclusion_compact`, `Dynamics.not_isCompleteSolution_bouncingBallInclusion_compact`: inelastic bouncing-ball hybrid system, Zeno schedule, closed-form complete hybrid solution, asymptotic rest convergence, and negative completeness witnesses.

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Goebel & Teel 2006](https://doi.org/10.1016/j.automatica.2005.12.019), *Solutions to hybrid inclusions via set and graphical convergence with stability theory applications*; [Haddad, Chellaboina & Nersesov 2006](https://doi.org/10.1515/9781400865246), *Impulsive and Hybrid Dynamical Systems: Stability, Dissipativity, and Control*


### Transverse Guard Crossings, Hybrid Poincaré Maps, and Impulsive Limit Cycles

`PaperLib.Dynamics.HybridSystem.ImpactMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/ImpactMap.lean) · 81 public theorems · 10 definitions · 788 lines

Topological impact-map and hybrid Poincaré return-map theory for impulsive dynamical systems with codimension-one guard surfaces $\{x \in X \mid h(x) = c\}$ and instantaneous reset maps $\Delta : X \to X$ (Grizzle–Plestan–Sinnet, Haddad–Chellaboina–Nersesov), built directly on `Flow.levelCrossingTime` from `TauCeti.Dynamics.Flow.LevelCrossing` and event-schedule theory from `PaperLib.Dynamics.HybridSystem.TimeDomain`:

1. **Strict-crossing locus, first-crossing impact maps, reset maps, and Poincaré return maps**: `Dynamics.HasStrictCrossing` and `Dynamics.strictCrossingSet` isolate initial states whose forward or backward flow orbit under $\phi$ decreases strictly in $h$ and crosses level $c$. `Dynamics.impactMap`, `Dynamics.postImpactResetMap`, `Dynamics.hybridPoincareMap`, and `Dynamics.IsPeriodicImpulsiveGuardPt` formalize $\pi_{h, c}$, $R_\Delta$, $P_\Delta$, and periodic impulsive guard points without proxy system structures.
2. **Topological continuity without smoothness**: strict monotonicity of $t \mapsto h(\phi_t(x))$ alone yields `ContinuousOn (Flow.levelCrossingTime φ h c) U` on arbitrary subsets $U \subseteq X$ (`Dynamics.continuousOn_levelCrossingTime_of_strictAnti`, generalizing `TauCeti`'s connecting-set theorem), whence `Dynamics.continuousOn_impactMap`, `Dynamics.continuousOn_postImpactResetMap`, and `Dynamics.continuousOn_hybridPoincareMap` follow on topological spaces without differentiability.
3. **Intertwining semiconjugacy and periodic impulsive orbits**: $R_\Delta \circ \Delta = \Delta \circ P_\Delta$ and $P_\Delta \circ \pi_{h, c} = \pi_{h, c} \circ R_\Delta$ hold together with their $k$-fold iterates and fixed-point transfers; every periodic impulsive guard point enjoys strict superlevel confinement $h(\phi_t(\Delta(z^*))) > c$ on $[0, T)$ and generates a complete, non-Zeno periodic event schedule `Dynamics.periodicSchedule` with uniform dwell time $T > 0$.
4. **Banach contraction stability of hybrid limit cycles**: if $P_\Delta$ maps a nonempty closed guard subset $S \subseteq \{h = c\}$ into itself and is $K$-Lipschitz on $S$ with $K < 1$, there exists a unique fixed point $z^* \in S$ with geometric convergence $d(P_\Delta^j(z_0), z^*) \le K^j d(z_0, z^*)$ and convergent inter-impact flight times $T_{h, c}(\Delta(P_\Delta^j(z_0))) \to T_{h, c}(\Delta(z^*))$.
5. **Affine integrate-and-fire relaxation oscillator**: `Dynamics.unitDriftFlow` and `Dynamics.integrateAndFireReset` on $\mathbb{R}$ provide closed-form evaluations and explicit `[Nontrivial]` positive (`z = 0`) and negative (`z = 1`) periodic guard-point witnesses.

**Main declarations**

- `Dynamics.HasStrictCrossing`, `Dynamics.strictCrossingSet`: strict-decrease level-crossing predicate and subset for $(\phi, h, c)$.
- `Dynamics.impactMap`, `Dynamics.postImpactResetMap`, `Dynamics.hybridPoincareMap`, `Dynamics.IsPeriodicImpulsiveGuardPt`: first-crossing impact map $\pi_{h, c}$, post-impact reset map $R_\Delta$, pre-reset hybrid Poincaré return map $P_\Delta$, and periodic impulsive guard points.
- `Dynamics.continuousOn_levelCrossingTime_of_continuousOn`, `Dynamics.continuousOn_levelCrossingTime_of_strictAnti`, `Dynamics.continuousOn_impactMap`, `Dynamics.continuousOn_postImpactResetMap`, `Dynamics.continuousOn_hybridPoincareMap`: subset continuity of crossing times, impact maps, post-impact reset maps, and Poincaré return maps.
- `Dynamics.postImpactResetMap_comp_reset`, `Dynamics.hybridPoincareMap_comp_impactMap`, `Dynamics.iterate_postImpactResetMap_comp_reset`, `Dynamics.iterate_hybridPoincareMap_comp_impactMap`, `Dynamics.periodicSchedule`, `Dynamics.IsPeriodicImpulsiveGuardPt.lt_apply_flow_of_mem_Ico`, `Dynamics.IsPeriodicImpulsiveGuardPt.hasDwellTime_periodicSchedule`: semiconjugacy identities, superlevel confinement, and uniform dwell-time non-Zeno periodicity.
- `Dynamics.limitCycleGuardPt`, `Dynamics.existsUnique_fixedPt_hybridPoincareMap`, `Dynamics.exists_fixedPt_hybridPoincareMap_tendsto`, `Dynamics.tendsto_levelCrossingTime_iterate_hybridPoincareMap`: Banach contraction existence, uniqueness, geometric rate, and flight-time convergence for hybrid limit cycles.
- `Dynamics.unitDriftFlow`, `Dynamics.integrateAndFireReset`, `Dynamics.isPeriodicImpulsiveGuardPt_unitDriftFlow_iff`: affine integrate-and-fire oscillator and explicit positive and negative witnesses on $\mathbb{R}$.

**Sources**: [Haddad, Chellaboina & Nersesov 2006](https://doi.org/10.1515/9781400865246), *Impulsive and Hybrid Dynamical Systems: Stability, Dissipativity, and Control*; [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*


### Hybrid Inclusions with Inputs and Exponential Input-to-State Lyapunov Bounds

`PaperLib.Dynamics.HybridSystem.InputStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/InputStability.lean) · 62 public theorems · 10 definitions · 1,106 lines

Flags: 2 formalization caveats

Carathéodory solution theory and exponential input-to-state Lyapunov bounds for hybrid dynamical inclusions driven by hybrid inputs on Banach spaces, following Cai and Teel (*Systems & Control Letters* 58 (2009), 47–53; *SIAM J. Control Optim.* 51 (2013), 1651–1678) and Goebel, Sanfelice, and Teel (*Hybrid Dynamical Systems*, Princeton University Press, 2012) under standard Lean axioms:

1. **Hybrid time ordering, prefix truncations, and first valid jump**: `Dynamics.hybridTimeLe` defines the lexicographic hybrid-time preorder on `ℝ × ℕ`, paired with prefix truncations `Dynamics.truncateHybridDomain`, componentwise order equivalence along directed hybrid time domains (`Dynamics.hybridTimeLe_of_mem_hybridTimeDomain`, `Dynamics.add_le_add_of_hybridTimeLe_of_mem`), and the initial valid jump epoch `Dynamics.firstValidJump`.
2. **Hybrid inputs and causal supremum norm**: `Dynamics.IsHybridInput` formalizes slice-wise strongly measurable, locally essentially bounded hybrid input signals `u : ℝ × ℕ → U`, with continuous-time and slice-continuous constructors (`Dynamics.IsHybridInput.of_continuousOn`, `Dynamics.IsHybridInput.of_bounded_discrete`) and the causal prefix supremum norm `Dynamics.hybridInputSupNorm`.
3. **Hybrid dynamic inclusions with inputs**: `Dynamics.HybridInputInclusion` bundles `(flowSet, inputSet, flowMap, jumpSet, jumpMap)` with Carathéodory input-driven solutions `Dynamics.HybridInputInclusion.IsSolution`, complete solutions `Dynamics.HybridInputInclusion.IsCompleteSolution`, and maximal solutions under continuous inputs `Dynamics.HybridInputInclusion.IsMaximalSolutionForContinuousInput`.
4. **Exponential input-to-state Lyapunov theorem**: `Dynamics.exp_decay_of_isAbsolutelyContinuousOn_ae_deriv_le` proves the affine-dissipation variation-of-constants comparison estimate for absolutely continuous scalar functions, and `Dynamics.hybrid_exp_iss_bound_of_lyapunov` together with its causal-prefix specializations (`Dynamics.hybrid_exp_iss_bound_of_causal_lyapunov`, `Dynamics.hybrid_exp_iss_bound_of_input_lyapunov`) establish uniform exponential input-to-state bounds with explicit universal constants independent of the hybrid time domain, state arc, and input bounds.
5. **Concrete scalar benchmark witnesses**: `Dynamics.scalarContractiveInputInclusion_complete_and_iss`, `Dynamics.exists_expansive_jump_not_iss_decay`, and `Dynamics.exists_zero_flow_rate_unbounded_input` provide non-vacuity and sharpness witnesses on `ℝ`.

**Main declarations**

- `Dynamics.hybridTimeLe`, `Dynamics.hybridTimeLe_of_mem_hybridTimeDomain`, `Dynamics.add_le_add_of_hybridTimeLe_of_mem`, `Dynamics.truncateHybridDomain`, `Dynamics.IsHybridTimeDomain.truncateHybridDomain`, `Dynamics.firstValidJump`.
- `Dynamics.IsHybridInput`, `Dynamics.IsHybridInput.of_continuousOn`, `Dynamics.IsHybridInput.of_bounded_discrete`, `Dynamics.hybridInputSupNorm`, `Dynamics.hybridInputSupNorm_nonneg`, `Dynamics.hybridInputSupNorm_le_of_forall_le`, `Dynamics.norm_le_hybridInputSupNorm`.
- `Dynamics.HybridInputInclusion`, `Dynamics.HybridInputInclusion.IsSolution`, `Dynamics.HybridInputInclusion.IsCompleteSolution`, `Dynamics.HybridInputInclusion.IsMaximalSolutionForContinuousInput`.
- `Dynamics.exp_decay_of_isAbsolutelyContinuousOn_ae_deriv_le`, `Dynamics.hybrid_exp_iss_bound_of_lyapunov`, `Dynamics.hybrid_exp_iss_bound_of_causal_lyapunov`, `Dynamics.hybrid_exp_iss_bound_of_input_lyapunov`.
- `Dynamics.scalarContractiveInputInclusion`, `Dynamics.scalarContractiveInputInclusion_complete_and_iss`, `Dynamics.exists_expansive_jump_not_iss_decay`, `Dynamics.exists_zero_flow_rate_unbounded_input`.

**Sources**: [Cai & Teel 2013](https://doi.org/10.1137/110824747), *Robust Input-to-State Stability for Hybrid Systems*; [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Haddad, Chellaboina & Nersesov 2006](https://doi.org/10.1515/9781400865246), *Impulsive and Hybrid Dynamical Systems: Stability, Dissipativity, and Control*


### Hybrid Lyapunov Functions, Average Dwell-Time Stability, and Multiple Lyapunov Functions

`PaperLib.Dynamics.HybridSystem.Lyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Lyapunov.lean) · 72 public theorems · 8 definitions · 937 lines

Quantitative Lyapunov stability and instability theory for hybrid, switched, and impulsive dynamical systems (Goebel–Sanfelice–Teel, Hespanha–Morse, Branicky):

1. **Integrating-factor flow decay and master hybrid comparison bound**: `Dynamics.HasHybridLyapunovBound` packages slicewise continuity, interior decay $V' \le -r_c V$, and jump ratio bounds $V(\varphi(t, j + 1)) \le \mu V(\varphi(t, j))$ on any hybrid time domain $E$, yielding $V(\varphi(t, j)) \le \mu^j e^{-r_c t} V(\varphi(0, 0))$ (`Dynamics.HasHybridLyapunovBound.apply_le`) and its normed-space Fréchet chain-rule corollary (`Dynamics.HybridInclusion.IsSolution.lyapunov_le_pow_mul_exp`).
2. **Global $(t + j)$-exponential stability under common Lyapunov functions**: for $\mu \le e^{-r_d}$, value and seminormed state decay exponentially in $t + j$ at rate $\min(r_c, r_d) > 0$ (`Dynamics.HasHybridLyapunovBound.apply_le_exp_min_add`, `Dynamics.HasHybridLyapunovBound.norm_le_exp_min_add`).
3. **Hespanha–Morse average dwell-time stability and impulsive stabilization**: under `Dynamics.HasAverageDwellTime` ($\mu \ge 1$, $\ln \mu < r_c \tau_a$), stabilizing flows overcome destabilizing jumps at rate $r_c - \ln \mu / \tau_a > 0$ (`Dynamics.HasAverageDwellTime.lyapunov_le_rpow_mul_exp`); under `Dynamics.HasReverseDwellTime` ($0 < \mu < 1$, $\alpha \tau_{\max} < -\ln \mu$), contractive jumps stabilize unstable flows at rate $-\ln \mu / \tau_{\max} - \alpha > 0$ (`Dynamics.HasReverseDwellTime.lyapunov_le_inv_mul_exp`).
4. **Branicky's finite-mode Multiple Lyapunov Functions theorem**: over a finite mode type $Q$, intra-mode nonincrease, re-entry nonincrease, and single-switch ratio $C \ge 1$ yield $V_{\sigma(k)}(\varphi(t, k)) \le C^{|Q| - 1} V_{\sigma(0)}(\varphi(0, 0))$ (`Dynamics.IsEventSchedule.multiple_lyapunov_le`), seminormed growth $(c_2 / c_1)^{|Q| / p}$, and explicit $\varepsilon$-$\delta$ Lyapunov stability.
5. **Rapidly switched Hurwitz planar instability**: each planar spiral flow `Dynamics.switchedSpiralFlow` satisfies $V_a(\Phi_a(t) z) = e^{-2 t} V_a(z)$, yet alternating $\Phi_4$ and $\Phi_{1/4}$ along `Dynamics.quarterPeriodSchedule` ($\tau_k = k / 2 < \ln 4$) produces `Dynamics.divergentSwitchedArc` with $\varphi(m, 2m) = (0, (-16 / e)^m)$ diverging exponentially.

**Main declarations**

- `Dynamics.HasHybridLyapunovBound`, `Dynamics.IsHybridTimeDomain.slice_lyapunov_le_exp_mul`, `Dynamics.HasHybridLyapunovBound.apply_le`, `Dynamics.IsHybridTimeDomain.lyapunov_le_pow_mul_exp`, `Dynamics.HybridInclusion.IsSolution.lyapunov_le_pow_mul_exp`.
- `Dynamics.HasHybridLyapunovBound.apply_le_exp_min_add`, `Dynamics.HasHybridLyapunovBound.exp_stability_of_common_lyapunov`, `Dynamics.HasHybridLyapunovBound.norm_le_exp_min_add`.
- `Dynamics.HasAverageDwellTime.rate_pos_of_log_lt`, `Dynamics.HasAverageDwellTime.lyapunov_le_rpow_mul_exp`, `Dynamics.HasAverageDwellTime.norm_le_rpow_mul_exp`, `Dynamics.HasReverseDwellTime`, `Dynamics.HasReverseDwellTime.impulsive_rate_pos`, `Dynamics.HasReverseDwellTime.lyapunov_le_inv_mul_exp`.
- `Dynamics.IsEventSchedule.multiple_lyapunov_le`, `Dynamics.IsEventSchedule.norm_le_of_multiple_lyapunov`, `Dynamics.IsEventSchedule.norm_lt_of_multiple_lyapunov`.
- `Dynamics.switchedSpiralMap`, `Dynamics.switchedSpiralFlow`, `Dynamics.switchedSpiralLyapunov`, `Dynamics.quarterPeriodSchedule`, `Dynamics.divergentSwitchedEntry`, `Dynamics.divergentSwitchedArc`, `Dynamics.divergentSwitchedArc_even`, `Dynamics.tendsto_abs_divergentSwitchedArc_snd`.

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Branicky 1998](https://doi.org/10.1109/9.664150), *Multiple Lyapunov functions and other analysis tools for switched and hybrid systems*; [Zhao, Zhang, Shi & Liu 2011](https://doi.org/10.1109/tac.2011.2178629), *Stability and Stabilization of Switched Linear Systems With Mode-Dependent Average Dwell Time*; [Haddad, Chellaboina & Nersesov 2006](https://doi.org/10.1515/9781400865246), *Impulsive and Hybrid Dynamical Systems: Stability, Dissipativity, and Control*


### Reachable Sets, Omega-Limit Sets, and Strict Comparison Upgrades for Hybrid Inclusions

`PaperLib.Dynamics.HybridSystem.OmegaLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/OmegaLimit.lean) · 42 public theorems · 4 definitions · 684 lines

Initial-set and maximal Carathéodory hybrid solutions, infinite-horizon reachable sets, $\Omega$-limit sets from initial subsets, strict class-$\mathcal{KL}$ comparison upgrades, and semiglobal practical robust asymptotic stability for hybrid inclusions under standard Lean axioms (following Goebel, Sanfelice, and Teel, *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*, Chapters 2, 6, and 7):

1. **Initial-set and maximal Carathéodory solutions**: `Dynamics.HybridInclusion.IsCaratheodorySolutionFrom` and `Dynamics.HybridInclusion.IsMaximalCaratheodorySolution` formalize Carathéodory solutions originating in a subset $K \subseteq E$ inside $\overline{C} \cup D$ and domain-maximal Carathéodory trajectories, together with trivial zero-horizon solutions, closed flow-set confinement under jump invariance, perturbation enlargement monotonicity, and pure-flow maximality when $D = \emptyset$.
2. **Infinite-horizon reachable set $R(K)$**: `Dynamics.HybridInclusion.reachableSet` collects all states visited along Carathéodory solutions originating in $K$, commuting with arbitrary unions and containing every subset of $\overline{C} \cup D$.
3. **$\Omega$-limit set $\Omega(K)$**: `Dynamics.HybridInclusion.omegaLimitSet` collects all asymptotic cluster points along sequences of Carathéodory solutions from $K$ as hybrid horizon $t_n + j_n \to \infty$, proving sequential closedness via diagonal extraction, finite-union distributivity, containment in $\overline{R(K)}$, and containment in compact/closed attractors under `IsCaratheodoryUGpAS`.
4. **Strict class-$\mathcal{KL}$ upgrades and semiglobal practical robust stability**: `Dynamics.IsRelaxedClassKL.exists_strict_isClassKL_ge` upgrades any jointly continuous relaxed class-$\mathcal{KL}$ function to a jointly continuous strict `ODE.IsClassKL` majorant, yielding `Dynamics.HybridInclusion.exists_strict_classKL_enlarge_infDist_sgpas` on finite-dimensional spaces under `SatisfiesBasicConditions`.
5. **Concrete scalar witnesses**: Closed-form reachable-set and $\Omega$-limit computations on $\mathbb{R}$ for $\dot{x} = -x$ separating $R([-1, 1]) = [-1, 1]$ from $\Omega([-1, 1]) = \{0\}$ and separating maximal from non-maximal Carathéodory solutions.

**Main declarations**

- `Dynamics.HybridInclusion.IsCaratheodorySolutionFrom`
- `Dynamics.HybridInclusion.mem_flowSet_of_closed_invariant_jump`
- `Dynamics.HybridInclusion.IsMaximalCaratheodorySolution`
- `Dynamics.HybridInclusion.reachableSet`
- `Dynamics.HybridInclusion.omegaLimitSet`
- `Dynamics.HybridInclusion.isClosed_omegaLimitSet`
- `Dynamics.HybridInclusion.omegaLimitSet_subset_of_isCaratheodoryUGpAS`
- `Dynamics.IsRelaxedClassKL.exists_strict_isClassKL_ge`
- `Dynamics.HybridInclusion.exists_strict_classKL_enlarge_infDist_sgpas`
- `Dynamics.HybridInclusion.omegaLimitSet_dampedLinear_Icc`

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Goebel & Teel 2006](https://doi.org/10.1016/j.automatica.2005.12.019), *Solutions to hybrid inclusions via set and graphical convergence with stability theory applications*; [Haddad, Chellaboina & Nersesov 2006](https://doi.org/10.1515/9781400865246), *Impulsive and Hybrid Dynamical Systems: Stability, Dissipativity, and Control*


### Continuous Two-Zone Piecewise Linear Systems and Homogeneous Invariant Cones

`PaperLib.Dynamics.HybridSystem.PiecewiseLinearCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/PiecewiseLinearCone.lean) · 18 public theorems · 7 definitions · 495 lines

Flags: 1 formalization caveat

Mathematical foundations of continuous two-zone piecewise linear (`2CPL_n`) vector fields on $\mathbb{R}^n$, their reduction to Lur'e canonical normal form, positive homogeneity of first return times and Poincaré return maps, and invariant cone rays (Carmona et al., *IEEE Trans. Circuits Systems I* 49(5) (2002), 609–620; Küpper, *Math. Comput. Simulation* 79(4) (2008), 1396–1408).

**Main declarations**

- `Dynamics.twoZonePWLField`: general two-zone affine vector field separated by $\{v^\top x = \delta\}$.
- `Dynamics.continuous_twoZonePWLField_iff`, `Dynamics.twoZonePWLField_hyperplane_jump_iff`: equivalence of global continuity, hyperplane matching, and rank-one jump structure $A^+ - A^- = c v^\top$, $b^+ - b^- = -\delta c$.
- `Dynamics.lurePWLField`: Lur'e canonical piecewise linear vector field $A x + b + \max(x_0, 0) c$.
- `Dynamics.exists_lureNormalForm`: invertible affine coordinate transformation reducing every continuous two-zone piecewise linear system ($n \ge 1$, $v \neq 0$) to Lur'e canonical form.
- `Dynamics.firstReturnTime`, `Dynamics.pwlHalfMap`, `Dynamics.pwlPoincareMap`: first return times and Poincaré return maps on the switching hyperplane $\{x_0 = 0\}$.
- `Dynamics.firstReturnTime_smul`, `Dynamics.pwlPoincareMap_smul`, `Dynamics.iterate_pwlPoincareMap_smul_of_eigenray`: degree-$0$ and degree-$1$ positive homogeneity and invariant cone ray iteration $\mathcal{P}^{[k]}(\beta \xi) = (\mu^k \beta) \xi$.

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*


### Semiglobal and Uniform Practical Stability for Parameterized Hybrid Inclusions

`PaperLib.Dynamics.HybridSystem.PracticalStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/PracticalStability.lean) · 26 public theorems · 4 definitions · 746 lines

Parameterized semiglobal and uniform practical $\mathcal{KL}$-stability for single-parameter and sequential two-parameter families of hybrid inclusions, projected-approximation stability transfer from nominal Carathéodory UGpAS hybrid inclusions, and scalar separation witnesses on $\mathbb{R}$ proved under standard Lean axioms.

**Main declarations**

- `Dynamics.IsRelaxedClassKL.exists_add_left_le_add`, `Dynamics.IsSemigloballyPracticallyStableOn`, `Dynamics.IsUniformlyPracticallyStableOn`, `Dynamics.isUniformlyPracticallyStableOn_iff_of_isCompact`, `Dynamics.IsSeqSemigloballyPracticallyStableOn`, `Dynamics.IsSeqUniformlyPracticallyStableOn`, `Dynamics.isSeqUniformlyPracticallyStableOn_iff_of_isCompact`
- `Dynamics.HybridInclusion.isSemigloballyPracticallyStableOn_enlarge`, `Dynamics.HybridInclusion.isSemigloballyPracticallyStableOn_of_projected_enlarge`, `Dynamics.HybridInclusion.isSeqSemigloballyPracticallyStableOn_of_projected_enlarge`, `Dynamics.HybridInclusion.exists_isUniformlyPracticallyStableOn_nontrivial`, `Dynamics.HybridInclusion.exists_isSemigloballyPracticallyStableOn_not_uniform`

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Goebel & Teel 2006](https://doi.org/10.1016/j.automatica.2005.12.019), *Solutions to hybrid inclusions via set and graphical convergence with stability theory applications*


### Alternating Extremum Stack and Online Transition

`PaperLib.Dynamics.HybridSystem.Preisach.ExtremumStack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Preisach/ExtremumStack.lean) · 44 public theorems · 11 definitions · 604 lines

Core data structure and online transition dynamics for the Preisach alternating extremum stack over any linearly ordered threshold space `α`:

1. **Alternating extremum stack (`Dynamics.ExtremumStack`)**: nonempty lists of `(maximum, minimum)` pairs `[(M₁, m₁), ..., (Mₖ, mₖ)]` satisfying $M_1 > M_2 > \dots > M_k \ge m_k > m_{k-1} > \dots > m_1$, with `singleton`, `length`, `topPair`, `topMax`, `currentLevel`, and ordering inequalities `currentLevel_le_topMax`, `snd_le_currentLevel`, `topMax_le_fst`, and `currentLevel_le_fst`.
2. **Online stack transition (`Dynamics.ExtremumStack.stepWithOps`, `step`, `stepOps`)**:
- Stationary update ($x = m_{\mathrm{top}}$): leaves $\Pi$ unchanged with cost $1$.
- Upward wipe-out ($x > m_{\mathrm{top}}$): pops all pairs with $M_i \le x$ and pushes $(x, x)$ with cost $1 + p$.
- Downward wipe-out ($x < m_{\mathrm{top}}$): pops all pairs with $m_i \ge x$ except the lowest popped pair $(M_j, m_j)$, updates its minimum to $(M_j, x)$ with cost $1 + p$.
- Proves the top-minimum invariant `(s.step x).currentLevel = x` and stuttering idempotence.
3. **Sequential list evaluation (`Dynamics.ExtremumStack.evalWithOps`, `evalList`)**: accumulation of transitions and operation counts across `nil`, `cons`, `append`, and `concat`.

**Main declarations**

- `Dynamics.ExtremumStack`, `Dynamics.ExtremumStack.singleton`, `Dynamics.ExtremumStack.length`, `Dynamics.ExtremumStack.topPair`, `Dynamics.ExtremumStack.topMax`, `Dynamics.ExtremumStack.currentLevel`, `Dynamics.ExtremumStack.currentLevel_le_topMax`, `Dynamics.ExtremumStack.snd_le_currentLevel`, `Dynamics.ExtremumStack.topMax_le_fst`, `Dynamics.ExtremumStack.currentLevel_le_fst`: alternating extremum stack carrier and order invariants.
- `Dynamics.ExtremumStack.stepWithOps`, `Dynamics.ExtremumStack.step`, `Dynamics.ExtremumStack.stepOps`, `Dynamics.ExtremumStack.stepWithOps_of_eq`, `Dynamics.ExtremumStack.stepWithOps_of_gt`, `Dynamics.ExtremumStack.stepWithOps_of_lt`, `Dynamics.ExtremumStack.currentLevel_step`, `Dynamics.ExtremumStack.step_currentLevel`, `Dynamics.ExtremumStack.step_idem`: online stack update and invariants.
- `Dynamics.ExtremumStack.evalWithOps`, `Dynamics.ExtremumStack.evalList`, `Dynamics.ExtremumStack.evalWithOps_cons`, `Dynamics.ExtremumStack.evalWithOps_append`, `Dynamics.ExtremumStack.evalList_append`: sequential list evaluation.

**Sources**: [Mayergoyz 1991](https://doi.org/10.1007/978-1-4612-3028-1), *Mathematical Models of Hysteresis*; [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*; [Visintin 1994](https://doi.org/10.1007/978-3-662-11557-2), *Differential Models of Hysteresis*


### Preisach Threshold Triangle, Discrete Grid, and Triangular Cells

`PaperLib.Dynamics.HybridSystem.Preisach.Grid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Preisach/Grid.lean) · 47 public theorems · 12 definitions · 570 lines

Foundational geometric and discrete threshold spaces for the Preisach hysteresis model:

1. **Preisach threshold triangle (`Dynamics.preisachTriangle`)**: the compact planar domain $\mathcal{T} = \{(\alpha, \beta) \in \mathbb{R}^2 : 0 \le \beta \le \alpha \le 1\}$, its closedness, Borel measurability, compactness, finiteness of Lebesgue measure, and exact area $\mathrm{vol}(\mathcal{T}) = 1/2$.
2. **Discrete Preisach threshold grid (`Dynamics.PreisachGrid`)**: uniform grid points $i / L$ ($0 \le i \le L$) with rational and real embeddings, linear and bounded order structure, finiteness and cardinality $L + 1$, primitive recursive encodability, and Type-2 computability into $\mathbb{Q}$ and the Cauchy real representation `Computability.cauchyRepReal`.
3. **Lower-triangular grid cells (`Dynamics.GridCell`)**: discrete cells $(i, j)$ with $0 \le j \le i < L$ indexing upper and lower grid thresholds in $\mathcal{G}_L$, bijectively equivalent to $\Sigma_{i : \mathrm{Fin}\,L} \mathrm{Fin}\,(i + 1)$ with cardinality $L(L + 1)/2 \le L^2$.

**Main declarations**

- `Dynamics.preisachTriangle`, `Dynamics.preisachTriangle_def`, `Dynamics.mem_preisachTriangle_iff`, `Dynamics.isClosed_preisachTriangle`, `Dynamics.measurableSet_preisachTriangle`, `Dynamics.preisachTriangle_subset_unitSquare`, `Dynamics.isCompact_preisachTriangle`, `Dynamics.volume_preisachTriangle_ne_top`, `Dynamics.volume_real_preisachTriangle`: Preisach threshold triangle and volume $1/2$.
- `Dynamics.PreisachGrid`, `Dynamics.PreisachGrid.toRat`, `Dynamics.PreisachGrid.toReal`, `Dynamics.PreisachGrid.toRat_def`, `Dynamics.PreisachGrid.toReal_def`, `Dynamics.PreisachGrid.coe_toRat_eq_toReal`, `Dynamics.PreisachGrid.zero`, `Dynamics.PreisachGrid.one`, `Dynamics.PreisachGrid.equivFin`, `Dynamics.PreisachGrid.card_preisachGrid`, `Dynamics.PreisachGrid.zero_le_toReal`, `Dynamics.PreisachGrid.toReal_le_one`, `Dynamics.PreisachGrid.toReal_le_toReal_iff`, `Dynamics.PreisachGrid.toReal_lt_toReal_iff`, `Dynamics.PreisachGrid.toReal_inj`, `Dynamics.PreisachGrid.range_toReal`, `Dynamics.PreisachGrid.computable_toRat`, `Dynamics.PreisachGrid.representation`, `Dynamics.PreisachGrid.isComputableMap_toRat`, `Dynamics.PreisachGrid.isComputableMap_toReal`, `Dynamics.PreisachGrid.isComputablePoint_cauchyRepReal_toReal`: uniform threshold grid.
- `Dynamics.GridCell`, `Dynamics.GridCell.upperThreshold`, `Dynamics.GridCell.lowerThreshold`, `Dynamics.GridCell.lowerThreshold_le_upperThreshold`, `Dynamics.GridCell.equivSigma`, `Dynamics.card_gridCell`, `Dynamics.card_gridCell_le_sq`: lower-triangular grid cells.

**Sources**: [Mayergoyz 1991](https://doi.org/10.1007/978-1-4612-3028-1), *Mathematical Models of Hysteresis*; [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*


### Delayed Bistable Relay and Continuous Preisach Operator

`PaperLib.Dynamics.HybridSystem.Preisach.Relay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Preisach/Relay.lean) · 26 public theorems · 3 definitions · 399 lines

Elementary delayed bistable relays and the continuous Preisach hysteresis operator on $L^2(\mathcal{T})$:

1. **Single-step delayed relay and sequential evolution (`Dynamics.relayStepBool`, `Dynamics.preisachRelay`)**: switches to `true` when $u > \alpha$, switches to `false` when $u < \beta$, retains its previous state when $\beta \le u \le \alpha$, satisfies stuttering invariance $\hat{\gamma}_{\alpha,\beta}[u \cdot (x, x)] = \hat{\gamma}_{\alpha,\beta}[u \cdot (x)]$, and is invariant under prepending initial zeros when $0 \le \beta \le \alpha$.
2. **Borel measurability and continuous Preisach operator (`Dynamics.preisachOperator`)**: measurability of the active relay set $\{(\alpha, \beta) \in \mathbb{R}^2 : \hat{\gamma}_{\alpha,\beta}[u] = 1\}$, linearity and positivity of $\mu \mapsto \mathcal{P}(\mu, u)$ on $L^2(\mathcal{T})$, and the Cauchy–Schwarz $L^2$-continuity bound $|\mathcal{P}(\mu, u)| \le \frac{1}{\sqrt{2}} \|\mu\|_{L^2(\mathcal{T})}$.
3. **Non-vacuity hysteresis witnesses (`Dynamics.exists_preisachRelay_hysteresis`, `Dynamics.exists_preisachOperator_ne`)**: concrete separation on upper vs.\ lower branches $[1, 1/2]$ and $[0, 1/2]$ at thresholds $(3/4, 1/4) \in \mathcal{T}$ and non-triviality of $\mathcal{P}(\mu, u)$ on $L^2(\mathcal{T})$.

**Main declarations**

- `Dynamics.relayStepBool`, `Dynamics.relayStepBool_def`, `Dynamics.relayStepBool_of_gt`, `Dynamics.relayStepBool_of_lt`, `Dynamics.relayStepBool_of_mem_Icc`, `Dynamics.relayStepBool_idem`: single-step delayed relay transition.
- `Dynamics.preisachRelay`, `Dynamics.preisachRelay_def`, `Dynamics.preisachRelay_nil`, `Dynamics.preisachRelay_concat`, `Dynamics.preisachRelay_stutter`, `Dynamics.preisachRelay_cons_zero_of_nonneg`, `Dynamics.preisachRelay_cons_zero`, `Dynamics.measurableSet_preisachRelay_eq_true`, `Dynamics.measurable_preisachRelay_indicator`: discrete-time delayed Preisach relay and Borel measurability.
- `Dynamics.preisachOperator`, `Dynamics.preisachOperator_def`, `Dynamics.preisachOperator_nil`, `Dynamics.integrable_preisachRelay_mul`, `Dynamics.preisachOperator_add`, `Dynamics.preisachOperator_smul`, `Dynamics.preisachOperator_nonneg`, `Dynamics.abs_preisachOperator_le`, `Dynamics.preisachOperator_stutter`, `Dynamics.preisachOperator_cons_zero`: continuous Preisach operator on $L^2(\mathcal{T})$.
- `Dynamics.preisachRelay_hysteresis_up`, `Dynamics.preisachRelay_hysteresis_down`, `Dynamics.exists_preisachRelay_hysteresis`, `Dynamics.exists_preisachOperator_ne`: concrete hysteresis separation and operator non-triviality witnesses.

**Sources**: [Mayergoyz 1991](https://doi.org/10.1007/978-1-4612-3028-1), *Mathematical Models of Hysteresis*; [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*; [Krasnosel'skii & Pokrovskii 1989](https://doi.org/10.1007/978-3-642-61302-9), *Systems with Hysteresis*


### Extremum Stack Depth Bounds and Amortized Update Complexity

`PaperLib.Dynamics.HybridSystem.Preisach.StackBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Preisach/StackBounds.lean) · 18 public theorems · 1 definitions · 363 lines

Combinatorial depth bounds and potential-based amortized $O(1)$ update complexity for the Preisach alternating extremum stack:

1. **Amortized $O(1)$ online update complexity**:
- Single-step potential bound `Dynamics.length_step_add_stepOps_le`: $|\delta(\Pi, x)| + c(\Pi, x) \le |\Pi| + 2$.
- Word-level operation bounds `Dynamics.length_add_totalOps_le`, `Dynamics.totalOps_le`, and `Dynamics.totalOps_le_sub_length`: $\sum_{t=1}^n c_t \le 2n - (|\Pi_n| - 1) \le 2n$.
- Trajectory step-cost sum `Dynamics.sum_stepOps_trajectory_le` and `Dynamics.sum_stepOps_trajectory_le_two_mul`.
2. **Time-horizon and finite-alphabet stack depth bounds**:
- Top-gap indicator `Dynamics.ExtremumStack.topGap` ($\delta(\Pi) = \mathbf{1}_{m_k < M_k}$) and the potential invariant $2|\Pi_t| + \delta(\Pi_t) \le t + 2$.
- Half-time depth bound `Dynamics.length_extremumStack_le_half` and `Dynamics.length_extremumStackTrajectory_le`: $|\Pi_t| \le \lfloor t / 2 \rfloor + 1$.
- Sharp finite-alphabet bound `Dynamics.two_mul_length_sub_one_le_card_of_fintype`: $2|\Pi| - 1 \le |\alpha|$, yielding $|\Pi| \le (|\alpha| - 1)/2 + 1$ and $|\Pi_t| \le \min(\lfloor t / 2 \rfloor + 1, \lfloor L / 2 \rfloor + 1)$ on `PreisachGrid L`.

**Main declarations**

- `Dynamics.length_step_add_stepOps_le`, `Dynamics.length_add_totalOps_le`, `Dynamics.totalOps_le`, `Dynamics.totalOps_le_sub_length`, `Dynamics.totalOps_ofFn_eq_sum`, `Dynamics.sum_stepOps_trajectory_le`, `Dynamics.sum_stepOps_trajectory_le_two_mul`: amortized $O(1)$ transition complexity.
- `Dynamics.ExtremumStack.topGap`, `Dynamics.two_mul_length_add_topGap_step_le`, `Dynamics.two_mul_length_add_topGap_le`, `Dynamics.length_extremumStack_le_half`, `Dynamics.length_extremumStackTrajectory_le`: half-time stack depth bounds.
- `Dynamics.two_mul_length_sub_one_le_card_of_fintype`, `Dynamics.length_le_card_of_fintype`, `Dynamics.length_le_half_card_of_fintype`, `Dynamics.length_extremumStackTrajectory_grid_le`: finite-alphabet and discrete grid depth bounds.

**Sources**: [Mayergoyz 1991](https://doi.org/10.1007/978-1-4612-3028-1), *Mathematical Models of Hysteresis*; [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*


### Extremum Stack Evaluation, Online Trajectories, and Order-Embedding Naturality

`PaperLib.Dynamics.HybridSystem.Preisach.StackTrajectory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Preisach/StackTrajectory.lean) · 32 public theorems · 6 definitions · 389 lines

Evaluation of the alternating extremum stack on nonempty words and finite-horizon trajectories, together with naturality under order embeddings and discrete-to-real grid projections:

1. **Word evaluation (`Dynamics.extremumStackWithOps`, `Dynamics.extremumStack`)**: terminal stack $\Pi(w)$ and total operation count on `NonemptyWord α`, with `singleton`, `snoc`, and `cons` recursion laws and `(extremumStack w).currentLevel = w.getLast`.
2. **Online stack process (`Dynamics.extremumStackTrajectory`)**: incremental trajectory $(\Pi_t)_{t=0}^n$ along $u : \mathrm{Fin}\,(n + 1) \to \alpha$, coinciding with `extremumStack ((NonemptyWord.ofFn u).prefix t)` at every time $t \le n$.
3. **Order-embedding naturality and real grid projection (`ExtremumStack.mapOrderEmbedding`, `ExtremumStack.toReal`)**: functorial pushforward along order embeddings $f : \alpha \hookrightarrow_o \beta$ and `(extremumStack w).toReal = extremumStack w.toRealWord` on discrete grids `PreisachGrid L` for every $L \in \mathbb{N}$.

**Main declarations**

- `Dynamics.extremumStackWithOps`, `Dynamics.extremumStack`, `Dynamics.extremumStack_singleton`, `Dynamics.extremumStack_snoc`, `Dynamics.extremumStack_cons`, `Dynamics.currentLevel_extremumStack`: terminal extremum stack on nonempty words.
- `Dynamics.extremumStackTrajectory`, `Dynamics.extremumStackTrajectory_zero`, `Dynamics.extremumStackTrajectory_succ`, `Dynamics.currentLevel_extremumStackTrajectory`, `Dynamics.extremumStack_prefix_ofFn`, `Dynamics.extremumStackTrajectory_last`: online stack trajectory along finite sequences.
- `Dynamics.ExtremumStack.mapOrderEmbedding`, `Dynamics.mapOrderEmbedding_extremumStack`, `Dynamics.PreisachGrid.toOrderEmbeddingReal`, `Dynamics.ExtremumStack.toReal`, `Dynamics.ExtremumStack.toReal_eq_mapOrderEmbedding`, `Dynamics.ExtremumStack.toReal_extremumStack`, `Dynamics.ExtremumStack.mem_pairs_toReal_bounds`: order-embedding naturality and real grid projection.

**Sources**: [Mayergoyz 1991](https://doi.org/10.1007/978-1-4612-3028-1), *Mathematical Models of Hysteresis*; [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*; [Visintin 1994](https://doi.org/10.1007/978-3-662-11557-2), *Differential Models of Hysteresis*


### Staircase Active Region and Mayergoyz's Wiping-Out Theorem

`PaperLib.Dynamics.HybridSystem.Preisach.Staircase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Preisach/Staircase.lean) · 17 public theorems · 3 definitions · 499 lines

Geometric staircase region $A(\Pi) \subseteq \mathcal{T}$ determined by an alternating extremum stack and Mayergoyz's wiping-out theorem showing that the continuous Preisach operator factors completely through the extremum stack:

1. **Staircase active region (`Dynamics.inStaircase`, `Dynamics.staircaseRegion`)**: union of horizontal strips $\{(\alpha, \beta) \in \mathcal{T} : m_{i-1} < \beta \le m_i,\; \alpha < M_i\}$ (with $m_0 = -\infty$), its Borel measurability `Dynamics.measurableSet_staircaseRegion`, and the stack-indexed Preisach functional `Dynamics.preisachStackEval`.
2. **Mayergoyz's wiping-out theorem**:
- Pointwise relay coincidence `Dynamics.preisachRelay_eq_true_iff_mem_staircaseRegion`: for every nonempty input word $w \in \mathbb{R}^+$ and $(\alpha, \beta) \in \mathcal{T}$, $\hat{\gamma}_{\alpha,\beta}[w] = 1 \iff (\alpha, \beta) \in A(\Pi(w))$.
- Active set equality `Dynamics.activeRelaySet_eq_staircaseRegion` and trajectory version `Dynamics.activeRelaySet_trajectory_eq_staircaseRegion`.
- Operator factorization `Dynamics.preisachOperator_eq_preisachStackEval`, `Dynamics.preisachOperator_grid_eq_preisachStackEval`, and `Dynamics.preisachOperator_trajectory_eq_preisachStackEval`: $\mathcal{P}(\mu, u_{0:t}) = F_\mu(\Pi_t)$.

**Main declarations**

- `Dynamics.inStaircase`, `Dynamics.inStaircase_def`, `Dynamics.inStaircase_nil`, `Dynamics.inStaircase_cons`, `Dynamics.inStaircase_append`, `Dynamics.staircaseRegion`, `Dynamics.staircaseRegion_def`, `Dynamics.mem_staircaseRegion_iff`, `Dynamics.staircaseRegion_subset_preisachTriangle`, `Dynamics.measurableSet_staircaseRegion`: staircase active region in $\mathcal{T}$.
- `Dynamics.preisachStackEval`, `Dynamics.preisachStackEval_def`: stack-indexed Preisach functional $F_\mu(\Pi) = \int_{A(\Pi)} \mu\,d\alpha\,d\beta$.
- `Dynamics.preisachRelay_eq_true_iff_inStaircase`, `Dynamics.preisachRelay_eq_true_iff_mem_staircaseRegion`, `Dynamics.preisachRelay_trajectory_eq_true_iff_mem_staircaseRegion`, `Dynamics.activeRelaySet_eq_staircaseRegion`, `Dynamics.activeRelaySet_trajectory_eq_staircaseRegion`, `Dynamics.preisachOperator_eq_preisachStackEval`, `Dynamics.preisachOperator_grid_eq_preisachStackEval`, `Dynamics.preisachOperator_trajectory_eq_preisachStackEval`: Mayergoyz's wiping-out theorem.

**Sources**: [Mayergoyz 1991](https://doi.org/10.1007/978-1-4612-3028-1), *Mathematical Models of Hysteresis*; [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*; [Visintin 1994](https://doi.org/10.1007/978-3-662-11557-2), *Differential Models of Hysteresis*


### Extremum Stack Uniqueness, Indicator Decoder, Finiteness, and Canonical Words

`PaperLib.Dynamics.HybridSystem.Preisach.StaircaseUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Preisach/StaircaseUniqueness.lean) · 11 public theorems · 10 definitions · 950 lines

Uniqueness, reconstruction, finiteness, and canonical alternating word representations for the Preisach alternating extremum stack:

1. **Pair-membership uniqueness (`Dynamics.ExtremumStack.ext_mem_pairs`)**: two alternating extremum stacks containing the exact same set of `(M, m)` pairs are equal.
2. **Staircase region uniqueness (`Dynamics.ExtremumStack.ext_staircaseRegion`, `Dynamics.ExtremumStack.ext_staircaseRegion_grid`)**: two stacks with thresholds in $[0, 1]$ (in particular, discrete grid stacks in `ExtremumStack (PreisachGrid L)`) inducing identical staircase active regions $A(\Pi_1) = A(\Pi_2)$ are equal.
3. **Indicator decoder and finiteness (`Dynamics.stackOfIndicators`, `Dynamics.stackOfIndicators_pairs`, `Dynamics.mem_pairs_of_stackOfIndicators_eq_some`)**: computable reconstruction of `s : ExtremumStack α` from its indicator family $\{\mathbf{1}_{(M, m) \in s}\}_{(M, m) \in \alpha^2}$ and `Fintype (ExtremumStack α)` over finite alphabets.
4. **Canonical alternating word surjectivity (`Dynamics.ExtremumStack.canonicalWord`, `Dynamics.extremumStack_canonicalWord`, `Dynamics.surjective_extremumStack`)**: explicit right inverse $s \mapsto w(s)$ satisfying $\Pi(w(s)) = s$ for every $s : \mathrm{ExtremumStack}\,\alpha$.

**Main declarations**

- `Dynamics.ExtremumStack.ext_mem_pairs`: pair-membership uniqueness of alternating extremum stacks.
- `Dynamics.ExtremumStack.ext_staircaseRegion`, `Dynamics.ExtremumStack.ext_staircaseRegion_grid`: staircase active region uniqueness.
- `Dynamics.stackPairRel`, `Dynamics.stackFromList?`, `Dynamics.equivValidFinset`: canonical pair order, list validator, and equivalence with valid sorted pair sets.
- `Dynamics.stackOfIndicators`, `Dynamics.stackOfIndicators_def`, `Dynamics.stackOfIndicators_pairs`, `Dynamics.mem_pairs_of_stackOfIndicators_eq_some`: indicator-family stack reconstruction and finite cardinality.
- `Dynamics.ExtremumStack.canonicalWord`, `Dynamics.ExtremumStack.canonicalWord_def`, `Dynamics.ExtremumStack.canonicalWord_singleton`, `Dynamics.extremumStack_canonicalWord`, `Dynamics.surjective_extremumStack`: canonical alternating word right inverse and surjectivity.

**Sources**: [Mayergoyz 1991](https://doi.org/10.1007/978-1-4612-3028-1), *Mathematical Models of Hysteresis*; [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*


### Nonempty Finite Input Words for Discrete-Time Hysteresis

`PaperLib.Dynamics.HybridSystem.Preisach.Word` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Preisach/Word.lean) · 49 public theorems · 11 definitions · 462 lines

Nonempty finite input words `Dynamics.NonemptyWord α` over an alphabet `α`, serving as the domain for discrete-time rate-independent functionals and sequential Preisach stack evaluation:

1. **Constructors and projections (`Dynamics.NonemptyWord`)**: `singleton`, `cons`, `snoc`, `ofFn`, `prefix`, `map`, `toRealWord`, `length`, and `getLast` with complete `_def` and `@[simp, grind =]` APIs.
2. **Prefix and induction structure**: `prefix_zero`, `prefix_of_length_le`, `prefix_length_sub_one`, `prefix_succ`, `prefix_ofFn_last`, `prefix_ofFn_succ`, and the snoc-induction principle `NonemptyWord.snocInduction`.
3. **Encodability and denumerability**: `NonemptyWord.equivProdList`, `Encodable`, `Primcodable`, `Infinite`, and `Denumerable` instances for `NonemptyWord α` and for discrete stack pair lists `List (PreisachGrid L × PreisachGrid L)`.

**Main declarations**

- `Dynamics.NonemptyWord`, `Dynamics.NonemptyWord.singleton`, `Dynamics.NonemptyWord.cons`, `Dynamics.NonemptyWord.snoc`, `Dynamics.NonemptyWord.ofFn`, `Dynamics.NonemptyWord.prefix`, `Dynamics.NonemptyWord.map`, `Dynamics.NonemptyWord.toRealWord`, `Dynamics.NonemptyWord.length`, `Dynamics.NonemptyWord.getLast`: nonempty input words and operations.
- `Dynamics.NonemptyWord.prefix_zero`, `Dynamics.NonemptyWord.prefix_of_length_le`, `Dynamics.NonemptyWord.prefix_length_sub_one`, `Dynamics.NonemptyWord.prefix_succ`, `Dynamics.NonemptyWord.prefix_ofFn_last`, `Dynamics.NonemptyWord.prefix_ofFn_succ`, `Dynamics.NonemptyWord.snocInduction`: prefix decomposition and snoc induction.
- `Dynamics.NonemptyWord.equivProdList`: canonical equivalence `NonemptyWord α ≃ α × List α` and derived `Primcodable` / `Denumerable` instances.

**Sources**: [Brokate & Sprekels 1996](https://doi.org/10.1007/978-1-4612-4048-8), *Hysteresis and Phase Transitions*; [Mayergoyz 1991](https://doi.org/10.1007/978-1-4612-3028-1), *Mathematical Models of Hysteresis*


### Graphical Prefix Compactness and Semiglobal Practical Robust $\mathcal{KL}$-Stability

`PaperLib.Dynamics.HybridSystem.RobustStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/RobustStability.lean) · 7 public theorems · 0 definitions · 1,375 lines

Graphical prefix compactness and semiglobal practical robust $\mathcal{KL}$-stability for hybrid inclusions:

1. **Graphical prefix compactness**: `Dynamics.HybridInclusion.exists_subseq_prefix_caratheodoryLimit` extracts a Carathéodory limit solution on a compact hybrid prefix from uniformly bounded $\rho_n$-perturbed Carathéodory solutions with $\rho_n \to 0$ via finite-slice rescaling, Arzelà–Ascoli subsequence extraction, and convex set-averaging under `SatisfiesBasicConditions`.
2. **Semiglobal practical robust $\mathcal{KL}$-stability**: `Dynamics.HybridInclusion.robust_kl_bound_of_basin_enlarge` proves that on any open subset $B \subseteq E$ carrying a proper indicator $\omega$ of $A$ on $B$, nominal Carathéodory $\mathcal{KL}$-stability on $B$ under `SatisfiesBasicConditions` implies semiglobal practical $\mathcal{KL}$-stability for $\mathcal{H}_\delta$: for every compact $K \subseteq B$ and every $\kappa > 0$, there exists $\delta > 0$ such that all Carathéodory solutions of `H.enlarge δ` starting in $K$ remain in $B$ and satisfy $\omega(\varphi(t, j)) \le \beta(\omega(\varphi(0, 0)), t + j) + \kappa$.
3. **State-dependent, global, and deterministic corollaries**: `Dynamics.HybridInclusion.robust_kl_bound_of_enlargeState` and `Dynamics.HybridInclusion.robust_kl_bound_of_scaled_continuous` extend practical robustness to state-dependent enlargements `H.enlargeState ρ`, while `Dynamics.HybridInclusion.exists_pos_delta_enlarge_kl_bound_univ`, `Dynamics.HybridInclusion.exists_pos_delta_enlarge_infDist_kl_bound`, and `Dynamics.HybridInclusion.exists_pos_delta_enlarge_infDist_kl_bound_ofDeterministic` specialize to global Euclidean distance bounds from `IsCaratheodoryUGpAS` and classical `IsUGpAS`.

**Main declarations**

- `Dynamics.HybridInclusion.exists_subseq_prefix_caratheodoryLimit`
- `Dynamics.HybridInclusion.robust_kl_bound_of_basin_enlarge`
- `Dynamics.HybridInclusion.robust_kl_bound_of_enlargeState`
- `Dynamics.HybridInclusion.robust_kl_bound_of_scaled_continuous`
- `Dynamics.HybridInclusion.exists_pos_delta_enlarge_kl_bound_univ`
- `Dynamics.HybridInclusion.exists_pos_delta_enlarge_infDist_kl_bound`
- `Dynamics.HybridInclusion.exists_pos_delta_enlarge_infDist_kl_bound_ofDeterministic`

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Goebel & Teel 2006](https://doi.org/10.1016/j.automatica.2005.12.019), *Solutions to hybrid inclusions via set and graphical convergence with stability theory applications*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Hybrid Stability, Proper Indicators, Relaxed Class $\mathcal{KL}$, and Lyapunov UGpAS

`PaperLib.Dynamics.HybridSystem.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/Stability.lean) · 83 public theorems · 10 definitions · 1,476 lines

Flags: 1 formalization caveat

Asymptotic stability and Lyapunov theory for hybrid inclusions:

1. **Relaxed class $\mathcal{KL}$ functions (`Dynamics.IsRelaxedClassKL`)**: nonnegative $\beta : \mathbb{R}_{\ge 0} \times \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ that is nondecreasing in its first argument with $\lim_{r \to 0^+} \beta(r, s) = 0$ and nonincreasing in its second argument with $\lim_{s \to \infty} \beta(r, s) = 0$. Includes `ODE.IsClassKL.isRelaxedClassKL`, closure laws, and the strict separation witness `Dynamics.exists_isRelaxedClassKL_not_isClassKL`.
2. **Proper indicators (`Dynamics.IsProperIndicatorOn`)**: continuous nonnegative functions $\omega$ on $B$ vanishing precisely on $A \cap B$ with compact sublevel sets $\{x \in B \mid \omega(x) \le c\}$, sublevel metric separation bounds, convergence transfer, and proper-space validation `Dynamics.isProperIndicatorOn_infDist_univ` for `Metric.infDist · A`.
3. **Hybrid stability predicates, class-$\mathcal{KL}$ characterization, and basin of pre-attraction**: `Dynamics.HybridInclusion.IsUniformlyGloballyStable`, `Dynamics.HybridInclusion.IsUniformlyGloballyPreAttractive`, `Dynamics.HybridInclusion.IsUGpAS`, `Dynamics.HybridInclusion.IsKLStableOn`, the equivalence `Dynamics.HybridInclusion.isUGpAS_iff_isKLStableOn_univ`, and the basin of pre-attraction `Dynamics.HybridInclusion.basinOfPreAttraction` with forward invariance for deterministic systems and global equality `basinOfPreAttraction_eq_univ_of_isUGpAS`.
4. **Hybrid Lyapunov UGpAS theorems**:
- Strict flow-and-jump Lyapunov UGpAS (`Dynamics.HybridInclusion.isUGpAS_of_lyapunov`).
- Nonincreasing-with-window-decay Lyapunov UGpAS (`Dynamics.HybridInclusion.isUGpAS_of_nonincreasing_window_lyapunov`, `Dynamics.HybridInclusion.isUGpAS_of_fderiv_nonpos_window_lyapunov`), covering sampled-data and timer-resetting hybrid systems without strict flow or jump decay at every instant.
5. **Non-vacuity, non-tautology, and separation witnesses**: `[Nontrivial]` witnesses on $\mathbb{R}$ and $\mathbb{R} \times \mathbb{R}$ for every new predicate.

**Main declarations**

- `Dynamics.IsRelaxedClassKL`, `ODE.IsClassKL.isRelaxedClassKL`, `Dynamics.exists_isRelaxedClassKL_not_isClassKL`.
- `Dynamics.IsProperIndicatorOn`, `Dynamics.IsProperIndicatorOn.exists_pos_le_of_le_infDist`, `Dynamics.IsProperIndicatorOn.tendsto_infDist_zero_of_tendsto_zero`, `Dynamics.isProperIndicatorOn_infDist_univ`.
- `Dynamics.HybridInclusion.IsUniformlyGloballyStable`, `Dynamics.HybridInclusion.IsUniformlyGloballyPreAttractive`, `Dynamics.HybridInclusion.IsUGpAS`, `Dynamics.HybridInclusion.IsKLStableOn`, `Dynamics.HybridInclusion.isUGpAS_iff_isKLStableOn_univ`, `Dynamics.HybridInclusion.basinOfPreAttraction`, `Dynamics.HybridInclusion.isForwardInvariant_basinOfPreAttraction_ofDeterministic`, `Dynamics.HybridInclusion.basinOfPreAttraction_eq_univ_of_isUGpAS`.
- `Dynamics.invClassKInf`, `Dynamics.IsHybridTimeDomain.antitone_along`, `Dynamics.IsHybridTimeDomain.exists_step_le_add`, `Dynamics.HybridInclusion.isUGpAS_of_lyapunov`, `Dynamics.HybridInclusion.isUGpAS_of_nonincreasing_window_lyapunov`, `Dynamics.HybridInclusion.isUGpAS_of_fderiv_nonpos_window_lyapunov`.

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Goebel & Teel 2006](https://doi.org/10.1016/j.automatica.2005.12.019), *Solutions to hybrid inclusions via set and graphical convergence with stability theory applications*; [Haddad, Chellaboina & Nersesov 2006](https://doi.org/10.1515/9781400865246), *Impulsive and Hybrid Dynamical Systems: Stability, Dissipativity, and Control*


### Hybrid Time Domains, Event Schedules, and Average Dwell Time

`PaperLib.Dynamics.HybridSystem.TimeDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/TimeDomain.lean) · 102 public theorems · 17 definitions · 965 lines

Flags: 2 formalization caveats

Foundational time-domain and event-schedule theory for hybrid systems (Goebel–Sanfelice–Teel, Hespanha–Morse), proved under standard Lean axioms:

1. **Hybrid time slices and hybrid time domains**: `PaperLib.Dynamics.hybridTimeSlice` extracts the continuous-time interval at jump epoch $j \in \mathbb{N}$, and `PaperLib.Dynamics.IsHybridTimeDomain` characterizes subsets $E \subseteq \mathbb{R} \times \mathbb{N}$ whose time coordinates are nonnegative, whose continuous times are nondecreasing across epochs ($j_1 < j_2 \implies t_1 \le t_2$), and whose prefix truncations $E \cap ([0, T] \times \{0, \dots, J\})$ decompose into nondecreasing closed flow intervals $[\tau_j, \tau_{j+1}] \times \{j\}$. Slices of hybrid time domains are order-connected and convex, contain open intervals $(a, b)$ in their interior, and support step-propagation induction (`PaperLib.Dynamics.IsHybridTimeDomain.prop_of_mem`). Canonical complete extremes (`PaperLib.Dynamics.pureFlowTimeDomain`, `PaperLib.Dynamics.pureJumpTimeDomain`, `PaperLib.Dynamics.IsCompleteHybridTimeDomain`) and negative witnesses (including branching unions that fail cross-epoch monotonicity) are established.
2. **Event schedules and canonical hybrid time domains**: a monotone event schedule (`PaperLib.Dynamics.IsEventSchedule`) anchored at $\tau_0 = 0$ generates the infinite-jump domain `PaperLib.Dynamics.eventTimeDomain`, the finitely-many-jumps unbounded-flow domain `PaperLib.Dynamics.unboundedFlowTimeDomain`, and the bounded domain `PaperLib.Dynamics.compactHybridTimeDomain`.
3. **Zeno schedules, dwell time, and average dwell time**: `PaperLib.Dynamics.IsZenoSchedule` characterizes bounded event schedules converging to their finite accumulation time `PaperLib.Dynamics.zenoTime`, paired with the divergence dichotomy `PaperLib.Dynamics.IsEventSchedule.isZenoSchedule_iff_not_tendsto_atTop` and geometric Zeno witness `PaperLib.Dynamics.geomZenoSchedule`. Uniform dwell time (`PaperLib.Dynamics.HasDwellTime`) and Hespanha–Morse average dwell time (`PaperLib.Dynamics.HasAverageDwellTime`) exclude Zeno behavior, bound the active epoch `PaperLib.Dynamics.activeEpoch` and elapsed jump count `PaperLib.Dynamics.jumpCountOn` (`PaperLib.Dynamics.HasAverageDwellTime.jumpCountOn_le`), and are strictly separated by `PaperLib.Dynamics.burstySchedule`.

**Main declarations**

- `PaperLib.Dynamics.hybridTimeSlice`, `PaperLib.Dynamics.IsHybridTimeDomain`, `PaperLib.Dynamics.IsHybridTimeDomain.prop_of_mem`, `PaperLib.Dynamics.pureFlowTimeDomain`, `PaperLib.Dynamics.pureJumpTimeDomain`, `PaperLib.Dynamics.IsCompleteHybridTimeDomain`: hybrid time slices, hybrid time domains, hybrid induction, pure-flow and pure-jump domains, and completeness.
- `PaperLib.Dynamics.IsEventSchedule`, `PaperLib.Dynamics.eventTimeDomain`, `PaperLib.Dynamics.unboundedFlowTimeDomain`, `PaperLib.Dynamics.compactHybridTimeDomain`: monotone event schedules and generated hybrid time domains.
- `PaperLib.Dynamics.IsZenoSchedule`, `PaperLib.Dynamics.zenoTime`, `PaperLib.Dynamics.IsEventSchedule.isZenoSchedule_iff_not_tendsto_atTop`, `PaperLib.Dynamics.geomZenoSchedule`: Zeno schedules, Zeno accumulation time, divergence dichotomy, and geometric Zeno witness.
- `PaperLib.Dynamics.HasDwellTime`, `PaperLib.Dynamics.HasAverageDwellTime`, `PaperLib.Dynamics.activeEpoch`, `PaperLib.Dynamics.jumpCountOn`, `PaperLib.Dynamics.HasAverageDwellTime.jumpCountOn_le`, `PaperLib.Dynamics.burstySchedule`: uniform and average dwell time, active epoch and interval jump counts, continuous-time jump-count bound, and strict separation witness.

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Zhao, Zhang, Shi & Liu 2011](https://doi.org/10.1109/tac.2011.2178629), *Stability and Stabilization of Switched Linear Systems With Mode-Dependent Average Dwell Time*; [Haddad, Chellaboina & Nersesov 2006](https://doi.org/10.1515/9781400865246), *Impulsive and Hybrid Dynamical Systems: Stability, Dissipativity, and Control*


### Time-Varying and Finite-Time Vanishing Hybrid Perturbations and Sharpness Counterexamples

`PaperLib.Dynamics.HybridSystem.VanishingPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HybridSystem/VanishingPerturbation.lean) · 17 public theorems · 2 definitions · 888 lines

Trajectory-level time-varying hybrid perturbations, finite-horizon vanishing-perturbation recovery of nominal asymptotic stability, and sharpness counterexamples to semiglobal practical robust $\mathcal{KL}$-stability:

1. **Time-varying hybrid perturbation trajectories**: `Dynamics.HybridInclusion.IsTimeVaryingEnlargedSolution` and `Dynamics.HybridInclusion.IsTimeVaryingCaratheodorySolution` formalize hybrid arcs evolving under hybrid-time-dependent perturbation radii $\delta(t, j) \ge 0$, with uniform-bound bridges to `H.enlarge δ_max` and post-horizon nominal shift lemmas (`shiftHybridDomain_nominal`).
2. **Finite-time vanishing perturbations and asymptotic recovery**: `Dynamics.HybridInclusion.kl_bound_after_horizon_of_vanishing`, `Dynamics.HybridInclusion.tendsto_infDist_zero_of_vanishing_from`, `Dynamics.HybridInclusion.tendsto_infDist_zero_of_vanishing`, and `Dynamics.HybridInclusion.tendsto_infDist_zero_of_vanishing_classical` prove that if $\delta(t, j) = 0$ after a hybrid horizon for a system satisfying `SatisfiesBasicConditions` and nominal `IsCaratheodoryUGpAS A` (or `IsCaratheodoryKLStableOn`), then post-horizon trajectories obey exact nominal $\mathcal{KL}$ decay and converge to $A$ as $t + j \to \infty$.
3. **Hypothesis-sharpness counterexamples**:
- `Dynamics.HybridInclusion.not_robust_kl_without_basicConditions`: dense rational-spike hybrid inclusion on `ℝ`, whose nominal Carathéodory trajectories decay exponentially to `{0}` yet whose $\delta$-enlargement admits `φ(t, 0) = t` starting from `0 ∈ {0}` for every $\delta > 0$.
- `Dynamics.HybridInclusion.not_global_delta_kl_of_saturating_flow`: the smooth system $\dot{x} = -x / (1 + x^2)$ on `ℝ` satisfies `SatisfiesBasicConditions` and `IsUGpAS {0}`, yet admits no single global $\delta > 0$ valid simultaneously across all $x_0 \in \mathbb{R}$, demonstrating sharpness of compact initial-set quantification $K$.

**Main declarations**

- `Dynamics.HybridInclusion.IsTimeVaryingEnlargedSolution`, `Dynamics.HybridInclusion.IsTimeVaryingCaratheodorySolution`, `Dynamics.HybridInclusion.IsTimeVaryingCaratheodorySolution.shiftHybridDomain_nominal`, `Dynamics.HybridInclusion.IsTimeVaryingEnlargedSolution.shiftHybridDomain_nominal`.
- `Dynamics.HybridInclusion.kl_bound_after_horizon_of_vanishing`, `Dynamics.HybridInclusion.tendsto_infDist_zero_of_vanishing_from`, `Dynamics.HybridInclusion.tendsto_infDist_zero_of_vanishing`, `Dynamics.HybridInclusion.tendsto_infDist_zero_of_vanishing_classical`.
- `Dynamics.HybridInclusion.not_robust_kl_without_basicConditions`, `Dynamics.HybridInclusion.not_global_delta_kl_of_saturating_flow`.

**Sources**: [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Goebel & Teel 2006](https://doi.org/10.1016/j.automatica.2005.12.019), *Solutions to hybrid inclusions via set and graphical convergence with stability theory applications*


