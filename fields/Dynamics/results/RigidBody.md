# Rigid Body

Area `PaperLib.Dynamics.RigidBody` of DeepMind's PaperLib: 10 modules, 595 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CayleyRetraction` | 34 | $\mathrm{SO}(3)$ Cayley Retraction and Implicit-Midpoint Coadjoint Mechanics |
| `ContinuousInertia` | 50 | Continuous Rigid-Body Inertia, Steiner Parallel-Axis Theorem, and Solid Ball Moments |
| `EulerAngles` | 54 | Euler Angles on $\mathrm{SO}(3)$ and Rigid-Body Kinematics |
| `EulerEquations` | 89 | Euler's Rigid-Body Equations, First Integrals, Closed-Form Integration, and Mode Independence |
| `EulerHaar` | 39 | Z-Y-Z Euler Angles and Haar Measure Uniformity on $\mathbb{S}^2$ and $\mathrm{SO}(3)$ |
| `FrameMotion` | 69 | Moving-Frame Kinematics on $\mathrm{SO}(3)$ and Relative Equilibria |
| `InertiaTensor` | 71 | Inertia Tensor and Principal Axes in $\mathrm{SO}(3)$ |
| `Rodrigues` | 63 | Rescaled Rodrigues Formula, Cayley Chart, and Exponential Coordinates on $\mathrm{SO}(3)$ |
| `TetrahedralInertia` | 101 | Tetrahedral Inertia Tensors, Affine Simplex Integrals, and Closed-Surface Origin Invariance |
| `VoxelInertia` | 25 | Cubic Voxel-Grid Discretization and $O(1/N)$ Convergence of Rigid-Body Inertia |

### $\mathrm{SO}(3)$ Cayley Retraction and Implicit-Midpoint Coadjoint Mechanics

`PaperLib.Dynamics.RigidBody.CayleyRetraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/CayleyRetraction.lean) · 34 public theorems · 8 definitions · 806 lines

Algebraic and differential theory of the Cayley retraction $\mathrm{cay} : \mathfrak{so}(3) \to \mathrm{SO}(3)$ (identified with $\mathbb{R}^3$ via the cross-product hat map) and comparison of its exact coadjoint-orbit norm conservation against explicit forward-Euler drift under standard Lean axioms:

1. **Rational Cayley map on $\mathrm{SO}(3)$**: `Dynamics.cayleySigma`, `Dynamics.so3Cayley`, `Dynamics.one_sub_hat_mul_so3Cayley`, `Dynamics.so3Cayley_eq_inv_mul_add`, `Dynamics.transpose_so3Cayley`, `Dynamics.so3Cayley_neg_mul_self`, `Dynamics.so3Cayley_mul_neg_self`, `Dynamics.det_so3Cayley`, `Dynamics.so3Cayley_mem_so3`, `Dynamics.isSymmetricRetractionOn_so3Cayley`, and `Dynamics.isMatrixRetractionOn_so3Cayley`.
2. **Closed-form inverse Cayley map and right-trivialized differential $\mathrm{dcay}_x$**: `Dynamics.so3CayleyInv`, `Dynamics.so3CayleyInv_so3Cayley`, `Dynamics.so3DCay`, `Dynamics.hasMatrixRightTrivDiffOn_so3Cayley`, `Dynamics.so3DCayInv`, `Dynamics.so3DCayInv_so3DCay`, `Dynamics.so3DCay_so3DCayInv`, and `Dynamics.so3DCayLinearEquiv`.
3. **Cayley implicit-midpoint coadjoint conservation vs. forward-Euler drift**: `Dynamics.cayleyCoadjointStep`, `Dynamics.cayleyCoadjointStep_implicit_midpoint`, `Dynamics.cayleyCoadjointStep_dotProduct_self`, `Dynamics.cayleyCoadjointStep_witness`, `Dynamics.forwardEulerCoadjointStep`, `Dynamics.forwardEulerCoadjointStep_dotProduct_self`, and `Dynamics.forwardEulerCoadjointStep_drift_witness`.

**Main declarations**

- `Dynamics.cayleySigma`, `Dynamics.cayleySigma_pos`, `Dynamics.cayleySigma_mul_one_add`
- `Dynamics.so3Cayley`, `Dynamics.one_sub_hat_mul_so3Cayley`, `Dynamics.so3Cayley_eq_inv_mul_add`, `Dynamics.transpose_so3Cayley`, `Dynamics.so3Cayley_neg_mul_self`, `Dynamics.so3Cayley_mul_neg_self`, `Dynamics.det_so3Cayley`, `Dynamics.so3Cayley_mem_so3`
- `Dynamics.isSymmetricRetractionOn_so3Cayley`, `Dynamics.isMatrixRetractionOn_so3Cayley`
- `Dynamics.so3CayleyInv`, `Dynamics.so3CayleyInv_so3Cayley`
- `Dynamics.so3DCay`, `Dynamics.hasMatrixRightTrivDiffOn_so3Cayley`, `Dynamics.so3DCayInv`, `Dynamics.so3DCayInv_so3DCay`, `Dynamics.so3DCay_so3DCayInv`, `Dynamics.so3DCayLinearEquiv`
- `Dynamics.cayleyCoadjointStep`, `Dynamics.cayleyCoadjointStep_implicit_midpoint`, `Dynamics.cayleyCoadjointStep_dotProduct_self`, `Dynamics.cayleyCoadjointStep_witness`
- `Dynamics.forwardEulerCoadjointStep`, `Dynamics.forwardEulerCoadjointStep_dotProduct_self`, `Dynamics.forwardEulerCoadjointStep_drift_witness`

**Sources**: [Hairer, Lubich & Wanner 2009](https://doi.org/10.1007/3-540-30666-8), *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations*; Gallier 2011, *Notes on Differential Geometry and Lie Groups*; [Diele, Lopez & Peluso 1998](https://doi.org/10.1023/a:1018908700358), *The Cayley transform in the numerical solution of unitary differential systems*; [Bou-Rabee & Marsden 2007](https://doi.org/10.7907/0ec4-2042.), *Hamilton-Pontryagin Integrators on Lie Groups*


### Continuous Rigid-Body Inertia, Steiner Parallel-Axis Theorem, and Solid Ball Moments

`PaperLib.Dynamics.RigidBody.ContinuousInertia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/ContinuousInertia.lean) · 50 public theorems · 7 definitions · 961 lines

Flags: 1 formalization caveat

Domain-agnostic continuous rigid-body mass, center-of-mass, and inertia-tensor theory on $\mathbb{R}^3$ (`EuclideanSpace ℝ (Fin 3)`), bridged with particle-system `Dynamics.inertiaTensor`:

1. **Continuous moments on measurable sets**: `Dynamics.setMass`, `Dynamics.setFirstMoment`, `Dynamics.setCOM`, `Dynamics.pointInertiaMatrix`, `Dynamics.setInertiaTensorAbout`, and `Dynamics.setInertiaTensor`, including symmetry, positive semidefiniteness, translation invariance, the continuous Steiner parallel-axis theorem, finite null-disjoint partition additivity, and the discrete composite Steiner parallel-axis theorem.
2. **Exact solid ball moments**: `Dynamics.ballMass`, exact mass, center of mass, central inertia tensor $\frac{2}{5} M r^2 I_3$, and off-center inertia tensor on open and closed balls, reusing `TauCeti.Probability.uniformBallMeasure`, `TauCeti.covMatrix`, and Mathlib's 3-dimensional ball volume.
3. **Nontrivial witnesses**: `Dynamics.witness_unitBall_inertia` and `Dynamics.witness_offCenterBall_steiner`.

**Main declarations**

- **Continuous moments & Steiner**: `Dynamics.setMass`, `Dynamics.setMass_def`, `Dynamics.setMass_empty`, `Dynamics.setMass_nonneg`, `Dynamics.setMass_iUnion`, `Dynamics.setFirstMoment`, `Dynamics.setFirstMoment_def`, `Dynamics.setFirstMoment_empty`, `Dynamics.setFirstMoment_apply`, `Dynamics.setFirstMoment_iUnion`, `Dynamics.setCOM`, `Dynamics.setCOM_def`, `Dynamics.setMass_smul_setCOM`, `Dynamics.setCOM_eq_inv_mass_smul_firstMoment`, `Dynamics.pointInertiaMatrix`, `Dynamics.pointInertiaMatrix_def`, `Dynamics.pointInertiaMatrix_apply`, `Dynamics.pointInertiaMatrix_eq_inertiaTensor`, `Dynamics.pointInertiaMatrix_zero_mass`, `Dynamics.pointInertiaMatrix_zero_pos`, `Dynamics.pointInertiaMatrix_transpose`, `Dynamics.pointInertiaMatrix_posSemidef`, `Dynamics.setInertiaTensorAbout`, `Dynamics.setInertiaTensorAbout_def`, `Dynamics.setInertiaTensorAbout_apply`, `Dynamics.setInertiaTensor`, `Dynamics.setInertiaTensor_def`, `Dynamics.setInertiaTensor_apply`, `Dynamics.setInertiaTensorAbout_empty`, `Dynamics.setInertiaTensor_empty`, `Dynamics.setInertiaTensorAbout_transpose`, `Dynamics.isSymm_setInertiaTensorAbout`, `Dynamics.isHermitian_setInertiaTensorAbout`, `Dynamics.setInertiaTensor_transpose`, `Dynamics.isHermitian_setInertiaTensor`, `Dynamics.dotProduct_setInertiaTensorAbout_mulVec`, `Dynamics.setInertiaTensorAbout_posSemidef`, `Dynamics.setInertiaTensorAbout_posSemidef_of_isBounded`, `Dynamics.setInertiaTensor_image_sub`, `Dynamics.setInertiaTensorAbout_steiner`, `Dynamics.setInertiaTensor_steiner`, `Dynamics.setInertiaTensorAbout_iUnion`, `Dynamics.setInertiaTensor_iUnion`, `Dynamics.composite_steiner_identity`, `Dynamics.composite_steiner`.
- **Solid ball moments**: `Dynamics.ballMass`, `Dynamics.ballMass_def`, `Dynamics.setMass_ball`, `Dynamics.setMass_closedBall`, `Dynamics.setCOM_ball`, `Dynamics.setCOM_closedBall`, `Dynamics.setInertiaTensorAbout_ball_center`, `Dynamics.setInertiaTensorAbout_closedBall_center`, `Dynamics.setInertiaTensor_ball`, `Dynamics.setInertiaTensor_closedBall`.
- **Witnesses**: `Dynamics.witness_unitBall_inertia`, `Dynamics.witness_offCenterBall_steiner`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; Bogachev 2007, *Measure theory. Vol. I, II*


### Euler Angles on $\mathrm{SO}(3)$ and Rigid-Body Kinematics

`PaperLib.Dynamics.RigidBody.EulerAngles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/EulerAngles.lean) · 54 public theorems · 4 definitions · 839 lines

Parameterization of the 3D special orthogonal group $\mathrm{SO}(3)$ by proper $Z$–$X$–$Z$ Euler angles $(\varphi, \theta, \psi)$ via elementary coordinate-axis rotations `Dynamics.rotMatX`, `Dynamics.rotMatY`, and `Dynamics.rotMatZ`, global surjectivity onto $\mathrm{SO}(3)$, Euler's kinematic equations for body angular velocity, and projection of a conserved spatial angular momentum along the $z$-axis onto principal body axes.

**Main declarations**

- **Elementary axis rotations**: `Dynamics.rotMatX`, `Dynamics.rotMatX_def`, `Dynamics.rotMatX_apply`, `Dynamics.rotMatX_zero`, `Dynamics.rotMatX_add`, `Dynamics.rotMatX_neg`, `Dynamics.rotMatX_transpose`, `Dynamics.rotMatX_mul_transpose`, `Dynamics.transpose_mul_rotMatX`, `Dynamics.det_rotMatX`, `Dynamics.rotMatX_mem_specialOrthogonalGroup`, `Dynamics.hasDerivAt_rotMatX`, `Dynamics.rotMatX_eq_exp`; `Dynamics.rotMatY`, `Dynamics.rotMatY_def`, `Dynamics.rotMatY_apply`, `Dynamics.rotMatY_zero`, `Dynamics.rotMatY_add`, `Dynamics.rotMatY_neg`, `Dynamics.rotMatY_transpose`, `Dynamics.rotMatY_mul_transpose`, `Dynamics.transpose_mul_rotMatY`, `Dynamics.det_rotMatY`, `Dynamics.rotMatY_mem_specialOrthogonalGroup`, `Dynamics.hasDerivAt_rotMatY`, `Dynamics.rotMatY_eq_exp`; `Dynamics.rotMatZ`, `Dynamics.rotMatZ_def`, `Dynamics.rotMatZ_apply`, `Dynamics.rotMatZ_zero`, `Dynamics.rotMatZ_add`, `Dynamics.rotMatZ_neg`, `Dynamics.rotMatZ_transpose`, `Dynamics.rotMatZ_mul_transpose`, `Dynamics.transpose_mul_rotMatZ`, `Dynamics.det_rotMatZ`, `Dynamics.rotMatZ_mem_specialOrthogonalGroup`, `Dynamics.hasDerivAt_rotMatZ`, `Dynamics.rotMatZ_eq_exp`.
- **$Z$–$X$–$Z$ Euler angles**: `Dynamics.eulerZXZ`, `Dynamics.eulerZXZ_def`, `Dynamics.eulerZXZ_apply`, `Dynamics.eulerZXZ_mem_specialOrthogonalGroup`, `Dynamics.transpose_eulerZXZ_mulVec_e2`, `Dynamics.eulerZXZ_mulVec_e2`, `Dynamics.eulerZXZ_zero_two`, `Dynamics.eulerZXZ_one_two`, `Dynamics.eulerZXZ_two_two`, `Dynamics.eulerZXZ_two_zero`, `Dynamics.eulerZXZ_two_one`, `Dynamics.exists_eulerZXZ_eq`.
- **Euler kinematic equations**: `Dynamics.hasDerivAt_eulerZXZ`, `Dynamics.bodyAngularVel_eulerZXZ`, `Dynamics.diagonal_mulVec_eulerZXZ_eq_of_spatial_e2`.
- **Witnesses**: `Dynamics.bodyAngularVel_eulerZXZ_witness`, `Dynamics.eulerZXZ_nonidentity_witness`, `Dynamics.rotMatZ_mul_rotMatX_ne_comm`, `Dynamics.eulerZXZ_zero_pi_div_two_zero_ne_one`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; Gallier 2011, *Notes on Differential Geometry and Lie Groups*


### Euler's Rigid-Body Equations, First Integrals, Closed-Form Integration, and Mode Independence

`PaperLib.Dynamics.RigidBody.EulerEquations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/EulerEquations.lean) · 89 public theorems · 14 definitions · 1,464 lines

Coordinate-exact theory of Euler's rigid-body rotational equations on $\mathbb{R}^3$, connecting general matrix inertia systems, principal-axis systems, moving frames on $\mathrm{SO}(3)$, real-analytic uniqueness, explicit integration across all regimes (isotropic, axisymmetric, asymmetric equilibria, extended Jacobi elliptic orbits, and hyperbolic separatrices), and functional linear independence of nonlinear Euler modes.

**Main declarations**

- **Definitions & API**: `Dynamics.IsMatrixEulerSolution`, `Dynamics.isMatrixEulerSolution_def`, `Dynamics.isMatrixEulerSolution_iff`, `Dynamics.eulerField`, `Dynamics.eulerField_def`, `Dynamics.eulerField_apply_zero`, `Dynamics.eulerField_apply_one`, `Dynamics.eulerField_apply_two`, `Dynamics.IsPrincipalEulerSolution`, `Dynamics.isPrincipalEulerSolution_def`, `Dynamics.isPrincipalEulerSolution_iff`, `Dynamics.rotKineticEnergyTwo`, `Dynamics.rotKineticEnergyTwo_def`, `Dynamics.rotKineticEnergyTwo_apply`, `Dynamics.rotKineticEnergyTwo_eq_dotProduct_diagonal_mulVec`, `Dynamics.angularMomentumNormSq`, `Dynamics.angularMomentumNormSq_def`, `Dynamics.angularMomentumNormSq_apply`, `Dynamics.angularMomentumNormSq_eq_dotProduct_self`.
- **First integrals & analyticity**: `Dynamics.isMatrixEulerSolution_iff_hasDerivAt`, `Dynamics.isPrincipalEulerSolution_iff_coords`, `Dynamics.IsPrincipalEulerSolution.comp_add`, `Dynamics.IsMatrixEulerSolution.dotProduct_mulVec_self_const`, `Dynamics.IsMatrixEulerSolution.dotProduct_deriv_mulVec_eq_zero`, `Dynamics.IsMatrixEulerSolution.dotProduct_mulVec_const`, `Dynamics.hasDerivAt_mulVec_frame_inertia_iff`, `Dynamics.isMatrixEulerSolution_iff_spatialAngularMomentum_const`, `Dynamics.hasDerivAt_inertiaTensor_mulVec_iff`, `Dynamics.isMatrixEulerSolution_diagonal_iff`, `Dynamics.IsPrincipalEulerSolution.rotKineticEnergyTwo_const`, `Dynamics.IsPrincipalEulerSolution.angularMomentumNormSq_const`, `Dynamics.analyticAt_eulerField`, `Dynamics.eq_of_isPrincipalEulerSolution_eq_at`, `Dynamics.const_of_isPrincipalEulerSolution_isotropic`, `Dynamics.const_of_isMatrixEulerSolution_diagonal_isotropic`.
- **Closed-form integration**: `Dynamics.eq_trig_of_isPrincipalEulerSolution_axisymmetric`, `Dynamics.exists_polar_of_isPrincipalEulerSolution_axisymmetric`, `Dynamics.eq_const_zero_of_normSq_eq_mul_zero`, `Dynamics.eq_const_two_of_normSq_eq_mul_two`, `Dynamics.eq_const_one_of_kineticEnergy_eq_mid`, `Dynamics.mid_sq_ne_rotKineticEnergyTwo_of_ne`, `Dynamics.mid_sq_ne_rotKineticEnergyTwo_of_normSq_ne_mul_one`, `Dynamics.ellipticModulusSq`, `Dynamics.ellipticModulusSq_def`, `Dynamics.ellipticModulusSq_apply`, `Dynamics.ellipticModulus`, `Dynamics.ellipticModulus_def`, `Dynamics.ellipticModulus_apply`, `Dynamics.eulerRate`, `Dynamics.eulerRate_def`, `Dynamics.eulerRate_apply`, `Dynamics.eulerAmp₀`, `Dynamics.eulerAmp₀_def`, `Dynamics.eulerAmp₀_apply`, `Dynamics.eulerAmp₁`, `Dynamics.eulerAmp₁_def`, `Dynamics.eulerAmp₁_apply`, `Dynamics.eulerAmp₂`, `Dynamics.eulerAmp₂_def`, `Dynamics.eulerAmp₂_apply`, `Dynamics.eulerJacobiCurve`, `Dynamics.eulerJacobiCurve_def`, `Dynamics.eulerJacobiCurve_apply_zero`, `Dynamics.eulerJacobiCurve_apply_one`, `Dynamics.eulerJacobiCurve_apply_two`, `Dynamics.ellipticModulusSq_pos`, `Dynamics.ellipticModulus_sq`, `Dynamics.ellipticModulus_pos`, `Dynamics.one_sub_ellipticModulusSq`, `Dynamics.ellipticModulusSq_lt_one_iff`, `Dynamics.ellipticModulusSq_eq_one_iff`, `Dynamics.one_lt_ellipticModulusSq_iff`, `Dynamics.eulerRate_pos`, `Dynamics.eulerAmp₀_pos`, `Dynamics.eulerAmp₁_pos`, `Dynamics.eulerAmp₂_pos`, `Dynamics.isPrincipalEulerSolution_eulerJacobiCurve`, `Dynamics.rotKineticEnergyTwo_eulerJacobiCurve`, `Dynamics.angularMomentumNormSq_eulerJacobiCurve`, `Dynamics.eulerJacobiCurve_separatrix`, `Dynamics.exists_separatrix_of_isPrincipalEulerSolution`, `Dynamics.exists_eulerJacobiCurve_eq_of_isPrincipalEulerSolution`.
- **Linear independence & separatrix matrix**: `Dynamics.linearIndependent_axisymmetric_euler_modes`, `Dynamics.linearIndependent_asymmetric_euler_modes`, `Dynamics.linearIndependent_separatrix_euler_modes`, `Dynamics.eulerSeparatrixAlpha`, `Dynamics.eulerSeparatrixAlpha_def`, `Dynamics.eulerSeparatrixAlpha_apply`, `Dynamics.separatrix_mul_zero_one`, `Dynamics.separatrix_mul_two_zero`, `Dynamics.eulerSeparatrixMatrix`, `Dynamics.eulerSeparatrixMatrix_def`, `Dynamics.eulerSeparatrixMatrix_apply`, `Dynamics.det_eulerSeparatrixMatrix`, `Dynamics.det_eulerSeparatrixMatrix_pos`, `Dynamics.det_eulerSeparatrixMatrix_ne_zero`, `Dynamics.eq_zero_of_eulerSeparatrixMatrix_mulVec_eq_zero`.
- **Witnesses**: `Dynamics.isPrincipalEulerSolution_axisymmetric_witness`, `Dynamics.not_isPrincipalEulerSolution_witness`, `Dynamics.isPrincipalEulerSolution_stationary_witness`, `Dynamics.isPrincipalEulerSolution_nonseparatrix_witness`, `Dynamics.isPrincipalEulerSolution_separatrix_witness`, `Dynamics.det_eulerSeparatrixMatrix_witness`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Hairer, Lubich & Wanner 2009](https://doi.org/10.1007/3-540-30666-8), *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations*


### Z-Y-Z Euler Angles and Haar Measure Uniformity on $\mathbb{S}^2$ and $\mathrm{SO}(3)$

`PaperLib.Dynamics.RigidBody.EulerHaar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/EulerHaar.lean) · 39 public theorems · 6 definitions · 1,219 lines

Domain-agnostic $Z$–$Y$–$Z$ Euler-angle parametrization of $\mathrm{SO}(3)$, spherical area-preserving parametrization of $\mathbb{S}^2$, and exact Haar-uniformity pushforward theorems for $\mathrm{SO}(2)$ and $\mathrm{SO}(3)$:

1. **Proper $Z$–$Y$–$Z$ Euler angles (`Dynamics`)**: `Dynamics.eulerZYZ` ($R_z(\varphi) R_y(\theta) R_z(\alpha)$), $\mathrm{SO}(3)$ membership, continuity, conjugation equivalence with $Z$–$X$–$Z$ Euler angles via $R_z(\pi/2) R_x(\theta) R_z(-\pi/2) = R_y(\theta)$, action on $e_2 = (0, 0, 1)^\top$, and global $\mathrm{SO}(3)$ surjectivity `Dynamics.exists_eulerZYZ_eq`.
2. **Spherical parametrization pushforward (`Matrix.SpecialOrthogonalGroup`)**: `Matrix.SpecialOrthogonalGroup.sphereParamZYZ` sending $(\varphi, p) \mapsto (\sin(\arccos p)\cos\varphi, \sin(\arccos p)\sin\varphi, \cos(\arccos p))$ on $\mathbb{S}^2$, and the exact surface-measure pushforward `map_sphereParamZYZ_uniformMeasure` identifying the product of `Uniform(0, 2\pi)` and `Uniform(-1, 1)` with `uniformSphereMeasure` via the 3D cone-volume formula and Jacobian change of variables.
3. **$\mathrm{SO}(2)$ and $\mathrm{SO}(3)$ Haar uniformity (`Matrix.SpecialOrthogonalGroup`)**: `map_so2Rotation_uniformMeasure` pushing `Uniform(0, 2\pi)` to `haarProbMeasure 2`, the $\mathrm{SO}(3)$-valued Euler map `eulerZYZSO`, quotient disintegration identifying the pushforward of `Uniform(0, 2\pi) \otimes Uniform(-1, 1) \otimes Uniform(0, 2\pi)` with `haarProbMeasure 3` (`map_eulerZYZSO_uniformMeasure`), standard $[0, 1]^3$ uniform sampling (`map_eulerZYZSO_uniformUnitCube`), and iterated Haar integration (`integral_haarProbMeasure_fin_three`).
4. **Random-variable law wrappers (`ProbabilityTheory`)**: `ProbabilityTheory.HasLaw.sphereParamZYZ_of_indep`, `ProbabilityTheory.HasLaw.eulerZYZSO_of_indep`, `ProbabilityTheory.HasLaw.eulerZYZSO_of_indep_unit`, and `ProbabilityTheory.HasLaw.actSphere_northPole_of_haarProbMeasure`.
5. **Non-vacuity and sharpness witnesses (`Matrix.SpecialOrthogonalGroup`)**: explicit angle witness for `Dynamics.eulerZYZ_mulVec_e2`, north-pole marginal uniformity `map_actSphere_northPole_haarProbMeasure`, and quantitative non-uniformity of naive uniform sampling $\theta \sim \mathrm{Uniform}(0, \pi)$ via $\mathbb{E}[R_{22}^2] = \frac{1}{2} \neq \frac{1}{3} = \mathbb{E}_{\mathrm{Haar}}[R_{22}^2]$.

**Main declarations**

- **Z-Y-Z Euler angles**: `Dynamics.eulerZYZ`, `Dynamics.eulerZYZ_def`, `Dynamics.eulerZYZ_apply`, `Dynamics.eulerZYZ_zero`, `Dynamics.continuous_rotMatY`, `Dynamics.continuous_rotMatZ`, `Dynamics.continuous_eulerZYZ`, `Dynamics.eulerZYZ_mem_specialOrthogonalGroup`, `Dynamics.rotMatZ_pi_div_two_mul_rotMatX_mul_rotMatZ_neg`, `Dynamics.eulerZYZ_eq_eulerZXZ`, `Dynamics.eulerZYZ_mulVec_e2`, `Dynamics.exists_eulerZYZ_eq`.
- **Spherical pushforward**: `Matrix.SpecialOrthogonalGroup.sphereParamZYZ`, `Matrix.SpecialOrthogonalGroup.sphereParamZYZ_def`, `Matrix.SpecialOrthogonalGroup.coe_sphereParamZYZ`, `Matrix.SpecialOrthogonalGroup.coe_sphereParamZYZ_apply`, `Matrix.SpecialOrthogonalGroup.coe_sphereParamZYZ_of_mem_Icc`, `Matrix.SpecialOrthogonalGroup.continuous_sphereParamZYZ`, `Matrix.SpecialOrthogonalGroup.map_sphereParamZYZ_uniformMeasure`.
- **$\mathrm{SO}(2)$ and $\mathrm{SO}(3)$ Haar uniformity**: `Matrix.SpecialOrthogonalGroup.map_so2Rotation_uniformMeasure`, `Matrix.SpecialOrthogonalGroup.stabilizerEmb_so2Rotation`, `Matrix.SpecialOrthogonalGroup.eulerZYZSO`, `Matrix.SpecialOrthogonalGroup.eulerZYZSO_def`, `Matrix.SpecialOrthogonalGroup.coe_eulerZYZSO`, `Matrix.SpecialOrthogonalGroup.continuous_eulerZYZSO`, `Matrix.SpecialOrthogonalGroup.measurable_eulerZYZSO`, `Matrix.SpecialOrthogonalGroup.map_eulerZYZSO_uniformMeasure`, `Matrix.SpecialOrthogonalGroup.map_eulerZYZSO_uniformUnitCube`, `Matrix.SpecialOrthogonalGroup.integral_haarProbMeasure_fin_three`.
- **Random-variable laws & witnesses**: `ProbabilityTheory.HasLaw.sphereParamZYZ_of_indep`, `ProbabilityTheory.HasLaw.eulerZYZSO_of_indep`, `ProbabilityTheory.HasLaw.eulerZYZSO_of_indep_unit`, `ProbabilityTheory.HasLaw.actSphere_northPole_of_haarProbMeasure`, `Matrix.SpecialOrthogonalGroup.eulerZYZ_mulVec_e2_witness`, `Matrix.SpecialOrthogonalGroup.map_actSphere_northPole_haarProbMeasure`, `Matrix.SpecialOrthogonalGroup.integral_sq_entry_two_two_haarProbMeasure`, `Matrix.SpecialOrthogonalGroup.integral_sq_entry_two_two_naiveEuler`, `Matrix.SpecialOrthogonalGroup.map_naiveEulerZYZ_ne_haarProbMeasure`.

**Sources**: Gallier 2011, *Notes on Differential Geometry and Lie Groups*; Bogachev 2007, *Measure theory. Vol. I, II*; [Mezzadri 2007](https://openalex.org/W2964303560), *How to generate random matrices from the classical compact groups*


### Moving-Frame Kinematics on $\mathrm{SO}(3)$ and Relative Equilibria

`PaperLib.Dynamics.RigidBody.FrameMotion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/FrameMotion.lean) · 69 public theorems · 11 definitions · 1,240 lines

Coordinate-free and matrix kinematics for moving orthonormal frames $R(t) \in \mathrm{SO}(3)$ on $\mathbb{R}^3$, reusing `TauCeti.crossProductMatrix`, `Dynamics.skewAxialVec`, and `TauCeti.Matrix.SpecialOrthogonalGroup.ofFrame`:

1. **Hat-map conjugation and matrix exponential in $\mathrm{SO}(3)$**: conjugation equivariance $R \widehat{u} R^\top = \widehat{R u}$ over any commutative ring, preservation of $\mathrm{SO}(n)$ by skew-symmetric matrix exponentials via `Matrix.exp_mem_specialOrthogonalGroup_of_mem_so`, and entrywise exponential derivatives.
2. **Body and spatial angular velocities**: `Dynamics.bodySkewMat`, `Dynamics.spatialSkewMat`, `Dynamics.bodyAngularVel`, `Dynamics.spatialAngularVel`, and `Dynamics.matrixEntryDeriv`; skew-symmetry of $R^\top \dot{R}$ and $\dot{R} R^\top$ along orthogonal curves and $\omega(t) = R(t)\,\Omega(t)$.
3. **Moving-frame transport identities**: first- and second-order transport formulas $\dot{q} = R(\dot{Q} + \Omega \times Q)$ and $\ddot{q} = R(\ddot{Q} + 2\Omega \times \dot{Q} + \dot{\Omega} \times Q + \Omega \times (\Omega \times Q))$, rigid-body specializations, and the Jacobi cross-product identity $Q \times (\Omega \times (\Omega \times Q)) = \Omega \times (Q \times (\Omega \times Q))$.
4. **Rigid motions, relative equilibria, and frame reconstruction**: `Dynamics.IsRigidMotionOn`, `Dynamics.IsRigidMotion`, `Dynamics.IsRelativeEquilibrium`, exponential integration for constant body or spatial angular velocity, explicit Gram–Schmidt $\mathrm{SO}(3)$ frame reconstruction and $C^2$ frame lift for non-collinear rigid motions (`Dynamics.frameOfNoncollinear`), and pure-kinematic integration for collinear rigid motions with constant angular momentum.
5. **Nontriviality and sharpness witnesses**: positive and negative witnesses for `Dynamics.IsRigidMotion`, `Dynamics.IsRelativeEquilibrium`, and skew-symmetry of $R^\top \dot{R}$.

**Main declarations**

- `Dynamics.transpose_mem_specialOrthogonalGroup`, `Dynamics.crossProductMatrix_conj_of_mem_specialOrthogonalGroup`, `Dynamics.transpose_mul_crossProductMatrix_mul_of_mem_specialOrthogonalGroup`, `Dynamics.skewAxialVec_conj_of_mem_specialOrthogonalGroup`, `Dynamics.skewAxialVec_transpose_conj_of_mem_specialOrthogonalGroup`, `Dynamics.exp_mem_specialOrthogonalGroup_of_transpose_eq_neg`, `Dynamics.exp_crossProductMatrix_mem_specialOrthogonalGroup`, `Dynamics.hasDerivAt_exp_smul_entry`, `Dynamics.hasDerivAt_exp_smul_crossProductMatrix_mulVec`
- `Dynamics.bodySkewMat`, `Dynamics.spatialSkewMat`, `Dynamics.bodyAngularVel`, `Dynamics.spatialAngularVel`, `Dynamics.matrixEntryDeriv`, `Dynamics.transpose_bodySkewMat_eq_neg`, `Dynamics.transpose_spatialSkewMat_eq_neg`, `Dynamics.crossProductMatrix_bodyAngularVel`, `Dynamics.crossProductMatrix_spatialAngularVel`, `Dynamics.spatialAngularVel_eq_mulVec_bodyAngularVel`
- `Dynamics.hasDerivAt_cross`, `Dynamics.hasDerivAt_dotProduct`, `Dynamics.hasDerivAt_const_mulVec`, `Dynamics.hasDerivAt_mulVec_of_bodyAngularVel`, `Dynamics.hasDerivAt_second_mulVec_of_bodyAngularVel`, `Dynamics.hasDerivAt_rigidBody_vel`, `Dynamics.hasDerivAt_rigidBody_accel`, `Dynamics.cross_cross_cross_eq_cross_cross`
- `Dynamics.IsRigidMotionOn`, `Dynamics.IsRigidMotion`, `Dynamics.IsRelativeEquilibrium`, `Dynamics.eq_mul_exp_of_deriv_eq_mul_const`, `Dynamics.eq_exp_mul_of_deriv_eq_const_mul`, `Dynamics.isRelativeEquilibrium_of_bodyAngularVel_const`, `Dynamics.isRigidMotion_of_isRelativeEquilibrium`, `Dynamics.eq_dotProduct_smul_of_cross_eq_zero`, `Dynamics.frameOfNoncollinear`, `Dynamics.frameOfNoncollinear_mem_specialOrthogonalGroup`, `Dynamics.exists_specialOrthogonal_frame_of_isRigidMotionOn`, `Dynamics.exists_specialOrthogonal_frame_c2_of_isRigidMotionOn`, `Dynamics.exists_specialOrthogonal_frame_c2_of_isRigidMotion`, `Dynamics.eq_exp_mulVec_of_hasDerivAt_cross`, `Dynamics.eq_exp_mulVec_of_unit_cross_deriv_eq_const`, `Dynamics.isRelativeEquilibrium_of_collinear_c1_rigidMotion`
- Witnesses: `Dynamics.isRigidMotion_and_isRelativeEquilibrium_exp`, `Dynamics.exists_isRelativeEquilibrium_nonconst`, `Dynamics.not_isRigidMotion_radialScaling`, `Dynamics.not_transpose_bodySkewMat_scaling`

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; Gallier 2011, *Notes on Differential Geometry and Lie Groups*


### Inertia Tensor and Principal Axes in $\mathrm{SO}(3)$

`PaperLib.Dynamics.RigidBody.InertiaTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/InertiaTensor.lean) · 71 public theorems · 1 definitions · 962 lines

For a finite system of particles indexed by `ι` with masses `m : ι → ℝ` and positions `q : ι → Fin 3 → ℝ` in $\mathbb{R}^3$, this module develops the algebraic, spectral, geometric, and energetic theory of the $3 \times 3$ inertia tensor $$I(m, q) = \sum_{i \in \iota} m_i \bigl((q_i \cdot q_i) I_3 - q_i q_i^\mathsf{T}\bigr).$$

**Main declarations**

- **Definition & algebraic API**: `Dynamics.inertiaTensor`, `Dynamics.inertiaTensor_def`, `Dynamics.inertiaTensor_apply`, `Dynamics.inertiaTensor_zero_mass`, `Dynamics.inertiaTensor_zero_pos`, `Dynamics.inertiaTensor_smul_mass`, `Dynamics.inertiaTensor_add_mass`, `Dynamics.inertiaTensor_smul_pos`, `Dynamics.inertiaTensor_comp_equiv`, `Dynamics.inertiaTensor_diag_apply`, `Dynamics.inertiaTensor_diag_zero`, `Dynamics.inertiaTensor_diag_one`, `Dynamics.inertiaTensor_diag_two`, `Dynamics.inertiaTensor_off_diag`, `Dynamics.inertiaTensor_transpose`, `Dynamics.isSymm_inertiaTensor`, `Dynamics.isHermitian_inertiaTensor`, `Dynamics.inertiaTensor_eq_sum_transpose_mul_crossProductMatrix`, `Dynamics.inertiaTensor_eq_neg_sum_sq_crossProductMatrix`, `Dynamics.inertiaTensor_mulVec`, `Dynamics.dotProduct_inertiaTensor_mulVec`, `Dynamics.dotProduct_inertiaTensor_mulVec_nonneg`, `Dynamics.inertiaTensor_posSemidef`, `Dynamics.inertiaTensor_congr_orthogonal`, `Dynamics.inertiaTensor_comp_orthogonal`, `Dynamics.mulVec_inertiaTensor_of_mem_specialOrthogonalGroup`.
- **$\mathrm{SO}(3)$ spectral diagonalization**: `Dynamics.exists_specialOrthogonal_diagonal_sorted`, `Dynamics.diagonal_conj_coordinateRotation`, `Dynamics.coordinateRotation_conj_diagonal`, `Dynamics.exists_principalAxes_inertiaTensor`, `Dynamics.exists_principalAxes_inertiaTensor_nonneg`.
- **Principal moments geometry & energetic bounds**: `Dynamics.principalMoment_eq_diag_apply`, `Dynamics.principalMoment_eq_diag_zero`, `Dynamics.principalMoment_eq_diag_one`, `Dynamics.principalMoment_eq_diag_two`, `Dynamics.principalMoment_eq_diag`, `Dynamics.principalMoment_nonneg`, `Dynamics.principalMoment_triangle_zero`, `Dynamics.principalMoment_triangle_one`, `Dynamics.principalMoment_triangle_two`, `Dynamics.principalMoment_le_add_zero`, `Dynamics.principalMoment_le_add_one`, `Dynamics.principalMoment_le_add_two`, `Dynamics.principalMoment_eq_zero_eq_other`, `Dynamics.principalMoment_eq_zero_imp`, `Dynamics.principalMoment_eq_zero_collinear`, `Dynamics.principalMoment_eq_zero_cross_eq_zero`, `Dynamics.principalMoment_two_eq_zero_imp`, `Dynamics.principalMoment_zero_eq_zero_imp`, `Dynamics.principalMoment_zero_pos_of_ne`, `Dynamics.principalMoment_pos_of_strictMono`, `Dynamics.principalMoment_triangle_one_pos_of_lt`, `Dynamics.exists_coord_one_ne_zero_of_lt`, `Dynamics.exists_coord_zero_ne_zero_of_lt`, `Dynamics.exists_coord_zero_or_one_ne_zero_of_two_pos`, `Dynamics.exists_coord_ne_zero_of_pos`, `Dynamics.dotProduct_diagonal_mulVec`, `Dynamics.diagonal_mulVec_dotProduct_self`, `Dynamics.normSq_angularMomentum_sub_mul_zero`, `Dynamics.mul_two_kineticEnergy_sub_normSq_angularMomentum`, `Dynamics.normSq_angularMomentum_sub_mul_one`, `Dynamics.kineticEnergy_mul_le_normSq_angularMomentum`, `Dynamics.eq_zero_of_normSq_angularMomentum_eq_mul_zero`, `Dynamics.eq_zero_of_normSq_angularMomentum_eq_mul_two`, `Dynamics.eq_zero_of_kineticEnergy_eq_mid`, `Dynamics.eq_zero_of_normSq_angularMomentum_eq_mul_one`, `Dynamics.sq_zero_eq_of_energy_angularMomentum`, `Dynamics.sq_two_eq_of_energy_angularMomentum`.
- **Nontrivial witnesses**: `Dynamics.inertiaTensor_unit_asymmetric_witness`, `Dynamics.exists_inertiaTensor_diagonal_strictMono_pos`, `Dynamics.inertiaTensor_unit_collinear_witness`, `Dynamics.exists_inertiaTensor_diagonal_two_eq_zero`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; Gallier 2011, *Notes on Differential Geometry and Lie Groups*


### Rescaled Rodrigues Formula, Cayley Chart, and Exponential Coordinates on $\mathrm{SO}(3)$

`PaperLib.Dynamics.RigidBody.Rodrigues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/Rodrigues.lean) · 63 public theorems · 7 definitions · 1,218 lines

Flags: 3 formalization caveats

Rescaled Rodrigues parameterization of the special orthogonal group $\mathrm{SO}(3)$ by Gibbs/Rodrigues vectors $\alpha \in \mathbb{R}^3$ (half-tangent convention $\|\alpha\| = 2 \tan(\theta / 2)$), connecting directly to the real orthogonal Cayley transform `Matrix.orthCayley` and matrix exponentials `NormedSpace.exp`:

1. **Rescaled Rodrigues formula & Cayley bridge**: `Dynamics.rodriguesMatrix`, the Cayley identification `rodriguesMatrix α = Matrix.orthCayley (-(1 / 2 : ℝ) • α^)`, $\mathrm{SO}(3)$ membership, axis preservation, skew-symmetric extraction, trace formulas, and injectivity.
2. **Inverse Rodrigues chart on $\{R \in \mathrm{SO}(3) \mid 1 + \mathrm{tr}(R) \neq 0\}$**: `Dynamics.rodriguesOfMatrix`, the determinant identity $\det(1 + R) = 2(1 + \mathrm{tr}(R))$ on $\mathrm{SO}(3)$, unit characterization of $1 + R$, and the explicit bijection `Dynamics.rodriguesEquiv`.
3. **Rodrigues composition**: `Dynamics.rodriguesCompose`, multiplicative homomorphism `rodriguesMatrix (rodriguesCompose α₁ α₂) = rodriguesMatrix α₂ * rodriguesMatrix α₁` away from the locus $4 - \alpha_1 \cdot \alpha_2 = 0$, and left/right inverse cancellation laws.
4. **Exponential coordinates**: `Dynamics.eulerToRodrigues` and `Dynamics.rodriguesToEuler`, the Euler–Rodrigues exponential formula via `Dynamics.eq_mul_exp_of_deriv_eq_mul_const`, exact matching with `Dynamics.rodriguesMatrix`, and the rotation-angle trace formula.
5. **Quadratic inverse / small-angle branch**: `Dynamics.rodriguesBranch` solving $\frac{4}{4 + \|\alpha\|^2}\alpha = u$ on the unit ball $\|u\|^2 \le 1$, uniqueness in $\|\alpha\|^2 \le 4$, cubic residual bound $\|\mathrm{branch}(u) - u\|^2 \le \|u\|^6$, and non-existence for $\|u\|^2 > 1$.
6. **Concrete witnesses**: positive composition and non-commutativity witnesses for $\alpha_1 = (2, 0, 0)$, $\alpha_2 = (0, 2, 0)$, and non-existence witness at $u = (2, 0, 0)$.

**Main declarations**

- **Rodrigues matrix & Cayley bridge**: `Dynamics.rodriguesMatrix`, `Dynamics.rodriguesMatrix_def`, `Dynamics.rodriguesMatrix_apply`, `Dynamics.rodriguesMatrix_zero`, `Dynamics.rodriguesMatrix_transpose`, `Dynamics.rodriguesMatrix_neg`, `Dynamics.rodriguesMatrix_eq_orthCayley`, `Dynamics.rodriguesMatrix_mem_specialOrthogonalGroup`, `Dynamics.rodriguesMatrix_mul_transpose`, `Dynamics.transpose_mul_rodriguesMatrix`, `Dynamics.det_rodriguesMatrix`, `Dynamics.rodriguesMatrix_mulVec`, `Dynamics.rodriguesMatrix_mulVec_self`, `Dynamics.transpose_rodriguesMatrix_mulVec_self`, `Dynamics.rodriguesMatrix_sub_transpose`, `Dynamics.skewAxialVec_rodriguesMatrix_sub_transpose`, `Dynamics.trace_rodriguesMatrix`, `Dynamics.one_add_trace_rodriguesMatrix`, `Dynamics.isUnit_one_add_rodriguesMatrix`, `Dynamics.rodriguesMatrix_injective`.
- **Inverse chart**: `Dynamics.rodriguesOfMatrix`, `Dynamics.rodriguesOfMatrix_def`, `Dynamics.rodriguesOfMatrix_one`, `Dynamics.rodriguesOfMatrix_rodriguesMatrix`, `Dynamics.det_one_add_of_mem_specialOrthogonalGroup`, `Dynamics.isUnit_one_add_iff_one_add_trace_ne_zero`, `Dynamics.rodriguesMatrix_rodriguesOfMatrix`, `Dynamics.one_add_trace_rodriguesMatrix_ne_zero`, `Dynamics.rodriguesEquiv`, `Dynamics.rodriguesEquiv_def`, `Dynamics.rodriguesEquiv_apply`, `Dynamics.rodriguesEquiv_symm_apply`.
- **Composition**: `Dynamics.rodriguesCompose`, `Dynamics.rodriguesCompose_def`, `Dynamics.rodriguesCompose_zero_left`, `Dynamics.rodriguesCompose_zero_right`, `Dynamics.rodriguesCompose_self_neg`, `Dynamics.neg_rodriguesCompose`, `Dynamics.rodriguesMatrix_rodriguesCompose`, `Dynamics.four_sub_dotProduct_rodriguesCompose_neg`, `Dynamics.rodriguesCompose_cancel_right`, `Dynamics.rodriguesCompose_cancel_left`.
- **Exponential coordinates**: `Dynamics.eulerToRodrigues`, `Dynamics.rodriguesToEuler`, `Dynamics.eulerToRodrigues_def`, `Dynamics.rodriguesToEuler_def`, `Dynamics.eulerToRodrigues_zero`, `Dynamics.rodriguesToEuler_zero`, `Dynamics.sqrt_dotProduct_rodriguesToEuler`, `Dynamics.sqrt_dotProduct_rodriguesToEuler_lt_pi`, `Dynamics.eulerToRodrigues_rodriguesToEuler`, `Dynamics.rodriguesToEuler_eulerToRodrigues`, `Dynamics.exp_crossProductMatrix_eq_eulerRodrigues`, `Dynamics.exp_crossProductMatrix_eq_rodriguesMatrix_eulerToRodrigues`, `Dynamics.exp_crossProductMatrix_eq_rodriguesMatrix_eulerToRodrigues_of_lt_pi`, `Dynamics.rodriguesMatrix_eq_exp_rodriguesToEuler`, `Dynamics.arccos_trace_sub_one_div_two_rodriguesMatrix`.
- **Quadratic branch**: `Dynamics.rodriguesBranch`, `Dynamics.rodriguesBranch_def`, `Dynamics.rodriguesBranch_zero`, `Dynamics.rodriguesBranch_spec`, `Dynamics.dotProduct_rodriguesBranch_le_four`, `Dynamics.dotProduct_rodriguesBranch_lt_four`, `Dynamics.rodriguesBranch_unique`, `Dynamics.dotProduct_rodriguesBranch_sub_le`, `Dynamics.not_exists_rodrigues_inverse_of_one_lt`.
- **Witnesses**: `Dynamics.rodriguesCompose_witness_eq`, `Dynamics.rodriguesMatrix_rodriguesCompose_witness`, `Dynamics.rodriguesCompose_witness_noncomm`, `Dynamics.not_exists_rodrigues_inverse_witness`.

**Sources**: Gallier 2011, *Notes on Differential Geometry and Lie Groups*; [Hairer, Lubich & Wanner 2009](https://doi.org/10.1007/3-540-30666-8), *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations*


### Tetrahedral Inertia Tensors, Affine Simplex Integrals, and Closed-Surface Origin Invariance

`PaperLib.Dynamics.RigidBody.TetrahedralInertia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/TetrahedralInertia.lean) · 101 public theorems · 19 definitions · 1,478 lines

Three-dimensional tetrahedral geometry and solid-body inertia theory over `ℝ^3`, connecting homogeneous $4 \times 4$ determinants, Tonon's exact vertex-coordinate inertia formulas, exact Lebesgue integrals over affine $3$-simplices, and apex-origin invariance and nested-cavity signed cancellation for closed oriented triangulated surfaces:

1. **Homogeneous $4 \times 4$ determinant, signed volume, and centroid (`Dynamics.tetDet4x4`, `Dynamics.tetSignedVolDet`, `Dynamics.tetCentroid`)**: equality with the scalar triple product `(a 0 - a 1) ⬝ᵥ ((a 2 - a 1) ⨯₃ (a 3 - a 1))`, sign positivity criterion, bridge to `EuclideanGeometry.signedTetVolume`, and translation behavior.
2. **Tonon's exact vertex moment & inertia formulas (`Dynamics.tononSymmQuadSum`, `Dynamics.tononA`, `Dynamics.tononB`, `Dynamics.tononC`, `Dynamics.tononA'`, `Dynamics.tononB'`, `Dynamics.tononC'`, `Dynamics.tononInertiaMatrix`)**: explicit expanded vertex-coordinate polynomial formulas, symmetry, vertex-permutation invariance, and bilinearity in density and signed volume.
3. **Exact Lebesgue integral equivalences on any affine $3$-simplex**: change-of-variables (`Dynamics.setIntegral_closedSimplex_eq`, `Dynamics.setIntegral_closedSimplex_eq_smul`), nondegeneracy `Dynamics.det_coordLinear_ne_zero`, Jacobian determinant identification with `tetDet4x4` and `SimplexSpline.volume_real_closedSimplex`, exact barycentric-weight moments on `TauCeti.fullSimplex 3` via `TauCeti.setIntegral_fullSimplex_eq_iterated` and `TauCeti.simplexMapAmbient`, and exact identification of `Dynamics.tononInertiaMatrix` with the continuous inertia integral over `σ.closedSimplex`.
4. **Closed triangulated surface origin-invariance and signed double-sweep cancellation**: `Dynamics.triOriginTet`, `Dynamics.surfaceSignedVolume`, `Dynamics.surfaceSignedFirstMoment`, `Dynamics.surfaceSignedInertiaTensor`, exact apex-$O$-independence on any `EuclideanGeometry.IsClosedTriSurface` via `EuclideanGeometry.sum_skewEdge_eq_zero_of_isClosedTriSurface`, single-tetrahedron boundary bridge via `EuclideanGeometry.tetFaceVertices`, orientation-reversal negation and nested-cavity subtraction, and concrete unit-simplex and triangulation examples.

**Main declarations**

- **Det & centroid**: `Dynamics.tetDet4x4`, `Dynamics.tetDet4x4_eq_dotProduct_cross`, `Dynamics.tetDet4x4_pos_iff_dotProduct_cross_pos`, `Dynamics.tetDet4x4_eq_neg_six_signedTetVolume`, `Dynamics.tetDet4x4_add_const`, `Dynamics.tetDet4x4_swap_two_three`, `Dynamics.tetSignedVolDet`, `Dynamics.tetSignedVolDet_eq_neg_signedTetVolume`, `Dynamics.tetCentroid`, `Dynamics.tetCentroid_apply`, `Dynamics.tetCentroid_add_const`, `Dynamics.tetCentroid_comp_perm`.
- **Tonon**: `Dynamics.tononSymmQuadSum`, `Dynamics.tononSymmQuadSum_comm`, `Dynamics.tononSymmQuadSum_eq_expanded`, `Dynamics.tononSymmQuadSum_comp_perm`, `Dynamics.tononA`, `Dynamics.tononB`, `Dynamics.tononC`, `Dynamics.tononA'`, `Dynamics.tononB'`, `Dynamics.tononC'`, `Dynamics.tononA_eq`, `Dynamics.tononB_eq`, `Dynamics.tononC_eq`, `Dynamics.tononA'_eq`, `Dynamics.tononB'_eq`, `Dynamics.tononC'_eq`, `Dynamics.tononInertiaMatrix`, `Dynamics.tononInertiaMatrix_apply`, `Dynamics.tononInertiaMatrix_apply_eq_symmQuadSum`, `Dynamics.tononInertiaMatrix_transpose`, `Dynamics.tononInertiaMatrix_add_vol`, `Dynamics.tononInertiaMatrix_smul_vol`, `Dynamics.tononInertiaMatrix_add_rho`, `Dynamics.tononInertiaMatrix_smul_rho`, `Dynamics.tononInertiaMatrix_comp_perm`.
- **Simplex integrals**: `Dynamics.det_coordLinear_ne_zero`, `Dynamics.setIntegral_closedSimplex_eq_smul`, `Dynamics.setIntegral_closedSimplex_eq`, `Dynamics.det_coordLinear_eq_neg_tetDet4x4`, `Dynamics.abs_tetDet4x4_eq_abs_det_coordLinear`, `Dynamics.abs_tetSignedVolDet_eq_volume_real`, `Dynamics.abs_signedTetVolume_eq_volume_real`, `Dynamics.setIntegral_fullSimplex_coordBarycentric_pow`, `Dynamics.setIntegral_fullSimplex_coordBarycentric`, `Dynamics.setIntegral_fullSimplex_coordBarycentric_mul`, `Dynamics.setIntegral_closedSimplex_id`, `Dynamics.setIntegral_closedSimplex_coord_mul`, `Dynamics.tononInertiaMatrix_eq_integral`.
- **Closed surfaces & cancellation**: `Dynamics.triOriginTet`, `Dynamics.surfaceSignedVolume`, `Dynamics.surfaceSignedFirstMoment`, `Dynamics.surfaceSignedInertiaTensor`, `Dynamics.surfaceSignedVolume_eq_zero`, `Dynamics.surfaceSignedFirstMoment_eq_zero`, `Dynamics.surfaceSignedInertiaTensor_eq_zero`, `Dynamics.surfaceSignedVolume_tetFaces`, `Dynamics.surfaceSignedFirstMoment_tetFaces`, `Dynamics.surfaceSignedInertiaTensor_tetFaces`, `Dynamics.signedTetVolume_swap_two_three`, `Dynamics.surfaceSignedVolume_map_flip`, `Dynamics.surfaceSignedFirstMoment_map_flip`, `Dynamics.surfaceSignedInertiaTensor_map_flip`, `Dynamics.isClosedTriSurface_map_flip`, `Dynamics.isClosedTriSurface_append`, `Dynamics.surfaceSignedVolume_append_flip`, `Dynamics.surfaceSignedFirstMoment_append_flip`, `Dynamics.surfaceSignedInertiaTensor_append_flip`, `Dynamics.surfaceSignedVolume_self_cancel`, `Dynamics.surfaceSignedFirstMoment_self_cancel`, `Dynamics.surfaceSignedInertiaTensor_self_cancel`.
- **Witnesses**: `Dynamics.witness_unitSimplex_tonon`, `Dynamics.witness_closedSurface_origin_indep`, `Dynamics.witness_nonClosedSurface_not_indep`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; Bogachev 2007, *Measure theory. Vol. I, II*; [Tonon 2005](https://doi.org/10.3844/jmssp.2005.8.11), *Explicit Exact Formulas for the 3-D Tetrahedron Inertia Tensor in Terms of its Vertex Coordinates*


### Cubic Voxel-Grid Discretization and $O(1/N)$ Convergence of Rigid-Body Inertia

`PaperLib.Dynamics.RigidBody.VoxelInertia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RigidBody/VoxelInertia.lean) · 25 public theorems · 11 definitions · 1,478 lines

Flags: 2 formalization caveats

Domain-agnostic cubic voxel-grid discretization for bounded measurable solids in $\mathbb{R}^3$ (`EuclideanSpace ℝ (Fin 3)`), building on `PaperLib.Dynamics.RigidBody.ContinuousInertia`:

1. **Cubic voxel-grid geometry (`Dynamics.voxelCube`, `Dynamics.voxelSide`, `Dynamics.voxelCenter`, `Dynamics.voxelCell`)**: measurability, exact Lebesgue volumes, pairwise disjointness of cells, exhaustive partition of `voxelCube origin (N * d)`, and boundary-cell containment inside `Metric.cthickening (Real.sqrt 3 * d) (frontier S)`.
2. **Discrete voxel moments (`Dynamics.voxelGridMass`, `Dynamics.voxelGridFirstMoment`, `Dynamics.voxelGridCOM`, `Dynamics.voxelGridInertiaTensorAbout`, `Dynamics.voxelGridInertiaTensor`)**: finite-sum mass, first moment, center of mass, and point-inertia tensor sums over voxel centers inside `S`.
3. **$O(1/N)$ convergence guarantees**:
- `Dynamics.voxelDiscretization_error_le`: convergence at rate $O(1/N)$ for mass, first moment, center of mass (when `0 < volume.real S`), and every entry of the inertia tensor about an arbitrary basepoint `c`, under a linear Minkowski boundary-tube bound on `frontier S`.
- `Dynamics.volume_real_cthickening_frontier_iUnion_ball_le` and `Dynamics.voxelDiscretization_converges_iUnion_ball`: unconditional Minkowski boundary-tube estimate and $O(1/N)$ convergence for arbitrary finite unions of open balls.
4. **Nontrivial witnesses**: exact cubic mass/COM and central inertia refinement on `voxelCube 0 1`, and coarse-grid discretization error versus $O(1/N)$ convergence on the unit ball inside `voxelCube 0 2`.

**Main declarations**

- **Voxel geometry**: `Dynamics.voxelCube`, `Dynamics.voxelCube_def`, `Dynamics.mem_voxelCube_iff`, `Dynamics.voxelSide`, `Dynamics.voxelSide_def`, `Dynamics.voxelCenter`, `Dynamics.voxelCenter_def`, `Dynamics.voxelCenter_apply`, `Dynamics.voxelCell`, `Dynamics.voxelCell_def`, `Dynamics.mem_voxelCell_iff`, `Dynamics.measurableSet_voxelCube`, `Dynamics.measurableSet_voxelCell`, `Dynamics.volume_real_voxelCube`, `Dynamics.volume_real_voxelCell`, `Dynamics.voxelCell_pairwiseDisjoint`, `Dynamics.voxelCenter_mem_voxelCell`, `Dynamics.iUnion_voxelCell_eq_voxelCube`, `Dynamics.voxelCell_subset_cthickening_frontier`.
- **Voxel moments**: `Dynamics.voxelGridMass`, `Dynamics.voxelGridMass_def`, `Dynamics.voxelGridFirstMoment`, `Dynamics.voxelGridFirstMoment_def`, `Dynamics.voxelGridCOM`, `Dynamics.voxelGridCOM_def`, `Dynamics.voxelGridInertiaTensorAbout`, `Dynamics.voxelGridInertiaTensorAbout_def`, `Dynamics.voxelGridInertiaTensor`, `Dynamics.voxelGridInertiaTensor_def`.
- **Convergence theorems**: `Dynamics.voxelDiscretization_error_le`, `Dynamics.volume_real_cthickening_frontier_iUnion_ball_le`, `Dynamics.voxelDiscretization_converges_iUnion_ball`.
- **Witnesses**: `Dynamics.witness_unitCube_voxelGrid`, `Dynamics.witness_ball_voxelDiscretization`.

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*


