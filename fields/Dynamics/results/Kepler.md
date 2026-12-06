# Kepler

Area `PaperLib.Dynamics.Kepler` of DeepMind's PaperLib: 11 modules, 526 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Anomaly` | 55 | Kepler's Equation and Smooth Eccentric Anomaly Inversion |
| `Basic` | 75 | Planar Two-Body Orbital Kinematics and Laplace–Runge–Lenz Theory |
| `CentralForce` | 81 | Central-Force Kepler Equations, Vis-Viva Energy, and Period Calculus |
| `Conic` | 56 | Angular Momentum, Laplace--Runge--Lenz Vector, and Conic Conservation Laws |
| `Conservation` | 13 | Unperturbed Kepler Conservation Laws and Orbital Witnesses |
| `Elliptic` | 54 | Perifocal Elliptic Orbits, Global Periodic Initial-Value Solutions, and Impulse Monotonicity |
| `GaussVariational` | 40 | Perturbed Two-Body Motion and Gauss Variational Equations |
| `InclinedTransfers` | 18 | Three-Dimensional Coaxial Circular Transfers and Inclination-Splitting Regimes |
| `OrbitalAveraging` | 41 | Kepler Orbital Time-Averaging and Inverse-Power Cosine Integrals |
| `OrbitalElements` | 37 | Classical Keplerian Orbital Elements and Perifocal-to-Inertial Transformation |
| `Transfers` | 56 | Classical Coaxial Apsidal Orbital Transfers and Critical Radius Ratios |

### Kepler's Equation and Smooth Eccentric Anomaly Inversion

`PaperLib.Dynamics.Kepler.Anomaly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/Anomaly.lean) · 55 public theorems · 3 definitions · 549 lines

Flags: 1 formalization caveat

Global smooth invertibility, quantitative Lipschitz and error bounds, symmetry, and $2\pi$-quasi-periodicity for Kepler's transcendental equation $M = E - e \sin E$ in the elliptic eccentricity regime $e \in [0, 1)$, together with failure of injectivity in the hyperbolic-parameter regime $e > 1$.

**Main declarations**

- `Dynamics.keplerMeanAnomaly`, `Dynamics.keplerMeanAnomaly_def`: Kepler's mean-anomaly map $M_e(E) = E - e \sin E$.
- `Dynamics.hasDerivAt_keplerMeanAnomaly`, `Dynamics.deriv_keplerMeanAnomaly`, `Dynamics.le_one_sub_mul_cos`, `Dynamics.one_sub_mul_cos_le`, `Dynamics.one_sub_mul_cos_pos`, `Dynamics.one_sub_mul_cos_ne_zero`, `Dynamics.le_deriv_keplerMeanAnomaly`, `Dynamics.deriv_keplerMeanAnomaly_le`, `Dynamics.deriv_keplerMeanAnomaly_pos`, `Dynamics.abs_keplerMeanAnomaly_sub_le`, `Dynamics.keplerMeanAnomaly_add_two_pi`, `Dynamics.keplerMeanAnomaly_add_int_mul_two_pi`: derivative formula and $[1 - e, 1 + e]$ bounds, uniform deviation bound $|M_e(E) - E| \le e$, oddness, and $2\pi$-quasi-periodicity.
- `Dynamics.one_sub_mul_sub_le_keplerMeanAnomaly_sub`, `Dynamics.keplerMeanAnomaly_sub_le_one_add_mul_sub`, `Dynamics.strictMono_keplerMeanAnomaly`, `Dynamics.tendsto_keplerMeanAnomaly_atTop`, `Dynamics.tendsto_keplerMeanAnomaly_atBot`, `Dynamics.surjective_keplerMeanAnomaly`, `Dynamics.bijective_keplerMeanAnomaly`, `Dynamics.keplerMeanAnomalyOrderIso`, `Dynamics.not_injective_keplerMeanAnomaly_of_one_lt`: bilateral chord bounds, strict monotonicity, coercivity at $\pm\infty$, global bijectivity and bundled order isomorphism for $e \in [0, 1)$, and non-injectivity for $e > 1$.
- `Dynamics.keplerEccentricAnomaly`, `Dynamics.keplerEccentricAnomaly_def`, `Dynamics.keplerMeanAnomaly_keplerEccentricAnomaly`, `Dynamics.keplerEccentricAnomaly_keplerMeanAnomaly`, `Dynamics.keplerEccentricAnomaly_eq_iff`: Kepler's eccentric-anomaly inverse $E_e = M_e^{-1}$ for $e \in [0, 1)$ and two-sided inverse identities.
- `Dynamics.strictMono_keplerEccentricAnomaly`, `Dynamics.abs_keplerEccentricAnomaly_sub_le_div`, `Dynamics.lipschitzWith_keplerEccentricAnomaly`, `Dynamics.continuous_keplerEccentricAnomaly`, `Dynamics.keplerEccentricAnomaly_neg`, `Dynamics.abs_keplerEccentricAnomaly_sub_le`, `Dynamics.keplerEccentricAnomaly_add_two_pi`, `Dynamics.keplerEccentricAnomaly_add_int_mul_two_pi`, `Dynamics.hasDerivAt_keplerEccentricAnomaly`, `Dynamics.deriv_keplerEccentricAnomaly`, `Dynamics.hasDerivAt_deriv_keplerEccentricAnomaly`, `Dynamics.deriv_deriv_keplerEccentricAnomaly`: strict monotonicity, $(1 - e)^{-1}$-Lipschitz continuity, oddness, uniform error bound $|E_e(M) - M| \le e$, $2\pi$-quasi-periodicity, and first and second derivatives of $E_e$.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Danby & Burkardt 1983](https://doi.org/10.1007/bf01686811), *The solution of Kepler's equation, I*; [Siewert & Burniston 1972](https://doi.org/10.1007/bf01231473), *An exact analytical solution of Kepler's equation*; [Mikkola 1987](https://doi.org/10.1007/bf01235850), *A cubic approximation for Kepler's equation*


### Planar Two-Body Orbital Kinematics and Laplace–Runge–Lenz Theory

`PaperLib.Dynamics.Kepler.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/Basic.lean) · 75 public theorems · 8 definitions · 789 lines

Flags: 1 formalization caveat

Reusable planar two-body orbital kinematics and Laplace–Runge–Lenz eccentricity theory on `EuclideanSpace ℝ (Fin 2)`. Establishes the counterclockwise quarter-turn rotation `Dynamics.rot90`, the planar cross-area form `Dynamics.planarCross`, orthogonal frame decomposition and polar-angle differentiation, specific angular momentum `Dynamics.specificAngMom`, the Laplace–Runge–Lenz eccentricity vector `Dynamics.eccentricityVec`, conic orbital identities, radial/transverse velocity decompositions, true-anomaly bridges, and concrete circular, elliptic, and degenerate orbital witnesses.

**Main declarations**

- `Dynamics.rot90`, `Dynamics.rot90_apply`, `Dynamics.rot90_apply_zero`, `Dynamics.rot90_apply_one`, `Dynamics.rot90_rot90`, `Dynamics.inner_rot90_self`, `Dynamics.inner_rot90_right`, `Dynamics.norm_rot90`, `Dynamics.hasDerivAt_rot90`: planar quarter-turn linear isometry on `EuclideanSpace ℝ (Fin 2)` and its properties.
- `Dynamics.planarCross`, `Dynamics.planarCross_apply`, `Dynamics.planarCross_self`, `Dynamics.planarCross_skew`, `Dynamics.planarCross_rot90_left`, `Dynamics.planarCross_rot90_right`, `Dynamics.planarCross_sq_add_inner_sq`, `Dynamics.abs_planarCross_le`, `Dynamics.hasDerivAt_planarCross`, `Dynamics.planar_ortho_decomp`, `Dynamics.planarCross_eq_zero_iff_exists_smul`: planar signed-area cross form, Lagrange identity, orthogonal decomposition, and collinearity.
- `Dynamics.hasDerivAt_norm_of_ne_zero`, `Dynamics.hasDerivAt_inv_norm_smul`, `Dynamics.hasDerivAt_polar_angle`, `Dynamics.exists_hasDerivAt_polar_angle_unitCircle`, `Dynamics.exists_hasDerivAt_polar_angle_near`: derivatives of radial distance, unit radial vector, and local polar-angle lifts.
- `Dynamics.specificAngMom`, `Dynamics.eccentricityVec`, `Dynamics.eccentricity`, `Dynamics.orbitalParameter`, `Dynamics.eccentricityCos`, `Dynamics.eccentricitySin`: angular momentum, Laplace–Runge–Lenz eccentricity vector, scalar eccentricity, semi-latus rectum, and projected eccentricity components.
- `Dynamics.eccentricityCos_eq`, `Dynamics.one_add_eccentricityCos_eq`, `Dynamics.one_add_eccentricityCos_pos`, `Dynamics.norm_mul_one_add_eccentricityCos`, `Dynamics.eccentricitySin_eq`, `Dynamics.eccentricityCos_sq_add_eccentricitySin_sq`, `Dynamics.radial_velocity_eq`, `Dynamics.transverse_velocity_eq`, `Dynamics.specificAngMom_eq_sqrt`, `Dynamics.norm_sq_velocity_eq_orbital`, `Dynamics.eccentricityCos_eq_mul_cos_of_trueAnomaly`, `Dynamics.eccentricitySin_eq_mul_sin_of_trueAnomaly`: conic equations, velocity decompositions, vis-viva norm identity, and true-anomaly bridges.
- `Dynamics.circularOrbit_kinematics_witness`, `Dynamics.ellipticOrbit_kinematics_witness`, `Dynamics.degenerateOrbit_kinematics_witness`: concrete circular, elliptic rational-conic, and collinear degeneracy witnesses.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Cordani 2003](https://doi.org/10.1007/978-3-0348-8051-0), *The Kepler Problem*; [Prince & Eliezer 1981](https://doi.org/10.1088/0305-4470/14/3/009), *On the Lie symmetries of the classical Kepler problem*; [Moser 1970](https://doi.org/10.1002/cpa.3160230406), *Regularization of Kepler's problem and the averaging method on a manifold*


### Central-Force Kepler Equations, Vis-Viva Energy, and Period Calculus

`PaperLib.Dynamics.Kepler.CentralForce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/CentralForce.lean) · 81 public theorems · 8 definitions · 965 lines

Flags: 3 formalization caveats

Coordinate-free foundations of the inverse-square Kepler problem $g_\mu(r) = -(\mu / \|r\|^3) r$ on real normed and inner-product spaces: central acceleration, collision-free Keplerian trajectories, kinematic symmetries, reduction and barycentric reconstruction of the Newtonian two-body problem, vis-viva energy conservation, velocity-interpolation convexity, semi-major axis and orbital period calculus, and explicit circular Keplerian orbits.

**Main declarations**

- `Dynamics.keplerAccel`, `Dynamics.IsKeplerSolutionOn`: Keplerian central gravitational acceleration and solution predicate on $I \subseteq \mathbb{R}$, with evaluation, symmetry, and homogeneity APIs (`Dynamics.keplerAccel_smul`, `Dynamics.IsKeplerSolutionOn.shift`, `Dynamics.IsKeplerSolutionOn.neg_time`, `Dynamics.IsKeplerSolutionOn.comp_linearIsometry_of_isOpen`, `Dynamics.IsKeplerSolutionOn.comp_linearIsometry`, `Dynamics.IsKeplerSolutionOn.comp_linearIsometryEquiv`, `Dynamics.IsKeplerSolutionOn.smul_comp_div`).
- `Dynamics.barycentricTwoBodyPair`, `Dynamics.IsNewtonianSolutionOn.isKeplerSolutionOn_sub`, `Dynamics.IsKeplerSolutionOn.isNewtonianSolutionOn_barycentricTwoBodyPair`, `Dynamics.barycenter_barycentricTwoBodyPair`: relative-coordinate reduction of Newtonian two-body trajectories to the Kepler problem with $\mu = m_0 + m_1$ and converse barycentric reconstruction.
- `Dynamics.visVivaEnergy`, `Dynamics.IsKeplerSolutionOn.hasDerivAt_visVivaEnergy`, `Dynamics.IsKeplerSolutionOn.visVivaEnergy_eq_of_convex`: specific mechanical (vis-viva) energy and its conservation along Keplerian trajectories.
- `Dynamics.visVivaEnergy_add_smul`, `Dynamics.visVivaEnergy_add_smul_convexComb`, `Dynamics.convexOn_visVivaEnergy_add_smul`, `Dynamics.visVivaEnergy_add_smul_neg`: quadratic expansion, convex-combination defect formula, convexity, and preservation of bound negativity under collinear velocity interpolation.
- `Dynamics.keplerSemiMajorAxis`, `Dynamics.keplerPeriodOfSma`, `Dynamics.keplerStatePeriod`, `Dynamics.keplerSemiMajorAxis_pos`, `Dynamics.visVivaEnergy_eq_neg_div_two_keplerSemiMajorAxis`, `Dynamics.keplerStatePeriod_pos`, `Dynamics.keplerStatePeriod_eq_rpow`, `Dynamics.keplerStatePeriod_eq_two_pi_mul_sqrt`, `Dynamics.keplerStatePeriod_lt_of_visVivaEnergy_lt`, `Dynamics.keplerStatePeriod_lt_iff_visVivaEnergy_lt`, `Dynamics.keplerStatePeriod_eq_iff_visVivaEnergy_eq`, `Dynamics.keplerStatePeriod_eq_iff`: semi-major axis, Kepler's third-law period formulas, strict monotonicity in negative energy, and quadratic speed-radius inversion for a target period.
- `Dynamics.circularKeplerOrbit`, `Dynamics.norm_circularKeplerOrbit`, `Dynamics.deriv_circularKeplerOrbit`, `Dynamics.isKeplerSolutionOn_circularKeplerOrbit`, `Dynamics.visVivaEnergy_circularKeplerOrbit`, `Dynamics.keplerSemiMajorAxis_circularKeplerOrbit`, `Dynamics.keplerStatePeriod_circularKeplerOrbit`: explicit global circular Keplerian trajectories and their orbital invariants.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Moser 1970](https://doi.org/10.1002/cpa.3160230406), *Regularization of Kepler's problem and the averaging method on a manifold*; [Prince & Eliezer 1981](https://doi.org/10.1088/0305-4470/14/3/009), *On the Lie symmetries of the classical Kepler problem*


### Angular Momentum, Laplace--Runge--Lenz Vector, and Conic Conservation Laws

`PaperLib.Dynamics.Kepler.Conic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/Conic.lean) · 56 public theorems · 4 definitions · 601 lines

Coordinate-free and three-dimensional theory of the conic first integrals of the inverse-square Kepler problem $g_\mu(r) = -(\mu / \|r\|^3) r$: squared specific angular momentum $H^2(r, v) = \|r\|^2 \|v\|^2 - \langle r, v\rangle^2$, the Laplace--Runge--Lenz eccentricity vector $e_\mu(r, v) = (\|v\|^2 / \mu - 1 / \|r\|) r - (\langle r, v\rangle / \mu) v$, the three-dimensional specific angular momentum vector $h(r, v) = r \times v$, their algebraic and orthogonality relations, the conic polar and energy--eccentricity identities, and pointwise and global conservation along collision-free Keplerian trajectories.

**Main declarations**

- `Dynamics.keplerAngularMomentumSq`, `Dynamics.keplerAngularMomentumSq_def`, `Dynamics.keplerAngularMomentumSq_comm`, `Dynamics.keplerAngularMomentumSq_linearIsometry`, `Dynamics.keplerAngularMomentumSq_nonneg`, `Dynamics.keplerAngularMomentumSq_eq_zero_iff_not_linearIndependent`, `Dynamics.keplerAngularMomentumSq_pos_iff_linearIndependent`: squared specific angular momentum on any real inner-product space, linear-isometry invariance, Cauchy--Schwarz nonnegativity, and strict positivity criterion via linear independence of position and velocity.
- `Dynamics.laplaceRungeLenz`, `Dynamics.laplaceRungeLenz_def`, `Dynamics.map_laplaceRungeLenz`: Laplace--Runge--Lenz eccentricity vector and its equivariance under real linear isometries.
- `Dynamics.keplerAngularMomentum3D`, `Dynamics.keplerAngularMomentum3D_def`, `Dynamics.ofLp_keplerAngularMomentum3D`, `Dynamics.keplerAngularMomentum3D_anticomm`, `Dynamics.norm_keplerAngularMomentum3D_sq`, `Dynamics.norm_keplerAngularMomentum3D_le`, `Dynamics.keplerAngularMomentum3D_eq_zero_iff_not_linearIndependent`, `Dynamics.keplerAngularMomentum3D_ne_zero_iff_linearIndependent`, `Dynamics.inner_left_keplerAngularMomentum3D`, `Dynamics.inner_right_keplerAngularMomentum3D`, `Dynamics.keplerAngularMomentum3D_cross_right`, `Dynamics.laplaceRungeLenz_eq_cross3D`, `Dynamics.inner_laplaceRungeLenz_keplerAngularMomentum3D`: three-dimensional specific angular momentum vector $r \times v$ on `EuclideanSpace ℝ (Fin 3)`, Lagrange's norm-square identity, orthogonality to the orbital plane, and cross-product formula for `Dynamics.laplaceRungeLenz`.
- `Dynamics.inner_laplaceRungeLenz_left`, `Dynamics.norm_add_inner_laplaceRungeLenz`, `Dynamics.norm_laplaceRungeLenz_sq_sub_one`, `Dynamics.norm_laplaceRungeLenz_sq`, `Dynamics.visVivaEnergy_neg_iff_norm_laplaceRungeLenz_lt_one`: conic polar equation, fundamental energy--eccentricity identity $\|e_\mu(r, v)\|^2 - 1 = 2 \mathcal{E}_\mu(r, v) H^2(r, v) / \mu^2$, and equivalence between negative vis-viva energy and sub-unity eccentricity $\|e_\mu(r, v)\| < 1$ for linearly independent states.
- `Dynamics.IsKeplerSolutionOn.hasDerivAt_keplerAngularMomentumSq`, `Dynamics.IsKeplerSolutionOn.keplerAngularMomentumSq_eq_of_convex`, `Dynamics.IsKeplerSolutionOn.hasDerivAt_laplaceRungeLenz`, `Dynamics.IsKeplerSolutionOn.laplaceRungeLenz_eq_of_convex`, `Dynamics.hasDerivAt_keplerAngularMomentum3D`, `Dynamics.IsKeplerSolutionOn.hasDerivAt_keplerAngularMomentum3D`, `Dynamics.IsKeplerSolutionOn.keplerAngularMomentum3D_eq_of_convex`: vanishing time derivative and constancy on convex time domains of $H^2$, $e_\mu$ (for $\mu \ne 0$), and three-dimensional $h$ along any Keplerian solution.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Cordani 2003](https://doi.org/10.1007/978-3-0348-8051-0), *The Kepler Problem*; [Prince & Eliezer 1981](https://doi.org/10.1088/0305-4470/14/3/009), *On the Lie symmetries of the classical Kepler problem*; [Moser 1970](https://doi.org/10.1002/cpa.3160230406), *Regularization of Kepler's problem and the averaging method on a manifold*


### Unperturbed Kepler Conservation Laws and Orbital Witnesses

`PaperLib.Dynamics.Kepler.Conservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/Conservation.lean) · 13 public theorems · 1 definitions · 568 lines

Flags: 1 formalization caveat

Specific mechanical energy `Dynamics.specificEnergy`, the energy–eccentricity identity, energy balance along perturbed planar two-body trajectories, unperturbed Kepler conservation laws (`h`, `e_LRL`, `e`, `p`, `E`, constant periapsis angle `ω`, and true-anomaly rate `θ̇ = h / ‖r‖^2`), and concrete circular, rational elliptic-apsis, and rectilinear zero-angular-momentum witnesses.

**Main declarations**

- `Dynamics.specificEnergy`, `Dynamics.specificEnergy_def`, `Dynamics.specificEnergy_zero_pos`, `Dynamics.specificEnergy_zero_vel`, `Dynamics.eccentricity_sq_eq_one_add_specificEnergy`, `Dynamics.hasDerivAt_specificEnergy_of_perturbed`: specific mechanical energy, energy–eccentricity relation (valid for all angular momenta), and perturbed energy balance.
- `Dynamics.unperturbed_conservation`, `Dynamics.periapsisAngle_eq_of_unperturbed`, `Dynamics.hasDerivAt_trueAnomaly_of_unperturbed`, `Dynamics.hasDerivAt_trueAnomaly_of_unperturbed_on`: unperturbed Kepler first integrals, constancy of periapsis direction, and true-anomaly angular rate on order-connected intervals.
- `Dynamics.circularOrbit_witness`, `Dynamics.ellipticApsis_witness`, `Dynamics.rectilinearOrbit_witness`, `Dynamics.rectilinearOrbit_witness_special`: concrete circular, rational elliptic-apsis, and rectilinear zero-angular-momentum witnesses.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Arnold, Kozlov & Neishtadt 2006](https://doi.org/10.1007/978-3-540-48926-9), *Mathematical Aspects of Classical and Celestial Mechanics*; [Cordani 2003](https://doi.org/10.1007/978-3-0348-8051-0), *The Kepler Problem*; [Rosengren & Scheeres 2014](https://doi.org/10.1007/s10569-013-9530-7), *On the Milankovitch orbital elements for perturbed Keplerian motion*; [Prince & Eliezer 1981](https://doi.org/10.1088/0305-4470/14/3/009), *On the Lie symmetries of the classical Kepler problem*


### Perifocal Elliptic Orbits, Global Periodic Initial-Value Solutions, and Impulse Monotonicity

`PaperLib.Dynamics.Kepler.Elliptic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/Elliptic.lean) · 54 public theorems · 3 definitions · 971 lines

Coordinate-free perifocal elliptic Kepler trajectories on real inner-product spaces, global smooth periodic solutions of the bound non-collinear Kepler initial-value problem, and orbital-period monotonicity, unique target-period inversion, three-dimensional non-opposing angular-momentum positivity, and separating sharpness results along collinear impulse segments.

**Main declarations**

- `Dynamics.keplerMeanMotion`, `Dynamics.keplerMeanMotion_pos`, `Dynamics.keplerMeanMotion_mul_keplerPeriodOfSma`, `Dynamics.keplerPeriodOfSma_eq_two_pi_div_keplerMeanMotion`: Keplerian mean motion $n(\mu, a) = \sqrt{\mu / a^3}$ and period reciprocity.
- `Dynamics.perifocalKeplerOrbit`, `Dynamics.norm_perifocalKeplerOrbit`, `Dynamics.hasDerivAt_perifocalKeplerOrbit`, `Dynamics.deriv_perifocalKeplerOrbit`, `Dynamics.isKeplerSolutionOn_perifocalKeplerOrbit`, `Dynamics.visVivaEnergy_perifocalKeplerOrbit`, `Dynamics.keplerSemiMajorAxis_perifocalKeplerOrbit`, `Dynamics.keplerStatePeriod_perifocalKeplerOrbit`, `Dynamics.perifocalKeplerOrbit_periodic`, `Dynamics.deriv_perifocalKeplerOrbit_periodic`: perifocal elliptic Kepler curves, radial bounds, velocity, global ODE satisfaction, orbital invariants, and periodicity.
- `Dynamics.exists_periodic_isKeplerSolutionOn_of_visVivaEnergy_neg`, `Dynamics.boundKeplerOrbit`, `Dynamics.isKeplerSolutionOn_boundKeplerOrbit`, `Dynamics.boundKeplerOrbit_zero`, `Dynamics.deriv_boundKeplerOrbit_zero`, `Dynamics.boundKeplerOrbit_add_int_mul_period`, `Dynamics.deriv_boundKeplerOrbit_add_int_mul_period`: global periodic Keplerian trajectories solving $(r(0), \dot{r}(0)) = (r_0, v_0)$ for bound non-collinear states.
- `Dynamics.continuousOn_keplerStatePeriod_add_smul`, `Dynamics.strictMonoOn_keplerStatePeriod_add_smul_of_inner_nonneg`, `Dynamics.bijOn_keplerStatePeriod_add_smul_Ioo_of_inner_nonneg`, `Dynamics.existsUnique_mem_Ioo_keplerStatePeriod_eq_of_inner_nonneg`, `Dynamics.keplerStatePeriod_add_smul_eq_iff`, `Dynamics.strictAntiOn_keplerStatePeriod_add_smul_of_inner_add_nonpos`, `Dynamics.bijOn_keplerStatePeriod_add_smul_Ioo_of_inner_add_nonpos`, `Dynamics.existsUnique_mem_Ioo_keplerStatePeriod_eq_of_inner_add_nonpos`: prograde and retrograde period monotonicity, open-interval bijectivity, and unique target-period quadratic root.
- `Dynamics.keplerAngularMomentum3D_add_smul_ne_zero`, `Dynamics.isKeplerSolutionOn_boundKeplerOrbit_add_smul`, `Dynamics.keplerStatePeriod_add_smul_lt_min_endpoints`, `Dynamics.not_monotoneOn_keplerStatePeriod_add_smul`, `Dynamics.not_antitoneOn_keplerStatePeriod_add_smul`, `Dynamics.norm_laplaceRungeLenz_eq_one_of_visVivaEnergy_eq_zero`: three-dimensional non-opposing impulse angular-momentum positivity and separating sharpness phenomena.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Cordani 2003](https://doi.org/10.1007/978-3-0348-8051-0), *The Kepler Problem*; [Moser 1970](https://doi.org/10.1002/cpa.3160230406), *Regularization of Kepler's problem and the averaging method on a manifold*; [Danby & Burkardt 1983](https://doi.org/10.1007/bf01686811), *The solution of Kepler's equation, I*


### Perturbed Two-Body Motion and Gauss Variational Equations

`PaperLib.Dynamics.Kepler.GaussVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/GaussVariational.lean) · 40 public theorems · 5 definitions · 969 lines

Planar perturbed Newtonian two-body motion, radial and transverse frame components, Gauss variational equations for specific angular momentum, orbital angular acceleration, the Laplace–Runge–Lenz eccentricity vector, scalar eccentricity, and true anomaly, the circular-orbit perturbation obstruction, and isolated apsides under radial-free forcing.

**Main declarations**

- `Dynamics.IsPerturbedKeplerSol`, `Dynamics.isPerturbedKeplerSol_def`, `Dynamics.isPerturbedKeplerSol_iff`, `Dynamics.radialPerturb`, `Dynamics.transversePerturb`, `Dynamics.radialVelocity`, `Dynamics.transverseVelocity`, `Dynamics.eq_radialPerturb_smul_add_transversePerturb_smul`, `Dynamics.neg_rot90_eq_frame`: perturbed two-body differential system and moving-frame projections.
- `Dynamics.hasDerivAt_norm_of_perturbed`, `Dynamics.hasDerivAt_norm_sq_of_perturbed`, `Dynamics.hasDerivAt_specificAngMom_of_perturbed`, `Dynamics.hasDerivAt_angularRate_of_perturbed`, `Dynamics.hasDerivAt_polarAngle_rate_of_eventuallyEq`, `Dynamics.hasDerivAt_polarAngle_rate_of_mem_nhds`, `Dynamics.hasDerivAt_eccentricityVec_of_perturbed`: derivatives of radial norm, angular momentum, orbital angular rate, and eccentricity vector.
- `Dynamics.hasDerivAt_eccentricity_of_perturbed`, `Dynamics.hasDerivAt_eccentricity_of_perturbed_pos`, `Dynamics.exists_hasDerivAt_trueAnomaly_near`, `Dynamics.hasDerivAt_trueAnomaly_of_perturbed`, `Dynamics.hasDerivAt_trueAnomaly_of_perturbed_pos`: scalar Gauss variational equations for `(e, θ)` and local differentiable true-anomaly lifts.
- `Dynamics.circular_obstruction_of_perturbed`, `Dynamics.isolated_apsis_of_perturbed`, `Dynamics.not_forall_eccentricitySin_eq_zero_of_perturbed`, `Dynamics.not_forall_sin_eq_zero_of_trueAnomaly`: vanishing-perturbation obstruction on circular arcs and isolated apsides / nonvanishing of `sin θ` under radial-free forcing.

**Sources**: [Arnold, Kozlov & Neishtadt 2006](https://doi.org/10.1007/978-3-540-48926-9), *Mathematical Aspects of Classical and Celestial Mechanics*; [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Rosengren & Scheeres 2014](https://doi.org/10.1007/s10569-013-9530-7), *On the Milankovitch orbital elements for perturbed Keplerian motion*; [Cordani 2003](https://doi.org/10.1007/978-3-0348-8051-0), *The Kepler Problem*


### Three-Dimensional Coaxial Circular Transfers and Inclination-Splitting Regimes

`PaperLib.Dynamics.Kepler.InclinedTransfers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/InclinedTransfers.lean) · 18 public theorems · 3 definitions · 681 lines

Flags: 1 formalization caveat

Analytical three-dimensional coaxial circular-to-circular Keplerian transfer cost theory extending `PaperLib.Dynamics.Kepler.Transfers`: nodal two-impulse transfers with arbitrary inclination split $(\theta_1, i - \theta_1)$, nodal three-impulse bi-elliptic transfers with arbitrary split $(\theta_1, \theta_2, \theta_3)$, optimal two-impulse split-inclination existence and strict interior-split advantage over pure-apsis plane changes, boundary reductions to Hohmann, direct inclination change, and bi-elliptic transfers, and the exact equal-radius Point-E threshold $i = \pi / 3$ ($60^\circ$) separating finite-apoapsis symmetric bi-elliptic superiority from bi-parabolic dominance.

**Main declarations**

- `Dynamics.nodalTwoImpulseSplitDeltaV`, `Dynamics.nodalTwoImpulseOptDeltaV`: two-impulse nodal coaxial circular transfer cost with split inclination $(\theta_1, i - \theta_1)$ and its optimal infimum over $\theta_1 \in [0, i]$, together with scaling homogeneity, Hohmann reduction at $i = 0$, direct plane-change reduction at $r_f = r_0$, minimizer attainment, and strict interior-split optimality for $0 < r_0 < r_f$ and $i \in (0, \pi)$.
- `Dynamics.nodalThreeImpulseSplitDeltaV`: three-impulse nodal bi-elliptic transfer cost through apoapsis $r_b$ with inclination split $(\theta_1, \theta_2, \theta_3)$, with reductions to coplanar bi-elliptic transfers, symmetric equal-radius bi-elliptic plane changes, and two-impulse nodal transfers at $r_b = r_f$.
- `Dynamics.symmetricBiEllipticInclinationDeltaV_sub_biParabolicDeltaV`, `Dynamics.biParabolicDeltaV_lt_symmetricBiEllipticInclinationDeltaV_of_pi_div_three_le`, `Dynamics.exists_gt_forall_symmetricBiEllipticInclinationDeltaV_lt_biParabolicDeltaV`: exact algebraic difference formula and sharp $i = \pi / 3$ ($60^\circ$) Point-E threshold between finite-apoapsis symmetric bi-elliptic transfers and the equal-radius bi-parabolic limit.

**Sources**: [Arnold, Kozlov & Neishtadt 2006](https://doi.org/10.1007/978-3-540-48926-9), *Mathematical Aspects of Classical and Celestial Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Rincón, Rojo, Lacruz et al. 2015](https://doi.org/10.1007/s10509-015-2463-8), *On non-coplanar Hohmann transfer using angles as parameters*; [Miele, Weeks & Ciarcià 2007](https://doi.org/10.1007/s10957-007-9166-4), *Optimal Trajectories for Spacecraft Rendezvous*; [Topputo 2013](https://doi.org/10.1007/s10569-013-9513-8), *On optimal two-impulse Earth–Moon transfers in a four-body model*


### Kepler Orbital Time-Averaging and Inverse-Power Cosine Integrals

`PaperLib.Dynamics.Kepler.OrbitalAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/OrbitalAveraging.lean) · 41 public theorems · 2 definitions · 826 lines

Orbital time-averaging functional `Dynamics.keplerOrbitalAvg` with respect to mean anomaly $\mathrm{d}M = (1 - e \cos u)\,\mathrm{d}u$ and the inverse-power eccentric-anomaly averages `Dynamics.keplerInvCosAvg` for $k \in \mathbb{N}$: $$I_k(e) = \frac{1}{2\pi} \int_0^{2\pi} (1 - e \cos u)^{-k}\,\mathrm{d}u.$$

**Main declarations**

- `Dynamics.keplerOrbitalAvg`, `Dynamics.keplerOrbitalAvg_def`, `Dynamics.keplerOrbitalAvg_zero_ecc`, `Dynamics.keplerOrbitalAvg_zero`, `Dynamics.keplerOrbitalAvg_const`, `Dynamics.keplerOrbitalAvg_neg`, `Dynamics.keplerOrbitalAvg_smul`, `Dynamics.keplerOrbitalAvg_const_mul`, `Dynamics.keplerOrbitalAvg_add`, `Dynamics.keplerOrbitalAvg_sub`, `Dynamics.keplerOrbitalAvg_cos`: Kepler mean-anomaly orbital averaging functional and its basic linearity properties.
- `Dynamics.keplerInvCosAvg`, `Dynamics.keplerInvCosAvg_def`, `Dynamics.keplerInvCosAvg_zero`, `Dynamics.keplerInvCosAvg_zero_ecc`, `Dynamics.keplerInvCosAvg_neg`, `Dynamics.keplerOrbitalAvg_inv_pow`, `Dynamics.keplerOrbitalAvg_cos_mul_inv`, `Dynamics.mul_keplerOrbitalAvg_cos_mul_inv_pow`, `Dynamics.keplerOrbitalAvg_cos_mul_inv_pow`: inverse-power cosine averages and reductions from orbital averages.
- `Dynamics.keplerInvCosAvg_one`, `Dynamics.keplerInvCosAvg_one_rpow`, `Dynamics.keplerInvCosAvg_recurrence`, `Dynamics.keplerInvCosAvg_one_le`, `Dynamics.keplerInvCosAvg_pos`, `Dynamics.continuousAt_keplerInvCosAvg`, `Dynamics.tendsto_keplerInvCosAvg_zero`: base evaluation, three-term recurrence, bounds, continuity, and circular limit.
- `Dynamics.keplerInvCosAvg_two` through `Dynamics.keplerInvCosAvg_nine` and their `_rpow` variants: explicit closed-form rational-in-square-root and fractional-power formulas.

**Sources**: [Arnold, Kozlov & Neishtadt 2006](https://doi.org/10.1007/978-3-540-48926-9), *Mathematical Aspects of Classical and Celestial Mechanics*; [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Moser 1970](https://doi.org/10.1002/cpa.3160230406), *Regularization of Kepler's problem and the averaging method on a manifold*; [Cordani 2003](https://doi.org/10.1007/978-3-0348-8051-0), *The Kepler Problem*; [Danby & Burkardt 1983](https://doi.org/10.1007/bf01686811), *The solution of Kepler's equation, I*


### Classical Keplerian Orbital Elements and Perifocal-to-Inertial Transformation

`PaperLib.Dynamics.Kepler.OrbitalElements` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/OrbitalElements.lean) · 37 public theorems · 12 definitions · 507 lines

Flags: 1 formalization caveat

Reusable paper-independent definitions and theorems for classical three-dimensional Keplerian orbital elements $(a, e, i, \Omega, \omega, \nu)$ and their transformation between the perifocal coordinate frame and the three-dimensional inertial reference frame.

**Main declarations**

- `Dynamics.OrbitalElements`: classical 6-parameter Keplerian orbital elements `(a, e, inc, raan, argPeriapsis, trueAnomaly)` in radians.
- `Dynamics.OrbitalElements.IsElliptical`: predicate $a > 0 \wedge 0 \le e < 1$.
- `Dynamics.OrbitalElements.IsCircular`, `Dynamics.OrbitalElements.IsNonEquatorial`: non-degeneracy predicates $e = 0$ and $\sin i \ne 0$.
- `Dynamics.OrbitalElements.semiLatusRectum`, `Dynamics.OrbitalElements.periapsisRadius`, `Dynamics.OrbitalElements.apoapsisRadius`, `Dynamics.OrbitalElements.radiusAtTrueAnomaly`: conic geometry quantities $p = a(1 - e^2)$, $r_p = a(1 - e)$, $r_a = a(1 + e)$, and $r(\nu) = p / (1 + e \cos \nu)$.
- `Dynamics.OrbitalElements.perifocalPos`, `Dynamics.OrbitalElements.perifocalVel`, `Dynamics.OrbitalElements.perifocalToInertialMatrix`, `Dynamics.OrbitalElements.toInertialPosVel`: perifocal state vectors and proper $Z$--$X$--$Z$ inertial frame transformation.
- `Dynamics.OrbitalElements.perifocalToInertialMatrix_mem_specialOrthogonalGroup`, `Dynamics.OrbitalElements.sqrt_dotProduct_inertialPos`, `Dynamics.OrbitalElements.specificEnergy_toInertialPosVel`, `Dynamics.OrbitalElements.specificAngMom_toInertialPosVel`, `Dynamics.OrbitalElements.circularEquatorialOrbit_witness`, `Dynamics.OrbitalElements.eccentricInclinedOrbit_witness`: orthogonality of the perifocal-to-inertial frame, exact conic radius identity, vis-viva specific mechanical energy $-\mu/(2a)$, specific angular momentum vector $\sqrt{\mu p}\,Q e_2$, and concrete non-degenerate witnesses.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Arnold, Kozlov & Neishtadt 2006](https://doi.org/10.1007/978-3-540-48926-9), *Mathematical Aspects of Classical and Celestial Mechanics*; [Cordani 2003](https://doi.org/10.1007/978-3-0348-8051-0), *The Kepler Problem*; [Rosengren & Scheeres 2014](https://doi.org/10.1007/s10569-013-9530-7), *On the Milankovitch orbital elements for perturbed Keplerian motion*


### Classical Coaxial Apsidal Orbital Transfers and Critical Radius Ratios

`PaperLib.Dynamics.Kepler.Transfers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Kepler/Transfers.lean) · 56 public theorems · 11 definitions · 1,290 lines

Classical impulsive transfer cost calculus for coaxial circular-to-circular Keplerian orbital transfers, developing the Hohmann two-impulse transfer, exterior bi-elliptic three-impulse transfers, bi-parabolic escape-return limits, Hoelker–Silber–Edelbaum critical radius ratios, and symmetric bi-elliptic plane-change excursions.

**Main declarations**

- `Dynamics.circularOrbitalSpeed`, `Dynamics.hohmannDeltaV`, `Dynamics.biEllipticDeltaV`, `Dynamics.biParabolicDeltaV`, `Dynamics.inclinationDeltaV`, `Dynamics.symmetricBiEllipticInclinationDeltaV`, `Dynamics.hohmannDeltaV_self`, `Dynamics.inclinationDeltaV_zero_right`, `Dynamics.hohmannDeltaV_eq_mul_unit`, `Dynamics.biEllipticDeltaV_eq_mul_unit`, `Dynamics.biParabolicDeltaV_eq_mul_unit`: classical circular orbital speed, Hohmann two-impulse transfer cost, exterior bi-elliptic three-impulse transfer cost, bi-parabolic limiting transfer cost, pure inclination-change impulse magnitude, and symmetric bi-elliptic inclination-change transfer cost, together with evaluation and scaling homogeneity identities.
- `Dynamics.biEllipticDeltaV_eq_hohmannDeltaV`, `Dynamics.tendsto_biEllipticDeltaV_atTop`: boundary reduction at $r_b = r_f$ and asymptotic convergence to the bi-parabolic limit as $r_b \to \infty$.
- `Dynamics.hasDerivAt_biEllipticDeltaV_unit`, `Dynamics.biEllipticSlopeQuad`, `Dynamics.biEllipticSlope_pos_iff`, `Dynamics.biEllipticSlope_eq_zero_iff`, `Dynamics.biEllipticSlope_neg_iff`: exact apoapsis-ratio derivative of the normalized bi-elliptic transfer cost and quadratic sign characterization.
- `Dynamics.hohmannBiParabolicRatio`, `Dynamics.hohmannBiParabolicRatio_spec`, `Dynamics.existsUnique_hohmannBiParabolicRatio`, `Dynamics.eq_hohmannBiParabolicRatio_of_unit_eq`, `Dynamics.biEllipticCriticalRatio`, `Dynamics.biEllipticCriticalRatio_spec`, `Dynamics.existsUnique_biEllipticCriticalRatio`, `Dynamics.eq_biEllipticCriticalRatio_of_cubic`, `Dynamics.hohmannDeltaV_lt_biParabolicDeltaV`, `Dynamics.biParabolicDeltaV_lt_hohmannDeltaV`, `Dynamics.hohmannDeltaV_lt_biEllipticDeltaV`, `Dynamics.exists_gt_forall_biEllipticDeltaV_lt_hohmannDeltaV`, `Dynamics.biEllipticDeltaV_lt_hohmannDeltaV`, `Dynamics.exists_gt_biEllipticDeltaV_eq_hohmannDeltaV`: Hoelker–Silber–Edelbaum critical radius ratios $\sigma_1 \in (11.938, 11.939)$ and $\sigma_2 \in (15.581, 15.582)$, their defining equations, rational enclosures, uniqueness on $(1, \infty)$, global/asymptotic Hohmann vs. bi-elliptic vs. bi-parabolic optimality regimes, and intermediate separatrix existence.
- `Dynamics.biParabolicDeltaV_lt_inclinationDeltaV`, `Dynamics.tendsto_symmetricBiEllipticInclinationDeltaV_atTop`, `Dynamics.exists_gt_forall_symmetricBiEllipticInclinationDeltaV_lt`, `Dynamics.exists_gt_forall_symmetricBiEllipticInclinationDeltaV_lt_pi`: equal-radius plane-change savings via large-apoapsis bi-elliptic excursions when $\sin(i / 2) > \sqrt{2} - 1$.

**Sources**: [Arnold, Kozlov & Neishtadt 2006](https://doi.org/10.1007/978-3-540-48926-9), *Mathematical Aspects of Classical and Celestial Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Miele, Ciarcià & Mathwig 2004](https://doi.org/10.1007/s10957-004-5147-z), *Reflections on the Hohmann Transfer*; [Carter & Humi 2021](https://doi.org/10.1007/s10957-021-01824-z), *Generalized Hohmann, Bi-Parabolic and Bi-Elliptic Planar Impulsive Transfer Using Transformed Variables*; [Zhang, Zhou & Mortari 2011](https://doi.org/10.1007/s10569-011-9349-z), *Optimal two-impulse rendezvous using constrained multiple-revolution Lambert solutions*


