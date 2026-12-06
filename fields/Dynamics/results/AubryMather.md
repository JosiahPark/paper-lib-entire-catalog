# Aubry Mather

Area `PaperLib.Dynamics.AubryMather` of DeepMind's PaperLib: 11 modules, 372 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActionKernel` | 7 | Action Kernel Regularity and Weak KAM–Viscosity Equivalence |
| `ClarkeSubdifferential` | 8 | Clarke Generalized Directional Derivatives on Riemannian Manifolds |
| `Legendre` | 64 | Fiberwise `C²` Legendre–Fenchel Duality |
| `ManePotential` | 29 | Weak KAM Synthesis, Mañé's Potential, and Global Minimizing Curves |
| `MatherAubrySets` | 23 | Tangent-Bundle Mañé, Aubry, and Mather Sets and Quotient Pseudometric |
| `TonelliHamiltonian` | 51 | Periodic `C²` Tonelli Hamiltonians, Lagrangians, and Tonelli's Existence Theorem |
| `TonelliRegularity` | 9 | Tonelli–Weierstrass Regularity and A Priori `C²` Bounds |
| `Torus` | 78 | Euclidean Torus Covering, Lattice Periodicity, and Descent |
| `TwistActionMinimizers` | 44 | Discrete Variational Action, Aubry Crossing, and Mather's Lipschitz Lemma |
| `VanishingDiscount` | 29 | Continuous Closed Measures, Mather Measures, and DFIZ Vanishing-Discount Selection |
| `ViscosityCell` | 30 | Periodic Hamilton–Jacobi Viscosity Cell and Discounted Theory |

### Action Kernel Regularity and Weak KAM–Viscosity Equivalence

`PaperLib.Dynamics.AubryMather.ActionKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/ActionKernel.lean) · 7 public theorems · 0 definitions · 866 lines

Regularity of the minimal action kernel `Dynamics.minimalAction` for periodic `C²` Tonelli Lagrangians on `EuclideanSpace ℝ (Fin d)` and Fathi's equivalence between periodic viscosity solutions of the Hamilton–Jacobi cell equation and fixed points of the backward Lax–Oleinik semigroup:

- Identification of `Dynamics.backwardLaxOleinik` with the min-plus convolution against `Dynamics.minimalAction` (`IsTonelliLagrangian.backwardLaxOleinik_eq_iInf_minimalAction`).
- Uniform semiconcavity, uniform Lipschitz continuity on bounded velocity cones, joint continuity, and quadratic short-time discrete-action approximation for `Dynamics.minimalAction`.
- Fathi's equivalence between `Dynamics.IsPeriodicViscosityCellSolution` and backward Lax–Oleinik invariance (`IsTonelliHamiltonian.isPeriodicViscosityCellSolution_iff_backwardLaxOleinik`), yielding uniqueness of Mañé's critical value / effective Hamiltonian (`IsTonelliHamiltonian.eq_of_isPeriodicViscosityCellSolution`).

**Main declarations**

- `Dynamics.IsTonelliLagrangian.backwardLaxOleinik_eq_iInf_minimalAction`: representation of `backwardLaxOleinik L t u y` as `⨅ x, (u x + minimalAction L t x y)`.
- `Dynamics.IsTonelliLagrangian.minimalAction_uniform_semiconcave`: uniform `O(τ⁻¹)` semiconcavity of `minimalAction L τ` in each endpoint on bounded velocity cones for `τ ∈ (0, 1]`.
- `Dynamics.IsTonelliLagrangian.minimalAction_uniform_lipschitz`: uniform Lipschitz continuity of `minimalAction L τ` in each endpoint on bounded velocity cones for `τ ∈ (0, 1]`.
- `Dynamics.IsTonelliLagrangian.minimalAction_continuous`: joint continuity of `(x, y) ↦ minimalAction L τ x y` for every `τ > 0`.
- `Dynamics.IsTonelliLagrangian.minimalAction_sub_discrete_le`: uniform `O(τ²)` comparison between `minimalAction L τ x y` and the discrete action `τ * L (x, τ⁻¹ • (y - x))`.
- `Dynamics.IsTonelliHamiltonian.isPeriodicViscosityCellSolution_iff_backwardLaxOleinik`: Fathi's equivalence between periodic viscosity cell solutions and backward Lax–Oleinik invariance.
- `Dynamics.IsTonelliHamiltonian.eq_of_isPeriodicViscosityCellSolution`: uniqueness of the effective Hamiltonian / Mañé critical constant `c`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*; [Fathi & Siconolfi 2004](https://doi.org/10.1007/s00526-004-0271-z), *PDE aspects of Aubry-Mather theory for quasiconvex Hamiltonians*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*


### Clarke Generalized Directional Derivatives on Riemannian Manifolds

`PaperLib.Dynamics.AubryMather.ClarkeSubdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/ClarkeSubdifferential.lean) · 8 public theorems · 1 definitions · 581 lines

Develops Clarke's generalized directional derivative `Dynamics.clarkeDirectionalDeriv` on smooth finite-dimensional Riemannian manifolds without boundary, establishing vanishing at zero tangent velocities, global Lipschitz norm bounds, domination of classical manifold differentials at points of differentiability, upper bounds by `fenchelLagrangianBundle I H + criticalValue I H` for critical stationary viscosity subsolutions, local slope-bound extraction, and joint upper semicontinuity on `TangentBundle I M`.

**Main declarations**

- `Dynamics.clarkeDirectionalDeriv`, `Dynamics.clarkeDirectionalDeriv_def`, `Dynamics.clarkeDirectionalDeriv_apply`, `Dynamics.clarkeDirectionalDeriv_zero_vel`: Clarke's generalized directional derivative on `TangentBundle I M` and vanishing on the zero section.
- `Dynamics.exists_clarkeDirectionalDeriv_slope_bound_lt`: local chart difference-quotient bound from a strict upper bound on `clarkeDirectionalDeriv I u z`.
- `Dynamics.clarkeDirectionalDeriv_le_mul_norm`: Lipschitz norm bound `|clarkeDirectionalDeriv I u z| ≤ K * ‖z.2‖`.
- `Dynamics.le_clarkeDirectionalDeriv_of_hasMFDerivAt`: classical directional derivative bound `p z.2 ≤ clarkeDirectionalDeriv I u z` at differentiability points.
- `Dynamics.clarkeDirectionalDeriv_le_fenchelLagrangian_add`: subsolution calibration inequality `clarkeDirectionalDeriv I u z ≤ fenchelLagrangianBundle I H z + criticalValue I H`.
- `Dynamics.upperSemicontinuous_clarkeDirectionalDeriv`: joint upper semicontinuity of `clarkeDirectionalDeriv I u` on `TangentBundle I M`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Fathi & Siconolfi 2004](https://doi.org/10.1007/s00526-004-0271-z), *PDE aspects of Aubry-Mather theory for quasiconvex Hamiltonians*


### Fiberwise `C²` Legendre–Fenchel Duality

`PaperLib.Dynamics.AubryMather.Legendre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/Legendre.lean) · 64 public theorems · 7 definitions · 904 lines

Flags: 1 formalization caveat

This module develops single-fiber and parametric `C²` Legendre–Fenchel duality on a finite-dimensional real inner product space `E`, supporting Aubry–Mather and Tonelli Hamiltonian theory:

- Local uniform convexity (`Dynamics.IsLocallyUniformlyConvex`), superlinearity (`Dynamics.IsSuperlinear`), and the real-valued Fenchel conjugate (`Dynamics.fenchelDual`), together with nontrivial positive and negative witnesses.
- Single-fiber `C²` Legendre–Fenchel regularity: second-order Taylor and monotonicity bounds on balls, global strict convexity and injectivity of `gradient f`, coercive attainment and `Dynamics.legendreInv`, Young–Fenchel duality with exact equality characterization, invertibility of the Hessian `fderiv ℝ (gradient f) p`, `C¹` regularity of `legendreInv f` via the Inverse Function Theorem, `C²` regularity and `gradient (fenchelDual f) = legendreInv f`, preservation of local uniform convexity and superlinearity, and exact biconjugacy `fenchelDual (fenchelDual f) = f`.
- Parametric `C²` Legendre–Fenchel regularity for `H : E × E → ℝ`: the Legendre Lagrangian (`Dynamics.fenchelLagrangian`), inverse Legendre momentum (`Dynamics.legendreMomentum`), `C¹` regularity of the global Legendre diffeomorphism, the envelope theorem for `fderiv ℝ (fenchelLagrangian H)`, `C²` regularity of `fenchelLagrangian H`, exact biconjugacy bridges to `Dynamics.tonelliDualHamiltonian` and `TauCeti.legendreHamiltonian`, and the momentum tilting identity.

**Main declarations**

- `Dynamics.IsLocallyUniformlyConvex`, `Dynamics.IsSuperlinear`, `Dynamics.fenchelDual`: single-fiber convexity, superlinearity, and Fenchel conjugate with nontrivial witnesses.
- `Dynamics.legendreInv`, `Dynamics.gradient_legendreInv`, `Dynamics.legendreInv_gradient`, `Dynamics.inner_le_add_fenchelDual`, `Dynamics.inner_eq_add_fenchelDual_iff`: Legendre inverse and Young–Fenchel duality.
- `Dynamics.inner_fderiv_gradient_eq_iteratedFDeriv`, `Dynamics.fderivGradientEquiv`, `Dynamics.contDiff_legendreInv`, `Dynamics.hasFDerivAt_fenchelDual`, `Dynamics.gradient_fenchelDual`, `Dynamics.contDiff_fenchelDual`, `Dynamics.isLocallyUniformlyConvex_fenchelDual`, `Dynamics.isSuperlinear_fenchelDual`, `Dynamics.fenchelDual_fenchelDual`: single-fiber `C²` Legendre regularity and biconjugacy.
- `Dynamics.fenchelLagrangian`, `Dynamics.legendreMomentum`, `Dynamics.contDiff_fiberGradientMap`, `Dynamics.contDiff_legendreMomentum`, `Dynamics.hasFDerivAt_fenchelLagrangian`, `Dynamics.contDiff_fenchelLagrangian`, `Dynamics.tonelliDualHamiltonian_fenchelLagrangian`, `Dynamics.legendreHamiltonian_fenchelLagrangian`, `Dynamics.fenchelLagrangian_tilt`: parametric `C²` Legendre duality, bridges, and momentum tilting.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*


### Weak KAM Synthesis, Mañé's Potential, and Global Minimizing Curves

`PaperLib.Dynamics.AubryMather.ManePotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/ManePotential.lean) · 29 public theorems · 5 definitions · 732 lines

Develops the Weak KAM synthesis, Mañé's critical potential, and global minimizing curves on compact finite-dimensional smooth Riemannian manifolds without boundary for continuous, fiberwise convex, fiberwise superlinear Hamiltonians:

- synthesis of stationary viscosity subsolutions, domination subsolutions, backward infinite calibrated curves, Lax–Oleinik invariance, and Peierls barrier / Aubry compactness;
- Mañé's critical potential `Dynamics.manePotential` with subsolution domination, triangle inequality, Peierls domination, diagonal vanishing, Lipschitz continuity, and subsolution regularity;
- globally calibrated, semi-static, and static curves together with `Dynamics.projectedManeSet` and the inclusion `Dynamics.projectedAubrySet I H ⊆ Dynamics.projectedManeSet I H`.

**Main declarations**

- `Dynamics.weakKam_calibration_subsolution`, `Dynamics.weakKam_subsolution_domination_iff`, `Dynamics.peierlsBarrier_triangle_and_aubry_compact`: Weak KAM synthesis theorems.
- `Dynamics.manePotential`, `Dynamics.manePotential_def`, `Dynamics.manePotential_apply`, `Dynamics.sub_le_manePotential_of_isStationaryHJSubsolution`, `Dynamics.manePotential_le_minimalAction_add`, `Dynamics.manePotential_triangle`, `Dynamics.manePotential_le_peierlsBarrier`, `Dynamics.manePotential_nonneg_self`, `Dynamics.manePotential_self_eq_zero`, `Dynamics.manePotential_lipschitzWith`, `Dynamics.continuous_manePotential`, `Dynamics.isStationaryHJSubsolution_manePotential`: Mañé's critical action potential and its regularity and domination properties.
- `Dynamics.IsGlobalCalibratedCurve`, `Dynamics.isGlobalCalibratedCurve_def`, `Dynamics.isGlobalCalibratedCurve_iff`, `Dynamics.IsSemiStaticCurve`, `Dynamics.isSemiStaticCurve_def`, `Dynamics.isSemiStaticCurve_iff`, `Dynamics.IsStaticCurve`, `Dynamics.isStaticCurve_def`, `Dynamics.isStaticCurve_iff`, `Dynamics.projectedManeSet`, `Dynamics.projectedManeSet_def`, `Dynamics.mem_projectedManeSet_iff`, `Dynamics.IsGlobalCalibratedCurve.isSemiStaticCurve`, `Dynamics.IsStaticCurve.isSemiStaticCurve`, `Dynamics.IsStaticCurve.isGlobalCalibratedCurve`, `Dynamics.IsStaticCurve.mem_projectedAubrySet`, `Dynamics.exists_isStaticCurve_of_mem_projectedAubrySet`, `Dynamics.projectedAubrySet_subset_projectedManeSet`, `Dynamics.projectedManeSet_nonempty`: global minimizing curves and the projected Mañé set.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Mañé 1996](https://doi.org/10.1088/0951-7715/9/2/002), *Generic properties and problems of minimizing measures of Lagrangian systems*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)84777-5), *Solutions KAM faibles conjuguées et barrières de Peierls*; [Fathi & Siconolfi 2004](https://doi.org/10.1007/s00526-004-0271-z), *PDE aspects of Aubry-Mather theory for quasiconvex Hamiltonians*


### Tangent-Bundle Mañé, Aubry, and Mather Sets and Quotient Pseudometric

`PaperLib.Dynamics.AubryMather.MatherAubrySets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/MatherAubrySets.lean) · 23 public theorems · 4 definitions · 1,461 lines

Develops the tangent-bundle Aubry set `Dynamics.aubrySet`, the tangent-bundle Mañé set `Dynamics.maneSet`, Mather's symmetrized Peierls pseudometric `Dynamics.matherQuotientDist`, the Aubry–Mather quotient equivalence relation `Dynamics.matherQuotientSet`, the full inclusion chain `Dynamics.matherSet I H ⊆ Dynamics.aubrySet I H ⊆ Dynamics.maneSet I H`, and concrete strict-inclusion and non-vacuity witnesses on the circle `S¹`.

**Main declarations**

- `Dynamics.aubrySet`, `Dynamics.aubrySet_def`, `Dynamics.mem_aubrySet_iff`, `Dynamics.maneSet`, `Dynamics.maneSet_def`, `Dynamics.mem_maneSet_iff`: tangent-bundle Aubry and Mañé sets.
- `Dynamics.matherQuotientDist`, `Dynamics.matherQuotientDist_def`, `Dynamics.matherQuotientDist_apply`, `Dynamics.matherQuotientDist_symm`, `Dynamics.matherQuotientSet`, `Dynamics.matherQuotientSet_def`, `Dynamics.mem_matherQuotientSet_iff`, `Dynamics.matherQuotientSet_symm`, `Dynamics.matherQuotientDist_nonneg`, `Dynamics.matherQuotientDist_triangle`, `Dynamics.matherQuotientDist_self_eq_zero_iff`, `Dynamics.mem_projectedAubrySet_of_matherQuotientDist_eq_zero`, `Dynamics.matherQuotientSet_refl`, `Dynamics.matherQuotientSet_trans`: Mather's symmetrized Peierls pseudometric and the quotient equivalence relation on `projectedAubrySet I H`.
- `Dynamics.isClosed_aubrySet`, `Dynamics.isCompact_aubrySet`, `Dynamics.matherMeasure_support_subset_aubrySet`, `Dynamics.matherSet_subset_aubrySet`, `Dynamics.aubrySet_subset_maneSet`, `Dynamics.matherAubry_inclusions`: compactness and the full Mather–Aubry–Mañé inclusion hierarchy.
- `Dynamics.aubry_mane_peierls_witness`: concrete non-vacuity and strict-inclusion witness on `S¹`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*; [Mañé 1996](https://doi.org/10.1088/0951-7715/9/2/002), *Generic properties and problems of minimizing measures of Lagrangian systems*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)84777-5), *Solutions KAM faibles conjuguées et barrières de Peierls*


### Periodic `C²` Tonelli Hamiltonians, Lagrangians, and Tonelli's Existence Theorem

`PaperLib.Dynamics.AubryMather.TonelliHamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/TonelliHamiltonian.lean) · 51 public theorems · 6 definitions · 1,061 lines

Flags: 1 formalization caveat

Periodic `C²` Tonelli Hamiltonian and Lagrangian theory on `EuclideanSpace ℝ (Fin d)`, variational minimal action `ℰ_τ(x, y)` over absolutely continuous curves, and Tonelli's existence theorem.

**Main declarations**

- `Dynamics.IsTonelliHamiltonian`, `Dynamics.IsTonelliLagrangian`: periodic `C²`, locally uniformly convex, uniformly superlinear Hamiltonians and Lagrangians, strip `C²` bounds, affine minorants, tilting, fiberwise convexity, and Legendre–Fenchel correspondence.
- `Dynamics.IsAdmissibleActionCurve`, `Dynamics.admissibleActionValueSet`, `Dynamics.minimalAction`, `Dynamics.tiltedMinimalAction`: admissible AC curves, minimal action, segment bound, shift invariance, and tilting identity.
- `Dynamics.IsTonelliLagrangian.exists_isAdmissibleActionCurve_eq_minimalAction`: Tonelli's existence theorem for absolutely continuous action minimizers.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*; [Fathi & Siconolfi 2004](https://doi.org/10.1007/s00526-004-0271-z), *PDE aspects of Aubry-Mather theory for quasiconvex Hamiltonians*


### Tonelli–Weierstrass Regularity and A Priori `C²` Bounds

`PaperLib.Dynamics.AubryMather.TonelliRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/TonelliRegularity.lean) · 9 public theorems · 5 definitions · 1,470 lines

Unconditional `C²` regularity, Erdmann energy conservation, Euler–Lagrange equations, and uniform a priori velocity and acceleration bounds for periodic `C²` Tonelli Lagrangians on `EuclideanSpace ℝ (Fin d)` and their variational minimal action `Dynamics.minimalAction`:

- Lower action bound and min-plus convolution / dynamic programming concatenation of `minimalAction` (`mul_le_minimalAction`, `minimalAction_add`, `exists_minimalAction_add_eq`).
- Erdmann energy conservation (`exists_ae_lagrangianEnergy_eq_const`), Du Bois-Reymond bootstrap, full unconditional `C²` regularity and Euler–Lagrange equations for every absolutely continuous minimizer (`contDiffOn_two_of_isMinimizer`, `eulerLagrange_of_isMinimizer`, `exists_c2_minimizer`), and uniform a priori velocity/acceleration bounds (`exists_apriori_c2_bound`).
- Admissibility of piecewise-`C¹` curves (`isAdmissibleActionCurve_of_isPiecewiseC1On`).

**Main declarations**

- `Dynamics.IsTonelliLagrangian.mul_le_minimalAction`, `Dynamics.IsTonelliLagrangian.minimalAction_add`, `Dynamics.IsTonelliLagrangian.exists_minimalAction_add_eq`: global lower bound, min-plus convolution property, and attainment for `minimalAction`.
- `Dynamics.IsTonelliLagrangian.exists_ae_lagrangianEnergy_eq_const`, `Dynamics.IsTonelliLagrangian.contDiffOn_two_of_isMinimizer`, `Dynamics.IsTonelliLagrangian.eulerLagrange_of_isMinimizer`, `Dynamics.IsTonelliLagrangian.exists_apriori_c2_bound`, `Dynamics.IsTonelliLagrangian.exists_c2_minimizer`: unconditional Tonelli–Weierstrass `C²` regularity, Euler–Lagrange equation, energy conservation, and uniform a priori `C²` bounds.
- `Dynamics.isAdmissibleActionCurve_of_isPiecewiseC1On`: every piecewise-`C¹` curve is an admissible action curve.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*


### Euclidean Torus Covering, Lattice Periodicity, and Descent

`PaperLib.Dynamics.AubryMather.Torus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/Torus.lean) · 78 public theorems · 9 definitions · 823 lines

This module provides the canonical covering-space interface between the Euclidean space `EuclideanSpace ℝ (Fin d)` (with its Euclidean `L²` norm `‖·‖`) and the unit torus `UnitAddTorus (Fin d) = (ℝ / ℤ)^d`, bridging `TauCeti.UnitAddTorus` and coordinatewise `ℤ`-periodicity (`Dynamics.IsZPeriodic`).

**Main declarations**

- `Dynamics.intLatticeVec`, `Dynamics.intShift`: integer lattice vectors in `EuclideanSpace ℝ (Fin d)` and isometric lattice translations.
- `Dynamics.IsLatticePeriodic`, `Dynamics.isLatticePeriodic_iff_isZPeriodic`, `Dynamics.IsPhaseLatticePeriodic`: lattice periodicity for configuration-space and phase-space functions, together with closure rules and non-vacuity witnesses.
- `Dynamics.toUnitAddTorus`, `Dynamics.isOpenQuotientMap_toUnitAddTorus`, `Dynamics.fundamentalCube`, `Dynamics.torusToFundamental`: the open quotient covering map onto `UnitAddTorus (Fin d)`, the half-open fundamental cube `[0, 1)^d`, and its measurable section.
- `Dynamics.descendLatticePeriodic`, `Dynamics.descendPhasePeriodic`, `Dynamics.IsPhaseLatticePeriodic.exists_bound_on_ball`: descent of lattice-periodic functions to `UnitAddTorus (Fin d)` and uniform bounds on bounded-velocity strips.
- `Dynamics.IsLatticePeriodic.exists_isMaxOn_univ`, `Dynamics.IsLatticePeriodic.exists_isMinOn_univ`, `Dynamics.IsLatticePeriodic.uniformContinuous_of_continuous`, `Dynamics.abs_sub_le_of_isLatticePeriodic_lipschitz`, `Dynamics.exists_subseq_tendstoUniformly_of_isLatticePeriodic_lipschitz`: compactness, oscillation bounds, and Arzelà–Ascoli sequential compactness for periodic Lipschitz families.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; Munkres 2000, *Topology*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*; [Fathi & Siconolfi 2004](https://doi.org/10.1007/s00526-004-0271-z), *PDE aspects of Aubry-Mather theory for quasiconvex Hamiltonians*


### Discrete Variational Action, Aubry Crossing, and Mather's Lipschitz Lemma

`PaperLib.Dynamics.AubryMather.TwistActionMinimizers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/TwistActionMinimizers.lean) · 44 public theorems · 7 definitions · 769 lines

Flags: 1 formalization caveat

This module develops the discrete variational foundation for Aubry–Mather theory of exact area-preserving monotone twist maps `F : ℝ × ℝ → ℝ × ℝ` with generating function `twistGeneratingFunction F S : ℝ → ℝ → ℝ`. It establishes `2π`-periodicity laws, finite-segment and `(p, q)`-periodic variational actions, the discrete Euler–Lagrange correspondence between stationary configurations and bi-infinite orbits of `F`, descent of `F` to the cylinder `UnitAddCircle × ℝ`, Aubry's crossing and swap inequalities, and Mather's `C¹` Lipschitz momentum estimate for ordered stationary configurations. All results are proved using standard Lean axioms.

**Main declarations**

- `Dynamics.IsExactMonotoneTwistMap.fst_add_int_mul_two_pi`, `Dynamics.IsExactMonotoneTwistMap.snd_add_int_mul_two_pi`, `Dynamics.IsExactMonotoneTwistMap.potential_add_int_mul_two_pi`, `Dynamics.IsExactMonotoneTwistMap.twistFiberInv_add_int_mul_two_pi`, `Dynamics.IsExactMonotoneTwistMap.twistGeneratingFunction_add_int_mul_two_pi`, `Dynamics.IsExactMonotoneTwistMap.strictMono_twistFiberInv_snd`: integer-periodicity laws and fiberwise strict monotonicity.
- `Dynamics.twistSegmentAction`, `Dynamics.twistPeriodicLift`, `Dynamics.twistPeriodicAction`, `Dynamics.twistOrbitMomentum`: finite-segment discrete variational action, `(p, q)`-periodic lifts and action functional, and canonical orbit momenta.
- `Dynamics.IsTwistActionMinimizer`, `Dynamics.IsTwistStationaryConfig`, `Dynamics.IsTwistActionMinimizer.isTwistStationaryConfig`, `Dynamics.IsExactMonotoneTwistMap.isTwistStationaryConfig_iff_orbit`: action-minimizing and stationary configurations and their discrete Euler–Lagrange equivalence with `F`-orbits.
- `Dynamics.twistCylinderMap`, `Dynamics.IsExactMonotoneTwistMap.twistCylinderMap_coe`, `Dynamics.IsExactMonotoneTwistMap.continuous_twistCylinderMap`, `Dynamics.twistCylinderMap_chirikovStandardMap_eq_standardMapTorus`: continuous descent of an exact monotone twist map to `UnitAddCircle × ℝ` and compatibility with `standardMapTorus`.
- `Dynamics.IsExactMonotoneTwistMap.aubryCrossing_inequality`, `Dynamics.IsExactMonotoneTwistMap.aubrySwap_step_le`, `Dynamics.IsExactMonotoneTwistMap.aubrySwap_step_lt`, `Dynamics.IsExactMonotoneTwistMap.aubrySwap_action_le`, `Dynamics.IsExactMonotoneTwistMap.aubrySwap_action_lt`, `Dynamics.IsExactMonotoneTwistMap.deriv_snd_twistGeneratingFunction_antitone_fst`, `Dynamics.IsExactMonotoneTwistMap.abs_sub_twistOrbitMomentum_le_of_le`: Aubry's crossing inequality, swap monotonicity, mixed-partial antitonicity, and Mather's `C¹` Lipschitz graph lemma.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Mather 1982](https://doi.org/10.1016/0040-9383(82)90023-4), *Existence of quasi-periodic orbits for twist homeomorphisms of the annulus*; [Bangert 1988](https://doi.org/10.1007/978-3-322-96656-8_1), *Mather sets for twist maps and geodesics on tori*


### Continuous Closed Measures, Mather Measures, and DFIZ Vanishing-Discount Selection

`PaperLib.Dynamics.AubryMather.VanishingDiscount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/VanishingDiscount.lean) · 29 public theorems · 8 definitions · 1,299 lines

This module develops continuous closed (holonomic) probability measures, continuous Mather minimizing measures, discounted curve occupation measures, and the Davini–Fathi–Iturriaga– Zavidovique (DFIZ) vanishing-discount selection theorem on `UnitAddTorus (Fin d) × ℝ^d`:

- Continuous closed (holonomic) probability measures with compact velocity support (`Dynamics.IsClosedPhaseMeasure`) and continuous Mather minimizing measures (`Dynamics.IsMatherMeasure`), together with `[NeZero d]` positive and negative witnesses and the lower action bound `-c ≤ ∫ L dμ` for every closed phase measure.
- Discounted occupation measures (`Dynamics.discountedCurveMeasure`) supported along backward bounded-velocity curves on `(-∞, 0]`, their support containment, expectation formulas, and integration-by-parts identity against `C¹` periodic gradients.
- Uniform `L^∞` and Lipschitz bounds for periodic discounted viscosity solutions `u_δ + c / δ`, Mather-measure inequalities, subsolution lower bounds along calibrated curves, Prokhorov weak-* compactness of discounted occupation measures to Mather measures, and the DFIZ selection theorem (`Dynamics.IsTonelliHamiltonian.exists_tendstoUniformly_discounted_add_const`, `Dynamics.IsTonelliHamiltonian.tendstoUniformly_discounted_add_effectiveHamiltonian`).

**Main declarations**

- `Dynamics.IsClosedPhaseMeasure`, `Dynamics.isClosedPhaseMeasure_dirac_zero`, `Dynamics.not_isClosedPhaseMeasure_dirac_single`: continuous closed phase measures and witnesses.
- `Dynamics.IsMatherMeasure`, `Dynamics.isMatherMeasure_half_norm_sq_dirac_zero`, `Dynamics.not_isMatherMeasure_half_norm_sq_dirac_zero_neg_one`, `Dynamics.not_isMatherMeasure_half_norm_sq_dirac_single`, `Dynamics.IsTonelliHamiltonian.neg_le_integral_of_isClosedPhaseMeasure`: continuous Mather minimizing measures and the action lower bound `-c ≤ ∫ L dμ`.
- `Dynamics.discountedExpMeasure`, `Dynamics.discountedCurveMeasureRaw`, `Dynamics.isProbabilityMeasure_discountedCurveMeasureRaw`, `Dynamics.discountedCurveMeasure`, `Dynamics.support_discountedCurveMeasure_subset`, `Dynamics.integral_discountedCurveMeasure`, `Dynamics.integral_grad_discountedCurveMeasure`: discounted occupation measures along curves.
- `Dynamics.IsTonelliHamiltonian.exists_abs_discounted_add_div_le`, `Dynamics.IsTonelliHamiltonian.exists_lipschitz_discounted`, `Dynamics.IsTonelliHamiltonian.integral_discounted_add_div_le_zero_of_isMatherMeasure`, `Dynamics.IsTonelliHamiltonian.sub_integral_le_discounted_add_div`, `Dynamics.exists_subseq_tendsto_discountedCurveMeasure`, `Dynamics.IsTonelliHamiltonian.isMatherMeasure_of_tendsto_discountedCurveMeasure`, `Dynamics.matherMaximalSubsolution`, `Dynamics.IsTonelliHamiltonian.tendstoUniformly_discounted_add_effectiveHamiltonian`, `Dynamics.IsTonelliHamiltonian.exists_tendstoUniformly_discounted_add_const`: DFIZ vanishing- discount selection theorem and its variational characterization.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Davini, Fathi, Iturriaga & Zavidovique 2016](https://doi.org/10.1007/s00222-016-0648-6), *Convergence of the solutions of the discounted Hamilton-Jacobi equation*; [Mather 1991](https://doi.org/10.1007/bf02571383), *Action minimizing invariant measures for positive definite Lagrangian systems*; [Mañé 1996](https://doi.org/10.1088/0951-7715/9/2/002), *Generic properties and problems of minimizing measures of Lagrangian systems*


### Periodic Hamilton–Jacobi Viscosity Cell and Discounted Theory

`PaperLib.Dynamics.AubryMather.ViscosityCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AubryMather/ViscosityCell.lean) · 30 public theorems · 5 definitions · 1,128 lines

Periodic Hamilton–Jacobi viscosity cell and discounted theory on `EuclideanSpace ℝ (Fin d)`, bridging `Dynamics.IsHJViscositySolution` and `Dynamics.backwardLaxOleinik`: dual-coordinate bridge (`hamToDual`), cell & discounted viscosity predicates with `[NeZero d]` witnesses, uniform Lipschitz regularity, smooth periodic mollification & AC action bounds, Crandall–Ishii–Lions doubling comparison and uniqueness, uniform stability & vanishing-discount limit, and backward Lax–Oleinik upper semicontinuity & evolutive comparison.

**Main declarations**

- `Dynamics.hamToDual`, `Dynamics.isHJViscositySubsolution_hamToDual_iff`, `Dynamics.isHJViscositySupersolution_hamToDual_iff`: dual-coordinate bridge to `Dynamics.IsHJViscositySolution`.
- `Dynamics.IsDiscountedHJSubsolution`, `Dynamics.IsDiscountedHJSupersolution`, `Dynamics.IsPeriodicViscosityCellSolution`, `Dynamics.IsPeriodicDiscountedViscositySolution`: periodic cell and discounted Hamilton–Jacobi viscosity predicates with `[NeZero d]` witnesses.
- `Dynamics.lipschitz_of_isHJViscositySubsolution`, `Dynamics.lipschitz_of_isDiscountedHJSubsolution`, `Dynamics.exists_smooth_approx_subsolution`, `Dynamics.sub_le_action_of_isHJViscositySubsolution`: Lipschitz regularity, smooth periodic mollification, and absolutely continuous curve action bounds.
- `Dynamics.le_of_isDiscountedHJSubsolution_supersolution`, `Dynamics.eq_of_isPeriodicDiscountedViscositySolution`: Crandall–Ishii–Lions doubling comparison and uniqueness for periodic discounted viscosity solutions.
- `Dynamics.isPeriodicViscosityCellSolution_of_tendstoUniformly_discounted`, `Dynamics.upperSemicontinuousOn_backwardLaxOleinik`, `Dynamics.backwardLaxOleinik_add_mul_le_of_isHJViscositySupersolution`: vanishing-discount stability and evolutive Lax–Oleinik comparison.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Fathi & Siconolfi 2004](https://doi.org/10.1007/s00526-004-0271-z), *PDE aspects of Aubry-Mather theory for quasiconvex Hamiltonians*; [Davini, Fathi, Iturriaga & Zavidovique 2016](https://doi.org/10.1007/s00222-016-0648-6), *Convergence of the solutions of the discounted Hamilton-Jacobi equation*; [Fathi 1997](https://doi.org/10.1016/s0764-4442(97)87883-4), *Théorème KAM faible et théorie de Mather sur les systèmes lagrangiens*


