# Discrete Stability

Area `PaperLib.Dynamics.DiscreteStability` of DeepMind's PaperLib: 16 modules, 506 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 108 | Discrete-Time Spectral Fixed-Point Classification and Coordinate Jacobians |
| `CubicBifurcation` | 33 | Cubic Bifurcation Polynomial, Second Trace, and Periodic-Orbit Jacobians |
| `CubicSchurStability` | 6 | Cubic Schur Stability Triangle and Five-Region Multiplier Classification |
| `CyclicSmallGain` | 23 | Cyclic Small-Gain Scaling Theorem |
| `FiniteStepLyapunov` | 34 | Finite-Step Lyapunov Functions, Control Lyapunov Functions, and Comparison Helpers |
| `Homogeneous` | 0 | Backward-Compatible Forwarding Shim for `PaperLib.Dynamics.FixedPoint.HomogeneousGreenGauge` |
| `InputStateStability` | 37 | Discrete-Time Input-to-State Stability and Lyapunov Theorems |
| `InputToState` | 39 | Comparison Functions and Regional Discrete-Time Input-to-State Stability |
| `Jury` | 21 | 2D Jury Criterion, Schur Linearization Bridge, and Instability via Repelling Spectra |
| `LaSalle` | 23 | Discrete-Time LaSalle Invariance Principle and Compact $\omega$-Limit Sets |
| `LaSalleExt` | 17 | Discrete-Time LaSalle Invariance Principle |
| `Linearization` | 56 | Nonlinear Discrete-Time Lyapunov Linearization and Stein Renorming |
| `NetworkSmallGain` | 2 | Finite-Step Small-Gain Control Lyapunov Functions on `PiLp 2` Networks |
| `Ostrowski` | 20 | Ostrowski Local Linear Convergence and Hurwitz-to-Schur Step-Size Criteria |
| `SontagLemma` | 47 | Sontag Strict $\mathcal{KL}$ Domination, Restricted Inverses, and Khalil Envelopes |
| `UniformLyapunov` | 40 | Positive-Definite State Measures and Uniform Discrete-Time Lyapunov Stability |

### Discrete-Time Spectral Fixed-Point Classification and Coordinate Jacobians

`PaperLib.Dynamics.DiscreteStability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/Basic.lean) · 108 public theorems · 12 definitions · 1,179 lines

Building on `Dynamics.complexifiedSpectrum` from `PaperLib.Dynamics.Flow.InvariantSubmanifold`, this module develops discrete-time spectral classification for linear endomorphisms and fixed points, coordinate Jacobian bridges, monic real quadratic root criteria, and planar witnesses:

1. **Discrete-time endomorphism spectral classification (`Dynamics.IsDiscreteNonhyperbolic`, `Dynamics.IsDiscreteHyperbolic`, `Dynamics.IsDiscreteAttracting`, `Dynamics.IsDiscreteRepelling`, `Dynamics.IsDiscreteSaddle`)**: spectral dichotomy by modulus relative to the unit circle $\{\|z\| = 1\}$, hyperbolicity negation, mutual exclusivity, zero-operator attraction, and the 4-way partition on `[FiniteDimensional ℝ V] [Nontrivial V]`.
2. **Matrix spectrum and similarity bridges** (`Dynamics.mem_complexifiedSpectrum_toLin'_iff_aeval_charpoly`, `Dynamics.real_mem_complexifiedSpectrum_toLin'_iff_exists_mulVec`, `Dynamics.complexifiedSpectrum_toLin'_submatrix_equiv`, `Dynamics.complexifiedSpectrum_toLin'_fromBlocks_zero₂₁`, `Dynamics.complexifiedSpectrum_toLin'_fromBlocks_zero₁₂`, `Dynamics.mem_complexifiedSpectrum_toLin'_diagonal_iff`): characteristic-polynomial roots, real eigenvectors via `A *ᵥ v = r • v`, reindexing invariance, block-triangular unions, and diagonal spectra.
3. **Fixed-point discrete spectral classification and coordinate Jacobian (`Dynamics.IsDiscreteNonhyperbolicPt`, `Dynamics.IsDiscreteHyperbolicPt`, `Dynamics.IsDiscreteAttractingPt`, `Dynamics.IsDiscreteRepellingPt`, `Dynamics.IsDiscreteSaddlePt`, `Dynamics.jacobianMatrix`)**: fixed-point spectral types via $\mathrm{d}F_p$, coordinate Jacobian $J_F(x)$ on `Fin n → ℝ`, entrywise and partial-derivative formulas, Fréchet identification `Dynamics.jacobianMatrix_eq_of_hasFDerivAt`, and complexified spectrum agreement `Dynamics.complexifiedSpectrum_fderiv_eq_toLin'_jacobianMatrix`.
4. **Monic real quadratic root criterion (`Dynamics.quadratic_root_gt_one_and_abs_lt_one_iff`, `Dynamics.exists_roots_quadratic_of_eval_one_neg`)**: real roots and unit-interval bounds for $x^2 + Bx + C$ when $1 + B + C < 0$.
5. **Planar fixed-point witnesses (`Dynamics.isDiscreteAttractingPt_halfScale`, `Dynamics.isDiscreteRepellingPt_doubleScale`, `Dynamics.isDiscreteSaddlePt_diagTwoHalf`, `Dynamics.isDiscreteNonhyperbolicPt_unitScale`)**: concrete `Fin 2 → ℝ` positive and negative witnesses inhabiting and separating all four classes, plus a nonlinear saddle witness.

**Main declarations**

- `Dynamics.IsDiscreteNonhyperbolic`, `Dynamics.IsDiscreteHyperbolic`, `Dynamics.IsDiscreteAttracting`, `Dynamics.IsDiscreteRepelling`, `Dynamics.IsDiscreteSaddle`, `Dynamics.isDiscreteHyperbolic_iff_not_isDiscreteNonhyperbolic`, `Dynamics.isDiscreteAttracting_zero`, `Dynamics.not_isDiscreteAttracting_of_mem_complexifiedSpectrum`, `Dynamics.isDiscreteAttracting_or_repelling_or_saddle_or_nonhyperbolic`.
- `Dynamics.mem_complexifiedSpectrum_toLin'_iff_aeval_charpoly`, `Dynamics.complexifiedSpectrum_conj_mem_iff`, `Dynamics.complexifiedSpectrum_toLin'_conj`, `Dynamics.real_mem_complexifiedSpectrum_toLin'_iff_exists_mulVec`, `Dynamics.complexifiedSpectrum_toLin'_submatrix_equiv`, `Dynamics.complexifiedSpectrum_toLin'_fromBlocks_zero₂₁`, `Dynamics.complexifiedSpectrum_toLin'_fromBlocks_zero₁₂`, `Dynamics.mem_complexifiedSpectrum_toLin'_diagonal_iff`, `Dynamics.isDiscreteAttracting_toLin'_fromBlocks_zero₂₁_iff`, `Dynamics.isDiscreteAttracting_toLin'_fromBlocks_zero₁₂_iff`, `Dynamics.isDiscreteSaddle_toLin'_fromBlocks_zero₂₁_of_attracting_repelling`, `Dynamics.twoD_isDiscreteSaddle_of_trace_det_lt`, `Dynamics.twoD_isDiscreteNonhyperbolic_of_trace_det_lt`, `Dynamics.twoD_isDiscreteRepelling_of_trace_det_lt`.
- `Dynamics.IsDiscreteNonhyperbolicPt`, `Dynamics.IsDiscreteHyperbolicPt`, `Dynamics.IsDiscreteAttractingPt`, `Dynamics.IsDiscreteRepellingPt`, `Dynamics.IsDiscreteSaddlePt`, `Dynamics.jacobianMatrix`, `Dynamics.jacobianMatrix_eq_of_hasFDerivAt`, `Dynamics.complexifiedSpectrum_fderiv_eq_toLin'_jacobianMatrix`.
- `Dynamics.quadratic_root_gt_one_and_abs_lt_one_iff`, `Dynamics.quadratic_root_lt_one_and_abs_lt_one_iff_of_gt_one`, `Dynamics.exists_roots_quadratic_of_eval_one_neg`.
- `Dynamics.isDiscreteAttractingPt_halfScale`, `Dynamics.isDiscreteRepellingPt_doubleScale`, `Dynamics.isDiscreteSaddlePt_diagTwoHalf`, `Dynamics.isDiscreteNonhyperbolicPt_unitScale`, `Dynamics.isDiscreteAttracting_attUpperTriMat`, `Dynamics.isDiscreteRepelling_repDiagMat`, `Dynamics.isDiscreteSaddle_goldenMeanMat`, `Dynamics.isDiscreteNonhyperbolic_rotQuarterMat`, `Dynamics.isDiscreteNonhyperbolic_diagOneHalfMat`, `Dynamics.isDiscreteSaddlePt_nonlinearSaddle`.

**Literature-linked results**

- *theorem, exact match* — Mutual exclusivity and four-way partition (attracting, repelling, saddle, or nonhyperbolic) for discrete-time linear endomorphisms and differentiable fixed points. (86 declarations; Robinson 1994)
- *theorem, close match* — Characteristic-polynomial and block-triangular complexified spectrum identities, coordinate Jacobian representations, and planar trace-determinant saddle/repelling/nonhyperbolic criteria. (22 declarations; Elaydi 2005)

**Sources**: [Robinson 1994](https://openalex.org/W1589876408), *Dynamical Systems: Stability, Symbolic Dynamics, and Chaos*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Cubic Bifurcation Polynomial, Second Trace, and Periodic-Orbit Jacobians

`PaperLib.Dynamics.DiscreteStability.CubicBifurcation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/CubicBifurcation.lean) · 33 public theorems · 2 definitions · 593 lines

This module establishes algebraic identities, iterated-orbit Jacobian formulas, and codimension-one and codimension-two bifurcation loci for `3 × 3` matrices and discrete-time maps on `Fin n → ℝ`, extending `PaperLib.Analysis.ODE.RouthHurwitz` and `PaperLib.Dynamics.DiscreteStability.Basic`:

1. **Second trace, Cayley–Hamilton, and Vieta relations (`Matrix`)**: `Matrix.two_mul_principalMinorSum_two`, `Matrix.principalMinorSum_two_eq_half_trace_sq_sub`, `Matrix.cayley_hamilton_fin_three`, `Matrix.cayley_hamilton_inv_fin_three`, `Matrix.trace_adjugate_fin_three`, `Matrix.principalMinorSum_two_eq_det_mul_trace_inv`, `Matrix.exists_charpoly_roots_fin_three`, and `Matrix.vieta_fin_three`.
2. **Iterated orbit Jacobian product and shift invariance (`Dynamics`)**: `Dynamics.orbitJacobianProd`, `Dynamics.orbitJacobianProd_zero`, `Dynamics.orbitJacobianProd_succ`, `Dynamics.hasFDerivAt_iterate`, `Dynamics.jacobianMatrix_iterate`, and `Dynamics.charpoly_orbitJacobianProd_shift`.
3. **Cubic bifurcation polynomial and codimension-one/two loci (`Polynomial`, `Matrix`)**: `Polynomial.cubicBifPoly`, `Polynomial.natDegree_cubicBifPoly`, `Polynomial.cubicBifPoly_monic`, `Matrix.charpoly_fin_three_eq_cubicBifPoly`, Saddle–Node (`SN`), Period-Doubling (`PD`), Neimark–Sacker (`NS`), resonances `R1`–`R4`, Saddle–Node Flip (`SNf`), and the double-multiplier curve with cusp `r ^ 3 = d` and tangencies at `R1`/`R2`.

**Main declarations**

- `Matrix.two_mul_principalMinorSum_two`, `Matrix.principalMinorSum_two_eq_half_trace_sq_sub`, `Matrix.cayley_hamilton_fin_three`, `Matrix.cayley_hamilton_inv_fin_three`, `Matrix.trace_adjugate_fin_three`, `Matrix.principalMinorSum_two_eq_det_mul_trace_inv`, `Matrix.exists_charpoly_roots_fin_three`, `Matrix.vieta_fin_three`.
- `Dynamics.orbitJacobianProd`, `Dynamics.orbitJacobianProd_zero`, `Dynamics.orbitJacobianProd_succ`, `Dynamics.hasFDerivAt_iterate`, `Dynamics.jacobianMatrix_iterate`, `Dynamics.charpoly_orbitJacobianProd_shift`.
- `Polynomial.cubicBifPoly`, `Polynomial.cubicBifPoly_def`, `Polynomial.natDegree_cubicBifPoly`, `Polynomial.cubicBifPoly_monic`, `Polynomial.eval_cubicBifPoly`, `Polynomial.aeval_cubicBifPoly`, `Polynomial.cubicBifPoly_factor_of_isRoot`, `Matrix.charpoly_fin_three_eq_cubicBifPoly`, `Polynomial.cubicBifPoly_isRoot_one_iff`, `Polynomial.cubicBifPoly_isRoot_neg_one_iff`, `Polynomial.eval_cubicBifPoly_det`, `Polynomial.cubicBifPoly_neimarkSacker_factor`, `Polynomial.cubicBifPoly_neimarkSacker_of_angle`, `Polynomial.neimarkSacker_quadratic_iff_sq`, `Polynomial.cubicBifPoly_neimarkSacker_exists_angle`, `Polynomial.cubicBifPoly_r1_iff`, `Polynomial.cubicBifPoly_r2_iff`, `Polynomial.cubicBifPoly_r3`, `Polynomial.cubicBifPoly_r4`, `Polynomial.cubicBifPoly_snf_iff`, `Polynomial.cubicBifPoly_doubleRoot_factor`, `Polynomial.cubicBifPoly_doubleRoot_deriv`.

**Literature-linked results**

- *theorem, close match* — Codimension-one (saddle-node, period-doubling, Neimark–Sacker) and codimension-two (1:1–1:4 resonances, saddle-node-flip) algebraic root loci for the 3×3 cubic bifurcation polynomial. (21 declarations; Farebrother 1990)
- *theorem, close match* — 3×3 Cayley–Hamilton, Vieta, and second-trace identities, chain rule for iterated map Jacobians, and cyclic shift invariance of periodic-orbit characteristic polynomials. (12 declarations; Wiggins 2003)

**Sources**: [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Farebrother 1990](https://doi.org/10.1111/j.1467-9957.1990.tb00431.x), *The Schur and Samuelson Conditions for a Cubic Equation*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Cubic Schur Stability Triangle and Five-Region Multiplier Classification

`PaperLib.Dynamics.DiscreteStability.CubicSchurStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/CubicSchurStability.lean) · 6 public theorems · 0 definitions · 516 lines

This module develops the `3 × 3` Schur stability triangle criterion and the five-region complex-root classification for `Polynomial.cubicBifPoly` and `3 × 3` discrete-time systems on `Fin 3 → ℝ`, building on `PaperLib.Dynamics.DiscreteStability.CubicBifurcation`, `PaperLib.Dynamics.DiscreteStability.Jury`, and `PaperLib.Analysis.Complex.UnitDiskStability`:

1. **Cubic Schur triangle (`Polynomial`, `Matrix`, `Dynamics`)**: `Polynomial.forall_norm_lt_one_of_cubicBifPoly_iff_triangle`, `Matrix.isSchurStable_fin_three_iff_triangle`, `Dynamics.isDiscreteAttracting_fin_three_iff_triangle`, and `Dynamics.isDiscreteAttractingPt_fin_three_of_hasFDerivAt_triangle`.
2. **Five-region multiplier classification for `0 ≤ d < 1`**: `Polynomial.cubicBifPoly_region_counts_of_nonneg_lt_one` and `Dynamics.isDiscreteSaddle_fin_three_of_regions`.

**Main declarations**

- `Polynomial.forall_norm_lt_one_of_cubicBifPoly_iff_triangle`
- `Polynomial.cubicBifPoly_region_counts_of_nonneg_lt_one`
- `Matrix.isSchurStable_fin_three_iff_triangle`
- `Dynamics.isDiscreteAttracting_fin_three_iff_triangle`
- `Dynamics.isDiscreteAttractingPt_fin_three_of_hasFDerivAt_triangle`
- `Dynamics.isDiscreteSaddle_fin_three_of_regions`

**Literature-linked results**

- *theorem, exact match* — Necessary and sufficient Schur stability triangle criterion in the (trace, second-trace) plane for 3×3 matrices and 3D discrete-time fixed points. (4 declarations; Farebrother 1973)
- *theorem, close match* — Five-region multiplier root-count classification outside the cubic Schur stability triangle for 0 ≤ d &lt; 1, saddle deduction, and explicit region/bifurcation witnesses. (4 declarations; Farebrother 1990)

**Sources**: [Farebrother 1973](https://doi.org/10.1111/j.1467-9957.1973.tb00090.x), *Simplified Samuelson Conditions for Cubic and Quartic Equations*; [Farebrother 1990](https://doi.org/10.1111/j.1467-9957.1990.tb00431.x), *The Schur and Samuelson Conditions for a Cubic Equation*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Cyclic Small-Gain Scaling Theorem

`PaperLib.Dynamics.DiscreteStability.CyclicSmallGain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/CyclicSmallGain.lean) · 23 public theorems · 11 definitions · 1,422 lines

Constructive nonlinear cyclic small-gain theory for interconnected discrete-time systems:

1. **Gain graphs, walk/cycle compositions, and the cyclic small-gain condition (`Dynamics.IsClassKInfOrZero`, `Dynamics.walkGain`, `Dynamics.cycleGain`, `Dynamics.IsCyclicSmallGain`)**: nonnegative class-$\mathcal{K}_\infty \cup \{0\}$ gain predicates, sequential gain compositions along directed walks and closed cycles, and reduction of arbitrary walks to duplicate-free walks under cycle contraction.
2. **Constructive dyadic dilation and Rüffer's scaling theorem (`Dynamics.exists_strict_dilation_preserving_cyclicSmallGain`, `Dynamics.exists_scaling_of_isCyclicSmallGain`)**: constructive proof of Rüffer (2010, Theorem 5.5) via a piecewise-linear dyadic dilation $\rho \in \mathcal{K}_\infty$ with $\rho(s) > s$ for $s > 0$ preserving simple-cycle contraction, yielding individual scaling functions $\sigma_i \in \mathcal{K}_\infty$ and a global contraction gain $\alpha_{\mathrm{sg}} \in \mathcal{K}_\infty$ ($\alpha_{\mathrm{sg}} < \mathrm{id}$) satisfying $\sigma_i^{-1}(\gamma_{ij}(\sigma_j(s))) \le \alpha_{\mathrm{sg}}(s)$ for all $i, j$ and $s \ge 0$.
3. **Non-vacuity and cycle-sharpness witnesses**: a two-agent network with one gain exceeding `1` ($\gamma_{12}(s) = 2s$) whose cycle satisfies $\gamma_{12} \circ \gamma_{21} < \mathrm{id}$, together with sharpness showing $\gamma_{12} \circ \gamma_{21} = \mathrm{id}$ precludes any strictly contractive diagonal scaling.

**Main declarations**

- `Dynamics.IsClassKInfOrZero`, `Dynamics.walkGain`, `Dynamics.cycleGain`, `Dynamics.IsCyclicSmallGain`.
- `Dynamics.exists_strict_dilation_preserving_cyclicSmallGain`, `Dynamics.exists_scaling_of_isCyclicSmallGain`.
- `Dynamics.exists_twoAgent_linear_cyclicSmallGain_witness`, `Dynamics.exists_cyclicSmallGain_cycle_sharpness_witness`.

**Literature-linked results**

- *theorem, exact match* — Constructive dyadic dilation and Rüffer's diagonal K_∞ scaling theorem (σ_i⁻¹ ∘ γ_{ij} ∘ σ_j ≤ α_sg &lt; id) from simple-cycle contraction, with sharpness witnesses. (4 declarations; Rüffer 2010)
- *theorem, exact match* — Monotonicity, continuity, and path/cycle composition laws for nonlinear gain graphs. (19 declarations; Dashkovskiy, Rüffer & Wirth 2010)

**Sources**: [Dashkovskiy, Rüffer & Wirth 2010](https://doi.org/10.1137/090746483), *Small Gain Theorems for Large Scale Systems and Construction of ISS Lyapunov Functions*; [Rüffer 2010](https://doi.org/10.1007/s11117-009-0016-5), *Monotone inequalities, dynamical systems, and paths in the positive orthant of Euclidean n-space*; [Grüne & Pannek 2017](https://doi.org/10.1007/978-3-319-46024-6), *Nonlinear Model Predictive Control*


### Finite-Step Lyapunov Functions, Control Lyapunov Functions, and Comparison Helpers

`PaperLib.Dynamics.DiscreteStability.FiniteStepLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/FiniteStepLyapunov.lean) · 34 public theorems · 12 definitions · 1,233 lines

Flags: 1 formalization caveat

Reusable discrete-time finite-step stability theory on real normed spaces, supporting both autonomous and controlled discrete-time nonlinear systems:

1. **Comparison-function lattice, linear interpolation, weak-triangle splitting, and uniform continuity moduli (`namespace ODE`)**: finite maxima and sums of class $\mathcal{K}$ / $\mathcal{K}_\infty$ functions, contraction iteration to `0`, piecewise-linear continuous-time interpolation `ODE.linearInterpKL` yielding `ODE.IsClassKL` estimates from discrete contraction iterates, weak-triangle $\mathcal{K}_\infty$ splitting `ODE.exists_weakTriangle_classKInf`, and the integral continuity modulus `ODE.compactModulus` on compact sets.
2. **Block feedback rollouts, finite-step CLFs, and stability (`namespace Dynamics`)**: $\mathcal{K}$-boundedness (`Dynamics.IsKBounded`), $M$-step block feedback trajectories (`Dynamics.blockFeedbackAnchor`, `Dynamics.blockFeedbackInput`, `Dynamics.blockFeedbackState`), finite-step feedback admissibility (`Dynamics.IsFiniteStepFeedbackAdmissible`), asymptotic stabilization (`Dynamics.IsFiniteStepStabilizing`), finite-step control Lyapunov functions (`Dynamics.IsFiniteStepControlLyapunov`) implying stabilization, and the constructive converse finite-step Lyapunov theorem (`Dynamics.converse_finiteStepLyapunov`).
3. **Non-vacuity and sharpness witnesses**: a planar linear oscillator contracting in two steps ($A^2 = 0.94 I_2$) whose one-step Lyapunov difference expands along a coordinate axis.

**Main declarations**

- `ODE.IsClassK.max`, `ODE.IsClassKInf.max`, `ODE.IsClassKInf.max_isClassK`, `ODE.IsClassK.sum_finset`, `ODE.IsClassKInf.sum_finset`, `ODE.IsClassK.comp_isClassKInf`, `ODE.IsClassK.tendsto_iterate_zero`, `ODE.linearInterpKL`, `ODE.isClassKL_linearInterpKL`, `ODE.isClassKL_linearInterp_iterate`, `ODE.exists_weakTriangle_classKInf`, `ODE.compactModulus`, `ODE.isClassKInf_compactModulus`, `ODE.abs_sub_le_compactModulus`.
- `Dynamics.IsKBounded`, `Dynamics.blockFeedbackAnchor`, `Dynamics.blockFeedbackInput`, `Dynamics.blockFeedbackState`, `Dynamics.IsFiniteStepFeedbackAdmissible`, `Dynamics.IsFiniteStepStabilizing`, `Dynamics.IsFiniteStepControlLyapunov`, `Dynamics.isFiniteStepStabilizing_of_isFiniteStepControlLyapunov`, `Dynamics.IsFiniteStepLyapunov`, `Dynamics.converse_finiteStepLyapunov`.
- `Dynamics.exists_twoStepContraction_oneStepExpansion_witness`.

**Literature-linked results**

- *theorem, close match* — Asymptotic KL stabilization from M-step control Lyapunov functions, constructive converse M-step Lyapunov theorem, and 2-step contractive / 1-step expansive witness. (19 declarations; Aeyels & Peuteman 1998)
- *theorem, exact match* — Lattice closure, weak-triangle splitting, KL interpolation, and compact continuity-modulus bounds for class-K and K_∞ comparison functions. (15 declarations; Kellett 2014)

**Sources**: [Geiselhart & Wirth 2016](https://doi.org/10.1137/14097286x), *Relaxed ISS Small-Gain Theorems for Discrete-Time Systems*; [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*; [Aeyels & Peuteman 1998](https://doi.org/10.1109/9.701102), *A new asymptotic stability criterion for nonlinear time-variant differential equations*; [Grüne & Pannek 2017](https://doi.org/10.1007/978-3-319-46024-6), *Nonlinear Model Predictive Control*


### Backward-Compatible Forwarding Shim for `PaperLib.Dynamics.FixedPoint.HomogeneousGreenGauge`

`PaperLib.Dynamics.DiscreteStability.Homogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/Homogeneous.lean) · 0 public theorems · 1 definitions · 29 lines

Relocated from `Dynamics/DiscreteStability` to the canonical `Dynamics/FixedPoint` hub (`PaperLib.Dynamics.FixedPoint.HomogeneousGreenGauge`), generalizing `apply_zero_of_continuousOn_nonnegOrthant` and `simplexCrit` to arbitrary `n : ℕ` without requiring `1 ≤ n` (under standard Lean axioms). All public declarations in `PaperLib.Dynamics` are re-exported via `public import`.

**Public declarations** (extracted from source; the module docstring lists none)

`compatForwardHomogGreenGauge`

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*


### Discrete-Time Input-to-State Stability and Lyapunov Theorems

`PaperLib.Dynamics.DiscreteStability.InputStateStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/InputStateStability.lean) · 37 public theorems · 7 definitions · 789 lines

Reusable discrete-time input-to-state stability (ISS) theory on seminormed additive groups, extending the comparison-function lattice (`ODE.IsClassK`, `ODE.IsClassKInf`, `ODE.IsClassKL`) and $\mathcal{K}_\infty$ right-inverse (`Dynamics.invClassKInf`):

1. **Comparison-function lattice and inverse bounds (`namespace ODE`, `namespace Dynamics`)**: pointwise minimum closure (`ODE.IsClassK.min`, `ODE.IsClassKInf.min`), linear-quadratic $\mathcal{K}_\infty$ constructor (`ODE.isClassKInf_linear_add_sq`), monotonicity and upper-bound transfer for `Dynamics.invClassKInf`, and the subadditive inverse splitting inequality `Dynamics.invClassKInf_add_le`.
2. **Discrete-time trajectories, disturbance suprema, and ISS predicates (`namespace Dynamics`)**: disturbance-driven trajectory `Dynamics.discreteDisturbanceTraj` (with bridges to `PaperLib.Dynamics.stateRollout` and `Matrix.disturbanceTrajectory`), prefix disturbance supremum `Dynamics.disturbanceSup`, regional and global discrete-time ISS predicates `Dynamics.IsDiscreteISSOn` and `Dynamics.IsDiscreteISS`, and discrete-time ISS Lyapunov certificates `Dynamics.IsDiscreteISSLyapunovOn` and `Dynamics.IsDiscreteISSLyapunov`.
3. **Jiang–Wang discrete-time ISS Lyapunov theorem**: `Dynamics.isDiscreteISSOn_of_lyapunov` and `Dynamics.isDiscreteISS_of_lyapunov`, proved directly under standard Lean axioms via the invariant sublevel threshold $c + \sigma(d)$ and the strictly monotone $\mathcal{K}_\infty$ family $\Phi_t(r) = r + \frac{t}{2}\psi(r)$.
4. **Non-vacuity and sharpness witnesses**: linear contraction ISS witness (`Dynamics.exists_isDiscreteISS_linear_witness`), unstable dynamics sharpness (`Dynamics.exists_not_isDiscreteISS_unstable_witness`), and properness sharpness for $\alpha_3 \in \mathcal{K}_\infty$ vs $\mathcal{K}$ (`Dynamics.exists_not_isDiscreteISS_of_bounded_classK_decay`).

**Main declarations**

- `ODE.IsClassK.min`, `ODE.IsClassKInf.min`, `ODE.isClassKInf_linear_add_sq`, `Dynamics.invClassKInf_monotoneOn`, `Dynamics.invClassKInf_le_of_apply_ge`, `Dynamics.invClassKInf_add_le`.
- `Dynamics.discreteDisturbanceTraj`, `Dynamics.discreteDisturbanceTraj_def`, `Dynamics.discreteDisturbanceTraj_zero`, `Dynamics.discreteDisturbanceTraj_succ`, `Dynamics.discreteDisturbanceTraj_congr`, `Dynamics.discreteDisturbanceTraj_add_time`, `Dynamics.discreteDisturbanceTraj_eq_stateRollout`, `Dynamics.discreteDisturbanceTraj_eq_disturbanceTrajectory`.
- `Dynamics.disturbanceSup`, `Dynamics.disturbanceSup_def`, `Dynamics.disturbanceSup_zero`, `Dynamics.disturbanceSup_succ`, `Dynamics.disturbanceSup_nonneg`, `Dynamics.norm_le_disturbanceSup`, `Dynamics.disturbanceSup_mono`, `Dynamics.disturbanceSup_le`.
- `Dynamics.IsDiscreteISSOn`, `Dynamics.isDiscreteISSOn_def`, `Dynamics.isDiscreteISSOn_iff`, `Dynamics.IsDiscreteISSOn.mono_set`, `Dynamics.IsDiscreteISSOn.mono_disturbance`, `Dynamics.IsDiscreteISS`, `Dynamics.isDiscreteISS_def`, `Dynamics.isDiscreteISS_iff`, `Dynamics.isDiscreteISSOn_univ_iff`.
- `Dynamics.IsDiscreteISSLyapunovOn`, `Dynamics.isDiscreteISSLyapunovOn_def`, `Dynamics.isDiscreteISSLyapunovOn_iff`, `Dynamics.IsDiscreteISSLyapunov`, `Dynamics.isDiscreteISSLyapunov_def`, `Dynamics.isDiscreteISSLyapunov_iff`, `Dynamics.isDiscreteISSLyapunovOn_univ_iff`.
- `Dynamics.isDiscreteISSOn_of_lyapunov`, `Dynamics.isDiscreteISS_of_lyapunov`.
- `Dynamics.exists_isDiscreteISS_linear_witness`, `Dynamics.exists_not_isDiscreteISS_unstable_witness`, `Dynamics.exists_not_isDiscreteISS_of_bounded_classK_decay`.

**Literature-linked results**

- *theorem, exact match* — Pointwise minimum closure and subadditive right-inverse splitting inequalities for class K and K_∞ comparison functions. (6 declarations; Kellett 2014)
- *theorem, close match* — Discrete-time regional and global ISS Lyapunov theorem under K_∞ dissipation (Jiang–Wang criterion), together with linear ISS and saturating-decay non-ISS sharpness witnesses. (31 declarations; Lazar & Heemels 2007)

**Sources**: [Lazar & Heemels 2007](https://doi.org/10.1016/j.nahs.2007.11.005), *Global input-to-state stability and stabilization of discrete-time piecewise affine systems*; [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*


### Comparison Functions and Regional Discrete-Time Input-to-State Stability

`PaperLib.Dynamics.DiscreteStability.InputToState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/InputToState.lean) · 39 public theorems · 8 definitions · 1,010 lines

Flags: 1 formalization caveat

Reusable infrastructure for discrete-time uncertain dynamical systems, comparison functions, and regional Input-to-State Stability (ISS):

1. **Strict class $\mathcal{KL}$ functions (`Dynamics.IsStrictClassKL`)**: comparison functions $\beta : \mathbb{R}_{\ge 0} \times \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ that belong to `ODE.IsClassK` in their first argument for every $t \ge 0$, are strictly antitone on $[0, \infty)$ in their second argument for every $r > 0$, and converge to $0$ as $t \to +\infty$ for every $r \ge 0$, with `_def`/`_iff`, projection lemmas, coercion, closure laws (`const_mul`, `comp_left`, `comp_outer`), and exponential-decay witnesses (`Dynamics.isStrictClassKL_mul_exp`).
2. **Upper $\mathcal{K}_\infty$ domination on compact neighborhoods of $0$ (`Dynamics.exists_isClassKInf_ge_of_continuousOn_compact`)**: every continuous nonnegative function $V : \mathbb{X} \to \mathbb{R}$ vanishing at $0 \in \mathrm{int}(\mathbb{X})$ on a compact set $\mathbb{X}$ is dominated by $\sigma_2(\|x\|)$ for some $\sigma_2 \in \mathcal{K}_\infty$, proved via radial supremum envelopes and integral smoothing (`Dynamics.exists_isClassKInf_ge`).
3. **Uncertain discrete-time trajectories, robust positive invariance, and regional ISS (`Dynamics.discreteTraj`, `Dynamics.disturbSupNorm`, `Dynamics.IsRobustPosInvariant`, `Dynamics.IsRegionalISS`, `Dynamics.IsRegionalISSLyapunov`)**: iterated trajectories $x_{k+1} = f(x_k, w_k, \delta_k)$, finite-horizon disturbance supremum norms $\max_{0 \le i < k} \|w_i\|$, robust positive invariance on $\mathbb{X} \times \mathbb{W} \times \mathbb{P}$, regional ISS, and regional ISS-Lyapunov certificates.
4. **Regional ISS from regional ISS-Lyapunov functions (`Dynamics.isRegionalISS_of_isRegionalISSLyapunov`)**: construction of a contraction-rate dissipation envelope, invariant sublevel threshold, and continuous-time strict class-$\mathcal{KL}$ decay bound from any regional ISS-Lyapunov certificate, plus a continuous-candidate corollary (`Dynamics.isRegionalISSLyapunov_of_continuousOn`).
5. **Planar `EuclideanSpace ℝ (Fin 2)` non-vacuity and sharpness witnesses (`Dynamics.exists_isRegionalISS_witness_fin2`, `Dynamics.exists_not_isRegionalISS_of_not_rpi_fin2`, `Dynamics.exists_not_isRegionalISS_of_zero_not_interior_fin2`)**: active uncertain planar ISS system and sharpness counterexamples showing necessity of robust positive invariance and $0 \in \mathrm{int}(\mathbb{X})$.

**Main declarations**

- `Dynamics.IsStrictClassKL`, `Dynamics.isStrictClassKL_def`, `Dynamics.isStrictClassKL_iff`, `Dynamics.IsStrictClassKL.isClassK_left`, `Dynamics.IsStrictClassKL.strictAntiOn_right`, `Dynamics.IsStrictClassKL.antitoneOn_right`, `Dynamics.IsStrictClassKL.tendsto_right`, `Dynamics.IsStrictClassKL.map_zero_left`, `Dynamics.IsStrictClassKL.nonneg`, `Dynamics.IsStrictClassKL.pos`, `Dynamics.IsStrictClassKL.isClassKL`, `Dynamics.IsStrictClassKL.const_mul`, `Dynamics.IsStrictClassKL.comp_left`, `Dynamics.IsStrictClassKL.comp_outer`, `Dynamics.IsStrictClassKL.add`, `Dynamics.isStrictClassKL_mul_exp`.
- `Dynamics.exists_isClassKInf_ge`, `Dynamics.exists_isClassKInf_ge_of_continuousOn_compact`.
- `Dynamics.discreteTraj`, `Dynamics.discreteTraj_def`, `Dynamics.discreteTraj_zero`, `Dynamics.discreteTraj_succ`, `Dynamics.discreteTraj_add`.
- `Dynamics.disturbSupNorm`, `Dynamics.disturbSupNorm_def`, `Dynamics.disturbSupNorm_zero`, `Dynamics.disturbSupNorm_nonneg`, `Dynamics.norm_apply_le_disturbSupNorm`, `Dynamics.disturbSupNorm_le_of_forall`, `Dynamics.disturbSupNorm_mono`.
- `Dynamics.IsRobustPosInvariant`, `Dynamics.isRobustPosInvariant_def`, `Dynamics.isRobustPosInvariant_iff`, `Dynamics.IsRobustPosInvariant.discreteTraj_mem`.
- `Dynamics.IsRegionalISS`, `Dynamics.isRegionalISS_def`, `Dynamics.isRegionalISS_iff`, `Dynamics.IsRegionalISSLyapunov`, `Dynamics.isRegionalISSLyapunov_def`, `Dynamics.isRegionalISSLyapunov_iff`.
- `Dynamics.isRegionalISS_of_isRegionalISSLyapunov`, `Dynamics.isRegionalISSLyapunov_of_continuousOn`.
- `Dynamics.exists_isRegionalISS_witness_fin2`, `Dynamics.exists_not_isRegionalISS_of_not_rpi_fin2`, `Dynamics.exists_not_isRegionalISS_of_zero_not_interior_fin2`.

**Literature-linked results**

- *theorem, close match* — Closure laws for strict class-KL functions and construction of upper K_∞ radial envelopes for continuous functions vanishing at 0 on compact sets. (17 declarations; Kellett 2014)
- *theorem, close match* — Sufficiency of regional ISS-Lyapunov functions on compact robust positively invariant neighborhoods of 0, relaxed continuous-V constructor, and sharpness of RPI and 0 ∈ int(𝕏). (22 declarations; Lazar & Heemels 2007)

**Sources**: [Lazar & Heemels 2007](https://doi.org/10.1016/j.nahs.2007.11.005), *Global input-to-state stability and stabilization of discrete-time piecewise affine systems*; [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*


### 2D Jury Criterion, Schur Linearization Bridge, and Instability via Repelling Spectra

`PaperLib.Dynamics.DiscreteStability.Jury` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/Jury.lean) · 21 public theorems · 0 definitions · 868 lines

Building on `PaperLib.Dynamics.DiscreteStability.Basic` and `PaperLib.Dynamics.DifferenceEquation.Stability`, this module bridges complexified Jacobian spectra with Schur stability, establishes the exact two-dimensional Jury criterion, and proves nonlinear Lyapunov instability at discrete-time repelling fixed points:

1. **Schur stability and attracting fixed points (`Dynamics.complexifiedSpectrum_toLin'_eq_spectrum_map`, `Dynamics.isDiscreteAttracting_toLin'_iff_isSchurStable`, `Dynamics.IsDiscreteAttractingPt.isDiscreteLocallyAsymptoticallyStable`)**: identification of the complexified matrix spectrum with `spectrum ℂ (A.map Complex.ofRealHom)`, equivalence between `Dynamics.IsDiscreteAttracting (Matrix.toLin' A)` and `A.IsSchurStable`, and nonlinear local asymptotic stability for any discrete-time attracting fixed point on a finite-dimensional real normed space.
2. **Two-dimensional Jury criterion (`Dynamics.twoD_quadratic_roots_norm_lt_one_iff`, `Dynamics.twoD_isDiscreteAttracting_iff_jury`, `Dynamics.twoD_isSchurStable_iff_jury`, `Dynamics.twoD_isDiscreteAttractingPt_of_hasFDerivAt_jury`, `Dynamics.twoD_isDiscreteLocallyAsymptoticallyStable_of_hasFDerivAt_jury`)**: exact `iff` characterization of roots in the open unit disk via `1 + B + C > 0`, `1 - B + C > 0`, and `C < 1`, applied to `2 × 2` real Jacobians.
3. **Repelling fixed points, 1D criteria, and invariant-graph reduction (`Dynamics.twoD_isDiscreteRepelling_of_det_gt_one`, `Dynamics.IsDiscreteRepellingPt.not_isDiscreteLyapunovStable`, `Dynamics.oneD_isDiscreteAttractingPt_iff_hasDerivAt`, `Dynamics.oneD_isDiscreteRepellingPt_iff_hasDerivAt`, `Dynamics.oneD_isDiscreteLocallyAsymptoticallyStable_of_hasDerivAt`, `Dynamics.oneD_not_isDiscreteLyapunovStable_of_hasDerivAt`, `Dynamics.not_isDiscreteLyapunovStable_pair_of_invariant_graph`)**: Stein quadratic Lyapunov expansion for `J⁻¹` when `J` is repelling, 1D derivative stability and instability criteria, and descent of instability along invariant graphs.
4. **Planar and scalar witnesses (`Dynamics.isDiscreteAttracting_rotQuarterShrinkMat`, `Dynamics.not_isDiscreteLyapunovStable_rotExpand`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_oneDHalf`, `Dynamics.not_isDiscreteLyapunovStable_oneDNegTwo`)**: complex-conjugate attracting and repelling planar maps plus 1D witnesses.

**Main declarations**

- `Dynamics.complexifiedSpectrum_toLin'_eq_spectrum_map`, `Dynamics.isDiscreteAttracting_toLin'_iff_isSchurStable`, `Dynamics.IsDiscreteAttractingPt.isDiscreteLocallyAsymptoticallyStable`, `Dynamics.IsDiscreteAttractingPt.isDiscreteLyapunovStable`.
- `Dynamics.twoD_quadratic_roots_norm_lt_one_iff`, `Dynamics.twoD_isDiscreteAttracting_iff_jury`, `Dynamics.twoD_isSchurStable_iff_jury`, `Dynamics.twoD_isDiscreteAttractingPt_of_hasFDerivAt_jury`, `Dynamics.twoD_isDiscreteLocallyAsymptoticallyStable_of_hasFDerivAt_jury`.
- `Dynamics.twoD_isDiscreteRepelling_of_det_gt_one`, `Dynamics.isSchurStable_inv_of_isDiscreteRepelling`, `Dynamics.IsDiscreteRepellingPt.not_isDiscreteLyapunovStable`, `Dynamics.oneD_isDiscreteAttractingPt_iff_hasDerivAt`, `Dynamics.oneD_isDiscreteRepellingPt_iff_hasDerivAt`, `Dynamics.oneD_isDiscreteLocallyAsymptoticallyStable_of_hasDerivAt`, `Dynamics.oneD_not_isDiscreteLyapunovStable_of_hasDerivAt`, `Dynamics.not_isDiscreteLyapunovStable_pair_of_invariant_graph`.
- `Dynamics.isDiscreteAttracting_rotQuarterShrinkMat`, `Dynamics.not_isDiscreteLyapunovStable_rotExpand`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_oneDHalf`, `Dynamics.not_isDiscreteLyapunovStable_oneDNegTwo`.

**Literature-linked results**

- *theorem, close match* — Exact two-dimensional Jury criterion (1 + B + C > 0, 1 - B + C > 0, C &lt; 1) characterizing open-unit-disk roots and local asymptotic stability of planar fixed points. (8 declarations; Farebrother 1973)
- *theorem, close match* — Complexified Jacobian-to-Schur linearization bridge, nonlinear Lyapunov instability of discrete repelling fixed points via local inverse Schur contraction, and 1D criteria. (13 declarations; Marden 1949)

**Sources**: [Farebrother 1973](https://doi.org/10.1111/j.1467-9957.1973.tb00090.x), *Simplified Samuelson Conditions for Cubic and Quartic Equations*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Discrete-Time LaSalle Invariance Principle and Compact $\omega$-Limit Sets

`PaperLib.Dynamics.DiscreteStability.LaSalle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/LaSalle.lean) · 23 public theorems · 0 definitions · 633 lines

This module develops discrete-time $\omega$-limit set geometry and the discrete-time LaSalle invariance principle for forward-invariant compact subsets of Hausdorff topological and pseudometric spaces, building on `Dynamics.discreteOmegaLimit` from `PaperLib.Topology.Homeomorph.Conjugacy`:

1. **Compact $\omega$-limit basics and complete invariance** (`Dynamics.discreteOmegaLimit_subset_of_isCompact_mapsTo`, `Dynamics.discreteOmegaLimit_nonempty_of_isCompact_mapsTo`, `Dynamics.isCompact_discreteOmegaLimit_of_isCompact_mapsTo`, `Dynamics.eventually_mem_of_isOpen_of_discreteOmegaLimit_subset`, `Dynamics.mapsTo_discreteOmegaLimit_of_continuousOn`, `Dynamics.discreteOmegaLimit_subset_image_of_continuousOn`, `Dynamics.image_discreteOmegaLimit_eq_of_continuousOn`): containment, nonemptiness, compactness, eventual entrance into open neighborhoods, and complete invariance $f(\omega_f(x_0)) = \omega_f(x_0)$ without first-countability assumptions.
2. **Discrete-time LaSalle invariance principle and attraction** (`Dynamics.discreteLaSalle_exists_const_on_omegaLimit`, `Dynamics.discreteLaSalle_const_along_omegaLimit`, `Dynamics.discreteLaSalle_omegaLimit_subset_invariantSet`, `Dynamics.tendsto_infDist_of_omegaLimit_subset`, `Dynamics.discreteLaSalle_tendsto_infDist`, `Dynamics.tendsto_iterate_of_discreteOmegaLimit_subset_singleton`, `Dynamics.discreteLaSalle_tendsto_of_invariantSet_subset_singleton`): constancy of a continuous Lyapunov function along $\omega_f(x_0)$, inclusion of $\omega_f(x_0)$ in the largest forward-invariant zero-dissipation locus, pseudometric attraction $\mathrm{dist}(f^{[k]}(x_0), E) \to 0$, and singleton convergence in general Hausdorff spaces.
3. **Planar limit-cycle witness and hypothesis sharpness** (`Dynamics.discreteLaSalle_planarReflection_witness`, `Dynamics.discreteOmegaLimit_discontinuousHalfJump_not_mapsTo`, `Dynamics.discreteOmegaLimit_addOne_real_eq_empty`): convergence of a planar non-contractive orbit to the two-point cycle $\{(0, 1), (0, -1)\}$ on the invariant line $\{y_0 = 0\}$, together with discontinuity and non-compactness counterexamples.

**Main declarations**

- `Dynamics.discreteOmegaLimit_subset_of_isCompact_mapsTo`, `Dynamics.discreteOmegaLimit_nonempty_of_isCompact_mapsTo`, `Dynamics.isCompact_discreteOmegaLimit_of_isCompact_mapsTo`, `Dynamics.eventually_mem_of_isOpen_of_discreteOmegaLimit_subset`, `Dynamics.mapsTo_discreteOmegaLimit_of_continuousOn`, `Dynamics.discreteOmegaLimit_subset_image_of_continuousOn`, `Dynamics.image_discreteOmegaLimit_eq_of_continuousOn`.
- `Dynamics.discreteLaSalle_tendsto_iInf_and_eq_on_omegaLimit`, `Dynamics.discreteLaSalle_exists_const_on_omegaLimit`, `Dynamics.discreteLaSalle_const_along_omegaLimit`, `Dynamics.discreteLaSalle_omegaLimit_subset_zeroDiff`, `Dynamics.discreteLaSalle_omegaLimit_subset_invariantSet`, `Dynamics.mapsTo_discreteLaSalle_invariantSet`, `Dynamics.subset_discreteLaSalle_invariantSet_of_mapsTo`, `Dynamics.tendsto_infDist_of_omegaLimit_subset`, `Dynamics.discreteLaSalle_tendsto_infDist`, `Dynamics.discreteLaSalle_tendsto_infDist_zeroDiff`, `Dynamics.discreteLaSalle_tendsto_infDist_invariantSet`, `Dynamics.tendsto_iterate_of_discreteOmegaLimit_subset_singleton`, `Dynamics.discreteLaSalle_tendsto_of_invariantSet_subset_singleton`.
- `Dynamics.discreteLaSalle_planarReflection_witness`, `Dynamics.discreteOmegaLimit_discontinuousHalfJump_not_mapsTo`, `Dynamics.discreteOmegaLimit_addOne_real_eq_empty`.

**Literature-linked results**

- *theorem, exact match* — Nonemptiness, compactness, neighborhood attraction, and exact invariance f(ω_f(x₀)) = ω_f(x₀) of discrete ω-limit sets on forward-invariant compact sets, with discontinuity and non-compactness counterexamples. (16 declarations; Mei & Bullo 2017)
- *theorem, exact match* — Discrete-time LaSalle invariance principle establishing Lyapunov constancy on ω-limit sets and infimal-distance convergence to the largest invariant zero-decrease locus. (7 declarations; Hurt 1967)

**Sources**: [Mei & Bullo 2017](https://arxiv.org/abs/1710.03710), *LaSalle Invariance Principle for Discrete-time Dynamical Systems: A Concise and Self-contained Tutorial*; [Hurt 1967](https://doi.org/10.1137/0704053), *Some Stability Theorems for Ordinary Difference Equations*; [LaSalle 1976](https://doi.org/10.1137/1.9781611970432), *The Stability of Dynamical Systems*


### Discrete-Time LaSalle Invariance Principle

`PaperLib.Dynamics.DiscreteStability.LaSalleExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/LaSalleExt.lean) · 17 public theorems · 0 definitions · 493 lines

This module develops the general discrete-time LaSalle invariance principle on closed sets and proper metric spaces on top of `PaperLib.Optimization.omegaLimitSet` (from `PaperLib.Optimization.Nonconvex.ProximalAlternating.Basic`) and `Mathlib.Dynamics.OmegaLimit`:

1. **Omega-limit bridges and confinement**: equivalence between `PaperLib.Optimization.omegaLimitSet z` and Mathlib's `omegaLimit Filter.atTop (fun n (_ : Unit) ↦ z n) {()}` (`Dynamics.omegaLimitSet_eq_omegaLimit`), confinement of `PaperLib.Optimization.omegaLimitSet z` inside any eventually visited closed set `G` (`Dynamics.omegaLimitSet_subset_of_eventually_mem`), and positive invariance under continuous maps `T` on `G` (`Dynamics.mapsTo_omegaLimitSet_of_discrete`) for discrete-time trajectories satisfying `z (k + 1) = T (z k)` eventually.
2. **Full invariance on proper metric spaces**: surjectivity and exact invariance `T '' PaperLib.Optimization.omegaLimitSet z = PaperLib.Optimization.omegaLimitSet z` for bounded trajectories (`Dynamics.surjOn_omegaLimitSet_of_discrete`, `Dynamics.image_omegaLimitSet_of_discrete`).
3. **Discrete-time LaSalle invariance and convergence**: asymptotic constancy of a continuous eventually nonincreasing Lyapunov function `V` along bounded trajectories and invariance inside the Lyapunov-invariant locus (`Dynamics.laSalle_discrete_constancy`, `Dynamics.omegaLimitSet_subset_invariant_lyapunov`), distance convergence `Metric.infDist (z k) M → 0` (`Dynamics.laSalle_discrete_tendsto_infDist`), unique-point convergence (`Dynamics.laSalle_discrete_tendsto_unique`), and exact-iterate specializations (`z k = T^[k] z₀`) for positively invariant closed sets `G`.
4. **Non-vacuity and sharpness witnesses**: concrete contractive convergence on `[-1, 1]` (`Dynamics.laSalle_discrete_contraction_witness`) and an unbounded trajectory sharpness counterexample showing boundedness cannot be omitted (`Dynamics.exists_laSalle_discrete_unbounded_sharpness_witness`).

**Main declarations**

- `Dynamics.omegaLimitSet_eq_omegaLimit`, `Dynamics.omegaLimitSet_subset_of_eventually_mem`, `Dynamics.mapsTo_omegaLimitSet_of_discrete`, `Dynamics.surjOn_omegaLimitSet_of_discrete`, `Dynamics.image_omegaLimitSet_of_discrete`.
- `Dynamics.omegaLimitSet_subset_invariant_lyapunov`, `Dynamics.laSalle_discrete_constancy`, `Dynamics.laSalle_discrete_tendsto_infDist`, `Dynamics.laSalle_discrete_tendsto_infDist_of_subset`, `Dynamics.laSalle_discrete_tendsto_infDist_omegaLimitSet`, `Dynamics.laSalle_discrete_tendsto_unique`, `Dynamics.laSalle_discrete_constancy_iterate`, `Dynamics.laSalle_discrete_tendsto_infDist_iterate`, `Dynamics.laSalle_discrete_tendsto_unique_iterate`.
- `Dynamics.laSalle_discrete_contraction_witness`, `Dynamics.exists_laSalle_discrete_unbounded_sharpness_witness`.

**Literature-linked results**

- *theorem, close match* — Equivalence with Mathlib's filter ω-limit, closed-set confinement, and exact invariance T '' ω(z) = ω(z) for bounded discrete trajectories in proper metric spaces. (7 declarations; Mei & Bullo 2017)
- *theorem, close match* — Asymptotic Lyapunov constancy, distance convergence to the invariant constant-V locus, unique fixed-point convergence on proper metric spaces, and unbounded sharpness counterexample. (10 declarations; Hurt 1967)

**Sources**: [Mei & Bullo 2017](https://arxiv.org/abs/1710.03710), *LaSalle Invariance Principle for Discrete-time Dynamical Systems: A Concise and Self-contained Tutorial*; [Hurt 1967](https://doi.org/10.1137/0704053), *Some Stability Theorems for Ordinary Difference Equations*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Nonlinear Discrete-Time Lyapunov Linearization and Stein Renorming

`PaperLib.Dynamics.DiscreteStability.Linearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/Linearization.lean) · 56 public theorems · 13 definitions · 1,164 lines

This module develops local stability theory and Lyapunov linearization for autonomous and non-autonomous discrete-time dynamical systems on real normed vector spaces (Elaydi 2005, *An Introduction to Difference Equations*, 3rd ed., Springer, §4.6 / Corollary 4.35; Agarwal 2000, *Difference Equations and Inequalities*, 2nd ed., §5.4):

1. **Non-autonomous orbits and discrete-time Lyapunov stability predicates**: non-autonomous forward orbits `Dynamics.nonautoOrbit`, shared fixed points `Dynamics.IsNonautoFixedPt`, non-autonomous and autonomous Lyapunov stability, local attractivity, asymptotic stability, and local exponential stability (`Dynamics.IsNonautoLyapunovStablePt`, `Dynamics.IsNonautoLocallyAttractivePt`, `Dynamics.IsNonautoAsymptoticallyStablePt`, `Dynamics.IsNonautoLocallyExpStablePt`, `Dynamics.IsLyapunovStablePt`, `Dynamics.IsLocallyAttractivePt`, `Dynamics.IsAsymptoticallyStablePt`, `Dynamics.IsLocallyExpStablePt`), together with exponential-to-asymptotic implications and continuous linear conjugation invariance.
2. **Operator-norm contraction linearization (`Dynamics.exists_contraction_ball_of_norm_fderiv_lt_one`, `Dynamics.exists_closedBall_contraction_of_norm_fderiv_lt_one`, `Dynamics.isLocallyExpStablePt_of_norm_fderiv_lt_one`, `Dynamics.isAsymptoticallyStablePt_of_norm_fderiv_lt_one`)**: on any real normed vector space, a $C^1$ fixed point with $\|\mathrm{d}F_{x^*}\| < 1$ admits positively invariant open and closed contraction balls and is locally exponentially and asymptotically stable.
3. **Stein adapted linear isomorphism and spectral-radius linearization (`Dynamics.exists_steinEquiv_norm_conj_lt_one`, `Dynamics.IsDiscreteAttractingPt.exists_stein_contraction_ball`, `Dynamics.IsDiscreteAttractingPt.isLocallyExpStablePt`, `Dynamics.IsDiscreteAttractingPt.isAsymptoticallyStablePt`)**: in finite dimensions, every discrete-time attracting continuous linear endomorphism is conjugate via a continuous linear isomorphism to a strict Euclidean contraction on `EuclideanSpace ℝ (Fin (Module.finrank ℝ E))` constructed from a positive-definite solution of Stein's discrete Lyapunov equation; consequently every $C^1$ discrete-time attracting fixed point admits an adapted Euclidean contraction ball and is locally exponentially and asymptotically stable.
4. **Non-degenerate and sharpness witnesses**: a non-normal planar nonlinear system `Dynamics.nonNormalPlanarMap` on `EuclideanSpace ℝ (Fin 2)` with $1 < \|\mathrm{d}F_0\|$ yet locally exponentially stable at $0$, together with nonhyperbolic sharpness witnesses $x \mapsto x + x^2$ (unstable) and $x \mapsto x$ (Lyapunov stable but not locally attractive) on $\mathbb{R}$.

**Main declarations**

- `Dynamics.nonautoOrbit`, `Dynamics.nonautoOrbit_def`, `Dynamics.nonautoOrbit_zero`, `Dynamics.nonautoOrbit_succ`, `Dynamics.nonautoOrbit_const`, `Dynamics.IsNonautoFixedPt`, `Dynamics.isNonautoFixedPt_def`, `Dynamics.isNonautoFixedPt_iff`, `Dynamics.isNonautoFixedPt_const_iff`, `Dynamics.nonautoOrbit_eq_self`.
- `Dynamics.IsNonautoLyapunovStablePt`, `Dynamics.IsNonautoLocallyAttractivePt`, `Dynamics.IsNonautoAsymptoticallyStablePt`, `Dynamics.IsNonautoLocallyExpStablePt`, `Dynamics.IsLyapunovStablePt`, `Dynamics.IsLocallyAttractivePt`, `Dynamics.IsAsymptoticallyStablePt`, `Dynamics.IsLocallyExpStablePt`, `Dynamics.IsLocallyExpStablePt.isLyapunovStablePt`, `Dynamics.IsLocallyExpStablePt.isLocallyAttractivePt`, `Dynamics.IsLocallyExpStablePt.isAsymptoticallyStablePt`, `Dynamics.IsLocallyExpStablePt.tendsto_atTop`, `Dynamics.isLocallyExpStablePt_conj_iff`.
- `Dynamics.exists_contraction_ball_of_norm_fderiv_lt_one`, `Dynamics.exists_closedBall_contraction_of_norm_fderiv_lt_one`, `Dynamics.isLocallyExpStablePt_of_norm_fderiv_lt_one`, `Dynamics.isAsymptoticallyStablePt_of_norm_fderiv_lt_one`.
- `Dynamics.exists_steinEquiv_norm_conj_lt_one`, `Dynamics.IsDiscreteAttractingPt.exists_stein_contraction_ball`, `Dynamics.IsDiscreteAttractingPt.isLocallyExpStablePt`, `Dynamics.IsDiscreteAttractingPt.isAsymptoticallyStablePt`.
- `Dynamics.nonNormalPlanarMap`, `Dynamics.norm_fderiv_nonNormalPlanarMap_gt_one`, `Dynamics.isDiscreteAttractingPt_nonNormalPlanarMap`, `Dynamics.isLocallyExpStablePt_nonNormalPlanarMap`, `Dynamics.isDiscreteNonhyperbolicPt_add_sq`, `Dynamics.not_isLyapunovStablePt_add_sq`, `Dynamics.not_isLocallyAttractivePt_add_sq`, `Dynamics.not_isLocallyExpStablePt_add_sq`, `Dynamics.isLyapunovStablePt_id_zero`, `Dynamics.not_isLocallyAttractivePt_id_zero`.

**Literature-linked results**

- *theorem, close match* — Stein discrete Lyapunov renorming theorem proving local exponential and asymptotic stability for every attracting fixed point on ℝ^n even when the Euclidean Jacobian operator norm exceeds 1. (9 declarations; Stein 1952)
- *theorem, close match* — Banach-space contraction-ball linearization when ‖DF(x*)‖ &lt; 1, stability hierarchy implications, and neutral nonhyperbolic instability/non-attractivity counterexamples. (47 declarations; Agarwal 2000)

**Sources**: [Agarwal 2000](https://doi.org/10.1201/9781420027020), *Difference Equations and Inequalities*; [Stein 1952](https://doi.org/10.6028/jres.048.010), *Some general theorems on iterants*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Finite-Step Small-Gain Control Lyapunov Functions on `PiLp 2` Networks

`PaperLib.Dynamics.DiscreteStability.NetworkSmallGain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/NetworkSmallGain.lean) · 2 public theorems · 0 definitions · 252 lines

Constructive small-gain Lyapunov aggregation for interconnected discrete-time systems on `PiLp 2` product spaces: combining Rüffer's diagonal scaling `σ_i ∈ K_∞` with local continuous finite-step Lyapunov-like candidates `W_i` satisfying `W_i(x_i(M)) ≤ max_j γ_{ij}(W_j(ξ_j))` under `IsCyclicSmallGain γ` produces an explicit global finite-step control Lyapunov function `V(ξ) = max_i σ_i⁻¹(W_i(ξ_i))` and asymptotic stabilization (Geiselhart et al. 2015, Theorem IV.1).

**Main declarations**

- `Dynamics.isFiniteStepControlLyapunov_of_smallGain`
- `Dynamics.isFiniteStepStabilizing_of_smallGain`

**Literature-linked results**

- *theorem, exact match* — Global max-scaled finite-step control Lyapunov function V(ξ) = max_i σ_i⁻¹(W_i(ξ_i)) and asymptotic stabilization for interconnected discrete-time networks on PiLp 2 under the cyclic small-gain condition, with an asymmetric two-agent witness. (3 declarations; Geiselhart & Wirth 2016)

**Sources**: [Geiselhart & Wirth 2016](https://doi.org/10.1137/14097286x), *Relaxed ISS Small-Gain Theorems for Discrete-Time Systems*; [Grüne & Pannek 2017](https://doi.org/10.1007/978-3-319-46024-6), *Nonlinear Model Predictive Control*


### Ostrowski Local Linear Convergence and Hurwitz-to-Schur Step-Size Criteria

`PaperLib.Dynamics.DiscreteStability.Ostrowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/Ostrowski.lean) · 20 public theorems · 3 definitions · 1,027 lines

This module extends `PaperLib.Dynamics.DiscreteStability` with local asymptotic convergence theory for discrete-time dynamical systems $p_{k+1} = F(p_k)$ near attracting fixed points and explicit Euler step-size criteria for continuous-time linearizations:

1. **Hurwitz-to-Schur step-size bounds (`Dynamics.norm_one_add_mul_lt_one_iff`, `Dynamics.mem_complexifiedSpectrum_id_add_smul_iff`, `Dynamics.isDiscreteAttracting_id_add_smul_iff`, `Dynamics.isDiscreteAttracting_toLin'_one_add_smul_iff`)**: for $\mu \in \mathbb{C}$ with $\mathrm{Re}(\mu) < 0$ and $h > 0$, $\|1 + h\mu\| < 1$ if and only if $h < |\mathrm{Re}(\mu)|^{-1} \cdot 2 / (1 + (\mathrm{Im}(\mu)/\mathrm{Re}(\mu))^2)$, lifting to the complexified spectrum of $I + h L$ and $I + h A$.
2. **Ostrowski's local linear convergence theorem (`Dynamics.exists_isOpen_isBigO_iterate_of_hasFDerivAt`, `Dynamics.exists_isOpen_isBigO_iterate_of_isDiscreteAttractingPt`, `Dynamics.exists_isOpen_tendsto_iterate_of_isDiscreteAttractingPt`, `Dynamics.exists_isOpen_isBigO_iterate_add_smul_of_hasFDerivAt`, `Dynamics.exists_isOpen_isBigO_iterate_of_contDiffAt_diagonalizable`)**: if $F : E \to E$ on a finite-dimensional real normed space fixes $\bar{p} \in \Omega$ ($\Omega$ open) and has Fréchet derivative $L$ at $\bar{p}$ whose complexified eigenvalues satisfy $\|\mu\| < r < 1$, then there is an open neighborhood $U \subseteq \Omega$ of $\bar{p}$ mapped into itself by $F$ on which all iterates $F^{[k]}(x_0)$ remain in $U$, converge to $\bar{p}$, and obey the uniform R-linear estimate $\|F^{[k]}(x_0) - \bar{p}\| \le C \|x_0 - \bar{p}\| r^k$ (hence $\|F^{[k]}(x_0) - \bar{p}\| = \mathcal{O}(r^k)$); furthermore, when $F$ is $C^2$ at $\bar{p}$ and the coordinate Jacobian at $\bar{p}$ is diagonalizable over $\mathbb{C}$ with nonzero spectral radius $\rho < 1$, the exact rate $\mathcal{O}(\rho^k)$ holds.
3. **Planar defective-Jordan and quadratic sharpness witnesses (`Dynamics.jordanHalfMat`, `Dynamics.jordanHalfMap`, `Dynamics.isDiscreteAttractingPt_jordanHalfMap`, `Dynamics.exists_isOpen_isBigO_iterate_jordanHalfMap`, `Dynamics.not_isBigO_half_pow_jordanHalfMap`, `Dynamics.quadSqMap`, `Dynamics.isDiscreteAttractingPt_quadSqMap`, `Dynamics.not_isBigO_zero_pow_quadSqMap`)**: concrete witnesses showing local R-linear convergence for every $r \in (1/2, 1)$ together with failure of the exact spectral-radius rate $\mathcal{O}(|\lambda_{\max}|^k)$ both when the Jacobian has a non-diagonalizable Jordan block and when $\lambda_{\max} = 0$.

**Main declarations**

- `Dynamics.norm_one_add_mul_lt_one_iff`, `Dynamics.mem_complexifiedSpectrum_id_add_smul_iff`, `Dynamics.isDiscreteAttracting_id_add_smul_iff`, `Dynamics.isDiscreteAttracting_toLin'_one_add_smul_iff`.
- `Dynamics.exists_isOpen_isBigO_iterate_of_hasFDerivAt`, `Dynamics.exists_isOpen_isBigO_iterate_of_isDiscreteAttractingPt`, `Dynamics.exists_isOpen_tendsto_iterate_of_isDiscreteAttractingPt`, `Dynamics.exists_isOpen_isBigO_iterate_add_smul_of_hasFDerivAt`, `Dynamics.exists_isOpen_isBigO_iterate_of_contDiffAt_diagonalizable`.
- `Dynamics.jordanHalfMat`, `Dynamics.jordanHalfMap`, `Dynamics.isDiscreteAttractingPt_jordanHalfMap`, `Dynamics.exists_isOpen_isBigO_iterate_jordanHalfMap`, `Dynamics.not_isBigO_half_pow_jordanHalfMap`, `Dynamics.quadSqMap`, `Dynamics.isDiscreteAttractingPt_quadSqMap`, `Dynamics.not_isBigO_zero_pow_quadSqMap`.

**Literature-linked results**

- *theorem, close match* — Exact forward-Euler step-size stability bound h &lt; 2 |Re μ|⁻¹ / (1 + (Im μ / Re μ)²) mapping continuous-time Hurwitz spectra into the open Schur unit disk. (4 declarations; Hairer & Wanner 1996)
- *theorem, exact match* — Ostrowski's local R-linear convergence theorem O((ρ + ε)^k) near attracting fixed points, exact O(|λ_max|^k) rate for C² maps with diagonalizable derivative, and Jordan-block/nilpotent sharpness witnesses. (16 declarations; Ostrowski 1973)

**Sources**: [Ostrowski 1973](https://openalex.org/W1550563201), *Solution of equations in Euclidean and Banach spaces*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*


### Sontag Strict $\mathcal{KL}$ Domination, Restricted Inverses, and Khalil Envelopes

`PaperLib.Dynamics.DiscreteStability.SontagLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/SontagLemma.lean) · 47 public theorems · 4 definitions · 963 lines

Flags: 2 formalization caveats

Reusable comparison-function theory and positive-definite envelope bounds for nonlinear and discrete-time stability analysis under standard Lean axioms:

1. **Restricted-domain class $\mathcal{K}$ inverses (`Dynamics.invClassKOn`)**: domain restriction and global restriction lemmas (`Dynamics.isClassKOn_mono_domain`, `Dynamics.isClassKOn_of_isClassK`) for `ODE.IsClassKOn α a` (`a : EReal`), together with the partial inverse `Dynamics.invClassKOn α a` on `α '' ODE.classKInterval a` and on compact subintervals `[0, α s₀]` (`invClassKOn_top_eq_invClassKInf` at `a = ⊤`).
2. **Strict $\mathcal{KL}$ domination via Sontag's factorization (`Dynamics.isStrictClassKL_sontag`, `Dynamics.exists_isStrictClassKL_ge_of_isClassKL`)**: every composite `(s, t) ↦ θ₁ (θ₂ s * Real.exp (-t))` formed from `ODE.IsClassKInf` functions belongs to `Dynamics.IsStrictClassKL`, and applying `ODE.IsClassKL.exists_isClassKInf_exp_bound` shows every `ODE.IsClassKL` function is dominated on `[0, ∞) × [0, ∞)` by a `Dynamics.IsStrictClassKL` function.
3. **Positive-definite functions and Khalil's radial envelope sandwich bounds (`Dynamics.IsPosDefOn`, `Dynamics.posDefLowerEnvelope`, `Dynamics.posDefUpperEnvelope`, `Dynamics.exists_isClassK_sandwich_of_isPosDefOn`, `Dynamics.exists_isClassKOn_sandwich_of_isPosDefOn`, `Dynamics.exists_isClassKInf_sandwich_of_isPosDefOn_univ`)**: raw spherical-shell lower envelopes $\inf_{s \le \|x\| \le r} f(x)$ and closed-ball upper envelopes $\sup_{\|x\| \le s} f(x)$, their monotonicity and continuity at the origin, and integral-smoothed strictly increasing comparison-function sandwich bounds both locally on closed balls and globally under radial unboundedness.
4. **Planar plateau sharpness witness (`Dynamics.exists_posDefEnvelope_not_strictMonoOn_fin2`)**: concrete radially unbounded continuous positive-definite function on `EuclideanSpace ℝ (Fin 2)` whose raw lower and upper envelopes fail `StrictMonoOn` on a radial plateau while admitting global `ODE.IsClassKInf` sandwich bounds.

**Main declarations**

- `Dynamics.isClassKOn_mono_domain`, `Dynamics.isClassKOn_of_isClassK`, `Dynamics.invClassKOn`, `Dynamics.invClassKOn_def`, `Dynamics.apply_invClassKOn`, `Dynamics.invClassKOn_apply`, `Dynamics.invClassKOn_zero`, `Dynamics.strictMonoOn_invClassKOn`, `Dynamics.continuousOn_invClassKOn`, `Dynamics.isClassKOn_invClassKOn`, `Dynamics.invClassKOn_top_eq_invClassKInf`.
- `Dynamics.isStrictClassKL_sontag`, `Dynamics.exists_isStrictClassKL_ge_of_isClassKL`.
- `Dynamics.IsPosDefOn`, `Dynamics.isPosDefOn_def`, `Dynamics.isPosDefOn_iff`, `Dynamics.posDefLowerEnvelope`, `Dynamics.posDefUpperEnvelope`, `Dynamics.posDefEnvelope_sandwich`, `Dynamics.exists_isClassK_sandwich_of_isPosDefOn`, `Dynamics.exists_isClassKOn_sandwich_of_isPosDefOn`, `Dynamics.exists_isClassKInf_sandwich_of_isPosDefOn_univ`.
- `Dynamics.exists_posDefEnvelope_not_strictMonoOn_fin2`.

**Literature-linked results**

- *theorem, exact match* — Continuity and class-K properties of restricted partial inverses together with Khalil's radial class-K and K_∞ sandwich bounds for continuous positive-definite functions on proper normed spaces. (45 declarations; Kellett 2014)
- *theorem, close match* — Strict class-KL domination of every class-KL function via Sontag's θ₁(θ₂(s) e^{-t}) factorization. (2 declarations; Lin, Sontag & Wang 1996)

**Sources**: [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*; [Lin, Sontag & Wang 1996](https://doi.org/10.1137/s0363012993259981), *A Smooth Converse Lyapunov Theorem for Robust Stability*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*


### Positive-Definite State Measures and Uniform Discrete-Time Lyapunov Stability

`PaperLib.Dynamics.DiscreteStability.UniformLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DiscreteStability/UniformLyapunov.lean) · 40 public theorems · 3 definitions · 473 lines

Reusable discrete-time nonlinear Lyapunov stability infrastructure on topological, pseudometric, and normed spaces (Grüne & Pannek, *Nonlinear Model Predictive Control*, 2nd ed., Springer, 2017, Chapter 2, Theorem 2.19; Grimm, Messina, Tuna & Teel, *IEEE Trans. Automat. Control* 50(5), 546–558, 2005), built on `ODE.IsClassK`, `ODE.IsClassKInf`, and `Dynamics.IsPositiveInvariantSet`:

1. **Order reflection and unboundedness for comparison functions (`Dynamics.isClassK_eq_zero_iff`, `Dynamics.isClassK_pos_iff`, `Dynamics.isClassK_le_iff_le`, `Dynamics.isClassK_lt_iff_lt`, `Dynamics.isClassKInf_iff_unbounded`)**: zero-reflection, positivity, non-strict and strict order-reflection on `[0, ∞)` for `ODE.IsClassK`, radial unboundedness characterization of `ODE.IsClassKInf`, and the rational saturator witness `r ↦ r / (1 + r)` separating `ODE.IsClassK` from `ODE.IsClassKInf` (`Dynamics.isClassK_saturator`, `Dynamics.not_isClassKInf_saturator`).
2. **Positive-definite state measures (`Dynamics.IsStateMeasureOn`, `Dynamics.IsStateMeasure`)**: continuous nonnegative functions `σ : X → ℝ` on a region `R ⊆ X` vanishing on `R` precisely on `G ∩ R`, with `_def`/`_iff` characterizations, dot-notation projections, region monotonicity, class-$\mathcal{K}$ postcomposition, intersection addition, point-to-set distance realization `x ↦ Metric.infDist x G` for nonempty closed `G`, and the norm state measure `x ↦ ‖x‖`.
3. **Uniform discrete-time Lyapunov functions (`Dynamics.IsDiscreteLyapunovOn`)**: regional positive invariance, nonnegativity of `σ` and `V`, class-$\mathcal{K}_\infty$ sandwich bounds `α₁ (σ x) ≤ V x ≤ α₂ (σ x)`, strict class-$\mathcal{K}$ one-step descent `V (g x) ≤ V x - αV (σ x)`, positive invariance of closed and open sublevel sets via `Dynamics.IsPositiveInvariantSet`, uniform $\varepsilon$–$\delta$ Lyapunov stability, asymptotic convergence `σ (g^[k] x₀) → 0` and `V (g^[k] x₀) → 0`, and point-to-set distance convergence `Metric.infDist (g^[k] x₀) G → 0`.
4. **Planar contraction and descent-sharpness witnesses (`Dynamics.euclideanHalfContraction_isDiscreteLyapunovOn`, `Dynamics.not_isDiscreteLyapunovOn_id_norm`)**: quadratic Lyapunov verification for the linear contraction `g x = (1 / 2 : ℝ) • x` on `EuclideanSpace ℝ (Fin 2)`, and sharpness of the strict class-$\mathcal{K}$ descent term `- αV (σ x)` via `g = id` and `σ x = V x = ‖x‖` on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Dynamics.isClassK_eq_zero_iff`, `Dynamics.isClassK_pos_iff`, `Dynamics.isClassK_le_iff_le`, `Dynamics.isClassK_lt_iff_lt`, `Dynamics.isClassKInf_iff_unbounded`, `Dynamics.isClassK_saturator`, `Dynamics.not_isClassKInf_saturator`.
- `Dynamics.IsStateMeasureOn`, `Dynamics.isStateMeasureOn_def`, `Dynamics.isStateMeasureOn_iff`, `Dynamics.IsStateMeasure`, `Dynamics.isStateMeasure_iff`, `Dynamics.IsStateMeasureOn.continuousOn`, `Dynamics.IsStateMeasureOn.nonneg`, `Dynamics.IsStateMeasureOn.eq_zero_iff`, `Dynamics.IsStateMeasureOn.eq_zero_of_mem`, `Dynamics.IsStateMeasureOn.mem_of_eq_zero`, `Dynamics.IsStateMeasureOn.pos_iff`, `Dynamics.IsStateMeasureOn.pos_of_notMem`, `Dynamics.IsStateMeasureOn.mono`, `Dynamics.IsStateMeasureOn.comp_classK`, `Dynamics.IsStateMeasureOn.add`, `Dynamics.isStateMeasure_continuous`, `Dynamics.isStateMeasure_infDist_of_isClosed`, `Dynamics.isStateMeasure_norm`.
- `Dynamics.IsDiscreteLyapunovOn`, `Dynamics.isDiscreteLyapunovOn_def`, `Dynamics.isDiscreteLyapunovOn_iff`, `Dynamics.IsDiscreteLyapunovOn.mapsTo`, `Dynamics.IsDiscreteLyapunovOn.iterate_mem`, `Dynamics.IsDiscreteLyapunovOn.nonneg_measure`, `Dynamics.IsDiscreteLyapunovOn.nonneg_value`, `Dynamics.IsDiscreteLyapunovOn.step_le`, `Dynamics.IsDiscreteLyapunovOn.iterate_le`, `Dynamics.IsDiscreteLyapunovOn.antitone_iterate`, `Dynamics.IsDiscreteLyapunovOn.sublevel_le_invariant`, `Dynamics.IsDiscreteLyapunovOn.sublevel_lt_invariant`, `Dynamics.IsDiscreteLyapunovOn.lyapunov_stable`, `Dynamics.IsDiscreteLyapunovOn.tendsto_measure_zero`, `Dynamics.IsDiscreteLyapunovOn.tendsto_value_zero`, `Dynamics.IsDiscreteLyapunovOn.tendsto_infDist_zero`.
- `Dynamics.euclideanHalfContraction_isDiscreteLyapunovOn`, `Dynamics.not_isDiscreteLyapunovOn_id_norm`.

**Literature-linked results**

- *theorem, exact match* — Order-reflection laws for class-K functions, unboundedness characterization of class-K_∞, and rational saturator witness r / (1 + r). (7 declarations; Kellett 2014)
- *theorem, close match* — Closure properties of positive-definite state measures and uniform discrete-time Lyapunov stability and asymptotic convergence σ(g^[k](x)) → 0 (and infDist → 0) on forward-invariant regions. (33 declarations; Kim, Yoon, Jadbabaie & De Persis 2005)

**Sources**: [Kim, Yoon, Jadbabaie & De Persis 2005](https://doi.org/10.1016/j.sysconle.2005.08.005), *Input-to-state stable finite horizon MPC for neutrally stable linear discrete-time systems with input constraints*; [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*; [Grüne & Pannek 2017](https://doi.org/10.1007/978-3-319-46024-6), *Nonlinear Model Predictive Control*


