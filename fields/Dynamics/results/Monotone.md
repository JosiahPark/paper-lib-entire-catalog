# Monotone

Area `PaperLib.Dynamics.Monotone` of DeepMind's PaperLib: 9 modules, 114 public theorems, 31 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConeOrder` | 31 | Relative Cone Interiors, Cone Order Intervals, and Compact-Set Monotone Curves |
| `GenericConvergence` | 5 | Smith–Thieme and Hirsch Generic Convergence for Strongly Cone-Monotone $C^1$ Semiflows |
| `HyperplaneContraction` | 11 | Krein–Rutman Hyperplane Exponential Decay and Local Convergence Near Neutral Equilibria |
| `LimitSet` | 16 | Strongly Cone-Monotone Semiflows, Basins, and Smith's Non-Ordering Principle |
| `LimitSetDichotomy` | 11 | Colimiting, Absorption, and the Topological Limit Set Dichotomy |
| `Linearization` | 16 | Tangent Linearizations, Kamke Positivity, and Equilibrium Regularity |
| `OrderInterval` | 10 | Topological Fixed-Point Index and the Dancer–Hess Order-Interval Trichotomy |
| `PlanarSemiflows` | 13 | Planar Semiflow Witnesses and Sharpness Counterexamples on the Unit Square |
| `SpectralDichotomy` | 1 | Continuous Krein–Rutman Dual Eigenvectors and the Improved Limit Set Dichotomy |

### Relative Cone Interiors, Cone Order Intervals, and Compact-Set Monotone Curves

`PaperLib.Dynamics.Monotone.ConeOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/ConeOrder.lean) · 31 public theorems · 3 definitions · 453 lines

Foundational cone-order infrastructure on real topological vector spaces relative to a tangent difference subspace `V : Submodule ℝ E`: relative cone interiors `Dynamics.relConeInterior`, basepoint-free affine relative interiors `Dynamics.relInteriorAffine`, cone order intervals `Dynamics.coneIcc`, finite-spanning relative-interior witnesses, and compact-set convergence and monotone squeeze theorems for cone-monotone curves without cone-normality or finite-dimensionality restrictions.

**Main declarations**

- `Dynamics.coneIcc`, `Dynamics.mem_coneIcc_iff`, `Dynamics.coneIcc_self`, `Dynamics.coneIcc_nonempty_iff`, `Dynamics.convex_coneIcc`, `Dynamics.isClosed_coneIcc`, `Dynamics.isCompact_coneIcc`: cone order intervals `[x, y]_{K, D} = {z ∈ D | z - x ∈ K ∧ y - z ∈ K}`.
- `Dynamics.relConeInterior`, `Dynamics.mem_relConeInterior_iff`, `Dynamics.relConeInterior_subset_cone`, `Dynamics.relConeInterior_subset_submodule`, `Dynamics.not_zero_mem_relConeInterior`, `Dynamics.add_mem_relConeInterior_left`, `Dynamics.add_mem_relConeInterior_right`, `Dynamics.smul_mem_relConeInterior`, `Dynamics.convex_relConeInterior`, `Dynamics.sum_mem_relConeInterior_of_span`: relative topological interior of a pointed cone `K` inside `V : Submodule ℝ E`.
- `Dynamics.relInteriorAffine`, `Dynamics.mem_relInteriorAffine_iff`, `Dynamics.relInteriorAffine_subset`, `Dynamics.relInteriorAffine_top`, `Dynamics.isOpen_subtype_relInteriorAffine`: basepoint-free affine relative interior of a domain `D : Set E` parallel to `V`.
- `Dynamics.exists_tendsto_of_cone_monotone`, `Dynamics.exists_tendsto_of_cone_antitone`, `Dynamics.tendsto_of_cone_squeeze`: compact-set convergence and monotone squeeze for curves ordered by a closed proper pointed cone in any Hausdorff real topological vector space.

**Sources**: [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1-5*; [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*


### Smith–Thieme and Hirsch Generic Convergence for Strongly Cone-Monotone $C^1$ Semiflows

`PaperLib.Dynamics.Monotone.GenericConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/GenericConvergence.lean) · 5 public theorems · 0 definitions · 1,121 lines

Proves the canonical Hirsch (1985, 1988) and Smith–Thieme (1991, Theorem 2.6) generic convergence theorem (`Dynamics.hirsch_smith_generic_convergence`) from standard Lean axioms for strongly `(K, V)`-monotone $C^1$ ODE semiflows on compact convex finite-dimensional domains with interior strongly `(K, V)`-positive linearizations and Hirsch–Smith equilibrium regularity, together with its ergonomic specializations (nowhere-dense non-convergent complement, extremal-or-isolated boundary equilibria, isolated equilibria, and finite equilibrium sets).

**Main declarations**

- `Dynamics.hirsch_smith_generic_convergence`: open-and-dense convergence (`closure (interior {x : ↥D | ...}) = Set.univ`) for strongly `(K, V)`-monotone $C^1$ semiflows.
- `Dynamics.isNowhereDense_nonConvergentSubtype_of_hirsch_smith`: nowhere-denseness of the non-convergent initial-condition set in `↥D`.
- `Dynamics.hirsch_smith_generic_convergence_of_boundary_extremal_or_isolated`, `Dynamics.hirsch_smith_generic_convergence_of_isolated_stationaryPoints`, `Dynamics.hirsch_smith_generic_convergence_of_finite_stationaryPoints`: ergonomic boundary-regularity, isolated-equilibria, and finite-equilibria corollaries.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Hirsch 1985](https://doi.org/10.1137/0516030), *Systems of Differential Equations that are Competitive or Cooperative II: Convergence Almost Everywhere*; [Hirsch 1988](https://doi.org/10.1515/crll.1988.383.1), *Stability and convergence in strongly monotone dynamical systems*; [Smith & Thieme 1991](https://doi.org/10.1137/0522070), *Convergence for Strongly Order-Preserving Semiflows*


### Krein–Rutman Hyperplane Exponential Decay and Local Convergence Near Neutral Equilibria

`PaperLib.Dynamics.Monotone.HyperplaneContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/HyperplaneContraction.lean) · 11 public theorems · 0 definitions · 955 lines

Develops the Krein–Rutman peripheral spectral gap, codimension-one hyperplane contraction, backward uniqueness, and local invariant-set convergence for strongly cone-monotone $C^1$ ODE semiflows on compact convex finite-dimensional domains:

- operator-exponential intertwining (`Dynamics.apply_exp_eq_of_comm`), connecting `NormedSpace.exp` across continuous linear intertwiners, subspace restrictions, and `tangentLinearization`, plus solid-cone and Lipschitz smoothness helpers (`Dynamics.isSolidCone_of_pointedCone`, `Dynamics.isStronglyPositiveOp_exp_of_hasStronglyPositiveLinearizationAt_top`, `Dynamics.stationary_f_eq_zero`, `Dynamics.exists_lipschitzOnWith_c1_compact_convex`, `Dynamics.tendsto_of_omegaLimit_subsingleton`);
- the **Krein–Rutman Peripheral Spectral Gap and Hyperplane Exponential Decay** theorem (`Dynamics.exists_exponentialDecay_hyperplane_of_ker_mem_cone`), proving that when `exp L` is strongly `C`-positive and `L` annihilates a nonzero vector of `C`, `L` preserves the codimension-one dual-eigenvector hyperplane `H = ker φ` and `exp (t • L|_H)` decays exponentially;
- backward injectivity of $C^1$ ODE semiflows on compact convex domains (`Dynamics.injOn_semiflow_of_c1`);
- **Local Convergence on Compact Invariant Subsets Near Neutral Interior Equilibria** (`Dynamics.convergentSetOn_of_invariant_subset_near_equilibrium`), proved directly by Duhamel's backward-orbit contraction on `H = ker φ` combined with Smith's Non-Ordering Principle.

**Main declarations**

- `Dynamics.apply_exp_eq_of_comm`: intertwining of `NormedSpace.exp` by continuous linear maps.
- `Dynamics.exists_exponentialDecay_hyperplane_of_ker_mem_cone`: peripheral spectral gap and exponential decay on the Krein–Rutman dual hyperplane `ker φ`.
- `Dynamics.injOn_semiflow_of_c1`: backward uniqueness (injectivity) of $C^1$ ODE semiflows.
- `Dynamics.convergentSetOn_of_invariant_subset_near_equilibrium`: local convergence of trajectories inside small compact forward-invariant neighborhoods of neutral interior equilibria.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Smith & Thieme 1991](https://doi.org/10.1137/0522070), *Convergence for Strongly Order-Preserving Semiflows*; [Hirsch 1988](https://doi.org/10.1515/crll.1988.383.1), *Stability and convergence in strongly monotone dynamical systems*


### Strongly Cone-Monotone Semiflows, Basins, and Smith's Non-Ordering Principle

`PaperLib.Dynamics.Monotone.LimitSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/LimitSet.lean) · 16 public theorems · 5 definitions · 696 lines

Order-preserving (`Dynamics.IsConeMonotoneOn`) and strongly order-preserving (`Dynamics.IsStronglyConeMonotoneOn`) continuous-time semiflows relative to `(K, V)`, openness of local attraction basins, conditional local attraction of order-interval endpoints, Smith's Non-Ordering Principle forbidding comparable distinct points in any $\omega$-limit set, global convergence under a unique stationary point, and global convergence for totally cone-ordered compact domains in arbitrary Hausdorff real topological vector spaces.

**Main declarations**

- `Dynamics.IsConeMonotoneOn`, `Dynamics.IsStronglyConeMonotoneOn`, `Dynamics.IsLocallyAttractingOn`, `Dynamics.attractionBasinOn`, `Dynamics.convergentSetOn`: cone monotonicity, strong `(K, V)`-monotonicity, local attraction, basins, and convergent initial condition sets.
- `Dynamics.isForwardInvariant_coneIcc`, `Dynamics.isStationaryPoint_of_tendsto_orbit`, `Dynamics.isOpen_subtype_attractionBasinOn`, `Dynamics.isLocallyAttractingOn_left_coneIcc`, `Dynamics.isLocallyAttractingOn_right_coneIcc`: forward invariance of cone order intervals between stationary points, openness of subtype basins, and monotone-orbit criteria for local endpoint attraction.
- `Dynamics.mem_omegaLimit_singleton_apply`, `Dynamics.eq_of_mem_omegaLimit_of_sub_mem_cone`: forward invariance of $\omega$-limit points in `D` and **Smith's Non-Ordering Principle**.
- `Dynamics.tendsto_unique_stationaryPoint_of_coneIcc`, `Dynamics.exists_tendsto_stationaryPoint_of_cone_total`: global convergence under a unique stationary point on a bounded cone interval and global convergence on totally cone-comparable compact domains.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Hirsch 1985](https://doi.org/10.1137/0516030), *Systems of Differential Equations that are Competitive or Cooperative II: Convergence Almost Everywhere*; [Hirsch 1988](https://doi.org/10.1515/crll.1988.383.1), *Stability and convergence in strongly monotone dynamical systems*; [Smith & Thieme 1990](https://doi.org/10.1137/0521036), *Quasi Convergence and Stability for Strongly Order-Preserving Semiflows*


### Colimiting, Absorption, and the Topological Limit Set Dichotomy

`PaperLib.Dynamics.Monotone.LimitSetDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/LimitSetDichotomy.lean) · 11 public theorems · 0 definitions · 801 lines

Develops the purely topological asymptotic structure of strongly `(K, V)`-monotone continuous-time semiflows on compact forward-invariant subsets `D` (`D - D ⊆ V`) of real normed vector spaces, without finite-dimensionality or smoothness assumptions:

- compactness, nonemptiness, connectedness, and backward invariance (surjectivity of time-`t` maps) of individual $\omega$-limit sets `omegaLimit atTop S {x}`;
- the **Colimiting Principle** (`Dynamics.isStationaryPoint_of_common_tendsto`), showing that any common sequential limit of distinct cone-ordered trajectories is a stationary point of `S`;
- the **Order Propagation Lemma** (`Dynamics.omegaLimit_order_propagation`), propagating strict inequalities `a <_K b` between simultaneous sequential limit points along the forward orbit of `a`;
- the **Hirsch–Smith Absorption Principle** (`Dynamics.omegaLimit_absorption_left` and `Dynamics.omegaLimit_absorption_right`) and **Limit Set Separation Principle** (`Dynamics.omegaLimit_separation_of_tendsto_lt`);
- the **Topological Limit Set Dichotomy** (`Dynamics.omegaLimit_dichotomy`), proving that for `x <_K y` in `D`, either `omegaLimit atTop S {x} ≪_{K, V} omegaLimit atTop S {y}` elementwise or `omegaLimit atTop S {x} = omegaLimit atTop S {y}` consists entirely of stationary points of `S`.

**Main declarations**

- `Dynamics.omegaLimit_singleton_subset`, `Dynamics.omegaLimit_singleton_nonempty`, `Dynamics.isCompact_omegaLimit_singleton`, `Dynamics.isConnected_omegaLimit_singleton`, `Dynamics.exists_preimage_omegaLimit_singleton`: compactness, connectedness, and surjectivity of semiflow maps on `omegaLimit atTop S {x}`.
- `Dynamics.isStationaryPoint_of_common_tendsto`: Colimiting Principle.
- `Dynamics.omegaLimit_order_propagation`: Order Propagation Lemma.
- `Dynamics.omegaLimit_absorption_left`, `Dynamics.omegaLimit_absorption_right`: Hirsch–Smith Absorption Principle.
- `Dynamics.omegaLimit_separation_of_tendsto_lt`: Limit Set Separation Principle.
- `Dynamics.omegaLimit_dichotomy`: Hirsch and Smith–Thieme Topological Limit Set Dichotomy.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Hirsch 1988](https://doi.org/10.1515/crll.1988.383.1), *Stability and convergence in strongly monotone dynamical systems*; [Smith & Thieme 1990](https://doi.org/10.1137/0521036), *Quasi Convergence and Stability for Strongly Order-Preserving Semiflows*; [Smith & Thieme 1991](https://doi.org/10.1137/0522070), *Convergence for Strongly Order-Preserving Semiflows*


### Tangent Linearizations, Kamke Positivity, and Equilibrium Regularity

`PaperLib.Dynamics.Monotone.Linearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/Linearization.lean) · 16 public theorems · 8 definitions · 590 lines

Standard Lean axioms analytic infrastructure for smooth finite-dimensional cone-monotone semiflows: restriction of Fréchet derivatives to an invariant tangent subspace `V`, strongly `(K, V)`-positive linearized semigroups $\exp(t L_{F, V}(x))$, Hirsch–Smith equilibrium regularity predicates, automatic tangent invariance of `fderiv` on convex domains with nonempty affine relative interior, the Kamke–Perron–Frobenius shift-power criterion for strong linearized cone positivity, the standard Lean axioms unique-stationary-point generic-convergence base case, and the planar rotation counterexample on the unit disk demonstrating sharpness of $\mathrm{ri}_V(K) \ne \emptyset$ and strong cone monotonicity.

**Main declarations**

- `Dynamics.tangentLinearization`, `Dynamics.HasStronglyPositiveLinearizationAt`, `Dynamics.IsIsolatedStationaryPointOn`, `Dynamics.IsConeExtremalOn`, `Dynamics.HirschSmithEquilibriumRegularity`: smooth linearization and equilibrium-regularity interfaces on `(D, V, K)`.
- `Dynamics.fderiv_mem_submodule_of_mapsTo_convex`, `Dynamics.hasStronglyPositiveLinearizationAt_of_shift_pow`: tangent subspace invariance of `fderiv` on convex sets and the Kamke shift-power criterion for `HasStronglyPositiveLinearizationAt`.
- `Dynamics.closure_interior_convergentSubtype_of_unique_stationaryPoint`: unconditional standard Lean axioms open-and-dense convergence when a bounded cone interval has a unique stationary point.
- `Dynamics.unitDisk2`, `Dynamics.planarRotationVectorField`, `Dynamics.planarDiskRotationSemiflow`, `Dynamics.planarDiskRotationSemiflow_sharpness`: smooth rotation semiflow on the compact convex Euclidean unit disk witnessing failure of generic convergence when the cone has empty relative interior.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Hirsch 1985](https://doi.org/10.1137/0516030), *Systems of Differential Equations that are Competitive or Cooperative II: Convergence Almost Everywhere*; [Smith & Thieme 1991](https://doi.org/10.1137/0522070), *Convergence for Strongly Order-Preserving Semiflows*


### Topological Fixed-Point Index and the Dancer–Hess Order-Interval Trichotomy

`PaperLib.Dynamics.Monotone.OrderInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/OrderInterval.lean) · 10 public theorems · 6 definitions · 728 lines

Discrete Dancer–Hess index-alternative on compact convex cone order intervals via the Granas–Leray–Schauder ANR fixed-point index `Dynamics.anrFixedPointIndex`, dyadic step-size approximation of stationary points and cone-monotone semiflow trajectories, and the unconditional continuous-time Dancer–Hess / Smith Order-Interval Tipping-Point Trichotomy and Bistability Theorem in arbitrary real normed spaces (with zero finite-dimensionality assumption).

**Main declarations**

- `Dynamics.exists_cone_step_or_fixed_of_anrFixedPointIndex`
- `Dynamics.exists_stationaryPoint_of_frequently_dyadic_fixed`, `Dynamics.exists_cone_monotone_orbit_of_frequently_dyadic`, `Dynamics.exists_cone_antitone_orbit_of_frequently_dyadic`
- `Dynamics.OrderTippingCase1`, `Dynamics.OrderTippingCase2`, `Dynamics.HasIntermediateStationaryPoint`, `Dynamics.OrderTippingCase3Bistable`, `Dynamics.orderInterval_trichotomy`, `Dynamics.orderInterval_bistable`

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Dancer & Hess 1991](https://doi.org/10.1515/crll.1991.419.125), *Stability of fixed points for order-preserving discrete-time dynamical systems*; [Fang & Zhao 2015](https://doi.org/10.4171/jems/556), *Bistable traveling waves for monotone semiflows with applications*; [Fang & Zhao 2014](https://doi.org/10.1137/140953939), *Traveling Waves for Monotone Semiflows with Weak Compactness*; [Liang & Zhao 2007](https://doi.org/10.1002/cpa.20154), *Asymptotic speeds of spread and traveling waves for monotone semiflows with applications*


### Planar Semiflow Witnesses and Sharpness Counterexamples on the Unit Square

`PaperLib.Dynamics.Monotone.PlanarSemiflows` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/PlanarSemiflows.lean) · 13 public theorems · 8 definitions · 867 lines

This module constructs two explicit closed-form continuous semiflows on the planar unit square `[0, 1]^2 = [(0, 0), (1, 1)]_{K, [0, 1]^2}` ordered by the standard nonnegative orthant cone `K = ℝ_{≥ 0}^2`, establishing both intended-domain non-vacuity and hypothesis sharpness for the Dancer–Hess / Smith Order-Interval Tipping-Point Trichotomy and Bistability Theorem (`Dynamics.orderInterval_trichotomy` and `Dynamics.orderInterval_bistable` in `PaperLib.Dynamics.Monotone.OrderInterval`).

**Main declarations**

- `Dynamics.orthantCone2`: the standard nonnegative orthant cone `ℝ_{≥ 0}^2` in `ℝ × ℝ`.
- `Dynamics.unitSquare2`: the compact convex planar unit square `[0, 1] × [0, 1]`.
- `Dynamics.planarBistableSemiflow`, `Dynamics.planarBistableSemiflow_spec`: closed-form 2D strongly `(orthantCone2, ⊤)`-monotone bistable semiflow on `unitSquare2` fixing `(0, 0)` and `(1, 1)` with unique intermediate stationary point `(1/2, 1/2)` and basins `{u ∈ [0, 1]^2 | u₁ + u₂ < 1}` and `{u ∈ [0, 1]^2 | u₁ + u₂ > 1}`.
- `Dynamics.planarWeakMonoSemiflow`, `Dynamics.planarWeakMonoSemiflow_sharpness`: closed-form 2D weakly `orthantCone2`-monotone semiflow on `unitSquare2` whose sole stationary points in `unitSquare2` are `(0, 0)` and `(1, 1)`, yet `S(t, (1, 0)) → (0, 0)` and `S(t, (0, 1)) → (1, 1)`.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Dancer & Hess 1991](https://doi.org/10.1515/crll.1991.419.125), *Stability of fixed points for order-preserving discrete-time dynamical systems*; [Hirsch 1985](https://doi.org/10.1137/0516030), *Systems of Differential Equations that are Competitive or Cooperative II: Convergence Almost Everywhere*


### Continuous Krein–Rutman Dual Eigenvectors and the Improved Limit Set Dichotomy

`PaperLib.Dynamics.Monotone.SpectralDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Monotone/SpectralDichotomy.lean) · 1 public theorems · 1 definitions · 908 lines

Proves the **Hirsch and Smith–Thieme Improved Limit Set Dichotomy** (`Dynamics.omegaLimit_improved_dichotomy`) on compact convex finite-dimensional domains `D₀` with solid pointed cone `C`:

1. if a connected $\omega$-limit set `L_set = omegaLimit atTop S₀ {x} = omegaLimit atTop S₀ {y}` of stationary points contains more than one point under `HirschSmithEquilibriumRegularity`, then every `e ∈ L_set` is non-isolated in `L_set`, lies in `interior D₀`, and satisfies `1 < gelfandRadius (exp (fderiv ℝ f e))`;
2. normalizing Krein–Rutman dual eigenvectors on `L_set` at an interior cone point `v_*` produces a continuous dual-functional family `φ_map : W → StrongDual ℝ W` on compact `L_set` with uniform spectral expansion `1 + 2 η₀ ≤ r(e)` and uniform cone bounds `α₀ ‖w‖ ≤ φ_map e w ≤ β₀ ‖w‖`;
3. combining uniform linearized time-`1` approximation of `(S₀ (n + 1) y - S₀ (n + 1) x)` along the nearest-equilibrium projection `eseq n ∈ L_set` with backward uniqueness contradicts `‖S₀ n y - S₀ n x‖ → 0`, forcing `L_set` to be a singleton `{e}`.

**Main declarations**

- `Dynamics.omegaLimit_improved_dichotomy`: Hirsch and Smith–Thieme Improved Limit Set Dichotomy.

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Smith & Thieme 1990](https://doi.org/10.1137/0521036), *Quasi Convergence and Stability for Strongly Order-Preserving Semiflows*; [Smith & Thieme 1991](https://doi.org/10.1137/0522070), *Convergence for Strongly Order-Preserving Semiflows*; [Hirsch 1988](https://doi.org/10.1515/crll.1988.383.1), *Stability and convergence in strongly monotone dynamical systems*


