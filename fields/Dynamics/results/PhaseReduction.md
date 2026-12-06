# Phase Reduction

Area `PaperLib.Dynamics.PhaseReduction` of DeepMind's PaperLib: 11 modules, 515 public theorems, 72 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArealVelocity` | 86 | Simple Bivector Norm, Planar Wedge Calculus, Swept Areal Velocity, and Equants |
| `DelayedCharacteristic` | 34 | Delayed Coupled-Pair Characteristic Quasipolynomials and Root Localization |
| `DelayedLocking` | 49 | Delayed Phase-Locked Solutions and First-Fourier-Mode Reduction |
| `DelayedReduction` | 24 | Delayed Phase Reduction, Orbit Time-Rescaling, and Malkin Adjoint Duality |
| `DelayedSmallDelay` | 13 | Small-Delay Spectral Correspondence and Frequency Uniqueness |
| `DelayedSpectrum` | 22 | Spectral Stability Trichotomy and Zero-Root Multiplicity for Delayed Pairs |
| `Isochrons` | 44 | Asymptotic Phase, Isochrons, Phase Reduction, and Affine Covariance |
| `ModulationPhaseSpace` | 52 | Input-Output Modulations, Instantaneous Gain, and Modulation Phase Space |
| `OttAntonsen` | 70 | Ott--Antonsen Manifold Fixed Points and Lorentzian Self-Consistency |
| `PeriodicAverage` | 44 | Periodic Averaging and Kuramoto Order Parameter |
| `PhaseLocking` | 77 | Periodic-Forcing Phase Locking, Adler Equation, and Coupled Oscillator Networks |

### Simple Bivector Norm, Planar Wedge Calculus, Swept Areal Velocity, and Equants

`PaperLib.Dynamics.PhaseReduction.ArealVelocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/ArealVelocity.lean) · 86 public theorems · 10 definitions · 812 lines

Flags: 4 formalization caveats

This module develops reusable real inner-product geometry and integral-variance infrastructure for swept areal velocity, orthogonal dimension augmentation, and areal-uniformity equants in `Dynamics`:

1. **Simple bivector norm and 2D planar wedge**: Lagrange's simple-bivector squared norm $\|u \wedge v\|^2 = \|u\|^2 \|v\|^2 - \langle u, v \rangle^2$ and norm $\|u \wedge v\|$ on real inner-product spaces, orthogonal $L^2$-product augmentation on `WithLp 2 (E × F)`, the signed planar wedge $u \wedge v = u_1 v_2 - u_2 v_1$ on $\mathbb{R} \times \mathbb{R}$, and planar Leibniz differentiation and central-force vanishing rules.
2. **Swept areal velocity, mean, variance, and normalized variance**: pointwise swept areal velocity $A(t) = \frac{1}{2} \|(x^* - x(t)) \wedge v(t)\|$, time-averaged mean $\bar{A}_T$, variance $\mathrm{Var}_T(A)$, normalized areal variance $V_T(x^*) = \mathrm{Var}_T(A) / \bar{A}_T^2$, orthogonal augmentation identities, and strict positivity of variance for non-constant continuous swept areal velocity.
3. **Areal-uniformity equants and optimal non-uniformity**: global minimizers `IsEquantOn`, zero-variance positive-mean optimal equants `IsOptimalEquant`, optimal non-uniformity $\inf_{x^* \in S} V_T(x^*)$, compact and finite-set existence, subsingleton uniqueness, and nontrivial unit-circle witnesses on `WithLp 2 (ℝ × ℝ)`.

**Main declarations**

- `Dynamics.bivectorNormSq`, `Dynamics.bivectorNorm`, `Dynamics.bivectorNormSq_nonneg`, `Dynamics.bivectorNormSq_prodL2_zero_right`, `Dynamics.bivectorNormSq_sub_prodL2_zero_right`.
- `Dynamics.planarWedge`, `Dynamics.sq_planarWedge`, `Dynamics.bivectorNormSq_toLp_prod_eq_sq_planarWedge`, `Dynamics.bivectorNorm_toLp_prod_eq_abs_planarWedge`, `HasDerivAt.planarWedge`, `HasDerivAt.planarWedge_sub_left`, `Dynamics.planarWedge_sub_accel_eq_zero_of_const`, `Dynamics.planarWedge_sub_eq_zero_of_smul`, `Dynamics.planarWedge_sub_const_of_accel_eq_zero`.
- `Dynamics.sweptArealVelocity`, `Dynamics.meanArealVelocity`, `Dynamics.arealVelocityVariance`, `Dynamics.normalizedArealVariance`, `Dynamics.four_mul_sq_sweptArealVelocity_prodL2_zero_right`, `Dynamics.sweptArealVelocity_toLp_eq_half_abs_planarWedge`, `Dynamics.arealVelocityVariance_pos_of_continuousOn_of_ne`, `Dynamics.normalizedArealVariance_pos_of_continuousOn_of_ne`.
- `Dynamics.IsEquantOn`, `Dynamics.IsOptimalEquant`, `Dynamics.optimalEquantNonUniformity`, `Dynamics.IsEquantOn.normalizedArealVariance_eq`, `Dynamics.IsOptimalEquant.isEquantOn`, `Dynamics.isOptimalEquant_of_sweptArealVelocity_eq_const`, `Dynamics.exists_isEquantOn_of_isCompact`, `Dynamics.exists_isEquantOn_coe_finset`, `Dynamics.unique_isEquantOn_of_subsingleton`, `Dynamics.existsUnique_isEquantOn_of_isCompact`.
- `Dynamics.isOptimalEquant_unitCircle_zero`, `Dynamics.isEquantOn_unitCircle_zero`, `Dynamics.normalizedArealVariance_unitCircle_one_zero`, `Dynamics.not_isOptimalEquant_unitCircle_one_zero`, `Dynamics.not_isEquantOn_unitCircle_one_zero`, `Dynamics.exists_isOptimalEquant_witness`, `Dynamics.exists_not_isOptimalEquant_witness`.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*


### Delayed Coupled-Pair Characteristic Quasipolynomials and Root Localization

`PaperLib.Dynamics.PhaseReduction.DelayedCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/DelayedCharacteristic.lean) · 34 public theorems · 4 definitions · 829 lines

This module develops the characteristic quasipolynomial and foundational root-localization theory for two delay-coupled phase oscillators: $$\Delta_{a,b}(z; \eta) = z^2 + \eta(a + b)z + \eta^2 a b \bigl(1 - \mathrm{e}^{-2z}\bigr).$$

**Main declarations**

- `Dynamics.delayedPairCharQuasipoly`: the characteristic quasipolynomial $\Delta_{a,b}(z; \eta)$, together with its `_def`, `_apply`, symmetry, factorization, conjugation, real/imaginary decomposition, interval-integral representation, and first and second complex derivatives.
- `Dynamics.IsScaledDelayedPairSol`, `Dynamics.IsDelayedPairSol`, `Dynamics.isScaledDelayedPairSol_iff_isDelayedPairSol`, `Dynamics.delayedPairCharMatrix`, `Dynamics.det_delayedPairCharMatrix`, `Dynamics.isScaledDelayedPairSol_exp_iff`, `Dynamics.exists_ne_zero_isScaledDelayedPairSol_exp_iff`: delay-rescaled and unscaled linear delay-differential systems and equivalence of nontrivial exponential modes with $\Delta_{a,b}(z; \eta) = 0$.
- `Dynamics.delayedPairCharQuasipoly_eq_zero_of_mul_eq_zero`, `Dynamics.delayedPairCharQuasipoly_mul_eq_zero_add_neg`, `Dynamics.delayedPairCharQuasipoly_mul_eq_zero_add_eq_zero`, `Dynamics.delayedPairCharQuasipoly_mul_eq_zero_add_pos`: degenerate coupling ($a b = 0$) root classification.
- `Dynamics.exists_pos_real_root_of_mul_pos_add_neg`, `Dynamics.exists_pos_real_root_of_mul_neg_add_nonpos`, `Dynamics.exists_pos_real_root_of_mul_neg_add_pos_crit_neg`: intermediate-value existence of strictly positive real roots for $\eta > 0$.
- `Dynamics.re_le_zero_of_mul_pos_add_pos`, `Dynamics.re_le_zero_of_mul_neg_add_pos_crit_nonneg`: left-half-plane spectral bounds for $\eta \ge 0$.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Yeung & Strogatz 1999](https://doi.org/10.1103/physrevlett.82.648), *Time Delay in the Kuramoto Model of Coupled Oscillators*


### Delayed Phase-Locked Solutions and First-Fourier-Mode Reduction

`PaperLib.Dynamics.PhaseReduction.DelayedLocking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/DelayedLocking.lean) · 49 public theorems · 7 definitions · 1,063 lines

This module formalizes phase-locked solutions, existence and negative-slope multiplicity, linearized stability, and first-Fourier-mode (Kuramoto--Sakaguchi) reduction for delay-coupled limit-cycle oscillators:

1. **Delayed phase-reduced pair, locking existence, multiplicity & linearized stability** (`\label{thm:dl-phase-lock-existence}`): `Dynamics.IsDelayedPhasePairSol`, `Dynamics.phaseLockedPhase`, `Dynamics.delayedPhaseLockResidual`, `Dynamics.isDelayedPhasePairSol_phaseLocked_iff`, `Dynamics.delayedPhaseLockResidual_iff_sub`, locking-tongue existence `Dynamics.exists_phase_lock_diff_iff`, unconditional intermediate-value existence of in-phase ($\psi = 0$) and anti-phase ($\psi = \pi$) collective frequencies (`Dynamics.exists_constPhase_freq_of_periodic`, `Dynamics.exists_inPhase_freq_of_periodic`, `Dynamics.exists_antiPhase_freq_of_periodic`), out-of-phase pairing symmetries (`Dynamics.delayedPhaseLockResidual_neg`, `Dynamics.delayedPhaseLockResidual_two_pi_sub`), negative-slope multiplicity (`Dynamics.exists_three_inPhase_freq_of_deriv_lt`, `Dynamics.exists_three_antiPhase_freq_of_deriv_lt`), first-order linearization remainder `Dynamics.hasDerivAt_delayedPhasePair_linearization_remainder`, and spectral stability equivalences (`Dynamics.isSpectrallyStableDelayedPhaseLock_iff`, `Dynamics.isSpectrallyStableDelayedPair_inPhase_iff`, `Dynamics.exists_pos_real_root_inPhase_iff`).
2. **First-Fourier-mode reduction & Kuramoto--Sakaguchi stability** (`\label{thm:dl-first-fourier}`): `Dynamics.firstFourierCoupling`, `Dynamics.kuramotoSakaguchiCoupling`, `Dynamics.kuramotoSakaguchiCoupling_eq_firstFourierCoupling`, `Dynamics.firstFourier_phaseLock_iff`, `Dynamics.firstFourier_inPhase_iff`, `Dynamics.firstFourier_antiPhase_iff`, `Dynamics.firstFourier_outOfPhase_cos_eq`, `Dynamics.firstFourier_outOfPhase_trichotomy`, and the concrete Kuramoto--Sakaguchi delay-induced destabilization witness `Dynamics.exists_kuramotoSakaguchi_destabilization_witness`.

**Main declarations**

- `Dynamics.IsDelayedPhasePairSol`, `Dynamics.phaseLockedPhase`, `Dynamics.delayedPhaseLockResidual`, `Dynamics.isDelayedPhasePairSol_phaseLocked_iff`, `Dynamics.exists_phase_lock_diff_iff`, `Dynamics.exists_constPhase_freq_of_periodic`, `Dynamics.exists_inPhase_freq_of_periodic`, `Dynamics.exists_antiPhase_freq_of_periodic`, `Dynamics.delayedPhaseLockResidual_neg`, `Dynamics.delayedPhaseLockResidual_two_pi_sub`, `Dynamics.exists_three_inPhase_freq_of_deriv_lt`, `Dynamics.exists_three_antiPhase_freq_of_deriv_lt`, `Dynamics.delayedPairSlopeA`, `Dynamics.delayedPairSlopeB`, `Dynamics.hasDerivAt_delayedPhasePair_linearization_remainder`, `Dynamics.isSpectrallyStableDelayedPhaseLock_iff`, `Dynamics.isSpectrallyStableDelayedPair_inPhase_iff`, `Dynamics.exists_pos_real_root_inPhase_iff`
- `Dynamics.firstFourierCoupling`, `Dynamics.kuramotoSakaguchiCoupling`, `Dynamics.kuramotoSakaguchiCoupling_eq_firstFourierCoupling`, `Dynamics.firstFourier_phaseLock_iff`, `Dynamics.firstFourier_inPhase_iff`, `Dynamics.firstFourier_antiPhase_iff`, `Dynamics.firstFourier_outOfPhase_cos_eq`, `Dynamics.firstFourier_outOfPhase_trichotomy`, `Dynamics.delayedPairSlopeA_kuramotoSakaguchi`, `Dynamics.delayedPairSlopeB_kuramotoSakaguchi`, `Dynamics.kuramotoSakaguchi_inPhase_stability`, `Dynamics.kuramotoSakaguchi_antiPhase_stability`, `Dynamics.exists_kuramotoSakaguchi_destabilization_witness`

**Sources**: [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Yeung & Strogatz 1999](https://doi.org/10.1103/physrevlett.82.648), *Time Delay in the Kuramoto Model of Coupled Oscillators*; [Pietras & Daffertshofer 2019](https://doi.org/10.1016/j.physrep.2019.06.001), *Network dynamics of coupled oscillators and phase reduction techniques*


### Delayed Phase Reduction, Orbit Time-Rescaling, and Malkin Adjoint Duality

`PaperLib.Dynamics.PhaseReduction.DelayedReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/DelayedReduction.lean) · 24 public theorems · 5 definitions · 546 lines

Flags: 1 formalization caveat

This module formalizes the foundational phase-reduction and Fredholm-solvability machinery for weakly coupled limit-cycle oscillators interacting with time delays, covering:

1. **Heterogeneous delayed phase-interaction functions & regularity**: `Dynamics.heteroPairwisePhaseCoupling` averaging $\langle Z_1(\theta), G_1(\chi_1(\theta), \chi_2(\theta + \psi)) \rangle$ over $[0, 2\pi]$, reduction to `Dynamics.pairwisePhaseCoupling` on identical oscillators, $2\pi$-periodicity (`Dynamics.periodic_heteroPairwisePhaseCoupling`), Leibniz differentiation under the integral sign (`Dynamics.hasDerivAt_heteroPairwisePhaseCoupling`), $C^n$ parametric regularity including $n = \infty$ (`Dynamics.contDiff_heteroPairwisePhaseCoupling`), and the delayed coupled oscillator solution predicate `Dynamics.IsDelayedCoupledOscillatorSol`.
2. **Orbit time-rescaling, Malkin adjoint duality, and Fredholm solvability**: `Dynamics.rescaledPeriodicOrbit` ($\gamma(s) = \chi(s / \Omega)$) with $2\pi$-periodicity and chain-rule derivative (`Dynamics.periodic_rescaledPeriodicOrbit`, `Dynamics.hasDerivAt_rescaledPeriodicOrbit`), the linearized periodic variational operator `Dynamics.periodicVariationalOp` and formal $L^2$ adjoint `Dynamics.periodicAdjointOp` on real Hilbert spaces, integration-by-parts duality (`Dynamics.integral_inner_periodicVariationalOp_eq`), Fredholm orthogonality necessity (`Dynamics.integral_inner_eq_zero_of_periodicVariationalOp_eq`), Malkin normalization (`Dynamics.inner_grad_field_eq_of_phase_linear`), and rescaled-orbit phase-drift extraction (`Dynamics.phaseDrift_eq_of_rescaled_orthogonality`).

**Main declarations**

- `Dynamics.heteroPairwisePhaseCoupling`, `Dynamics.periodic_heteroPairwisePhaseCoupling`, `Dynamics.hasDerivAt_heteroPairwisePhaseCoupling`, `Dynamics.contDiff_heteroPairwisePhaseCoupling`, `Dynamics.IsDelayedCoupledOscillatorSol`, `Dynamics.hasDerivAt_phase_of_delayedCoupledOscillatorSol`
- `Dynamics.rescaledPeriodicOrbit`, `Dynamics.periodic_rescaledPeriodicOrbit`, `Dynamics.hasDerivAt_rescaledPeriodicOrbit`, `Dynamics.periodicVariationalOp`, `Dynamics.periodicAdjointOp`, `Dynamics.integral_inner_periodicVariationalOp_eq`, `Dynamics.integral_inner_eq_zero_of_periodicVariationalOp_eq`, `Dynamics.inner_grad_field_eq_of_phase_linear`, `Dynamics.rescaled_normalization_eq_deriv`, `Dynamics.phaseDrift_eq_of_rescaled_orthogonality`
- `\label{thm:dr-malkin-fredholm}`: `Dynamics.heteroPairwisePhaseCoupling`, `Dynamics.hasDerivAt_heteroPairwisePhaseCoupling`, `Dynamics.contDiff_heteroPairwisePhaseCoupling`, `Dynamics.hasDerivAt_phase_of_delayedCoupledOscillatorSol`, `Dynamics.rescaledPeriodicOrbit`, `Dynamics.periodicVariationalOp`, `Dynamics.periodicAdjointOp`, `Dynamics.integral_inner_periodicVariationalOp_eq`, `Dynamics.integral_inner_eq_zero_of_periodicVariationalOp_eq`, `Dynamics.inner_grad_field_eq_of_phase_linear`, `Dynamics.rescaled_normalization_eq_deriv`, `Dynamics.phaseDrift_eq_of_rescaled_orthogonality`.

**Sources**: [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Nakao 2016](https://doi.org/10.1080/00107514.2015.1094987), *Phase reduction approach to synchronisation of nonlinear oscillators*; [Pietras & Daffertshofer 2019](https://doi.org/10.1016/j.physrep.2019.06.001), *Network dynamics of coupled oscillators and phase reduction techniques*


### Small-Delay Spectral Correspondence and Frequency Uniqueness

`PaperLib.Dynamics.PhaseReduction.DelayedSmallDelay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/DelayedSmallDelay.lean) · 13 public theorems · 1 definitions · 537 lines

This module formalizes the small-delay asymptotic theory for delayed coupled-pair oscillators (`\label{thm:dsd-small-delay}`):

- `Dynamics.unscaledDelayedPairCharQuasipoly`, `Dynamics.sq_mul_unscaledDelayedPairCharQuasipoly`, `Dynamics.unscaledDelayedPairCharQuasipoly_eq_zero_iff_of_pos`: unscaled characteristic quasipolynomial $P_{a,b}(\mu; \tau)$ and rescaling link to `Dynamics.delayedPairCharQuasipoly`.
- `Dynamics.tendstoUniformlyOn_unscaledDelayedPairCharQuasipoly`: compact uniform convergence $P_{a,b}(\cdot\,; \tau) \to \mu(\mu + a + b)$ as $\tau \to 0^+$.
- `Dynamics.isSpectrallyStableDelayedPair_smallDelay_of_pos_pos`, `Dynamics.isSpectrallyStableDelayedPair_smallDelay_of_mul_neg`, `Dynamics.exists_pos_real_root_unscaled_of_add_neg`: persistence of spectral stability and instability for small delays.
- `Dynamics.exists_smallDelay_eigenvalue_branch`: implicit-function small-delay eigenvalue branch $\mu(\tau) = -(a + b) - 2 a b \tau + O(\tau^2)$.
- `Dynamics.existsUnique_inPhase_freq_of_small_delay`, `Dynamics.existsUnique_antiPhase_freq_of_small_delay`: contraction uniqueness of in-phase and anti-phase collective frequencies for small $|\varepsilon \tau| M < 1$.

**Main declarations**

- `Dynamics.unscaledDelayedPairCharQuasipoly`
- `Dynamics.sq_mul_unscaledDelayedPairCharQuasipoly`
- `Dynamics.tendstoUniformlyOn_unscaledDelayedPairCharQuasipoly`
- `Dynamics.isSpectrallyStableDelayedPair_smallDelay_of_pos_pos`
- `Dynamics.isSpectrallyStableDelayedPair_smallDelay_of_mul_neg`
- `Dynamics.exists_pos_real_root_unscaled_of_add_neg`
- `Dynamics.exists_smallDelay_eigenvalue_branch`
- `Dynamics.existsUnique_inPhase_freq_of_small_delay`
- `Dynamics.existsUnique_antiPhase_freq_of_small_delay`

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Yeung & Strogatz 1999](https://doi.org/10.1103/physrevlett.82.648), *Time Delay in the Kuramoto Model of Coupled Oscillators*


### Spectral Stability Trichotomy and Zero-Root Multiplicity for Delayed Pairs

`PaperLib.Dynamics.PhaseReduction.DelayedSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/DelayedSpectrum.lean) · 22 public theorems · 2 definitions · 502 lines

Flags: 1 formalization caveat

This module establishes the exclusion of nonzero purely imaginary roots, the exact zero-root multiplicity classification, the complete spectral stability dichotomy and positive-root trichotomy, and concrete non-vacuity and delay-induced destabilization witnesses for the delayed coupled-pair characteristic quasipolynomial `Dynamics.delayedPairCharQuasipoly`.

**Main declarations**

- `Dynamics.eq_zero_of_re_eq_zero`, `Dynamics.ne_zero_of_purelyImag`: unconditional exclusion of nonzero purely imaginary roots for all real parameters $a, b, \eta$.
- `Dynamics.deriv_delayedPairCharQuasipoly_zero`, `Dynamics.iteratedDeriv_two_delayedPairCharQuasipoly_zero`, `Dynamics.critDelayRatio`, `Dynamics.critDelayRatio_pos_iff`, `Dynamics.deriv_delayedPairCharQuasipoly_zero_eq_zero_iff_of_mul_ne_zero`, `Dynamics.iteratedDeriv_two_delayedPairCharQuasipoly_zero_ne_zero_of_eq`, `Dynamics.deriv_delayedPairCharQuasipoly_zero_eq_zero_iff`, `Dynamics.iteratedDeriv_two_delayedPairCharQuasipoly_zero_ne_zero_of_deriv_eq_zero`: zero-root multiplicity classification (simple vs. double root).
- `Dynamics.IsSpectrallyStableDelayedPair`, `Dynamics.isSpectrallyStableDelayedPair_def`, `Dynamics.isSpectrallyStableDelayedPair_iff`, `Dynamics.isSpectrallyStableDelayedPair_comm`, `Dynamics.isSpectrallyStableDelayedPair_of_pos_pos`, `Dynamics.isSpectrallyStableDelayedPair_of_mul_neg`, `Dynamics.isSpectrallyStableDelayedPair_iff_of_pos`, `Dynamics.exists_pos_real_root_iff`, `Dynamics.spectral_stability_trichotomy_of_pos`: spectral stability characterization and trichotomy.
- `Dynamics.exists_isSpectrallyStableDelayedPair_witness`, `Dynamics.exists_unstable_delayedPair_witness`, `Dynamics.exists_delay_destabilization_witness`: non-vacuity and destabilization witnesses.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Yeung & Strogatz 1999](https://doi.org/10.1103/physrevlett.82.648), *Time Delay in the Kuramoto Model of Coupled Oscillators*


### Asymptotic Phase, Isochrons, Phase Reduction, and Affine Covariance

`PaperLib.Dynamics.PhaseReduction.Isochrons` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/Isochrons.lean) · 44 public theorems · 6 definitions · 472 lines

This module develops reusable foundations for asymptotic phase reduction of continuous-time dynamical systems in general normed and inner-product spaces:

- Asymptotic phase equivalence (`AsymptoticallyInPhase`) and isochron fibers (`isochronSet`) for flows on a normed additive commutative group, including equivalence-relation properties, fiber-coincidence characterizations, and non-vacuity / non-tautology witnesses on `[Nontrivial]` spaces.
- First-order unperturbed and perturbed phase reduction along differentiable trajectories in both Fréchet-derivative (`HasDerivAt.phase_of_unperturbed`, `HasDerivAt.phase_of_perturbed`) and Hilbert-space gradient (`HasDerivAt.phase_of_unperturbed_gradient`, `HasDerivAt.phase_of_perturbed_gradient`) forms.
- Malkin's adjoint equation and bilinear conservation along solutions of the linearized and adjoint equations, both pointwise (`HasDerivAt.inner_adjoint_eq_zero`, `HasDerivAt.inner_adjoint_eq_zero_of_smul`, `HasDerivAt.inner_adjoint_eq_zero_of_adjoint`) and globally on `ℝ` (`inner_adjoint_eq_const`, `inner_adjoint_eq_const_of_smul`, `inner_adjoint_eq_const_of_adjoint`).
- Affine coordinate preprocessing (`affinePreprocess`, `affinePreprocessInv`, `affineTransformedField`, `affinePreprocessHomeomorph`), dynamical covariance of trajectories (`HasDerivAt.affinePreprocess`, `HasDerivAt.affine_coord_change`), and invariance of asymptotic phase equivalence under affine coordinate changes (`asymptoticallyInPhase_affinePreprocess_iff`).

**Main declarations**

- `Dynamics.AsymptoticallyInPhase`, `Dynamics.equivalence_asymptoticallyInPhase`, `Dynamics.isochronSet`, `Dynamics.isochronSet_eq_of_asymptoticallyInPhase`, `Dynamics.isochronSet_eq_iff_asymptoticallyInPhase`, `Dynamics.exists_asymptoticallyInPhase_of_ne`, `Dynamics.exists_not_asymptoticallyInPhase`: asymptotic phase equivalence, isochrons, and nontrivial witnesses.
- `HasDerivAt.phase_of_unperturbed`, `HasDerivAt.phase_of_perturbed`, `HasDerivAt.phase_of_unperturbed_gradient`, `HasDerivAt.phase_of_perturbed_gradient`: chain-rule phase reduction for unperturbed and perturbed flows.
- `HasDerivAt.inner_adjoint_eq_zero`, `HasDerivAt.inner_adjoint_eq_zero_of_smul`, `HasDerivAt.inner_adjoint_eq_zero_of_adjoint`, `Dynamics.inner_adjoint_eq_const`, `Dynamics.inner_adjoint_eq_const_of_smul`, `Dynamics.inner_adjoint_eq_const_of_adjoint`: Malkin adjoint equation and bilinear conservation.
- `Dynamics.affinePreprocess`, `Dynamics.affinePreprocessInv`, `Dynamics.affineTransformedField`, `Dynamics.affinePreprocessHomeomorph`, `HasDerivAt.affinePreprocess`, `HasDerivAt.affine_coord_change`, `Dynamics.asymptoticallyInPhase_affinePreprocess_iff`: affine coordinate preprocessing and dynamical covariance.

**Sources**: [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Nakao 2016](https://doi.org/10.1080/00107514.2015.1094987), *Phase reduction approach to synchronisation of nonlinear oscillators*; [Pietras & Daffertshofer 2019](https://doi.org/10.1016/j.physrep.2019.06.001), *Network dynamics of coupled oscillators and phase reduction techniques*


### Input-Output Modulations, Instantaneous Gain, and Modulation Phase Space

`PaperLib.Dynamics.PhaseReduction.ModulationPhaseSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/ModulationPhaseSpace.lean) · 52 public theorems · 12 definitions · 620 lines

This module formalizes bivariate modulation operators $f \colon \mathbb{R} \to \mathbb{R} \to \mathbb{R}$, their instantaneous gain $G(x, z) = \partial_z f(x, z)$, the three-dimensional modulation phase space $((z, f(x, z)), G(x, z))$ over `(ℝ × ℝ) × ℝ` (together with its canonical continuous linear equivalence to `EuclideanSpace ℝ (Fin 3)`), chain-rule and dimension-collapse theorems for linear modulations, symmetry reflections, and the dichotomy between linearly modulated and gain-modulated couplings.

**Main declarations**

- `Dynamics.inputLinearMod`, `Dynamics.outputLinearMod`, `Dynamics.gainMod`: input-linear $g(z + h(x))$, output-linear $g(z) + h(x)$, and multiplicative-gain $g(z \cdot h(x))$ modulations of a scalar nonlinearity $g$ by a modulating profile $h$.
- `Dynamics.instGain`: instantaneous gain $G(x, z) = \partial_z f(x, z)$.
- `Dynamics.modPhaseMap`, `Dynamics.modPhaseSpaceEquiv`, `Dynamics.modPhaseVec`, `Dynamics.modPhaseImage`, `Dynamics.trajModPhase`: modulation phase map $(x, z) \mapsto ((z, f(x, z)), \partial_z f(x, z))$, equivalence with $\mathbb{R}^3$, phase image, and trajectory lifting $\gamma \mapsto ((z(t), f(x(t), z(t))), G(x(t), z(t)))$.
- `Dynamics.instGain_inputLinearMod`, `Dynamics.instGain_outputLinearMod`, `Dynamics.instGain_gainMod`: exact instantaneous-gain identities without extraneous differentiability hypotheses.
- `Dynamics.inputLinearMod_gain_eq_of_output_eq`, `Dynamics.exists_map_inputLinearMod_gain`, `Dynamics.exists_graph_IO_inputLinearMod`, `Dynamics.inputLinearMod_output_eq_of_gain_eq`, `Dynamics.inputLinearMod_output_iff_gain_of_injective`, `Dynamics.inputLinearMod_even_symmetry`: gain-output functional collapse, bijective output-gain correspondence for monotone/injective activations, and vertical reflection symmetry for even activations.
- `Dynamics.outputLinearMod_gain_eq_of_input_eq`, `Dynamics.exists_map_outputLinearMod_gain`, `Dynamics.modPhaseImage_outputLinearMod_eq_graph`, `Dynamics.isCkSubmanifold_modPhaseImage_outputLinearMod`, `Dynamics.exists_graph_IO_outputLinearMod`, `Dynamics.outputLinearMod_harmonic_polar_symmetry`: input-determined gain collapse, $C^k$ two-dimensional graph submanifold structure of the modulation phase image, and half-period antipodal polarity symmetry.
- `Dynamics.IsLinearModulatedCoupling`, `Dynamics.IsGainModulatedCoupling`, `Dynamics.isGainModulatedCoupling_iff_not_isLinearModulatedCoupling`, `Dynamics.isGainModulatedCoupling_of_vanishing_axes`, `Dynamics.not_exists_inputLinearMod_swapped_of_vanishing_axes`, `Dynamics.exists_collapse_of_regular_linearMod`, `Dynamics.exists_collapse_of_isLinearModulatedCoupling`, `Dynamics.isLinearModulatedCoupling_outputLinearMod`: two-class coupling partition, vanishing-axes obstruction to linear modulation, graph/curve collapse theorems, and explicit separation witnesses.

**Sources**: [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Pietras & Daffertshofer 2019](https://doi.org/10.1016/j.physrep.2019.06.001), *Network dynamics of coupled oscillators and phase reduction techniques*; [Nakao 2016](https://doi.org/10.1080/00107514.2015.1094987), *Phase reduction approach to synchronisation of nonlinear oscillators*


### Ott--Antonsen Manifold Fixed Points and Lorentzian Self-Consistency

`PaperLib.Dynamics.PhaseReduction.OttAntonsen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/OttAntonsen.lean) · 70 public theorems · 4 definitions · 1,310 lines

Flags: 2 formalization caveats

This module develops foundational analytical and algebraic infrastructure for Ott--Antonsen mean-field reductions of coupled phase-oscillator populations with Lorentzian (Cauchy) natural-frequency distributions:

1. **Canonical Ott--Antonsen root map (`ottAntonsenRoot`)**: the continuous closed-unit-disk solution branch $\alpha(z)$ of the Riccati equilibrium equation $\alpha^2 + 2 i z \alpha - 1 = 0$ (equivalently $-i \nu \alpha + \frac{M}{2}(1 - \alpha^2) = 0$ for $z = \nu / M$), piecewise formulas across locked ($|z| \le 1$) and unlocked ($|z| > 1$) detuning regimes, conjugation symmetry (`ottAntonsenRoot_neg`), unit-circle and strict-disk norm characterizations, uniqueness in the closed unit disk for unlocked frequencies and in the right half-plane for locked frequencies, and global continuity.
2. **Exact Lorentzian / Cauchy expectation identity (`lorentzianOrderMap`)**: the order-parameter response function $\gamma \mapsto \sqrt{1 + \gamma^2} - \gamma$ on $\mathbb{R}$ with positivity, unit bound, and global strict antitonicity, together with integrability and exact Bochner integral evaluations of $\overline{\alpha(x)}$ and $\alpha(x)$ against Mathlib's centred Cauchy density `ProbabilityTheory.cauchyPDFReal 0 γ` (as well as `cauchyMeasure 0 γ` and rescaled frequencies $x / M$) proved via an elementary arctangent antiderivative and the fundamental theorem of calculus.
3. **Lorentzian self-consistency and rational higher-order bifurcation calculus**: the exact quadratic equivalence $S = \sqrt{1 + (c/S)^2} - c/S \iff S^2 = 1 - 2c$ and a complete classification of positive solutions to the higher-order rational self-consistency equation $x = \alpha - \beta / (p + q x)$ with $x > 0$ and $p + q x > 0$, including factored and expanded quadratic reductions, nonexistence for $\alpha \le 0$ and Vieta root-pair obstruction for $\alpha < 0$, explicit branch formulas `rationalSelfConsistentRootMinus` and `rationalSelfConsistentRootPlus`, the sharp two-branch coexistence interval $-\alpha q + 2\sqrt{q\beta} < p < \beta / \alpha$ for $q > \beta / \alpha^2$, supercritical uniqueness for $p > \beta / \alpha$, and non-coexistence for $0 < q \le \beta / \alpha^2$.

**Main declarations**

- `Dynamics.ottAntonsenRoot`, `Dynamics.ottAntonsenRoot_def`, `Dynamics.ottAntonsenRoot_of_abs_le_one`, `Dynamics.ottAntonsenRoot_of_one_lt`, `Dynamics.ottAntonsenRoot_of_lt_neg_one`, `Dynamics.re_ottAntonsenRoot`, `Dynamics.im_ottAntonsenRoot`, `Dynamics.ottAntonsenRoot_neg`, `Dynamics.ottAntonsenRoot_quadratic`, `Dynamics.riccati_eq_zero_iff_quadratic`, `Dynamics.ottAntonsenRoot_riccati`, `Dynamics.norm_ottAntonsenRoot_of_abs_le_one`, `Dynamics.norm_ottAntonsenRoot_lt_one_of_one_lt_abs`, `Dynamics.norm_ottAntonsenRoot_le_one`, `Dynamics.norm_ottAntonsenRoot_eq_one_iff`, `Dynamics.eq_ottAntonsenRoot_of_quadratic_of_norm_le_one`, `Dynamics.eq_ottAntonsenRoot_of_quadratic_of_re_nonneg`, `Dynamics.continuous_ottAntonsenRoot`.
- `Dynamics.lorentzianOrderMap`, `Dynamics.lorentzianOrderMap_def`, `Dynamics.lorentzianOrderMap_zero`, `Dynamics.lorentzianOrderMap_pos`, `Dynamics.lorentzianOrderMap_le_one_of_nonneg`, `Dynamics.strictAnti_lorentzianOrderMap`, `Dynamics.integrable_star_ottAntonsenRoot_mul_cauchyPDFReal`, `Dynamics.integrable_ottAntonsenRoot_mul_cauchyPDFReal`, `Dynamics.integral_star_ottAntonsenRoot_mul_cauchyPDFReal`, `Dynamics.integral_ottAntonsenRoot_mul_cauchyPDFReal`, `Dynamics.integral_star_ottAntonsenRoot_div_mul_cauchyPDFReal`, `Dynamics.integral_ottAntonsenRoot_div_mul_cauchyPDFReal`, `Dynamics.integral_star_ottAntonsenRoot_mul_lorentzian`, `Dynamics.integral_star_ottAntonsenRoot_div_mul_lorentzian`, `Dynamics.integral_star_ottAntonsenRoot_cauchyMeasure`.
- `Dynamics.eq_lorentzianOrderMap_div_iff`, `Dynamics.rationalSelfConsistent_iff_factored`, `Dynamics.factored_eq_iff_quadratic`, `Dynamics.rationalSelfConsistent_iff_quadratic`, `Dynamics.not_rationalSelfConsistent_of_nonpos`, `Dynamics.not_exists_two_pos_roots_quadratic_of_neg`, `Dynamics.rationalSelfConsistentRootMinus`, `Dynamics.rationalSelfConsistentRootPlus`, `Dynamics.rationalSelfConsistent_two_branch_iff`, `Dynamics.existsUnique_rationalSelfConsistent_of_div_lt`, `Dynamics.not_exists_two_rationalSelfConsistent_of_le_div_sq`, `Dynamics.not_rationalSelfConsistent_of_lt_saddleNode`.

**Sources**: [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Ott & Antonsen 2008](https://doi.org/10.1063/1.2930766), *Low dimensional behavior of large systems of globally coupled oscillators*; [Pietras & Daffertshofer 2016](https://doi.org/10.1063/1.4963371), *Ott-Antonsen attractiveness for parameter-dependent oscillatory systems*


### Periodic Averaging and Kuramoto Order Parameter

`PaperLib.Dynamics.PhaseReduction.PeriodicAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/PeriodicAverage.lean) · 44 public theorems · 4 definitions · 391 lines

Flags: 2 formalization caveats

Period averages over $[0, T]$, phase averages over $[0, 2\pi]$, shift invariance and frequency-rescaling identities for periodic observables, elementary trigonometric phase averages, and the Kuramoto complex mean field and scalar order parameter for finite oscillator ensembles.

**Main declarations**

- `Dynamics.periodAverage`, `Dynamics.phaseAverage`: period average over $[0, T]$ and phase average over $[0, 2\pi]$.
- `Dynamics.periodAverage_const`, `Dynamics.phaseAverage_const`, `Dynamics.periodAverage_zero`, `Dynamics.phaseAverage_zero`, `Dynamics.periodAverage_smul`, `Dynamics.phaseAverage_smul`, `Dynamics.periodAverage_add`, `Dynamics.periodAverage_sub`, `Dynamics.phaseAverage_add`, `Dynamics.phaseAverage_sub`, `Dynamics.periodAverage_nonneg`, `Dynamics.phaseAverage_nonneg`, `Dynamics.periodAverage_mono`, `Dynamics.phaseAverage_mono`, `Dynamics.periodAverage_sum`, `Dynamics.phaseAverage_sum`: linearity, monotonicity, and positivity API.
- `Function.Periodic.periodAverage_add_right`, `Function.Periodic.periodAverage_add_left`, `Function.Periodic.phaseAverage_add_right`, `Function.Periodic.phaseAverage_add_left`, `Dynamics.phaseAverage_bivariate_shift_eq`, `Dynamics.periodAverage_comp_mul_eq_phaseAverage`, `Function.Periodic.periodAverage_comp_mul_add_eq_phaseAverage`: periodicity, shift invariance, and angular-frequency rescaling identities.
- `Dynamics.phaseAverage_sin`, `Dynamics.phaseAverage_cos`, `Dynamics.phaseAverage_sq_sin`, `Dynamics.phaseAverage_sq_cos`: concrete trigonometric phase averages.
- `Dynamics.kuramotoMeanField`, `Dynamics.kuramotoOrderParam`: complex mean field and real order parameter of $n$ phase oscillators.
- `Dynamics.kuramotoOrderParam_nonneg`, `Dynamics.kuramotoOrderParam_zero`, `Dynamics.kuramotoOrderParam_le_one`, `Dynamics.kuramotoOrderParam_add_const`, `Dynamics.kuramotoOrderParam_const`, `Dynamics.kuramotoOrderParam_two_zero_pi`, `Dynamics.exists_kuramotoOrderParam_eq_one`, `Dynamics.exists_kuramotoOrderParam_eq_zero`: bounds, uniform phase-shift invariance, and synchronization/incoherence witnesses.

**Sources**: [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Nakao 2016](https://doi.org/10.1080/00107514.2015.1094987), *Phase reduction approach to synchronisation of nonlinear oscillators*; [Pietras & Daffertshofer 2019](https://doi.org/10.1016/j.physrep.2019.06.001), *Network dynamics of coupled oscillators and phase reduction techniques*


### Periodic-Forcing Phase Locking, Adler Equation, and Coupled Oscillator Networks

`PaperLib.Dynamics.PhaseReduction.PhaseLocking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PhaseReduction/PhaseLocking.lean) · 77 public theorems · 17 definitions · 854 lines

Flags: 2 formalization caveats

This module develops reusable phase-reduction theory for periodically forced oscillators and coupled oscillator networks on real inner-product spaces:

1. **Periodic forcing and phase locking**: frequency detuning $\Delta = \omega - \Omega$, slow phase-difference coordinates $\delta\phi(t) = \phi(t) - \Omega t$ and inverse fast-phase reconstruction, first-order perturbed-gradient phase-difference evolution, periodic-forcing phase-coupling functions $\Gamma(\delta\phi)$ (both state-independent and state-dependent), time-to-phase averaging over one forcing period $T = 2\pi / \Omega$, averaged phase-difference equilibria (`IsPhaseLocked`) and linear stability (`IsLinearlyStablePhaseLock`), and intermediate-value existence criteria on intervals and on $[0, 2\pi]$.
2. **Classical Adler equation**: sinusoidal coupling $\Gamma_K(\delta\phi) = -K \sin(\delta\phi)$, exact locking-range characterization $|\Delta| \le K$, explicit stable and unstable phase-locked equilibria $\arcsin(\Delta / K)$ and $\pi - \arcsin(\Delta / K)$, linear stability and instability for $|\Delta| < K$, and non-vacuity / separation witnesses.
3. **Coupled oscillator network phase reduction**: bivariate network coupling $\langle Z(\phi_i), H(\chi(\phi_i), \chi(\phi_j)) \rangle$, pairwise phase-coupling function $\Gamma(\delta\phi)$, $2\pi$-periodicity, diagonal shift reduction to phase differences $\psi_j - \psi_i$, time-to-phase averaging for finite oscillator networks, heterogeneous frequency shifts, homogeneous and heterogeneous averaged network phase dynamics with uniform phase-shift invariance, finite basis dictionary expansions, and a harmonic diffusive-coupling witness recovering sinusoidal Kuramoto coupling.

**Main declarations**

- `Dynamics.freqDetuning`, `Dynamics.forcingPhaseDiff`, `Dynamics.fastPhaseFromDiff`, `HasDerivAt.forcingPhaseDiff`, `HasDerivAt.fastPhaseFromDiff`, `HasDerivAt.forcingPhaseDiff_of_perturbed_gradient`: slow/fast phase-difference coordinates and differentiation rules.
- `Dynamics.periodicForcingCoupling`, `Dynamics.statePeriodicForcingCoupling`, `Dynamics.periodAverage_periodicForcing_eq_periodicForcingCoupling`, `Dynamics.periodAverage_statePeriodicForcing_eq_statePeriodicForcingCoupling`: periodic-forcing coupling functions and period-to-phase averaging.
- `Dynamics.averagedPhaseDiffRHS`, `Dynamics.IsPhaseLocked`, `Dynamics.IsLinearlyStablePhaseLock`, `Dynamics.hasDerivAt_const_iff_isPhaseLocked`, `Dynamics.exists_isPhaseLocked_of_mem_Icc`, `Dynamics.exists_isPhaseLocked_Icc_two_pi`, `Dynamics.exists_isPhaseLocked_Icc_two_pi_iff`: averaged phase-locking equilibria, linear stability, and locking-range existence.
- `Dynamics.adlerCoupling`, `Dynamics.adlerStablePhase`, `Dynamics.adlerUnstablePhase`, `Dynamics.abs_detuning_le_of_isPhaseLocked_adlerCoupling`, `Dynamics.isPhaseLocked_adlerStablePhase`, `Dynamics.isPhaseLocked_adlerUnstablePhase`, `Dynamics.exists_isPhaseLocked_adlerCoupling_iff`, `Dynamics.isLinearlyStablePhaseLock_adlerStablePhase`, `Dynamics.not_isLinearlyStablePhaseLock_adlerUnstablePhase`, `Dynamics.exists_isLinearlyStablePhaseLock_witness`, `Dynamics.exists_not_isPhaseLocked_witness`, `Dynamics.exists_isPhaseLocked_not_isLinearlyStablePhaseLock_witness`: Adler locking tongue, stability dichotomy, and witnesses.
- `Dynamics.bivariateNetworkCoupling`, `Dynamics.pairwisePhaseCoupling`, `Dynamics.periodic_pairwisePhaseCoupling`, `Dynamics.phaseAverage_bivariate_sub_eq_pairwisePhaseCoupling`, `Dynamics.periodAverage_networkSlowPhase_eq_pairwisePhaseCoupling`, `Dynamics.averagedNetworkPhaseRHS`, `Dynamics.heterogeneousFreqShift`, `Dynamics.periodAverage_heterogeneousDrift_eq_heterogeneousFreqShift`, `Dynamics.averagedHeterogeneousNetworkPhaseRHS`, `Dynamics.basisPhaseCoupling`, `Dynamics.periodic_basisPhaseCoupling`, `Dynamics.pairwisePhaseCoupling_sum_basis`, `Dynamics.pairwisePhaseCoupling_harmonic_diffusive`: coupled oscillator network phase reduction, heterogeneous shifts, and basis dictionary expansions.

**Sources**: [Kuramoto 1984](https://doi.org/10.1007/978-3-642-69689-3), *Chemical Oscillations, Waves, and Turbulence*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Nakao 2016](https://doi.org/10.1080/00107514.2015.1094987), *Phase reduction approach to synchronisation of nonlinear oscillators*; [Pietras & Daffertshofer 2019](https://doi.org/10.1016/j.physrep.2019.06.001), *Network dynamics of coupled oscillators and phase reduction techniques*


