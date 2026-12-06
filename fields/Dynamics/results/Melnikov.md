# Melnikov

Area `PaperLib.Dynamics.Melnikov` of DeepMind's PaperLib: 14 modules, 162 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AperiodicMelnikov` | 6 | Aperiodic Planar Melnikov Theorem, Corollaries, and Sharpness |
| `AperiodicSection` | 38 | Aperiodic Melnikov Cross Sections, Hyperbolic Saddles, and Orbit Gluing |
| `ConnectingBifurcation` | 8 | Connecting-Orbit Melnikov Bifurcation, Uniqueness, and Concrete Witness |
| `EnergyCoupling` | 14 | Perturbation Energy Coupling, Forward Energy Balance, and Tail Integral Differentiation |
| `EnergySplitting` | 17 | Planar Hamiltonian Energy Splitting and Melnikov Integral Estimates |
| `FiniteShooting` | 9 | Bielecki-Weighted Finite-Time Shooting Along an Orbit |
| `HalfMelnikov` | 2 | Sharp `O(ε²)` Half-Melnikov Energy Expansion and Time-Reversal Synthesis |
| `HyperbolicAnchor` | 1 | Whole-Line Green's Contraction and Perturbed Hyperbolic Saddle Anchor |
| `SaddleBranch` | 2 | Perturbed Stable and Unstable Branches at a Planar Hyperbolic Saddle |
| `SaddleDecay` | 16 | Planar Saddle Dichotomy, Parameterized Contractions, and Homoclinic Decay |
| `SaddleDichotomy` | 34 | Planar Hyperbolic Saddle Linearization, Dichotomy, and Crossing Estimates |
| `StableSheet` | 1 | Primary Perturbed Stable Sheet and Transverse Poincaré Matching |
| `StableTail` | 1 | Anchor-Centered Nonautonomous Lyapunov–Perron Stable Tails |
| `TailKernel` | 13 | Pointwise Nonlinearity Kernels and Variational Bounds for Stable Tails |

### Aperiodic Planar Melnikov Theorem, Corollaries, and Sharpness

`PaperLib.Dynamics.Melnikov.AperiodicMelnikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/AperiodicMelnikov.lean) · 6 public theorems · 0 definitions · 839 lines

This module states the canonical Malhotra--Wiggins aperiodic planar Melnikov splitting theorem for `C³` planar Hamiltonian systems under bounded `C²` nonautonomous perturbations, proves both its simple-zero transversal homoclinic orbit corollary and its uniform-negativity manifold separation corollary, and provides unmarked baseline and hypothesis-sharpness results under standard Lean axioms.

**Main declarations**

- `Dynamics.malhotraWiggins_aperiodic_melnikov_splitting`: canonical aperiodic Melnikov splitting theorem giving persistence of the hyperbolic saddle trajectory, primary unstable/stable cross-section sheets, and uniform `O(ε²)` estimates on both the splitting distance and its `t₀`-derivative.
- `Dynamics.aperiodic_melnikov_transversal_of_simpleZero`: corollary yielding a transversal zero `t_ε = t₀ + O(ε)` of the splitting distance and a global perturbed homoclinic orbit.
- `Dynamics.aperiodic_melnikov_separated_of_neg_sup`: corollary yielding uniform manifold separation `d_u ε t₀ < d_s ε t₀` when `aperiodicMelnikov u_h g t₀ ≤ -c < 0`.
- `Dynamics.aperiodicMelnikov_zero_perturbation`: vanishing of `aperiodicMelnikov` for `g = 0`.
- `Dynamics.isPlanarHyperbolicSaddle_quartic_saddle`: verification of `Dynamics.IsPlanarHyperbolicSaddle` for a quartic planar Hamiltonian.
- `Dynamics.melnikov_simple_zero_sharpness`: sharpness counterexamples for the simple-zero nondegeneracy condition and uniform negative supremum bound.

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*


### Aperiodic Melnikov Cross Sections, Hyperbolic Saddles, and Orbit Gluing

`PaperLib.Dynamics.Melnikov.AperiodicSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/AperiodicSection.lean) · 38 public theorems · 8 definitions · 539 lines

Flags: 1 formalization caveat

This module develops the geometric and analytic primitives for planar aperiodic Melnikov theory: the Euclidean norm on `ℝ × ℝ`, planar hyperbolic saddles, unperturbed homoclinic orbits, the time-shifted improper aperiodic Melnikov integral and its Hamiltonian gradient identity, the unit normal Poincaré cross-section direction, persistence of hyperbolic saddles as bounded perturbed trajectories, primary unstable and stable cross-section crossings, and gluing of matching crossings into global perturbed homoclinic orbits.

**Main declarations**

- `Dynamics.euclidNorm2D`: Euclidean norm on `ℝ × ℝ`.
- `Dynamics.IsPlanarHyperbolicSaddle`: planar equilibrium whose Jacobian is conjugate to a hyperbolic diagonal matrix `diag(lam₁, lam₂)` with `lam₁ < 0 < lam₂`.
- `Dynamics.IsHomoclinicOrbit`: global integral curve approaching `p₀` in both time directions with `u_h 0 ≠ p₀`.
- `Dynamics.aperiodicMelnikov`, `Dynamics.aperiodicMelnikov_eq_wedge`, `Dynamics.aperiodicMelnikov_eq_fderiv_hamiltonian`: aperiodic Melnikov integral along `u_h`.
- `Dynamics.normalCrossSectionDir`, `Dynamics.fderiv_hamiltonian_normalCrossSectionDir`: unit orthogonal cross-section vector at `u_h 0`.
- `Dynamics.IsPerturbedHyperbolicSaddle`, `Dynamics.IsPrimaryUnstableCrossing`, `Dynamics.IsPrimaryStableCrossing`, `Dynamics.exists_perturbedHomoclinic_of_crossing_eq`: perturbed saddle trajectories, one-sided primary manifold crossings, and global orbit gluing.

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*; [Mel'nikov 1963](https://openalex.org/W3123094903), *On the Stability of the Center for Time Periodic Perturbations*


### Connecting-Orbit Melnikov Bifurcation, Uniqueness, and Concrete Witness

`PaperLib.Dynamics.Melnikov.ConnectingBifurcation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/ConnectingBifurcation.lean) · 8 public theorems · 5 definitions · 1,131 lines

This module extends the planar homoclinic Melnikov theorem (`PaperLib.Dynamics.Melnikov.PlanarMelnikov`) to general connecting orbits (both homoclinic `z_minus = z_plus` and heteroclinic `z_minus ≠ z_plus` satisfying `planarEnergy f z_minus (z_plus, 0) = 0`), proves local uniqueness of the bifurcation parameter `c ε` and connecting orbit `γ_conn ε` via the parameter-Lipschitz energy splitting estimate (`Dynamics.energyGap_param_lipschitz_estimate`), and provides a concrete non-trivial witness `Dynamics.tanhConnectingWitness` on `z'' = 2 z^3 - 2 z` with `Γ(t) = (tanh t, sech² t)`.

**Main declarations**

- `Dynamics.exists_unperturbedConnecting_decay`: bilateral exponential decay of any connecting orbit `Γ` between two hyperbolic saddles `(z_minus, 0)` and `(z_plus, 0)`.
- `Dynamics.existsUnique_perturbedConnecting_of_simpleZero`: existence, `O(ε)` parameter shift `|c ε - c₀| ≤ C_param * ε`, `O(ε)` orbit approximation, bilateral exponential decay, and local uniqueness of `(c ε, γ_conn ε)` in a neighborhood of `c₀` and a uniform tube around `Γ`.
- `Dynamics.existsUnique_perturbedConnecting_of_strictDeriv`: strict-derivative specialization deducing the uniform slope bound from `HasStrictDerivAt (melnikovIntegral Γ g) d c₀` (`d ≠ 0`).
- `Dynamics.tanhConnectingWitness`: concrete heteroclinic witness inhabiting the theorem.

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Mel'nikov 1963](https://openalex.org/W3123094903), *On the Stability of the Center for Time Periodic Perturbations*


### Perturbation Energy Coupling, Forward Energy Balance, and Tail Integral Differentiation

`PaperLib.Dynamics.Melnikov.EnergyCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/EnergyCoupling.lean) · 14 public theorems · 2 definitions · 1,366 lines

This module establishes the improper-integral splitting tools, `C²` regularity and quadratic double-difference estimates for the Hamiltonian perturbation coupling `dH(x)(g(t, x))`, the exact anchor-subtracted forward energy balance identity along `[0, T]` and `[T, ∞)`, and the integration- by-parts derivative estimate for the semi-infinite tail energy integral with zero `|log ε|` loss.

**Main declarations**

- `Dynamics.melnikovCoupling`, `Dynamics.melnikovCouplingDeriv`: the perturbation energy coupling `dH(x)(g(t, x))` and its joint Fréchet derivative on `ℝ × (ℝ × ℝ)`.
- `Dynamics.melnikovCoupling_double_diff_le`: quadratic `O((‖y - p₀‖ + ‖w - w₀‖) * ‖w‖)` double- difference estimate eliminating `T`-growth on the tail `[T, ∞)`.
- `Dynamics.integrable_and_hasDerivAt_halfMelnikov_Ici`: convergence and `t₀`-differentiability of the unperturbed forward half-Melnikov integral on `Ici 0`.
- `Dynamics.forward_energy_balance`: exact anchor-subtracted Hamiltonian energy balance identity.
- `Dynamics.tail_integral_deriv_est`: sharp `O(ε)` derivative bound for the tail energy integral via Leibniz differentiation and integration by parts.

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*


### Planar Hamiltonian Energy Splitting and Melnikov Integral Estimates

`PaperLib.Dynamics.Melnikov.EnergySplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/EnergySplitting.lean) · 17 public theorems · 3 definitions · 1,102 lines

This module defines the unperturbed Hamiltonian energy `Dynamics.planarEnergy` and improper Melnikov integral `Dynamics.melnikovIntegral`, proves transverse section injectivity of the energy along any linear Poincaré section (`Dynamics.eq_of_planarEnergy_eq_of_mem_section`), derives first-order bounds on `g` from an `O(ε ^ 2)` expansion `|h c ε u - ε * g c u| ≤ C₃ * ε ^ 2`, and establishes the quantitative energy-splitting formula and `O(ε * (√ε + ε))` error bound for perturbed stable and unstable branches.

**Main declarations**

- `Dynamics.planarEnergy`, `Dynamics.hasDerivAt_planarEnergy_comp`, `Dynamics.lipschitzOn_planarEnergy_closedBall`: Hamiltonian energy and local Lipschitz bound.
- `Dynamics.eq_of_planarEnergy_eq_of_mem_section`: injectivity of `planarEnergy` on a neighborhood of `Γ 0` along any linear section `ℓ` transverse to `planarSecondOrderField f (Γ 0)`.
- `Dynamics.melnikovIntegral`, `Dynamics.melnikovIntegral_integrable`, `Dynamics.lipschitzOn_melnikovIntegral`: integrability and parameter-Lipschitz regularity of the Melnikov integral.
- `Dynamics.energyGap`, `Dynamics.energyGap_splitting_estimate`: exact integral representation and quantitative `O(ε * (√ε + ε))` Melnikov splitting approximation.

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Mel'nikov 1963](https://openalex.org/W3123094903), *On the Stability of the Center for Time Periodic Perturbations*


### Bielecki-Weighted Finite-Time Shooting Along an Orbit

`PaperLib.Dynamics.Melnikov.FiniteShooting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/FiniteShooting.lean) · 9 public theorems · 6 definitions · 1,493 lines

This module constructs and differentiates the finite-time forward trajectory family on `[0, T]` starting from a cross-section `u_h 0 + d • n₀` at initial time `t₀` under a `C²` nonautonomous perturbation `ε_val • g t` of a `C²` vector field `X` on a real Banach space `E`. Using a Bielecki-weighted Banach contraction on `ℝ≥0 →ᵇ E` clamped at `T`, the contraction factor is strictly `1 / 2` for arbitrary shooting horizons `T > 0` without sub-stepping.

**Main declarations**

- `PaperLib.Dynamics.homShootCLM`: Bielecki-weighted initial-offset linear operator.
- `PaperLib.Dynamics.bieleckiIntCLM`: Bielecki-weighted Volterra integration operator clamped at `T`.
- `PaperLib.Dynamics.shootGraw`, `PaperLib.Dynamics.shootGDt₀`, `PaperLib.Dynamics.shootGDx`: finite-time shooting nonlinearity and its partial derivatives.
- `PaperLib.Dynamics.exists_bielecki_finite_shooting`: existence, `O(|d| + ε)` tube bounds, ODE on `[0, T]`, joint `C¹` variational estimates wrt `(t₀, d)`, and the unperturbed variational ODE.

**Literature-linked results**

- *theorem, narrower than source* — Single-step Bielecki-norm contraction, C^1 variational dependence, and unperturbed variational ODE for finite-horizon perturbed trajectories in real Banach spaces. (2 declarations; Malhotra & Wiggins 1998; Perko 2001)

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Sharp `O(ε²)` Half-Melnikov Energy Expansion and Time-Reversal Synthesis

`PaperLib.Dynamics.Melnikov.HalfMelnikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/HalfMelnikov.lean) · 2 public theorems · 0 definitions · 945 lines

This module proves the sharp `O(ε²)` forward half-Melnikov expansion for both the primary stable cross-section offset `d_s ε t₀` and its `t₀`-derivative, and combines the forward and time-reversed expansions around the common whole-line hyperbolic saddle anchor `γ_ε` to establish the full Malhotra–Wiggins aperiodic Melnikov splitting theorem with zero `|log ε|` loss and using only `C³` regularity of `H` and `C²` regularity of `Function.uncurry g`.

**Main declarations**

- `Dynamics.exists_forward_half_melnikov`: primary stable sheet together with sharp `O(ε²)` expansions of `N₀ * d_s ε t₀` and `N₀ * deriv (d_s ε) t₀` against the forward improper Melnikov integral on `Ici 0`.
- `Dynamics.time_reversed_perturbation_bounds`: preservation of `C²` smoothness and uniform norm bounds through second derivatives under time reversal `(t, x) ↦ -g (-t) x`.

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*


### Whole-Line Green's Contraction and Perturbed Hyperbolic Saddle Anchor

`PaperLib.Dynamics.Melnikov.HyperbolicAnchor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/HyperbolicAnchor.lean) · 1 public theorems · 0 definitions · 819 lines

This module constructs the unique bounded perturbed hyperbolic saddle trajectory `γ_ε` for a planar Hamiltonian system with aperiodic perturbation `ε • g t` via a whole-line hyperbolic Green's contraction. Crucially, the coordinate cut-off radius `r_e` is fixed independently of any smaller downstream tube radius `r₀ ≤ r₀_max`, so tube uniqueness holds simultaneously for every `r₀ ∈ (0, r₀_max]` with `C_γ * ε ≤ r₀`. In addition, we establish `O(ε)` bounds on the first and second time derivatives of `γ_ε` and `O(ε²)` bounds on `H (γ_ε t) - H p₀` and `(d/dt) H (γ_ε t)`.

**Main declarations**

- `Dynamics.exists_perturbedHyperbolicSaddle_anchor`: persistence, uniform tube uniqueness, `C²` derivative bounds, and `O(ε²)` Hamiltonian energy estimates for `γ_ε`.

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*


### Perturbed Stable and Unstable Branches at a Planar Hyperbolic Saddle

`PaperLib.Dynamics.Melnikov.SaddleBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/SaddleBranch.lean) · 2 public theorems · 1 definitions · 1,281 lines

This module builds the global-vector-field perturbed stable and unstable branch theorems (`Dynamics.exists_perturbedStableBranch`, `Dynamics.exists_perturbedUnstableBranch`) for planar second-order systems `z' = y, y' = f z + h c ε (z, y)` from the linear dichotomy, decay, Grönwall, and transverse crossing machinery in `PaperLib.Dynamics.Melnikov.SaddleDichotomy`.

**Main declarations**

- `Dynamics.exists_perturbedStableBranch`: existence, transverse Poincaré section crossing, uniform `ω / 2` exponential decay, `O(ε)` homoclinic approximation, `O(ε |c' - c''|)` parameter-Lipschitz continuity, and tube-uniqueness for perturbed forward stable branches.
- `Dynamics.exists_perturbedUnstableBranch`: time-reversal counterpart for perturbed backward unstable branches.

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*


### Planar Saddle Dichotomy, Parameterized Contractions, and Homoclinic Decay

`PaperLib.Dynamics.Melnikov.SaddleDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/SaddleDecay.lean) · 16 public theorems · 2 definitions · 951 lines

This module develops the foundational contraction, regularity, and unperturbed homoclinic decay results for planar aperiodic Melnikov theory:

1. Closed-subset invariance and Fréchet differentiability of fixed points of parameterized Banach contractions, together with quadratic Taylor remainder bounds and scalar implicit differentiation.
2. Uniform `C³` Hamiltonian and `C²` vector-field bounds on compact closures `closure U ⊆ V`.
3. Diagonal planar saddle linearizations with unit dichotomy constant, conservation of energy, and two-sided exponential decay of unperturbed homoclinic orbits.

**Main declarations**

- `Dynamics.fixedPoint_mem_of_isClosed`: closed-subset invariance for Banach contractions.
- `Dynamics.norm_image_sub_fderiv_le_sq`: quadratic Taylor remainder bound on closed balls.
- `Dynamics.hasFDerivAt_fixedPoint_of_contracting`: Fréchet differentiability and variational fixed-point equation for parameterized Banach contractions.
- `Dynamics.hasDerivAt_implicit_scalar`: scalar implicit differentiation.
- `Dynamics.contDiffOn_hamiltonianVectorField_std`, `Dynamics.exists_compactClosure_hamiltonian_bounds`, `Dynamics.uncurry_perturbation_lipschitz_bounds`: regularity and Lipschitz bounds on `H`, `X_H`, and `g`.
- `Dynamics.diagSaddleCLM`, `Dynamics.diagStableProj`, `Dynamics.exists_homoclinic_decay_and_energy`: diagonal planar saddle dichotomy and two-sided exponential decay of unperturbed homoclinic orbits.

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*


### Planar Hyperbolic Saddle Linearization, Dichotomy, and Crossing Estimates

`PaperLib.Dynamics.Melnikov.SaddleDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/SaddleDichotomy.lean) · 34 public theorems · 5 definitions · 878 lines

Flags: 2 formalization caveats

This module develops the reusable planar hyperbolic saddle linearization, exponential dichotomy, uniform exponential decay, coordinate contraction, two-sided Grönwall comparison, and quantitative transverse crossing theorems on `ℝ × ℝ` for planar second-order systems.

**Main declarations**

- `Dynamics.planarSecondOrderField`, `Dynamics.saddleLinearCLM`, `Dynamics.saddleStableProj`, `Dynamics.saddleCoord`, `Dynamics.saddleDichotomyConst`: planar second-order vector field, linearization `(u, v) ↦ (v, a * u)`, stable projection, scalar stable coordinate, and explicit exponential dichotomy bounds (`Dynamics.exp_saddleLinearCLM_apply_stable`, `Dynamics.exp_saddleLinearCLM_apply_unstable`).
- `Dynamics.norm_lyapunovPerronSolution_saddle_le`, `Dynamics.antitoneOn_exp_mul_saddleCoord_sq`, `Dynamics.exists_timeShift_eq_of_confined_saddle`: uniform rate `ω / 2` exponential decay, monotonicity of `exp (ω * t) * s(t) ^ 2`, and time-shift matching for confined saddle tails.
- `Dynamics.dist_globalSolution_le_of_dist_field`, `Dynamics.existsUnique_transverseCrossing`, `Dynamics.abs_transverseCrossing_le`, `Dynamics.abs_sub_le_of_transverseCrossing`: two-sided vector-field Grönwall estimate and quantitative implicit-crossing theorems.

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Primary Perturbed Stable Sheet and Transverse Poincaré Matching

`PaperLib.Dynamics.Melnikov.StableSheet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/StableSheet.lean) · 1 public theorems · 0 definitions · 1,375 lines

This module matches the Bielecki-weighted finite-time shooting family on `[0, T]` from `PaperLib.Dynamics.Melnikov.FiniteShooting` with the anchor-centered Lyapunov–Perron stable tail family on `[T, +∞)` from `PaperLib.Dynamics.Melnikov.StableTail` at a fixed horizon `T > 0`:

1. Hamiltonian conservation along unperturbed shooting trajectories on `[0, T]` and unperturbed stable tails on `[0, +∞)` establishes nonvanishing unperturbed transverse derivative `a_0 ≠ 0` without Wronskians,
2. One-dimensional Banach contraction on `ℝ` via interval clamping and scalar implicit differentiation produce the primary stable crossing offset `d_s ε t₀` with `O(ε)` value and `t₀`-derivative bounds,
3. Gluing at `t₀ + T` yields `Dynamics.IsPrimaryStableCrossing` together with quantitative `O(ε)` trajectory and variational `t₀`-derivative bounds on `[0, T]` and `[T, +∞)` for the sharp `O(ε²)` half-Melnikov energy expansion.

**Main declarations**

- `Dynamics.exists_primary_stable_sheet`: existence, `IsPrimaryStableCrossing`, `O(ε)` offset and `t₀`-derivative bounds, and quantitative finite-time and tail trajectory/variational bounds for a perturbed saddle anchor family `γ_ε`.

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*


### Anchor-Centered Nonautonomous Lyapunov–Perron Stable Tails

`PaperLib.Dynamics.Melnikov.StableTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/StableTail.lean) · 1 public theorems · 0 definitions · 1,301 lines

This module constructs and differentiates the anchor-centered forward stable manifold tail on `[0, ∞)` for planar Hamiltonian systems under `C²` aperiodic perturbations. Writing a forward trajectory starting at shifted time `θ` as `a (θ + s) + e (z s)` around a `C²` anchor solution `a` (`a = γ_ε ε` for `ε > 0`, or `a = fun _ ↦ p₀` at `ε = 0`), the difference `z` satisfies a nonautonomous saddle equation whose nonlinearity vanishes identically at `z = 0`. Using the bounded linear Lyapunov–Perron integral operator together with closed-subset contraction invariance and quadratic Taylor remainders from `TailKernel`, we establish:

1. Exponential decay at rate `3 * α₀ / 4`, prescribed initial stable coordinate `(z 0).1 = ξ₁`, and the perturbed ODE on `[0, ∞)`.
2. Identification of bounded unperturbed forward tails with the `ε = 0` fixed point.
3. Exponentially weighted `O(|ξ₁ - ξ₁_0| + ε)` comparison with the unperturbed tail at rate `α₀ / 2`.
4. Joint Fréchet differentiability with respect to `(θ, ξ₁)`, exponentially weighted `O(|δξ₁| + ε * |δθ|)` variational decay, and uniform `O(|ξ₁ - ξ₁_0| + ε)` closeness of the `ξ₁`-derivative to the unperturbed stable-manifold tangent.

**Main declarations**

- `Dynamics.exists_anchorCentered_stable_tail`: unified construction, exponential decay, unperturbed comparison, and `C¹` variational estimates for anchor-centered stable tails.

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Malhotra & Wiggins 1998](https://doi.org/10.1007/s003329900057), *Geometric Structures, Lobe Dynamics, and Lagrangian Transport in Flows with Aperiodic Time-Dependence, with Applications to Rossby Wave Flow*


### Pointwise Nonlinearity Kernels and Variational Bounds for Stable Tails

`PaperLib.Dynamics.Melnikov.TailKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Melnikov/TailKernel.lean) · 13 public theorems · 5 definitions · 1,052 lines

This module provides the Banach-space decay sets, homogeneous stable flow operator, and pointwise nonlinearity kernels `tailRraw`, `tailDθ`, and `tailDw` for anchor-centered nonautonomous Lyapunov–Perron stable tails, together with their exact joint Fréchet derivative and uniform derivative-Lipschitz estimate across shifted times.

**Main declarations**

- `Dynamics.expDecaySub`, `Dynamics.isClosed_expDecaySub`: closed exponentially weighted tubes in `ℝ≥0 →ᵇ (ℝ × ℝ)`.
- `Dynamics.homStableCLM`: bounded linear homogeneous stable-coordinate propagator.
- `Dynamics.tailRraw`, `Dynamics.tailDθ`, `Dynamics.tailDw`: anchor-centered tail nonlinearity and its joint partial derivatives.
- `Dynamics.hasFDerivAt_tailRraw`, `Dynamics.lip_tailFDeriv`: pointwise Fréchet differentiability and uniform Lipschitz derivative bound for quadratic Taylor remainders.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*


