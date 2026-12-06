# Piecewise Linear

Area `PaperLib.Dynamics.PiecewiseLinear` of DeepMind's PaperLib: 8 modules, 325 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 77 | Piecewise-Linear Scalar Maps, Zone Flow Gluing, and Canonical Affine Invariant Lines |
| `BoundaryBifurcation` | 10 | Hopf-Like Boundary Bifurcations for Planar Two-Zone Piecewise-Linear Focus-Focus Systems |
| `HopfLike` | 25 | Parametric Half-Return Curves for Two-Zone Piecewise-Linear Focus-Focus Systems |
| `Lienard` | 76 | Planar Two-Zone Piecewise-Linear Liénard Focus-Focus Systems |
| `LimitCycleStability` | 39 | Uniqueness, Opposite-Side Non-Existence, and Fixed Points of Planar Two-Zone Limit Cycles |
| `MasterStability` | 49 | Weighted Graph Laplacians, Kronecker Master Stability Reduction, and Network Spectra |
| `OrbitalStability` | 10 | Orbital Stability, Attraction, and Equilibrium Switch of Planar Two-Zone Limit Cycles |
| `Saltation` | 39 | Affine Propagators, Saltation Matrices, and Piecewise-Linear Floquet Theory |

### Piecewise-Linear Scalar Maps, Zone Flow Gluing, and Canonical Affine Invariant Lines

`PaperLib.Dynamics.PiecewiseLinear.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PiecewiseLinear/Basic.lean) · 77 public theorems · 10 definitions · 971 lines

Flags: 2 formalization caveats

This module develops the foundational analytic and dynamical building blocks for continuous piecewise-linear (PWL) differential systems on real Banach and Euclidean spaces:

1. **Two-zone and three-zone continuous scalar PWL functions** (`Dynamics.twoZoneLinear`, `Dynamics.threeZoneSlope`, `Dynamics.threeZoneIntercept`, `Dynamics.threeZoneLinear`), including switching-point matching, open-zone differentiability, convex weighted-mean bounds for origin-anchored central slopes, and sharp global Lipschitz constants across zones.
2. **Local-to-global zone flow agreement** (`Dynamics.eq_flowOfLipschitz_of_mem_zone`), showing that any curve remaining inside a spatial zone $Z \subseteq E$ on the undirected time interval $[\min(0, T), \max(0, T)]$ and solving a local vector field $w$ agreeing with a globally Lipschitz field $v$ on $Z$ coincides with the global Cauchy--Lipschitz orbit `TauCeti.flowOfLipschitz v hv`.
3. **Canonical one-dimensional affine invariant lines** (`Dynamics.affineInvariantLine`), together with closed-form integral curves and flow-invariance theorems in both the constant-drift kernel regime (`Dynamics.affineDriftCurve`) and the Prohens--Teruel--Vich slow-eigenvector regime (`Dynamics.affineEigenCurve`).
4. **Euclidean positive and negative witnesses** on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)` illustrating constant-drift slow rays, contracting slow-eigenvector rays, and failure of affine-line invariance when tangency is violated.

**Main declarations**

- `Dynamics.twoZoneLinear`: continuous two-zone scalar PWL map with switching point $c$ and value $y_0$, together with `Dynamics.continuous_twoZoneLinear`, `Dynamics.lipschitzWith_twoZoneLinear`, `Dynamics.lipschitzWith_twoZoneLinear_iff`, `Dynamics.hasDerivAt_twoZoneLinear_of_lt`, and `Dynamics.hasDerivAt_twoZoneLinear_of_gt`.
- `Dynamics.threeZoneSlope`, `Dynamics.threeZoneIntercept`, `Dynamics.threeZoneLinear`: continuous three-zone scalar PWL map on $(-\infty, \rho] \cup [\rho, \mu] \cup [\mu, \infty)$ ($\rho < \mu$), together with `Dynamics.continuous_threeZoneLinear`, `Dynamics.lipschitzWith_threeZoneLinear`, and the origin-anchored specializations `Dynamics.threeZoneSlope_origin`, `Dynamics.threeZoneIntercept_origin`, `Dynamics.neg_lt_threeZoneSlope_origin`, `Dynamics.threeZoneSlope_origin_lt`, and `Dynamics.threeZoneSlope_origin_centered`.
- `Dynamics.eq_flowOfLipschitz_of_mem_zone`, `Dynamics.eq_flowOfLipschitz_of_hasDerivAt_of_mem_zone`: zone-wise local-to-global agreement with `TauCeti.flowOfLipschitz`.
- `Dynamics.affineInvariantLine`, `Dynamics.affineDriftCurve`, `Dynamics.affineEigenCurve`: canonical affine lines and closed-form trajectories with `Dynamics.flowOfLipschitz_eq_affineDriftCurve`, `Dynamics.flowOfLipschitz_eq_affineEigenCurve`, and `Dynamics.tendsto_affineEigenCurve_atTop`.
- `Dynamics.pwlDriftWitnessVec`, `Dynamics.pwlEigenWitnessVec`, `Dynamics.planarRotationVec`: concrete Euclidean witnesses in $\mathbb{R}^3$ and $\mathbb{R}^2$.

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Johansson 2002](https://doi.org/10.1007/3-540-36801-9), *Piecewise Linear Control Systems*; [Freire, Ponce, Rodrigo & Torres 1998](https://doi.org/10.1142/s0218127498001728), *Bifurcation Sets of Continuous Piecewise Linear Systems with Two Zones*


### Hopf-Like Boundary Bifurcations for Planar Two-Zone Piecewise-Linear Focus-Focus Systems

`PaperLib.Dynamics.PiecewiseLinear.BoundaryBifurcation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PiecewiseLinear/BoundaryBifurcation.lean) · 10 public theorems · 2 definitions · 678 lines

This module establishes asymptotic exit-curve bounds and the supercritical and subcritical Hopf-like limit-cycle bifurcation theorems (together with linear amplitude scaling in $|z_0|$) for planar continuous two-zone piecewise-linear Liénard systems $\dot{x} = f(x) - y$, $\dot{y} = x - z_0$ on `EuclideanSpace ℝ (Fin 2)` in the opposite-stability focus-focus regime $-2 < t_L < 0 < t_R < 2$.

**Main declarations**

- `Dynamics.hopfLikeLeftExit_le_exp_mul_add`, `Dynamics.half_lt_hopfLikeRightExit`, `Dynamics.hopfLikeRightExit_le_of_near_pi`: affine upper and lower bounds on the left and right half-return exit curves `hopfLikeLeftExit` and `hopfLikeRightExit`.
- `Dynamics.exists_periodicTrajectory_planarTwoZoneFlow_one_of_add_neg`: supercritical Hopf-like limit-cycle existence at $z_0 = 1$ when $-2 < t_L < 0 < t_R < 2$ and $t_L + t_R < 0$.
- `Dynamics.periodicTrajectoryPlanarTwoZoneFlowSmul`, `Dynamics.periodicTrajectoryPlanarTwoZoneFlowReflect`, `Dynamics.exists_periodicTrajectory_planarTwoZoneFlow_of_pos_of_add_neg`, `Dynamics.exists_periodicTrajectory_planarTwoZoneFlow_of_neg_of_add_pos`: positive-homogeneity scaling and reflection-time-reversal transport of periodic trajectories (yielding linear radius scaling with $|z_0|$ and constant period), and supercritical ($z_0 > 0$, $t_L + t_R < 0$) and subcritical ($z_0 < 0$, $t_L + t_R > 0$) Hopf-like limit-cycle bifurcation theorems.

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Freire, Ponce, Rodrigo & Torres 1998](https://doi.org/10.1142/s0218127498001728), *Bifurcation Sets of Continuous Piecewise Linear Systems with Two Zones*


### Parametric Half-Return Curves for Two-Zone Piecewise-Linear Focus-Focus Systems

`PaperLib.Dynamics.PiecewiseLinear.HopfLike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PiecewiseLinear/HopfLike.lean) · 25 public theorems · 4 definitions · 1,370 lines

Flags: 4 formalization caveats

This module develops the parametric half-return curves at switching offset $z_0 = 1$ for planar continuous two-zone piecewise-linear Liénard systems $\dot{x} = f(x) - y$, $\dot{y} = x - z_0$ on `EuclideanSpace ℝ (Fin 2)` in the opposite-stability focus-focus regime $-2 < t_L < 0 < t_R < 2$.

**Main declarations**

- `Dynamics.hopfLikeLeftEntry`, `Dynamics.hopfLikeLeftExit`: parametric entry height and exit depth on $\{x = 0\}$ at $z_0 = 1$ as functions of the left-zone transit time $s \in (0, \pi / \xi_L)$.
- `Dynamics.hopfLikeRightEntry`, `Dynamics.hopfLikeRightExit`: parametric entry depth and exit height on $\{x = 0\}$ at $z_0 = 1$ as functions of the right-zone transit time $\tau \in (\pi / \xi_R, 2\pi / \xi_R)$, together with reflection identities `Dynamics.hopfLikeRightEntry_eq_neg_hopfLikeLeftEntry` and `Dynamics.hopfLikeRightExit_eq_neg_hopfLikeLeftExit`.
- `Dynamics.hopfLikeLeftEntry_pos`, `Dynamics.hopfLikeLeftExit_pos`, `Dynamics.planarFocusSol_one_hopfLikeLeftEntry_ofLp_zero_neg`, `Dynamics.planarTwoZoneFlow_one_half_return_left`: positivity, strict left-half-plane confinement on $(0, s)$, and exact left half-return formula at $z_0 = 1$.
- `Dynamics.hopfLikeRightExit_pos`, `Dynamics.planarFocusSol_one_hopfLikeRightEntry_ofLp_zero_pos`, `Dynamics.planarTwoZoneFlow_one_half_return_right`: positivity, strict right-half-plane confinement on $(0, \tau)$, and exact right half-return formula at $z_0 = 1$.
- `Dynamics.continuousOn_hopfLikeLeftEntry`, `Dynamics.continuousOn_hopfLikeLeftExit`, `Dynamics.continuousOn_hopfLikeRightEntry`, `Dynamics.continuousOn_hopfLikeRightExit`, `Dynamics.tendsto_hopfLikeLeftEntry_nhdsGT_zero`, `Dynamics.tendsto_hopfLikeLeftEntry_nhdsLT_pi`, `Dynamics.tendsto_hopfLikeLeftExit_nhdsLT_pi`, `Dynamics.tendsto_hopfLikeRightEntry_nhdsGT_pi`, `Dynamics.tendsto_hopfLikeRightEntry_nhdsLT_two_pi`, `Dynamics.hasDerivAt_hopfLikeRightEntry`, `Dynamics.strictAntiOn_hopfLikeRightEntry_Icc`, `Dynamics.exists_hopfLikeRightEntry_eq`: continuity, boundary limits, derivative, strict anti-monotonicity, and surjectivity of `hopfLikeRightEntry tR` onto $\mathbb{R}$.

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Freire, Ponce, Rodrigo & Torres 1998](https://doi.org/10.1142/s0218127498001728), *Bifurcation Sets of Continuous Piecewise Linear Systems with Two Zones*


### Planar Two-Zone Piecewise-Linear Liénard Focus-Focus Systems

`PaperLib.Dynamics.PiecewiseLinear.Lienard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PiecewiseLinear/Lienard.lean) · 76 public theorems · 9 definitions · 1,112 lines

Flags: 1 formalization caveat

This module develops the global flow, scaling and reflection symmetries, explicit affine focus spirals, Poincaré return map, and center-focus dichotomy for planar continuous two-zone piecewise-linear Liénard systems $\dot{x} = f(x) - y$, $\dot{y} = x - z_0$ on `EuclideanSpace ℝ (Fin 2)` with slope $f(x) = t_L x$ for $x \le 0$ and $f(x) = t_R x$ for $x > 0$.

**Main declarations**

- `Dynamics.planarTwoZoneSlope`, `Dynamics.planarTwoZoneField`, `Dynamics.lipschitzWith_planarTwoZoneField`, `Dynamics.planarTwoZoneFlow`, `Dynamics.planarTwoZoneEq`, `Dynamics.planarTwoZoneField_eq_zero_iff`, `Dynamics.forall_planarTwoZoneFlow_eq_self_iff`: two-zone slope, Liénard vector field, global Lipschitz flow, and unique equilibrium characterization.
- `Dynamics.focusFreq`, `Dynamics.weightedTrace`, `Dynamics.strictMonoOn_weightedTrace`, `Dynamics.add_neg_iff_weightedTrace_add_neg`, `Dynamics.add_eq_zero_iff_weightedTrace_add_eq_zero`, `Dynamics.add_pos_iff_weightedTrace_add_pos`: focus frequency $\sqrt{4 - s^2}/2$, weighted trace $s / \sqrt{4 - s^2}$, and strict monotonicity on $(-2, 2)$.
- `Dynamics.planarTwoZoneFlow_smul_of_nonneg`, `Dynamics.planarTwoZoneFlow_smul`, `Dynamics.planarReflectX`, `Dynamics.planarTwoZoneFlow_neg_planarReflectX`: nonnegative scaling equivariance and reflection-time-reversal conjugacy.
- `Dynamics.planarFocusSol`, `Dynamics.hasDerivAt_planarFocusSol`, `Dynamics.focusQuadForm`, `Dynamics.focusQuadForm_planarFocusSol`, `Dynamics.planarTwoZoneFlow_eq_planarFocusSol_left_of_sol_mem`, `Dynamics.planarTwoZoneFlow_eq_planarFocusSol_left_of_flow_mem`, `Dynamics.planarTwoZoneFlow_eq_planarFocusSol_right_of_sol_mem`, `Dynamics.planarTwoZoneFlow_eq_planarFocusSol_right_of_flow_mem`, `Dynamics.exists_neg_pos_of_periodicTrajectory_planarTwoZoneFlow_of_ne_zero`, `Dynamics.exists_neg_pos_of_periodicTrajectory_planarTwoZoneFlow`: explicit affine focus spirals, quadratic focus form, half-plane flow agreement, and absence of single-zone periodic trajectories for nonzero focus traces $|t_L|, |t_R| < 2$.
- `Dynamics.planarTwoZoneFlow_zero_half_return_left`, `Dynamics.planarTwoZoneFlow_zero_half_return_right`, `Dynamics.planarTwoZoneFlow_zero_full_return`, `Dynamics.planarTwoZoneFlow_zero_center_of_add_eq_zero`, `Dynamics.isEmpty_closedOrbit_planarTwoZoneFlow_zero_of_add_neg`, `Dynamics.tendsto_planarTwoZoneFlow_zero_nsmul_of_add_neg`, `Dynamics.isEmpty_closedOrbit_planarTwoZoneFlow_zero_of_add_pos`: exact half-return and full return maps and center-focus dichotomy at $z_0 = 0$.

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Freire, Ponce, Rodrigo & Torres 1998](https://doi.org/10.1142/s0218127498001728), *Bifurcation Sets of Continuous Piecewise Linear Systems with Two Zones*


### Uniqueness, Opposite-Side Non-Existence, and Fixed Points of Planar Two-Zone Limit Cycles

`PaperLib.Dynamics.PiecewiseLinear.LimitCycleStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PiecewiseLinear/LimitCycleStability.lean) · 39 public theorems · 5 definitions · 1,478 lines

Flags: 2 formalization caveats

This module extends `PaperLib.Dynamics.PiecewiseLinear.BoundaryBifurcation` to establish the global Poincaré-map and periodic-orbit properties of the planar continuous two-zone piecewise-linear Liénard system $\dot{x} = f_{t_L, t_R}(x) - y$, $\dot{y} = x - z_0$ on `EuclideanSpace ℝ (Fin 2)` in the opposite-stability focus-focus regime $-2 < t_L < 0 < t_R < 2$:

1. **Exact return-curve derivatives and Cauchy mean-value identity**: exact formulas for the derivatives of `hopfLikeLeftEntry`, `hopfLikeLeftExit`, and `hopfLikeRightExit`, global strict monotonicity/anti-monotonicity of the half-return curves, well-defined Poincaré map `hopfLikePoincare` at `z₀ = 1`, and the Cauchy mean-value ratio $\frac{P(y_2)^2 - P(y_1)^2}{y_2^2 - y_1^2} = \mathrm{e}^{t_L c_L + t_R c_R}$ showing strict concavity of $y^2 \mapsto P(y)^2$.
2. **Fixed-point uniqueness, opposite-side non-existence, and limit-cycle uniqueness**: strict expansion $y < P(y)$ when $t_L + t_R > 0$, a unique positive fixed point of `hopfLikePoincare` when $t_L + t_R < 0$, empty `Flow.ClosedOrbit` on the non-bifurcating side ($z_0 \le 0$ when $t_L + t_R < 0$, and $z_0 \ge 0$ when $t_L + t_R > 0$), unique closed-orbit support (`c₁.support = c₂.support`), and `Subsingleton { c : Flow.ClosedOrbit ... // c.IsPrimitive }` on the bifurcating side.

**Public declarations** (extracted from source; the module docstring lists none)

`hasDerivAt_hopfLikeLeftEntry`, `hasDerivAt_hopfLikeLeftExit`, `hasDerivAt_hopfLikeRightExit`, `strictMonoOn_hopfLikeLeftEntry`, `strictMonoOn_hopfLikeLeftExit`, `strictAntiOn_hopfLikeRightEntry`, `strictAntiOn_hopfLikeRightExit_of_entry_nonneg`, `exists_unique_hopfLikeLeftEntry_eq`, `exists_unique_hopfLikeRightEntry_eq`, `hopfLikeLeftTime`, `hopfLikeRightTime`, `hopfLikePoincare`, `hopfLikePoincare_def`, `hopfLikeLeftTime_spec`, `hopfLikeLeftEntry_hopfLikeLeftTime`, `hopfLikeLeftTime_of_nonpos`, `hopfLikeLeftTime_eq_of_eq`, `hopfLikeLeftTime_hopfLikeLeftEntry`, `hopfLikeLeftTime_strictMono`, `hopfLikeRightTime_of_nonpos`, `hopfLikeRightTime_spec`, `hopfLikeRightTime_strictAnti`, `planarTwoZoneFlow_one_full_return`, `half_lt_hopfLikePoincare`, `strictMonoOn_hopfLikePoincare`, `continuousOn_hopfLikeLeftTime`, `continuousOn_hopfLikeRightTime`, `continuousOn_hopfLikePoincare`, `hopfLikePoincare_sq_sub_sq`, `hopfLikePoincare_secant_strictAnti`, `lt_hopfLikePoincare_of_add_pos`, `existsUnique_hopfLikePoincare_fixedPoint_of_add_neg`, `periodicTrajectory_planarTwoZoneFlow_one_crosses_pos_y_axis`, `isEmpty_closedOrbit_planarTwoZoneFlow_of_nonpos_of_add_neg`, `isEmpty_closedOrbit_planarTwoZoneFlow_of_nonneg_of_add_pos`, `periodicTrajectory_planarTwoZoneFlow_one_crosses_fixedPoint`, `closedOrbit_support_eq_of_pos_of_add_neg`, `closedOrbit_minimalPeriod_eq_of_pos_of_add_neg`, `subsingleton_isPrimitive_closedOrbit_planarTwoZoneFlow_of_pos_of_add_neg`, `closedOrbit_support_eq_of_neg_of_add_pos` …

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Freire, Ponce, Rodrigo & Torres 1998](https://doi.org/10.1142/s0218127498001728), *Bifurcation Sets of Continuous Piecewise Linear Systems with Two Zones*


### Weighted Graph Laplacians, Kronecker Master Stability Reduction, and Network Spectra

`PaperLib.Dynamics.PiecewiseLinear.MasterStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PiecewiseLinear/MasterStability.lean) · 49 public theorems · 6 definitions · 846 lines

Flags: 2 formalization caveats

This module develops the linear-algebraic and spectral foundations for synchronization and master stability function (MSF) analysis of coupled dynamical systems, including piecewise-linear (PWL) oscillator networks with saltation operators, building directly on canonical `Matrix.outLaplacian`, `Matrix.blockDiagLeft`, and `Matrix.rowCirculant`:

1. **Out-Laplacian extensions and synchronization invariance**: row-sum vanishing (`Matrix.sum_outLaplacian_row`), additivity (`Matrix.outLaplacian_add`), homogeneity (`Matrix.outLaplacian_smul`), permutation-matrix equivariance (`Matrix.permMatrix_commute_iff`, `Matrix.outLaplacian_commute_permMatrix`), and diffusive / constant row-sum / balanced coupling laws (`Dynamics.sum_outLaplacian_smul_const`, `Dynamics.sum_coupling_const_rowSum`, `Dynamics.sum_coupling_balanced`).
2. **Block-diagonal extensions and Kronecker MSF monodromy**: equivalence of `Matrix.blockDiagLeft` with `Matrix.blockDiagonal`, injectivity, subtraction, powers, vector action, determinant factorization (`Matrix.det_blockDiagLeft`), exponential decoupling (`Matrix.exp_blockDiagLeft`), Kronecker similarity transformations for variational and saltation operators, cluster-synchrony block similarity, and `M`-stage PWL network monodromy decoupling (`Dynamics.msfMonodromy`, `Dynamics.msf_monodromy_blockDiag`, `Dynamics.det_msf_network_monodromy`).
3. **Canonical coupling spectra**: exact eigenvectors and eigenvalues of the global (all-to-all), star, and row-circulant coupling matrices and their out-Laplacians, linking `Dynamics.circulantEigval` to `Matrix.circulantPoly`, including reality and conjugate-index symmetry for symmetric circulant profiles.
4. **Concrete non-vacuity and sharpness witnesses**: explicit `N = 2` and `N = 3` verifications of global, star, and circulant spectra and Kronecker MSF decoupling.

**Main declarations**

- `Matrix.sum_outLaplacian_row`, `Matrix.outLaplacian_add`, `Matrix.outLaplacian_smul`, `Matrix.permMatrix_commute_iff`, `Matrix.outLaplacian_commute_permMatrix`, `Dynamics.sum_outLaplacian_smul_const`, `Dynamics.sum_coupling_const_rowSum`, `Dynamics.sum_coupling_balanced`
- `Matrix.blockDiagLeft_eq_reindex_blockDiagonal`, `Matrix.blockDiagLeft_injective`, `Matrix.blockDiagLeft_sub`, `Matrix.blockDiagLeft_pow`, `Matrix.blockDiagLeft_mulVec`, `Matrix.det_blockDiagLeft`, `Matrix.exp_blockDiagLeft`
- `Dynamics.kronecker_variational_conj`, `Dynamics.kronecker_variational_diagonal_eq`, `Dynamics.kronecker_saltation_conj`, `Dynamics.cluster_variational_conj`, `Dynamics.cluster_saltation_conj`, `Dynamics.msfMonodromy`, `Dynamics.msf_monodromy_blockDiag`, `Dynamics.det_msf_network_monodromy`
- `Dynamics.globalCouplingMatrix`, `Dynamics.starCouplingMatrix`, `Dynamics.circulantRoot`, `Dynamics.circulantEigvec`, `Dynamics.circulantEigval`, `Dynamics.circulantEigval_eq_aeval_circulantPoly`, `Dynamics.outLaplacian_globalCouplingMatrix_mulVec_of_sum_eq_zero`, `Dynamics.outLaplacian_starCouplingMatrix_mulVec_alt`, `Dynamics.rowCirculant_mulVec_circulantEigvec`, `Dynamics.circulantEigval_real_of_symm`

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Pecora & Carroll 1999](https://doi.org/10.1142/s0218127499001814), *Master stability functions for synchronized coupled systems*


### Orbital Stability, Attraction, and Equilibrium Switch of Planar Two-Zone Limit Cycles

`PaperLib.Dynamics.PiecewiseLinear.OrbitalStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PiecewiseLinear/OrbitalStability.lean) · 10 public theorems · 0 definitions · 1,390 lines

This module extends `PaperLib.Dynamics.PiecewiseLinear.LimitCycleStability` to establish stability, asymptotic attraction, and instability for both equilibria and limit cycles of the planar continuous two-zone piecewise-linear Liénard flow `Dynamics.planarTwoZoneFlow tL tR z₀` in the focus-focus regime `-2 < tL < 0 < tR < 2`:

1. **Global Lipschitz stability and `z₀ = 0` dichotomy**: Lipschitz growth bound `dist (φ t u) (φ t v) ≤ exp ((max |tL| |tR| + 2) * |t|) * dist u v`, global asymptotic and Lyapunov stability of the origin at `z₀ = 0` when `tL + tR < 0`, and global norm blow-up / repulsion for every nonzero state when `0 < tL + tR`.
2. **Equilibrium stability switch for `z₀ ≠ 0`**: quadratic bounds for `Dynamics.focusQuadForm` proving Lyapunov stability, local asymptotic attraction (`stable_planarTwoZoneEq_of_neg`), and local exponential decay (`expAttracting_planarTwoZoneEq_of_neg`) to `planarTwoZoneEq tL tR z₀` for all `z₀ < 0`, and Lyapunov instability (escape from `ball eq (z₀ / 2)`) for all `0 < z₀`.
3. **Unique primitive closed orbits and orbital stability / instability**: existence and uniqueness of primitive closed orbits (`Flow.ClosedOrbit.IsPrimitive`), orbital Lyapunov stability and orbital asymptotic attraction on the bifurcating side (`tL + tR < 0, 0 < z₀`), and orbital instability with unbounded outer escape on the subcritical bifurcating side (`0 < tL + tR`, `z₀ < 0`).

**Public declarations** (extracted from source; the module docstring lists none)

`dist_planarTwoZoneFlow_le`, `tendsto_planarTwoZoneFlow_zero_of_add_neg`, `tendsto_norm_planarTwoZoneFlow_zero_of_add_pos`, `focusQuadForm_bounds`, `stable_planarTwoZoneEq_of_neg`, `unstable_planarTwoZoneEq_of_pos`, `existsUnique_primitive_closedOrbit_planarTwoZoneFlow_of_pos_of_add_neg`, `existsUnique_primitive_closedOrbit_planarTwoZoneFlow_of_neg_of_add_pos`, `orbitalAsympStable_closedOrbit_planarTwoZoneFlow_of_pos_of_add_neg`, `orbitalUnstable_closedOrbit_planarTwoZoneFlow_of_neg_of_add_pos`

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Freire, Ponce, Rodrigo & Torres 1998](https://doi.org/10.1142/s0218127498001728), *Bifurcation Sets of Continuous Piecewise Linear Systems with Two Zones*


### Affine Propagators, Saltation Matrices, and Piecewise-Linear Floquet Theory

`PaperLib.Dynamics.PiecewiseLinear.Saltation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PiecewiseLinear/Saltation.lean) · 39 public theorems · 6 definitions · 672 lines

Flags: 2 formalization caveats

This module develops the general analytical and algebraic foundations of piecewise-linear (PWL) and hybrid dynamical systems across codimension-one switching manifolds:

1. **Affine linear propagator (`Dynamics.affineIntegral`, `Dynamics.affineFlow`)**: interval integral propagator $K(t; A) = \int_0^t \mathrm{e}^{s A} \,\mathrm{d}s$ and affine flow $x(t; A, b, x_0) = \mathrm{e}^{t A} x_0 + K(t; A) b$, commuting identities $A K(t; A) = K(t; A) A = \mathrm{e}^{t A} - I$, explicit inverse formula for nonsingular $A$, global differentiability, ODE uniqueness, and semigroup law.
2. **Saltation matrices and adjoint jump laws (`Dynamics.saltationMatrix`)**: the rank-one corrected variational jump operator $S(D\mathcal{J}, f^-, f^+, \nabla h) = D\mathcal{J} + (\nabla h \cdot f^-)^{-1} (f^+ - D\mathcal{J} f^-) (\nabla h)^{\top}$, velocity mapping $S f^- = f^+$, tangent-space action, continuous-crossing identity, exact determinant formula via the matrix determinant lemma, planar coordinate specializations, and adjoint inner-product jump conservation for iPRC/iIRC covectors.
3. **Piecewise-linear monodromy and planar Floquet exponents (`Dynamics.pwlMonodromy`, `Dynamics.pwlAdjointMonodromy`)**: $M$-stage state and adjoint monodromy products, exact monodromy determinant $\det(\Psi) = (\prod_i \det S_i) \exp(\sum_i T_i \mathrm{tr}\, A_i)$, planar nontrivial Floquet exponent formula with saltation log-determinant corrections, and the adjoint inverse-transpose identity $\Psi_{\mathrm{adj}} = (\Psi^{\top})^{-1}$.

**Main declarations**

- `Dynamics.affineIntegral`, `Dynamics.affineFlow`, `Dynamics.affineFlow_eq_add_integral`, `Dynamics.mul_affineIntegral_eq_exp_sub_one`, `Dynamics.affineIntegral_mul_eq_exp_sub_one`, `Dynamics.affineIntegral_eq_inv_mul_exp_sub_one`, `Dynamics.hasDerivAt_affineIntegral`, `Dynamics.hasDerivAt_affineFlow`, `Dynamics.eq_affineFlow_of_hasDerivAt`, `Dynamics.affineFlow_add`
- `Dynamics.saltationMatrix`, `Dynamics.saltationMatrix_mulVec`, `Dynamics.saltationMatrix_mulVec_pre`, `Dynamics.saltationMatrix_one_of_eq`, `Dynamics.saltationMatrix_mulVec_of_dotProduct_eq_zero`, `Dynamics.det_saltationMatrix_one`, `Dynamics.det_saltationMatrix`, `Dynamics.saltationMatrix_finTwo_fst`, `Dynamics.saltationMatrix_finTwo_snd`, `Dynamics.isUnit_det_saltationMatrix_one`, `Dynamics.isUnit_det_saltationMatrix`, `Dynamics.dotProduct_inv_transpose_mulVec_saltationMatrix`, `Dynamics.dotProduct_saltationMatrix_inv_transpose_mulVec_post`
- `Dynamics.pwlMonodromy`, `Dynamics.pwlAdjointMonodromy`, `Dynamics.pwlMonodromy_zero`, `Dynamics.pwlMonodromy_succ`, `Dynamics.pwlMonodromy_two`, `Dynamics.det_pwlMonodromy`, `Dynamics.planar_floquetExponent_eq`, `Dynamics.planar_floquetExponent_eq_of_charpoly`, `Dynamics.planar_floquetExponent_smooth_eq`, `Dynamics.pwlAdjointMonodromy_eq_inv_transpose`
- `Dynamics.exists_finTwo_saltationMatrix_det_ne_one`, `Dynamics.exists_finTwo_saltationMatrix_grazing_failure`, `Dynamics.exists_finTwo_pwlMonodromy_floquetExponent`

**Sources**: [di Bernardo, Budd, Champneys & Kowalczyk 2007](https://doi.org/10.1007/978-1-84628-708-4), *Piecewise-smooth Dynamical Systems: Theory and Applications*; [Johansson 2002](https://doi.org/10.1007/3-540-36801-9), *Piecewise Linear Control Systems*


