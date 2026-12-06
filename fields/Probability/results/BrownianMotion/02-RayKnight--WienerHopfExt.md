# Brownian Motion — RayKnight – WienerHopfExt

Area `PaperLib.Probability.BrownianMotion` of DeepMind's PaperLib: 115 modules, 2,682 public theorems, 450 definitions. This file is part 2 of 2 (33 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RayKnight/FirstRayKnight` | 12 | Trotter's Local Time Theorem and the Continuous-Time First Ray–Knight Theorem |
| `RayKnight/LaplaceFunctional` | 1 | Laplace-Functional Equivalence and the First Ray–Knight Path Law |
| `RayKnight/LocalTime` | 31 | Continuous-Time Brownian Local Time, First Hitting Times of Zero, and Ray–Knight Paths |
| `RayKnight/SturmLiouvilleRiccati` | 8 | Sturm–Liouville Riccati Potentials and Bounded Zero-Drift Itô Expectations |
| `RayKnight/TanakaFormula` | 15 | Tanaka's Formula and Three-Increment Gaussian Occupation Bounds |
| `RayKnight/TanakaKolmogorov` | 1 | Sixth-Moment BDG Bounds and Jointly Continuous Tanaka Modification |
| `RayKnight/TrotterLocalTime` | 1 | Trotter's Existence Theorem for Jointly Continuous Brownian Local Time |
| `ReflectionHitting/Blumenthal` | 5 | Blumenthal's Zero-One Law for the Brownian Germ Filtration |
| `ReflectionHitting/FirstPassage` | 20 | Running Maximum, First-Passage Times, and Exponential Stopping Laplace Transform |
| `ReflectionHitting/IncrementTail` | 23 | Brownian Increment Running Maximum: Independence, Exponential Tail, Symmetry, and Moments |
| `ReflectionHitting/Persistence` | 55 | Discrete Persistence of Random Walks and Brownian Grid Inequalities |
| `ReflectionHitting/PostHitDisintegration` | 67 | Post-Hit Disintegration and First-Passage Interval Bounds |
| `ReflectionHitting/ReflectionLaw` | 11 | Lévy and Inverse Gaussian Hitting Laws and Bachelier's Reflection Law |
| `ReflectionHitting/SignChanges` | 6 | Infinitely Many Brownian Sign Changes and Zero Crossings |
| `ReflectionHitting/TimeInversion` | 11 | Kolmogorov Increment Moments, Strong Law at Infinity, and Time Inversion for Brownian Motion |
| `SchauderBridge` | 45 | Schauder-Basis Brownian Bridge on the Real Line |
| `SkewScale` | 28 | Piecewise-Linear Skew Brownian Scale Homeomorphism |
| `SphericalCapIntertwining` | 66 | Accelerated Spherical Brownian Motion, Cap Intertwinings, and Properties (under standard Lean |
| `SphericalCapRealization` | 9 | Circle Realization (`n = 0`), Sharpness Counterexamples, and Coupling Predicate APIs |
| `StrongMarkov` | 11 | Strong Markov Property for Filtered Brownian Motion |
| `SubBridge` | 18 | Orthogonal Sub-Bridge Decomposition of the Standard Brownian Bridge |
| `SuperBrownianMotion/HistoricalLogLaplace` | 20 | Historical Brownian Path Dynamics and Historical Mild Log-Laplace Equations |
| `SuperBrownianMotion/StoppedPath` | 28 | Stopped Skorokhod Path Spaces and Continuity of Path Stopping |
| `SuperBrownianMotion/TemperedMeasure` | 48 | Tempered Measures and Etheridge's `M_p` Topology |
| `SupportTheorem` | 17 | Wiener Tube Support Theorem and Continuous Barrier Survival for Brownian Motion |
| `SymmetricExit` | 42 | Symmetric Exit Times for Brownian Motion and Single-Step Skorokhod Embedding |
| `TwoBarrierReflection` | 4 | Two-Barrier Alternating Reflection and Wiener Barrier-Endpoint Law |
| `TwoSidedWiener/Basic` | 69 | Canonical Two-Sided Wiener Space, Shift Dynamical System, and Tempered Subspace |
| `TwoSidedWiener/Ergodic` | 55 | Strong Mixing, Stationary Gaussian Law, and Ergodic Tempered Wiener Space |
| `TwoSidedWiener/OrnsteinUhlenbeck` | 25 | Stationary Ornstein–Uhlenbeck Process on Tempered Two-Sided Wiener Space |
| `WaldIdentities` | 29 | Continuous-Time Bounded Optional Stopping and Wald's Identities for Brownian Motion |
| `WienerHopf` | 42 | Brownian Wiener–Hopf Factorization at Independent Exponential Horizons |
| `WienerHopfExt` | 52 | Wiener–Hopf Factorization of Drifted Brownian Motion |

### Trotter's Local Time Theorem and the Continuous-Time First Ray–Knight Theorem

`PaperLib.Probability.BrownianMotion.RayKnight.FirstRayKnight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/RayKnight/FirstRayKnight.lean) · 12 public theorems · 0 definitions · 355 lines

This module formalizes Trotter's existence theorem for jointly continuous Brownian local time and the continuous-time First Ray–Knight Theorem (Ray 1963; Knight 1963; Revuz–Yor Ch. XI §2 Thm. 2.2; Mörters–Peres Thm. 6.40) on canonical probability and continuous-path carriers, together with ergonomic choice-free interfaces, Meyer–Tanaka `(1 / 2)`-normalized corollaries, finite-grid and single-point marginal identities, and concrete realizations on the canonical Wiener gluing space `(ℕ → C(unitInterval, ℝ), stdWienerInfinitePi)`.

**Main declarations**

- `ProbabilityTheory.trotter_exists_isBrownianLocalTime` (`theorem`): Trotter's existence of jointly continuous Brownian local time `IsBrownianLocalTime P B L` for every `IsBrownianReal B P`.
- `ProbabilityTheory.first_ray_knight` (`theorem`): continuous-time First Ray–Knight Theorem in `C(Icc 0 a, ℝ)` for `0 < a`, `IsBrownianReal B P`, `IsBrownianLocalTime P (a + B_t) L`, and independent `IsBrownianReal W₁ P'`, `IsBrownianReal W₂ P'`.
- `ProbabilityTheory.IsBrownianReal.isBrownianLocalTime_brownianLocalTime`, `ProbabilityTheory.IsBrownianReal.isBrownianLocalTime_displacedLocalTime`: Trotter local-time specifications for `brownianLocalTime` and `displacedBrownianLocalTime` (defined in `PaperLib.Probability.BrownianMotion.RayKnight.LocalTime`).
- `ProbabilityTheory.IsBrownianReal.first_ray_knight_displacedLocalTime`, `ProbabilityTheory.first_ray_knight_meyerTanaka`, `ProbabilityTheory.IsBrownianReal.first_ray_knight_displacedLocalTime_meyerTanaka`, `ProbabilityTheory.first_ray_knight_finset`, `ProbabilityTheory.first_ray_knight_meyerTanaka_finset`, `ProbabilityTheory.first_ray_knight_eval`, `ProbabilityTheory.first_ray_knight_gluedWiener`.
- `ProbabilityTheory.not_isBrownianLocalTime_const`: standard Lean axioms negative `[Nontrivial]` witness proving no spatially constant process can admit a jointly continuous `dt`-occupation local time.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Rogers & Williams 2000](https://doi.org/10.1017/cbo9780511805141), *Diffusions, Markov Processes and Martingales*; [Ray 1963](https://doi.org/10.1215/ijm/1255645099), *Sojourn times of diffusion processes*; [Knight 1963](https://doi.org/10.1090/s0002-9947-1963-0154337-6), *Random Walks and a Sojourn Density Process of Brownian Motion*; [Trotter 1958](https://doi.org/10.1215/ijm/1255454547), *A property of Brownian motion paths*


### Laplace-Functional Equivalence and the First Ray–Knight Path Law

`PaperLib.Probability.BrownianMotion.RayKnight.LaplaceFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/RayKnight/LaplaceFunctional.lean) · 1 public theorems · 6 definitions · 1,471 lines

This module proves the continuous-time First Ray–Knight Theorem for `a > 0` (`ProbabilityTheory.first_ray_knight_of_pos`) from standard Lean axioms by matching the Laplace functionals of `stoppedLocalTimePath a ha.le B L` and `planarSquaredNormPath a W₁ W₂` on `C(Icc (0 : ℝ) a, ℝ)` across all compactly supported `C¹` nonnegative potentials `ψ` supported in `(0, a)`:

1. **Feynman–Kac stopped-local-time Laplace functional**: solving `h'' = 2 ψ h` (`h(a) = 1`, `h'(a) = 0`) via `exists_sturmLiouville_riccati` and applying Itô's formula to `(h(a + B_t) / h(0)) * exp(-∫_0^t ψ(a + B_s) ds)` stopped at `T₀ = inf {t ≥ 0 : a + B_t = 0}` together with the Revuz–Yor occupation-times identity yields `E[exp(-∫_0^a ψ(y) L_{T₀}(y) dy)] = 1 / h(0)`.
2. **Cameron–Martin squared-radial Laplace functional**: applying Itô's formula to `exp(β(t) W_i(t)^2 - ∫_0^t (ψ(s) W_i(s)^2 + β(s)) ds)` stopped at `a` along the Riccati solution `β = h' / (2 h)` (`β' + 2 β^2 = ψ`, `β(a) = 0`, `exp(-∫_0^a β) = √(h(0))`) yields `E[exp(-∫_0^a ψ(y) W_i(y)^2 dy)] = 1 / √(h(0))`, and coordinate independence squares this to `1 / h(0)`.
3. **One-sided `C¹` mollifier approximation and compact moment determinacy**: approximating finite nonnegative integer combinations of point evaluations on `(0, a]` by left-sided `C¹` mollifiers supported in `(0, a)` and using boundary vanishing at `x = 0` equates all mixed exponential moments `E[exp(-∑_{i ∈ I} n_i f(i))]`, hence all finite-dimensional marginals via `TauCeti.Measure.ext_of_forall_integral_monomial_eq_of_support`, and thus the path laws on `C(Icc (0 : ℝ) a, ℝ)` via `MeasureTheory.Measure.eq_iff_forall_finset_map_evalFinset_eq`.

**Main declarations**

- `ProbabilityTheory.first_ray_knight_of_pos`: continuous-time First Ray–Knight Theorem on `C(Icc (0 : ℝ) a, ℝ)` for `0 < a`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Rogers & Williams 2000](https://doi.org/10.1017/cbo9780511805141), *Diffusions, Markov Processes and Martingales*; [Itô & McKean 1996](https://doi.org/10.1007/978-3-642-62025-6), *Diffusion Processes and their Sample Paths*; [Ray 1963](https://doi.org/10.1215/ijm/1255645099), *Sojourn times of diffusion processes*; [Knight 1963](https://doi.org/10.1090/s0002-9947-1963-0154337-6), *Random Walks and a Sojourn Density Process of Brownian Motion*


### Continuous-Time Brownian Local Time, First Hitting Times of Zero, and Ray–Knight Paths

`PaperLib.Probability.BrownianMotion.RayKnight.LocalTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/RayKnight/LocalTime.lean) · 31 public theorems · 6 definitions · 839 lines

Flags: 3 formalization caveats

This module develops standard Lean axioms foundational infrastructure for continuous-time Brownian local times, first hitting times of the origin, and the compact-interval path functionals entering the First Ray–Knight Theorem:

1. **Jointly continuous Brownian local time (`ProbabilityTheory.IsBrownianLocalTime`)**: canonical predicate characterizing Trotter's local time `(L_t^X(x))_{x ∈ ℝ, t ≥ 0}` of a one-dimensional process `X : ℝ≥0 → Ω → ℝ` via the Revuz–Yor occupation-times formula `HasOccupationDensity P X (fun _ ↦ nnRealIdStieltjes) L`, vanishing at `t = 0`, almost-sure joint continuity on `ℝ × ℝ≥0`, evaluation measurability, and constancy across excursion intervals away from `x`. Proves spatial translation invariance (`IsBrownianLocalTime.const_add`), almost-sure pathwise uniqueness (`IsBrownianLocalTime.ae_eq_of_isBrownianLocalTime`) across all `(x, t) ∈ ℝ × ℝ≥0` via rational interval occupation integrals, and random-time evaluation measurability (`IsBrownianLocalTime.aemeasurable_eval_stopped`).
2. **First hitting time of the origin (`ProbabilityTheory.brownianZeroHittingTime`)**: for a displaced process `a + B_t` started at `a : ℝ`, defines `brownianZeroHittingTime a B ω = hittingAfter (fun t ω ↦ a + B t ω) {0} 0 ω`, relates it on continuous paths starting at `a ≥ 0` to `levelPassageTime (fun t ω ↦ -B t ω) a ω`, proves Borel measurability via a clean `C(ℝ≥0, ℝ)` modification (`IsBrownianReal.exists_clean_modification`), and proves almost-sure finiteness (`IsBrownianReal.ae_brownianZeroHittingTime_lt_top`) for every `a ≥ 0` and every real Brownian motion `IsBrownianReal B P`.
3. **Stopped local-time and squared-radial Brownian path functionals**: constructs the continuous paths `stoppedLocalTimePath a ha B L ω : C(Icc 0 a, ℝ)` and `planarSquaredNormPath a W₁ W₂ ω' : C(Icc 0 a, ℝ)`, proves `AEMeasurable` and evaluation laws, and establishes three base-case and hypothesis-sharpness theorems (under standard Lean axioms):
- `first_ray_knight_zero`: exact ZFC Ray–Knight law at the degenerate horizon `a = 0`;
- `integral_planarSquaredNormPath_eval_sq_ne_of_eq`: dropping stochastic independence (`W₁ = W₂`) strictly alters the fourth-order radial moment (`12 x^2 ≠ 8 x^2` for `x > 0`), so the planar squared-norm law genuinely depends on coordinate independence;
- `exists_drifted_zeroHittingTime_prob_lt_one`: adding positive upward drift `μ > 0` to `a + B_t` (`a > 0`) renders the origin-hitting time defective (`P.real {T < ⊤} = exp (-2 μ a) < 1`), so driftless Brownian recurrence is sharp for almost-sure stopping in the First Ray–Knight Theorem.

**Main declarations**

- `ProbabilityTheory.IsBrownianLocalTime`, `ProbabilityTheory.isBrownianLocalTime_iff`, `ProbabilityTheory.IsBrownianLocalTime.nonneg_ae`, `ProbabilityTheory.IsBrownianLocalTime.const_add`, `ProbabilityTheory.IsBrownianLocalTime.ae_eq_of_isBrownianLocalTime`, `ProbabilityTheory.IsBrownianLocalTime.aemeasurable_eval_stopped`, `ProbabilityTheory.brownianLocalTime`, `ProbabilityTheory.isBrownianLocalTime_brownianLocalTime_of_exists`, `ProbabilityTheory.brownianLocalTime_of_not_exists`, `ProbabilityTheory.displacedBrownianLocalTime`, `ProbabilityTheory.displacedBrownianLocalTime_def`, `ProbabilityTheory.displacedBrownianLocalTime_apply`, `ProbabilityTheory.isBrownianLocalTime_displacedBrownianLocalTime_of_exists`.
- `ProbabilityTheory.IsBrownianReal.exists_clean_modification`, `ProbabilityTheory.brownianZeroHittingTime`, `ProbabilityTheory.brownianZeroHittingTime_def`, `ProbabilityTheory.brownianZeroHittingTime_zero_of_eval_zero`, `ProbabilityTheory.brownianZeroHittingTime_eq_levelPassageTime_neg`, `ProbabilityTheory.IsBrownianReal.aemeasurable_brownianZeroHittingTime`, `ProbabilityTheory.IsBrownianReal.ae_brownianZeroHittingTime_lt_top`.
- `ProbabilityTheory.stoppedLocalTimePath`, `ProbabilityTheory.planarSquaredNormPath`, `ProbabilityTheory.IsBrownianLocalTime.aemeasurable_stoppedLocalTimePath`, `ProbabilityTheory.aemeasurable_planarSquaredNormPath`, `ProbabilityTheory.first_ray_knight_zero`, `ProbabilityTheory.integral_planarSquaredNormPath_eval_sq_of_indep`, `ProbabilityTheory.integral_planarSquaredNormPath_eval_sq_of_eq`, `ProbabilityTheory.integral_planarSquaredNormPath_eval_sq_ne_of_eq`, `ProbabilityTheory.exists_drifted_zeroHittingTime_prob_lt_one`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Itô & McKean 1996](https://doi.org/10.1007/978-3-642-62025-6), *Diffusion Processes and their Sample Paths*; [Trotter 1958](https://doi.org/10.1215/ijm/1255454547), *A property of Brownian motion paths*; [Ray 1963](https://doi.org/10.1215/ijm/1255645099), *Sojourn times of diffusion processes*; [Knight 1963](https://doi.org/10.1090/s0002-9947-1963-0154337-6), *Random Walks and a Sojourn Density Process of Brownian Motion*


### Sturm–Liouville Riccati Potentials and Bounded Zero-Drift Itô Expectations

`PaperLib.Probability.BrownianMotion.RayKnight.SturmLiouvilleRiccati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/RayKnight/SturmLiouvilleRiccati.lean) · 8 public theorems · 1 definitions · 640 lines

This module provides two analytical pillars for the Laplace-functional proof of the continuous-time First Ray–Knight Theorem:

1. **Volterra Sturm–Liouville and Riccati ODE solver (`ProbabilityTheory.exists_sturmLiouville_riccati`)**: for every `a > 0` and compactly supported `C¹` nonnegative potential `ψ : ℝ → ℝ` supported in `(0, a)`, constructs a `C²` solution `h : ℝ → ℝ` to `h'' = 2 ψ h` with `h(a) = 1`, `h'(a) = 0`, `1 ≤ h(y)`, and `h(y) ≤ h(0)` for `y ≥ 0`, together with its logarithmic Riccati transform `β = h' / (2 h)` satisfying `β' + 2 β^2 = ψ`, `β ≤ 0`, `β(a) = 0`, and `exp (-∫_0^a β(s) ds) = √(h(0))`.
2. **Continuous Brownian Itô process algebra and bounded zero-drift expectation**: proves `IsItoProcess.const_mul`, `IsItoProcess.sq`, `IsItoProcess.mul_process`, `IsItoProcess.timeIntegral_of_continuous`, `IsItoProcess.deterministic_of_contDiff`, and `IsItoProcess.integral_eq_integral_zero_of_bdd`.

**Main declarations**

- `ProbabilityTheory.exists_sturmLiouville_riccati`: Volterra Sturm–Liouville and Riccati existence and positivity bounds for `ψ ∈ C¹_c((0, a))`, `ψ ≥ 0`.
- `ProbabilityTheory.IsItoProcess.const_mul`, `ProbabilityTheory.IsItoProcess.sq`, `ProbabilityTheory.IsItoProcess.mul_process`, `ProbabilityTheory.IsItoProcess.timeIntegral_of_continuous`, `ProbabilityTheory.IsItoProcess.deterministic_of_contDiff`, `ProbabilityTheory.IsItoProcess.integral_eq_integral_zero_of_bdd`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Ray 1963](https://doi.org/10.1215/ijm/1255645099), *Sojourn times of diffusion processes*; [Knight 1963](https://doi.org/10.1090/s0002-9947-1963-0154337-6), *Random Walks and a Sojourn Density Process of Brownian Motion*


### Tanaka's Formula and Three-Increment Gaussian Occupation Bounds

`PaperLib.Probability.BrownianMotion.RayKnight.TanakaFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/RayKnight/TanakaFormula.lean) · 15 public theorems · 5 definitions · 1,348 lines

Flags: 2 formalization caveats

This module develops the quartic-spline positive-part mollifier, smoothed occupation density, Itô representation and `L²` convergence to the Tanaka pre-local-time, and the three-increment Gaussian occupation-cube bound for standard one-dimensional Brownian motion.

**Main declarations**

- `ProbabilityTheory.tanakaKernel`, `ProbabilityTheory.tanakaDeriv`, `ProbabilityTheory.tanakaSmoothOcc`, `ProbabilityTheory.tanakaPreLocalTime`: spline mollifier kernel, its antiderivative, smoothed occupation-time integral, and Tanaka pre-local-time.
- `ProbabilityTheory.integral_sq_tanakaSmoothOcc_sub_le`, `ProbabilityTheory.tendsto_integral_sq_tanakaSmoothOcc_dyadic`: `L²(P)` error estimate and dyadic `L²(P)` convergence of smoothed occupation integrals to `tanakaPreLocalTime`.
- `ProbabilityTheory.integral_cube_indicator_Ioc_le`: three-increment Gaussian occupation-cube bound `𝔼[(∫_{0 < s ≤ T} 1_{(a, b]}(W_s) ds)^3] ≤ 48 (√T)^3 (b - a)^3`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Tanaka 1963](https://doi.org/10.1007/bf00532497), *Note on continuous additive functional of the 1-dimensional Brownian path*; [Barlow & Yor 1981](https://doi.org/10.1007/bf00532117), *(Semi-) martingale inequalities and local times*


### Sixth-Moment BDG Bounds and Jointly Continuous Tanaka Modification

`PaperLib.Probability.BrownianMotion.RayKnight.TanakaKolmogorov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/RayKnight/TanakaKolmogorov.lean) · 1 public theorems · 0 definitions · 613 lines

This module establishes sixth-moment Burkholder–Davis–Gundy spatial and temporal increment bounds for `ProbabilityTheory.tanakaPreLocalTime` and applies two-parameter Kolmogorov–Chentsov continuity (`p = 6`, `q = 3 > 2`) to construct an everywhere jointly continuous modification `Y : ℝ → ℝ≥0 → Ω → ℝ` approximated in `L²(P)` along dyadic scales by `tanakaSmoothOcc`.

**Main declarations**

- `ProbabilityTheory.exists_tanakaModification`: existence of a Borel-measurable, everywhere jointly continuous field `Y : ℝ → ℝ≥0 → Ω → ℝ` on `(Ω, P)` that is the `L²(P)` dyadic limit of `tanakaSmoothOcc W (2⁻¹ ^ n) x t`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Barlow & Yor 1981](https://doi.org/10.1007/bf00532117), *(Semi-) martingale inequalities and local times*; [Tanaka 1963](https://doi.org/10.1007/bf00532497), *Note on continuous additive functional of the 1-dimensional Brownian path*; [Burkholder & Gundy 1970](https://doi.org/10.1007/bf02394573), *Extrapolation and interpolation of quasi-linear operators on martingales*


### Trotter's Existence Theorem for Jointly Continuous Brownian Local Time

`PaperLib.Probability.BrownianMotion.RayKnight.TrotterLocalTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/RayKnight/TrotterLocalTime.lean) · 1 public theorems · 0 definitions · 1,316 lines

This module completes the unconditional construction of jointly continuous Brownian local time (`ProbabilityTheory.IsBrownianReal.exists_isBrownianLocalTime`) from standard Lean axioms: dyadic `L²(P)` (hence `L¹(P)`) convergence of `tanakaSmoothOcc` to the jointly continuous Kolmogorov–Chentsov modification `Y` from `TanakaKolmogorov` transfers initial vanishing, time monotonicity, excursion constancy off `{s : W_s = x}`, and rational-rectangle occupation identities, which extend by monotone-class / π-λ induction to the full Revuz–Yor occupation-times formula (`HasOccupationDensity`).

**Main declarations**

- `ProbabilityTheory.IsBrownianReal.exists_isBrownianLocalTime`: Trotter's theorem asserting that every one-dimensional standard Brownian motion `IsBrownianReal B P` admits a jointly continuous occupation-density local time `L : Ω → ℝ → StieltjesFunction ℝ≥0`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Itô & McKean 1996](https://doi.org/10.1007/978-3-642-62025-6), *Diffusion Processes and their Sample Paths*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Trotter 1958](https://doi.org/10.1215/ijm/1255454547), *A property of Brownian motion paths*; [Tanaka 1963](https://doi.org/10.1007/bf00532497), *Note on continuous additive functional of the 1-dimensional Brownian path*; [Barlow & Yor 1981](https://doi.org/10.1007/bf00532117), *(Semi-) martingale inequalities and local times*


### Blumenthal's Zero-One Law for the Brownian Germ Filtration

`PaperLib.Probability.BrownianMotion.ReflectionHitting.Blumenthal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/ReflectionHitting/Blumenthal.lean) · 5 public theorems · 0 definitions · 152 lines

This module proves Blumenthal's zero-one law and almost-sure constancy at time zero for real Brownian motion:

1. **Null-augmented time-zero natural σ-algebra**: every event in `(Filtration.natural W hmeas).nullAugment P 0` has probability `0` or `1`, and every real random variable measurable with respect to this σ-algebra is almost surely constant.
2. **Raw right-continuous germ σ-algebra**: via right-continuity of the augmented Brownian filtration, every event in `(Filtration.natural W hmeas).rightCont 0` has probability `0` or `1`, and every germ-measurable real random variable is almost surely constant.
3. **Domain-authentic witness**: `exists_gluedWiener_blumenthal_witness` confirms both the germ zero-one law and strict non-triviality at positive time `t = 1` on `stdWienerInfinitePi`.

**Main declarations**

- `IsPreBrownianReal.measure_eq_zero_or_one_of_measurableSet_nullAugment_natural_zero`, `IsBrownianReal.measure_eq_zero_or_one_of_measurableSet_rightCont_natural_zero`, `IsPreBrownianReal.exists_ae_eq_const_of_measurable_nullAugment_natural_zero`, `IsBrownianReal.exists_ae_eq_const_of_measurable_rightCont_natural_zero`.
- `ProbabilityTheory.exists_gluedWiener_blumenthal_witness`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Blumenthal 1957](https://doi.org/10.1090/s0002-9947-1957-0088102-2), *An Extended Markov Property*; [Hunt 1956](https://doi.org/10.1090/s0002-9947-1956-0079377-3), *Some Theorems Concerning Brownian Motion*


### Running Maximum, First-Passage Times, and Exponential Stopping Laplace Transform

`PaperLib.Probability.BrownianMotion.ReflectionHitting.FirstPassage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/ReflectionHitting/FirstPassage.lean) · 20 public theorems · 3 definitions · 593 lines

Flags: 1 formalization caveat

This module develops pathwise running maxima, level first-passage times, linearly drifted Brownian motion, and the exponential stopping Laplace transform for filtered Brownian motion on `[0, ∞)`:

1. **Running maximum, level first-passage time, and linearly drifted Brownian motion**: canonical definitions `processRunningMax`, `levelPassageTime`, and `driftedBrownian`, with compact-interval attainment, stopping-time and Borel measurability, and the pathwise duality `levelPassageTime X a ω ≤ T ↔ a ≤ processRunningMax X T ω` for continuous paths.
2. **Exponential stopping identity and drifted first-passage Laplace transform**: for any filtered pre-Brownian motion `W` with continuous paths starting at `0`, optional sampling along dyadic ceiling stopping approximations yields the general drifted Laplace transform `E[exp(-lam τ^μ_a) 1_{τ^μ_a < ∞}] = exp(a (μ - √(μ^2 + 2 lam)))` for all `μ ∈ ℝ`, `a > 0`, and `lam ≥ 0`. This immediately implies almost-sure finiteness `P(τ^μ_a < ∞) = 1` for `μ ≥ 0` and exact defective hitting probability `P.real(τ^μ_a < ∞) = exp(2 μ a) < 1` for `μ < 0`.

**Main declarations**

- `ProbabilityTheory.processRunningMax`, `ProbabilityTheory.processRunningMax_def`, `ProbabilityTheory.processRunningMax_zero`, `ProbabilityTheory.exists_mem_Icc_eq_processRunningMax`, `ProbabilityTheory.le_processRunningMax_of_mem_Icc`, `ProbabilityTheory.processRunningMax_le_iff`.
- `ProbabilityTheory.levelPassageTime`, `ProbabilityTheory.levelPassageTime_def`, `ProbabilityTheory.levelPassageTime_le_iff_le_processRunningMax`, `ProbabilityTheory.levelPassageTime_spec_of_lt_top`.
- `ProbabilityTheory.driftedBrownian`, `ProbabilityTheory.driftedBrownian_apply`, `ProbabilityTheory.driftedBrownian_zero_one`, `ProbabilityTheory.continuous_driftedBrownian`, `ProbabilityTheory.adapted_driftedBrownian`, `ProbabilityTheory.measurable_driftedBrownian`.
- `ProbabilityTheory.isStoppingTime_levelPassageTime`, `ProbabilityTheory.measurable_levelPassageTime`, `ProbabilityTheory.measurable_processRunningMax`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.prob_levelPassageTime_driftedBrownian_lt_top`, `IsFilteredPreBrownianReal.integral_indicator_exp_neg_mul_levelPassageTime_driftedBrownian`, `IsFilteredPreBrownianReal.probReal_levelPassageTime_driftedBrownian_lt_top_of_neg`, `IsFilteredPreBrownianReal.probReal_levelPassageTime_driftedBrownian_lt_top_lt_one_of_neg`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Folks & Chhikara 1978](https://doi.org/10.1111/j.2517-6161.1978.tb01039.x), *The Inverse Gaussian Distribution and its Statistical Application—A Review*; [Wald 1944](https://doi.org/10.1214/aoms/1177731235), *On Cumulative Sums of Random Variables*; [Doob 1954](https://doi.org/10.1090/s0002-9947-1954-0064347-x), *Semimartingales and Subharmonic Functions*


### Brownian Increment Running Maximum: Independence, Exponential Tail, Symmetry, and Moments

`PaperLib.Probability.BrownianMotion.ReflectionHitting.IncrementTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/ReflectionHitting/IncrementTail.lean) · 23 public theorems · 1 definitions · 955 lines

Flags: 1 formalization caveat

This module develops the pathwise and distributional theory of the two-sided Brownian increment running maximum $\sup_{u \in [s, t]} |W_u - W_s|$:

1. **Increment running maximum (`ProbabilityTheory.incrementRunningMaxAbs`)**: canonical definition `sSup ((fun u ↦ |W u ω - W s ω|) '' Icc s t)`, with basic API (`incrementRunningMaxAbs_def`, `incrementRunningMaxAbs_self`, `incrementRunningMaxAbs_nonneg`, `le_incrementRunningMaxAbs_of_mem_Icc`, `incrementRunningMaxAbs_le_iff`, compact attainment `exists_mem_Icc_eq_incrementRunningMaxAbs`), decomposition into one-sided shifted running maxima `incrementRunningMaxAbs_eq_max_processRunningMax`, and Borel measurability `measurable_incrementRunningMaxAbs`.
2. **Independence of post-`s` increments and running maxima from `ℱ s`**: specializing the strong Markov theorem at deterministic time `s` yields independence of the entire post-`s` shifted process `ω ↦ (u ↦ W (s + u) ω - W s ω)`, the pair `(W t - W s, incrementRunningMaxAbs W s t)`, and `incrementRunningMaxAbs W s t` from `ℱ s`, together with `IndepFun` and `IndepSet` corollaries for `ℱ s`-measurable random variables and events.
3. **Sub-Gaussian reflection tail bound**: for `s < t` and `0 ≤ r`, `P.real {ω | r < incrementRunningMaxAbs W s t ω} ≤ 4 * exp (-r ^ 2 / (2 * ((t : ℝ) - s)))`, together with the non-strict-horizon `s ≤ t` variant.
4. **Odd-moment symmetry on running-maximum balls**: for `s ≤ t`, `0 ≤ r`, and `k : ℕ`, `∫ ω in {ω | incrementRunningMaxAbs W s t ω ≤ r}, (W t ω - W s ω) ^ (2 * k + 1) ∂P = 0`, proved by countable-rational projective-limit invariance under path negation.
5. **All-order polynomial moments and integrability**: explicit upper bounds on `E[((W t - W s)^2)^m]` and `E[(incrementRunningMaxAbs W s t)^m]` for all `m : ℕ` and `s ≤ t`, together with `Integrable (fun ω ↦ incrementRunningMaxAbs W s t ω ^ m) P`.
6. **Domain-authentic Wiener-space witness**: `exists_gluedWiener_incrementRunningMaxAbs_witness` on `stdWienerInfinitePi` with `gluedWienerProcess`.

**Main declarations**

- `ProbabilityTheory.incrementRunningMaxAbs`, `ProbabilityTheory.incrementRunningMaxAbs_def`, `ProbabilityTheory.incrementRunningMaxAbs_self`, `ProbabilityTheory.incrementRunningMaxAbs_nonneg`, `ProbabilityTheory.le_incrementRunningMaxAbs_of_mem_Icc`, `ProbabilityTheory.incrementRunningMaxAbs_le_iff`, `ProbabilityTheory.exists_mem_Icc_eq_incrementRunningMaxAbs`, `ProbabilityTheory.incrementRunningMaxAbs_eq_max_processRunningMax`, `ProbabilityTheory.measurable_incrementRunningMaxAbs`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.indep_comap_shifted_filtration`, `IsFilteredPreBrownianReal.indep_comap_pair_incrementRunningMaxAbs_filtration`, `IsFilteredPreBrownianReal.indep_comap_incrementRunningMaxAbs_filtration`, `IsFilteredPreBrownianReal.indepFun_pair_incrementRunningMaxAbs_of_stronglyMeasurable`, `IsFilteredPreBrownianReal.indepFun_incrementRunningMaxAbs_of_stronglyMeasurable`, `IsFilteredPreBrownianReal.indepSet_incrementRunningMaxAbs_le`.
- `ProbabilityTheory.IsPreBrownianReal.measureReal_lt_incrementRunningMaxAbs_le`, `ProbabilityTheory.IsPreBrownianReal.measureReal_le_incrementRunningMaxAbs_le`, `TauCeti.Probability.IsFilteredPreBrownianReal.measureReal_lt_incrementRunningMaxAbs_le`.
- `ProbabilityTheory.IsPreBrownianReal.setIntegral_sub_pow_odd_incrementRunningMaxAbs_le_eq_zero`.
- `ProbabilityTheory.IsPreBrownianReal.integral_sub_sq_pow_le`, `ProbabilityTheory.IsPreBrownianReal.integrable_incrementRunningMaxAbs_pow`, `ProbabilityTheory.IsPreBrownianReal.integral_incrementRunningMaxAbs_pow_le`.
- `ProbabilityTheory.exists_gluedWiener_incrementRunningMaxAbs_witness`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Lévy 1939](https://openalex.org/W1137073061), *Sur certains processus stochastiques homogènes*; [Hunt 1956](https://doi.org/10.1090/s0002-9947-1956-0079377-3), *Some Theorems Concerning Brownian Motion*; [Li & Shao 2001](https://doi.org/10.1016/s0169-7161(01)19019-x), *Gaussian processes: Inequalities, small ball probabilities and applications*


### Discrete Persistence of Random Walks and Brownian Grid Inequalities

`PaperLib.Probability.BrownianMotion.ReflectionHitting.Persistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/ReflectionHitting/Persistence.lean) · 55 public theorems · 10 definitions · 1,284 lines

This module formalizes exact discrete persistence for symmetric atomless random walks via Sparre Andersen / Feller combinatorial time-reversal duality, transfers it to finite-grid positivity probabilities of pre-Brownian motion with sharp two-sided Wallis / Feller bounds, and proves the Brownian grid-comparison inequalities (scaling, deletion, right translation, tail contraction, and the $\tfrac{1}{2}$-tail lower bound) culminating in the non-equidistant grid upper bound:

1. **Random-walk positive persistence (`ProbabilityTheory.walkPositivePersistenceProb`, `ProbabilityTheory.walkPositivePersistenceProb_eq_centralBinomHalf`)**: for any symmetric, atomless (`NullSingletonClass`) Borel probability measure $\nu$ on $\mathbb{R}$, $\mathbf{P}_0(\forall k \in \{1, \dots, m\},\, S_k > 0) = \binom{2m}{m} / 4^m$ for all $m$.
2. **Pre-Brownian finite-grid persistence & Feller's bounds (`ProbabilityTheory.finiteGridPosProb`, `ProbabilityTheory.finiteGridNegProb`, `ProbabilityTheory.posGridProb`)**: equality of `finiteGridPosProb` and `finiteGridNegProb` across any `IsPreBrownianReal` process, exact evaluation `posGridProb_fin_succ` on $\{1, \dots, n\}$, and Feller's $n^{-1/2}$ bounds.
3. **Brownian grid transformations and maximum-gap reduction**: scaling invariance (`posGridProb_smul`), deletion/subgrid monotonicity (`posGridProb_le_comp`, `posGridProb_le_erase`), right translation (`posGridProb_le_add_const`), tail increment contraction (`posGridProb_le_contract_tail`), the $1/2$-tail inequality (`half_mul_posGridProb_tail_le`), and the non-equidistant upper bound (`posGridProb_le_unit_of_maxGap`, `posGridProb_le_unit_of_gridMaxGap`).
4. **Exact and sharpness witnesses**: exact grid comparison `3 / 8 < 1 / 2` on `![1, 2]` versus `![2]`, atomless sharpness on `Measure.dirac 0`, symmetry sharpness on `gaussianReal 1 1`, and an active canonical pre-Brownian witness.

**Main declarations**

- `ProbabilityTheory.walkPositivePersistenceProb`, `ProbabilityTheory.walkPositivePersistenceProb_eq_centralBinomHalf`.
- `ProbabilityTheory.finiteGridPosProb`, `ProbabilityTheory.finiteGridNegProb`, `ProbabilityTheory.posGridProb`, `ProbabilityTheory.IsPreBrownianReal.finiteGridPosProb_eq_posGridProb`, `ProbabilityTheory.IsPreBrownianReal.finiteGridNegProb_eq_finiteGridPosProb`, `ProbabilityTheory.posGridProb_fin_succ`, `ProbabilityTheory.IsPreBrownianReal.finiteGridPosProb_fin_succ`, `ProbabilityTheory.inv_two_mul_sqrt_le_posGridProb_fin_succ`, `ProbabilityTheory.posGridProb_fin_succ_le_inv_sqrt`, `ProbabilityTheory.half_mul_rpow_le_posGridProb_fin_succ`, `ProbabilityTheory.posGridProb_fin_succ_le_rpow`.
- `ProbabilityTheory.posGridProb_smul`, `ProbabilityTheory.posGridProb_le_comp`, `ProbabilityTheory.posGridProb_le_of_range_subset`, `ProbabilityTheory.posGridProb_le_erase`, `ProbabilityTheory.posGridProb_le_add_const`, `ProbabilityTheory.posGridProb_le_contract_tail`, `ProbabilityTheory.half_mul_posGridProb_tail_le`, `ProbabilityTheory.gridMaxGap`, `ProbabilityTheory.posGridProb_le_unit_of_maxGap`, `ProbabilityTheory.posGridProb_le_unit_of_gridMaxGap`.
- `ProbabilityTheory.posGridProb_vec_one_two`, `ProbabilityTheory.posGridProb_vec_two`, `ProbabilityTheory.posGridProb_vec_one_two_lt_two`, `ProbabilityTheory.not_walkPositivePersistenceProb_eq_centralBinomHalf_dirac`, `ProbabilityTheory.not_walkPositivePersistenceProb_eq_centralBinomHalf_gaussian_drift`, `ProbabilityTheory.exists_canonical_preBrownian_persistence_witness`.

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Sparre Andersen 1953](https://doi.org/10.7146/math.scand.a-10385), *On the fluctuations of sums of random variables*; [Aurzada & Simon 2015](https://doi.org/10.1007/978-3-319-23138-9_3), *Persistence Probabilities and Exponents*


### Post-Hit Disintegration and First-Passage Interval Bounds

`PaperLib.Probability.BrownianMotion.ReflectionHitting.PostHitDisintegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/ReflectionHitting/PostHitDisintegration.lean) · 67 public theorems · 9 definitions · 1,455 lines

Flags: 3 formalization caveats

This module bridges continuous-time Brownian motion (`IsBrownianReal`) to finite-grid post-hitting disintegration integrals and establishes quantitative analytic bounds and stochastic-dominance monotonicity for conditional first-passage interval weights:

1. **Conditional hitting-time density, normalized kernel, and guarded interval weights**: `levyHittingDensity`, `condHittingDensity`, `condHittingKernel`, `hittingIntervalWeight` (with explicit boundary guard at nonpositive endpoints), integral representation, telescoping sum, exact Mills'-ratio factorization, and two-sided kernel enclosures.
2. **Mean value enclosures and single-crossing threshold monotonicity**: mean value representation on `(u, v] ⊆ (0, 1]`, explicit Birnbaum upper and Szarek–Werner lower bounds, monotone likelihood ratio, unique density crossing point `tStar ∈ (0, 1)`, discrete single-crossing of interval weights, and threshold monotonicity of weighted sums.
3. **Post-hit residual probabilities and bias enclosures**: `postHitResidualProb`, `postHitUpperTerm`, `postHitBiasIntegral`, `postHitUpperBound`, `postHitLowerBound`, global antitonicity, measurability, and two-sided integrated bounds.
4. **Strong Markov post-hit disintegration directly on `IsBrownianReal`**: exact first-passage interval probability and missed-grid disintegration identity on arbitrary continuous-path Brownian motions `IsBrownianReal B P`, with direct upper/lower enclosures and a domain-authentic Wiener-space witness on `stdWienerInfinitePi`.

**Main declarations**

- `ProbabilityTheory.levyHittingDensity`, `ProbabilityTheory.condHittingDensity`, `ProbabilityTheory.condHittingKernel`, `ProbabilityTheory.hittingIntervalWeight`, `ProbabilityTheory.hittingIntervalWeight_eq_integral`, `ProbabilityTheory.sum_hittingIntervalWeight_eq_one`, `ProbabilityTheory.condHittingDensity_eq_inv_two_mul_millsRatio_mul_kernel`, `ProbabilityTheory.half_mul_condHittingKernel_lt_condHittingDensity`, `ProbabilityTheory.condHittingDensity_lt_condHittingKernel`.
- `ProbabilityTheory.exists_hittingIntervalWeight_eq_mul_condHittingDensity`, `ProbabilityTheory.hittingIntervalWeight_le_birnbaum`, `ProbabilityTheory.szarekWerner_le_hittingIntervalWeight`, `ProbabilityTheory.exists_unique_condHittingDensity_crossing`, `ProbabilityTheory.exists_single_crossing_hittingIntervalWeight`, `ProbabilityTheory.monotoneOn_sum_mul_hittingIntervalWeight`, `ProbabilityTheory.strictMonoOn_sum_mul_hittingIntervalWeight`.
- `ProbabilityTheory.postHitResidualProb`, `ProbabilityTheory.postHitBiasIntegral`, `ProbabilityTheory.postHitUpperTerm`, `ProbabilityTheory.postHitUpperBound`, `ProbabilityTheory.postHitLowerBound`, `ProbabilityTheory.postHitLowerBound_le_postHitBiasIntegral`, `ProbabilityTheory.postHitBiasIntegral_le_postHitUpperBound`, `ProbabilityTheory.half_mul_hittingIntervalWeight_last_le_postHitLowerBound`.
- `ProbabilityTheory.IsBrownianReal.probReal_levelPassageTime_Ioc_div_eq_hittingIntervalWeight`, `ProbabilityTheory.IsBrownianReal.prob_missed_grid_given_hit_eq_postHitBiasIntegral`, `ProbabilityTheory.IsBrownianReal.postHitLowerBound_le_prob_missed_grid_given_hit`, `ProbabilityTheory.IsBrownianReal.prob_missed_grid_given_hit_le_postHitUpperBound`.
- `ProbabilityTheory.exists_gluedWiener_postHitDisintegration_witness`.

**Sources**: [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Aurzada & Simon 2015](https://doi.org/10.1007/978-3-319-23138-9_3), *Persistence Probabilities and Exponents*; [Durbin 1971](https://doi.org/10.1017/s0021900200035543), *Boundary-crossing probabilities for the Brownian motion and Poisson processes and techniques for computing the power of the Kolmogorov-Smirnov test*; [Hunt 1956](https://doi.org/10.1090/s0002-9947-1956-0079377-3), *Some Theorems Concerning Brownian Motion*


### Lévy and Inverse Gaussian Hitting Laws and Bachelier's Reflection Law

`PaperLib.Probability.BrownianMotion.ReflectionHitting.ReflectionLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/ReflectionHitting/ReflectionLaw.lean) · 11 public theorems · 0 definitions · 361 lines

This module derives the exact first-passage and running-maximum laws of real Brownian motion and positively drifted Brownian motion from the general drifted exponential stopping Laplace transform:

1. **Lévy first-passage law and Désiré André reflection**: at drift `μ = 0`, the finite-part first-passage time `τ^W_a` (`a > 0`) has law `levyMeasure 0 (a^2)` and satisfies `P {τ^W_a ≤ T} = P {a ≤ |W T|} = 2 * P {a ≤ W T}`.
2. **Inverse Gaussian hitting law under positive drift**: for `μ > 0` and `a > 0`, the finite-part first-passage time `τ^μ_a` has law `inverseGaussianMeasure (a / μ) (a^2)`, with mean `a / μ` and variance `a / μ^3`.
3. **Bachelier's reflection law and half-normal running maximum**: for `T > 0`, `P {a ≤ processRunningMax W T} = P {a ≤ |W T|} = 2 * P {a ≤ W T}` (`a ≥ 0`), so `processRunningMax W T` has law `foldedNormalMeasure 0 √T` and expectation `√(2 * T / π)`.
4. **Domain-authentic witness**: `exists_gluedWiener_reflection_hitting_witness` simultaneously realizes all drift regimes (`μ = 0, 1, -1`) and running-maximum expectation on `stdWienerInfinitePi`.

**Main declarations**

- `TauCeti.Probability.IsFilteredPreBrownianReal.hasLaw_levelPassageTime_levyMeasure`, `TauCeti.Probability.IsFilteredPreBrownianReal.measure_levelPassageTime_le_eq_abs`, `TauCeti.Probability.IsFilteredPreBrownianReal.measure_levelPassageTime_le_eq_two_mul`.
- `IsFilteredPreBrownianReal.hasLaw_levelPassageTime_driftedBrownian_inverseGaussianMeasure`, `TauCeti.Probability.IsFilteredPreBrownianReal.integral_levelPassageTime_driftedBrownian`, `TauCeti.Probability.IsFilteredPreBrownianReal.variance_levelPassageTime_driftedBrownian`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.measure_le_processRunningMax_eq_abs`, `TauCeti.Probability.IsFilteredPreBrownianReal.measure_le_processRunningMax_eq_two_mul`, `TauCeti.Probability.IsFilteredPreBrownianReal.hasLaw_processRunningMax_foldedNormalMeasure`, `TauCeti.Probability.IsFilteredPreBrownianReal.integral_processRunningMax`.
- `ProbabilityTheory.exists_gluedWiener_reflection_hitting_witness`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Lévy 1939](https://openalex.org/W1137073061), *Sur certains processus stochastiques homogènes*; [Folks & Chhikara 1978](https://doi.org/10.1111/j.2517-6161.1978.tb01039.x), *The Inverse Gaussian Distribution and its Statistical Application—A Review*


### Infinitely Many Brownian Sign Changes and Zero Crossings

`PaperLib.Probability.BrownianMotion.ReflectionHitting.SignChanges` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/ReflectionHitting/SignChanges.lean) · 6 public theorems · 0 definitions · 495 lines

This module proves that real one-dimensional Brownian motion oscillates across zero infinitely often on every right neighborhood `(0, ε]` of the origin, and — via the strong Markov property — oscillates across its stopped level infinitely often immediately after any almost-surely finite stopping time:

1. **Immediate positive excursions (`IsPreBrownianReal.ae_exists_Ioc_pos`)**: for any pre-Brownian motion `W` under `P` and any `ε > 0`, almost surely there exists `t ∈ (0, ε]` with `W t ω > W 0 ω`. The proof evaluates `W` along the geometric sequence `s_k = ε · (N² + 1)^{-(m - k)}` (`1 ≤ k ≤ m`), isolating the independent Gaussian increments by the union bound and passing to `N → ∞` and then `m → ∞`.
2. **Infinitely many sign changes near zero (`IsPreBrownianReal.ae_forall_infinite_pos_and_neg_Ioc`, `IsPreBrownianReal.ae_forall_infinite_pos_and_neg_Icc`)**: by Brownian sign symmetry (`IsPreBrownianReal.neg`) and countable intersection over `ε_n = (n + 1)⁻¹`, almost surely for every `ε > 0` both `{t ∈ (0, ε] | 0 < W t ω}` and `{t ∈ (0, ε] | W t ω < 0}` are infinite.
3. **Infinitely many zero crossings (`IsBrownianReal.ae_forall_infinite_zero_Ioc`)**: for a continuous-path Brownian motion `W`, the intermediate value theorem between alternating strictly positive and strictly negative visits yields almost surely that for every `ε > 0`, `{t ∈ (0, ε] | W t ω = 0}` is infinite.
4. **Post-stopping-time oscillations** (`IsFilteredPreBrownianReal.ae_forall_infinite_signChanges_after_stoppingTime`): combining the zero-time result with the strong Markov property (`isBrownianReal_shiftedBrownian`), after any almost-surely finite stopping time `τ`, a filtered Brownian motion almost surely exceeds, falls below, and revisits `W (τ ω) ω` infinitely often in every `(τ ω, τ ω + ε]`.
5. **Domain-authentic Wiener-space witness (`exists_gluedWiener_signChanges_witness`)**: realizes both immediate sign changes/zeros near `0` and immediate level-`1` crossings after `levelPassageTime gluedWienerProcess 1` on `stdWienerInfinitePi`.

**Main declarations**

- `ProbabilityTheory.IsPreBrownianReal.ae_exists_Ioc_pos`, `ProbabilityTheory.IsPreBrownianReal.ae_forall_infinite_pos_and_neg_Ioc`, `ProbabilityTheory.IsPreBrownianReal.ae_forall_infinite_pos_and_neg_Icc`, `ProbabilityTheory.IsBrownianReal.ae_forall_infinite_zero_Ioc`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.ae_forall_infinite_signChanges_after_stoppingTime`.
- `ProbabilityTheory.exists_gluedWiener_signChanges_witness`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Itô & McKean 1996](https://doi.org/10.1007/978-3-642-62025-6), *Diffusion Processes and their Sample Paths*; [Blumenthal 1957](https://doi.org/10.1090/s0002-9947-1957-0088102-2), *An Extended Markov Property*; [Lévy 1939](https://openalex.org/W1137073061), *Sur certains processus stochastiques homogènes*; [Hunt 1956](https://doi.org/10.1090/s0002-9947-1956-0079377-3), *Some Theorems Concerning Brownian Motion*


### Kolmogorov Increment Moments, Strong Law at Infinity, and Time Inversion for Brownian Motion

`PaperLib.Probability.BrownianMotion.ReflectionHitting.TimeInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/ReflectionHitting/TimeInversion.lean) · 11 public theorems · 1 definitions · 335 lines

Flags: 1 formalization caveat

This module develops arbitrary-even-order Kolmogorov continuity moments, the strong law of large numbers at infinity, and time-inversion invariance for real Brownian motion on `[0, ∞)`:

1. **Arbitrary-order Kolmogorov moments**: exact even increment moments `E[(W_t - W_s)^{2n}] = (2n - 1)!! |t - s|^n` and exact `edist` Lebesgue moments verifying `IsKolmogorovProcess` with exponents `(2n, n)` and sharp constant `(2n - 1)!!` for every `n ≥ 1`.
2. **Strong law of large numbers at infinity**: `W_t / t → 0` almost surely as `t → ∞` for any filtered pre-Brownian motion with almost surely continuous paths (and hence for any Brownian motion with strongly measurable coordinates), proved via Doob's continuous-time maximal inequality on `W_t^4` and Borel–Cantelli.
3. **Time inversion**: canonical definition `timeInvertedProcess W` (`t ↦ t W_{1/t}`) with basic API and invariance of both `IsPreBrownianReal` and `IsBrownianReal`.

**Main declarations**

- `ProbabilityTheory.IsPreBrownianReal.integral_sub_pow_two_mul`, `ProbabilityTheory.IsPreBrownianReal.lintegral_edist_pow_two_mul`, `ProbabilityTheory.IsPreBrownianReal.isKolmogorovProcess_pow_two_mul`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.ae_tendsto_div_atTop_zero`, `ProbabilityTheory.IsBrownianReal.ae_tendsto_div_atTop_zero`.
- `ProbabilityTheory.timeInvertedProcess`, `ProbabilityTheory.timeInvertedProcess_def`, `ProbabilityTheory.timeInvertedProcess_zero`, `ProbabilityTheory.timeInvertedProcess_of_pos`, `ProbabilityTheory.measurable_timeInvertedProcess`, `ProbabilityTheory.IsPreBrownianReal.timeInvertedProcess`, `ProbabilityTheory.IsBrownianReal.timeInvertedProcess`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lévy 1939](https://openalex.org/W1137073061), *Sur certains processus stochastiques homogènes*; [Doob 1949](https://doi.org/10.1214/aoms/1177729991), *Heuristic Approach to the Kolmogorov-Smirnov Theorems*


### Schauder-Basis Brownian Bridge on the Real Line

`PaperLib.Probability.BrownianMotion.SchauderBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SchauderBridge.lean) · 45 public theorems · 5 definitions · 598 lines

Flags: 1 formalization caveat

This module develops the real-line dyadic Schauder-basis Brownian bridge expansion and bridges it directly to the `C(unitInterval, ℝ)` Lévy–Ciesielski construction in `PaperLib.Probability.BrownianMotion.LevyCiesielski`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.dyadicOverlap`: length of `[0, x] ∩ [k * 2⁻ʳ, (k + 1) * 2⁻ʳ]` for `x ≥ 0`.
- `PaperLib.ProbabilityTheory.dyadicTent`: unnormalized dyadic Schauder tent on `ℝ` defined by `dyadicOverlap (r + 1) (2 * k) x - dyadicOverlap (r + 1) (2 * k + 1) x`.
- `PaperLib.ProbabilityTheory.levyCiesielskiLevelTerm`: scale-`r` Schauder bridge term `√(2 ^ r) * ∑ k ∈ Finset.range (2 ^ r), dyadicTent r k x * Z (r, k)`.
- `PaperLib.ProbabilityTheory.levyCiesielskiPartialSum`: finite truncation over `r < L` of `levyCiesielskiLevelTerm`.
- `PaperLib.ProbabilityTheory.levyCiesielskiBridge`: multiscale series `∑' r : ℕ, levyCiesielskiLevelTerm Z r x`.

**Main results**

- `PaperLib.ProbabilityTheory.dyadicOverlap_of_le_left`, `PaperLib.ProbabilityTheory.dyadicOverlap_of_mem_Icc`, `PaperLib.ProbabilityTheory.dyadicOverlap_of_right_le`, `PaperLib.ProbabilityTheory.dyadicOverlap_nonneg`, `PaperLib.ProbabilityTheory.dyadicOverlap_le`, `PaperLib.ProbabilityTheory.continuous_dyadicOverlap`, `PaperLib.ProbabilityTheory.measurable_dyadicOverlap`: piecewise formulas, bounds, and regularity of dyadic overlaps.
- `PaperLib.ProbabilityTheory.dyadicTent_eq_zero_of_le_left`, `PaperLib.ProbabilityTheory.dyadicTent_eq_zero_of_right_le`, `PaperLib.ProbabilityTheory.dyadicTent_eq_zero_of_notMem_Ioo`, `PaperLib.ProbabilityTheory.dyadicTent_eq_zero_of_floor_ne`, `PaperLib.ProbabilityTheory.dyadicTent_of_mem_left`, `PaperLib.ProbabilityTheory.dyadicTent_of_mem_right`, `PaperLib.ProbabilityTheory.dyadicTent_midpoint`, `PaperLib.ProbabilityTheory.dyadicTent_nonneg`, `PaperLib.ProbabilityTheory.dyadicTent_le`, `PaperLib.ProbabilityTheory.abs_dyadicTent_le`, `PaperLib.ProbabilityTheory.dyadicTent_apply_zero`, `PaperLib.ProbabilityTheory.dyadicTent_apply_one`, `PaperLib.ProbabilityTheory.continuous_dyadicTent`, `PaperLib.ProbabilityTheory.measurable_dyadicTent`, `PaperLib.ProbabilityTheory.sqrt_two_pow_mul_dyadicTent_eq_schauderTent`: support, dyadic floor localization, piecewise shape, endpoint vanishing, regularity, and bridge to `ProbabilityTheory.schauderTent`.
- `PaperLib.ProbabilityTheory.levyCiesielskiLevelTerm_eq_schauderLevelSum`, `PaperLib.ProbabilityTheory.levyCiesielskiLevelTerm_apply_zero`, `PaperLib.ProbabilityTheory.levyCiesielskiLevelTerm_apply_one`, `PaperLib.ProbabilityTheory.continuous_levyCiesielskiLevelTerm`, `PaperLib.ProbabilityTheory.measurable_levyCiesielskiLevelTerm`, `PaperLib.ProbabilityTheory.abs_levyCiesielskiLevelTerm_le_of_forall`: level-sum bridge, endpoint vanishing, regularity, and disjoint-support bound.
- `PaperLib.ProbabilityTheory.levyCiesielskiPartialSum_apply_zero`, `PaperLib.ProbabilityTheory.levyCiesielskiPartialSum_apply_one`, `PaperLib.ProbabilityTheory.continuous_levyCiesielskiPartialSum`, `PaperLib.ProbabilityTheory.measurable_levyCiesielskiPartialSum`: endpoint vanishing and regularity of partial sums.
- `PaperLib.ProbabilityTheory.levyCiesielskiBridge_apply_zero`, `PaperLib.ProbabilityTheory.levyCiesielskiBridge_apply_one`, `PaperLib.ProbabilityTheory.levyCiesielskiBridge_eq_levyCiesielskiPath_of_summable`: endpoint vanishing and path identification with `ProbabilityTheory.levyCiesielskiPath`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Ciesielski 1961](https://doi.org/10.1090/s0002-9947-1961-0132591-2), *Hölder conditions for realizations of Gaussian processes*


### Piecewise-Linear Skew Brownian Scale Homeomorphism

`PaperLib.Probability.BrownianMotion.SkewScale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SkewScale.lean) · 28 public theorems · 5 definitions · 340 lines

This module develops the piecewise-linear scale homeomorphism `r_q : ℝ → ℝ` and its inverse `s_q : ℝ → ℝ` associated with one-dimensional skew Brownian motion of transmission parameter `q ∈ (0, 1)` (Harrison–Shepp 1981; Lejay 2006):

**Main definitions**

- `PaperLib.ProbabilityTheory.skewScaleMap`: piecewise-linear skew scale map `x / (1 - q) · 1_{x > 0} + x / q · 1_{x ≤ 0}`.
- `PaperLib.ProbabilityTheory.skewScaleInv`: inverse piecewise-linear skew scale map `(1 - q) x · 1_{x > 0} + q x · 1_{x ≤ 0}`.
- `PaperLib.ProbabilityTheory.skewScaleOrderIso`: order isomorphism `ℝ ≃o ℝ` induced by `skewScaleMap q` for `q ∈ Set.Ioo (0 : ℝ) 1`.
- `PaperLib.ProbabilityTheory.skewScaleHomeomorph`: homeomorphism `ℝ ≃ₜ ℝ` induced by `skewScaleMap q` for `q ∈ Set.Ioo (0 : ℝ) 1`.

**Main results**

- `PaperLib.ProbabilityTheory.skewScaleMap_pos_iff`, `PaperLib.ProbabilityTheory.skewScaleInv_pos_iff`, `PaperLib.ProbabilityTheory.skewScaleMap_skewScaleInv`, `PaperLib.ProbabilityTheory.skewScaleInv_skewScaleMap`: sign preservation and two-sided inverse identities for `q ∈ (0, 1)`.
- `PaperLib.ProbabilityTheory.strictMono_skewScaleMap`, `PaperLib.ProbabilityTheory.strictMono_skewScaleInv`, `PaperLib.ProbabilityTheory.lipschitzWith_skewScaleMap`, `PaperLib.ProbabilityTheory.lipschitzWith_skewScaleInv`, `PaperLib.ProbabilityTheory.continuous_skewScaleMap`, `PaperLib.ProbabilityTheory.continuous_skewScaleInv`: strict monotonicity, Lipschitz bounds, and continuity of `skewScaleMap q` and `skewScaleInv q`.
- `PaperLib.ProbabilityTheory.hasDerivWithinAt_skewScaleMap_Ioi`, `PaperLib.ProbabilityTheory.hasDerivWithinAt_skewScaleMap_Iio_nonpos`, `PaperLib.ProbabilityTheory.skewScaleMap_symmDeriv_zero`, `PaperLib.ProbabilityTheory.skewScaleMap_jump_zero`: one-sided derivatives, symmetric derivative at `0`, and derivative jump at `0`.

**Sources**: [Harrison & Shepp 1981](https://doi.org/10.1214/aop/1176994472), *On Skew Brownian Motion*; [Lejay 2006](https://doi.org/10.1214/154957807000000013), *On the constructions of the skew Brownian motion*


### Accelerated Spherical Brownian Motion, Cap Intertwinings, and Properties (under standard Lean

`PaperLib.Probability.BrownianMotion.SphericalCapIntertwining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SphericalCapIntertwining.lean) · 66 public theorems · 8 definitions · 1,288 lines

axioms)

**Main declarations**

- `PaperLib.ProbabilityTheory.sphereC2Domain`, `PaperLib.ProbabilityTheory.sphereCoordDynkin`, `PaperLib.ProbabilityTheory.IsAcceleratedSphericalBrownianMotion`, `PaperLib.ProbabilityTheory.IsRadialCapDiffusion`, `PaperLib.ProbabilityTheory.IsSphericalCapIntertwining`, `PaperLib.ProbabilityTheory.IsFullCoupledSphericalCap`, `PaperLib.ProbabilityTheory.IsReflectionCoupledSphericalCap`, `PaperLib.ProbabilityTheory.IsAntipodalSphericalCapDiffusion`.
- `PaperLib.ProbabilityTheory.IsAcceleratedSphericalBrownianMotion.map_eq_sphericalHeatMeasure`, `PaperLib.ProbabilityTheory.IsAcceleratedSphericalBrownianMotion.map_unitSphereEquiv`, `PaperLib.ProbabilityTheory.IsSphericalCapIntertwining.map_unitSphereEquiv`, `PaperLib.ProbabilityTheory.IsSphericalCapIntertwining.ae_hittingTime_eq_sInf`, `PaperLib.ProbabilityTheory.IsSphericalCapIntertwining.hasLaw_at_hittingTime`, `PaperLib.ProbabilityTheory.IsSphericalCapIntertwining.prob_hittingTime_eq_zero`, `PaperLib.ProbabilityTheory.IsSphericalCapIntertwining.isSharpStrictStrongStationaryTime`, `PaperLib.ProbabilityTheory.IsSphericalCapIntertwining.separationDiscrepancy_eq_probReal_ge`, `PaperLib.ProbabilityTheory.IsSphericalCapIntertwining.probReal_ge_eq_one_sub_heatKernel`.

**Literature-linked results**

- *theorem, close match* — Proves Dynkin martingale properties, orthogonal invariance, radial diffusion SDE characterizations for the three spherical-cap couplings, heat-measure marginal identification, and sharp strong-stationary-time and separation-discrepancy identities. (66 declarations; Coulibaly-Pasquier & Miclo 2021; Arnaudon, Coulibaly-Pasquier & Miclo 2024; Rogers & Pitman 1981; Kendall 1986)

**Sources**: [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Itô & McKean 1996](https://doi.org/10.1007/978-3-642-62025-6), *Diffusion Processes and their Sample Paths*; [Coulibaly-Pasquier & Miclo 2021](https://doi.org/10.24033/msmf.479), *On the evolution by duality of domains on manifolds*; [Arnaudon, Coulibaly-Pasquier & Miclo 2024](https://doi.org/10.5802/jep.258), *Couplings of Brownian motions with set-valued dual processes on Riemannian manifolds*; [Rogers & Pitman 1981](https://doi.org/10.1214/aop/1176994363), *Markov Functions*; [Lindvall & Rogers 1986](https://doi.org/10.1214/aop/1176992442), *Coupling of Multidimensional Diffusions by Reflection*; [Kendall 1986](https://doi.org/10.1080/17442508608833419), *Nonnegative ricci curvature and the brownian coupling property*


### Circle Realization (`n = 0`), Sharpness Counterexamples, and Coupling Predicate APIs

`PaperLib.Probability.BrownianMotion.SphericalCapRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SphericalCapRealization.lean) · 9 public theorems · 0 definitions · 542 lines

Explicit circle realization (under standard Lean axioms), hypothesis-sharpness counterexamples, stopped-path measurability helpers, and `@[grind =]` `_iff` characterizations accompanying `PaperLib.Probability.BrownianMotion.SphericalCapIntertwining`:

1. **Definitional `_iff` characterizations** for the three concrete spherical-cap coupling predicates (`isFullCoupledSphericalCap_iff`, `isReflectionCoupledSphericalCap_iff`, `isAntipodalSphericalCapDiffusion_iff`).
2. **Circle realization (`n = 0`) (under standard Lean axioms)**: `PaperLib.ProbabilityTheory.isAcceleratedSphericalBrownianMotion_circle` realizes accelerated spherical Brownian motion on $\mathbb{S}^1$ via `t ↦ cos(√2 W_t) x + sin(√2 W_t) x⊥`.
3. **Hypothesis-sharpness counterexamples (under standard Lean axioms)**:
- `PaperLib.ProbabilityTheory.not_isAcceleratedSphericalBrownianMotion_const`,
- `PaperLib.ProbabilityTheory.not_isEntranceAbsorptionDiffusion_zero_drift`,
- `PaperLib.ProbabilityTheory.not_isEntranceAbsorptionDiffusion_double_volatility`.
4. **Stopped-path measurability and compact-cap law pushforward**:
- `PaperLib.ProbabilityTheory.IsRadialCapDiffusion.measurable_hittingTime_prod_stopped`,
- `PaperLib.ProbabilityTheory.map_stopped_sphereClosedCapCompact_eq`.

**Main results**

- `PaperLib.ProbabilityTheory.isFullCoupledSphericalCap_iff`, `PaperLib.ProbabilityTheory.isReflectionCoupledSphericalCap_iff`, `PaperLib.ProbabilityTheory.isAntipodalSphericalCapDiffusion_iff`.
- `PaperLib.ProbabilityTheory.isAcceleratedSphericalBrownianMotion_circle`, `PaperLib.ProbabilityTheory.not_isAcceleratedSphericalBrownianMotion_const`, `PaperLib.ProbabilityTheory.not_isEntranceAbsorptionDiffusion_zero_drift`, `PaperLib.ProbabilityTheory.not_isEntranceAbsorptionDiffusion_double_volatility`, `PaperLib.ProbabilityTheory.IsRadialCapDiffusion.measurable_hittingTime_prod_stopped`, `PaperLib.ProbabilityTheory.map_stopped_sphereClosedCapCompact_eq`.

**Literature-linked results**

- *theorem, close match* — Proves definitional characterizations of the three spherical-cap coupling predicates, explicit circle Brownian realization at `n = 0`, drift and volatility sharpness counterexamples, and stopped compact-cap law transfer. (9 declarations; Arnaudon, Coulibaly-Pasquier & Miclo 2024; Coulibaly-Pasquier & Miclo 2021; Lindvall & Rogers 1986)

**Sources**: [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Itô & McKean 1996](https://doi.org/10.1007/978-3-642-62025-6), *Diffusion Processes and their Sample Paths*; [Arnaudon, Coulibaly-Pasquier & Miclo 2024](https://doi.org/10.5802/jep.258), *Couplings of Brownian motions with set-valued dual processes on Riemannian manifolds*; [Coulibaly-Pasquier & Miclo 2021](https://doi.org/10.24033/msmf.479), *On the evolution by duality of domains on manifolds*; [Lindvall & Rogers 1986](https://doi.org/10.1214/aop/1176992442), *Coupling of Multidimensional Diffusions by Reflection*


### Strong Markov Property for Filtered Brownian Motion

`PaperLib.Probability.BrownianMotion.StrongMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/StrongMarkov.lean) · 11 public theorems · 2 definitions · 756 lines

This module establishes the strong Markov property for a filtered pre-Brownian motion `hW : TauCeti.Probability.IsFilteredPreBrownianReal ℱ W P` with continuous sample paths at an almost-surely finite stopping time `τ : Ω → WithTop ℝ≥0` (`IsStoppingTime ℱ τ`):

1. **Shifted process (`ProbabilityTheory.shiftedBrownian`)**: `shiftedBrownian W τ t ω := W (t + (τ ω).untopD 0) ω - W ((τ ω).untopD 0) ω`, with definitional API, zero-time identity, deterministic-time specialization, and measurability via upward dyadic stopping approximation (`TauCeti.dyadicCeilTime`).
2. **Stopped increment factorization**: for every monotone grid `t : Fin (m + 1) → ℝ≥0` and every event `A` in the stopped $\sigma$-algebra `hτ.measurableSpace`, the restricted pushforward law of the shifted increments equals `P A` times the product law `Measure.pi (fun i ↦ gaussianReal 0 (t i.succ - t i.castSucc))`.
3. **Strong Markov theorem**:
- `TauCeti.Probability.IsFilteredPreBrownianReal.isBrownianReal_shiftedBrownian`: the shifted process `shiftedBrownian W τ` is a standard `IsBrownianReal` under `P`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.indep_shiftedBrownian_stoppedMeasurableSpace`: for everywhere-continuous paths, the entire shifted process `ω ↦ (t ↦ shiftedBrownian W τ t ω)` is independent of the stopped $\sigma$-algebra `hτ.measurableSpace`.
4. **Domain-authentic Wiener-space witness**: on `stdWienerInfinitePi` with `gluedWienerProcess` and the first-passage time `levelPassageTime gluedWienerProcess 1`, `shiftedBrownian` is a standard Brownian motion independent of the stopped $\sigma$-algebra.

**Main declarations**

- `ProbabilityTheory.shiftedBrownian`, `ProbabilityTheory.shiftedBrownian_def`, `ProbabilityTheory.shiftedBrownian_apply`, `ProbabilityTheory.shiftedBrownian_zero`, `ProbabilityTheory.shiftedBrownian_const`, `ProbabilityTheory.measurable_shiftedBrownian`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.map_restrict_shiftedBrownian_increments`, `TauCeti.Probability.IsFilteredPreBrownianReal.hasLaw_shiftedBrownian_increments`, `TauCeti.Probability.IsFilteredPreBrownianReal.isPreBrownianReal_shiftedBrownian`, `TauCeti.Probability.IsFilteredPreBrownianReal.isBrownianReal_shiftedBrownian`, `TauCeti.Probability.IsFilteredPreBrownianReal.indep_shiftedBrownian_stoppedMeasurableSpace`.
- `ProbabilityTheory.exists_gluedWiener_strongMarkov_witness`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hunt 1956](https://doi.org/10.1090/s0002-9947-1956-0079377-3), *Some Theorems Concerning Brownian Motion*; [Blumenthal 1957](https://doi.org/10.1090/s0002-9947-1957-0088102-2), *An Extended Markov Property*


### Orthogonal Sub-Bridge Decomposition of the Standard Brownian Bridge

`PaperLib.Probability.BrownianMotion.SubBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SubBridge.lean) · 18 public theorems · 4 definitions · 635 lines

Flags: 2 formalization caveats

This module constructs the orthogonal sub-bridge decomposition of a path `γ : C(unitInterval, ℝ)` on any nondegenerate closed subinterval `[c, d] ⊆ [0, 1]`, proves stochastic independence of the interior and exterior components under `stdBrownianBridgeMeasure`, and establishes Brownian bridge scaling of the rescaled interior component:

1. **Interior and exterior bridge projections (`ProbabilityTheory.subBridge`, `ProbabilityTheory.outsideBridge`)**: clamping to `[c, d]` and subtracting the affine secant chord between `(c, γ c)` and `(d, γ d)` produces `subBridge c d γ`, vanishing outside `(c, d)`, while `outsideBridge c d γ` agrees with `γ` outside `(c, d)` and linearly interpolates across `[c, d]`, with `subBridge_add_outsideBridge`.
2. **Orthogonal independence (`ProbabilityTheory.indepFun_subBridge_outsideBridge`)**: zero cross-covariance and joint Gaussianity yield path-space independence of `subBridge c d` and `outsideBridge c d` under `stdBrownianBridgeMeasure`.
3. **Brownian bridge scaling (`ProbabilityTheory.rescaleMap`, `ProbabilityTheory.rescaleSubBridge`, `ProbabilityTheory.indepFun_rescaleSubBridge_outsideBridge`, `ProbabilityTheory.hasLaw_rescale_subBridge`)**: mapping `[c, d]` affinely onto `[0, 1]` and scaling by `(d - c)^(-1/2)` gives a standard Brownian bridge independent of `outsideBridge c d`.

**Main declarations**

- `ProbabilityTheory.subBridge`, `ProbabilityTheory.subBridge_apply_of_lt`, `ProbabilityTheory.subBridge_apply_of_mem_Icc`, `ProbabilityTheory.subBridge_apply_of_le`, `ProbabilityTheory.subBridge_apply_of_ge`, `ProbabilityTheory.continuous_subBridge`.
- `ProbabilityTheory.outsideBridge`, `ProbabilityTheory.outsideBridge_def`, `ProbabilityTheory.subBridge_add_outsideBridge`, `ProbabilityTheory.outsideBridge_apply_of_not_mem_Ioo`, `ProbabilityTheory.outsideBridge_apply_of_mem_Icc`, `ProbabilityTheory.continuous_outsideBridge`.
- `ProbabilityTheory.indepFun_subBridge_outsideBridge`.
- `ProbabilityTheory.rescaleMap`, `ProbabilityTheory.continuous_rescaleMap`, `ProbabilityTheory.rescaleSubBridge`, `ProbabilityTheory.rescaleSubBridge_def`, `ProbabilityTheory.rescaleSubBridge_apply`, `ProbabilityTheory.continuous_rescaleSubBridge`, `ProbabilityTheory.indepFun_rescaleSubBridge_outsideBridge`, `ProbabilityTheory.hasLaw_rescale_subBridge`.

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Doob 1949](https://doi.org/10.1214/aoms/1177729991), *Heuristic Approach to the Kolmogorov-Smirnov Theorems*; [Vervaat 1979](https://doi.org/10.1214/aop/1176995155), *A Relation between Brownian Bridge and Brownian Excursion*


### Historical Brownian Path Dynamics and Historical Mild Log-Laplace Equations

`PaperLib.Probability.BrownianMotion.SuperBrownianMotion.HistoricalLogLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SuperBrownianMotion/HistoricalLogLaplace.lean) · 20 public theorems · 7 definitions · 1,498 lines

Develops the stopped Euclidean Brownian path dynamics (`appendContinuousPath`, `historicalBrownianStoppedLaw`, `historicalBrownianExpect`, Chapman–Kolmogorov Markov semigroup law `historicalBrownianExpect_semigroup`, ancestral invariance, and terminal heat-semigroup bridge) and the historical mild log-Laplace equation (`IsHistoricalMildLogLaplaceSolOn`) with global uniqueness (`eq_of_isHistoricalMildLogLaplaceSolOn`), global existence (`exists_isHistoricalMildLogLaplaceSolOn`) via monotone shifted-Duhamel iteration, and exact explicit solutions for ancestral and terminal functionals.

**Public declarations** (extracted from source; the module docstring lists none)

`appendContinuousPath`, `continuousOn_Ici_stopAt_appendContinuousPath`, `measurable_stopAt_appendContinuousPath`, `historicalBrownianStoppedLaw`, `historicalBrownianExpect`, `historicalBrownianExpect_self`, `historicalBrownianExpect_ancestral`, `historicalBrownianExpect_terminal`, `historicalBrownianExpect_semigroup`, `measurable_historicalBrownianExpect_param`, `IsHistoricalMildLogLaplaceSolOn`, `eq_of_isHistoricalMildLogLaplaceSolOn`, `isHistoricalMildLogLaplaceSolOn_ancestral`, `isHistoricalMildLogLaplaceSolOn_terminal`, `exists_isHistoricalMildLogLaplaceSolOn`

**Sources**: [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Dawson & Perkins 1991](https://doi.org/10.1090/memo/0454), *Historical processes*


### Stopped Skorokhod Path Spaces and Continuity of Path Stopping

`PaperLib.Probability.BrownianMotion.SuperBrownianMotion.StoppedPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SuperBrownianMotion/StoppedPath.lean) · 28 public theorems · 8 definitions · 730 lines

Develops stopped càdlàg paths (`PaperLib.ProbabilityTheory.stopAt`), Borel measurability of stopping on general separable pseudometric Borel spaces (`measurable_stopAt`), joint evaluation measurability (`measurable_uncurry_eval`), stopped path slices `stoppedPathSlice`, the stopped path space `StoppedPathSpace`, closedness of the stopped path graph (`StoppedPathSpace.isClosed_range_toProd`) and slices (`isClosed_stoppedPathSlice`), closedness of post-$\tau$ continuous paths (`isClosed_continuousOn_Ioi`), continuity of `stopAt τ` on post-$\tau$ continuous paths (`continuousOn_stopAt_continuousOn_Ioi`), and stopped finite measures `IsStoppedFiniteMeasure`.

**Public declarations** (extracted from source; the module docstring lists none)

`stopAt`, `continuous_stopAt_path`, `continuous_const_path`, `measurable_const_path`, `measurable_stopAt`, `measurable_uncurry_eval`, `stoppedPathSlice`, `StoppedPathSpace`, `toProd`, `ofPoint`, `continuous_toProd`, `continuous_time`, `continuous_proj`, `continuous_ofPoint`, `isClosed_range_toProd`, `isClosed_stoppedPathSlice`, `isClosed_continuousOn_Ioi`, `continuousOn_stopAt_continuousOn_Ioi`, `IsStoppedFiniteMeasure`, `isStoppedFiniteMeasure_zero`, `isStoppedFiniteMeasure_map_const`

**Sources**: [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Le Gall 1999](https://doi.org/10.1007/978-3-0348-8683-3), *Spatial Branching Processes, Random Snakes and Partial Differential Equations*; [Dawson & Perkins 1991](https://doi.org/10.1090/memo/0454), *Historical processes*


### Tempered Measures and Etheridge's `M_p` Topology

`PaperLib.Probability.BrownianMotion.SuperBrownianMotion.TemperedMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SuperBrownianMotion/TemperedMeasure.lean) · 48 public theorems · 4 definitions · 642 lines

This module develops `p`-tempered Borel measures on `EuclideanSpace ℝ (Fin d)` and Etheridge's `M_p`-topology used in the construction and analysis of super-Brownian motion with infinite-mass initial conditions, proved unconditionally under standard Lean axioms:

- the tempered weight `PaperLib.MeasureTheory.temperedWeight p x = (1 + ‖x‖ ^ 2) ^ (-p / 2)`, with positivity, monotonicity in the exponent, Peetre submultiplicativity (via `TauCeti.one_add_norm_add_sq_rpow_le_mul`), Lebesgue integrability for `p > d`, and the sharp non-integrability threshold `p ≤ d` for `d ≥ 1` (via `TauCeti.not_integrableOn_rpow_neg_one_add_norm_sq`);
- the predicate `PaperLib.MeasureTheory.IsTemperedMeasure p μ` (locally finite Borel measures for which `temperedWeight p` is integrable), monotonicity in `p`, closure under restriction, scaling, and addition, integrability of `C_c(ℝ^d) + ℝ φ_p` test functions, finite measures (`p ≥ 0`), Lebesgue volume (`p > d`), and the sharp threshold for `volume`;
- the bundled space `PaperLib.MeasureTheory.TemperedMeasure d p` equipped with Etheridge's `M_p`-topology induced by integration against `g + α * temperedWeight p` for `g ∈ C_c(ℝ^d, ℝ)` and `α ∈ ℝ`, continuity of pairing functionals, `tendsto_temperedMeasure_iff`, and `T2Space`;
- heat-kernel integrability and uniform weighted domination `∫ y, K_t(x - y) * temperedWeight p y ≤ C * temperedWeight p x` for `p ≥ 0` and `t > 0`.

**Main definitions**

- `PaperLib.MeasureTheory.temperedWeight`: the polynomial tempered weight `φ_p(x) = (1 + ‖x‖ ^ 2) ^ (-p / 2)` on `EuclideanSpace ℝ (Fin d)`.
- `PaperLib.MeasureTheory.IsTemperedMeasure`: predicate that a Borel measure is locally finite and integrates `temperedWeight p`.
- `PaperLib.MeasureTheory.TemperedMeasure`: bundled space `M_p` of `p`-tempered measures equipped with Etheridge's `M_p`-topology (`instTopologicalSpaceTemperedMeasure`), `0`, `+`, `ℝ≥0`-scaling, and `TemperedMeasure.dirac`.

**Main results**

- `PaperLib.MeasureTheory.temperedWeight_anti_exp`, `PaperLib.MeasureTheory.temperedWeight_add_le`, `PaperLib.MeasureTheory.temperedWeight_sub_le`, `PaperLib.MeasureTheory.temperedWeight_le_mul_sub`: exponent monotonicity and Peetre submultiplicativity inequalities.
- `PaperLib.MeasureTheory.integrable_temperedWeight`, `PaperLib.MeasureTheory.not_integrable_temperedWeight_of_le`, `PaperLib.MeasureTheory.integrable_temperedWeight_iff`, `PaperLib.MeasureTheory.not_integrable_temperedWeight_zero`: sharp Lebesgue integrability threshold `p > d` for `d ≥ 1`.
- `PaperLib.MeasureTheory.IsTemperedMeasure.mono_exp`, `PaperLib.MeasureTheory.isTemperedMeasure_of_isFiniteMeasure`, `PaperLib.MeasureTheory.isTemperedMeasure_volume_iff`, `PaperLib.MeasureTheory.IsTemperedMeasure.restrict`, `PaperLib.MeasureTheory.IsTemperedMeasure.smul`, `PaperLib.MeasureTheory.IsTemperedMeasure.add`, `PaperLib.MeasureTheory.IsTemperedMeasure.integrable_add_mul_temperedWeight`, `PaperLib.MeasureTheory.not_isTemperedMeasure_volume_zero`: cone closure, inclusions, test function integrability, and sharpness at `p ≤ d`.
- `PaperLib.MeasureTheory.continuous_integral_add_mul_temperedWeight`, `PaperLib.MeasureTheory.tendsto_temperedMeasure_iff`, `PaperLib.MeasureTheory.instT2SpaceTemperedMeasure`: pairing continuity, convergence criterion, and Hausdorff property of Etheridge's `M_p`-topology.
- `PaperLib.MeasureTheory.integrable_heatKernel_sub_mul_temperedWeight`, `PaperLib.MeasureTheory.exists_integral_heatKernel_sub_mul_temperedWeight_le`: heat-kernel integrability and uniform weighted domination.

**Sources**: [Etheridge 2000](https://doi.org/10.1090/ulect/020), *An Introduction to Superprocesses*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Iscoe 1986](https://doi.org/10.1007/bf00366274), *A weighted occupation time for a class of measured-valued branching processes*; [Dawson 1993](https://doi.org/10.1007/bfb0084190), *Measure-valued Markov processes*; [Konno & Shiga 1988](https://doi.org/10.1007/bf00320919), *Stochastic partial differential equations for some measure-valued diffusions*


### Wiener Tube Support Theorem and Continuous Barrier Survival for Brownian Motion

`PaperLib.Probability.BrownianMotion.SupportTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SupportTheorem.lean) · 17 public theorems · 0 definitions · 343 lines

This module establishes the Stroock--Varadhan / Wiener uniform-tube support theorem for one-dimensional Brownian motion around **arbitrary continuous** deterministic paths starting at `0`, together with one-sided strict continuous barrier survival corollaries, initial-value sharpness obstructions, and a concrete Wiener-space witness around a non-`C¹` continuous path:

1. **Uniform tube positivity around arbitrary continuous functions (`ProbabilityTheory.IsBrownianReal.measure_tube_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measureReal_tube_continuous_pos`)**: for any `IsBrownianReal B P`, horizon `R > 0` (and arbitrary `R : ℝ≥0` in `measure_Icc_tube_continuous_pos`), radius `η > 0`, and `f : ℝ → ℝ` continuous on `[0, R]` with `f 0 = 0`, the uniform open tube `{ω | ∀ s ∈ Icc 0 R, |B s ω - f (s : ℝ)| < η}` has strictly positive measure. The proof combines Weierstrass polynomial approximation on `[0, R]` with the Cameron--Martin `C¹` drift tube theorem `IsBrownianReal.measure_tube_drift_pos`.
2. **One-sided strict continuous barrier survival (`ProbabilityTheory.IsBrownianReal.measure_forall_lt_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measure_forall_gt_continuous_pos`)**: for any `g : ℝ → ℝ` continuous on `[0, R]`, if `0 < g 0` then `0 < P {ω | ∀ s ∈ Icc 0 R, B s ω < g (s : ℝ)}`, and if `g 0 < 0` then `0 < P {ω | ∀ s ∈ Icc 0 R, g (s : ℝ) < B s ω}` (both for `0 < R` and arbitrary `R : ℝ≥0`).
3. **Initial-value sharpness and non-`C¹` Wiener-space witness**: when `η ≤ |f 0|` (or `g 0 ≤ 0` / `0 ≤ g 0`), the corresponding tube or strict-barrier event has measure zero under any `IsPreBrownianReal B P`; on `(stdWienerInfinitePi, gluedWienerProcess)`, every positive-radius tube around the corner path `x ↦ |x - 1 / 2| - 1 / 2` on `[0, 1]` has strictly positive probability despite non-differentiability at `1 / 2`.

**Main declarations**

- `ProbabilityTheory.IsBrownianReal.measure_tube_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measureReal_tube_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measure_Icc_tube_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measureReal_Icc_tube_continuous_pos`.
- `ProbabilityTheory.IsBrownianReal.measure_forall_lt_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measureReal_forall_lt_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measure_forall_gt_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measureReal_forall_gt_continuous_pos`, `ProbabilityTheory.IsBrownianReal.measure_forall_Icc_lt_pos`, `ProbabilityTheory.IsBrownianReal.measureReal_forall_Icc_lt_pos`, `ProbabilityTheory.IsBrownianReal.measure_forall_Icc_gt_pos`, `ProbabilityTheory.IsBrownianReal.measureReal_forall_Icc_gt_pos`.
- `ProbabilityTheory.IsPreBrownianReal.measure_tube_eq_zero_of_le_abs_eval_zero`, `ProbabilityTheory.IsBrownianReal.measure_tube_eq_zero_of_le_abs_eval_zero`, `ProbabilityTheory.IsPreBrownianReal.measure_forall_Icc_lt_eq_zero_of_nonpos`, `ProbabilityTheory.IsPreBrownianReal.measure_forall_Icc_gt_eq_zero_of_nonneg`.
- `ProbabilityTheory.exists_gluedWiener_nonC1_tube_pos_witness`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Stroock & Varadhan 1972](https://doi.org/10.1525/9780520375918-020), *On the Support of Diffusion Processes with Applications to the Strong Maximum Principle*; [Li & Shao 2001](https://doi.org/10.1016/s0169-7161(01)19019-x), *Gaussian processes: Inequalities, small ball probabilities and applications*; [Girsanov 1960](https://doi.org/10.1137/1105027), *On Transforming a Certain Class of Stochastic Processes by Absolutely Continuous Substitution of Measures*


### Symmetric Exit Times for Brownian Motion and Single-Step Skorokhod Embedding

`PaperLib.Probability.BrownianMotion.SymmetricExit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/SymmetricExit.lean) · 42 public theorems · 5 definitions · 1,417 lines

Deterministic and random-threshold symmetric exit times `|W_t| ≥ r` for continuous filtered Brownian motions `hW : IsFilteredPreBrownianReal ℱ W P`: whole-path independence from an independent $\sigma$-algebra (`indepFun_process_of_indep`), deterministic symmetric exit time (`symmetricExitTime`) with pathwise bounds, stopping/measurability API, a.s. finiteness, `E[τ_r] = r ^ 2`, cosine exponential martingale `exp (α ^ 2 / 2 * t) * cos (α * W_t)`, exponential moment `E[exp (τ_r / (2 * r ^ 2))] ≤ 2`, polynomial moments `E[τ_r ^ m] ≤ 2 * m! * 2 ^ m * r ^ (2 * m)`, exact scaled-Rademacher stopped law, random-threshold symmetric exit time (`symmetricRandomExitTime`) via jointly measurable path functionals (`symExitTimeMeas`, `symExitValMeas`) and Fubini conditioning, and glued-Wiener zero-threshold sharpness.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsFilteredPreBrownianReal.indepFun_process_of_indep`.
- `PaperLib.ProbabilityTheory.symmetricExitTime`, `symmetricExitTime_def`, `symmetricExitTime_nonpos`, `symmetricExitTime_neg`, `symmetricExitTime_eq_exitIntervalTime`, `symmetricExitTime_le_upperHitTime`, `abs_le_of_le_symmetricExitTime`, `symmetricExitTime_spec_of_lt_top`, `isStoppingTime_symmetricExitTime`, `measurable_symmetricExitTime`.
- `PaperLib.ProbabilityTheory.IsFilteredPreBrownianReal.ae_symmetricExitTime_lt_top`, `integrable_symmetricExitTime`, `integral_symmetricExitTime_eq_sq`, `martingale_exp_mul_cos`, `integral_exp_symmetricExitTime_le`, `integrable_pow_symmetricExitTime`, `integral_pow_symmetricExitTime_le`, `hasLaw_stoppedValue_symmetricExitTime`.
- `PaperLib.ProbabilityTheory.symmetricRandomExitTime`, `symmetricRandomExitTime_def`, `symmetricRandomExitTime_eq_symmetricExitTime`, `isStoppingTime_symmetricRandomExitTime`, `measurable_symmetricRandomExitTime`, `symExitTimeMeas`, `symExitValMeas`, `PaperLib.ProbabilityTheory.IsFilteredPreBrownianReal.ae_symmetricRandomExitTime_lt_top`, `hasLaw_stoppedValue_symmetricRandomExitTime`, `integrable_pow_symmetricRandomExitTime`, `integral_pow_symmetricRandomExitTime_le`, `integrable_symmetricRandomExitTime`, `integral_symmetricRandomExitTime_eq`.
- `PaperLib.ProbabilityTheory.symmetricExitTime_gluedWienerProcess_zero`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Obłój 2004](https://doi.org/10.1214/154957804100000060), *The Skorokhod embedding problem and its offspring*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Two-Barrier Alternating Reflection and Wiener Barrier-Endpoint Law

`PaperLib.Probability.BrownianMotion.TwoBarrierReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/TwoBarrierReflection.lean) · 4 public theorems · 8 definitions · 1,333 lines

This module establishes the Siegmund–Lévy alternating two-barrier reflection principle for symmetric nearest-neighbor lattice walks and passes to the continuum limit via Donsker's invariance principle to obtain the exact joint law of `(‖γ‖, |γ 1|)` under standard Wiener measure on `C(unitInterval, ℝ)`:

1. **Finite-lattice two-barrier alternating reflection (`ProbabilityTheory.card_binaryWalkPos_end_and_forall_abs_lt`, `ProbabilityTheory.real_card_binaryWalkPos_end_and_forall_abs_lt`)**: iterated post-hitting suffix reflection and pathwise alternating telescoping on `Fin n → Bool` express `#({ε : Fin n → Bool | S_n(ε) = y ∧ ∀ j ≤ n, |S_j(ε)| < M})` as `∑_{k = -n}^n (-1)^|k| #{ε | S_n(ε) = 2 * k * M + y}` for every `1 ≤ M` and `|y| < M`.
2. **Exact two-barrier formula for standard Wiener measure (`ProbabilityTheory.stdWienerMeasure_norm_le_and_abs_eval_one_le`)**: Donsker weak convergence of Rademacher polygonal walks paired with Hoeffding sub-Gaussian domination proves that for all `0 < ε < x`, `(stdWienerMeasure : Measure C(unitInterval, ℝ)).real {γ | ‖γ‖ ≤ x ∧ |γ 1| ≤ ε}` equals `∑' k : ℤ, (-1)^k * (gaussianReal 0 1).real (Set.Icc (2 * k * x - ε) (2 * k * x + ε))`.
3. **Domain-authentic `[Nontrivial]` witnesses (`ProbabilityTheory.exists_twoBarrierReflection_witness`)**: concrete lattice reflection realization (`n = 2, M = 1, y = 0`) together with strict positivity and proper sub-unit probability on `C(unitInterval, ℝ)` under `stdWienerMeasure`, and sharp collapse at radius `0`.

**Main declarations**

- `ProbabilityTheory.card_binaryWalkPos_end_and_forall_abs_lt`
- `ProbabilityTheory.real_card_binaryWalkPos_end_and_forall_abs_lt`
- `ProbabilityTheory.stdWienerMeasure_norm_le_and_abs_eval_one_le`
- `ProbabilityTheory.exists_twoBarrierReflection_witness`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Feller 1951](https://doi.org/10.1214/aoms/1177729589), *The Asymptotic Distribution of the Range of Sums of Independent Random Variables*; [Lévy 1939](https://openalex.org/W1137073061), *Sur certains processus stochastiques homogènes*; [Kolmogorov 1933](https://openalex.org/W3183522126), *Sulla determinazione empirica di una legge di distribuzione*


### Canonical Two-Sided Wiener Space, Shift Dynamical System, and Tempered Subspace

`PaperLib.Probability.BrownianMotion.TwoSidedWiener.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/TwoSidedWiener/Basic.lean) · 69 public theorems · 8 definitions · 1,090 lines

This module constructs canonical two-sided Wiener path space over `ℝ`, the continuous increment-preserving shift dynamical system, the canonical two-sided Wiener Borel probability measure built by gluing two independent one-sided Brownian motions, measure preservation of the shift, and the full-measure shift-invariant subspace of paths with sublinear growth at `±∞`:

1. **Two-sided Wiener path space (`PaperLib.ProbabilityTheory.TwoSidedWienerPath`)**: continuous paths `ω : C(ℝ, ℝ)` vanishing at `0`, endowed with the compact-open subspace topology, Borel σ-algebra, second-countability, real vector space structure (`AddCommGroup`, `Module ℝ`, `ContinuousAdd`, `ContinuousSMul ℝ`), joint evaluation continuity, and coordinate/inclusion measurability (`measurable_twoSidedWienerPath_eval`, `measurable_toContinuousMap`).
2. **Two-sided Wiener shift (`PaperLib.ProbabilityTheory.wienerShift`)**: `(wienerShift t ω) s = ω (s + t) - ω t`, satisfying the flow law `wienerShift (s + t) ω = wienerShift t (wienerShift s ω)`, joint compact-open continuity `continuous_wienerShift_uncurry`, and joint/fiberwise measurability.
3. **Canonical two-sided Wiener measure (`PaperLib.ProbabilityTheory.twoSidedWienerMeasure`)**: pushforward of `stdWienerInfinitePi.prod stdWienerInfinitePi` along `glueTwoSidedPath`, forming a Borel probability measure under which evaluation is a centered Gaussian process with covariance `(|s| + |t| - |s - t|) / 2`, increments `ω t - ω s` are `gaussianReal 0 ⟨|t - s|, _⟩`, both half-line restrictions `t ↦ ω t` and `t ↦ ω (-t)` are standard Brownian motions, and `wienerShift t` is measure-preserving (`measurePreserving_wienerShift`).
4. **Tempered sublinear-growth invariant subspace (`PaperLib.ProbabilityTheory.temperedWienerSet`, `PaperLib.ProbabilityTheory.TemperedWienerPath`)**: measurable full-measure shift-invariant subset of paths with `ω t / t → 0` as `t → ±∞`, equipped with restricted `MeasurableSpace`, probability measure `temperedWienerMeasure`, jointly measurable flow `temperedWienerShift`, and `measurePreserving_temperedWienerShift`.
5. **Non-vacuity and sharpness witnesses**: `zero_mem_temperedWienerSet`, `id_notMem_temperedWienerSet`, and `twoSidedWienerMeasure_singleton_zero`.

**Main declarations**

- `TwoSidedWienerPath`, `TwoSidedWienerPath.ext`, `TwoSidedWienerPath.coe_apply`, `TwoSidedWienerPath.mk_apply`, `TwoSidedWienerPath.map_zero`, `TwoSidedWienerPath.zero_apply`, `TwoSidedWienerPath.add_apply`, `TwoSidedWienerPath.neg_apply`, `TwoSidedWienerPath.sub_apply`, `TwoSidedWienerPath.smul_apply`, `TwoSidedWienerPath.continuous_toContinuousMap`, `TwoSidedWienerPath.isClosedEmbedding_toContinuousMap`, `TwoSidedWienerPath.measurableEmbedding_toContinuousMap`, `TwoSidedWienerPath.continuous_eval`, `TwoSidedWienerPath.continuous_eval_const`, `TwoSidedWienerPath.measurable_iff_toContinuousMap`, `TwoSidedWienerPath.measurable_iff_eval`, `measurable_twoSidedWienerPath_eval`, `measurable_toContinuousMap`.
- `wienerShift`, `wienerShift_def`, `wienerShift_apply`, `wienerShift_zero`, `wienerShift_add`, `continuous_wienerShift_uncurry`, `continuous_wienerShift`, `measurable_wienerShift_uncurry`, `measurable_wienerShift`.
- `glueTwoSidedPath`, `glueTwoSidedPath_def`, `glueTwoSidedPath_apply_nonneg`, `glueTwoSidedPath_apply_nonpos`, `glueTwoSidedPath_apply_nnreal`, `glueTwoSidedPath_apply_neg_nnreal`, `measurable_glueTwoSidedPath`, `twoSidedWienerMeasure`, `twoSidedWienerMeasure_def`, `isGaussianProcess_eval_twoSidedWienerMeasure`, `integral_eval_twoSidedWienerMeasure`, `covariance_eval_twoSidedWienerMeasure`, `hasLaw_sub_twoSidedWienerMeasure`, `isBrownianReal_pos_twoSidedWienerMeasure`, `isBrownianReal_neg_twoSidedWienerMeasure`, `measurePreserving_wienerShift`.
- `temperedWienerSet`, `temperedWienerSet_def`, `mem_temperedWienerSet_iff`, `measurableSet_temperedWienerSet`, `wienerShift_mem_temperedWienerSet`, `image_wienerShift_temperedWienerSet`, `twoSidedWienerMeasure_temperedWienerSet`, `ae_mem_temperedWienerSet`, `TemperedWienerPath`, `TemperedWienerPath.ext`, `TemperedWienerPath.coe_apply`, `TemperedWienerPath.map_zero`, `TemperedWienerPath.continuous_val`, `TemperedWienerPath.measurable_val`, `TemperedWienerPath.measurableEmbedding_val`, `temperedWienerMeasure`, `temperedWienerMeasure_def`, `temperedWienerShift`, `temperedWienerShift_def`, `temperedWienerShift_apply`, `temperedWienerShift_zero`, `temperedWienerShift_add`, `continuous_temperedWienerShift_uncurry`, `measurable_temperedWienerShift_uncurry`, `measurable_temperedWienerShift`, `measurePreserving_temperedWienerShift`.
- `zero_mem_temperedWienerSet`, `id_notMem_temperedWienerSet`, `twoSidedWienerMeasure_singleton_zero`.

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*; [Schmalfuss 1998](https://doi.org/10.1006/jmaa.1998.6008), *A Random Fixed Point Theorem and the Random Graph Transformation*


### Strong Mixing, Stationary Gaussian Law, and Ergodic Tempered Wiener Space

`PaperLib.Probability.BrownianMotion.TwoSidedWiener.Ergodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/TwoSidedWiener/Ergodic.lean) · 55 public theorems · 11 definitions · 1,431 lines

This module establishes the ergodic and distributional properties of the two-sided Wiener shift flow and the stationary Ornstein–Uhlenbeck process, culminating in the full-measure shift-invariant ergodic tempered path space `PaperLib.ProbabilityTheory.ErgodicTemperedWienerPath`:

1. **Strong mixing and semiflow ergodicity (`PaperLib.ProbabilityTheory.isStronglyMixing_wienerShift`, `PaperLib.ProbabilityTheory.isErgodicSemiflow_wienerShift`)**: for every `t ≠ 0`, `wienerShift t` is strongly mixing (hence ergodic) with respect to `twoSidedWienerMeasure`, proved via the generating set-semiring of finite-dimensional cylinder preimages and exact independence of disjoint Gaussian increments; `wienerShift 0` is not ergodic (`not_ergodic_wienerShift_zero`); and strong mixing and forward/backward semiflow ergodicity descend to `temperedWienerShift` on `(TemperedWienerPath, temperedWienerMeasure)`.
2. **Stationary Gaussian law and $L^1$ moments of `ouVar` (`PaperLib.ProbabilityTheory.hasLaw_ouVar_temperedWienerMeasure`, `PaperLib.ProbabilityTheory.integral_abs_ouVar`)**: pathwise summation-by-parts approximation of `ouVar` by centered Gaussian increment sums shows `HasLaw ouVar (gaussianReal 0 (1 / 2)) temperedWienerMeasure`, yielding `Integrable ouVar`, `∫ ω, ouVar ω = 0`, and `∫ ω, |ouVar ω| = 1 / √π`.
3. **Full-measure shift-invariant ergodic tempered Wiener space (`PaperLib.ProbabilityTheory.ergodicTemperedWienerSet`, `PaperLib.ProbabilityTheory.ErgodicTemperedWienerPath`)**: the Borel measurable strictly shift-invariant subset of tempered paths satisfying `(∫ s in 0..t, |ouVar (temperedWienerShift s ω)|) / t → 1 / √π` as `t → ±∞` has full measure `1` under `temperedWienerMeasure` (by the continuous-time Birkhoff pointwise ergodic theorem applied to the forward and backward ergodic semiflows), excludes `0` (`zero_notMem_ergodicTemperedWienerSet`), and carries the restricted probability measure `ergodicTemperedWienerMeasure`, jointly continuous strongly mixing flow `ergodicTemperedWienerShift`, and stationary Ornstein–Uhlenbeck observable `ergodicOuVar`.

**Main declarations**

- `wienerShift_iterate`, `temperedWienerShift_iterate`, `isStronglyMixing_wienerShift`, `ergodic_wienerShift`, `not_ergodic_wienerShift_zero`, `isErgodicSemiflow_wienerShift`, `isStronglyMixing_temperedWienerShift`, `ergodic_temperedWienerShift`, `isErgodicSemiflow_temperedWienerShift`, `isErgodicSemiflow_temperedWienerShift_neg`.
- `hasLaw_ouVar_temperedWienerMeasure`, `integrable_ouVar`, `integrable_abs_ouVar`, `integral_ouVar`, `integral_abs_ouVar`.
- `ergodicTemperedWienerSet`, `ergodicTemperedWienerSet_def`, `mem_ergodicTemperedWienerSet_iff`, `measurableSet_ergodicTemperedWienerSet`, `temperedWienerShift_mem_ergodicTemperedWienerSet`, `image_temperedWienerShift_ergodicTemperedWienerSet`, `ae_mem_ergodicTemperedWienerSet`, `temperedWienerMeasure_ergodicTemperedWienerSet`, `zero_notMem_ergodicTemperedWienerSet`.
- `ErgodicTemperedWienerPath`, `ErgodicTemperedWienerPath.ext`, `ErgodicTemperedWienerPath.coe_apply`, `ErgodicTemperedWienerPath.map_zero`, `ErgodicTemperedWienerPath.continuous_val`, `ErgodicTemperedWienerPath.measurable_val`, `ErgodicTemperedWienerPath.measurableEmbedding_val`, `ergodicTemperedWienerMeasure`, `ergodicTemperedWienerMeasure_def`, `ergodicTemperedWienerShift`, `ergodicTemperedWienerShift_def`, `ergodicTemperedWienerShift_apply`, `ergodicTemperedWienerShift_zero`, `ergodicTemperedWienerShift_add`, `ergodicTemperedWienerShift_iterate`, `continuous_ergodicTemperedWienerShift_uncurry`, `measurable_ergodicTemperedWienerShift_uncurry`, `measurable_ergodicTemperedWienerShift`, `measurePreserving_ergodicTemperedWienerShift`, `isStronglyMixing_ergodicTemperedWienerShift`, `ergodic_ergodicTemperedWienerShift`, `isErgodicSemiflow_ergodicTemperedWienerShift`.
- `ergodicOuVar`, `ergodicOuVar_def`, `measurable_ergodicOuVar`, `hasLaw_ergodicOuVar`, `continuous_ergodicOuVar_shift`, `ergodicOuVar_shift_sub_add_integral`, `tendsto_exp_neg_mul_abs_ergodicOuVar_shift_atTop`, `tendsto_exp_mul_abs_ergodicOuVar_shift_atBot`, `tendsto_integral_abs_ergodicOuVar_div_atTop`, `tendsto_integral_abs_ergodicOuVar_div_atBot`, `tendsto_integral_ergodicOuVar_div_atTop`, `tendsto_integral_ergodicOuVar_div_atBot`, `integrableOn_exp_add_ergodicOuVar_Iic`, `tendsto_exp_neg_mul_integral_exp_ergodicOuVar_atTop`.

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Schmalfuss 1998](https://doi.org/10.1006/jmaa.1998.6008), *A Random Fixed Point Theorem and the Random Graph Transformation*


### Stationary Ornstein–Uhlenbeck Process on Tempered Two-Sided Wiener Space

`PaperLib.Probability.BrownianMotion.TwoSidedWiener.OrnsteinUhlenbeck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/TwoSidedWiener/OrnsteinUhlenbeck.lean) · 25 public theorems · 3 definitions · 947 lines

This module defines the stationary Ornstein–Uhlenbeck variable `PaperLib.ProbabilityTheory.ouVar` on the full-measure shift-invariant tempered two-sided Wiener space `PaperLib.ProbabilityTheory.TemperedWienerPath` and establishes its analytical and dynamical properties:

1. **Tempered growth bounds and exponential integrability**: `TemperedWienerPath.exists_forall_abs_le_mul`, `TemperedWienerPath.exists_linear_bound`, and `TemperedWienerPath.integrableOn_exp_mul_Iic`.
2. **Stationary Ornstein–Uhlenbeck variable (`PaperLib.ProbabilityTheory.ouVar`)**: defined as `ouVar ω = - ∫ r in Set.Iic (0 : ℝ), Real.exp r * ω r`, with `ouVar_def`, `ouVar_zero`, and Borel measurability `measurable_ouVar` proved via compact-open continuity of finite-horizon truncations.
3. **Shift representation, path continuity, and pathwise Langevin identity**: `ouVar_temperedWienerShift_eq_sub_integral_Iic`, `ouVar_temperedWienerShift`, `continuous_ouVar_temperedWienerShift`, `measurable_ouVar_temperedWienerShift_uncurry`, and the pathwise integrated Langevin identity `ouVar_temperedWienerShift_sub_add_integral`.
4. **Sublinear growth, temperedness, and Cesàro limits**: `tendsto_ouVar_temperedWienerShift_div_atTop`, `tendsto_ouVar_temperedWienerShift_div_atBot`, `tendsto_exp_neg_mul_abs_ouVar_temperedWienerShift_atTop`, `tendsto_exp_mul_abs_ouVar_temperedWienerShift_atBot`, `tendsto_integral_ouVar_temperedWienerShift_div_atTop`, and `tendsto_integral_ouVar_temperedWienerShift_div_atBot`.
5. **Damped exponential tail integrals and tempered radius decay**: `integrableOn_exp_add_ouVar_Iic` and `tendsto_exp_neg_mul_integral_exp_ouVar_atTop`.
6. **Non-vacuity witness**: `negRampTwoSided`, `negRampTwoSided_apply`, `negRampTwoSided_mem_temperedWienerSet`, `negRampPath`, `negRampPath_def`, `negRampPath_apply`, `ouVar_negRampPath_lt_zero`, and `exists_ouVar_ne_zero`.

**Main declarations**

- `TemperedWienerPath.exists_forall_abs_le_mul`, `TemperedWienerPath.exists_linear_bound`, `TemperedWienerPath.integrableOn_exp_mul_Iic`.
- `ouVar`, `ouVar_def`, `ouVar_zero`, `measurable_ouVar`.
- `ouVar_temperedWienerShift_eq_sub_integral_Iic`, `ouVar_temperedWienerShift`, `continuous_ouVar_temperedWienerShift`, `measurable_ouVar_temperedWienerShift_uncurry`, `ouVar_temperedWienerShift_sub_add_integral`.
- `tendsto_ouVar_temperedWienerShift_div_atTop`, `tendsto_ouVar_temperedWienerShift_div_atBot`, `tendsto_exp_neg_mul_abs_ouVar_temperedWienerShift_atTop`, `tendsto_exp_mul_abs_ouVar_temperedWienerShift_atBot`, `tendsto_integral_ouVar_temperedWienerShift_div_atTop`, `tendsto_integral_ouVar_temperedWienerShift_div_atBot`.
- `integrableOn_exp_add_ouVar_Iic`, `tendsto_exp_neg_mul_integral_exp_ouVar_atTop`.
- `negRampTwoSided`, `negRampTwoSided_apply`, `negRampTwoSided_mem_temperedWienerSet`, `negRampPath`, `negRampPath_def`, `negRampPath_apply`, `ouVar_negRampPath_lt_zero`, `exists_ouVar_ne_zero`.

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Crauel & Flandoli 1994](https://doi.org/10.1007/bf01193705), *Attractors for random dynamical systems*


### Continuous-Time Bounded Optional Stopping and Wald's Identities for Brownian Motion

`PaperLib.Probability.BrownianMotion.WaldIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/WaldIdentities.lean) · 29 public theorems · 3 definitions · 820 lines

This module develops continuous-time bounded-horizon optional stopping (`t ∧ τ`), square-increment orthogonality, and **Wald's first and second identities** for filtered real Brownian motion under standard Lean axioms:

- $\mathbb{E}[W_{t \wedge \tau}] = 0$ and $\mathbb{E}[W_{t \wedge \tau}^2] = \mathbb{E}[t \wedge \tau]$ for every stopping time $\tau$ on an arbitrary filtration $\mathcal{F}$ (without requiring right continuity or completion of $\mathcal{F}$);
- $\mathbb{E}[(W_{t \wedge \tau} - W_{s \wedge \tau})^2] = \mathbb{E}[t \wedge \tau] - \mathbb{E}[s \wedge \tau]$ for $0 \le s \le t$;
- **Wald's first and second identities**: whenever $\mathbb{E}[\tau] < \infty$, one has $\tau < \infty$ almost surely, $W_\tau \in L^2(\mathbb{P})$, $\mathbb{E}[W_\tau] = 0$, and $\mathbb{E}[W_\tau^2] = \mathbb{E}[\tau]$;
- convenience specializations to `IsBrownianReal` in its natural filtration, together with the sharpness corollary $\mathbb{E}[\tau_a] = \infty$ for the first-passage time $\tau_a$ to level $a > 0$.

**Main declarations**

- `ProbabilityTheory.stoppingTimeENNReal`, `ProbabilityTheory.stoppingTimeENNReal_def`, `ProbabilityTheory.stoppingTimeENNReal_top`, `ProbabilityTheory.stoppingTimeENNReal_coe`, `ProbabilityTheory.stoppingTimeENNReal_ofNNReal`, `ProbabilityTheory.stoppingTimeENNReal_zero`, `ProbabilityTheory.stoppingTimeENNReal_eq_top_iff`, `ProbabilityTheory.stoppingTimeENNReal_lt_top_iff`, `ProbabilityTheory.stoppingTimeENNReal_mono`, `ProbabilityTheory.stoppingTimeENNReal_min`, `ProbabilityTheory.measurable_stoppingTimeENNReal`: order-isomorphic extended-real valuation of a `WithTop ℝ≥0`-valued stopping time in `ℝ≥0∞`.
- `ProbabilityTheory.memLp_stoppedProcess_two`, `ProbabilityTheory.integrable_stoppedProcess`, `ProbabilityTheory.integral_stoppedProcess_eq_zero`, `ProbabilityTheory.integral_stoppedProcess_sq_eq`, `ProbabilityTheory.integral_sub_stoppedProcess_sq_eq`: bounded-horizon $L^2$ integrability, optional stopping, and increment variance identities for $W_{t \wedge \tau}$.
- `ProbabilityTheory.ae_lt_top_of_lintegral_stoppingTimeENNReal_lt_top`, `ProbabilityTheory.memLp_stoppedValue_two`, `ProbabilityTheory.integrable_stoppedValue`, `ProbabilityTheory.wald_first_identity`, `ProbabilityTheory.wald_second_identity`, `ProbabilityTheory.integrable_untopD_of_lintegral_stoppingTimeENNReal_lt_top`, `ProbabilityTheory.wald_second_identity_untopD`: Wald's first and second identities under finite expected stopping time.
- `ProbabilityTheory.IsBrownianReal.integral_stoppedProcess_eq_zero`, `ProbabilityTheory.IsBrownianReal.integral_stoppedProcess_sq_eq`, `ProbabilityTheory.IsBrownianReal.wald_first_identity`, `ProbabilityTheory.IsBrownianReal.wald_second_identity`, `ProbabilityTheory.IsBrownianReal.wald_second_identity_untopD`: natural-filtration convenience forms for `IsBrownianReal`.
- `ProbabilityTheory.lintegral_stoppingTimeENNReal_eq_top_of_integral_stoppedValue_ne_zero`, `ProbabilityTheory.lintegral_stoppingTimeENNReal_levelPassageTime_eq_top`: sharpness of finite expectation and infinite mean of positive-level Brownian hitting times.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Wald 1944](https://doi.org/10.1214/aoms/1177731235), *On Cumulative Sums of Random Variables*; [Burkholder & Gundy 1970](https://doi.org/10.1007/bf02394573), *Extrapolation and interpolation of quasi-linear operators on martingales*; [Doob 1954](https://doi.org/10.1090/s0002-9947-1954-0064347-x), *Semimartingales and Subharmonic Functions*


### Brownian Wiener–Hopf Factorization at Independent Exponential Horizons

`PaperLib.Probability.BrownianMotion.WienerHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/WienerHopf.lean) · 42 public theorems · 7 definitions · 1,481 lines

Flags: 2 formalization caveats

Pathwise running infima (`processRunningInf`), the Brownian-to-Lévy bridge (`brownianRealExtend`, `HasLaplaceExponent` with `w ↦ w ^ 2 / 2`), single-horizon and sequential Brownian Wiener–Hopf factorizations at independent `Exp(q)` horizons (`expMeasure √(2 * q)` drops/rebounds and i.i.d. `sequentialWienerHopfTerm`), and `stdWienerInfinitePi` / zero-path witnesses.

**Main declarations**

- `ProbabilityTheory.processRunningInf`, `processRunningInf_def`, `processRunningInf_zero`, `processRunningInf_eq_neg_processRunningMax_neg`, `exists_mem_Icc_eq_processRunningInf`, `processRunningInf_le_of_mem_Icc`, `le_processRunningInf_iff`, `processRunningInf_nonpos_of_zero`, `measurable_processRunningInf`, `sInf_image_Ioo_eq_Icc_of_continuous`, `sInf_image_Ioo_eq_processRunningInf`, `sInf_image_Icc_shift_eq_add_processRunningInf`.
- `ProbabilityTheory.brownianRealExtend`, `brownianRealExtend_def`, `brownianRealExtend_apply`, `brownianRealExtend_of_nonneg`, `IsPreBrownianReal.isLevyProcess`, `IsPreBrownianReal.hasLaplaceExponent`, `IsPreBrownianReal.integral_exp_neg_exp_mul_processRunningInf_eq`, `IsPreBrownianReal.integral_exp_neg_exp_mul_processRunningMax_eq`, `IsPreBrownianReal.integral_exp_neg_exp_neg_mul_processRunningMax_eq`, `IsPreBrownianReal.wienerHopf_bounded_factorization_neg`, `IsPreBrownianReal.wienerHopf_bounded_factorization_rebound`.
- `ProbabilityTheory.indepFun_continuousMap_iff`, `IsPreBrownianReal.hasLaw_pair_neg_processRunningInf_sub_processRunningInf`, `IsPreBrownianReal.hasLaw_neg_processRunningInf_expMeasure`, `IsPreBrownianReal.hasLaw_sub_processRunningInf_expMeasure`, `IsPreBrownianReal.indepFun_neg_processRunningInf_sub_processRunningInf`, `IsPreBrownianReal.hasLaw_pair_neg_processRunningInf_sub_processRunningInf_of_eval`.
- `ProbabilityTheory.sequentialWienerHopfTerm`, `sequentialWienerHopfTerm_def`, `sequentialWienerHopfTerm_even`, `sequentialWienerHopfTerm_odd`, `sequentialWienerHopfTerm_nonneg`, `measurable_sequentialWienerHopfTerm`, `ae_sequentialWienerHopfTerm_Ioo`, `IsPreBrownianReal.hasLaw_pi_sequentialWienerHopfTerm`, `IsPreBrownianReal.iIndepFun_sequentialWienerHopfTerm`, `IsPreBrownianReal.hasLaw_sequentialWienerHopfTerm`, `IsPreBrownianReal.iIndepFun_sequentialWienerHopfTerm_of_eval`.
- `ProbabilityTheory.hasLaplaceExponent_gluedWienerProcess`, `exists_gluedWiener_exp_wienerHopf_witness`, `exists_gluedWiener_sequential_wienerHopf_witness`, `not_isPreBrownianReal_zero_expMeasure`, `not_hasLaw_neg_processRunningInf_zero_path`.

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Rogers & Williams 2000](https://doi.org/10.1017/cbo9780511805141), *Diffusions, Markov Processes and Martingales*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Greenwood & Pitman 1980](https://doi.org/10.1017/s0001867800020152), *Fluctuation identities for Lévy processes and splitting at the maximum*; [Sparre Andersen 1953](https://doi.org/10.7146/math.scand.a-10385), *On the fluctuations of sums of random variables*


### Wiener–Hopf Factorization of Drifted Brownian Motion

`PaperLib.Probability.BrownianMotion.WienerHopfExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BrownianMotion/WienerHopfExt.lean) · 52 public theorems · 10 definitions · 1,475 lines

Flags: 4 formalization caveats

This module establishes the continuous-time Wiener–Hopf factorization for one-dimensional linearly drifted Brownian motion `W_t = d t + σ B_t` at an independent exponential horizon `E ~ Exp(r)` (`r > 0`, `σ ≠ 0`), both starting from time `0` and starting from an arbitrary almost-surely finite stopping time `U`, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.brownianWienerHopfOmega`, `ProbabilityTheory.brownianWienerHopfEta`: downward and upward Wiener–Hopf exponential rate parameters `ω = (√(d² + 2 σ² r) + d) / σ²` and `η = (√(d² + 2 σ² r) - d) / σ²`, together with strict positivity, sum/difference/product identities, drift-negation duality, and quadratic Laplace-exponent root characterizations.
- `ProbabilityTheory.driftedBrownianReal`: real-time extension `t ↦ d * max t 0 + σ * B (Real.toNNReal t)` of linearly drifted Brownian motion, proved to satisfy `HasLaplaceExponent` in both directions (`L` and `-L`).
- `ProbabilityTheory.brownianStageDrop`, `ProbabilityTheory.brownianStageRise`: post-`U` downward drop `W_U - inf_{s ∈ [0, E]} W_{U + s}` and terminal upward rise `W_{U + E} - inf_{s ∈ [0, E]} W_{U + s}` over horizon `E`.
- `ProbabilityTheory.IsBrownianReal.hasLaw_brownianStageDrop_prod_rise`: joint exponential product law `Exp(ω) × Exp(η)` and independence of the downward drop and upward rise starting from time `0` for any `IsBrownianReal`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.hasLaw_and_indep_brownianStageDrop_prod_rise`: stopping-time Wiener–Hopf factorization at an a.s. finite `ℱ`-stopping time `U`, yielding joint law `Exp(ω) × Exp(η)` together with joint independence from the stopped σ-algebra `hU.measurableSpace`.

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Greenwood & Pitman 1980](https://doi.org/10.1017/s0001867800020152), *Fluctuation identities for Lévy processes and splitting at the maximum*; [Folks & Chhikara 1978](https://doi.org/10.1111/j.2517-6161.1978.tb01039.x), *The Inverse Gaussian Distribution and its Statistical Application—A Review*; [Hunt 1956](https://doi.org/10.1090/s0002-9947-1956-0079377-3), *Some Theorems Concerning Brownian Motion*


