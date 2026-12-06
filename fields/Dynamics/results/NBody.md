# N Body

Area `PaperLib.Dynamics.NBody` of DeepMind's PaperLib: 20 modules, 1,213 public theorems, 173 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Balanced` | 122 | Balanced $N$-Body Configurations and Orthogonal Diagonalization |
| `Basic` | 74 | Unnormalized Central Configurations, Symmetries, and Normalization Bridge |
| `BrakeOrbit` | 37 | Brake Orbits and Symmetries of Autonomous Second-Order ODEs |
| `ConfigurationMeasure` | 27 | Moment of Inertia, Unit Mass Sphere, and Scale-Invariant Configuration Measure |
| `Conservation` | 53 | Newtonian $N$-Body Regularity, Conservation Laws, and Subspace Invariance |
| `DimensionPersistence` | 12 | Dimension Persistence and Flat Dziobek Obstructions |
| `FreeFall` | 39 | Free-Fall Homothetic Brake Orbits, Lagrange Equilateral, and Euler Collinear Configurations |
| `HarmonicSpring` | 48 | Pairwise Hookean Spring Systems and Normal-Mode Brake Orbits |
| `Homothetic` | 70 | Homothetic Newtonian $N$-Body Solutions and Perverse Orbits |
| `JacobiTree` | 109 | Binary Jacobi Trees, Lim's Orthogonal Decompositions, and Smith's Reduced Mass |
| `LeviCivitaCorrespondence` | 19 | Bidirectional Levi-Civita Trajectory Correspondence for RTBP and Hill Systems |
| `LeviCivitaMap` | 49 | Planar Levi-Civita Regularization Map and Sundman Time Reparametrization |
| `LeviCivitaRegularization` | 67 | Levi-Civita Regularization of Planar Restricted Three-Body and Hill Systems |
| `Moulton` | 51 | Moulton's Theorem on Collinear Central Configurations |
| `PowerLaw` | 95 | Power-Law Central Configurations and Centered Cospherical Systems |
| `Pyramidal` | 57 | Single Pyramidal and Bi-Pyramidal Newtonian Central Configurations |
| `RestrictedThreeBody` | 128 | Synodic Planar Restricted Three-Body and Hill Systems |
| `SequentialJacobi` | 67 | Sequential (Caterpillar) $N$-Body Jacobi Coordinates and Kinetic Decoupling |
| `ShapeSpace` | 44 | Planar $N$-Body Shape Space, Congruence Symmetries, and the Jacobi–Hopf Map |
| `WintnerConley` | 45 | Wintner–Conley and Shifted Wintner–Conley Matrices |

### Balanced $N$-Body Configurations and Orthogonal Diagonalization

`PaperLib.Dynamics.NBody.Balanced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/Balanced.lean) · 122 public theorems · 8 definitions · 1,443 lines

Matrix-weighted Euclidean geometry and theory of $S$-balanced configurations in the Newtonian $N$-body problem on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`), generalizing central configurations from `PaperLib.Dynamics.NBody.Basic`.

**Main declarations**

- `Dynamics.orthogonalLinearIsometryEquiv`: real linear isometric equivalence on `EuclideanSpace ℝ (Fin d)` induced by an orthogonal matrix $O \in \mathrm{O}(d)$.
- `Dynamics.matInner`, `Dynamics.matNormSq`, `Dynamics.matInertiaOrigin`, `Dynamics.matInertia`: $S$-weighted inner product, quadratic form, origin $S$-inertia, and barycentric $S$-inertia, parallel-axis identity (`Dynamics.matInertiaOrigin_eq_matInertia_add`), and orthogonal conjugation invariance (`Dynamics.matInertia_comp_orthogonal`).
- `Dynamics.IsBalancedConfigWith`, `Dynamics.IsBalancedConfig`, `Dynamics.IsNormalizedBalancedConfig`: $S$-balanced and normalized $S$-balanced configurations.
- `Dynamics.IsBalancedConfigWith.unique_lam`, `Dynamics.isBalancedConfigWith_iff_mul_mass`, `Dynamics.isBalancedConfigWith_iff_pairwise`, `Dynamics.IsBalancedConfigWith.lam_eq_div_matInertia`, `Dynamics.IsBalancedConfigWith.lam_pos`, `Dynamics.isBalancedConfig_iff_exists`, `Dynamics.isNormalizedBalancedConfig_iff`, `Dynamics.isNormalizedBalancedConfig_recenter_normalize_iff`: multiplier uniqueness, force and pairwise characterizations, explicit positive multiplier formula, and normalization bridge.
- `Dynamics.isBalancedConfigWith_smul_one_iff`, `Dynamics.isBalancedConfig_smul_one_iff`, `Dynamics.isNormalizedBalancedConfig_smul_one_iff_isCentralConfiguration`, `Dynamics.isNormalizedBalancedConfig_one_iff_isCentralConfiguration`: bridges to classical central configurations when $S = \sigma I_d$.
- `Dynamics.isBalancedConfigWith_add_const_iff`, `Dynamics.isBalancedConfigWith_smul_ne_zero_iff`, `Dynamics.isBalancedConfigWith_comp_equiv_iff`, `Dynamics.isBalancedConfigWith_smul_mass_iff`, `Dynamics.isBalancedConfigWith_comp_orthogonal_iff`, `Dynamics.isCentralConfigWith_comp_orthogonal_iff`, `Dynamics.exists_orthogonal_diagonal_of_posDef`, `Dynamics.exists_orthogonal_diagonal_isBalancedConfig`: physical symmetries, orthogonal equivariance $(O S O^T, O q)$, $\mathrm{O}(d)$-invariance of central configurations, and orthogonal diagonalization.
- `Dynamics.isBalancedConfigWith_pair_neg_single`, `Dynamics.exists_isBalancedConfig_of_posDef`, `Dynamics.isBalancedConfigWith_rhombus_anisotropic`, `Dynamics.not_isCentralConfig_rhombus_anisotropic`, `Dynamics.not_isBalancedConfig_triple_zero_one_four`, `Dynamics.not_isBalancedConfig_triple_anisotropic_two_dim`: general $1 \le d$ and concrete anisotropic $d = 2$ ($\sigma_x = 1, \sigma_y = 3/10$) positive and negative witnesses.

**Sources**: [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Llibre, Moeckel & Simó 2015](https://doi.org/10.1007/978-3-0348-0933-7), *Central Configurations, Periodic Orbits, and Hamiltonian Systems*; [Albouy & Chenciner 1997](https://doi.org/10.1007/s002220050200), *Le problème des n corps et les distances mutuelles*; [Asselle & Portaluri 2021](https://doi.org/10.1007/s10884-021-10036-y), *Morse Theory for S-balanced Configurations in the Newtonian n-body Problem*; [Moeckel 1990](https://doi.org/10.1007/bf02571259), *On central configurations*


### Unnormalized Central Configurations, Symmetries, and Normalization Bridge

`PaperLib.Dynamics.NBody.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/Basic.lean) · 74 public theorems · 4 definitions · 799 lines

Flags: 1 formalization caveat

Coordinate-free theory of unnormalized Newtonian central configurations for the $N$-body problem on real normed and inner-product spaces, building directly on `Dynamics.IsCollisionFree`, `Dynamics.massInner`, `Dynamics.massNormSq`, `Dynamics.massNorm`, `Dynamics.newtonianPotential`, `Dynamics.newtonianGrad`, and `Dynamics.IsCentralConfiguration` from `PaperLib.Dynamics.Hamiltonian.CentralConfiguration`.

**Main declarations**

- `Dynamics.totalMass`, `Dynamics.barycenter`, `Dynamics.sum_smul_sub_barycenter`, `Dynamics.totalMass_smul_sub_barycenter`: total mass, barycenter, and moment identities.
- `Dynamics.IsCentralConfigWith`, `Dynamics.IsCentralConfig`, `Dynamics.IsCentralConfigWith.unique_lam`, `Dynamics.isCentralConfigWith_iff_mul_mass`, `Dynamics.isCentralConfigWith_iff_pairwise`: unnormalized central configurations and force / pairwise Albouy–Chenciner characterizations.
- `Dynamics.isCentralConfigWith_add_const_iff`, `Dynamics.isCentralConfig_add_const_iff`, `Dynamics.newtonianGrad_smul_ne_zero`, `Dynamics.isCentralConfigWith_smul_ne_zero_iff`, `Dynamics.isCentralConfigWith_smul_iff`, `Dynamics.isCentralConfig_smul_iff`, `Dynamics.isCentralConfigWith_comp_linearIsometry_iff`, `Dynamics.isCentralConfig_comp_linearIsometry_iff`, `Dynamics.isCentralConfigWith_comp_equiv_iff`, `Dynamics.isCentralConfig_comp_equiv_iff`, `Dynamics.isCentralConfigWith_smul_mass_iff`, `Dynamics.isCentralConfig_smul_mass_iff`: translation, nonzero dilation, linear isometry, permutation, and nonzero mass-scaling invariances.
- `Dynamics.massNormSq_eq_recenter_add`, `Dynamics.massNormSq_recenter_pos`, `Dynamics.massNorm_recenter_pos`, `Dynamics.IsCentralConfiguration.barycenter_eq_zero`, `Dynamics.IsCentralConfiguration.isCentralConfigWith`, `Dynamics.IsCentralConfigWith.isCentralConfiguration_recenter_normalize`, `Dynamics.isCentralConfiguration_recenter_normalize_iff`, `Dynamics.IsCentralConfigWith.lam_eq_div_massNormSq`, `Dynamics.IsCentralConfigWith.lam_pos`: parallel-axis identity, bidirectional bridge to normalized central configurations, and explicit multiplier formula / positivity.
- `Dynamics.isCentralConfigWith_pair_neg_self`, `Dynamics.isCollisionFree_triple_zero_one_four`, `Dynamics.not_isCentralConfig_triple_zero_one_four`, `Dynamics.exists_isCentralConfig_fin_two`, `Dynamics.exists_not_isCentralConfig_fin_three`: general non-vacuity and non-tautology witnesses.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Moeckel 1990](https://doi.org/10.1007/bf02571259), *On central configurations*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Smale 1970](https://doi.org/10.1007/bf01389805), *Topology and mechanics. II*


### Brake Orbits and Symmetries of Autonomous Second-Order ODEs

`PaperLib.Dynamics.NBody.BrakeOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/BrakeOrbit.lean) · 37 public theorems · 4 definitions · 441 lines

Coordinate-free qualitative theory of autonomous second-order ordinary differential equations $\ddot{q}(t) = F(q(t))$ on arbitrary real normed vector spaces (requiring neither completeness nor finite dimensionality), together with harmonic-oscillator brake and dropped orbit witnesses:

- **Second-order ODEs and brake orbits**: `Dynamics.IsSecondOrderSolOn` with time-shift (`Dynamics.isSecondOrderSolOn_add_const`), time-reversal (`Dynamics.isSecondOrderSolOn_neg`), point-reflection time-reversal (`Dynamics.isSecondOrderSolOn_two_mul_sub`), and continuous-affine equivariance (`Dynamics.isSecondOrderSolOn_comp_affine`); brake instants `Dynamics.IsBrakeAt`, brake orbits `Dynamics.IsBrakeOrbit`, and dropped orbits `Dynamics.IsDroppedOrbit`.
- **Cauchy–Lipschitz uniqueness and brake time-reversal**: connected-open uniqueness of positions and velocities `Dynamics.eqOn_of_isSecondOrderSolOn` and global uniqueness `Dynamics.eq_of_isSecondOrderSolOn_univ`; local brake reflection of positions and velocities (`Dynamics.eq_sub_of_isBrakeAt_Ioo`, `Dynamics.deriv_add_eq_neg_deriv_sub_of_isBrakeAt_Ioo`); and global evenness of positions and oddness of velocities for dropped orbits (`Dynamics.apply_neg_eq_of_isDroppedOrbit`, `Dynamics.deriv_neg_eq_neg_of_isDroppedOrbit`).
- **Periodic brake shuttling**: half-period reflection symmetry and second brake instant (`Dynamics.half_period_add_eq_sub_of_periodic_isDroppedOrbit`, `Dynamics.isBrakeAt_half_period_of_periodic_isDroppedOrbit`), together with the period-halving criterion and minimal-period endpoint distinctness (`Dynamics.periodic_half_of_eq_zero_of_periodic_isDroppedOrbit`, `Dynamics.ne_half_period_of_minimal_period_isDroppedOrbit`).
- **Harmonic-oscillator witnesses**: positive dropped/brake witnesses `Real.cos` and `Real.sin` together with the negative witness `Dynamics.not_isDroppedOrbit_sin` separating brake orbits from dropped orbits.

**Main declarations**

- `Dynamics.IsSecondOrderSolOn`, `Dynamics.isSecondOrderSolOn_add_const`, `Dynamics.isSecondOrderSolOn_neg`, `Dynamics.isSecondOrderSolOn_two_mul_sub`, `Dynamics.isSecondOrderSolOn_comp_affine`, `Dynamics.IsBrakeAt`, `Dynamics.IsBrakeOrbit`, `Dynamics.IsDroppedOrbit`, `Dynamics.IsDroppedOrbit.isBrakeOrbit`, `Dynamics.isDroppedOrbit_add_const_of_isBrakeAt`.
- `Dynamics.eqOn_of_isSecondOrderSolOn`, `Dynamics.eq_of_isSecondOrderSolOn_univ`, `Dynamics.eq_sub_of_isBrakeAt_Ioo`, `Dynamics.deriv_add_eq_neg_deriv_sub_of_isBrakeAt_Ioo`, `Dynamics.apply_neg_eq_of_isDroppedOrbit`, `Dynamics.deriv_neg_eq_neg_of_isDroppedOrbit`.
- `Dynamics.half_period_add_eq_sub_of_periodic_isDroppedOrbit`, `Dynamics.isBrakeAt_half_period_of_periodic_isDroppedOrbit`, `Dynamics.periodic_half_of_eq_zero_of_periodic_isDroppedOrbit`, `Dynamics.ne_half_period_of_minimal_period_isDroppedOrbit`.
- `Dynamics.isSecondOrderSolOn_cos`, `Dynamics.isDroppedOrbit_cos`, `Dynamics.isBrakeOrbit_cos`, `Dynamics.isSecondOrderSolOn_sin`, `Dynamics.isBrakeOrbit_sin`, `Dynamics.not_isDroppedOrbit_sin`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Seifert 1948](https://doi.org/10.1007/bf01291002), *Periodische Bewegungen mechanischer Systeme*; [Groesen 1988](https://doi.org/10.1016/0022-247x(88)90039-x), *Analytical mini-max methods for Hamiltonian brake orbits of prescribed energy*; [Szulkin 1989](https://doi.org/10.1007/bf01446433), *An index theory and existence of multiple brake orbits for star-shaped Hamiltonian systems*


### Moment of Inertia, Unit Mass Sphere, and Scale-Invariant Configuration Measure

`PaperLib.Dynamics.NBody.ConfigurationMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/ConfigurationMeasure.lean) · 27 public theorems · 3 definitions · 711 lines

Variational theory of Newtonian central configurations via the moment of inertia $I(q) = \frac{1}{2} \|q\|_M^2$, the unit mass sphere $S$, and the scale-invariant configuration measure $I(q) U(q)^2$, building on `PaperLib.Dynamics.NBody.Basic`.

**Main declarations**

- `Dynamics.momentOfInertia`, `Dynamics.momentOfInertia_eq_pairwise_of_barycenter_eq_zero`: moment of inertia $I(q) = \frac{1}{2}\sum_k m_k \|q_k\|^2$, symmetries, and Lagrange's pairwise distance identity for centered configurations.
- `Dynamics.unitMassSphere`, `Dynamics.configMeasure`: unit mass sphere $S$ and scale-invariant configuration measure $I(q) U(q)^2$.
- `Dynamics.hasFDerivAt_momentOfInertia`, `Dynamics.hasFDerivAt_configMeasure`, `Dynamics.fderiv_configMeasure_eq_zero_iff_isCentralConfig`: Fréchet derivatives of $I$ and $I U^2$ and equivalence between centered critical points of $I U^2$ and central configurations.
- `Dynamics.exists_isMinOn_newtonianPotential_unitMassSphere`: existence of a global minimizer of $U$ on the unit mass sphere $S$ (and of $I U^2$ on all centered collision-free configurations) on any finite-dimensional nontrivial real inner-product space, together with centrality of every global minimizer.
- `Dynamics.isMinOn_unitMassSphere_pair`, `Dynamics.exists_unitMassSphere_not_isCentralConfig`: two-body minimizer and existence of non-central configurations on the unit mass sphere.

**Sources**: [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Llibre, Moeckel & Simó 2015](https://doi.org/10.1007/978-3-0348-0933-7), *Central Configurations, Periodic Orbits, and Hamiltonian Systems*; [Moeckel 1990](https://doi.org/10.1007/bf02571259), *On central configurations*; [Smale 1970](https://doi.org/10.1007/bf01389805), *Topology and mechanics. II*; [Albouy & Chenciner 1997](https://doi.org/10.1007/s002220050200), *Le problème des n corps et les distances mutuelles*


### Newtonian $N$-Body Regularity, Conservation Laws, and Subspace Invariance

`PaperLib.Dynamics.NBody.Conservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/Conservation.lean) · 53 public theorems · 2 definitions · 871 lines

Regularity, Cauchy–Lipschitz trajectory uniqueness, absence of collision-free equilibria, conservation laws (linear momentum, barycentric velocity, center-of-mass reduction, mechanical energy, and planar angular momentum), and orthocomplemented affine-subspace invariance for the Newtonian $N$-body problem on real normed and inner-product spaces:

- **Regularity, uniqueness, and absence of equilibria**: openness of collision-free configurations (`Dynamics.isOpen_setOf_isCollisionFree`), second-order ODE bridge (`Dynamics.isNewtonianSolutionOn_iff_isSecondOrderSolOn`), Galilean/isometric/permutation invariances, $C^\infty$ smoothness (`Dynamics.contDiffAt_newtonianGrad`), initial-value uniqueness (`Dynamics.IsNewtonianSolutionOn.eqOn_of_eq_of_deriv_eq`), and non-existence of equilibria (`Dynamics.newtonianGrad_ne_zero`, `Dynamics.not_isNewtonianSolutionOn_const`).
- **Center-of-mass subspace and barycentric motion**: `Dynamics.centerOfMassSubspace`, `Dynamics.sum_smul_deriv_eq_zero_of_isNewtonianSolutionOn_of_isBrakeAt`, `Dynamics.sum_smul_eq_zero_of_isNewtonianSolutionOn`, uniform barycentric motion and brake stationarity (`Dynamics.hasDerivAt_barycenter_of_isNewtonianSolutionOn`, `Dynamics.barycenter_congr_of_isNewtonianSolutionOn_of_isBrakeAt`), and barycentric reduction (`Dynamics.isNewtonianSolutionOn_sub_barycenter`).
- **Energy, planar angular momentum, and subspace invariance**: `Dynamics.newtonianEnergy_congr_of_isNewtonianSolutionOn`, `Dynamics.newtonianEnergy_neg_of_isNewtonianSolutionOn_of_isBrakeAt`, `Dynamics.planarAngularMomentum`, `Dynamics.planarAngularMomentum_congr_of_isNewtonianSolutionOn`, `Dynamics.planarAngularMomentum_eq_zero_of_isNewtonianSolutionOn_of_isBrakeAt`, and orthocomplemented affine-subspace invariance for positions and velocities (`Dynamics.mem_and_deriv_mem_submodule_of_isNewtonianSolutionOn`, `Dynamics.mem_submodule_of_isNewtonianSolutionOn`, `Dynamics.deriv_mem_submodule_of_isNewtonianSolutionOn`, `Dynamics.mem_submodule_zero_of_isNewtonianSolutionOn`).

**Main declarations**

- `Dynamics.isOpen_setOf_isCollisionFree`, `Dynamics.isNewtonianSolutionOn_iff_isSecondOrderSolOn`, `Dynamics.isNewtonianSolutionOn_univ_iff_isSecondOrderSolOn`, `Dynamics.isNewtonianSolutionOn_add_const`, `Dynamics.isNewtonianSolutionOn_neg`, `Dynamics.isNewtonianSolutionOn_add_const_vec_iff`, `Dynamics.isNewtonianSolutionOn_comp_linearIsometry_add_const`, `Dynamics.isNewtonianSolutionOn_comp_affineIsometryEquiv_iff`, `Dynamics.isNewtonianSolutionOn_comp_equiv_iff`, `Dynamics.isNewtonianSolutionOn_comp_perm_iff`.
- `Dynamics.contDiffAt_newtonianGrad`, `Dynamics.IsNewtonianSolutionOn.eqOn_of_eq_of_deriv_eq`, `Dynamics.IsNewtonianSolutionOn.eqOn_of_eq_of_deriv_apply_eq`, `Dynamics.newtonianGrad_ne_zero`, `Dynamics.not_isNewtonianSolutionOn_const`.
- `Dynamics.centerOfMassSubspace`, `Dynamics.mem_centerOfMassSubspace_iff_barycenter_eq_zero`, `Dynamics.recenter_mem_centerOfMassSubspace`, `Dynamics.sum_smul_deriv_eq_zero_of_isNewtonianSolutionOn_of_isBrakeAt`, `Dynamics.sum_smul_eq_zero_of_isNewtonianSolutionOn`, `Dynamics.hasDerivAt_barycenter_of_isNewtonianSolutionOn`, `Dynamics.barycenter_congr_of_isNewtonianSolutionOn_of_isBrakeAt`, `Dynamics.isNewtonianSolutionOn_sub_barycenter`.
- `Dynamics.newtonianEnergy_congr_of_isNewtonianSolutionOn`, `Dynamics.newtonianEnergy_neg_of_isNewtonianSolutionOn_of_isBrakeAt`, `Dynamics.planarAngularMomentum`, `Dynamics.planarAngularMomentum_newtonianGrad`, `Dynamics.hasDerivAt_planarAngularMomentum`, `Dynamics.planarAngularMomentum_congr_of_isNewtonianSolutionOn`, `Dynamics.planarAngularMomentum_eq_zero_of_isNewtonianSolutionOn_of_isBrakeAt`.
- `Dynamics.mem_and_deriv_mem_submodule_of_isNewtonianSolutionOn`, `Dynamics.mem_submodule_of_isNewtonianSolutionOn`, `Dynamics.deriv_mem_submodule_of_isNewtonianSolutionOn`, `Dynamics.mem_submodule_zero_of_isNewtonianSolutionOn`.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Dimension Persistence and Flat Dziobek Obstructions

`PaperLib.Dynamics.NBody.DimensionPersistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/DimensionPersistence.lean) · 12 public theorems · 2 definitions · 667 lines

Flags: states conjecture(s)

Coordinate-free limit persistence of affine configuration dimension for Newtonian $N$-body central configurations along convergent filters, unconditional persistence for simplex limits, collinear limits, and $N \le 4$, and canonical open-conjecture predicates for general dimension persistence and flat Dziobek configurations together with their $N \le 4$ proofs and conditional codimension-one obstruction.

**Main declarations**

- `Dynamics.exists_nontrivial_leftKer_of_tendsto_higher_dim`: upper-semicontinuity obstruction producing a non-affine left-kernel vector of `Dynamics.shiftedWintnerConley` at a lower-dimensional limit central configuration of higher-dimensional central configurations.
- `Dynamics.configDim_eq_of_tendsto_simplex`: persistence of maximal (simplex) configuration dimension $N - 1$ for arbitrary $N$.
- `Dynamics.configDim_eq_of_tendsto_collinear_limit`: persistence of configuration dimension whenever the limit central configuration is collinear (`configDim qLim ≤ 1`).
- `Dynamics.configDim_eq_of_tendsto_centralConfig_of_card_le_four`: unconditional dimension persistence for $N \le 4$.
- `Dynamics.DimensionPersistenceConjectureFor`, `Dynamics.dimensionPersistenceConjectureFor_def`: canonical open dimension-persistence conjecture for $N$-body central configurations in Euclidean space.
- `Dynamics.NoFlatDziobekConjectureFor`, `Dynamics.noFlatDziobekConjectureFor_def`: canonical open nonexistence conjecture for flat Dziobek configurations (`configDim q ≤ N - 3` and `(shiftedWintnerConley m q lam).rank = 1`).
- `Dynamics.dimensionPersistenceConjectureFor_of_le_four`, `Dynamics.noFlatDziobekConjectureFor_of_le_four`: unconditional $N \le 4$ base cases of both conjectures.
- `Dynamics.dimensionPersistence_codim_one_of_noFlatDziobek`: conditional codimension-one persistence excluding $(N - 3)$-dimensional limits of $(N - 2)$-dimensional central configurations under `Dynamics.NoFlatDziobekConjectureFor N`.
- `Dynamics.exists_tendsto_centralConfig_le_four_witness`, `Dynamics.exists_tendsto_nonCentralConfig_configDim_drop`, `Dynamics.exists_rank_one_square_fin_four`: non-vacuity and hypothesis-sharpness witnesses.

**Sources**: [Llibre, Moeckel & Simó 2015](https://doi.org/10.1007/978-3-0348-0933-7), *Central Configurations, Periodic Orbits, and Hamiltonian Systems*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Albouy, Cabral & Santos 2012](https://doi.org/10.1007/s10569-012-9431-1), *Some problems on the classical n-body problem*; [Moeckel 1990](https://doi.org/10.1007/bf02571259), *On central configurations*; [Albouy & Moeckel 2000](https://doi.org/10.1023/a:1008345830461), *The Inverse Problem for Collinear Central Configurations*


### Free-Fall Homothetic Brake Orbits, Lagrange Equilateral, and Euler Collinear Configurations

`PaperLib.Dynamics.NBody.FreeFall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/FreeFall.lean) · 39 public theorems · 9 definitions · 1,037 lines

Flags: 3 formalization caveats

Coordinate-free theory of Newtonian free-fall (dropped) homothetic brake orbits generated by unnormalized central configurations, together with Lagrange's equilateral central configurations and Euler's collinear three-body quintic classification, building on `Dynamics.IsCentralConfigWith`, `Dynamics.homotheticMotion`, `Dynamics.IsNewtonianSolutionOn`, and `Dynamics.shiftedWintnerConley` from `PaperLib.Dynamics.NBody`.

**Main declarations**

- `Dynamics.freeFallCollisionTime`, `Dynamics.freeFallCollisionTime_pos`, `Dynamics.freeFallTime`, `Dynamics.strictMonoOn_freeFallTime`, `Dynamics.freeFallScale`, `Dynamics.contDiffAt_freeFallScale`, `Dynamics.contDiffOn_freeFallScale`, `Dynamics.freeFallScale_zero`, `Dynamics.freeFallScale_neg`, `Dynamics.freeFallScale_pos`, `Dynamics.hasDerivAt_freeFallScale_zero`, `Dynamics.deriv_freeFallScale_zero`, `Dynamics.differentiableAt_freeFallScale`, `Dynamics.hasDerivAt_deriv_freeFallScale`, `Dynamics.tendsto_freeFallScale_collisionTime`, `Dynamics.tendsto_freeFallScale_neg_collisionTime`: Kepler's eccentric-anomaly parametrization and exact $C^\infty$ radial brake solution of $\ddot{r} = -\lambda / r^2$ with $r(0) = 1$, $\dot{r}(0) = 0$ on $(-T_\lambda, T_\lambda)$, where $T_\lambda = \pi / (2 \sqrt{2 \lambda})$.
- `Dynamics.freeFallOrbit`, `Dynamics.isNewtonianSolutionOn_freeFallOrbit`, `Dynamics.freeFallOrbit_zero`, `Dynamics.deriv_freeFallOrbit_zero`, `Dynamics.norm_sub_freeFallOrbit`, `Dynamics.tendsto_freeFallOrbit_collisionTime`: dropped homothetic Newtonian $N$-body trajectory collapsing from rest at $q_0$ to total collision at `Dynamics.barycenter m q₀` as $t \to T_\lambda^-$.
- `Dynamics.shiftedWintnerConley_eq_zero_of_equilateral`, `Dynamics.isCentralConfigWith_of_equilateral`, `Dynamics.equilateralTriangle2D`, `Dynamics.norm_sub_equilateralTriangle2D`, `Dynamics.isCentralConfigWith_equilateralTriangle2D`: Lagrange's unequal-mass equilateral simplex central configurations and explicit planar equilateral triangle witness.
- `Dynamics.barycenter_collinear_midpoint_equal_mass`, `Dynamics.isCentralConfigWith_collinear_midpoint_equal_mass`, `Dynamics.eulerQuinticEval`, `Dynamics.existsUnique_pos_eulerQuinticEval_eq_zero`, `Dynamics.isCentralConfig_collinear_triple_iff_eulerQuinticEval`: equal-mass midpoint Euler configuration and Euler's quintic characterization and uniqueness of collinear three-body central configurations for general positive masses.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Moeckel 1990](https://doi.org/10.1007/bf02571259), *On central configurations*; [Sundman 1913](https://doi.org/10.1007/bf02422379), *Mémoire sur le problème des trois corps*; [Moulton 1910](https://doi.org/10.2307/2007159), *The Straight Line Solutions of the Problem of N Bodies*


### Pairwise Hookean Spring Systems and Normal-Mode Brake Orbits

`PaperLib.Dynamics.NBody.HarmonicSpring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/HarmonicSpring.lean) · 48 public theorems · 3 definitions · 643 lines

Spectral normal-mode theory for pairwise quadratic Hooke spring $N$-body systems on the center-of-mass subspace `Dynamics.centerOfMassSubspace` of an arbitrary real inner-product space, together with standing-wave periodic normal-mode brake trajectories.

**Main declarations**

- `Dynamics.pairwiseSpringPotential`, `Dynamics.pairwiseSpringOp`, `Dynamics.hasFDerivAt_pairwiseSpringPotential`, `Dynamics.sum_smul_pairwiseSpringOp`, `Dynamics.pairwiseSpringOp_mem_centerOfMassSubspace`, `Dynamics.massInner_pairwiseSpringOp`, `Dynamics.massInner_pairwiseSpringOp_comm`, `Dynamics.massInner_pairwiseSpringOp_self_pos`, `Dynamics.pairwiseSpringOp_ne_nonpos_smul`, `Dynamics.pairwiseSpringOp_eq_smul_of_offDiag_const`, `Dynamics.pairwiseSpringOp_eq_smul_of_const`, `Dynamics.exists_orthonormal_eigenbasis_pairwiseSpringOp_centerOfMassSubspace`, `Dynamics.exists_eigenbasis_pairwiseSpringOp_centerOfMassSubspace`: pairwise Hooke spring potential, mass-weighted stiffness operator, Fréchet gradient identity, mass-metric symmetry, strict positive definiteness and absence of nonpositive eigenvalues on the center-of-mass subspace, closed-form uniform-spring eigenvalue, and finite-dimensional spectral eigenbasis with strictly positive modal frequencies.
- `Dynamics.harmonicModeOrbit`, `Dynamics.hasDerivAt_harmonicModeOrbit`, `Dynamics.deriv_harmonicModeOrbit_zero`, `Dynamics.hasDerivAt_deriv_harmonicModeOrbit`, `Dynamics.periodic_harmonicModeOrbit`, `Dynamics.not_periodic_harmonicModeOrbit_of_mem_Ioo`, `Dynamics.harmonicModeOrbit_pi_div`, `Dynamics.harmonicModeOrbit_pi_div_two_mul`: standing-wave normal-mode brake trajectories, minimal positive period $2\pi / \omega$, half-period inversion, and quarter-period total collision at the origin.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Meyer & Hall 1992](https://doi.org/10.1007/978-1-4757-4073-8), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Seifert 1948](https://doi.org/10.1007/bf01291002), *Periodische Bewegungen mechanischer Systeme*; [Szulkin 1989](https://doi.org/10.1007/bf01446433), *An index theory and existence of multiple brake orbits for star-shaped Hamiltonian systems*


### Homothetic Newtonian $N$-Body Solutions and Perverse Orbits

`PaperLib.Dynamics.NBody.Homothetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/Homothetic.lean) · 70 public theorems · 6 definitions · 966 lines

Coordinate-free theory of Newtonian $N$-body solutions on a subset $I \subseteq \mathbb{R}$, general-scale and self-similar homothetic solutions generated by unnormalized central configurations, and Chenciner's perverse and really perverse solutions on real normed vector spaces, building on `Dynamics.totalMass`, `Dynamics.barycenter`, `Dynamics.IsCentralConfigWith`, and `Dynamics.newtonianGrad` from `PaperLib.Dynamics.NBody.Basic`.

**Main declarations**

- `Dynamics.IsNewtonianSolutionOn`, `Dynamics.isNewtonianSolutionOn_iff_mul_mass`, `Dynamics.IsPerverseSolutionOn`, `Dynamics.IsReallyPerverseSolutionOn`, `Dynamics.IsReallyPerverseSolutionOn.isPerverseSolutionOn`: Newtonian $N$-body trajectories, force-balance equivalence, and Chenciner's perverse and really perverse solution predicates.
- `Dynamics.homotheticScale`, `Dynamics.homotheticScale_pos`, `Dynamics.hasDerivAt_homotheticScale`, `Dynamics.hasDerivAt_deriv_homotheticScale`: self-similar Kepler radial scale $r_\lambda(t) = (9\lambda / 2)^{1/3} t^{2/3}$ solving $r_\lambda''(t) = -\lambda / r_\lambda(t)^2$ on $(0, \infty)$.
- `Dynamics.homotheticMotion`, `Dynamics.barycenter_homotheticMotion`, `Dynamics.barycenter_homotheticMotion_of_eq`, `Dynamics.barycenter_homotheticMotion_eq_iff`, `Dynamics.barycenter_homotheticMotion_eq_barycenter_iff`, `Dynamics.isCollisionFree_homotheticMotion_iff`, `Dynamics.newtonianGrad_homotheticMotion`, `Dynamics.hasDerivAt_deriv_homotheticMotion_apply`, `Dynamics.homotheticCurve`, `Dynamics.homotheticCurve_eq_homotheticMotion`: general homothetic motions about an arbitrary center with time-dependent scale factor $\varphi$, their barycenter/collision/gradient scaling, and specialization to the self-similar curve `Dynamics.homotheticCurve`.
- `Dynamics.isNewtonianSolutionOn_homotheticMotion_of_eq`, `Dynamics.isNewtonianSolutionOn_homotheticMotion`, `Dynamics.exists_isCentralConfigWith_and_kepler_of_isNewtonianSolutionOn_homotheticMotion`, `Dynamics.barycenter_eq_of_isNewtonianSolutionOn_homotheticMotion`, `Dynamics.isCentralConfigWith_of_isNewtonianSolutionOn_homotheticMotion`, `Dynamics.isNewtonianSolutionOn_homotheticMotion_iff`, `Dynamics.barycenter_eq_and_eq_of_smul_sub_barycenter_eq`, `Dynamics.isPerverseSolutionOn_homotheticMotion_iff`, `Dynamics.isReallyPerverseSolutionOn_homotheticMotion_iff`, `Dynamics.not_isReallyPerverseSolutionOn_homotheticMotion_of_unique`: forward and converse Kepler-scale homothetic solution theorems and perversity / real non-perversity criteria on any nonempty open set $I \subseteq \mathbb{R}$, together with their specializations to `Dynamics.homotheticCurve` on $(0, \infty)$.
- `Dynamics.not_isPerverseSolutionOn_homotheticCurve_fin_two`, `Dynamics.isNewtonianSolutionOn_homotheticCurve_pair_neg_self`, `Dynamics.not_isPerverseSolutionOn_homotheticCurve_pair_neg_self`, `Dynamics.exists_isNewtonianSolutionOn_and_not_isPerverseSolutionOn_fin_two`, `Dynamics.exists_collisionFree_not_isNewtonianSolutionOn_fin_two`, `Dynamics.exists_isPerverseSolutionOn_and_not_isReallyPerverseSolutionOn_fin_three`: two-body non-perversity and nontrivial positive/negative witnesses on every nontrivial real normed space.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Chenciner 2004](https://doi.org/10.1007/978-1-4419-9058-7_4), *Are There Perverse Choreographies?*; [Moeckel 1990](https://doi.org/10.1007/bf02571259), *On central configurations*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*


### Binary Jacobi Trees, Lim's Orthogonal Decompositions, and Smith's Reduced Mass

`PaperLib.Dynamics.NBody.JacobiTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/JacobiTree.lean) · 109 public theorems · 31 definitions · 1,102 lines

Flags: 5 formalization caveats

Coordinate-free theory of binary Jacobi coordinate trees for the $N$-body problem over real modules, normed spaces, and inner-product spaces, building on `BinaryTreeShape` and `Dynamics.totalMass`, `Dynamics.barycenter`, `Dynamics.massInner`, `Dynamics.massNormSq`.

**Main declarations**

- `BinaryTreeShape`: `LeafNode`, `leafEquivSum`, `card_leafNode`, `leafLabel`, `leafEquivOfNodup`, `leafEquivFin`, `InternalNode`, `internalEquivUnitSum`, `card_internalNode`, `leftSubtree`, `rightSubtree`, `leafLeftAncestors`, `leafRightAncestors`, `nodeLeftAncestors`, `nodeRightAncestors`, `leftLeaves`, `rightLeaves`, `subtreeLeaves`.
- `Dynamics`: `clusterMass`, `clusterBarycenter`, `jacobiLeftMass`, `jacobiRightMass`, `jacobiReducedMass`, `jacobiCoord`, `jacobiMomentum`, `jacobiLinearEquiv`, `sum_bilinear_eq_jacobi`, `sum_mul_inner_eq_jacobi`, `sum_mul_norm_sq_eq_jacobi`, `sum_norm_sq_div_two_mul_mass_eq_jacobi`, `prod_jacobiReducedMass`, `treeReducedMass`, `smithReducedMass`, `massWeightedJacobiCoord`, `massWeightedJacobiMomentum`, `caterpillarFourTree`, `balancedFourTree`.

**Sources**: [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Lim 1991](https://doi.org/10.1007/bf00375224), *Binary trees, symplectic matrices and the Jacobi coordinates of celestial mechanics*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*


### Bidirectional Levi-Civita Trajectory Correspondence for RTBP and Hill Systems

`PaperLib.Dynamics.NBody.LeviCivitaCorrespondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/LeviCivitaCorrespondence.lean) · 19 public theorems · 3 definitions · 1,460 lines

Bidirectional correspondence between Levi-Civita regularized collision-to-collision trajectories and synodic collision-to-collision trajectories in both the planar circular restricted three-body problem (around $P_1(\mu)$) and Hill's lunar problem (around the origin), via Sundman integral time reparametrization $dt / ds = 4 \|w(s)\|^2$:

- **Forward pushforward**: maps a regularized collision-to-collision trajectory $w$ on $[0, S_{\max}]$ to a continuous synodic collision-to-collision trajectory $q$ on $[0, T_{\max}]$ ($T_{\max} > 0$) solving the synodic equations on $(0, T_{\max})$ at the prescribed Jacobi level, preserving the exact `Nat.card` of interior radial local maxima and transporting regularized reflection/swap time-reversal and sign-flip deck symmetries to synodic symmetries.
- **Reverse lift**: uses the Lagrange–Jacobi virial inequality near both collision endpoints, two-sided Sundman $r^{-1/2}$ integrability, smooth unwrapped half-angle square-root lifting, and closed-interval $C^2$ endpoint extension to lift any synodic collision-to-collision trajectory on $[0, T_{\max}]$ to a regularized collision-to-collision solution $(w, w')$ on $[0, S_{\max}]$ with unique initial launch angle $\theta_0 \in [0, \pi)$ whose pushforward recovers $q$.

**Main declarations**

- `Dynamics.leviCivitaPushTime`, `Dynamics.rtbpLeviCivitaPushOrbit`, `Dynamics.hillLeviCivitaPushOrbit`: Sundman forward time-change integral and synodic pushforward orbits for the planar RTBP and Hill systems.
- `Dynamics.rtbpLeviCivitaPushOrbit_deck_eqOn`, `Dynamics.hillLeviCivitaPushOrbit_deck_eqOn`, `Dynamics.rtbpLeviCivitaPushOrbit_refl_time_rev`, `Dynamics.hillLeviCivitaPushOrbit_refl_time_rev`, `Dynamics.hillLeviCivitaPushOrbit_swap_time_rev`: deck invariance and reflection/swap symmetry pushforward laws.
- `Dynamics.IsRTBPLeviCivitaSolutionOn.pushOrbit_collision`, `Dynamics.IsHillLeviCivitaSolutionOn.pushOrbit_collision`: forward regularized-to-synodic collision-to-collision trajectory correspondence and local-maxima `Nat.card` preservation.
- `Dynamics.exists_isRTBPLeviCivitaSolutionOn_of_collision`, `Dynamics.exists_isHillLeviCivitaSolutionOn_of_collision`: reverse synodic-to-regularized collision-to-collision trajectory lift with launch angle $\theta_0 \in [0, \pi)$.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Meyer, Hall & Offin 2009](https://doi.org/10.1007/978-0-387-09724-4), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Levi-Civita 1920](https://doi.org/10.1007/bf02404404), *Sur la régularisation du problème des trois corps*; [Sundman 1913](https://doi.org/10.1007/bf02422379), *Mémoire sur le problème des trois corps*; [Hill 1878](https://doi.org/10.2307/2369430), *Researches in the Lunar Theory*


### Planar Levi-Civita Regularization Map and Sundman Time Reparametrization

`PaperLib.Dynamics.NBody.LeviCivitaMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/LeviCivitaMap.lean) · 49 public theorems · 6 definitions · 1,025 lines

Flags: 1 formalization caveat

Planar Levi-Civita regularization on `EuclideanSpace ℝ (Fin 2)` together with singular-ODE Sundman integrability, positive integral time-change homeomorphisms, and closed-interval $C^2$ extension.

**Main declarations**

- `Dynamics.leviCivitaSq`, `Dynamics.norm_leviCivitaSq`, `Dynamics.leviCivitaSq_eq_zero_iff`, `Dynamics.leviCivitaSq_eq_iff`, `Dynamics.exists_leviCivitaSq_eq`, `Dynamics.leviCivitaSq_reflect_snd`, `Dynamics.leviCivitaSq_reflect_fst`, `Dynamics.leviCivitaSq_swap`, `Dynamics.leviCivitaDeriv`, `Dynamics.leviCivitaAdj`, `Dynamics.inner_leviCivitaDeriv_left`, `Dynamics.norm_leviCivitaDeriv_sq`, `Dynamics.norm_leviCivitaDeriv`, `Dynamics.leviCivitaAdj_leviCivitaDeriv`, `Dynamics.leviCivitaDeriv_leviCivitaAdj`, `Dynamics.hasDerivWithinAt_leviCivitaSq_comp`, `Dynamics.hasDerivAt_leviCivitaSq_comp`, `Dynamics.hasDerivAt_leviCivitaDeriv_comp`: planar Levi-Civita squaring map, symmetries, Jacobian/transpose operators, and chain rules.
- `Dynamics.eq_or_eq_neg_of_leviCivitaSq_eq`, `Dynamics.exists_hasDerivAt_leviCivitaSq_lift`: preconnected sign-uniqueness and $C^2$ unwrapped half-angle square-root lift on `Set.Ioo a b`.
- `Dynamics.intervalIntegrable_inv_sqrt_of_second_deriv_ge`, `Dynamics.intervalIntegrable_inv_sqrt_of_second_deriv_ge_nhdsLT`, `Dynamics.intervalIntegrable_inv_sqrt_of_second_deriv_ge_two_sided`, `Dynamics.sundmanTime`, `Dynamics.sundmanInv`, `Dynamics.continuousOn_sundmanInv`, `Dynamics.strictMonoOn_sundmanInv`, `Dynamics.hasDerivAt_sundmanInv`, `Dynamics.natCard_isLocalMax_comp_timeChange`, `Dynamics.exists_hasDerivWithinAt_Icc_of_bounded_second_deriv`: Sundman integrability, time-change homeomorphism, local-maxima cardinality invariance, and $C^2$ endpoint extension on `Set.Icc a b`.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Levi-Civita 1920](https://doi.org/10.1007/bf02404404), *Sur la régularisation du problème des trois corps*; [Sundman 1913](https://doi.org/10.1007/bf02422379), *Mémoire sur le problème des trois corps*


### Levi-Civita Regularization of Planar Restricted Three-Body and Hill Systems

`PaperLib.Dynamics.NBody.LeviCivitaRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/LeviCivitaRegularization.lean) · 67 public theorems · 10 definitions · 936 lines

Flags: 2 formalization caveats

Planar Levi-Civita regularization around the first primary $P_1(\mu) = (\mu, 0)$ in the circular restricted three-body problem (RTBP) and around the origin in Hill's lunar problem: regularized energies and Fréchet force gradients, adjoint pullback of synodic potential gradients, energy conservation, dihedral reflection-reversal symmetries, and Hill-region confinement.

**Main declarations**

- `Dynamics.rtbpLeviCivitaR2Sq`, `Dynamics.rtbpLeviCivitaR2`, `Dynamics.rtbpLeviCivitaEnergy`, `Dynamics.rtbpLeviCivitaForce`, `Dynamics.hasFDerivAt_four_mul_rtbpLeviCivitaEnergy`, `Dynamics.rtbpLeviCivitaForce_eq_potentialGrad`, `Dynamics.IsRTBPLeviCivitaSolutionOn`, `Dynamics.isRTBPLeviCivitaSolutionOn_of_energy_at_point`, `Dynamics.IsRTBPLeviCivitaSolutionOn.neg`, `Dynamics.IsRTBPLeviCivitaSolutionOn.planarReflX_time_rev`, `Dynamics.IsRTBPLeviCivitaSolutionOn.planarReflY_time_rev`, `Dynamics.IsRTBPLeviCivitaSolutionOn.norm_lt_of_jacobi_ge`, `Dynamics.IsRTBPLeviCivitaSolutionOn.norm_lt_inv_sqrt_two_of_eq_zero`, `Dynamics.IsRTBPLeviCivitaSolutionOn.norm_lt_inv_sqrt_two`: regularized planar RTBP around $P_1(\mu)$, Fréchet force gradient, energy conservation, symmetries, and Hill confinement.
- `Dynamics.hillLeviCivitaEnergy`, `Dynamics.hillLeviCivitaForce`, `Dynamics.hasFDerivAt_four_mul_hillLeviCivitaEnergy`, `Dynamics.hillLeviCivitaForce_eq_potentialGrad`, `Dynamics.IsHillLeviCivitaSolutionOn`, `Dynamics.isHillLeviCivitaSolutionOn_of_energy_at_point`, `Dynamics.IsHillLeviCivitaSolutionOn.neg`, `Dynamics.IsHillLeviCivitaSolutionOn.planarReflX_time_rev`, `Dynamics.IsHillLeviCivitaSolutionOn.planarReflY_time_rev`, `Dynamics.IsHillLeviCivitaSolutionOn.planarSwap_time_rev`, `Dynamics.IsHillLeviCivitaSolutionOn.norm_lt_inv_sqrt_two`: globally nonsingular regularized Hill system, symmetries (including diagonal swap time-reversal), and Hill confinement.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Meyer, Hall & Offin 2009](https://doi.org/10.1007/978-0-387-09724-4), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Levi-Civita 1920](https://doi.org/10.1007/bf02404404), *Sur la régularisation du problème des trois corps*; [Hill 1878](https://doi.org/10.2307/2369430), *Researches in the Lunar Theory*; [Sundman 1913](https://doi.org/10.1007/bf02422379), *Mémoire sur le problème des trois corps*


### Moulton's Theorem on Collinear Central Configurations

`PaperLib.Dynamics.NBody.Moulton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/Moulton.lean) · 51 public theorems · 5 definitions · 968 lines

Flags: 2 formalization caveats

F. R. Moulton's 1910 classification of collinear central configurations for the Newtonian $N$-body problem with arbitrary particle count $N \ge 2$ and positive masses $m \in (0, \infty)^N$: normalized permutation invariance, canonical sorting of collision-free tuples, positive-definite collinear second-variation Hessian quadratic form, uniqueness and scaling on the strictly increasing cone, explicit $N!$ bijections with `Equiv.Perm (Fin N)` (fixed multiplier and unit inertia sphere), and closed-form $N = 2$ and Euler $N = 3$ equal-mass configurations.

**Main declarations**

- `Dynamics.newtonianPotential_comp_equiv`, `Dynamics.massInner_comp_equiv`, `Dynamics.massNormSq_comp_equiv`, `Dynamics.massNorm_comp_equiv`, `Dynamics.sphericalNewtonianGrad_comp_equiv`, `Dynamics.isCentralConfiguration_comp_equiv_iff`, `Dynamics.isCollisionFree_iff_injective`, `Dynamics.IsCollisionFree.strictMono_comp_sort`, `Dynamics.IsCollisionFree.eq_sort_iff_strictMono`, `Dynamics.IsCollisionFree.existsUnique_strictMono_comp_perm`.
- `Dynamics.collinearHessianQuad`, `Dynamics.collinearHessianQuad_pos`, `Dynamics.collinearHessianQuad_eq_zero_iff`, `Dynamics.hasDerivAt_massInner_newtonianGrad_add_smul_real`.
- `Dynamics.eq_of_strictMono_isCentralConfigWith_real`, `Dynamics.existsUnique_strictMono_isCentralConfigWith_real`, `Dynamics.moultonConfig`, `Dynamics.strictMono_moultonConfig`, `Dynamics.barycenter_moultonConfig`, `Dynamics.isCentralConfigWith_moultonConfig`, `Dynamics.eq_moultonConfig_iff`, `Dynamics.moultonConfig_lam_scaling`, `Dynamics.moultonConfig_smul_mass`, `Dynamics.moultonConfig_comp_revPerm`, `Dynamics.eq_of_strictMono_isCentralConfiguration_real`, `Dynamics.existsUnique_strictMono_isCentralConfiguration_real`, `Dynamics.moultonSphereConfig`, `Dynamics.eq_moultonSphereConfig_iff`.
- `Dynamics.moultonCenteredEquiv`, `Dynamics.moultonSphereEquiv`, `Dynamics.finite_centered_isCentralConfigWith_real`, `Dynamics.card_centered_isCentralConfigWith_real`, `Dynamics.finite_isCentralConfiguration_real`, `Dynamics.card_isCentralConfiguration_real`.
- `Dynamics.isCentralConfigWith_triple_neg_zero_self`, `Dynamics.moultonConfig_const_fin_two`, `Dynamics.moultonSphereConfig_const_fin_two`, `Dynamics.moultonConfig_const_fin_three`, `Dynamics.moultonSphereConfig_const_fin_three`.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Moulton 1910](https://doi.org/10.2307/2007159), *The Straight Line Solutions of the Problem of N Bodies*; [Smale 1970](https://doi.org/10.1007/bf01389805), *Topology and mechanics. II*; [Albouy & Moeckel 2000](https://doi.org/10.1023/a:1008345830461), *The Inverse Problem for Collinear Central Configurations*


### Power-Law Central Configurations and Centered Cospherical Systems

`PaperLib.Dynamics.NBody.PowerLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/PowerLaw.lean) · 95 public theorems · 6 definitions · 1,195 lines

Flags: 2 formalization caveats

Coordinate-free theory of homogeneous $\alpha$-power-law potentials, mass-metric gradients, unnormalized power-law central configurations, and centered cospherical power-law central configurations for the $N$-body problem on real normed and inner-product spaces, building on `Dynamics.totalMass`, `Dynamics.barycenter`, `Dynamics.IsCollisionFree`, `Dynamics.massInner`, `Dynamics.massNormSq`, `Dynamics.newtonianPotential`, `Dynamics.newtonianGrad`, `Dynamics.IsCentralConfigWith`, and `Dynamics.IsCentralConfig` from `PaperLib.Dynamics.NBody.Basic`.

**Main declarations**

- `Dynamics.powerLawPotential`, `Dynamics.powerLawPotential_one`, `Dynamics.powerLawPotential_pos`, `Dynamics.two_mul_powerLawPotential_eq_sum_erase`, `Dynamics.powerLawGrad`, `Dynamics.powerLawGrad_one`, `Dynamics.sum_smul_powerLawGrad`: homogeneous $\alpha$-power-law potential and mass-metric gradient, $\alpha = 1$ specializations, positivity, double-sum formula, and Newton's third law.
- `Dynamics.powerLawPotential_smul_abs`, `Dynamics.powerLawGrad_smul_abs`, `Dynamics.powerLawPotential_comp_linearIsometry`, `Dynamics.powerLawGrad_comp_linearIsometry`, `Dynamics.powerLawPotential_comp_equiv`, `Dynamics.powerLawGrad_comp_equiv`, `Dynamics.massInner_powerLawGrad_self`, `Dynamics.massInner_powerLawGrad_sub_barycenter`: dilation, linear-isometry, permutation, and mass-scaling laws, plus Euler's homogeneity identity.
- `Dynamics.IsPowerLawCentralConfigWith`, `Dynamics.IsPowerLawCentralConfig`, `Dynamics.isPowerLawCentralConfigWith_one`, `Dynamics.isPowerLawCentralConfig_one`, `Dynamics.IsPowerLawCentralConfigWith.unique_lam`, `Dynamics.isPowerLawCentralConfigWith_iff_mul_mass`, `Dynamics.isPowerLawCentralConfigWith_iff_pairwise`, `Dynamics.IsPowerLawCentralConfigWith.lam_eq_mul_div_massNormSq`, `Dynamics.IsPowerLawCentralConfigWith.lam_pos`: unnormalized power-law central configurations, multiplier uniqueness/formula/positivity, and symmetry invariances.
- `Dynamics.IsCenteredCosphericalPowerLawCentralConfigWith`, `Dynamics.IsCenteredCosphericalPowerLawCentralConfig`, `Dynamics.IsCenteredCosphericalPowerLawCentralConfigWith.inv_smul_sub`, `Dynamics.isCenteredCosphericalPowerLawCentralConfigWith_inv_smul_sub_iff`, `Dynamics.isCenteredCosphericalPowerLawCentralConfig_comp_linearIsometry_iff`, `Dynamics.isCenteredCosphericalPowerLawCentralConfig_comp_equiv_iff`, `Dynamics.inner_sub_unit_right`, `Dynamics.sum_div_rpow_eq_two_mul_div_of_unit_sphere`, `Dynamics.isCenteredCosphericalPowerLawCentralConfigWith_zero_one_iff`: centered cospherical systems, unit-sphere normalization, invariances, and unit-sphere automatic centering.
- `Dynamics.not_isCenteredCosphericalPowerLawCentralConfig_fin_one`, `Dynamics.isCenteredCosphericalPowerLawCentralConfigWith_pair_neg_self`, `Dynamics.isCenteredCosphericalPowerLawCentralConfig_pair_neg_self`, `Dynamics.not_isCenteredCosphericalPowerLawCentralConfig_fin_two_of_ne`, `Dynamics.exists_isCenteredCosphericalPowerLawCentralConfig_fin_two`: small-$N$ obstructions and antipodal two-body witnesses.

**Sources**: [Llibre, Moeckel & Simó 2015](https://doi.org/10.1007/978-3-0348-0933-7), *Central Configurations, Periodic Orbits, and Hamiltonian Systems*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Diacu, Pérez-Chavela & Santoprete 2006](https://doi.org/10.1016/j.na.2005.10.023), *Central configurations and total collisions for quasihomogeneous -body problems*; [Cors, Hall & Roberts 2014](https://doi.org/10.1016/j.physd.2014.05.003), *Uniqueness results for co-circular central configurations for power-law potentials*; [Álvarez–Ramírez, Santos & Vidal 2013](https://doi.org/10.1007/s10884-013-9306-5), *On Co-Circular Central Configurations in the Four and Five Body-Problems for Homogeneous Force Law*


### Single Pyramidal and Bi-Pyramidal Newtonian Central Configurations

`PaperLib.Dynamics.NBody.Pyramidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/Pyramidal.lean) · 57 public theorems · 9 definitions · 1,498 lines

Coordinate-free definitions, structural dimension bounds, symmetry invariances, and explicit spatial realization and separation theorems for single pyramidal, bi-pyramidal, opposite-side bi-pyramidal, and same-side bi-pyramidal central configurations of the Newtonian $N$-body problem, building on `Dynamics.IsCentralConfig` from `PaperLib.Dynamics.NBody.Basic`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.NBody.IsSinglePyramidalCentralConfig`: positive-mass single pyramidal central configurations with a $2$-dimensional affine base plane spanned by the non-apex bodies and one off-plane apex.
- `PaperLib.Dynamics.NBody.IsBiPyramidalCentralConfig`: positive-mass bi-pyramidal central configurations with a $2$-dimensional affine base plane spanned by the non-apex bodies and two distinct off-plane apices.
- `PaperLib.Dynamics.NBody.IsOppositeSideBiPyramidalCentralConfig`, `PaperLib.Dynamics.NBody.IsSameSideBiPyramidalCentralConfig`: positive-mass coordinate-free opposite-side and same-side bi-pyramidal central configurations inside a $3$-dimensional affine subspace $H$ containing the base plane $P$ and both apices.

**Main results**

- `PaperLib.Dynamics.NBody.IsSinglePyramidalCentralConfig.three_le`, `PaperLib.Dynamics.NBody.IsSinglePyramidalCentralConfig.finrank_affineSpan_eq_three`, `PaperLib.Dynamics.NBody.IsBiPyramidalCentralConfig.three_le`, `PaperLib.Dynamics.NBody.IsBiPyramidalCentralConfig.three_le_finrank_affineSpan`: minimum body counts ($4$ for single pyramidal, $5$ for bi-pyramidal) and $3$-dimensional span bounds.
- `PaperLib.Dynamics.NBody.inner_sub_mul_inner_sub_congr`, `PaperLib.Dynamics.NBody.inner_sub_mul_inner_sub_eq_of_subspace`, `PaperLib.Dynamics.NBody.IsOppositeSideBiPyramidalCentralConfig.isBiPyramidalCentralConfig`, `PaperLib.Dynamics.NBody.IsSameSideBiPyramidalCentralConfig.isBiPyramidalCentralConfig`, `PaperLib.Dynamics.NBody.isOppositeSideBiPyramidalCentralConfig_iff_of_finrank_eq_three`, `PaperLib.Dynamics.NBody.isSameSideBiPyramidalCentralConfig_iff_of_finrank_eq_three`: basepoint and unit-normal invariance, bi-pyramidal inclusions, and $3$-dimensional ambient characterizations.
- `PaperLib.Dynamics.NBody.isSinglePyramidalCentralConfig_comp_equiv_iff`, `PaperLib.Dynamics.NBody.isSinglePyramidalCentralConfig_add_const_iff`, `PaperLib.Dynamics.NBody.isSinglePyramidalCentralConfig_smul_iff`, `PaperLib.Dynamics.NBody.isSinglePyramidalCentralConfig_smul_mass_iff`, `PaperLib.Dynamics.NBody.isSinglePyramidalCentralConfig_comp_linearIsometry_iff`, `PaperLib.Dynamics.NBody.isBiPyramidalCentralConfig_comp_equiv_iff`, `PaperLib.Dynamics.NBody.isOppositeSideBiPyramidalCentralConfig_comp_equiv_iff`, `PaperLib.Dynamics.NBody.isSameSideBiPyramidalCentralConfig_comp_equiv_iff`: physical symmetry invariances under permutations, translations, nonzero dilations, positive mass rescalings, and linear isometries.
- `PaperLib.Dynamics.NBody.exists_isCentralConfig_not_isSinglePyramidalCentralConfig`, `PaperLib.Dynamics.NBody.exists_isCentralConfig_not_isBiPyramidalCentralConfig`, `PaperLib.Dynamics.NBody.exists_isCentralConfig_not_isOppositeSideBiPyramidalCentralConfig`, `PaperLib.Dynamics.NBody.exists_isCentralConfig_not_isSameSideBiPyramidalCentralConfig`, `PaperLib.Dynamics.NBody.exists_isCentralConfig_not_isPyramidal_fin_five`, `PaperLib.Dynamics.NBody.exists_isSinglePyramidalCentralConfig_fin_four`, `PaperLib.Dynamics.NBody.exists_isSinglePyramidal_not_isBiPyramidal_fin_four`, `PaperLib.Dynamics.NBody.exists_isOppositeSideBiPyramidalCentralConfig_fin_six`, `PaperLib.Dynamics.NBody.exists_isBiPyramidalCentralConfig_fin_six`, `PaperLib.Dynamics.NBody.exists_isOppositeSide_not_isSingle_not_isSameSide_fin_six`, `PaperLib.Dynamics.NBody.exists_isSameSideBiPyramidalCentralConfig_fin_five`: general separations from central configurations, $5$-body centered square, regular tetrahedron, regular octahedron, and $5$-body triangular same-side bipyramid witnesses in $\mathbb{R}^3$.

**Sources**: [Llibre, Moeckel & Simó 2015](https://doi.org/10.1007/978-3-0348-0933-7), *Central Configurations, Periodic Orbits, and Hamiltonian Systems*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Fayçal 1996](https://doi.org/10.1090/s0002-9939-96-03135-8), *On the classification of pyramidal central configurations*; [Zhang & Zhou 2001](https://doi.org/10.1016/s0375-9601(01)00140-2), *Double pyramidal central configurations*; [Battye, Gibbons & Sutcliffe 2003](https://doi.org/10.1098/rspa.2002.1061), *Central configurations in three dimensions*


### Synodic Planar Restricted Three-Body and Hill Systems

`PaperLib.Dynamics.NBody.RestrictedThreeBody` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/RestrictedThreeBody.lean) · 128 public theorems · 30 definitions · 1,259 lines

Flags: 6 formalization caveats

Planar circular restricted three-body problem (RTBP) and Hill's lunar problem on `EuclideanSpace ℝ (Fin 2)` in rotating synodic coordinates: planar symmetries and curve derivatives, synodic RTBP potential and Fréchet gradient, Jacobi conservation and Hill-region confinement, synodic time-reversal symmetry, classification of the five Lagrange equilibria (`Nat.card = 5`), Hill's lunar system with double reflection symmetry and two equilibria (`Nat.card = 2`) at critical Jacobi constant $3^{4/3}$, and the $\mu \to 1^-$ blow-up limit.

**Main declarations**

- `Dynamics.planarVec`, `Dynamics.norm_sq_eq_coords`, `Dynamics.planarJ`, `Dynamics.planarReflX`, `Dynamics.planarReflY`, `Dynamics.planarSwap`, `Dynamics.hasDerivWithinAt_planarVec_iff`, `Dynamics.hasDerivAt_planarVec_iff`: planar Euclidean operations and curve derivatives.
- `Dynamics.rtbpPrimary1`, `Dynamics.rtbpPrimary2`, `Dynamics.rtbpPotential`, `Dynamics.rtbpPotential_eq_barycentric`, `Dynamics.rtbpPotentialGrad`, `Dynamics.hasFDerivAt_rtbpPotential`, `Dynamics.rtbpJacobi`, `Dynamics.rtbpHillRegion`, `Dynamics.IsRTBPSolutionOn`, `Dynamics.rtbpJacobi_congr_on`, `Dynamics.IsRTBPSolutionOn.rtbpJacobi_derivWithin_congr`, `Dynamics.IsRTBPSolutionOn.rtbpJacobi_deriv_congr`, `Dynamics.IsRTBPSolutionOn.planarReflX_time_rev`: synodic RTBP calculus and conservation.
- `Dynamics.IsRTBPEquilibrium`, `Dynamics.rtbpTriangularL4`, `Dynamics.rtbpTriangularL5`, `Dynamics.existsUnique_rtbpCollinearL2`, `Dynamics.existsUnique_rtbpCollinearL1`, `Dynamics.existsUnique_rtbpCollinearL3`, `Dynamics.rtbpCollinearL1`, `Dynamics.rtbpCollinearL2`, `Dynamics.rtbpCollinearL3`, `Dynamics.natCard_rtbpEquilibrium`: the five Lagrange equilibria.
- `Dynamics.hillPotential`, `Dynamics.hillPotentialGrad`, `Dynamics.hasFDerivAt_hillPotential`, `Dynamics.hillJacobi`, `Dynamics.planarHillRegion`, `Dynamics.IsHillSolutionOn`, `Dynamics.IsHillSolutionOn.planarReflX_time_rev`, `Dynamics.IsHillSolutionOn.planarReflY_time_rev`, `Dynamics.IsHillEquilibrium`, `Dynamics.hillL1`, `Dynamics.hillL2`, `Dynamics.hillCriticalJacobi`, `Dynamics.isHillEquilibrium_iff`, `Dynamics.natCard_hillEquilibrium`, `Dynamics.tendsto_rtbpPotential_rescaled_hillPotential`: planar Hill system, symmetries, equilibria, and $\mu \to 1^-$ scaling limit.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Hill 1878](https://doi.org/10.2307/2369430), *Researches in the Lunar Theory*; [Jorba & Masdemont 1999](https://doi.org/10.1016/s0167-2789(99)00042-1), *Dynamics in the center manifold of the collinear points of the restricted three body problem*; [Gómez, Koon, Lo et al. 2004](https://doi.org/10.1088/0951-7715/17/5/002), *Connecting orbits and invariant manifolds in the spatial restricted three-body problem*; [Wisdom 1980](https://doi.org/10.1086/112778), *The resonance overlap criterion and the onset of stochastic behavior in the restricted three-body problem*


### Sequential (Caterpillar) $N$-Body Jacobi Coordinates and Kinetic Decoupling

`PaperLib.Dynamics.NBody.SequentialJacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/SequentialJacobi.lean) · 67 public theorems · 14 definitions · 875 lines

Flags: 2 formalization caveats

Sequential (left-comb / caterpillar) Jacobi coordinates for the $N$-body problem, the $N \times (N - 1)$ matrix $\mathbb{B}$ (Silvestre-Brac et al., 2010), its invertible $N \times N$ barycentric completion, mass-weighted orthogonality, the bridge to `PaperLib.Dynamics.NBody.JacobiTree`, and decoupling of the relative kinetic operator.

**Main declarations (`Dynamics`)**

- `caterpillarTree`, `caterpillarTree_one`, `caterpillarTree_four`, `caterpillarTree_leafLabels_nodup`, `mem_caterpillarTree_leafLabels`, `numBranches_caterpillarTree`, `caterpillarTreeInternalEquiv`, `mem_leftLeaves_caterpillarTreeInternalEquiv_symm`, `mem_rightLeaves_caterpillarTreeInternalEquiv_symm`, `seqJacobiPartialSum`, `seqJacobiScale`, `seqJacobiB`, `seqJacobiBFull`, `seqJacobiBFullInv`, `seqJacobiBFullInv_mul_seqJacobiBFull`, `seqJacobiBFull_mul_inv`, `isUnit_det_seqJacobiBFull`, `det_seqJacobiBFull_ne_zero`, `sum_mul_seqJacobiB_eq_zero`, `sum_mul_seqJacobiB_mul_seqJacobiB`, `seqJacobiWeightedCoord`, `seqJacobiWeightedMomentum`, `sub_barycenter_eq_sum_seqJacobiB_smul`, `pair_diff_eq_sum_seqJacobiB_sub`, `jacobiLeftMass_caterpillarTree`, `jacobiRightMass_caterpillarTree`, `jacobiReducedMass_caterpillarTree`, `massWeightedJacobiCoord_caterpillarTree`, `massWeightedJacobiMomentum_caterpillarTree`, `sum_mul_inner_eq_seqJacobi`, `sum_mul_norm_sq_eq_seqJacobi`, `sum_norm_sq_div_two_mul_mass_sub_totalMass_eq_seqJacobi`, `nBodyRelKineticOp`, `nBodyRelKineticOp_comp_seqJacobiWeightedCoord`, `sum_laplacian_update_eq_laplacian_piLp`, `nBodyRelKineticOp_piLp`, `seqJacobiB_three_unequal`, `det_seqJacobiBFull_three_unequal`, `nBodyRelKineticOp_three_unequal_norm_sq`.

**Sources**: [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Lim 1991](https://doi.org/10.1007/bf00375224), *Binary trees, symplectic matrices and the Jacobi coordinates of celestial mechanics*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*


### Planar $N$-Body Shape Space, Congruence Symmetries, and the Jacobi–Hopf Map

`PaperLib.Dynamics.NBody.ShapeSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/ShapeSpace.lean) · 44 public theorems · 13 definitions · 729 lines

Flags: 1 formalization caveat

Coordinate-free and complex-analytic geometry of the planar $N$-body shape space (with scale retained), spatial symmetry fixed-point loci (rotational freeness, involutive rotations, general-position affine rigidity, and affine reflections), and the planar three-body Jacobi–Hopf shape projection together with its exact submersion failure at total collision $0$.

**Main declarations**

- `Dynamics.OrientedCongruent`, `Dynamics.orientedCongruenceSetoid`, `Dynamics.ShapeSpace`, `Dynamics.toShapeSpace`, `Dynamics.orientedCongruent_iff_exists_rotation_sub_barycenter`, `Dynamics.orientedCongruent_iff_exists_rotation_of_barycenter_eq`, `Dynamics.orientedCongruent_iff_exists_rotation_of_barycenter_eq_zero`: planar oriented congruence, the shape-space quotient, and barycentric reduction of oriented congruence.
- `Dynamics.forall_rotation_eq_self_iff`, `Dynamics.not_isCollisionFree_of_forall_rotation_add_eq_self`, `Dynamics.rotation_trans_self_eq_refl_iff`, `Dynamics.angle_eq_pi_of_rotation_sq_eq_refl_of_ne_zero`, `Dynamics.affineMap_eq_id_of_fixes_triangle`: freeness of $\mathrm{SO}(2)$ away from total collision, classification of involutive planar rotations, and affine rigidity on affinely independent planar triangles.
- `Dynamics.affineSubspaceReflection`, `Dynamics.affineSubspaceReflection_involutive`, `Dynamics.affineSubspaceReflection_eq_self_iff`: orthogonal reflection across an affine subspace $p_0 + K$ and its fixed-point locus.
- `Dynamics.standardHopf`, `Dynamics.standardHopf_eq_iff`, `Dynamics.surjective_fderiv_standardHopf_iff`, `Dynamics.jacobiFirst`, `Dynamics.jacobiSecond`, `Dynamics.planarThreeBodyHopf`, `Dynamics.jacobiEquiv`, `Dynamics.planarThreeBodyHopf_eq_iff_toShapeSpace_eq`, `Dynamics.surjective_fderiv_planarThreeBodyHopf_centered_iff`: the standard planar Hopf map, three-body Jacobi coordinates, centered Jacobi–Hopf shape projection on `Dynamics.centerOfMassSubspace`, and exact submersion theorem characterizing total collision $0$ as the unique critical point on the center-of-mass subspace.

**Sources**: [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Llibre, Moeckel & Simó 2015](https://doi.org/10.1007/978-3-0348-0933-7), *Central Configurations, Periodic Orbits, and Hamiltonian Systems*; [Richard Montgomery 2015](https://doi.org/10.4169/amer.math.monthly.122.04.299), *The Three-Body Problem and the Shape Sphere*; [Montgomery 2002](https://doi.org/10.1007/s00205-002-0211-z), *Infinitely Many Syzygies*; [Albouy & Chenciner 1997](https://doi.org/10.1007/s002220050200), *Le problème des n corps et les distances mutuelles*


### Wintner–Conley and Shifted Wintner–Conley Matrices

`PaperLib.Dynamics.NBody.WintnerConley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NBody/WintnerConley.lean) · 45 public theorems · 5 definitions · 1,464 lines

Flags: 2 formalization caveats

Coordinate-free theory of configuration dimension, the Wintner–Conley matrix $W(m, q)$ and shifted Wintner–Conley matrix $Z(m, q, \lambda)$, the rank–dimension inequality $\mathrm{rank}\, Z + d \le N - 1$, Conley's collinear rank equality and positive-semidefiniteness theorem, the Albouy–Moeckel trace identity and equilateral simplex characterization, the perpendicular-bisector collinearity obstruction, and upper semicontinuity of matrix rank over $\mathbb{R}$.

**Main declarations**

- `Matrix.rank_le_of_tendsto`: upper semicontinuity of matrix rank along a convergent filter.
- `Dynamics.configDim`, `Dynamics.configDim_le_card_sub_one`, `Dynamics.configDim_add_const`, `Dynamics.configDim_comp_equiv`, `Dynamics.configDim_smul_ne_zero`, `Dynamics.configDim_eq_zero_iff`, `Dynamics.configDim_le_one_iff`, `Dynamics.configDim_comp_linearIsometry`, `Dynamics.eventually_le_configDim_of_tendsto`, `Dynamics.configDim_le_of_tendsto`: configuration dimension, symmetries, and semicontinuity.
- `Dynamics.wintnerConleyMatrix`, `Dynamics.barycentricProjMatrix`, `Dynamics.shiftedWintnerConley`, `Dynamics.isSymm_shiftedWintnerConley_mul_diagonal`, `Dynamics.dotProduct_vecMul_shiftedWintnerConley_mul`: Wintner–Conley matrices, symmetry of $Z \, \mathrm{diag}(m)$, and the discrete Dirichlet bilinear form.
- `Dynamics.isCentralConfigWith_iff_vecMul_shiftedWintnerConley`, `Dynamics.rank_shiftedWintnerConley_add_configDim_le`, `Dynamics.exists_nontrivial_leftKer_iff`: left-kernel characterization and rank–dimension bound.
- `Dynamics.shiftedWintnerConley_diag_add_sub_offdiag_nonneg`, `Dynamics.shiftedWintnerConley_diag_add_sub_offdiag_eq_zero_iff`, `Dynamics.trace_shiftedWintnerConley_nonneg`, `Dynamics.trace_shiftedWintnerConley_eq_zero_iff`, `Dynamics.shiftedWintnerConley_eq_zero_iff_equilateral`, `Dynamics.affineIndependent_of_equilateral`, `Dynamics.configDim_eq_of_equilateral`: Albouy–Moeckel trace positivity, equilateral characterization, and full-dimensionality.
- `Dynamics.not_exists_nontrivial_leftKer_of_collinear`, `Dynamics.rank_shiftedWintnerConley_of_collinear`, `Dynamics.posSemidef_shiftedWintnerConley_mul_diagonal_of_collinear`: Conley's collinear rigidity, rank equality, and unconditional positive semidefiniteness of $Z \, \mathrm{diag}(m)$.
- `Dynamics.not_subconfig_collinear_of_noncollinear_centralConfig`: perpendicular-bisector obstruction preventing $(N - 1)$ collinear bodies in a non-collinear central configuration.
- `Dynamics.exists_equilateral_shiftedWintnerConley_eq_zero`, `Dynamics.exists_collinear_nonCentralConfig`, `Dynamics.exists_collinear_posSemidef_shiftedWintnerConley_ne_zero`, `Dynamics.exists_not_posSemidef_shiftedWintnerConley_mul_diagonal`: positive and negative witnesses across nontrivial real inner-product spaces.

**Sources**: [Llibre, Moeckel & Simó 2015](https://doi.org/10.1007/978-3-0348-0933-7), *Central Configurations, Periodic Orbits, and Hamiltonian Systems*; [Saari 2005](https://doi.org/10.1090/cbms/104), *Collisions, Rings, and Other Newtonian N-Body Problems*; [Moeckel 1990](https://doi.org/10.1007/bf02571259), *On central configurations*; [Albouy & Moeckel 2000](https://doi.org/10.1023/a:1008345830461), *The Inverse Problem for Collinear Central Configurations*; [Albouy & Chenciner 1997](https://doi.org/10.1007/s002220050200), *Le problème des n corps et les distances mutuelles*


