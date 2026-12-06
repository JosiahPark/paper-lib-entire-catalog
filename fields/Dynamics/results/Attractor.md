# Attractor

Area `PaperLib.Dynamics.Attractor` of DeepMind's PaperLib: 27 modules, 958 public theorems, 194 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 9 | Sub-Cascade Attractors and Piecewise-Linear Sharpness (under standard Lean axioms) |
| `CocycleAttractor/AsymptoticTails` | 23 | $\ell^2$ Precompactness and Asymptotic Tails for Cocycles |
| `CocycleAttractor/Bebutov` | 44 | Bebutov Shift Dynamical Systems and Translation-Compact Functions |
| `CocycleAttractor/Cocycle` | 48 | Cocycles, Skew-Product Semigroups, and Compact Global Attractors |
| `CocycleAttractor/CompactOde` | 25 | Local Mild Solutions and Continuation over Compact Base Flows |
| `Continuity` | 39 | Discrete Metric Attractors and Generic Parameter Continuity |
| `Defs` | 41 | Domain-Restricted Discrete Attractors and Period-Doubling Cascade Carriers |
| `DelayEmbeddingDensity` | 2 | Observable Density for Discrete Takens Delay Embeddings |
| `DifferentialEmbeddingDensity` | 4 | Observable Density for Differential Takens Embeddings |
| `DifferentialReconstruction` | 33 | Differential Reconstruction and Equivariant Flow Derivatives on Smooth Manifolds |
| `EquilibriumGenericity` | 4 | Genericity of Nondegenerate Equilibria with Cyclic Linearizations |
| `GlobalAttractorLyapunovConley/GlobalAttractorConley` | 79 | Dissipative Semiflows, Global Attractors, LaSalle Structure, and Conley Lyapunov Theory |
| `KellerSegelTuringLyapunov/TuringChemotaxisVirial` | 23 | Planar Keller–Segel Weak PDE, Second-Moment Virial Collapse, and Critical-Mass Witnesses |
| `KellerSegelTuringLyapunov/TuringInstabilityEnergy` | 39 | Two-Species Turing Instability, Keller–Segel Free-Energy Scaling, and Discrete Log-HLS |
| `Kneading` | 108 | Milnor--Thurston Kneading Symbolic Dynamics |
| `LocalPerturbation` | 12 | Local Chart Scalar, Vector Field, and Diffeomorphism Perturbations |
| `LogisticCascade` | 15 | Hyperbolic Density and Period-Doubling Cascades of the Logistic Family |
| `MilnorAttractor` | 79 | Basins of Attraction, Topological Attractors, and Milnor Attractors for Flows |
| `ParametricAvoidance` | 10 | Parametric Avoidance and Krylov Perturbation Lemmas |
| `PeriodicPointGenericity` | 6 | Genericity of Nondegenerate and Cyclic Periodic Points |
| `PullbackAttractor/Basic` | 60 | Nonautonomous Processes and Pullback Attractors |
| `PullbackAttractor/Defs` | 95 | Non-Autonomous Processes, Invariant Families, and Pullback Attraction Concepts |
| `PullbackAttractor/ScalarComparison` | 24 | Continuation, Monotone Blow-Up, and Comparison for Scalar Maximal Flows |
| `PullbackAttractor/ScalarFlow` | 71 | Maximal Local Flows for Non-Autonomous Scalar Equations |
| `PullbackAttractor/Stability` | 29 | Local versus Global Pullback Attraction, Lyapunov Stability, and Connected Pullback Attractors |
| `ReconstructionContinuity` | 15 | Continuity and Openness of Differential and Delay Reconstruction Maps |
| `TakensEmbedding` | 21 | Takens Delay and Differential Embedding Theorems |

### Sub-Cascade Attractors and Piecewise-Linear Sharpness (under standard Lean axioms)

`PaperLib.Dynamics.Attractor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/Basic.lean) · 9 public theorems · 1 definitions · 627 lines

Flags: 1 formalization caveat

This module (under standard Lean axioms) proves unconditional base cases for the logistic period-doubling cascade on $[0, 3]$ and $(3, 1 + \sqrt{6})$ together with a hypothesis-sharpness counterexample for the piecewise-linear tent family:

1. **Fixed-point sub-cascade on $[0, 3]$ and hyperbolic density on $[0, 3]$**:
- Exact quartic factorization of $L_r^{[2]}(x) - x$ and Coppel's theorem consequence `Dynamics.periodicPts_logisticMap_inter_Icc_eq_fixedPoints` ($0 \le r \le 3$);
- Existence and Hausdorff continuity of `{Dynamics.logisticSubthreeFixedPt r}` across all of $[0, 3]$ (including the non-hyperbolic transcritical parameter $r = 1$ and cubic period-doubling parameter $r = 3$), establishing `Set.Icc 0 3 ⊆ Dynamics.logisticPeriodicParamSet` and `Set.Icc 0 3 ⊆ closure Dynamics.logisticHyperbolicParamSet`.
2. **Hyperbolic period-$2$ attractor on $(3, 1 + \sqrt{6})$**: `Dynamics.isLogisticStablePeriodicAttractor_periodTwo`.
3. **Piecewise-linear tent sharpness**: `Dynamics.not_isDiscreteAttractorOn_tentMapFamily_of_finite`, proving that for every $s > 1$ and every finite $A \subseteq \mathbb{R}$, `Dynamics.tentMapFamily s` admits no finite `Dynamics.IsDiscreteAttractorOn (Set.Icc 0 1)` attractor.

**Main declarations**

- `Dynamics.logisticMap_iterate_two_sub_eq`, `Dynamics.periodicPts_logisticMap_inter_Icc_eq_fixedPoints`.
- `Dynamics.logisticSubthreeFixedPt`, `Dynamics.logisticSubthreeFixedPt_def`, `Dynamics.isLogisticStablePeriodicAttractor_subthree`, `Dynamics.Icc_zero_three_subset_logisticPeriodicParamSet`, `Dynamics.Icc_zero_three_subset_closure_logisticHyperbolicParamSet`, `Dynamics.continuousOn_hausdorffDist_logisticSubthreeFixedPt`.
- `Dynamics.isLogisticStablePeriodicAttractor_periodTwo`.
- `Dynamics.not_isDiscreteAttractorOn_tentMapFamily_of_finite`.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Milnor & Thurston 1988](https://doi.org/10.1007/bfb0082847), *On iterated maps of the interval*


### $\ell^2$ Precompactness and Asymptotic Tails for Cocycles

`PaperLib.Dynamics.Attractor.CocycleAttractor.AsymptoticTails` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/CocycleAttractor/AsymptoticTails.lean) · 23 public theorems · 1 definitions · 759 lines

This module establishes the Lusternik--Sobolev compactness criterion in $\ell^2$, introduces the asymptotic tails property for continuous cocycles valued in $\ell^2(\mathbb{Z})$, proves that a bounded absorbing set together with asymptotic tails implies asymptotic compactness of the skew-product semigroup, and provides concrete positive and negative witnesses:

1. **Lusternik--Sobolev compactness criterion (`PaperLib.lp.totallyBounded_iff_isBounded_and_tail_lt`, `PaperLib.lp.isCompact_closure_iff_isBounded_and_tail_lt`, `PaperLib.lp.totallyBounded_int_iff`, `PaperLib.lp.isCompact_closure_int_iff`)**: characterization of total boundedness and relative compactness in $\ell^2(\iota, \mathbb{R})$ by norm boundedness and uniform small tails, together with the $\mathbb{Z}$-indexed cutoff $|i| \ge N$ and tail-extraction corollaries for compact sets.
2. **Asymptotic tails property (`PaperLib.Dynamics.HasAsymptoticTails`)**: uniform decay of the $\ell^2$ tail $\sum_{|i| \ge k} |\varphi_i(t, v, y)|^2 < \varepsilon$ for $t \ge L$, $v \in K$, and $y \in Y$.
3. **Asymptotic compactness from asymptotic tails (`PaperLib.Dynamics.isCocycleAsymptoticallyCompact_of_hasAsymptoticTails`)**: over a nonempty compact metric base flow $(Y, \mathbb{R}, \sigma)$, any continuous cocycle on $\ell^2(\mathbb{Z})$ admitting a bounded absorbing set $K$ on which it has asymptotic tails is asymptotically compact, hence admits a compact global attractor (`PaperLib.Dynamics.exists_isCocycleCompactGlobalAttractor_of_hasAsymptoticTails`).
4. **Concrete witnesses**: compactness of the $\ell^2(\mathbb{Z})$ Hilbert cube $\{x \mid \forall i,\, |x_i| \le 2^{-|i|}\}$, boundedness and failure of total boundedness for the standard basis vectors $\{e_n \mid n \in \mathbb{Z}\}$, and positive/negative `PaperLib.Dynamics.HasAsymptoticTails` witnesses.

**Main declarations**

- `PaperLib.lp.norm_sq_eq_tsum`, `PaperLib.lp.tsum_compl_sq_eq_norm_sq_sub_sum`, `PaperLib.lp.tsum_compl_sq_eq_tsum_ite`, `PaperLib.lp.tsum_compl_sq_eq_norm_sub_sum_single_sq`
- `PaperLib.lp.totallyBounded_iff_isBounded_and_tail_lt`, `PaperLib.lp.isCompact_closure_iff_isBounded_and_tail_lt`, `PaperLib.lp.totallyBounded_int_iff`, `PaperLib.lp.isCompact_closure_int_iff`, `PaperLib.lp.exists_tail_lt_of_isCompact_closure_int`, `PaperLib.lp.exists_tail_lt_of_isCompact_int`
- `PaperLib.Dynamics.HasAsymptoticTails`, `PaperLib.Dynamics.hasAsymptoticTails_def`, `PaperLib.Dynamics.hasAsymptoticTails_iff`, `PaperLib.Dynamics.hasAsymptoticTails_iff_abs`, `PaperLib.Dynamics.HasAsymptoticTails.mono_set`, `PaperLib.Dynamics.hasAsymptoticTails_empty`
- `PaperLib.Dynamics.isCocycleAsymptoticallyCompact_of_hasAsymptoticTails`, `PaperLib.Dynamics.exists_isCocycleCompactGlobalAttractor_of_hasAsymptoticTails`
- `PaperLib.lp.isCompact_hilbertCube_int`, `PaperLib.lp.isBounded_range_single_int`, `PaperLib.lp.not_totallyBounded_range_single_int`, `PaperLib.lp.not_isCompact_closure_range_single_int`
- `PaperLib.Dynamics.hasAsymptoticTails_expContractionFlow_unit`, `PaperLib.Dynamics.not_hasAsymptoticTails_const_unit_closedBall`

**Sources**: [Bates, Lu & Wang 2001](https://doi.org/10.1142/s0218127401002031), *Attractors for lattice dynamical systems*; [Wang 1999](https://doi.org/10.1016/s0167-2789(98)00304-2), *Attractors for reaction-diffusion equations in unbounded domains*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Chepyzhov & Vishik 2002](https://doi.org/10.1090/coll/049), *Attractors for Equations of Mathematical Physics*


### Bebutov Shift Dynamical Systems and Translation-Compact Functions

`PaperLib.Dynamics.Attractor.CocycleAttractor.Bebutov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/CocycleAttractor/Bebutov.lean) · 44 public theorems · 7 definitions · 674 lines

This module formalizes the Bebutov metric on the continuous function space $C(\mathbb{R}, E)$, the Bebutov time-shift flow, translation hulls, translation-compact (Lagrange-stable) functions, and the Bochner--Bronsteyn--Sell--Sibirsky characterization together with canonical witnesses in $C(\mathbb{R}, \mathbb{R})$:

1. **Bebutov distance and metric (`PaperLib.ContinuousMap.bebutovDist`, `PaperLib.ContinuousMap.bebutovMetricSpace`)**: the truncated supremum distance $d_{\mathrm{Beb}}(f_1, f_2) = \sup_{L > 0} \min\{\sup_{|t| \le L} d_E(f_1(t), f_2(t)), L^{-1}\}$ for a pseudometric or metric target $E$, metric axioms, uniformity equivalence with the compact-convergence uniformity (`ContinuousMap.compactConvergenceUniformSpace`), convergence characterization `PaperLib.ContinuousMap.tendsto_bebutovDist_iff_tendsto`, and completeness when $E$ is complete.
2. **Bebutov shift flow, hull, and strict invariance (`PaperLib.Dynamics.bebutovShift`, `PaperLib.Dynamics.bebutovHull`, `PaperLib.Dynamics.bebutovHullFlow`)**: the jointly continuous $\mathbb{R}$-flow $(h, f) \mapsto (t \mapsto f(t + h))$ on $C(\mathbb{R}, E)$, the translation hull $H(f) = \overline{\{f^h \mid h \in \mathbb{R}\}}$, its strict invariance, the restricted hull flow, range-closure containment $\overline{g(\mathbb{R})} \subseteq \overline{f(\mathbb{R})}$, and pointwise norm bounds.
3. **Translation-compactness and Bochner--Bronsteyn--Sell--Sibirsky characterization (`PaperLib.Dynamics.IsTranslationCompact`, `PaperLib.Dynamics.isTranslationCompact_iff`)**: compactness of $H(f)$ in $C(\mathbb{R}, E)$ characterized on Hausdorff uniform spaces by compactness of $\overline{f(\mathbb{R})}$ together with uniform continuity of $f$ (and by total boundedness of $f(\mathbb{R})$ plus uniform continuity when $E$ is complete), together with range boundedness.
4. **Canonical witnesses**: $t \mapsto \sin t$ is translation-compact in $C(\mathbb{R}, \mathbb{R})$, while $\mathrm{id}_{\mathbb{R}}$ is uniformly continuous yet fails translation-compactness.

**Main declarations**

- `PaperLib.ContinuousMap.bebutovDist`, `PaperLib.ContinuousMap.bebutovDist_def`, `PaperLib.ContinuousMap.bebutovDist_nonneg`, `PaperLib.ContinuousMap.bebutovDist_self`, `PaperLib.ContinuousMap.bebutovDist_comm`, `PaperLib.ContinuousMap.bebutovDist_triangle`, `PaperLib.ContinuousMap.bebutovDist_eq_zero_iff`, `PaperLib.ContinuousMap.bebutovDist_le_iff`, `PaperLib.ContinuousMap.le_bebutovDist_of_mem_Icc`, `PaperLib.ContinuousMap.tendsto_bebutovDist_iff_tendsto`, `PaperLib.ContinuousMap.bebutovPseudoMetricSpace`, `PaperLib.ContinuousMap.bebutovMetricSpace`, `PaperLib.ContinuousMap.completeSpace_bebutovMetricSpace`: the Bebutov metric and compact-convergence equivalence.
- `PaperLib.Dynamics.bebutovShift`, `PaperLib.Dynamics.bebutovShift_apply`, `PaperLib.Dynamics.bebutovShift_apply_apply`: the continuous Bebutov shift flow on $C(\mathbb{R}, E)$.
- `PaperLib.Dynamics.bebutovHull`, `PaperLib.Dynamics.bebutovHull_def`, `PaperLib.Dynamics.mem_bebutovHull_self`, `PaperLib.Dynamics.bebutovShift_mem_bebutovHull`, `PaperLib.Dynamics.isInvariant_bebutovHull`, `PaperLib.Dynamics.isStrictlyInvariant_bebutovHull`, `PaperLib.Dynamics.bebutovHullFlow`, `PaperLib.Dynamics.range_subset_closure_range_of_mem_bebutovHull`, `PaperLib.Dynamics.norm_apply_le_of_mem_bebutovHull`: the Bebutov hull, its invariance and restricted flow, and range-closure / norm bounds.
- `PaperLib.Dynamics.IsTranslationCompact`, `PaperLib.Dynamics.isTranslationCompact_def`, `PaperLib.Dynamics.isTranslationCompact_iff_isCompact_bebutovHull`, `PaperLib.Dynamics.IsTranslationCompact.isCompact_bebutovHull`, `PaperLib.Dynamics.IsTranslationCompact.compactSpace_bebutovHull`, `PaperLib.Dynamics.IsTranslationCompact.isBounded_range`, `PaperLib.Dynamics.isTranslationCompact_iff`, `PaperLib.Dynamics.isTranslationCompact_iff_totallyBounded`: translation-compactness and the Bochner--Bronsteyn--Sell--Sibirsky characterization.
- `PaperLib.Dynamics.isTranslationCompact_sin`, `PaperLib.Dynamics.not_isTranslationCompact_id`: positive and negative witnesses in $C(\mathbb{R}, \mathbb{R})$.

**Sources**: [Sell 1971](https://openalex.org/W2002865886), *Topological Dynamics and Ordinary Differential Equations*; [Chepyzhov & Vishik 2002](https://doi.org/10.1090/coll/049), *Attractors for Equations of Mathematical Physics*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*


### Cocycles, Skew-Product Semigroups, and Compact Global Attractors

`PaperLib.Dynamics.Attractor.CocycleAttractor.Cocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/CocycleAttractor/Cocycle.lean) · 48 public theorems · 6 definitions · 874 lines

This module develops continuous-time cocycles over topological and metric flows and proves existence of compact global attractors via the skew-product semigroup reduction:

1. Continuous cocycles (`PaperLib.Dynamics.IsCocycle`), skew-product semigroups (`PaperLib.Dynamics.skewProductSemigroup`), dissipativity (`PaperLib.Dynamics.IsDissipativeCocycle`), forward-invariant asymptotic compactness (`PaperLib.Dynamics.IsForwardInvariantAsymptoticallyCompact`, `PaperLib.Dynamics.IsCocycleAsymptoticallyCompact`), and compact global attractors (`PaperLib.Dynamics.IsCocycleCompactGlobalAttractor`), with $\mathbb{R}_{\ge 0}^\infty$-to-$\mathbb{R}$ supremum Hausdorff semidistance bridges.
2. Continuity and semigroup laws for `PaperLib.Dynamics.skewProductSemigroup` and tail-orbit reduction for $B_1 = \overline{\bigcup_{t \ge L_0} S_t(\overline{K} \times Y)}$.
3. Existence of a compact global attractor $\{I_y\}_{y \in Y}$ with compact union, nonempty fibers when $W$ is nonempty, and uniform attraction of bounded sets.
4. Contraction witnesses ($\gamma > 0$) and stationary counterexamples ($\gamma = 0$) over $Y = \mathrm{Unit}$, including finite- vs. infinite-dimensional sharpness ($\ell^2(\mathbb{N})$).

**Main declarations**

- `PaperLib.Dynamics.IsCocycle`, `PaperLib.Dynamics.skewProductSemigroup`, `PaperLib.Dynamics.IsDissipativeCocycle`, `PaperLib.Dynamics.IsForwardInvariantAsymptoticallyCompact`, `PaperLib.Dynamics.IsCocycleAsymptoticallyCompact`, `PaperLib.Dynamics.IsCocycleCompactGlobalAttractor`
- `tendsto_iSup_hausdorffESemidist_cocycle_iff_tendsto_sSup_range_hausdorffSemidist` (in `PaperLib.Dynamics`)
- `PaperLib.Dynamics.IsCocycle.isContinuousSemigroup_skewProductSemigroup`, `exists_isCocycleCompactGlobalAttractor_of_isDissipative_of_isAsymptoticallyCompact` (in `PaperLib.Dynamics`)
- `PaperLib.Dynamics.isCocycleCompactGlobalAttractor_expContractionFlow_unit`, `PaperLib.Dynamics.not_isDissipativeCocycle_const_unit`, `PaperLib.Dynamics.not_isCocycleAsymptoticallyCompact_const_unit_of_infiniteDimensional`, `PaperLib.Dynamics.not_isCocycleAsymptoticallyCompact_const_unit_lp`

**Sources**: [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Chepyzhov & Vishik 2002](https://doi.org/10.1090/coll/049), *Attractors for Equations of Mathematical Physics*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*


### Local Mild Solutions and Continuation over Compact Base Flows

`PaperLib.Dynamics.Attractor.CocycleAttractor.CompactOde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/CocycleAttractor/CompactOde.lean) · 25 public theorems · 5 definitions · 1,254 lines

Uniform local existence, uniqueness, continuous dependence, and bounded global continuation for mild cocycle variation-of-constants problems driven by a continuous linear propagator `U` and a uniformly locally Lipschitz perturbation `F` over a compact continuous flow `(Y, ℝ, σ)`.

**Main declarations**

- `PaperLib.ODE.IsLinearPropagator`, `PaperLib.ODE.isLinearPropagator_def`, `PaperLib.ODE.isLinearPropagator_iff`, `PaperLib.ODE.IsLinearPropagator.id_zero`, `PaperLib.ODE.IsLinearPropagator.continuousOn`, `PaperLib.ODE.isLinearPropagator_const_id`: continuous linear propagators and their API.
- `PaperLib.ODE.IsUniformlyLocallyLipschitzOn`, `PaperLib.ODE.isUniformlyLocallyLipschitzOn_def`, `PaperLib.ODE.isUniformlyLocallyLipschitzOn_iff`: uniformly locally Lipschitz forcing maps on `Y × E`.
- `PaperLib.ODE.IsMildCocycleSolOn`, `PaperLib.ODE.isMildCocycleSolOn_def`, `PaperLib.ODE.isMildCocycleSolOn_iff`: mild variation-of-constants cocycle solutions on `[0, T]`.
- `PaperLib.ODE.eqOn_of_isMildCocycleSolOn`: Grönwall uniqueness of mild cocycle solutions on `[0, T]`.
- `PaperLib.ODE.exists_local_mild_cocycle_of_compactSpace`: uniform local existence, uniqueness, ball trapping, and joint continuity over compact base flows.
- `PaperLib.ODE.exists_maximal_mildCocycleSolOn_of_compactSpace`: maximal interval extension and bounded global continuation over compact base flows.
- `PaperLib.ODE.existsUnique_global_mild_cocycle_of_compactSpace`: global existence, uniqueness, cocycle property, and joint continuity on `[0, ∞) × E × Y` under a priori bounds and linear cocycle law.
- `PaperLib.ODE.isMildCocycleSolOn_id_iff`: equivalence with classical right/interval derivatives when `U = id`.
- `PaperLib.ODE.realTranslationFlow`, `PaperLib.ODE.not_exists_local_mild_cocycle_translationFlow`: non-compact counterexample showing compactness of `Y` is sharp.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Sell 1971](https://openalex.org/W2002865886), *Topological Dynamics and Ordinary Differential Equations*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*


### Discrete Metric Attractors and Generic Parameter Continuity

`PaperLib.Dynamics.Attractor.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/Continuity.lean) · 39 public theorems · 5 definitions · 852 lines

This module develops reusable discrete-time metric attractor theory, Hausdorff convergence of nested compact families, Hoang--Olson--Robinson / Glendinning--Simpson parameter continuity of attractors, and geometric Hausdorff and measure bounds:

1. **Discrete metric attractors**: dense forward orbits on subsets (`Dynamics.HasDenseForwardOrbitOn`), discrete metric attractors (`Dynamics.IsDiscreteAttractor`) with complete `@[simp]`/`_def`/`_iff` and projection APIs, and Birkhoff's transitivity theorem on compact metric subsets (`Dynamics.hasDenseForwardOrbitOn_of_topologicallyTransitive`).
2. **Nested compact Hausdorff convergence & `NonemptyCompacts` operations**: nonemptiness, compactness, and Hausdorff-metric convergence of antitone sequences of nonempty compact sets (`Dynamics.iInterNonemptyCompacts`, `Dynamics.tendsto_antitone_nonemptyCompacts_iInter`), together with continuity of binary/finite unions and parameter-dependent continuous images in `TopologicalSpace.NonemptyCompacts X`.
3. **Attractor continuation theory**: continuity of $n$-step trapping-region images (`Dynamics.continuous_iterateImageNonemptyCompacts`), continuity under uniform Hausdorff convergence (`Dynamics.continuous_of_tendstoUniformly_iterateImage`), and generic (comeagre / dense $G_\delta$) continuity of attractor families via Baire class one maps (`Dynamics.mem_residual_continuousAt_attractor`, `Dynamics.dense_continuousAt_attractor`).
4. **Geometric Hausdorff & measure bounds**: the 2D Euclidean area-to-frontier distance bound (`Dynamics.infDist_frontier_le_sqrt_volume_div_pi`) and the 1D interval-to-finite-set Hausdorff semidistance lower bound (`Dynamics.hausdorffSemidist_Icc_finset_ge`).
5. **Nontrivial concrete witnesses**: attracting contraction $x \mapsto \tfrac{1}{2} x$ on $\mathbb{R}$, non-attracting identity map on $\mathbb{R}$, and a constant parametric family witness.

**Main declarations**

- `Dynamics.HasDenseForwardOrbitOn`, `Dynamics.hasDenseForwardOrbitOn_def`, `Dynamics.hasDenseForwardOrbitOn_iff`, `Dynamics.HasDenseForwardOrbitOn.nonempty`, `Dynamics.hasDenseForwardOrbitOn_iff_exists_dense_subtype`.
- `Dynamics.IsDiscreteAttractor`, `Dynamics.isDiscreteAttractor_def`, `Dynamics.isDiscreteAttractor_iff`, `Dynamics.IsDiscreteAttractor.nonempty`, `Dynamics.IsDiscreteAttractor.isClosed`, `Dynamics.IsDiscreteAttractor.mapsTo`, `Dynamics.IsDiscreteAttractor.image_eq`, `Dynamics.IsDiscreteAttractor.toNonemptyCompacts`.
- `Dynamics.hasDenseForwardOrbitOn_of_topologicallyTransitive`.
- `Dynamics.nonempty_iInter_of_antitone_nonemptyCompacts`, `Dynamics.isCompact_iInter_of_antitone_nonemptyCompacts`, `Dynamics.iInterNonemptyCompacts`, `Dynamics.tendsto_antitone_nonemptyCompacts_iInter`, `Dynamics.tendsto_hausdorffDist_antitone_nonemptyCompacts_iInter`, `Dynamics.continuous_sup_nonemptyCompacts`, `Dynamics.continuous_finsetSup'_nonemptyCompacts`, `Dynamics.continuous_image_nonemptyCompacts`.
- `Dynamics.continuous_param_iterate`, `Dynamics.iterateImageNonemptyCompacts`, `Dynamics.continuous_iterateImageNonemptyCompacts`, `Dynamics.continuous_of_tendstoUniformly_iterateImage`, `Dynamics.continuous_of_uniform_hausdorffDist_iterateImage`, `Dynamics.mem_residual_continuousAt_of_tendsto_pointwise`, `Dynamics.dense_continuousAt_of_tendsto_pointwise`, `Dynamics.mem_residual_continuousAt_attractor`, `Dynamics.dense_continuousAt_attractor`.
- `Dynamics.infDist_frontier_le_sqrt_volume_div_pi`, `Dynamics.hausdorffSemidist_Icc_finset_ge`, `Dynamics.hausdorffDist_Icc_finset_ge`.
- `Dynamics.isDiscreteAttractor_zero_half_mul`, `Dynamics.not_isDiscreteAttractor_zero_id`, `Dynamics.exists_isDiscreteAttractor_real`, `Dynamics.exists_not_isDiscreteAttractor_real`, `Dynamics.continuous_const_attractor_family`.

**Sources**: [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Hoang, Olson & Robinson 2015](https://doi.org/10.1090/proc/12598), *On the continuity of global attractors*; [Milnor 1985](https://doi.org/10.1007/bf01212280), *On the concept of attractor*


### Domain-Restricted Discrete Attractors and Period-Doubling Cascade Carriers

`PaperLib.Dynamics.Attractor.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/Defs.lean) · 41 public theorems · 8 definitions · 762 lines

This module defines domain-restricted discrete metric attractors, proves dense-basin uniqueness and hyperbolic periodic-orbit attraction, and introduces saddle-node and period-doubling cascade carriers for the logistic family $L_r(x) = r x (1 - x)$:

1. **Domain-restricted discrete metric attractors (`Dynamics.IsDiscreteAttractorOn`)**: complete `_def`/`_iff` and projection APIs, global equivalence with `Dynamics.IsDiscreteAttractor` on `Set.univ`, dense-basin uniqueness (`Dynamics.IsDiscreteAttractorOn.eq_of_dense_basin`), characterization of finite discrete attractors as single periodic orbits (`Dynamics.IsDiscreteAttractorOn.exists_minimalPeriod_orbit_of_finite`), and sufficient conditions for hyperbolic periodic orbits (`Dynamics.isDiscreteAttractorOn_hyperbolic_periodicOrbit`).
2. **Saddle-node and logistic cascade carriers**: smooth non-degenerate saddle-node bifurcations of any period $k \ge 1$ (`Dynamics.HasSmoothNondegSaddleNode`), the derivative-only period $k > 1$ condition (`Dynamics.HasNondegSaddleNode`), stable periodic attractors of the logistic map (`Dynamics.IsLogisticStablePeriodicAttractor`), the periodic and hyperbolic parameter loci (`Dynamics.logisticPeriodicParamSet`, `Dynamics.logisticHyperbolicParamSet`), period-doubling cascades defined as the connected components of `Dynamics.logisticPeriodicParamSet` (`Dynamics.IsLogisticCascade`), and basic examples (`Dynamics.zero_mem_logisticHyperbolicParamSet`, `Dynamics.not_isDiscreteAttractorOn_id_singleton`).

**Main declarations**

- `Dynamics.IsDiscreteAttractorOn`, `Dynamics.isDiscreteAttractorOn_def`, `Dynamics.isDiscreteAttractorOn_iff`, `Dynamics.isDiscreteAttractorOn_univ_iff`, `Dynamics.IsDiscreteAttractorOn.eq_of_dense_basin`, `Dynamics.IsDiscreteAttractorOn.exists_minimalPeriod_orbit_of_finite`, `Dynamics.isDiscreteAttractorOn_hyperbolic_periodicOrbit`.
- `Dynamics.HasSmoothNondegSaddleNode`, `Dynamics.hasSmoothNondegSaddleNode_iff`, `Dynamics.HasNondegSaddleNode`, `Dynamics.hasNondegSaddleNode_def`, `Dynamics.hasNondegSaddleNode_iff`.
- `Dynamics.IsLogisticStablePeriodicAttractor`, `Dynamics.logisticPeriodicParamSet`, `Dynamics.logisticHyperbolicParamSet`, `Dynamics.logisticHyperbolicParamSet_subset_logisticPeriodicParamSet`, `Dynamics.IsLogisticCascade`, `Dynamics.IsLogisticCascade.ordConnected`, `Dynamics.IsLogisticCascade.eq_of_not_disjoint`.
- `Dynamics.zero_mem_logisticHyperbolicParamSet`, `Dynamics.not_isDiscreteAttractorOn_id_singleton`.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Milnor 1985](https://doi.org/10.1007/bf01212280), *On the concept of attractor*; [Hoang, Olson & Robinson 2015](https://doi.org/10.1090/proc/12598), *On the continuity of global attractors*


### Observable Density for Discrete Takens Delay Embeddings

`PaperLib.Dynamics.Attractor.DelayEmbeddingDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/DelayEmbeddingDensity.lean) · 2 public theorems · 5 definitions · 1,400 lines

This module proves the fixed-diffeomorphism observable density theorem for discrete Takens delay embeddings on a compact Hausdorff boundaryless smooth manifold `M`, completely under standard Lean axioms.

**Main results**

- `Dynamics.injective_mfderiv_delayTuple_of_orbit_covectors`: at a periodic point `x` of period `p ≥ 1`, injectivity of the shifted `m`-step orbit-observation map built from the pulled-back covectors `β r = (mvfderiv I h (φ^[r] x)) ∘ d(φ^[r])_x` and return differential `A = d(φ^[p])_x` implies injectivity of `mfderiv` of `delayTupleMap φ h m` at `φ^[j] x`.
- `Dynamics.dense_observable_delayTuple_isSmoothEmbedding`: fixed-diffeomorphism observable density for smooth `(2 * dim M + 1)`-step delay embeddings in the weak Whitney `C^∞` topology.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Sauer, Yorke & Casdagli 1991](https://doi.org/10.1007/bf01053745), *Embedology*


### Observable Density for Differential Takens Embeddings

`PaperLib.Dynamics.Attractor.DifferentialEmbeddingDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/DifferentialEmbeddingDensity.lean) · 4 public theorems · 6 definitions · 1,435 lines

This module establishes the fixed-vector-field observable density theorem for the differential reconstruction map on a compact boundaryless smooth manifold `M`, entirely under standard Lean axioms.

**Main results**

- `Dynamics.fderiv_iteratedSmoothLieDeriv_comp_extChartAt_symm_of_eq_zero`: at an equilibrium `X p = 0`, the chart differential of `L_X^k h` equals `(mvfderiv I h p) ∘ A_p^k`, where `A_p` is the Fréchet derivative of the chart pullback of `X` at `extChartAt I p p`.
- `Dynamics.injective_mfderiv_differentialReconstruction_of_cyclic_at_eq`: if `mvfderiv I h p` is cyclic for the equilibrium linearization `A_p` and `dim M ≤ m`, then `differentialReconstruction X h m` has injective differential at `p`.
- `Dynamics.isOpen_setOf_forall_injective_mfderiv_on_compact`: on any compact subset `K ⊆ M`, the locus of smooth maps `M → N` having injective differential at every point of `K` is open in the weak Whitney `C^∞` topology.
- `Dynamics.dense_observable_differentialReconstruction_isSmoothEmbedding`: fixed-vector-field observable density for smooth differential embeddings into `ℝ^{2d + 1}`.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Sauer, Yorke & Casdagli 1991](https://doi.org/10.1007/bf01053745), *Embedology*


### Differential Reconstruction and Equivariant Flow Derivatives on Smooth Manifolds

`PaperLib.Dynamics.Attractor.DifferentialReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/DifferentialReconstruction.lean) · 33 public theorems · 3 definitions · 669 lines

This module develops the differential reconstruction map associated to a smooth vector field `X` and a smooth scalar observable `h` on a smooth manifold `M`, together with its flow-derivative interpretation, canonical `C^∞` topology on smooth vector fields, equivariant parity symmetries, and sharpness / zero-dimensional Takens embedding results, entirely under standard Lean axioms.

**Main definitions**

- `Dynamics.iteratedSmoothLieDeriv`: the `k`-fold iterated Lie derivative `L_X^k h` of a smooth scalar function `h` along a smooth vector field `X`, defined as the `k`-th iterate of `TauCeti.vectorFieldDerivation X`.
- `Dynamics.differentialReconstruction`: the `m`-jet differential reconstruction map `x ↦ (h(x), L_X h(x), …, L_X^{m - 1} h(x))` valued in `EuclideanSpace ℝ (Fin m)`.
- `Dynamics.smoothVectorFieldTopology`: the canonical `C^∞` compact-open jet topology on smooth vector fields, built from `ContMDiffSection.frameTopology` on the canonical tangent bundle trivialization cover and proved independent of the covering frame.

**Main results**

- `Dynamics.contMDiff_differentialReconstruction`: the differential reconstruction map is smooth.
- `Dynamics.hasDerivAt_iteratedSmoothLieDeriv_comp_flowOf`, `Dynamics.iteratedDeriv_comp_flowOf_eq_iteratedSmoothLieDeriv`, `Dynamics.iteratedDeriv_comp_flowOf_zero_eq_differentialReconstruction`: for a complete smooth vector field, the coordinates of the differential reconstruction map equal the time derivatives of `t ↦ h (flowOf X t x)` at `t = 0`.
- `Dynamics.smoothVectorFieldTopology_eq_frameTopology` and `Dynamics.t2Space_smoothVectorFieldTopology`: cover-independence and Hausdorff separation for the canonical smooth vector field topology.
- `Dynamics.iteratedSmoothLieDeriv_comp_diffeomorph`, `Dynamics.differentialReconstruction_apply_of_parity`, and `Dynamics.not_injective_differentialReconstruction_of_evenParity`: equivariance of iterated Lie derivatives and differential reconstruction under a symmetry diffeomorphism preserving `X` and acting on `h` with parity `ε`, and failure of injectivity under nontrivial even symmetry.
- `Dynamics.not_injective_differentialReconstruction_const`: constant observables never yield injective differential reconstructions on nontrivial manifolds.
- `Dynamics.takens_differential_embedding_zeroDim`: on a compact boundaryless zero-dimensional manifold, pairs `(X, h)` whose differential reconstruction in `ℝ^{2d + 1} = ℝ^1` is a smooth embedding form an open and dense subset in the product of `smoothVectorFieldTopology` and `ContMDiffMap.manifoldWeakWhitneyTopology`.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*


### Genericity of Nondegenerate Equilibria with Cyclic Linearizations

`PaperLib.Dynamics.Attractor.EquilibriumGenericity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/EquilibriumGenericity.lean) · 4 public theorems · 3 definitions · 1,031 lines

This module proves openness and density of nondegenerate equilibria for smooth vector fields on compact boundaryless manifolds in `Dynamics.smoothVectorFieldTopology`, finiteness of the equilibrium set for nondegenerate vector fields, and density of smooth vector fields whose equilibria are nondegenerate, finite, and admit cyclic linearizations. All results are proved under standard Lean axioms.

**Main definitions**

- `Dynamics.IsNondegenerateEquilibria`: every zero `p` of a smooth vector field `X` has bijective coordinate derivative `fderiv ℝ (VectorField.mpullback 𝓘(ℝ, E) I (extChartAt I p).symm X) (extChartAt I p p)`.

**Main results**

- `Dynamics.finite_equilibria_of_isNondegenerateEquilibria`: a smooth vector field with nondegenerate equilibria on a compact boundaryless manifold has finitely many zeros.
- `Dynamics.isOpen_isNondegenerateEquilibria`: the set of smooth vector fields with nondegenerate equilibria is open in `Dynamics.smoothVectorFieldTopology`.
- `Dynamics.dense_finite_cyclic_equilibria`: smooth vector fields with nondegenerate, finite equilibria admitting cyclic covectors are dense in `Dynamics.smoothVectorFieldTopology`.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*


### Dissipative Semiflows, Global Attractors, LaSalle Structure, and Conley Lyapunov Theory

`PaperLib.Dynamics.Attractor.GlobalAttractorLyapunovConley.GlobalAttractorConley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/GlobalAttractorLyapunovConley/GlobalAttractorConley.lean) · 79 public theorems · 26 definitions · 1,400 lines

Topological and dissipative dynamical systems over metric spaces under standard Lean axioms.

**Main declarations**

- **Semiflows & ω-limit sets**: `ContinuousSemiflow`, `semiflowOmegaLimit`, `IsAsymptoticallyCompactOn`, `IsStrictlyInvariantSet`, `AttractsSet`.
- **Global attractors & LaSalle**: `IsBoundedAbsorbingSet`, `IsGlobalAttractorSet`, `IsEquilibrium`, `IsStrictLyapunovFunction`, `IsCompleteOrbit`, `alphaLimitSet`.
- **Conley chains & Lyapunov**: `IsEpsChain`, `ChainReachable`, `chainRecurrentSet`, `IsTrappingRegion`, `attractorOf`, `repellerOf`, `conleyPairLyapunov`.
- **Non-vacuity witnesses**: `exp(-t) * x` on `ℝ` with `V(x) = x^2`, `x ↦ x^2` on `[0, 1]`.

**Sources**: [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Conley 1978](https://doi.org/10.1090/cbms/038), *Isolated Invariant Sets and the Morse Index*; [Norton 1995](https://openalex.org/W1573152848), *The fundamental theorem of dynamical systems*


### Planar Keller–Segel Weak PDE, Second-Moment Virial Collapse, and Critical-Mass Witnesses

`PaperLib.Dynamics.Attractor.KellerSegelTuringLyapunov.TuringChemotaxisVirial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/KellerSegelTuringLyapunov/TuringChemotaxisVirial.lean) · 23 public theorems · 14 definitions · 1,398 lines

This module establishes, using standard Lean axioms:

1. The planar chemotactic drift kernel `K(x) = -(2π‖x‖²)⁻¹ x`, total mass, second spatial moment, critical mass `8π`, and virial symmetrization identity;
2. The genuine `C^2_c(ℝ²)` weak-solution formulation `IsPlanarKellerSegelWeakSolution`, smooth radial cutoff derivations of mass conservation and the exact second-moment virial identity, and supercritical `M > 8π` finite-time blowup and global nonexistence; and
3. Non-vacuous stationary critical-mass `8π` bubble weak-solution witnesses and negative linear heat-kernel sharpness witnesses.

**Main declarations**

- `planarChemotacticKernel`, `chemotacticGrad`, `chemotaxisMass`, `chemotaxisSecondMoment`, `kellerSegelCriticalMass`
- `IsPlanarKellerSegelWeakSolution`, `chemotaxisMass_eq_initial_of_weakSolution`, `kellerSegel_virial_symmetrization`, `kellerSegel_secondMoment_virialIdentity`
- `kellerSegel_criticalMass_eightPi_blowup`, `kellerSegel_no_global_solution_supercritical`
- `kellerSegelSteadyDensity`, `kellerSegelSteadyPotential`, `isPlanarKellerSegelWeakSolution_kellerSegelSteadyDensity`, `kellerSegel_heatKernel_virial_witnesses`, `not_isPlanarKellerSegelWeakSolution_heatKernel`

**Sources**: [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Keller & Segel 1970](https://doi.org/10.1016/0022-5193(70)90092-5), *Initiation of slime mold aggregation viewed as an instability*; [Jäger & Luckhaus 1992](https://doi.org/10.1090/s0002-9947-1992-1046835-6), *On explosions of solutions to a system of partial differential equations modelling chemotaxis*


### Two-Species Turing Instability, Keller–Segel Free-Energy Scaling, and Discrete Log-HLS

`PaperLib.Dynamics.Attractor.KellerSegelTuringLyapunov.TuringInstabilityEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/KellerSegelTuringLyapunov/TuringInstabilityEnergy.lean) · 39 public theorems · 11 definitions · 1,013 lines

This module establishes, using standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Two-species activator–inhibitor Turing diffusion-driven instability criteria, critical squared wavenumber minimization, exact unstable wavenumber bands `(k₋, k₊)`, and activator–inhibitor sign constraints;
2. Continuous planar Keller–Segel free energy `PaperLib.Dynamics.Attractor.kellerSegelFreeEnergy`, exact dilation scaling around critical mass `8π`, scale invariance at `8π`, unboundedness below for `M > 8π`, and divergence to `+∞` under concentration for `0 < M < 8π`; and
3. Discrete Boltzmann entropy, regularized discrete Keller–Segel free energy, exact dilation scaling around critical mass `8π`, discrete Gibbs and uniform Jensen bounds, and discrete logarithmic Hardy–Littlewood–Sobolev coercivity with quadratic-moment tilting.

**Main definitions**

- `PaperLib.Dynamics.Attractor.twoSpeciesDispersionMatrix`: linearized dispersion matrix `J - κ * diag(d₁, d₂)` at squared wavenumber `κ`.
- `PaperLib.Dynamics.Attractor.HasTuringDiffusionInstability`: predicate for diffusion-driven Turing instability of `(J; d₁, d₂)`.
- `PaperLib.Dynamics.Attractor.turingCriticalWavenumberSq`: critical squared wavenumber minimizing `det M(κ)`.
- `PaperLib.Dynamics.Attractor.turingBandLowerSq`, `PaperLib.Dynamics.Attractor.turingBandUpperSq`, `PaperLib.Dynamics.Attractor.turingBandLower`, `PaperLib.Dynamics.Attractor.turingBandUpper`: squared and linear unstable wavenumber band cutoffs.
- `PaperLib.Dynamics.Attractor.kellerSegelFreeEnergy`: continuous planar Keller–Segel free energy functional.
- `PaperLib.Dynamics.Attractor.discreteEntropy`: discrete Boltzmann entropy `∑ mᵢ log(mᵢ / (π rᵢ²))`.
- `PaperLib.Dynamics.Attractor.discreteKellerSegelFreeEnergy`: regularized discrete Keller–Segel free energy.

**Main results**

- `PaperLib.Dynamics.Attractor.twoSpeciesDispersionMatrix_zero`, `PaperLib.Dynamics.Attractor.twoSpeciesDispersionMatrix_det_ge_critical`, `PaperLib.Dynamics.Attractor.turingInstability_twoSpecies_diffusionCriterion`, `PaperLib.Dynamics.Attractor.turingCriticalWavenumberSq_properties`, `PaperLib.Dynamics.Attractor.turingInstability_unstableBand_iff`: algebraic Turing instability criterion, critical wavenumber optimality, and exact unstable band `(k₋, k₊)`.
- `PaperLib.Dynamics.Attractor.HasTuringDiffusionInstability.diag_mul_neg`, `PaperLib.Dynamics.Attractor.HasTuringDiffusionInstability.offDiag_mul_neg`, `PaperLib.Dynamics.Attractor.HasTuringDiffusionInstability.diffusivity_ne`, `PaperLib.Dynamics.Attractor.HasTuringDiffusionInstability.diffusivity_lt_of_pos`, `PaperLib.Dynamics.Attractor.HasTuringDiffusionInstability.diffusivity_gt_of_pos`: activator–inhibitor sign laws and diffusivity asymmetry.
- `PaperLib.Dynamics.Attractor.kellerSegelFreeEnergy_zero`, `PaperLib.Dynamics.Attractor.chemotaxisMass_dilate`, `PaperLib.Dynamics.Attractor.kellerSegelFreeEnergy_dilate`, `PaperLib.Dynamics.Attractor.kellerSegelFreeEnergy_dilate_criticalMass`, `PaperLib.Dynamics.Attractor.tendsto_kellerSegelFreeEnergy_dilate_atBot_of_supercritical`, `PaperLib.Dynamics.Attractor.tendsto_kellerSegelFreeEnergy_dilate_atTop_of_subcritical`: continuous free-energy dilation scaling and critical `8π` trichotomy.
- `PaperLib.Dynamics.Attractor.discreteEntropy_zero`, `PaperLib.Dynamics.Attractor.discreteKellerSegelFreeEnergy_zero`, `PaperLib.Dynamics.Attractor.discreteKellerSegelFreeEnergy_dilate`, `PaperLib.Dynamics.Attractor.discreteGibbs_inequality`, `PaperLib.Dynamics.Attractor.discreteEntropy_jensen_lower_bound`, `PaperLib.Dynamics.Attractor.discreteKellerSegelFreeEnergy_subcritical_coercivity`, `PaperLib.Dynamics.Attractor.discreteEntropy_le_of_subcritical`, `PaperLib.Dynamics.Attractor.discreteEntropy_add_quadraticMoment_ge`, `PaperLib.Dynamics.Attractor.discreteKellerSegelFreeEnergy_add_quadraticMoment_ge`: discrete dilation law, Gibbs/Jensen entropy bounds, and discrete log-HLS coercivity.

**Sources**: [Hubbard & West 1991](https://doi.org/10.1007/978-1-4612-0937-9), *Differential Equations: A Dynamical Systems Approach*; [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I. Basic Theory*; Rudin 1987, *Real and Complex Analysis*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Milnor--Thurston Kneading Symbolic Dynamics

`PaperLib.Dynamics.Attractor.Kneading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/Kneading.lean) · 108 public theorems · 22 definitions · 1,277 lines

Reusable symbolic dynamics of unimodal maps on $\mathbb{R}$ in the Milnor--Thurston kneading formalism:

1. **Alphabet, shift, and kneading order**: `Symbol` ($L < C < R$), `Seq`, `shift`, `countR`, `wordCountR`, `kneadingLt`, `kneadingLe`, total-order and prefix-parity laws.
2. **Itineraries and shift maximality**: `address`, `itinerary`, `kneadingInvariant`, `IsShiftMaximal`, `kneadingLe_itinerary_of_le`, `isShiftMaximal_kneadingInvariant`.
3. **Saddle-node Misiurewicz sequences and border sharpness**: `periodicSeq`, `tailConstSeq`, `constRSeq`, `saddleNodeTailSymbol`, `repeatList`, `misiurewiczSeq`, `HasNoDominatingBorder`, prefix agreement, strict order chain, `isShiftMaximal_misiurewiczSeq_iff`, and counterexamples.
4. **Concrete witnesses**: `Dynamics.tentMap` at $c = 1/2$, $L R^\infty$, $W = R L^{m - 1}$, and $W = R L$.

**Public declarations** (extracted from source; the module docstring lists none)

`Symbol`, `rank`, `Seq`, `shift`, `shift_iterate`, `countR`, `wordCountR`, `kneadingLt`, `kneadingLe`, `kneadingLt_L_C_R_of_even_prefix`, `kneadingLt_R_C_L_of_odd_prefix`, `kneadingLt_irrefl`, `kneadingLt_asymm`, `kneadingLt_trans`, `kneadingLt_trichotomous`, `kneadingLe_refl`, `kneadingLe_antisymm`, `kneadingLe_trans`, `kneadingLe_total`, `address`, `monotone_address`, `itinerary`, `kneadingInvariant`, `IsShiftMaximal`, `kneadingLe_itinerary_of_le`, `isShiftMaximal_kneadingInvariant`, `periodicSeq`, `tailConstSeq`, `constRSeq`, `saddleNodeTailSymbol`, `repeatList`, `misiurewiczSeq`, `misiurewiczSeq_eq_periodicSeq_of_lt`, `kneadingLt_chain_misiurewiczSeq`, `HasNoDominatingBorder`, `kneadingLt_shift_misiurewiczSeq_of_hasNoDominatingBorder`, `isShiftMaximal_misiurewiczSeq_iff`, `hasNoDominatingBorder_of_no_border`, `isShiftMaximal_misiurewiczSeq_of_no_border`, `isShiftMaximal_periodicSeq_RLRC` …

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Milnor & Thurston 1988](https://doi.org/10.1007/bfb0082847), *On iterated maps of the interval*


### Local Chart Scalar, Vector Field, and Diffeomorphism Perturbations

`PaperLib.Dynamics.Attractor.LocalPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/LocalPerturbation.lean) · 12 public theorems · 2 definitions · 926 lines

This module constructs localized smooth perturbations supported inside a prescribed open neighborhood `U` of a point `x₀` on a finite-dimensional boundaryless smooth manifold `M`, entirely under standard Lean axioms.

**Main definitions**

- `Dynamics.diffeomorphOfCompactPerturbation`: turns a smooth self-perturbation `u ↦ u + h u` on a finite-dimensional real normed space `E` with `‖fderiv ℝ h u‖ ≤ 1 / 2` into a global `C^∞` diffeomorphism of `E`.
- `Dynamics.chartPerturbationDiffeo`: transplants a compactly supported `C^∞` perturbation `u ↦ u + h u` in the extended chart at `x₀` into a global `C^∞` diffeomorphism of `M` that fixes every point outside the compact support image.

**Main results**

- `Dynamics.exists_contMDiffMap_tsupport_subset_eq_val_mvfderiv`: prescribes the value `c` and differential `α` at `x₀` by a smooth scalar function supported in `U`.
- `Dynamics.exists_contMDiffMap_eqOn_of_openPartialHomeomorph`: extends a smooth function on an open partial homeomorph chart to a globally smooth scalar function supported in `U ∩ φ.source` and agreeing with `g ∘ φ` on an open neighborhood of `x₀`.
- `Dynamics.exists_vectorField_chartShift`: builds a continuous linear family of smooth vector fields supported in `U` that agree with constant coordinate shifts in `extChartAt I x₀` on an open neighborhood of `x₀`.
- `Dynamics.exists_vectorField_chartLinear`: builds a smooth vector field supported in `U`, vanishing at `x₀`, whose chart coordinate representation on a neighborhood of `x₀` is a prescribed linear map `u ↦ B (u - extChartAt I x₀ x₀)`.
- `Dynamics.exists_chartTranslationDiffeo`: produces a weak-Whitney-continuous smooth family of diffeomorphisms supported in `U`, equal to the identity at `0`, that act by coordinate translation on an open neighborhood of `x₀`.
- `Dynamics.exists_chartLinearDiffeo`: produces a weak-Whitney-continuous smooth family of diffeomorphisms supported in `U`, equal to the identity at `0` and fixing `x₀`, whose chart coordinate representation on an open neighborhood of `x₀` is `u ↦ u + t • B (u - u₀)`.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Hyperbolic Density and Period-Doubling Cascades of the Logistic Family

`PaperLib.Dynamics.Attractor.LogisticCascade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/LogisticCascade.lean) · 15 public theorems · 0 definitions · 543 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module states the canonical literature pillar governing hyperbolicity density and period-doubling cascades of the logistic family $L_r(x) = r x (1 - x)$ (`0 ≤ r ≤ 4`) on $[0, 1]$, together with `@[megatheorem_corollary]` consequences characterizing the non-trivial Hausdorff-continuous attractor intervals of `Dynamics.logisticMap` on $[0, 4]$ and establishing the existence of non-degenerate saddle-node bifurcations between distinct cascades and between infinite attractors, plus unconditional base-case and sharpness theorems under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `graczykSwiatek_lyubich_logisticCascade_structure` — Hyperbolic Density and Period-Doubling Cascade Structure of the Logistic Family [Graczyk & Świątek 1997; Lyubich 1997; de Melo & van Strien 1993]

**Main results**

- `Dynamics.Icc_zero_three_subset_connectedComponentIn_zero`, `Dynamics.isLogisticCascade_connectedComponentIn_zero`, `Dynamics.exists_mem_logisticHyperbolicParamSet_Ioo_of_subset_zero_three`, `Dynamics.exists_continuous_isDiscreteAttractorOn_logisticMap_Icc_zero_three`: unconditional standard-Lean-axiom base cases on $[0, 3]$ showing that $[0, 3]$ lies in the primary cascade, every open subinterval of $[0, 3]$ contains a hyperbolic periodic parameter, and `r ↦ {Dynamics.logisticSubthreeFixedPt r}` gives a Hausdorff-continuous attractor family on $[0, 3]$.
- `Dynamics.not_mem_closure_logisticHyperbolicParamSet_of_gt_four`, `Dynamics.not_Icc_subset_closure_logisticHyperbolicParamSet_of_gt_four`, `Dynamics.not_exists_finite_isDiscreteAttractorOn_tentMapFamily`: unconditional sharpness results under standard Lean axioms for the upper parameter bound $r \le 4$ and smooth quadratic regularity.
- `Dynamics.graczykSwiatek_lyubich_logisticCascade_structure` (`megatheorem`): global hyperbolicity density in $[0, 4]$ and structural classification of every `Dynamics.IsLogisticCascade` as $[0, r_{\mathrm{feig}})$ ($k = 1$) or $(r_{\mathrm{sn}}, r_{\mathrm{feig}})$ ($k \ge 3$) born at a non-degenerate saddle-node bifurcation.
- `Dynamics.dense_logisticHyperbolicParamSet_Icc`, `Dynamics.exists_mem_logisticHyperbolicParamSet_Ioo`, `Dynamics.dense_logisticPeriodicParamSet_Icc`, `Dynamics.IsLogisticCascade.nontrivial`, `Dynamics.exists_continuous_isDiscreteAttractorOn_logisticMap_iff_subset_cascade`, `Dynamics.maximal_continuous_isDiscreteAttractorOn_logisticMap_iff_isLogisticCascade`, `Dynamics.exists_saddleNode_between_cascades`, `Dynamics.exists_saddleNode_of_infinite_attractor` (`@[megatheorem_corollary]`): density, continuity-interval characterizations, and saddle-node bifurcation existence corollaries.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Graczyk & Świątek 1997](https://doi.org/10.2307/2951831), *Generic hyperbolicity in the logistic family*; [Lyubich 1997](https://doi.org/10.1007/bf02392694), *Dynamics of quadratic polynomials, I–II*; [Milnor & Thurston 1988](https://doi.org/10.1007/bfb0082847), *On iterated maps of the interval*


### Basins of Attraction, Topological Attractors, and Milnor Attractors for Flows

`PaperLib.Dynamics.Attractor.MilnorAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/MilnorAttractor.lean) · 79 public theorems · 11 definitions · 856 lines

This module develops the topological and measure-theoretic theory of attractors and repellers for continuous $\mathbb{R}$-flows, following Milnor's measure-theoretic framework (Milnor, 1985). All results are proved unconditionally under standard Lean axioms:

1. **Forward attraction and basins (`PaperLib.Flow.IsAttractedTo`, `PaperLib.Flow.basinOfAttraction`)**: pointwise attraction to a set $A \subseteq X$ (entering and remaining in every open neighborhood of $A$ as $t \to +\infty$), equivalence with convergence to the neighborhood filter $\mathcal{N}^s(A)$, monotonicity, invariance of the basin $\mathcal{B}(A)$, and inclusion of invariant sets and pointwise stable sets.
2. **$\omega$-limit basins (`PaperLib.Flow.omegaBasinOfAttraction`)**: the set of points with nonempty $\omega$-limit set contained in $A$, flow invariance, and the identification $\mathcal{B}(A) = \mathcal{B}_\omega(A)$ for closed sets $A$ on compact regular (in particular, compact Hausdorff) spaces.
3. **Topological attractors and repellers (`PaperLib.Flow.IsTopologicalAttractor`, `PaperLib.Flow.IsTopologicalRepeller`)**: nonempty compact invariant sets admitting an open neighborhood uniformly attracted into every open neighborhood of $A$, together with time-reversal duality.
4. **Milnor attracting sets, Milnor attractors, open-basin Milnor attractors, and repellers (`PaperLib.Flow.IsMilnorAttractingSet`, `PaperLib.Flow.IsMilnorRepellingSet`, `PaperLib.Flow.IsMilnorAttractor`, `PaperLib.Flow.IsMilnorRepeller`, `PaperLib.Flow.IsOpenBasinMilnorAttractor`, `PaperLib.Flow.IsOpenBasinMilnorRepeller`)**: nonempty closed invariant sets with positive-measure basin (with respect to a measure $\mu$) together with Milnor's (1985) minimality condition (no strictly smaller closed subset captures the basin up to a $\mu$-null set), the purely topological open-basin minimality condition guaranteeing Milnor attraction for every open-positive measure $\mu$, singleton/Hausdorff implications from topological attractors, and time-reversal duality.
5. **Linear exponential flow witnesses on $\mathbb{R}$**: using `Flow.expScalingFlow` ($(t, x) \mapsto e^t x$) and its time reversal `Flow.expScalingFlow.reverse` ($(t, x) \mapsto e^{-t} x$) with Lebesgue measure `MeasureTheory.volume`, we verify positive and negative witnesses demonstrating both the positive-measure basin condition and Milnor minimality (ruling out $\mathbb{R}$ for the expanding flow and $[0, \infty)$ for the contracting flow).

**Main definitions**

- `PaperLib.Flow.IsAttractedTo`, `PaperLib.Flow.basinOfAttraction`, `PaperLib.Flow.omegaBasinOfAttraction`.
- `PaperLib.Flow.IsTopologicalAttractor`, `PaperLib.Flow.IsTopologicalRepeller`.
- `PaperLib.Flow.IsMilnorAttractingSet`, `PaperLib.Flow.IsMilnorRepellingSet`, `PaperLib.Flow.IsMilnorAttractor`, `PaperLib.Flow.IsMilnorRepeller`.
- `PaperLib.Flow.IsOpenBasinMilnorAttractor`, `PaperLib.Flow.IsOpenBasinMilnorRepeller`.

**Main results**

- `PaperLib.Flow.isAttractedTo_iff_tendsto_nhdsSet`, `PaperLib.Flow.isAttractedTo_mono`, `PaperLib.Flow.isAttractedTo_of_mem_stableSet`, `PaperLib.Flow.isAttractedTo_flow_apply_iff`, `PaperLib.Flow.isAttractedTo_of_mem_of_isInvariant`.
- `PaperLib.Flow.basinOfAttraction_empty`, `PaperLib.Flow.isInvariant_basinOfAttraction`, `PaperLib.Flow.basinOfAttraction_mono`, `PaperLib.Flow.subset_basinOfAttraction_of_isInvariant`, `PaperLib.Flow.stableSet_subset_basinOfAttraction`.
- `PaperLib.Flow.omegaBasinOfAttraction_empty`, `PaperLib.Flow.isInvariant_omegaBasinOfAttraction`, `PaperLib.Flow.omegaLimitPt_subset_of_isAttractedTo`, `PaperLib.Flow.basinOfAttraction_subset_omegaBasin_of_compact`, `PaperLib.Flow.omegaBasinOfAttraction_subset_basin_of_compact`, `PaperLib.Flow.basinOfAttraction_eq_omegaBasin_of_compact`.
- `PaperLib.Flow.IsTopologicalAttractor.exists_open_subset_basin`, `PaperLib.Flow.isTopologicalRepeller_reverse_iff`.
- `PaperLib.Flow.isMilnorRepellingSet_reverse_iff`, `PaperLib.Flow.IsTopologicalAttractor.isMilnorAttractingSet`, `PaperLib.Flow.IsTopologicalRepeller.isMilnorRepellingSet`.
- `PaperLib.Flow.isMilnorRepeller_reverse_iff`, `PaperLib.Flow.isMilnorAttractor_singleton_iff_isMilnorAttractingSet`, `PaperLib.Flow.IsTopologicalAttractor.isMilnorAttractor_singleton`.
- `PaperLib.Flow.IsOpenBasinMilnorAttractor.isMilnorAttractor`, `PaperLib.Flow.IsOpenBasinMilnorRepeller.isMilnorRepeller`, `PaperLib.Flow.isOpenBasinMilnorRepeller_reverse_iff`, `PaperLib.Flow.IsTopologicalRepeller.isMilnorRepeller_singleton`.

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Milnor 1985](https://doi.org/10.1007/bf01212280), *On the concept of attractor*


### Parametric Avoidance and Krylov Perturbation Lemmas

`PaperLib.Dynamics.Attractor.ParametricAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/ParametricAvoidance.lean) · 10 public theorems · 1 definitions · 1,217 lines

This file establishes three finite-dimensional genericity and parametric avoidance tools used in smooth dynamical systems, attractor reconstruction, and genericity arguments for periodic orbits:

1. **Krylov--Vandermonde cyclic nonresonant perturbation** (`Dynamics.exists_cyclic_nonresonant_add_smul`, `Dynamics.exists_cyclic_nonresonant_add_smul_Ioo`, `Dynamics.exists_cyclic_nonresonant_add_smul_iterate`): for every continuous linear endomorphism `A` of a finite-dimensional real normed space `E` and every period bound `N`, there exist a perturbation `C : E →L[ℝ] E` and a covector `α : E →L[ℝ] ℝ` such that for all but finitely many `t : ℝ`, `A + t • C` is bijective, `(A + t • C) ^ k - id` is bijective for all `1 ≤ k ≤ N`, and `α` is cyclic for `A + t • C`.
2. **Orbit Krylov covector density** (`Dynamics.exists_close_injective_orbit_covectors`): given an invertible endomorphism `A : E →L[ℝ] E` (with a cyclic covector whenever `p < finrank ℝ E`), arbitrarily small perturbations of any `p`-tuple of covectors `β₀ : Fin p → (E →L[ℝ] ℝ)` make all `p` shifted `2 * finrank ℝ E + 1`-step orbit-observation maps simultaneously injective.
3. **Submersion null-set avoidance** (`Dynamics.addHaar_badParam_eq_zero_of_surjective`, `Dynamics.dense_goodParam_of_surjective`, `Dynamics.dense_goodParam_of_surjective_countable`, `Dynamics.dense_goodParam_of_surjective_finset`, together with `Fin m → ℝ` and `EuclideanSpace ℝ (Fin m)` specializations): when `L z : P →L[ℝ] Y` is surjective for all `z` in a compact subset `K ⊆ U` of a finite-dimensional space `Z` with `finrank ℝ Z < finrank ℝ Y`, the set of parameters `a : P` for which `g z + L z a = 0` has a solution `z ∈ K` has AddHaar measure zero and hence a dense complement, and the same holds for countable and finite families.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_cyclic_nonresonant_add_smul`, `exists_cyclic_nonresonant_add_smul_Ioo`, `exists_cyclic_nonresonant_add_smul_iterate`, `exists_close_injective_orbit_covectors`, `addHaar_badParam_eq_zero_of_surjective`, `dense_goodParam_of_surjective`, `dense_goodParam_of_surjective_countable`, `dense_goodParam_of_surjective_finset`, `dense_goodParam_of_surjective_pi`, `dense_goodParam_of_surjective_euclidean`

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Sauer, Yorke & Casdagli 1991](https://doi.org/10.1007/bf01053745), *Embedology*


### Genericity of Nondegenerate and Cyclic Periodic Points

`PaperLib.Dynamics.Attractor.PeriodicPointGenericity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/PeriodicPointGenericity.lean) · 6 public theorems · 6 definitions · 1,438 lines

This module establishes the finite-horizon Kupka--Smale and Krylov cyclicity genericity theorems for smooth diffeomorphisms of a compact boundaryless manifold `M` in the weak Whitney `C^∞` topology, entirely under standard Lean axioms.

**Main definitions**

- `Dynamics.IsNondegeneratePeriodicUpTo`: every periodic point of period `1 ≤ k ≤ N` of a smooth diffeomorphism `φ` is nondegenerate, i.e., `d(φ^k)_x - id` is bijective.
- `Dynamics.HasGenericPeriodicPoints`: `φ` satisfies `IsNondegeneratePeriodicUpTo I φ N` and at every periodic point `x` of minimal period `1 ≤ p ≤ N`, the return differential `d(φ^p)_x` admits a cyclic covector.

**Main results**

- `Dynamics.finite_periodicPts_of_isNondegeneratePeriodicUpTo`: on a compact manifold, every diffeomorphism with nondegenerate periodic points up to period `N` has only finitely many periodic points of period at most `N`.
- `Dynamics.isOpen_isNondegeneratePeriodicUpTo`: the set of diffeomorphisms with nondegenerate periodic points up to period `N` is open in the weak Whitney topology.
- `Dynamics.dense_hasGenericPeriodicPoints`: the set of diffeomorphisms with generic (nondegenerate and cyclic) periodic points up to period `N` is dense in the weak Whitney topology.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*


### Nonautonomous Processes and Pullback Attractors

`PaperLib.Dynamics.Attractor.PullbackAttractor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/PullbackAttractor/Basic.lean) · 60 public theorems · 14 definitions · 800 lines

Nonautonomous spatially continuous processes (`PaperLib.Dynamics.IsSpatialProcessOn`), invariant families and entire solutions (`PaperLib.Dynamics.IsProcessInvariant`, `PaperLib.Dynamics.IsEntireSolutionOn`), attractivity, absorbing sets, and contraction (`PaperLib.Dynamics.IsForwardAttractingOn`, `PaperLib.Dynamics.IsPointwisePullbackAttractingOn`, `PaperLib.Dynamics.IsPullbackSetAttractingOn`, `PaperLib.Dynamics.IsPullbackAttractorOn`, `PaperLib.Dynamics.IsUniformlyAbsorbingOn`, `PaperLib.Dynamics.IsUniformlyStrictlyContractingOn`, `PaperLib.Dynamics.IsContractingOnSet`), the pullback image intersection attractor (`PaperLib.Dynamics.pullbackImageInter`, `PaperLib.Dynamics.isPullbackAttractorOn_pullbackImageInter`), unique bounded entire attractors (`PaperLib.Dynamics.exists_unique_entireSolution_of_isContractingOnSet`, `PaperLib.Dynamics.exists_unique_entireSolution_of_isUniformlyStrictlyContractingOn`), and $\mathbb{R}$ witnesses.

**Main declarations**

- `PaperLib.Dynamics.IsSpatialProcessOn` (`isSpatialProcessOn_def`, `isSpatialProcessOn_iff`, `.map_self`, `.map_comp`, `.mapsTo`, `.continuousOn`).
- `PaperLib.Dynamics.IsProcessInvariant`, `PaperLib.Dynamics.IsProcessPosInvariant`, `PaperLib.Dynamics.IsProcessNegInvariant`, `PaperLib.Dynamics.isProcessInvariant_iff_pos_and_neg`, `PaperLib.Dynamics.IsEntireSolutionOn` (`.mem`, `.map_eq`).
- `PaperLib.Dynamics.IsForwardAttractingOn`, `PaperLib.Dynamics.IsPointwisePullbackAttractingOn`, `PaperLib.Dynamics.IsPullbackSetAttractingOn` (`.isPointwisePullbackAttractingOn`), `PaperLib.Dynamics.IsPullbackAttractorOn`, `PaperLib.Dynamics.IsUniformlyAbsorbingOn`, `PaperLib.Dynamics.IsUniformlyStrictlyContractingOn`, `PaperLib.Dynamics.IsContractingOnSet` (`.isContractingOnSet_of_isBounded`).
- `PaperLib.Dynamics.pullbackImageInter` (`pullbackImageInter_def`, `mem_pullbackImageInter_iff`, `pullbackImageInter_subset_self`), `PaperLib.Dynamics.isPullbackAttractorOn_pullbackImageInter`, `PaperLib.Dynamics.exists_unique_entireSolution_of_isContractingOnSet`, `PaperLib.Dynamics.exists_unique_entireSolution_of_isUniformlyStrictlyContractingOn`.
- Witnesses: `PaperLib.Dynamics.nonautonomousSineProcess`, `PaperLib.Dynamics.isSpatialProcessOn_nonautonomousSineProcess`, `PaperLib.Dynamics.isUniformlyAbsorbingOn_nonautonomousSineProcess`, `PaperLib.Dynamics.isUniformlyStrictlyContractingOn_nonautonomousSineProcess`, `PaperLib.Dynamics.pullbackImageInter_nonautonomousSineProcess`, `PaperLib.Dynamics.isPullbackAttractorOn_nonautonomousSineProcess`, `PaperLib.Dynamics.isSpatialProcessOn_id_Icc`, `PaperLib.Dynamics.isUniformlyAbsorbingOn_id_Icc`, `PaperLib.Dynamics.pullbackImageInter_id_Icc`, `PaperLib.Dynamics.isPullbackAttractorOn_id_Icc`, `PaperLib.Dynamics.not_subsingleton_pullbackImageInter_id_Icc`, `PaperLib.Dynamics.isEntireSolutionOn_id_Icc_zero`, `PaperLib.Dynamics.isEntireSolutionOn_id_Icc_one`.

**Literature-linked results**

- *theorem, exact match* — Uniformly contracting evolution processes, unique entire solutions, pullback image-intersection attractors, and concrete sinusoidal/identity process witnesses. (25 declarations; Kloeden & Rasmussen 2011; Carvalho, Langa & Robinson 2012; Hale 2010)
- *theorem, exact match* — Spatial evolution processes, positive/negative/full invariance, entire solutions, forward and pullback attraction, uniform absorption, and pullback attractor definitions. (35 declarations; Kloeden & Rasmussen 2011; Carvalho, Langa & Robinson 2012; Kloeden & Schmalfuß 1997)

**Sources**: [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Carvalho, Langa & Robinson 2012](https://doi.org/10.1007/978-1-4614-4581-4), *Attractors for infinite-dimensional non-autonomous dynamical systems*; [Hale 2010](https://doi.org/10.1090/surv/025), *Asymptotic Behavior of Dissipative Systems*; [Kloeden & Schmalfuß 1997](https://doi.org/10.1023/a:1019156812251), *Nonautonomous systems, cocycle attractors and variable time-step discretization*


### Non-Autonomous Processes, Invariant Families, and Pullback Attraction Concepts

`PaperLib.Dynamics.Attractor.PullbackAttractor.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/PullbackAttractor/Defs.lean) · 95 public theorems · 20 definitions · 1,018 lines

This module develops the topological and metric definitions for continuous-time non-autonomous dynamical processes $S(t, s) : D \to D$ ($s \le t$) on subsets $D \subseteq X$ of topological and pseudometric spaces:

1. Continuous processes `PaperLib.Dynamics.IsProcessOn` and `PaperLib.Dynamics.IsProcess`, order-preserving processes `PaperLib.Dynamics.IsOrderPreservingProcessOn`, two-sided processes `PaperLib.Dynamics.IsTwoSidedProcessOn`, time reversal `PaperLib.Dynamics.reverseProcess`, and the autonomous flow bridge `PaperLib.Flow.toProcess`.
2. Time-varying invariant families `PaperLib.Dynamics.IsProcessInvariantOn` and complete two-sided orbits `PaperLib.Dynamics.IsCompleteOrbitOn`, together with singleton invariance equivalence and automatic continuity of complete orbits `PaperLib.Dynamics.IsProcessOn.continuous_of_isCompleteOrbitOn`.
3. Forwards and pullback attraction (global on bounded sets, compact, and local on open $\delta$-thickenings), pullback Lyapunov stability, asymptotic instability, and pullback repulsion in the asymmetric extended Hausdorff semidistance `Metric.hausdorffESemidist`, together with compact specializations, time-reversal dualities, singleton-orbit metric characterizations, and concrete linear exponential contraction/expansion witnesses on $\mathbb{R}$.

**Main declarations**

- `PaperLib.Dynamics.IsProcessOn`, `PaperLib.Dynamics.IsProcess`, `PaperLib.Dynamics.IsOrderPreservingProcessOn`, `PaperLib.Dynamics.IsTwoSidedProcessOn`, `PaperLib.Dynamics.reverseProcess`, `PaperLib.Flow.toProcess`: continuous non-autonomous processes, order preservation, two-sided processes, time reversal, and flow bridge.
- `PaperLib.Dynamics.IsProcessInvariantOn`, `PaperLib.Dynamics.IsCompleteOrbitOn`, `PaperLib.Dynamics.isProcessInvariantOn_singleton_iff_isCompleteOrbitOn`, `PaperLib.Dynamics.IsProcessOn.continuous_of_isCompleteOrbitOn`: invariant families and complete orbits.
- `PaperLib.Dynamics.IsForwardsAttractingOn`, `PaperLib.Dynamics.IsCompactForwardsAttractingOn`, `PaperLib.Dynamics.IsLocallyForwardsAttractingOn`, `PaperLib.Dynamics.IsPullbackAttractingOn`, `PaperLib.Dynamics.IsCompactPullbackAttractingOn`, `PaperLib.Dynamics.IsLocallyPullbackAttractingOn`, `PaperLib.Dynamics.IsPullbackLyapunovStableOn`, `PaperLib.Dynamics.IsAsymptoticallyUnstableOn`, `PaperLib.Dynamics.IsPullbackRepellingOn`, `PaperLib.Dynamics.IsCompactPullbackRepellingOn`, `PaperLib.Dynamics.IsLocallyPullbackRepellingOn`: non-autonomous attraction, stability, instability, and repulsion predicates.
- `PaperLib.Dynamics.expLinearProcess`: linear exponential contraction/expansion benchmark process on $\mathbb{R}$ witnessing attraction, stability, repulsion, and asymptotic instability.
- `\label{def:pa-defs-process}` and `\label{prop:pa-defs-reversal-flow}` `PaperLib.Dynamics.IsProcessOn`, `PaperLib.Dynamics.IsProcess`, `PaperLib.Dynamics.IsOrderPreservingProcessOn`, `PaperLib.Dynamics.IsTwoSidedProcessOn`, `PaperLib.Dynamics.reverseProcess`, `PaperLib.Dynamics.reverseProcess_reverseProcess`, `PaperLib.Dynamics.IsTwoSidedProcessOn.isProcessOn`, `PaperLib.Dynamics.IsTwoSidedProcessOn.isTwoSidedProcessOn_reverseProcess`, `PaperLib.Dynamics.IsTwoSidedProcessOn.isProcessOn_reverseProcess`, `PaperLib.Flow.toProcess`, `PaperLib.Flow.isTwoSidedProcessOn_univ`, `PaperLib.Flow.isProcess`.
- `\label{def:pa-defs-invariance}` and `\label{prop:pa-defs-complete-orbit}` `PaperLib.Dynamics.IsProcessInvariantOn`, `PaperLib.Dynamics.IsCompleteOrbitOn`, `PaperLib.Dynamics.isProcessInvariantOn_singleton_iff_isCompleteOrbitOn`, `PaperLib.Dynamics.IsProcessOn.continuous_of_isCompleteOrbitOn`.
- `\label{def:pa-defs-attraction}` and `\label{prop:pa-defs-duality-singleton}` `PaperLib.Dynamics.IsForwardsAttractingOn`, `PaperLib.Dynamics.IsCompactForwardsAttractingOn`, `PaperLib.Dynamics.IsLocallyForwardsAttractingOn`, `PaperLib.Dynamics.IsPullbackAttractingOn`, `PaperLib.Dynamics.IsCompactPullbackAttractingOn`, `PaperLib.Dynamics.IsLocallyPullbackAttractingOn`, `PaperLib.Dynamics.IsPullbackLyapunovStableOn`, `PaperLib.Dynamics.IsAsymptoticallyUnstableOn`, `PaperLib.Dynamics.IsPullbackRepellingOn`, `PaperLib.Dynamics.IsCompactPullbackRepellingOn`, `PaperLib.Dynamics.IsLocallyPullbackRepellingOn`, `PaperLib.Dynamics.IsForwardsAttractingOn.isCompactForwardsAttractingOn`, `PaperLib.Dynamics.IsPullbackAttractingOn.isCompactPullbackAttractingOn`, `PaperLib.Dynamics.IsPullbackRepellingOn.isCompactPullbackRepellingOn`, `PaperLib.Dynamics.isPullbackAttractingOn_reverseProcess_iff`, `PaperLib.Dynamics.isCompactPullbackAttractingOn_reverseProcess_iff`, `PaperLib.Dynamics.isLocallyPullbackAttractingOn_reverseProcess_iff`, `PaperLib.Dynamics.isPullbackLyapunovStableOn_singleton_iff`, `PaperLib.Dynamics.isLocallyPullbackAttractingOn_singleton_iff`, `PaperLib.Dynamics.expLinearProcess`, `PaperLib.Dynamics.isPullbackAttractingOn_expLinearProcess`, `PaperLib.Dynamics.isPullbackLyapunovStableOn_expLinearProcess`, `PaperLib.Dynamics.isPullbackRepellingOn_expLinearProcess`, `PaperLib.Dynamics.isAsymptoticallyUnstableOn_expLinearProcess`.

**Literature-linked results**

- *theorem, exact match* — Two-sided evolution processes, reversed processes, complete orbits, compact forward/pullback attracting and repelling sets, order-preserving processes, and exponential linear witness. (95 declarations; Kloeden & Rasmussen 2011; Carvalho, Langa & Robinson 2012; Caraballo, Łukaszewicz & Real 2005)

**Sources**: [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Carvalho, Langa & Robinson 2012](https://doi.org/10.1007/978-1-4614-4581-4), *Attractors for infinite-dimensional non-autonomous dynamical systems*; [Caraballo, Łukaszewicz & Real 2005](https://doi.org/10.1016/j.na.2005.03.111), *Pullback attractors for asymptotically compact non-autonomous dynamical systems*


### Continuation, Monotone Blow-Up, and Comparison for Scalar Maximal Flows

`PaperLib.Dynamics.Attractor.PullbackAttractor.ScalarComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/PullbackAttractor/ScalarComparison.lean) · 24 public theorems · 0 definitions · 905 lines

This module establishes the continuation, blow-up dichotomy, order-propagation, differential comparison, and barrier-trapping theorems for the canonical scalar maximal local flow `PaperLib.Dynamics.scalarMaxFlow`, together with concrete Riccati blow-up and global linear witnesses:

1. Forward and backward continuation from boundedness on $[s, b)$, $(a, s]$, $[s, \infty)$, and $(-\infty, s]$ (`PaperLib.Dynamics.Icc_subset_scalarMaxInterval_of_bdd_Ico`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_of_bdd_Ioc`, `PaperLib.Dynamics.Ici_subset_scalarMaxInterval_of_bdd`, `PaperLib.Dynamics.Iic_subset_scalarMaxInterval_of_bdd`).
2. Monotone blow-up dichotomy ($\lim = +\infty$ or $-\infty$) at finite endpoints `PaperLib.Dynamics.scalarBlowupPos` and `PaperLib.Dynamics.scalarBlowupNeg` (`PaperLib.Dynamics.tendsto_scalarMaxFlow_of_scalarBlowupPos_eq_coe`, `PaperLib.Dynamics.tendsto_scalarMaxFlow_of_scalarBlowupNeg_eq_coe`).
3. Propagation of finite-time $+\infty$ and $-\infty$ blow-up across ordered initial data in both forward and backward time (`PaperLib.Dynamics.exists_scalarBlowupPos_atBot_of_le`, `PaperLib.Dynamics.exists_scalarBlowupPos_atTop_of_le`, `PaperLib.Dynamics.exists_scalarBlowupNeg_atBot_of_le`, `PaperLib.Dynamics.exists_scalarBlowupNeg_atTop_of_le`).
4. Forward and backward subsolution/supersolution differential comparison on compact intervals and two-sided barrier trapping (`PaperLib.Dynamics.le_scalarMaxFlow_of_subsol_Icc`, `PaperLib.Dynamics.scalarMaxFlow_le_of_supersol_Icc`, `PaperLib.Dynamics.le_scalarMaxFlow_of_backward_Icc`, `PaperLib.Dynamics.scalarMaxFlow_le_of_backward_Icc`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_and_mem_Icc_of_barriers`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_and_mem_Icc_of_backward_barriers`).
5. Concrete Riccati finite-time blow-up witness $\dot{x} = x^2$, $x(0) = 1$, and global linear process witness $\dot{x} = -x$.

**Main declarations**

- `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_of_bdd_Ico`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_of_bdd_Ioc`, `PaperLib.Dynamics.Ici_subset_scalarMaxInterval_of_bdd_on_Ico`, `PaperLib.Dynamics.Ici_subset_scalarMaxInterval_of_bdd`, `PaperLib.Dynamics.Iic_subset_scalarMaxInterval_of_bdd`: continuation from boundedness.
- `PaperLib.Dynamics.tendsto_scalarMaxFlow_of_scalarBlowupPos_eq_coe`, `PaperLib.Dynamics.tendsto_scalarMaxFlow_of_scalarBlowupNeg_eq_coe`: monotone blow-up dichotomy at finite interval endpoints.
- `PaperLib.Dynamics.exists_scalarBlowupPos_atBot_of_le`, `PaperLib.Dynamics.exists_scalarBlowupPos_atTop_of_le`, `PaperLib.Dynamics.exists_scalarBlowupNeg_atBot_of_le`, `PaperLib.Dynamics.exists_scalarBlowupNeg_atTop_of_le`: blow-up propagation under initial-state order.
- `PaperLib.Dynamics.le_scalarMaxFlow_of_subsol_Icc`, `PaperLib.Dynamics.le_scalarMaxFlow_of_subsol_within_Icc`, `PaperLib.Dynamics.scalarMaxFlow_le_of_supersol_Icc`, `PaperLib.Dynamics.scalarMaxFlow_le_of_supersol_within_Icc`, `PaperLib.Dynamics.le_scalarMaxFlow_of_backward_Icc`, `PaperLib.Dynamics.scalarMaxFlow_le_of_backward_Icc`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_and_mem_Icc_of_barriers`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_and_mem_Icc_of_backward_barriers`: forward and backward differential comparison and two-sided barrier trapping.
- `PaperLib.Dynamics.scalarMaxFlow_sq_zero_one`, `PaperLib.Dynamics.scalarMaxInterval_sq_zero_one`, `PaperLib.Dynamics.scalarBlowupPos_sq_zero_one`, `PaperLib.Dynamics.scalarMaxFlow_neg_id`, `PaperLib.Dynamics.isOrderPreservingProcessOn_scalarMaxFlow_neg_id`: concrete Riccati and linear witnesses.
- `\label{thm:pa-comp-blowup-order}` `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_of_bdd_Ico`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_of_bdd_Ioc`, `PaperLib.Dynamics.Ici_subset_scalarMaxInterval_of_bdd_on_Ico`, `PaperLib.Dynamics.Ici_subset_scalarMaxInterval_of_bdd`, `PaperLib.Dynamics.Iic_subset_scalarMaxInterval_of_bdd`, `PaperLib.Dynamics.tendsto_scalarMaxFlow_of_scalarBlowupPos_eq_coe`, `PaperLib.Dynamics.tendsto_scalarMaxFlow_of_scalarBlowupNeg_eq_coe`, `PaperLib.Dynamics.exists_scalarBlowupPos_atBot_of_le`, `PaperLib.Dynamics.exists_scalarBlowupPos_atTop_of_le`, `PaperLib.Dynamics.exists_scalarBlowupNeg_atBot_of_le`, `PaperLib.Dynamics.exists_scalarBlowupNeg_atTop_of_le`, `PaperLib.Dynamics.le_scalarMaxFlow_of_subsol_Icc`, `PaperLib.Dynamics.scalarMaxFlow_le_of_supersol_Icc`, `PaperLib.Dynamics.le_scalarMaxFlow_of_backward_Icc`, `PaperLib.Dynamics.scalarMaxFlow_le_of_backward_Icc`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_and_mem_Icc_of_barriers`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_and_mem_Icc_of_backward_barriers`, `PaperLib.Dynamics.scalarMaxInterval_sq_zero_one`, `PaperLib.Dynamics.scalarMaxFlow_neg_id`.

**Literature-linked results**

- *theorem, exact match* — Continuation of bounded scalar trajectories on maximal existence intervals and finite-time blow-up asymptotics at t⁺(s, x₀) and t⁻(s, x₀). (15 declarations; Coddington & Levinson 1955; Perko 2001; Hubbard & West 1991)
- *theorem, exact match* — Forward and backward scalar differential-inequality comparison theorems for subsolutions and supersolutions of nonautonomous scalar ODEs. (9 declarations; Coddington & Levinson 1955; Kloeden & Rasmussen 2011; Chicone 2006)

**Sources**: Coddington & Levinson 1955, *Theory of Ordinary Differential Equations*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Hubbard & West 1991](https://doi.org/10.1007/978-1-4612-0937-9), *Differential Equations: A Dynamical Systems Approach*; [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*


### Maximal Local Flows for Non-Autonomous Scalar Equations

`PaperLib.Dynamics.Attractor.PullbackAttractor.ScalarFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/PullbackAttractor/ScalarFlow.lean) · 71 public theorems · 8 definitions · 1,119 lines

Flags: 3 formalization caveats

This module constructs the canonical maximal existence interval and two-parameter local flow $(t, s, x_0) \mapsto x(t, s; x_0)$ for continuous locally state-Lipschitz non-autonomous scalar ordinary differential equations $\dot{x} = F(t, x)$, together with cocycle laws, time/state symmetries, openness of the flow domain, joint continuity, strict and nonstrict order preservation, and bridges to `PaperLib.Dynamics.IsProcessOn`, `PaperLib.Dynamics.IsOrderPreservingProcessOn`, and `PaperLib.Dynamics.IsTwoSidedProcessOn`:

1. Locally state-Lipschitz scalar vector fields `PaperLib.Dynamics.IsLocallyStateLipschitz`, smoothness bridge from $C^1$ regularity, time/state reversal symmetries, algebraic closure (including non-autonomous polynomial/power fields), and uniform bounds and Lipschitz constants on compact rectangles `PaperLib.Dynamics.IsLocallyStateLipschitz.exists_bound_and_lipschitz_on_Icc`.
2. Initial value problem solutions `PaperLib.Dynamics.IsScalarIVPSolOn`, the maximal open existence interval `PaperLib.Dynamics.scalarMaxInterval` with extended-real endpoints `PaperLib.Dynamics.scalarBlowupNeg` and `PaperLib.Dynamics.scalarBlowupPos`, the open flow domain `PaperLib.Dynamics.scalarFlowDomain`, and the canonical maximal local flow `PaperLib.Dynamics.scalarMaxFlow`.
3. Existence, uniqueness, compact-interval and global-solution characterizations, the two-sided cocycle law (`PaperLib.Dynamics.scalarMaxInterval_step`, `PaperLib.Dynamics.scalarMaxFlow_comp`), time and state reversal identities, openness of `PaperLib.Dynamics.scalarFlowDomain`, joint continuity `PaperLib.Dynamics.continuousOn_scalarMaxFlow`, strict and nonstrict monotonicity in the initial state, and process restrictions.

**Main declarations**

- `PaperLib.Dynamics.IsLocallyStateLipschitz`, `PaperLib.Dynamics.IsScalarIVPSolOn`, `PaperLib.Dynamics.scalarMaxInterval`, `PaperLib.Dynamics.scalarBlowupNeg`, `PaperLib.Dynamics.scalarBlowupPos`, `PaperLib.Dynamics.scalarFlowDomain`, `PaperLib.Dynamics.scalarMaxFlow`: locally state-Lipschitz scalar equations, IVP solutions, maximal intervals, blow-up endpoints, flow domain, and canonical maximal flow.
- `PaperLib.Dynamics.isScalarIVPSolOn_scalarMaxFlow`, `PaperLib.Dynamics.hasDerivAt_scalarMaxFlow`, `PaperLib.Dynamics.eq_scalarMaxFlow_of_isScalarIVPSolOn`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_of_isScalarIVPSolOn`, `PaperLib.Dynamics.scalarMaxFlow_of_hasDerivAt`: maximal-interval existence, uniqueness, and compact/global solution characterizations.
- `PaperLib.Dynamics.scalarMaxInterval_step`, `PaperLib.Dynamics.scalarMaxFlow_comp`, `PaperLib.Dynamics.isOpen_scalarFlowDomain`, `PaperLib.Dynamics.continuousOn_scalarMaxFlow`, `PaperLib.Dynamics.scalarMaxFlow_strictMono`, `PaperLib.Dynamics.scalarMaxFlow_mono`, `PaperLib.Dynamics.isProcessOn_scalarMaxFlow`, `PaperLib.Dynamics.isOrderPreservingProcessOn_scalarMaxFlow`, `PaperLib.Dynamics.isTwoSidedProcessOn_scalarMaxFlow`: cocycle law, openness, joint continuity, order preservation, and process bridges.
- `\label{def:pa-flow-maximal}` `PaperLib.Dynamics.IsLocallyStateLipschitz`, `PaperLib.Dynamics.IsLocallyStateLipschitz.exists_bound_and_lipschitz_on_Icc`, `PaperLib.Dynamics.IsScalarIVPSolOn`, `PaperLib.Dynamics.scalarMaxInterval`, `PaperLib.Dynamics.scalarBlowupNeg`, `PaperLib.Dynamics.scalarBlowupPos`, `PaperLib.Dynamics.scalarMaxInterval_eq_Ioo_ereal`, `PaperLib.Dynamics.scalarFlowDomain`, `PaperLib.Dynamics.scalarMaxFlow`.
- `\label{thm:pa-flow-properties}` `PaperLib.Dynamics.mem_scalarMaxInterval_self`, `PaperLib.Dynamics.isOpen_scalarMaxInterval`, `PaperLib.Dynamics.ordConnected_scalarMaxInterval`, `PaperLib.Dynamics.isScalarIVPSolOn_scalarMaxFlow`, `PaperLib.Dynamics.hasDerivAt_scalarMaxFlow`, `PaperLib.Dynamics.eq_scalarMaxFlow_of_isScalarIVPSolOn`, `PaperLib.Dynamics.subset_scalarMaxInterval_of_isOpen`, `PaperLib.Dynamics.Icc_subset_scalarMaxInterval_of_isScalarIVPSolOn`, `PaperLib.Dynamics.scalarMaxFlow_of_hasDerivAt`, `PaperLib.Dynamics.scalarMaxInterval_step`, `PaperLib.Dynamics.scalarMaxFlow_comp`, `PaperLib.Dynamics.isOpen_scalarFlowDomain`, `PaperLib.Dynamics.continuousOn_scalarMaxFlow`, `PaperLib.Dynamics.isProcessOn_scalarMaxFlow`, `PaperLib.Dynamics.isOrderPreservingProcessOn_scalarMaxFlow`, `PaperLib.Dynamics.isTwoSidedProcessOn_scalarMaxFlow`, `PaperLib.Dynamics.scalarMaxFlow_strictMono`, `PaperLib.Dynamics.scalarMaxFlow_mono`.

**Literature-linked results**

- *theorem, exact match* — Maximal existence intervals, EReal forward/backward blow-up endpoints, maximal scalar flow construction, cocycle/process identities, and uniqueness. (44 declarations; Coddington & Levinson 1955; Perko 2001; Kloeden & Rasmussen 2011)
- *theorem, exact match* — Local state-Lipschitz predicates, algebraic and time/state-reversal closure lemmas, and polynomial/Bernoulli-type scalar vector fields. (27 declarations; Coddington & Levinson 1955; Hubbard & West 1991; Chicone 2006)

**Sources**: Coddington & Levinson 1955, *Theory of Ordinary Differential Equations*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Hubbard & West 1991](https://doi.org/10.1007/978-1-4612-0937-9), *Differential Equations: A Dynamical Systems Approach*; [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*


### Local versus Global Pullback Attraction, Lyapunov Stability, and Connected Pullback Attractors

`PaperLib.Dynamics.Attractor.PullbackAttractor.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/PullbackAttractor/Stability.lean) · 29 public theorems · 3 definitions · 883 lines

This module establishes the fundamental permanence, stability, instability, and existence theorems for non-autonomous processes and pullback attractors:

1. Global forwards attraction with bounded fibers implies local forwards attraction (`PaperLib.Dynamics.IsForwardsAttractingOn.isLocallyForwardsAttractingOn`), and global pullback attraction implies local pullback attraction whenever either the domain $D$ is bounded (`PaperLib.Dynamics.IsPullbackAttractingOn.isLocallyPullbackAttractingOn_of_isBounded`) or some past union $\bigcup_{s \le T} A(s)$ is bounded, by `PaperLib.Dynamics.IsPullbackAttractingOn.isLocallyPullbackAttractingOn_of_isBounded_iUnion_Iic`.
2. On the unbounded domain $D = \mathbb{R}$, the explicit order-preserving piecewise-exponential drift process `PaperLib.Dynamics.driftPiecewiseProcess` possesses a complete orbit $\gamma(t) = -t$ that is globally pullback attracting yet fails to be locally pullback attracting (`PaperLib.Dynamics.isPullbackAttractingOn_driftPiecewiseProcess`, `PaperLib.Dynamics.not_isLocallyPullbackAttractingOn_driftPiecewiseProcess`).
3. Every locally pullback attracting complete orbit of a continuous process on an arbitrary pseudometric space is pullback Lyapunov stable (in `PaperLib.Dynamics`, `IsProcessOn.isPullbackLyapunovStableOn_singleton_of_isLocallyPullbackAttractingOn`).
4. Every asymptotically unstable family is neither pullback Lyapunov stable nor locally pullback attracting (`PaperLib.Dynamics.IsAsymptoticallyUnstableOn.not_isPullbackLyapunovStableOn`, `PaperLib.Dynamics.IsAsymptoticallyUnstableOn.not_isLocallyPullbackAttractingOn`), together with a backward-orbit convergence criterion for asymptotic instability (`PaperLib.Dynamics.isAsymptoticallyUnstableOn_of_exists_backward_orbit`).
5. The Langa–Suárez connected pullback attractor theorem for processes admitting a compact pullback-absorbing family $\{K(t)\}_{t \in \mathbb{R}}$ (`PaperLib.Dynamics.pullbackOmegaLimit`, `PaperLib.Dynamics.pullbackConnectedAttractor`, `PaperLib.Dynamics.pullbackConnectedAttractor_spec`), together with its specialization to nonempty convex subsets of finite-dimensional real normed spaces via Carathéodory compactness of convex hulls (`PaperLib.Dynamics.pullbackConnectedAttractor_spec_of_convex`).

**Main declarations**

- `PaperLib.Dynamics.IsForwardsAttractingOn.isLocallyForwardsAttractingOn`, `PaperLib.Dynamics.IsPullbackAttractingOn.isLocallyPullbackAttractingOn_of_isBounded`, `PaperLib.Dynamics.IsPullbackAttractingOn.isLocallyPullbackAttractingOn_of_isBounded_iUnion_Iic`: sufficient conditions passing from global attraction to local attraction.
- `PaperLib.Dynamics.driftPiecewiseProcess`, `PaperLib.Dynamics.isOrderPreservingProcessOn_driftPiecewiseProcess`, `PaperLib.Dynamics.isCompleteOrbitOn_driftPiecewiseProcess`, `PaperLib.Dynamics.isPullbackAttractingOn_driftPiecewiseProcess`, `PaperLib.Dynamics.not_isLocallyPullbackAttractingOn_driftPiecewiseProcess`: explicit unbounded-domain counterexample separating global and local pullback attraction.
- `IsProcessOn.isPullbackLyapunovStableOn_singleton_of_isLocallyPullbackAttractingOn` (in `PaperLib.Dynamics`): pullback Lyapunov stability of locally pullback attracting complete orbits.
- `PaperLib.Dynamics.IsAsymptoticallyUnstableOn.not_isPullbackLyapunovStableOn`, `PaperLib.Dynamics.IsAsymptoticallyUnstableOn.not_isLocallyPullbackAttractingOn`, `PaperLib.Dynamics.isAsymptoticallyUnstableOn_of_exists_backward_orbit`: asymptotic instability obstructions and backward-orbit criterion.
- `PaperLib.Dynamics.pullbackOmegaLimit`, `PaperLib.Dynamics.pullbackConnectedAttractor`, `PaperLib.Dynamics.pullbackConnectedAttractor_spec`, `PaperLib.Dynamics.pullbackConnectedAttractor_spec_of_convex`: Langa–Suárez connected pullback attractor existence, strict invariance, and compact pullback attraction.
- `\label{prop:pa-stab-forwards-to-local}` `PaperLib.Dynamics.IsForwardsAttractingOn.isLocallyForwardsAttractingOn`.
- `\label{prop:pa-stab-bounded-pullback}` `PaperLib.Dynamics.IsPullbackAttractingOn.isLocallyPullbackAttractingOn_of_isBounded`.
- `\label{prop:pa-stab-unbounded-counterexample}` `PaperLib.Dynamics.driftPiecewiseProcess`, `PaperLib.Dynamics.isOrderPreservingProcessOn_driftPiecewiseProcess`, `PaperLib.Dynamics.isCompleteOrbitOn_driftPiecewiseProcess`, `PaperLib.Dynamics.isPullbackAttractingOn_driftPiecewiseProcess`, `PaperLib.Dynamics.not_isLocallyPullbackAttractingOn_driftPiecewiseProcess`.
- `\label{prop:pa-stab-past-bounded}` `PaperLib.Dynamics.IsPullbackAttractingOn.isLocallyPullbackAttractingOn_of_isBounded_iUnion_Iic`.
- `\label{thm:pa-stab-lyapunov}` (in `PaperLib.Dynamics`): `IsProcessOn.isPullbackLyapunovStableOn_singleton_of_isLocallyPullbackAttractingOn`.
- `\label{prop:pa-stab-instability}` `PaperLib.Dynamics.IsAsymptoticallyUnstableOn.not_isPullbackLyapunovStableOn`, `PaperLib.Dynamics.IsAsymptoticallyUnstableOn.not_isLocallyPullbackAttractingOn`, `PaperLib.Dynamics.isAsymptoticallyUnstableOn_of_exists_backward_orbit`.
- `\label{thm:pa-stab-connected-attractor}` and `\label{cor:pa-stab-connected-attractor-convex}` `PaperLib.Dynamics.pullbackOmegaLimit`, `PaperLib.Dynamics.mem_pullbackOmegaLimit_iff_seq`, `PaperLib.Dynamics.pullbackConnectedAttractor`, `PaperLib.Dynamics.isCompact_pullbackConnectedAttractor`, `PaperLib.Dynamics.nonempty_pullbackConnectedAttractor`, `PaperLib.Dynamics.isConnected_pullbackConnectedAttractor`, `PaperLib.Dynamics.isProcessInvariantOn_pullbackConnectedAttractor`, `PaperLib.Dynamics.isCompactPullbackAttractingOn_pullbackConnectedAttractor`, `PaperLib.Dynamics.pullbackConnectedAttractor_spec`, `PaperLib.Dynamics.exists_isCompact_isConnected_superset_of_convex`, `PaperLib.Dynamics.pullbackConnectedAttractor_spec_of_convex`.

**Literature-linked results**

- *theorem, exact match* — Pullback ω-limit sets, sequential characterization, closedness, monotonicity, and connected pullback attractors. (14 declarations; Kloeden & Rasmussen 2011; Carvalho, Langa & Robinson 2012; Caraballo, Łukaszewicz & Real 2005)
- *theorem, exact match* — Local forward vs. pullback attraction, pullback Lyapunov stability, asymptotic instability, and piecewise-drift counterexample separating global from local pullback attraction. (15 declarations; Kloeden & Rasmussen 2011; Carvalho, Langa & Robinson 2012; Kloeden & Schmalfuß 1997)

**Sources**: [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Carvalho, Langa & Robinson 2012](https://doi.org/10.1007/978-1-4614-4581-4), *Attractors for infinite-dimensional non-autonomous dynamical systems*; [Caraballo, Łukaszewicz & Real 2005](https://doi.org/10.1016/j.na.2005.03.111), *Pullback attractors for asymptotically compact non-autonomous dynamical systems*; [Kloeden & Schmalfuß 1997](https://doi.org/10.1023/a:1019156812251), *Nonautonomous systems, cocycle attractors and variable time-step discretization*


### Continuity and Openness of Differential and Delay Reconstruction Maps

`PaperLib.Dynamics.Attractor.ReconstructionContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/ReconstructionContinuity.lean) · 15 public theorems · 2 definitions · 700 lines

This module establishes the continuity of Lie differentiation, iterated Lie derivatives, differential reconstruction maps, and delay-coordinate reconstruction maps in the canonical `C^∞` weak Whitney topologies, together with the openness of the corresponding smooth embedding loci on compact boundaryless manifolds and supporting topological vector space and compact separation lemmas, entirely under standard Lean axioms.

**Main definitions**

- `Dynamics.differentialReconstructionMap`: the bundled `C^∞` differential reconstruction map `x ↦ (h(x), L_X h(x), …, L_X^{m - 1} h(x))` valued in `EuclideanSpace ℝ (Fin m)`.
- `Dynamics.delayTupleMap`: the bundled `C^∞` delay-coordinate reconstruction map `x ↦ (h(x), h(φ(x)), …, h(φ^{m - 1}(x)))` valued in `EuclideanSpace ℝ (Fin m)`.

**Main results**

- `Dynamics.continuous_vectorFieldDerivation_manifoldWeakWhitney`: the bilinear pairing `(X, f) ↦ TauCeti.vectorFieldDerivation X f` is jointly continuous from `smoothVectorFieldTopology × ContMDiffMap.manifoldWeakWhitneyTopology` into `ContMDiffMap.manifoldWeakWhitneyTopology`.
- `Dynamics.continuous_iteratedSmoothLieDeriv_manifoldWeakWhitney`: for every `k : ℕ`, `(X, h) ↦ iteratedSmoothLieDeriv X h k` is jointly continuous.
- `Dynamics.continuous_differentialReconstructionMap`: for every `m : ℕ`, `(X, h) ↦ differentialReconstructionMap X h m` is jointly continuous.
- `Dynamics.continuous_delayTupleMap`: for every `m : ℕ`, `(φ, h) ↦ delayTupleMap φ h m` is jointly continuous from `Diffeomorph.weakWhitneyTopology × ContMDiffMap.manifoldWeakWhitneyTopology` into `ContMDiffMap.manifoldWeakWhitneyTopology`.
- `Dynamics.isOpen_differentialReconstruction_isSmoothEmbedding` and `Dynamics.isOpen_delayTuple_isSmoothEmbedding`: on a compact boundaryless manifold, the loci of pairs `(X, h)` and `(φ, h)` whose reconstruction maps are smooth embeddings are open.
- `Dynamics.continuous_add_manifoldWeakWhitney`, `Dynamics.continuous_smul_manifoldWeakWhitney`, `Dynamics.continuous_finsetLinearComb_manifoldWeakWhitney`, and `Dynamics.isOpen_setOf_forall_ne_on_compact`: topological vector space and compact-separation openness helpers for perturbation and density arguments.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*


### Takens Delay and Differential Embedding Theorems

`PaperLib.Dynamics.Attractor.TakensEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Attractor/TakensEmbedding.lean) · 21 public theorems · 4 definitions · 753 lines

This module develops the discrete delay-coordinate reconstruction map for smooth diffeomorphisms on smooth manifolds, proves zero-dimensional base cases and explicit one-dimensional circle embedding and non-embedding sharpness theorems, proves Takens' differential and discrete delay embedding theorems on compact Hausdorff boundaryless smooth manifolds, and derives existence corollaries for differential, flow, forward-delay, and backward-delay smooth embeddings.

**Main definitions**

- `Dynamics.delayReconstruction`: the `m`-dimensional discrete delay-coordinate map `x ↦ (h(x), h(φ(x)), …, h(φ^{m - 1}(x)))` valued in `EuclideanSpace ℝ (Fin m)`.

**Main results**

- `Dynamics.contMDiff_delayReconstruction`: smoothness of `delayReconstruction`.
- `Dynamics.delayReconstruction_apply_of_parity`, `Dynamics.not_injective_delayReconstruction_of_evenParity`, `Dynamics.not_isSmoothEmbedding_delayReconstruction_of_evenParity`, `Dynamics.not_injective_delayReconstruction_const`, `Dynamics.not_isSmoothEmbedding_delayReconstruction_const`: equivariance under commuting symmetries and obstruction to injectivity/embedding for even-parity or constant observables.
- `Dynamics.takens_delay_embedding_zeroDim`: zero-dimensional discrete Takens embedding theorem.
- `Dynamics.not_injective_continuous_circle_to_euclidean_one`, `Dynamics.not_isSmoothEmbedding_differentialReconstruction_circle_one`, `Dynamics.not_isSmoothEmbedding_delayReconstruction_circle_one`: sharpness of the target dimension (`> 1` for the circle `Circle`).
- `Dynamics.exists_isSmoothEmbedding_delayReconstruction_circle`, `Dynamics.exists_not_isSmoothEmbedding_delayReconstruction_circle`: explicit 1-dimensional positive embedding witness into `ℝ^3` and non-embedding even-parity counterexample on `Circle`.
- `Dynamics.takens_differential_embedding` and `Dynamics.takens_delay_embedding`: Takens' differential and discrete delay embedding theorems (F. Takens, 1981, Theorems 3 and 1).
- `Dynamics.exists_differentialReconstruction_isSmoothEmbedding`, `Dynamics.exists_flow_iteratedDeriv_isSmoothEmbedding`, `Dynamics.exists_delayReconstruction_isSmoothEmbedding`, `Dynamics.exists_backward_delayReconstruction_isSmoothEmbedding`: existence results for smooth delay and flow-jet embeddings on compact boundaryless manifolds.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Sauer, Yorke & Casdagli 1991](https://doi.org/10.1007/bf01053745), *Embedology*


