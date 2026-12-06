# Planar Center

Area `PaperLib.Dynamics.PlanarCenter` of DeepMind's PaperLib: 10 modules, 280 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 119 | Planar Analytic Centers: Equilibria, Enclosed Orbits, Conjugacy, and Canonical Families |
| `CircleAveraging` | 6 | Bochner Circle Averaging and Time-Rescaled Rotational Normal Forms |
| `HolomorphicReturnTime` | 10 | Totally Real Conjugate Slices and Polar First-Return Trap |
| `HolomorphicSeparatrix` | 8 | Holomorphic Briot–Bouquet Theorem and Saddle Separatrix Straightening |
| `LinearNormalForm` | 4 | Linearization Invariants and Skew-Symmetric Linear Normal Form at a Planar Center |
| `PoincareNormalForm` | 4 | Poincaré–Lyapunov Rotational Normal Form for Non-Degenerate Planar Centers |
| `ReturnTimeFactor` | 3 | Holomorphic Hadamard Factorization and Implicit Return Time in Straightened Coordinates |
| `ReversibleCenter` | 23 | Teixeira–Yang Reversible Center Theorem and Witnesses |
| `RotationalNormalForm` | 45 | Rotational Normal Forms: Analyticity, Circular Orbits, Period Formulas, and Witnesses |
| `TrivialIsochronous` | 58 | Trivial Planar Polynomial Isochronous Centers |

### Planar Analytic Centers: Equilibria, Enclosed Orbits, Conjugacy, and Canonical Families

`PaperLib.Dynamics.PlanarCenter.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/Basic.lean) · 119 public theorems · 25 definitions · 1,018 lines

Flags: 2 formalization caveats

Foundational definitions and API for planar autonomous vector fields `X : ℝ × ℝ → ℝ × ℝ`, non-degenerate singular points, global integral curves on open sets, periodic orbits surrounding an equilibrium (via `TauCeti.filledHull`), minimal positive periods, period annuli, real-analytic partial diffeomorphisms and conjugacies, rotational Poincaré normal forms, potential Hamiltonian systems, and linear involutive reversibility.

**Main declarations**

- `Dynamics.IsPlanarSingularPt`, `Dynamics.planarJacobianDet`, `Dynamics.planarTrace`, `Dynamics.IsNonDegenerateSingularPt`, `Dynamics.planarJacobianDet_eq_partials`, `Dynamics.planarTrace_eq_partials`: singular points and partial-derivative linear invariants.
- `Dynamics.IsPlanarIntegralCurveIn`, `Dynamics.IsPlanarIntegralCurveIn.eq_of_contDiffOn`, `Dynamics.IsPeriodicOrbitSurrounding`, `Dynamics.orbitMinimalPeriod`, `Dynamics.DefinesPeriodicOrbitSurrounding`, `Dynamics.periodAnnulus`, `Dynamics.centerPeriodFun`, `Dynamics.IsPlanarCenter`, `Dynamics.IsNonDegeneratePlanarCenter`: global integral curves, enclosed periodic orbits, minimal periods, period annuli, and centers.
- `Dynamics.IsAnalyticDiffeomorph`, `Dynamics.AreAnalyticallyConjugateOn`, `Dynamics.AreLocallyAnalyticallyConjugateAt`: real-analytic diffeomorphisms and conjugacies, derivative similarity at equilibria, and pushforward of orbits, periods, and enclosure.
- `Dynamics.rotationalVectorField`, `Dynamics.rotationalEnergyPrimitive`, `Dynamics.rotationalHamiltonian`, `Dynamics.potentialVectorField`, `Dynamics.potentialHamiltonian`, `Dynamics.IsLinearInvolution`, `Dynamics.planarFlipY`, `Dynamics.IsReversibleOn`: canonical center families, reversibility, and benchmark witnesses.

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Bochner Circle Averaging and Time-Rescaled Rotational Normal Forms

`PaperLib.Dynamics.PlanarCenter.CircleAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/CircleAveraging.lean) · 6 public theorems · 8 definitions · 1,458 lines

Jointly real-analytic local flows around planar equilibria, Bochner $S^1$-averaging linearization of $2\pi$-periodic planar centers onto rotation-invariant Euclidean open discs, even power-series extraction for rotation-invariant real-analytic germs, and assembly of the Poincaré–Lyapunov rotational normal form from a real-analytic invariant return-time function.

**Main declarations**

- **Real-analytic local flow around an equilibrium**: `Dynamics.exists_analyticOnNhd_localFlow_zero`: given `Y : ℝ × ℝ → ℝ × ℝ` real-analytic at `(0, 0)` with `Y (0, 0) = (0, 0)` and `T_max > 0`, constructs a jointly real-analytic local flow `Ψ` on `Ioo (-T_max) T_max ×ˢ Metric.ball (0, 0) δ` via holomorphic Picard iteration in Bielecki's exponentially weighted estimate.
- **Bochner $S^1$-averaging linearization of $2\pi$-periodic planar centers**: `Dynamics.exists_analyticDiffeomorph_bochner_linearization`: averages a $2\pi$-periodic planar flow against clockwise linear rotations over `[0, 2π]` to construct a real-analytic `OpenPartialHomeomorph` onto a Euclidean open disc `{w | w.1 ^ 2 + w.2 ^ 2 < r₀ ^ 2}` conjugating `Y` to the linear center `(v.2, -v.1)`.
- **Rotation-invariant real-analytic germ extraction**: `Dynamics.exists_analyticAt_sq_sum_of_rotation_invariant`: factors any $SO(2)$-invariant real-analytic function on `{w | w.1 ^ 2 + w.2 ^ 2 < r₀ ^ 2}` as `f (w.1 ^ 2 + w.2 ^ 2)` for a univariate real-analytic germ `f` at `0`.
- **Time-rescaled rotational normal form assembly and benchmark witnesses**: `Dynamics.exists_rotationalNormalForm_of_analytic_returnTime`, `Dynamics.exists_analyticAt_sq_sum_one_add`, `Dynamics.not_rotation_invariant_fst_on_euclidean_disc`.

**Sources**: [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Arnold 1988](https://doi.org/10.1007/978-1-4612-1037-5), *Geometrical Methods in the Theory of Ordinary Differential Equations*


### Totally Real Conjugate Slices and Polar First-Return Trap

`PaperLib.Dynamics.PlanarCenter.HolomorphicReturnTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/HolomorphicReturnTime.lean) · 10 public theorems · 9 definitions · 1,407 lines

Totally real conjugate-slice identity theorems on $\mathbb{C}^2$ and $\mathbb{C}^3$, Gronwall uniqueness for linear-bounded complex ODEs, and the polar angular-radial trap proving that a planar center orbit completing one full clockwise turn to a positive ray multiple returns to its starting point at minimal period.

**Main declarations**

- `Dynamics.analyticAt_eq_zero_of_conjugate_slice2`, `Dynamics.analyticAt_eq_zero_of_conjugate_slice3`: identity theorems on real conjugate slices $(z, \bar{z})$ and $(t, z, \bar{z})$.
- `Dynamics.complex_ode_eq_zero_of_norm_deriv_le`: zero-uniqueness for complex trajectories with $\|y'(t)\| \le K \|y(t)\|$ and $y(0) = 0$.
- `Dynamics.rotPlanarVec`, `Dynamics.rotPlanarVec_zero`, `Dynamics.rotPlanarVec_neg_two_pi`, `Dynamics.rotPlanarVec_add`, `Dynamics.rotPlanarVec_sq_sum`, `Dynamics.rotPlanarVec_eq_smul_iff`, `Dynamics.polar_first_return_eq_one`: polar radius/angle trap forcing $T_{\min} = t_*$ and $\rho(t_*) = 1$ at the first return $\theta(t_*) = -2\pi$.

**Sources**: [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*


### Holomorphic Briot–Bouquet Theorem and Saddle Separatrix Straightening

`PaperLib.Dynamics.PlanarCenter.HolomorphicSeparatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/HolomorphicSeparatrix.lean) · 8 public theorems · 0 definitions · 969 lines

Near a nondegenerate linear-center equilibrium $(0, 0) \in \mathbb{R}^2$ of a planar real-analytic vector field $X$ with $DX(0, 0)(q_1, q_2) = (\omega q_2, -\omega q_1)$ ($\omega > 0$), complexification into conjugate coordinates $(\zeta, \xi) = (x + i y, x - i y)$ transforms $X$ into a $1 : -1$ resonant holomorphic saddle $(\dot{\zeta}, \dot{\xi}) = (-i\omega \zeta + \cdots, i\omega \xi + \cdots)$. Blowing up $\zeta = \xi \chi(\xi)$ reduces the holomorphic invariant separatrix tangent to $\{\zeta = 0\}$ to the non-resonant Briot–Bouquet singular differential equation $z \chi'(z) + 2 \chi(z) = z H(z, \chi(z))$ at $\lambda = -2$.

**Main declarations**

- **Parametric Hadamard division and swapped-conjugation analyticity**: `Dynamics.exists_analyticAt_factor_fst`, `Dynamics.analyticOnNhd_conj_swap`, `Dynamics.analyticAt_conj_swap_of_analyticAt`.
- **Holomorphic Briot–Bouquet theorem at $\lambda = -2$**: `Dynamics.exists_analyticAt_briotBouquet_neg_two`, `Dynamics.deriv_zero_of_briotBouquet_neg_two`.
- **Real-slice-preserving saddle separatrix straightening**: `Dynamics.exists_realAnalytic_separatrix_straightening`.
- **Concrete positive and resonant-sharpness witnesses**: `Dynamics.exists_analyticAt_briotBouquet_neg_two_const_one`, `Dynamics.not_exists_analyticAt_briotBouquet_pos_one`.

**Sources**: [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Arnold 1988](https://doi.org/10.1007/978-1-4612-1037-5), *Geometrical Methods in the Theory of Ordinary Differential Equations*


### Linearization Invariants and Skew-Symmetric Linear Normal Form at a Planar Center

`PaperLib.Dynamics.PlanarCenter.LinearNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/LinearNormalForm.lean) · 4 public theorems · 2 definitions · 1,450 lines

At a non-degenerate planar center `p ∈ Ω` of a `C¹` vector field `X : ℝ × ℝ → ℝ × ℝ` on an open set `Ω ⊆ ℝ × ℝ`, the Jacobian `DX(p)` necessarily has strictly positive determinant `det DX(p) > 0` and vanishing trace `tr DX(p) = 0`, and is linearly conjugate to the canonical skew-symmetric rotation generator `(u, v) ↦ (ω v, -ω u)` with `ω = √(det DX(p)) > 0`.

**Main declarations**

- `Dynamics.planarJacobianDet_pos_of_isNonDegeneratePlanarCenter`: `0 < planarJacobianDet X p` at any non-degenerate planar center of a `C¹` vector field `X` on an open set `Ω`.
- `Dynamics.planarTrace_eq_zero_of_isNonDegeneratePlanarCenter`: `planarTrace X p = 0` at any non-degenerate planar center of a `C¹` vector field `X` on an open set `Ω`.
- `Dynamics.exists_linearEquiv_rotational_of_isNonDegeneratePlanarCenter`: linear conjugacy of a non-degenerate planar center `(X, p)` to a translated and linearly normalized vector field `X_lin` with `X_lin (0, 0) = 0` and `fderiv ℝ X_lin (0, 0) q = (ω * q.2, -ω * q.1)` (`ω > 0`).
- `Dynamics.not_isNonDegeneratePlanarCenter_trace_one`: sharpness witness showing `(x, y) ↦ (x + y, -x + y)` (`det = 2 > 0`, `tr = 2 ≠ 0`) is not a planar center.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Poincaré–Lyapunov Rotational Normal Form for Non-Degenerate Planar Centers

`PaperLib.Dynamics.PlanarCenter.PoincareNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/PoincareNormalForm.lean) · 4 public theorems · 0 definitions · 1,318 lines

Complete proof that every real-analytic planar vector field `X` with a non-degenerate center at `p ∈ Ω` is locally real-analytically conjugate around `(p, (0, 0))` to the rotational Poincaré normal form `rotationalVectorField f (ξ, η) = (f (ξ² + η²) * η, -f (ξ² + η²) * ξ)` for a univariate real-analytic germ `f : ℝ → ℝ` at `0` with `f 0 = √(planarJacobianDet X p) > 0`.

**Main declarations**

- `Dynamics.exists_analyticOnNhd_returnTime_of_separatrix`: given a planar real-analytic center `X` on `U₁` straightened in complex coordinates to `((X p).1 : ℂ) + i ((X p).2 : ℂ) = -i ω z (1 + G (z, star z))` (`ω > 0`, `G (0, 0) = 0`), constructs a positive real-analytic `X`-invariant return-time function `T` on an open neighborhood `U₀ ⊆ U₁` of `(0, 0)` with `T (0, 0) = 2 * Real.pi / ω`.
- `Dynamics.exists_rotationalNormalForm_of_isNonDegeneratePlanarCenter`: full Poincaré–Lyapunov rotational normal form theorem for real-analytic non-degenerate planar centers.
- `Dynamics.exists_rotationalNormalForm_nonHamiltonianReversible`: positive witness instantiating the rotational normal form on the non-Hamiltonian reversible center `nonHamiltonianReversibleField`.
- `Dynamics.not_exists_rotationalNormalForm_weakFocus`: sharpness witness showing `weakFocusField` (`det DX(0, 0) = 1 > 0`, `tr DX(0, 0) = 0`, non-center) admits no rotational normal form.

**Sources**: [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Arnold 1988](https://doi.org/10.1007/978-1-4612-1037-5), *Geometrical Methods in the Theory of Ordinary Differential Equations*


### Holomorphic Hadamard Factorization and Implicit Return Time in Straightened Coordinates

`PaperLib.Dynamics.PlanarCenter.ReturnTimeFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/ReturnTimeFactor.lean) · 3 public theorems · 0 definitions · 1,142 lines

Complex polar integration for non-vanishing planar integral curves, holomorphic Hadamard factorization $Z_{\mathbb{C}}(\tau, z, w) = z M_{\mathbb{C}}(\tau, z, w)$ along the invariant manifold $\{z = 0\}$ of a straightened planar center flow, and real-analytic implicit function extraction of the first-return time $T(q)$ near $T(0, 0) = 2\pi / \omega$.

**Main declarations**

- `Dynamics.complex_polar_ode_integrates`: polar radius $\rho(t) > 0$ and integrated angular coordinate $\theta(t)$ for any non-vanishing planar integral curve.
- `Dynamics.exists_holomorphic_separatrix_factor`: Hadamard factorization of the complexified flow around $(2\pi / \omega, (0, 0))$ with $M_R(2\pi / \omega, (0, 0)) = 1$ and $\partial_t M_R(2\pi / \omega, (0, 0)) = -i\omega$.
- `Dynamics.exists_analyticAt_implicit_returnTime`: real-analytic implicit return time $T(q)$ solving $\mathrm{Im}\,M_R(T(q), q) = 0$ near $(0, 0)$.

**Sources**: [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*


### Teixeira–Yang Reversible Center Theorem and Witnesses

`PaperLib.Dynamics.PlanarCenter.ReversibleCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/ReversibleCenter.lean) · 23 public theorems · 7 definitions · 1,466 lines

This file proves the Teixeira–Yang reversible center theorem for `C¹` planar vector fields `X : ℝ × ℝ → ℝ × ℝ` with positive Jacobian determinant at the origin and linear involutive reversibility, together with positive non-Hamiltonian and hypothesis-sharpness witnesses.

**Main declarations**

- `Dynamics.fderiv_comp_involution_of_isReversibleOn`, `Dynamics.planarTrace_eq_zero_of_isReversibleOn`: derivative anticommutation and trace vanishing at an involution-fixed differentiable point.
- `Dynamics.exists_linearEquiv_conj_planarFlipY`: diagonalization of a linear involution and skew-symmetric normalization `(u, v) ↦ (ω * v, -ω * u)` when `0 < planarJacobianDet X (0, 0)`.
- `Dynamics.isNonDegeneratePlanarCenter_skew_planarFlipY`: center existence for skew-symmetric `planarFlipY`-reversible `C¹` fields via radial retraction, polar-angle integration, reflection symmetry, and `TauCeti.filledHull` enclosure.
- `Dynamics.isNonDegeneratePlanarCenter_of_isReversibleOn`, `Dynamics.isNonDegeneratePlanarCenter_of_isReversibleOn_nhds`, `Dynamics.isNonDegeneratePlanarCenter_of_isReversibleOn_planarFlipY`, `Dynamics.isNonDegeneratePlanarCenter_of_analyticOnNhd_isReversibleOn`: the Teixeira–Yang reversible center theorem.
- `Dynamics.nonHamiltonianReversibleField`, `Dynamics.isNonDegeneratePlanarCenter_nonHamiltonianReversible`, `Dynamics.saddleReversibleField`, `Dynamics.not_isPlanarCenter_of_det_neg`, `Dynamics.weakFocusField`, `Dynamics.not_isPlanarCenter_weakFocus`: non-Hamiltonian reversible center and sharpness counterexamples.

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Teixeira & Yang 2001](https://doi.org/10.1006/jdeq.2000.3931), *The Center-Focus Problem and Reversibility*


### Rotational Normal Forms: Analyticity, Circular Orbits, Period Formulas, and Witnesses

`PaperLib.Dynamics.PlanarCenter.RotationalNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/RotationalNormalForm.lean) · 45 public theorems · 1 definitions · 978 lines

Analytic and dynamical theory of the rotational Poincaré normal form `rotationalVectorField f (ξ, η) = (f (ξ² + η²) * η, -f (ξ² + η²) * ξ)`, its radial energy primitive `rotationalEnergyPrimitive f z = (1 / 2) * ∫ s in 0..z, f s`, and its conserved rotational Hamiltonian `rotationalHamiltonian f (ξ, η) = rotationalEnergyPrimitive f (ξ² + η²)`.

**Main declarations**

- `Dynamics.analyticAt_rotationalVectorField`, `Dynamics.analyticAt_rotationalVectorField_zero`, `Dynamics.analyticOnNhd_rotationalVectorField`, `Dynamics.analyticAt_rotationalEnergyPrimitive`, `Dynamics.analyticOnNhd_rotationalEnergyPrimitive`, `Dynamics.analyticAt_rotationalHamiltonian`, `Dynamics.hasDerivAt_rotationalEnergyPrimitive_of_continuousOn`, `Dynamics.hasDerivAt_rotationalEnergyPrimitive_zero`, `Dynamics.hasFDerivAt_rotationalHamiltonian`, `Dynamics.hasDerivAt_rotationalHamiltonian_comp`: analyticity, FTC derivatives, and conservation.
- `Dynamics.rotationalOrbit`, `Dynamics.hasDerivAt_rotationalOrbit`, `Dynamics.isPlanarIntegralCurveIn_rotationalOrbit`, `Dynamics.periodic_rotationalOrbit`, `Dynamics.orbitMinimalPeriod_rotationalOrbit`, `Dynamics.isPeriodicOrbitSurrounding_rotationalOrbit`, `Dynamics.filledHull_range_rotationalOrbit_subset`: circular periodic orbits and minimal periods.
- `Dynamics.isNonDegeneratePlanarCenter_rotationalVectorField`, `Dynamics.isNonDegeneratePlanarCenter_rotationalVectorField_of_analyticOnNhd`, `Dynamics.isNonDegeneratePlanarCenter_rotationalVectorField_disc`, `Dynamics.isNonDegeneratePlanarCenter_rotationalVectorField_of_isOpen`, `Dynamics.exists_analyticAt_inv_rotationalEnergyPrimitive`, `Dynamics.centerPeriodFun_rotationalVectorField_eq_deriv_inv`, `Dynamics.levelSet_rotationalHamiltonian_eq_range_rotationalOrbit`, `Dynamics.rotationalVectorField_eventuallyEq_of_energyPeriod_eq`: non-degenerate center property, analytic energy-primitive inversion, energy-period identity, and iso-energy uniqueness.
- `Dynamics.isNonDegeneratePlanarCenter_rotationalVectorField_one`, `Dynamics.rotationalEnergyPrimitive_one_add`, `Dynamics.isNonDegeneratePlanarCenter_rotationalVectorField_one_add`, `Dynamics.planarJacobianDet_rotationalVectorField_id_zero`, `Dynamics.not_isNonDegeneratePlanarCenter_rotationalVectorField_id_zero`: concrete witnesses.

**Sources**: [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Trivial Planar Polynomial Isochronous Centers

`PaperLib.Dynamics.PlanarCenter.TrivialIsochronous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PlanarCenter/TrivialIsochronous.lean) · 58 public theorems · 10 definitions · 1,176 lines

Algebraic and dynamical theory of trivial planar polynomial isochronous centers generated by `H = (1 / 2) * (f₁ ^ 2 + f₂ ^ 2)` where `(f₁, f₂)` has unit Jacobian determinant and fixes `(0, 0)`.

**Main declarations**

- `MvPolynomial.evalPlanar`, `MvPolynomial.planarJacobian_eq_planeAutomorphism_jacobian`, `Dynamics.planarHamiltonianFieldEval`, `Dynamics.planarHamiltonianSystemDegree`.
- `Dynamics.IsPlanarIsochronousCenter`, `Dynamics.IsGlobalPlanarIsochronousCenter`, `Dynamics.areLocallyAnalyticallyConjugateAt_of_conj_rotational_one`, `Dynamics.isPlanarIsochronousCenter_of_conj_rotational_one`, `Dynamics.isGlobalPlanarIsochronousCenter_of_conj`.
- `Dynamics.IsTrivialIsochronousCenterPoly`, `Dynamics.IsTrivialIsochronousCenter`, `Dynamics.IsGlobalTrivialIsochronousCenter`, `Dynamics.jacobian_planarHamiltonianFieldEval_eq`, `Dynamics.IsTrivialIsochronousCenterPoly.isPlanarIsochronousCenter`, `Dynamics.IsTrivialIsochronousCenter.isPlanarIsochronousCenter`, `Dynamics.IsTrivialIsochronousCenterPoly.periodic_image_of_integral_curve`, `Dynamics.IsTrivialIsochronousCenterPoly.periodic_integral_curve_of_injective`, `Dynamics.IsTrivialIsochronousCenterPoly.isGlobalPlanarIsochronousCenter_of_isPolyInverse`.
- `Dynamics.totalDegree_and_systemDegree_of_isTrivialIsochronousCenterPoly`, `Dynamics.odd_planarHamiltonianSystemDegree_of_isTrivialIsochronousCenter`, `Dynamics.even_planarHamiltonianSystemDegree_not_isTrivialIsochronousCenter`.
- `MvPolynomial.IsPlanarLinearlyEquivalent`, `MvPolynomial.transport_pderiv_zero_conj`, `MvPolynomial.homogeneous_planarJacobian_degeneracy`, and non-degenerate witnesses.

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Chow, Li & Wang 1994](https://doi.org/10.1017/cbo9780511665639), *Normal Forms and Bifurcation of Planar Vector Fields*; [Christopher & Devlin 1997](https://doi.org/10.1137/s0036141093259245), *Isochronous Centers in Planar Polynomial Systems*; [Cobo, Gutierrez & Llibre 2002](https://doi.org/10.4153/cjm-2002-045-0), *On the Injectivity of C1 Maps of the Real Plane*


