# Thermodynamic Formalism

Area `PaperLib.Dynamics.ThermodynamicFormalism` of DeepMind's PaperLib: 24 modules, 946 public theorems, 159 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConvexPressureApprox/Basic` | 57 | Locally Constant Potentials, Pressure Calculus, Cylinder Approximations & Supporting Envelopes |
| `ConvexPressureApprox/Realization` | 9 | Marker-Separated Block-Coding Realization & Kucherenko–Quas Convex-Pressure Approximation |
| `FlowErgodicOpt` | 83 | Continuous-Time Ergodic Optimization on Spaces of Probability Measures |
| `FlowPressureDuality` | 79 | Flow Pressure Duality, Equilibrium Existence, Upper LDP Bounds, and Birkhoff Smoothing |
| `GrowthRate` | 103 | Exponential Growth Rates, Window–Cumulative Equivalence, and Poincaré Critical Exponents |
| `LocalPressureDuality` | 26 | Local Pressure Perturbation, Legendre Duality, and Sharp Local Rühr–Sarig Bounds |
| `MetricPressure` | 31 | Metric Bowen Partition Sums, Uniform Continuity Chains, and Pressure Equivalence |
| `MultifractalSlope` | 29 | Multifractal Slope Function and Legendre Duality for One-Sided SFTs |
| `PartitionEntropy` | 94 | Finite Measurable Partitions and Kolmogorov–Sinai Entropy |
| `PartitionSum` | 71 | Dynamical Spanning Subsets, Partition Sums, and Net–Spanning Submultiplicativity |
| `Pressure` | 22 | Bowen–Walters Topological Pressure: Coincidence, Calculus, Iterates, Factors, and Witnesses |
| `QuasiMultiplicativeGibbs` | 6 | Feng's Gibbs Measure Theorem for Weak Quasi-Multiplicative Potentials |
| `QuasiMultiplicativePressure` | 37 | Weak Quasi-Multiplicative Potentials and Partition-Sum Pressure |
| `RuelleAnalytics` | 18 | Real-Analyticity of One-Sided Ruelle Pressure and Banach-Algebra Observables |
| `SlopeWitnesses` | 3 | Concrete Witnesses for Multifractal Slope and Proportional Potentials |
| `SubsetPressure` | 14 | Bowen–Walters Topological Pressure: Lower-Pressure Calculus, Comap, and Restrictions |
| `TransferOperator` | 86 | Ruelle–Perron–Frobenius Transfer Matrices and Doob Normalization |
| `VariationalPrinciple` | 23 | Variational Principle for Topological Pressure and Equilibrium State Calculus |
| `ZdInvariantMeasures` | 40 | Shift-Invariant Measures, Ergodic Extreme Points, and MMEs on $\mathbb{Z}^d$-Subshifts |
| `ZdPressure` | 45 | Thermodynamic Pressure, Equilibrium States, and Zero-Temperature Limits on $\mathbb{Z}^d$-Shifts |
| `ZeroTempGap/CalibratedSubaction` | 40 | Maximal Ergodic Average and Calibrated Sub-Actions for One-Sided SFTs |
| `ZeroTempGap/GeneralSFT` | 5 | General SFT Zero-Temperature Dichotomy and Super-Exponential Obstruction |
| `ZeroTempGap/IrreducibleReduction` | 4 | Irreducible-to-Primitive Cyclic Block Reduction for Zero-Temperature Pressure |
| `ZeroTempGap/PrimitiveGap` | 21 | Ground-State Subshift, Entropy, and Exponential Pressure Gap (Primitive SFT) |

### Locally Constant Potentials, Pressure Calculus, Cylinder Approximations & Supporting Envelopes

`PaperLib.Dynamics.ThermodynamicFormalism.ConvexPressureApprox.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/ConvexPressureApprox/Basic.lean) · 57 public theorems · 7 definitions · 738 lines

Foundations (under standard Lean axioms) for convex-pressure approximation on one-sided shifts of finite type `OneSidedMarkovSpace T`: locally constant potentials and symbolic Hölder regularity, symbolic pressure calculus and full-shift Birkhoff-sum expansions (using Mathlib's `birkhoffSum` and `ZeroTempGap.CalibratedSubaction`), monotone cylinder approximations `cylinderInfApprox`/`cylinderSupApprox`, and supporting-line intercept envelopes `HasSupportingInterceptsInOn`/`HasSupportingInterceptsIn` with finite piecewise-affine approximations.

**Main declarations**

- Locally constant potentials: `Dynamics.IsLocallyConstantAtLevel`, `Dynamics.IsLocallyConstantPotential`, `Dynamics.IsLocallyConstantAtLevel.isOneSidedHolder`, `Dynamics.IsLocallyConstantPotential.isOneSidedHolder`, `Dynamics.IsLocallyConstantPotential.continuous`.
- Symbolic pressure calculus: `Dynamics.prependFull`, `Dynamics.sftTransferOp_iterate_fullRel_eq_sum`, `Dynamics.le_sftTopologicalPressure_of_frequently`, `Dynamics.sftTopologicalPressure_le_of_eventually`, `Dynamics.sftTopologicalPressure_mono`, `Dynamics.sftTopologicalPressure_add_const`, `Dynamics.abs_sftTopologicalPressure_sub_le`, `Dynamics.abs_sftTopologicalPressure_smul_sub_le`.
- Monotone cylinder approximations: `Dynamics.cylinderInfApprox`, `Dynamics.cylinderSupApprox`, `Dynamics.isLocallyConstantAtLevel_cylinderInfApprox`, `Dynamics.isLocallyConstantAtLevel_cylinderSupApprox`, `Dynamics.abs_sub_cylinderInfApprox_le_of_isOneSidedHolder`, `Dynamics.abs_sub_cylinderSupApprox_le_of_isOneSidedHolder`, `Dynamics.sftTopologicalPressure_cylinderInfApprox_mono`, `Dynamics.sftTopologicalPressure_cylinderSupApprox_anti`, `Dynamics.abs_sftTopologicalPressure_cylinderInfApprox_sub_le`, `Dynamics.tendsto_sftTopologicalPressure_cylinderInfApprox`, `Dynamics.tendsto_sftTopologicalPressure_cylinderSupApprox`.
- Supporting-line intercept envelopes: `Dynamics.HasSupportingInterceptsInOn`, `Dynamics.HasSupportingInterceptsIn`, `Dynamics.HasSupportingInterceptsInOn.convexOn`, `Dynamics.HasSupportingInterceptsInOn.continuousOn_of_isOpen`, `Dynamics.exists_finset_affine_approx_of_hasSupportingInterceptsInOn`.

**Literature-linked results**

- *theorem, close match* — Symbolic Hölder regularity and uniform cylinder approximation of continuous potentials on `OneSidedMarkovSpace T`, monotonicity and 1-Lipschitz calculus of `sftTopologicalPressure`, and finite piecewise-affine lower approximations of convex supporting envelopes. (57 declarations; Ruelle 2004; Bowen 1975; Jenkinson 2006)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic optimization*


### Marker-Separated Block-Coding Realization & Kucherenko–Quas Convex-Pressure Approximation

`PaperLib.Dynamics.ThermodynamicFormalism.ConvexPressureApprox.Realization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/ConvexPressureApprox/Realization.lean) · 9 public theorems · 18 definitions · 1,001 lines

Marker-separated block-coding realization of finite piecewise-affine convex functions as topological pressures of locally constant potentials on a fixed full shift `OneSidedMarkovSpace (FullRel (Fin M))` (`M ≥ 2`), the Kucherenko–Quas convex-pressure approximation theorems on compact subintervals and open half-lines `(α, ∞)`, and nontrivial positive/negative witnesses.

**Main declarations**

- Piecewise-affine realization: `Dynamics.exists_locallyConstant_approx_max_affine`.
- Kucherenko–Quas convex-pressure approximation: `Dynamics.exists_locallyConstant_approx_of_hasSupportingInterceptsInOn`, `Dynamics.exists_seq_locallyConstant_tendsto_pressure_of_Ioi`, `Dynamics.exists_fullShift_seq_locallyConstant_tendsto_pressure`.
- Nontrivial positive and negative witnesses: `Dynamics.hasSupportingInterceptsIn_const_half`, `Dynamics.hasSupportingInterceptsIn_max_zero_id_add`, `Dynamics.not_hasSupportingInterceptsIn_log_two_add_one`, `Dynamics.exists_isLocallyConstantPotential_nontrivial`, `Dynamics.exists_continuous_not_isLocallyConstantPotential`.

**Literature-linked results**

- *theorem, exact match* — Kucherenko–Quas convex-pressure approximation theorem: marker-separated block-coding realization of finite maxima of affine lines and uniform/pointwise approximation of convex functions with permitted supporting intercepts `[0, log M]` by locally constant pressures on `FullRel (Fin M)`. (9 declarations; Kucherenko & Quas 2022; Walters 1982)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Kucherenko & Quas 2022](https://doi.org/10.1007/s00220-022-04466-y), *Flexibility of the Pressure Function*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*


### Continuous-Time Ergodic Optimization on Spaces of Probability Measures

`PaperLib.Dynamics.ThermodynamicFormalism.FlowErgodicOpt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/FlowErgodicOpt.lean) · 83 public theorems · 9 definitions · 1,047 lines

Canonical continuous-time ergodic optimization on `MeasureTheory.ProbabilityMeasure X` (weak-$*$ topology), replacing raw functional states `(X → ℝ) → ℝ`:

1. **Invariant measures**: `flowInvariantProbSet` and `flowInvariantProbOn`, pushforward/integral characterizations, bridges to `flowInvariantProbMeasures` (`FlowBasicSet`), Portmanteau closedness, Prokhorov compactness (for compact `K` without `CompactSpace X`), weak-$*$ continuity of integration on compactly supported measures, and `ℝ≥0`/weak-$*$ convexity.
2. **Empirical measures & Krylov–Bogoliubov**: `empiricalProbMeasure` (uniform Lebesgue pushforward on `(0, T]`), Birkhoff integral identity, uniform asymptotic invariance `(2 * |s| / T) * ‖f‖`, and Krylov–Bogoliubov cluster-point and existence theorems.
3. **Time-average invariance & cohomology**: Fubini identity `∫ φ^T dμ = T * ∫ φ dμ` and invariance of invariant integrals under `IsFlowCohomologousOn` without transfer-function regularity.
4. **Ergodic optimization**: `maxBirkhoffAvg`, `minBirkhoffAvg`, `ergodicMax`, `ergodicMin`, subadditivity/superadditivity, attainment, cohomology invariance, and `T → ∞` limit / `sInf`–`sSup` identities.
5. **Witnesses**: identity flow on `Bool`, and $2$-periodic rotation on `AddCircle (2 : ℝ)` giving strict separation `ergodicMax < sSup (Set.range φ)`.

**Main declarations**

- `Dynamics.flowInvariantProbSet`, `Dynamics.flowInvariantProbOn`, `Dynamics.mem_flowInvariantProbSet_iff_map_eq`, `Dynamics.mem_flowInvariantProbSet_iff_forall_integral_eq`, `Dynamics.mem_flowInvariantProbMeasures_iff_mem_flowInvariantProbOn`, `Dynamics.isClosed_flowInvariantProbSet`, `Dynamics.isClosed_flowInvariantProbOn`, `Dynamics.isCompact_flowInvariantProbSet`, `Dynamics.isCompact_flowInvariantProbOn`, `Dynamics.continuousOn_integral_of_isCompact`, `Dynamics.convex_toMeasure_image_flowInvariantProbSet`, `Dynamics.convex_toWeakDualBCF_image_flowInvariantProbOn`.
- `Dynamics.empiricalProbMeasure`, `Dynamics.integral_empiricalProbMeasure`, `Dynamics.abs_integral_comp_sub_integral_empiricalProbMeasure_le`, `Dynamics.mem_flowInvariantProbOn_of_mapClusterPt_empiricalProbMeasure`, `Dynamics.nonempty_flowInvariantProbOn`, `Dynamics.nonempty_flowInvariantProbSet`.
- `Dynamics.integral_flowBirkhoffIntegral_eq_mul_of_integrable`, `Dynamics.integral_flowBirkhoffIntegral_eq_mul`, `Dynamics.inv_mul_integral_flowBirkhoffIntegral_eq`, `Dynamics.integral_eq_of_isFlowCohomologousOn`.
- `Dynamics.maxBirkhoffAvg`, `Dynamics.minBirkhoffAvg`, `Dynamics.ergodicMax`, `Dynamics.ergodicMin`, `Dynamics.maxBirkhoffAvg_add_le`, `Dynamics.minBirkhoffAvg_add_ge`, `Dynamics.exists_mem_flowInvariantProbOn_eq_ergodicMax`, `Dynamics.exists_mem_flowInvariantProbOn_eq_ergodicMin`, `Dynamics.ergodicMax_le_maxBirkhoffAvg_div`, `Dynamics.tendsto_maxBirkhoffAvg_div_ergodicMax`, `Dynamics.sInf_maxBirkhoffAvg_div_eq_ergodicMax`, `Dynamics.tendsto_minBirkhoffAvg_div_ergodicMin`, `Dynamics.sSup_minBirkhoffAvg_div_eq_ergodicMin`.
- `Dynamics.ergodicMax_id_bool`, `Dynamics.ergodicMin_id_bool`, `Dynamics.circleRotationFlow`, `Dynamics.circleCosPotential`, `Dynamics.ergodicMax_circleRotationFlow_eq_zero`, `Dynamics.ergodicMax_circleRotationFlow_lt_sSup`.

**Literature-linked results**

- *theorem, close match* — Weak-* closedness, Prokhorov compactness, and Krylov–Bogoliubov cluster-point existence on compactly supported invariant probability measures, flow-cohomology invariance, and continuous-time Jenkinson ergodic-optimization duality `lim_{T → ∞} maxBirkhoffAvg / T = ergodicMax`. (83 declarations; Jenkinson 2006; Jenkinson 2018; Bousch 2001)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic optimization*; [Jenkinson 2018](https://doi.org/10.1017/etds.2017.142), *Ergodic optimization in dynamical systems*; [Bousch 2001](https://doi.org/10.1016/s0012-9593(00)01062-4), *La condition de Walters*


### Flow Pressure Duality, Equilibrium Existence, Upper LDP Bounds, and Birkhoff Smoothing

`PaperLib.Dynamics.ThermodynamicFormalism.FlowPressureDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/FlowPressureDuality.lean) · 79 public theorems · 11 definitions · 1,027 lines

Flags: 2 formalization caveats

Reusable thermodynamic-formalism infrastructure on compact spaces and continuous-time flows: (1) generalized Fenchel–Legendre duality (`shiftedPressure`, `fenchelRate`, `fenchelEntropy` in `EReal`, unconditional duality, weak* semicontinuity, convexity/concavity, tangent-functional zero set, 1-Lipschitz and line-convexity pressure laws); (2) upper semicontinuity, Walters equilibrium attainment, and weak* approximation stability (`probFreeEnergy`, `IsEquilibriumStateOn`); (3) compact finite-open-cover upper large-deviation bound (Giry measurability, `ℝ≥0∞` exponential Markov, abstract/closed/continuous-time upper LDP); (4) flow cohomology and Birkhoff smoothing (`birkhoffAvgPotential`, `birkhoffSmoothingTransfer`, $C^1$ orbit smoothing, exact coboundary identity, sharp bound `M * |T| / 2`, joint continuity, `IsFlowCohomologousOn`); (5) non-vacuous `Fin 2` Gibbs/Shannon witnesses (`binaryGibbsPressure`, `binaryShannonEntropy`).

**Main declarations**

- Duality: `shiftedPressure`, `fenchelRate`, `fenchelEntropy`, `fenchelRate_eq_sub_fenchelEntropy`, `fenchelRate_add_integral_add_fenchelEntropy`, `lowerSemicontinuous_fenchelRate`, `upperSemicontinuous_fenchelEntropy`, `fenchelRate_convexComb_le`, `le_fenchelEntropy_convexComb`, `le_fenchelEntropy_of_freeEnergy_le`, `fenchelRate_eq_of_fenchelEntropy_eq`, `fenchelRate_eq_zero_iff`, `fenchelRate_eq_zero_iff_fenchelEntropy_eq`, `abs_sub_le_norm_of_mono_add_const`, `lipschitzWith_one_of_mono_add_const`, `convexOn_line_of_convexOn`, `convexOn_ray_of_convexOn`.
- Equilibrium: `probFreeEnergy`, `IsEquilibriumStateOn`, `upperSemicontinuousOn_probFreeEnergy`, `exists_isEquilibriumStateOn_of_isCompact`, `isEquilibriumStateOn_of_mapClusterPt_ge`, `isEquilibriumStateOn_of_mapClusterPt_tendsto`, `exists_mapClusterPt_and_isEquilibriumStateOn_of_isCompact`, `exists_mapClusterPt_and_isEquilibriumStateOn_of_isClosed`.
- Upper LDP: `exists_finset_subset_iUnion_fenchelRate`, `exists_finset_subset_iUnion_fenchelRate_of_isClosed`, `measurable_integral_continuousMap`, `exp_mul_measure_gt_le_lintegral`, `limsup_inv_mul_log_le_neg_iInf_fenchelRate_of_isCompact`, `limsup_inv_mul_log_le_neg_iInf_fenchelRate_of_isClosed`, `limsup_inv_mul_log_atTop_le_neg_iInf_fenchelRate`.
- Smoothing: `birkhoffAvgPotential`, `birkhoffSmoothingTransfer`, `hasDerivAt_birkhoffAvgPotential_orbit`, `isOrbitContinuous_birkhoffAvgPotential`, `flowBirkhoffIntegral_birkhoffAvgPotential_sub`, `abs_birkhoffSmoothingTransfer_le`, `isFlowCohomologousOn_birkhoffAvgPotential`, `continuous_birkhoffAvgPotential`, `continuous_birkhoffSmoothingTransfer`, `isFlowCohomologousOn_birkhoffAvgPotential_flow`.
- Witnesses: `binaryGibbsPressure`, `binaryShannonEntropy`, `binaryUniformProb`, `binaryDiracZeroProb`, `fenchelEntropy_binaryGibbsPressure`, `fenchelRate_binaryGibbsPressure_zero_uniform`, `fenchelRate_binaryGibbsPressure_zero_diracZero`, `fenchelRate_binaryGibbsPressure_zero_diracZero_pos`, `isEquilibriumStateOn_binaryUniformProb`, `not_isEquilibriumStateOn_binaryDiracZeroProb`.

**Literature-linked results**

- *theorem, close match* — Extended-real Fenchel–Legendre pressure–entropy duality, Walters upper-semicontinuous equilibrium attainment, compact finite-cover upper large-deviation bounds, and `C^1` orbitwise Birkhoff coboundary smoothing `φ_T - φ = d/dt u_T` with sharp `M |T| / 2` sup bound. (79 declarations; Ruelle 2004; Keller 1998; Walters 1975)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Walters 1975](https://doi.org/10.2307/2373682), *A Variational Principle for the Pressure of Continuous Transformations*


### Exponential Growth Rates, Window–Cumulative Equivalence, and Poincaré Critical Exponents

`PaperLib.Dynamics.ThermodynamicFormalism.GrowthRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/GrowthRate.lean) · 103 public theorems · 11 definitions · 1,102 lines

Self-contained analytic core for continuous- and discrete-time exponential growth rates in `EReal` (via `ENNReal.log` on `ℝ≥0∞`-valued observables, extending `ExpGrowth.expGrowthSup` / `expGrowthInf`), window/shell vs. cumulative equivalences (Pollicott's lemma), ratio decay under rate gaps, and weighted Poincaré series critical exponents with Cauchy–Hadamard identification.

**Main declarations**

- Continuous & discrete rates: `upperExpRate`, `lowerExpRate`, `upperExpRate_inv`, `lowerExpRate_inv`, `upperExpRate_le_iff`, `le_upperExpRate_iff`, `le_lowerExpRate_iff`, `upperExpRate_ofReal_eq_limsup_log_div`, `lowerExpRate_ofReal_eq_liminf_log_div`, `tendsto_real_log_div_of_lowerExpRate_eq_upperExpRate`, `upperExpRate_mul_of_tendsto_zero`, `upperExpRate_const_mul`, `upperExpRate_rpow_mul`, `upperExpRate_pow_mul`, `upperExpRate_exp_mul`, `upperExpRate_sup`, `upperExpRate_add`, `upperExpRate_sum`, `upperExpRate_shift`, `expGrowthSup_le_upperExpRate`, `upperExpRate_comp_floor`, `upperExpRate_eq_expGrowthSup_of_monotone`, `Dynamics.expGrowthSup_shift`.
- Sums & exponential gaps: `cumulativeSum`, `discreteWindowSum`, `expGrowthSup_cumulativeSum_le`, `expGrowthSup_cumulativeSum_of_ne_zero`, `expGrowthSup_cumulativeSum_eq_of_pos`, `expGrowthSup_discreteWindowSum`, `upperExpRate_add_of_lt`, `frequently_div_le_exp_of_upperExpRate_lt`, `exists_seq_div_tendsto_zero_of_upperExpRate_lt`, `eventually_div_le_exp_of_upperExpRate_lt_lowerExpRate`, `tendsto_div_zero_of_upperExpRate_lt_lowerExpRate`, `tendsto_div_zero_of_expGrowthSup_lt_expGrowthInf`.
- Weighted families & Poincaré series: `shellSum`, `cumulativeWeight`, `windowWeight`, `upperExpRate_windowWeight_eq_of_pos`, `upperExpRate_windowWeight_eq_expGrowthSup_shellSum`, `upperExpRate_cumulativeWeight_eq_max_zero_shellSum`, `upperExpRate_cumulativeWeight_eq_windowWeight_of_pos`, `poincareSeries`, `criticalExponent`, `criticalExponent_add_mul`, `criticalExponent_congr_weight_bounded`, `criticalExponent_congr_length_bounded`, `criticalExponent_eq_expGrowthSup_shellSum`, `criticalExponent_eq_upperExpRate_windowWeight`, `criticalExponent_eq_upperExpRate_cumulativeWeight`, `poincareSeriesOn`, `criticalExponentOn`, `criticalExponentOn_union`, `criticalExponentOn_biUnion`.
- Witnesses: `poincareSeries_nat_linear_lt_top_iff`, `criticalExponent_nat_linear`, `expGrowthSup_neg_exp_lt_cumulativeSum`, `exp_gap_witness`, `criticalExponent_ne_expGrowthSup_shellSum_of_infinite_shell`.

**Literature-linked results**

- *theorem, close match* — Algebraic calculus of `upperExpRate`/`lowerExpRate`, Pollicott window-versus-cumulative growth-rate equivalence, exponential ratio decay across strict rate gaps, and Cauchy–Hadamard identification of Poincaré series critical exponents. (103 declarations; Parry & Pollicott 1990; Pesin 1997; Bowen 1975)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Parry & Pollicott 1990](https://openalex.org/W1597540527), *Zeta Functions and the Periodic Orbit Structure of Hyperbolic Dynamics*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Local Pressure Perturbation, Legendre Duality, and Sharp Local Rühr–Sarig Bounds

`PaperLib.Dynamics.ThermodynamicFormalism.LocalPressureDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/LocalPressureDuality.lean) · 26 public theorems · 2 definitions · 1,453 lines

This module provides (under standard Lean axioms) analytic foundations for thermodynamic formalism:

1. **Simple-eigenvalue $C^n$ ($n \ge 2$, including $C^\omega$ real-analytic) perturbation theory** on a real Banach space `B`: given a `C^n` family `L : ℝ → (B →L[ℝ] B)` (`2 ≤ n` in `WithTop ℕ∞`, including `n = 2`, `∞`, and `ω`) whose operator `L 0` has a simple positive eigenvalue `lam₀ > 0` with right eigenvector `h₀`, left eigenfunctional `ν₀` (`ν₀ h₀ = 1`), and invertible `1 - U` for the reduced operator `U := lam₀⁻¹ • L 0 - ContinuousLinearMap.smulRight ν₀ h₀` (including the Neumann series criterion `Summable (fun n ↦ ‖U ^ n‖)`), we apply the `C^n` inverse function theorem to construct a `C^n` eigenbranch `(h, lam)` near `0` and prove the exact first- and second-derivative formulas for `p t := Real.log (lam t)`.
2. **Banach-algebra multiplication specialization & Green–Kubo variance formula**: for a commutative real Banach algebra `B`, `L₀ : B →L[ℝ] B`, and `ψ : B`, the exponentially twisted family `L t := L₀.comp (ContinuousLinearMap.mul ℝ B (NormedSpace.exp (t • ψ)))` is real-analytic (`C^ω`), giving real-analytic (`AnalyticAt ℝ`) branches `h`, `lam`, and `p t = Real.log (lam t)` at `0` with `deriv p 0 = ν₀ (ψ * h₀)` and second derivative given by the centered variance plus the resolvent / Green–Kubo correlation series.
3. **Local convex Legendre duality, restricted variational envelope, and sharp local Rühr–Sarig bounds**: for any $C^2$ (respectively real-analytic) function `p : ℝ → ℝ` with `0 < deriv (deriv p) 0`, we establish the sharp local Legendre lower bound with constant `Real.sqrt (2 * deriv (deriv p) 0)`, define the restricted variational envelope `Dynamics.restrictedPressure F I a := sSup {r | ∃ μ, I μ = a ∧ r = F μ}`, prove `ContDiffAt ℝ 2 (restrictedPressure F I) (deriv p 0)` (and `AnalyticAt ℝ (restrictedPressure F I) (deriv p 0)` when `AnalyticAt ℝ p 0`) with `deriv (deriv (restrictedPressure F I)) (deriv p 0) = -(deriv (deriv p) 0)⁻¹`, and deduce both local-observable and pressure-gap forms of the sharp local Rühr–Sarig inequality.
4. **Concrete witnesses**: explicit verification on the two-symbol Bernoulli pressure `p t = Real.log (1 + Real.exp t)` (`deriv p 0 = 1 / 2`, `deriv (deriv p) 0 = 1 / 4`, `Q''(1 / 2) = -4`, sharp constant `1 / Real.sqrt 2`), realized both through binary Shannon entropy and through the $2 \times 2$ all-ones transfer operator on `Fin 2 → ℝ`.

**Main declarations**

- `Dynamics.one_sub_mul_tsum_pow_eq_one`, `Dynamics.tsum_pow_mul_one_sub_eq_one`, `Dynamics.exists_inv_one_sub_of_summable_norm_pow`: Neumann-series resolvent inverse.
- `Dynamics.exists_contDiffAt_simpleEigenvalue`: simple-eigenvalue `C^n` (`2 ≤ n`, including `C^ω`) implicit function theorem and exact first/second derivatives of the log-eigenvalue branch.
- `Dynamics.contDiff_comp_mul_exp`, `Dynamics.deriv_comp_mul_exp_zero`, `Dynamics.deriv_deriv_comp_mul_exp_zero`, `Dynamics.exists_contDiffAt_simpleEigenvalue_mul_exp`, `Dynamics.exists_contDiffAt_simpleEigenvalue_mul_exp_greenKubo`: real-analytic Banach-algebra exponential twisting and Green–Kubo variance formula.
- `Dynamics.local_legendre_lower_bound`: sharp local Legendre lower bound with constant `(1 + ε) * Real.sqrt (2 * deriv (deriv p) 0)`.
- `Dynamics.restrictedPressure`, `Dynamics.restrictedPressure_def`, `Dynamics.le_restrictedPressure`, `Dynamics.restrictedPressure_le`, `Dynamics.restrictedPressure_eq_of_isGreatest`: restricted variational envelope and order API.
- `Dynamics.eventually_eq_deriv_of_variational_eq`, `Dynamics.contDiffAt_restrictedPressure`, `Dynamics.analyticAt_restrictedPressure`, `Dynamics.restrictedPressure_at_deriv_zero`, `Dynamics.deriv_restrictedPressure_at_deriv_zero`, `Dynamics.deriv_deriv_restrictedPressure_at_deriv_zero`, `Dynamics.deriv_deriv_restrictedPressure_neg`: Fermat equilibrium identity and `C^2`/real-analytic duality for the restricted variational envelope.
- `Dynamics.local_ruhr_sarig_bound_of_abs_sub_lt`, `Dynamics.local_ruhr_sarig_bound_of_pressure_gap`: sharp local Rühr–Sarig inequalities.
- `Dynamics.bernoulli_log_pressure_witness`, `Dynamics.bernoulli_restrictedPressure_witness`, `Dynamics.bernoulli_transfer_greenKubo_witness`: concrete witnesses for `p t = Real.log (1 + Real.exp t)`.

**Literature-linked results**

- *theorem, close match* — Simple-eigenvalue `C^n` and real-analytic `C^ω` Banach-space perturbation via the inverse function theorem, exact first-derivative equilibrium expectation and Green–Kubo second-derivative variance formula for twisted Banach-algebra operators, and local Legendre / Rühr–Sarig bounds. (26 declarations; Ruelle 2004; Sarig 1999; Parry & Pollicott 1990)

**Sources**: [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Sarig 1999](https://doi.org/10.1017/s0143385799146820), *Thermodynamic formalism for countable Markov shifts*; [Parry & Pollicott 1990](https://openalex.org/W1597540527), *Zeta Functions and the Periodic Orbit Structure of Hyperbolic Dynamics*


### Metric Bowen Partition Sums, Uniform Continuity Chains, and Pressure Equivalence

`PaperLib.Dynamics.ThermodynamicFormalism.MetricPressure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/MetricPressure.lean) · 31 public theorems · 4 definitions · 912 lines

This module develops compact metric-space thermodynamic formalism infrastructure building on `PaperLib.Dynamics.ThermodynamicFormalism.Pressure` and `PaperLib.Dynamics.TopologicalEntropy.Metric`:

1. **Exponential rate and uniform-continuity helpers**: `Dynamics.expGrowthSup_ofReal_exp`, `Dynamics.exists_abs_le_of_continuous`, `Dynamics.abs_birkhoffSum_le_mul`, the compact-metric modulus of continuity `Dynamics.exists_uniform_osc_tendsto_zero`, and uniform-continuity step chains `Dynamics.exists_pos_delta_chain_of_continuous`.
2. **Metric Bowen partition sums**: non-strict Bowen spanning (`Dynamics.IsClosedBowenSpanning`), strict Bowen separation (`Dynamics.IsStrictBowenSeparated`), and scale-weighted partition sums `Dynamics.metricBowenSpanSum` and `Dynamics.metricBowenSepSum` in `ℝ≥0∞`, with monotonicity, positivity, finiteness, and mutual spanning–separated inequalities.
3. **Bowen–Walters pressure equivalence**: coincidence of `Dynamics.topologicalPressure` on compact metric spaces with both the `ε → 0⁺` spanning and separated growth rates (`Dynamics.tendsto_expGrowthSup_metricBowenSpanSum_eq_topologicalPressure`, `Dynamics.tendsto_expGrowthSup_metricBowenSepSum_eq_topologicalPressure`), lower finiteness and scale-level finiteness on compact metric spaces (`Dynamics.topologicalPressure_univ_ne_bot`, `Dynamics.expGrowthSup_metricBowenSepSum_lt_top`), and a binary full-shift separation witness (`Dynamics.metricBowen_bool_shift_witness`).

**Main declarations**

- `Dynamics.expGrowthSup_ofReal_exp`, `Dynamics.exists_abs_le_of_continuous`, `Dynamics.abs_birkhoffSum_le_mul`, `Dynamics.exists_uniform_osc_tendsto_zero`, `Dynamics.exists_pos_delta_chain_of_continuous`.
- `Dynamics.IsClosedBowenSpanning`, `Dynamics.IsStrictBowenSeparated`, `Dynamics.metricBowenSpanSum`, `Dynamics.metricBowenSepSum`, `Dynamics.metricBowenSpanSum_le_metricBowenSepSum`, `Dynamics.metricBowenSepSum_le_exp_mul_metricBowenSpanSum`.
- `Dynamics.topologicalPressure_eq_iSup_metricBowenSpanSum`, `Dynamics.tendsto_expGrowthSup_metricBowenSpanSum_eq_topologicalPressure`, `Dynamics.topologicalPressure_eq_iSup_metricBowenSepSum`, `Dynamics.tendsto_expGrowthSup_metricBowenSepSum_eq_topologicalPressure`, `Dynamics.topologicalPressure_univ_ne_bot`, `Dynamics.expGrowthSup_metricBowenSepSum_lt_top`, `Dynamics.metricBowen_bool_shift_witness`.

**Literature-linked results**

- *theorem, exact match* — Spanning-versus-separated partition-sum sandwich inequalities on compact metric spaces and Bowen–Walters equivalence of uniform-space `topologicalPressure` with both `ε → 0⁺` metric spanning and separated growth rates. (31 declarations; Walters 1982; Walters 1975; Bowen 1975)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Walters 1975](https://doi.org/10.2307/2373682), *A Variational Principle for the Pressure of Continuous Transformations*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Multifractal Slope Function and Legendre Duality for One-Sided SFTs

`PaperLib.Dynamics.ThermodynamicFormalism.MultifractalSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/MultifractalSlope.lean) · 29 public theorems · 7 definitions · 1,463 lines

Develops the implicit multifractal slope function $\beta(q)$ solving $\mathcal{P}(\beta(q)\varphi + q\psi) = 0$ for strictly negative one-sided $\rho$-Hölder potentials $\varphi < 0$ on primitive finite-alphabet shifts of finite type `OneSidedMarkovSpace T`, together with its real-analyticity, convexity, derivative formula, asymptotic ratio limits, and Legendre transform $\beta^*(\alpha)$ (with concrete Bernoulli and proportional witnesses in `PaperLib.Dynamics.ThermodynamicFormalism.SlopeWitnesses`):

- Implicit slope function `Dynamics.sftSlopeBeta` (`Dynamics.existsUnique_sftTopologicalPressure_eq_zero`), global convexity (`Dynamics.convexOn_sftSlopeBeta`), real-analyticity (`Dynamics.analyticAt_sftSlopeBeta`), and exact equilibrium-ratio derivative (`Dynamics.hasDerivAt_sftSlopeBeta`, `Dynamics.deriv_sftSlopeBeta_eq_neg_ratio`).
- Invariant-measure ratio endpoints `Dynamics.invRatioInf` and `Dynamics.invRatioSup`, cyclic periodic SFT points `Dynamics.periodicMarkovSeq` (`Dynamics.isPeriodicPt_periodicMarkovSeq`, `Dynamics.periodic_measure_mem_invariantRatios`), equivalence with `birkhoffRatioLower` / `birkhoffRatioUpper` on one-sided full shifts (`Dynamics.invRatioInf_fullRel_eq_birkhoffRatioLower`, `Dynamics.invRatioSup_fullRel_eq_birkhoffRatioUpper`), and asymptotic limits of $-\beta'(q)$ as $q \to \pm\infty$ (`Dynamics.tendsto_neg_deriv_sftSlopeBeta_atTop`, `Dynamics.tendsto_neg_deriv_sftSlopeBeta_atBot`).
- Legendre transform `Dynamics.sftBetaStar`: nonnegativity (`Dynamics.sftBetaStar_nonneg`), concavity (`Dynamics.concaveOn_sftBetaStar`), closed-interval continuity (`Dynamics.continuousOn_sftBetaStar`), and interior slope attainment (`Dynamics.exists_neg_deriv_sftSlopeBeta_eq_and_sftBetaStar_eq`).

**Main declarations**

- `Dynamics.sftSlopeBeta`, `Dynamics.sftSlopeBeta_def`, `Dynamics.existsUnique_sftTopologicalPressure_eq_zero`, `Dynamics.sftTopologicalPressure_sftSlopeBeta`, `Dynamics.eq_sftSlopeBeta_of_sftTopologicalPressure_eq_zero`, `Dynamics.convexOn_sftSlopeBeta`, `Dynamics.analyticAt_sftSlopeBeta`, `Dynamics.hasDerivAt_sftSlopeBeta`, `Dynamics.deriv_sftSlopeBeta_eq_neg_ratio`.
- `Dynamics.invariantMeasureRatios`, `Dynamics.invRatioInf`, `Dynamics.invRatioSup`, `Dynamics.invRatioInf_le_invRatioSup`, `Dynamics.periodicMarkovSeq`, `Dynamics.periodicMarkovSeq_def`, `Dynamics.periodicMarkovSeq_val_apply`, `Dynamics.isPeriodicPt_periodicMarkovSeq`, `Dynamics.periodicMarkovSeq_fullRel_eq_periodicSeq`, `Dynamics.periodic_measure_mem_invariantRatios`, `Dynamics.invRatioInf_fullRel_eq_birkhoffRatioLower`, `Dynamics.invRatioSup_fullRel_eq_birkhoffRatioUpper`, `Dynamics.tendsto_neg_deriv_sftSlopeBeta_atTop`, `Dynamics.tendsto_neg_deriv_sftSlopeBeta_atBot`.
- `Dynamics.sftBetaStar`, `Dynamics.sftBetaStar_def`, `Dynamics.sftBetaStar_nonneg`, `Dynamics.concaveOn_sftBetaStar`, `Dynamics.continuousOn_sftBetaStar`, `Dynamics.exists_neg_deriv_sftSlopeBeta_eq_and_sftBetaStar_eq`.

**Literature-linked results**

- *theorem, close match* — Unique existence, global convexity, real-analyticity, and equilibrium-ratio derivative `-∫ ψ dμ_q / ∫ φ dμ_q` of `sftSlopeBeta`, asymptotic slope limits as `q → ±∞`, and Legendre multifractal duality on primitive one-sided SFTs. (29 declarations; Pesin 1997; Parry & Pollicott 1990; Bowen 1975)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Parry & Pollicott 1990](https://openalex.org/W1597540527), *Zeta Functions and the Periodic Orbit Structure of Hyperbolic Dynamics*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Finite Measurable Partitions and Kolmogorov–Sinai Entropy

`PaperLib.Dynamics.ThermodynamicFormalism.PartitionEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/PartitionEntropy.lean) · 94 public theorems · 11 definitions · 1,101 lines

Flags: 1 formalization caveat

Finite measurable partitions, refinements, dynamical joins, static and conditional Shannon partition entropies, strong subadditivity, Fekete convergence of dynamical partition entropy rates, iterate power laws, measurable conjugacy invariance, and periodic vs. Bernoulli shift witnesses.

**Main declarations**

- `IsMeasurablePartition`, `IsPartitionRefinement`, `partitionJoin`, `partitionPreimage`, `dynPartition`, `setFamilyEntropy`, `condSetFamilyEntropy`, `dynPartitionEntropy`, `ksEntropy`.
- `setFamilyEntropy_join`, `condSetFamilyEntropy_anti_right`, `setFamilyEntropy_strong_subadditivity`, `ksEntropy_iterate`, `ksEntropy_congr`, `dynPartitionEntropy_bernoulli_eq_log_two`.

**Literature-linked results**

- *theorem, exact match* — Chain rule, conditioning monotonicity, and strong subadditivity of partition entropy, Fekete convergence of `H_μ(⋁_{i<n} T^{-i} P) / n`, iterate scaling `h_μ(T^k) = k h_μ(T)`, measurable conjugacy invariance, and exact `log 2` evaluation on the `(1/2, 1/2)` Bernoulli shift. (94 declarations; Walters 1982; Einsiedler & Ward 2010; Sinai 1972)

**Sources**: [Cornfeld, Fomin & Sinai 1982](https://doi.org/10.1007/978-1-4615-6927-5), *Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Sinai 1972](https://doi.org/10.1070/rm1972v027n04abeh001383), *Gibbs measures in ergodic theory*


### Dynamical Spanning Subsets, Partition Sums, and Net–Spanning Submultiplicativity

`PaperLib.Dynamics.ThermodynamicFormalism.PartitionSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/PartitionSum.lean) · 71 public theorems · 11 definitions · 959 lines

This module introduces `(U, n)`-dynamical spanning subsets (`Dynamics.IsDynSpanningOf`), separated-net and spanning partition sums (`Dynamics.netPartitionSum`, `Dynamics.spanPartitionSum`), and entourage/uniform-space Bowen–Walters topological pressures (`Dynamics.topologicalPressure`, `Dynamics.topologicalPressureInf`, `Dynamics.spanTopologicalPressure`, `Dynamics.spanTopologicalPressureInf`), establishing exact entropy recovery at zero potential, net–spanning equivalence, spanning submultiplicativity.

**Main declarations**

- `Dynamics.IsDynSpanningOf`, `Dynamics.netPartitionSum`, `Dynamics.spanPartitionSum`: `(U, n)`-spanning subsets and potential-weighted separated and spanning partition sums in `ℝ≥0∞`.
- `Dynamics.netPressureEntourage`, `Dynamics.netPressureInfEntourage`, `Dynamics.spanPressureEntourage`, `Dynamics.spanPressureInfEntourage`, `Dynamics.topologicalPressure`, `Dynamics.topologicalPressureInf`, `Dynamics.spanTopologicalPressure`, `Dynamics.spanTopologicalPressureInf`: pressures in `EReal`.
- `Dynamics.netPartitionSum_zero`, `Dynamics.topologicalPressure_zero`, `Dynamics.topologicalPressureInf_zero`: exact entropy recovery at zero potential.
- `Dynamics.spanPartitionSum_comp_le_netPartitionSum`, `Dynamics.netPartitionSum_le_exp_mul_spanPartitionSum`, `Dynamics.topologicalPressure_eq_spanTopologicalPressure`, `Dynamics.topologicalPressureInf_eq_spanTopologicalPressureInf`: net–spanning equivalence.
- `Dynamics.spanPartitionSum_mul_le_exp_mul_pow`: submultiplicativity of spanning partition sums.

**Literature-linked results**

- *theorem, close match* — Exact recovery of topological entropy at zero potential, mutual entourage sandwiching and equality between separated-net and spanning topological pressures, and submultiplicativity of spanning partition sums on invariant subsets. (71 declarations; Walters 1982; Walters 1975; Pesin & Pitskel' 1984)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Walters 1975](https://doi.org/10.2307/2373682), *A Variational Principle for the Pressure of Continuous Transformations*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0274707-x), *Entropy for group endomorphisms and homogeneous spaces*; [Pesin & Pitskel' 1984](https://doi.org/10.1007/bf01083692), *Topological pressure and the variational principle for noncompact sets*


### Bowen–Walters Topological Pressure: Coincidence, Calculus, Iterates, Factors, and Witnesses

`PaperLib.Dynamics.ThermodynamicFormalism.Pressure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/Pressure.lean) · 22 public theorems · 2 definitions · 943 lines

Building on `PaperLib.Dynamics.ThermodynamicFormalism.PartitionSum`, this module establishes coincidence of lower and upper Bowen–Walters topological pressure, the algebraic, cohomological, convexity, iterate-power, and semiconjugacy calculus of `Dynamics.topologicalPressure`, exact identity-map evaluation, and finite separation witnesses.

**Main declarations**

- `Dynamics.topologicalPressureInf_eq_topologicalPressure_of_mapsTo`, `Dynamics.topologicalPressureInf_eq_topologicalPressure`: coincidence of lower and upper pressure.
- `Dynamics.topologicalPressure_mono_subset`, `Dynamics.topologicalPressure_mono`, `Dynamics.topologicalPressure_mono_of_mapsTo`, `Dynamics.topologicalPressure_add_const`, `Dynamics.topologicalPressure_le_add_of_sub_le`: monotonicity, shifts, and difference bounds.
- `Dynamics.coverEntropy_sub_le_topologicalPressure`, `Dynamics.topologicalPressure_le_coverEntropy_add`, `Dynamics.topologicalPressure_ne_bot_of_mapsTo`, `Dynamics.netPressureEntourage_lt_top_of_isCompact_invariant`, `Dynamics.topologicalPressure_ne_top_of_coverEntropy_lt_top`: entropy sandwich and finiteness.
- `Dynamics.netPartitionSum_smul_add_le_rpow_mul_rpow`, `Dynamics.topologicalPressure_smul_add_le_of_mapsTo`, `Dynamics.convexOn_univ_toReal_topologicalPressure`: Hölder log-convexity and convexity on `C(X, ℝ)`.
- `Dynamics.topologicalPressure_add_coboundary`, `Dynamics.topologicalPressure_iterate`, `Dynamics.topologicalPressure_image_le_of_semiconj`, `UniformEquiv.topologicalPressure_image`: coboundary invariance, iterate power formula, and semiconjugacy/conjugacy functoriality.
- `Dynamics.coverEntropy_id_of_totallyBounded`, `Dynamics.topologicalPressure_id_eq_sSup`, `Dynamics.topologicalPressure_id_bool_zero_lt_one`: identity-map formula and separation witness.

**Literature-linked results**

- *theorem, exact match* — Coincidence of lower and upper Bowen–Walters topological pressure on compact invariant sets, monotonicity, constant-shift and coboundary invariance, entropy sandwich bounds, Hölder log-convexity, power rule `P(T^k, S_k φ) = k P(T, φ)`, and factor/conjugacy functoriality. (22 declarations; Walters 1982; Walters 1975)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Walters 1975](https://doi.org/10.2307/2373682), *A Variational Principle for the Pressure of Continuous Transformations*


### Feng's Gibbs Measure Theorem for Weak Quasi-Multiplicative Potentials

`PaperLib.Dynamics.ThermodynamicFormalism.QuasiMultiplicativeGibbs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/QuasiMultiplicativeGibbs.lean) · 6 public theorems · 4 definitions · 1,469 lines

This module establishes the Gibbs measure theory for weak quasi-multiplicative potentials on one-sided topological Markov shifts `Dynamics.OneSidedMarkovSpace T` under standard Lean axioms, completing Feng's theorem (*Adv. Math.* 226 (2011), Theorem 5.5).

**Main Definitions**

- `Dynamics.IsGibbsMeasureOnMarkov`: shift-invariant probability measures on `Dynamics.OneSidedMarkovSpace T` whose cylinder weights are uniformly comparable to `φ(w) exp(-|w| P)`.

**Main Results**

- `Dynamics.gibbs_equiv_div_partitionSum`: partition-sum form `μ([w]) ≍ φ(w) / Z_{|w|}(φ)` of the Gibbs bounds.
- `Dynamics.ergodic_of_isGibbsMeasureOnMarkov`: every Gibbs measure for a weak quasi-multiplicative potential is ergodic.
- `Dynamics.eq_of_isGibbsMeasureOnMarkov`: uniqueness of the Gibbs measure for a weak quasi-multiplicative potential.
- `Dynamics.existsUnique_ergodic_gibbs_of_isWeakQuasiMultiplicative`: existence and uniqueness of the ergodic Gibbs measure (Feng, *Adv. Math.* 226 (2011), Theorem 5.5).

**Literature-linked results**

- *theorem, exact match* — Partition-sum equivalence `μ([w]) ≍ φ(w) / Z_{|w|}(φ)` and Feng's theorem (*Adv. Math.* 226, 2011, Theorem 5.5) proving existence, ergodicity, and uniqueness of the Gibbs measure for weak quasi-multiplicative potentials on primitive one-sided Markov shifts. (6 declarations; Feng 2011; Feng & Huang 2016)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Feng 2011](https://doi.org/10.1016/j.aim.2010.09.012), *Equilibrium states for factor maps between subshifts*; [Feng & Huang 2016](https://doi.org/10.1016/j.matpur.2016.02.016), *Variational principle for weighted topological pressure*


### Weak Quasi-Multiplicative Potentials and Partition-Sum Pressure

`PaperLib.Dynamics.ThermodynamicFormalism.QuasiMultiplicativePressure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/QuasiMultiplicativePressure.lean) · 37 public theorems · 7 definitions · 770 lines

This module develops admissible Markov words, one-sided Markov cylinder sets, finite maximal antichains, Feng's weak quasi-multiplicative potentials, and partition-sum pressure on one-sided topological Markov shifts `Dynamics.OneSidedMarkovSpace T` under standard Lean axioms.

**Main Definitions**

- `Dynamics.IsAdmissibleMarkovWord`: finite words admissible for a transition relation `T`.
- `Dynamics.oneSidedMarkovWordsFinset`: the finite set of length-`n` `T`-admissible words.
- `Dynamics.oneSidedMarkovCylinder`: cylinder sets `[w]` in `Dynamics.OneSidedMarkovSpace T`.
- `Dynamics.IsFiniteMaximalAntichain`: finite partitions of `Dynamics.OneSidedMarkovSpace T` into admissible cylinder sets.
- `Dynamics.IsWeakQuasiMultiplicative`: Feng's weak quasi-multiplicativity condition on word potentials `φ : List A → ℝ`.
- `Dynamics.markovPartitionSum` and `Dynamics.markovPotentialPressure`: level-`n` partition sums `Z_n(φ)` and asymptotic pressure `P(φ)`.

**Main Results**

- `Dynamics.oneSidedMarkovCylinder_preimage_shift_iterate`: decomposition of `(σ^k)⁻¹([v]) ∩ [u]` into admissible cylinders `[u ++ j ++ v]`.
- `Dynamics.isFiniteMaximalAntichain_oneSidedMarkovWordsFinset`: level-`n` admissible words form a finite maximal antichain.
- `Dynamics.nonempty_oneSidedMarkovCylinder_of_isWeakQuasiMultiplicative`: every admissible word has a nonempty cylinder when a weak quasi-multiplicative potential exists.
- `Dynamics.tendsto_markovPotentialPressure_of_isWeakQuasiMultiplicative`: existence of the pressure limit and two-sided exponential partition-sum bounds.

**Literature-linked results**

- *theorem, close match* — Iterated shift-preimage cylinder decomposition `[u ++ j ++ v]`, quasi-submultiplicativity and existence of asymptotic partition-sum pressure `lim n⁻¹ log Z_n(φ)`, uniform bounds `Z_n(φ) ≍ exp(n P(φ))`, and maximal-antichain pressure estimates. (37 declarations; Feng 2011; Feng & Huang 2016)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Feng 2011](https://doi.org/10.1016/j.aim.2010.09.012), *Equilibrium states for factor maps between subshifts*; [Feng & Huang 2016](https://doi.org/10.1016/j.matpur.2016.02.016), *Variational principle for weighted topological pressure*


### Real-Analyticity of One-Sided Ruelle Pressure and Banach-Algebra Observables

`PaperLib.Dynamics.ThermodynamicFormalism.RuelleAnalytics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/RuelleAnalytics.lean) · 18 public theorems · 4 definitions · 981 lines

Develops the Banach-algebra analyticity and thermodynamic pressure calculus for one-sided $\rho$-Hölder potentials on finite-alphabet shifts of finite type (`OneSidedMarkovSpace T`), connecting `HolderAlgebra`, `RuelleGibbs`, and `LocalPressureDuality`:

- Extensions to the commutative real Banach algebra `Dynamics.OneSidedHolder ρ T`: component norm bounds (`oneSidedSupNorm_le_norm`, `oneSidedHolderSeminorm_le_norm`), `NormOneClass` (`norm_one_eq_one`, `instNormOneClass`), continuous point evaluation (`evalCLM`, `evalCLM_apply`), exponential scaling (`exp_smul_apply`), the bounded linear transfer operator `sftTransferCLM`, and the bounded probability-integral functional `measureIntegralCLM` with operator norm bound `norm_measureIntegralCLM_le_one`.
- Multiparameter simple-eigenvalue perturbation (`exists_analyticAt_simpleEigenvalue_param`) via the implicit function theorem for Banach spaces.
- Joint and directional real-analyticity, equilibrium first-derivative formulas, and convexity of `sftTopologicalPressure T`: `analyticAt_sftTopologicalPressure_prod`, `analyticAt_and_hasDerivAt_sftTopologicalPressure_add_smul_zero`, `analyticAt_sftTopologicalPressure_add_smul`, `hasDerivAt_sftTopologicalPressure_add_smul_zero`, `deriv_sftTopologicalPressure_add_smul_zero`, `hasDerivAt_sftTopologicalPressure_add_smul`, `sftTopologicalPressure_convex_combo`, `convexOn_sftTopologicalPressure`, and `convexOn_sftTopologicalPressure_add_smul`.

**Main declarations**

- `Dynamics.OneSidedHolder.oneSidedSupNorm_le_norm`, `Dynamics.OneSidedHolder.oneSidedHolderSeminorm_le_norm`, `Dynamics.OneSidedHolder.norm_one_eq_one`, `Dynamics.OneSidedHolder.instNormOneClass`, `Dynamics.OneSidedHolder.evalCLM`, `Dynamics.OneSidedHolder.evalCLM_apply`, `Dynamics.OneSidedHolder.exp_smul_apply`, `Dynamics.sftTransferCLM`, `Dynamics.sftTransferCLM_apply`, `Dynamics.sftTransferCLM_pow_apply`, `Dynamics.measureIntegralCLM`, `Dynamics.measureIntegralCLM_apply`, `Dynamics.norm_measureIntegralCLM_le_one`.
- `Dynamics.analyticAt_sftTopologicalPressure_prod`, `Dynamics.analyticAt_and_hasDerivAt_sftTopologicalPressure_add_smul_zero`, `Dynamics.analyticAt_sftTopologicalPressure_add_smul`, `Dynamics.hasDerivAt_sftTopologicalPressure_add_smul_zero`, `Dynamics.deriv_sftTopologicalPressure_add_smul_zero`, `Dynamics.hasDerivAt_sftTopologicalPressure_add_smul`, `Dynamics.sftTopologicalPressure_convex_combo`, `Dynamics.convexOn_sftTopologicalPressure`, `Dynamics.convexOn_sftTopologicalPressure_add_smul`.

**Literature-linked results**

- *theorem, exact match* — Multiparameter Banach-space analytic simple-eigenvalue perturbation, joint and directional real-analyticity (`AnalyticAt ℝ`) of `sftTopologicalPressure T` on `OneSidedHolder ρ T`, first-derivative equilibrium integral formula, and global convexity. (18 declarations; Ruelle 2004; Parry & Pollicott 1990; Bowen 1975)

**Sources**: [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Parry & Pollicott 1990](https://openalex.org/W1597540527), *Zeta Functions and the Periodic Orbit Structure of Hyperbolic Dynamics*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Concrete Witnesses for Multifractal Slope and Proportional Potentials

`PaperLib.Dynamics.ThermodynamicFormalism.SlopeWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/SlopeWitnesses.lean) · 3 public theorems · 0 definitions · 367 lines

Provides verified concrete instantiations of the multifractal slope function `Dynamics.sftSlopeBeta`, invariant-measure ratio endpoints `Dynamics.invRatioInf` / `Dynamics.invRatioSup`, and Legendre conjugate `Dynamics.sftBetaStar` from `PaperLib.Dynamics.ThermodynamicFormalism.MultifractalSlope`:

- Non-degenerate Bernoulli `(1/3, 2/3)` multifractal witness on the full shift `FullRel (Fin 2)` (`Dynamics.bernoulli_negLogTwo_cylinder_witness`): `P(ψ) = 0`, explicit slope formula `β(q) = log((1/3)^q + (2/3)^q) / log 2`, strict ratio interval `log(3/2) / log 2 < log 3 / log 2`, and positive Legendre value at the `q = 1` interior slope.
- General proportional-potential reduction (`Dynamics.sftSlopeBeta_smul_self`): for any primitive SFT `T`, `ψ = s • φ`, `β(q) = β_0 - s * q` and `invRatioInf = s = invRatioSup`.
- Degenerate balanced proportional witness (`Dynamics.bernoulli_proportional_witness`): `φ = ψ ≡ -log 2` on `FullRel (Fin 2)`, with `β(q) = 1 - q`, `invRatioInf = invRatioSup = 1`, and `β*(1) = 1`.

**Main declarations**

- `Dynamics.bernoulli_negLogTwo_cylinder_witness`
- `Dynamics.sftSlopeBeta_smul_self`
- `Dynamics.bernoulli_proportional_witness`

**Literature-linked results**

- *theorem, close match* — Explicit non-degenerate `(1/3, 2/3)` Bernoulli multifractal witness (`β(q) = log((1/3)^q + (2/3)^q) / log 2` with strict ratio interval) and general proportional-potential reduction (`ψ = s • φ ⟹ β(q) = β₀ - s q`) on one-sided SFTs. (3 declarations; Pesin 1997; Parry & Pollicott 1990)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Parry & Pollicott 1990](https://openalex.org/W1597540527), *Zeta Functions and the Periodic Orbit Structure of Hyperbolic Dynamics*


### Bowen–Walters Topological Pressure: Lower-Pressure Calculus, Comap, and Restrictions

`PaperLib.Dynamics.ThermodynamicFormalism.SubsetPressure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/SubsetPressure.lean) · 14 public theorems · 0 definitions · 347 lines

Extends `PaperLib.Dynamics.ThermodynamicFormalism.Pressure` to lower Bowen–Walters topological pressure under subset inclusion, semiconjugacy, and uniform equivalence, together with uniform pullback invariance (`topologicalPressure_image_of_comap`, `topologicalPressureInf_image_of_comap`) and invariant-subset restriction identities (`topologicalPressure_restrict`, `topologicalPressureInf_restrict`).

**Main declarations**

- `Dynamics.topologicalPressureInf_mono_subset`, `Dynamics.topologicalPressureInf_image_le_of_semiconj`, `UniformEquiv.topologicalPressureInf_image`: subset monotonicity and semiconjugacy/conjugacy functoriality for `topologicalPressureInf`.
- `Dynamics.netPartitionSum_le_image_of_semiconj`, `Dynamics.netPressureEntourage_le_image_of_semiconj`, `Dynamics.netPressureInfEntourage_le_image_of_semiconj`: separated-net partition-sum and entourage-pressure pushforward bounds for symmetric reflexive entourages.
- `Dynamics.topologicalPressure_image_of_comap`, `Dynamics.topologicalPressureInf_image_of_comap`: exact pullback uniformity invariance `P(T, χ, φ '' F) = P(S, χ ∘ φ, F)` under `UniformSpace.comap φ u`.
- `Dynamics.topologicalPressure_restrict_subset`, `Dynamics.topologicalPressureInf_restrict_subset`, `Dynamics.topologicalPressure_restrict`, `Dynamics.topologicalPressureInf_restrict`: equivalence between the topological pressure of a restricted map on an invariant subset and subset topological pressure.
- `Dynamics.topologicalPressure_id_bool_subset_lt`, `Dynamics.topologicalPressure_restrict_bool_false`: strict subset-pressure separation and invariant-subset restriction witnesses on `Bool`.

**Literature-linked results**

- *theorem, close match* — Subset monotonicity, semiconjugacy pushforward inequalities, pullback uniformity invariance (`UniformSpace.comap`), and invariant-subset restriction identities for upper and lower Bowen–Walters topological pressures. (14 declarations; Pesin & Pitskel' 1984; Pesin 1997; Walters 1975)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Pesin & Pitskel' 1984](https://doi.org/10.1007/bf01083692), *Topological pressure and the variational principle for noncompact sets*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Walters 1975](https://doi.org/10.2307/2373682), *A Variational Principle for the Pressure of Continuous Transformations*


### Ruelle–Perron–Frobenius Transfer Matrices and Doob Normalization

`PaperLib.Dynamics.ThermodynamicFormalism.TransferOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/TransferOperator.lean) · 86 public theorems · 10 definitions · 986 lines

Finite-dimensional Ruelle–Perron–Frobenius transfer matrices, spectral pressure calculus, Doob `h`-transform Markov normalization, stationary Parry–Gibbs distributions, and explicit all-ones and golden-mean witnesses for `(M : Matrix α α ℝ)` with two-state potential `φ : α × α → ℝ`.

**Main declarations**

- `Matrix.ruelleMatrix`, `Matrix.ruelleOp`, `Matrix.isIrreducible_ruelleMatrix_iff`, `Matrix.isPrimitive_ruelleMatrix_iff`, `Matrix.ruelleEigenvalue`, `Matrix.ruelleRightEigenvector`, `Matrix.ruelleLeftEigenvector`, `Matrix.spectralPressure`, `Matrix.doobTransitionMatrix`, `Matrix.gibbsStationaryVec`, `Matrix.ruellePartitionFunction`, `Matrix.tendsto_log_ruellePartitionFunction_div`, `Matrix.convexOn_univ_spectralPressure`, `Matrix.mulVec_doobTransitionMatrix_eq_doobTransform`, `Matrix.pow_doobTransitionMatrix_apply`, `Matrix.vecMul_gibbsStationaryVec`, `Matrix.gibbsStationaryVec_mul_prod_doobTransitionMatrix`, `Matrix.spectralPressure_ones_eq_logSumExp`, `Matrix.goldenMeanMatrix`

**Literature-linked results**

- *theorem, exact match* — Preservation of irreducibility and primitivity under exponential potential weighting, asymptotic partition-sum limit `n⁻¹ log Z_n → log λ_PF`, convexity of spectral pressure, stochasticity and stationary invariance of the Doob–Parry–Gibbs normalization, and explicit witnesses. (86 declarations; Bowen 1975; Parry & Pollicott 1990; Ruelle 2004)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Parry & Pollicott 1990](https://openalex.org/W1597540527), *Zeta Functions and the Periodic Orbit Structure of Hyperbolic Dynamics*; [Sinai 1972](https://doi.org/10.1070/rm1972v027n04abeh001383), *Gibbs measures in ergodic theory*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*


### Variational Principle for Topological Pressure and Equilibrium State Calculus

`PaperLib.Dynamics.ThermodynamicFormalism.VariationalPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/VariationalPrinciple.lean) · 23 public theorems · 1 definitions · 664 lines

This module establishes the full discrete-time Walters variational principle for Bowen–Walters topological pressure on compact nonempty Borel metric spaces (handling both finite and infinite topological entropy), its ergodic restriction via Jacobs' ergodic disintegration, the calculus of equilibrium states (`Dynamics.IsEquilibriumState`), and explicit separation witnesses on `Bool`, under standard Lean axioms.

**Main declarations**

- **Extended-real free energy**: `Dynamics.freeEnergy`, `Dynamics.freeEnergy_def`, `Dynamics.freeEnergy_ne_bot`, `Dynamics.freeEnergy_zero`, `Dynamics.freeEnergy_const`, `Dynamics.freeEnergy_add_const`, `Dynamics.freeEnergy_eq_coe_measureFreeEnergy`, `Dynamics.freeEnergy_of_kolmogorovSinaiEntropy_eq_top`, `Dynamics.freeEnergy_add_coboundary`, `Dynamics.freeEnergy_add_coboundary_of_bounded`.
- **Unconditional Goodwyn–Walters variational inequality and Walters variational principle**: `Dynamics.topologicalPressure_eq_top_of_coverEntropy_eq_top`, `Dynamics.freeEnergy_le_topologicalPressure`, `Dynamics.variationalPrinciple_topologicalPressure`, `Dynamics.variationalPrinciple_topologicalPressure_ergodic`.
- **Equilibrium state characterizations**: `Dynamics.isEquilibriumState_iff_freeEnergy_eq_topologicalPressure`, `Dynamics.isEquilibriumState_iff_freeEnergy_eq_iSup`, `Dynamics.isEquilibriumState_iff_forall_freeEnergy_le`, `Dynamics.isEquilibriumState_zero_iff`, `Dynamics.isEquilibriumState_add_const_iff`, `Dynamics.isEquilibriumState_add_coboundary_iff_of_bounded`, `Dynamics.isEquilibriumState_add_coboundary_iff`.
- **Witnesses**: `Dynamics.isEquilibriumState_id_bool_dirac_true`, `Dynamics.not_isEquilibriumState_id_bool_dirac_false`, `Dynamics.isEquilibriumState_id_bool_zero_dirac`.

**Literature-linked results**

- *theorem, exact match* — Unconditional Goodwyn–Walters variational inequality `h_μ(T) + ∫ φ dμ ≤ P(T, φ)`, full Walters variational principle `P(T, φ) = sup_μ (h_μ(T) + ∫ φ dμ)` and ergodic supremum on compact metric spaces, coboundary invariance, and equilibrium-state characterizations. (23 declarations; Walters 1975; Walters 1982; Bowen 1975)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Walters 1975](https://doi.org/10.2307/2373682), *A Variational Principle for the Pressure of Continuous Transformations*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Shift-Invariant Measures, Ergodic Extreme Points, and MMEs on $\mathbb{Z}^d$-Subshifts

`PaperLib.Dynamics.ThermodynamicFormalism.ZdInvariantMeasures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/ZdInvariantMeasures.lean) · 40 public theorems · 6 definitions · 1,391 lines

Flags: 1 formalization caveat

This module develops the weak-$*$ topological, convex-analytic, and ergodic theory of $\mathbb{Z}^d$-shift-invariant Borel probability measures on a finite-alphabet full shift $X = A^{\mathbb{Z}^d}$ and its subshifts $X_0 \subseteq X$:

1. **Continuity of cylinder measures & USC of entropy**: clopenness of box cylinders implies weak-$*$ continuity of $\mu \mapsto \mu([w])$ and $\mu \mapsto H_\mu(\mathcal{P}_\Lambda)$, hence upper semi-continuity of the measure-theoretic entropy `zdMeasureEntropy` on `ProbabilityMeasure ((Fin d → ℤ) → A)`.
2. **Shift-invariant probability measures**: `Dynamics.zdInvariantProb` and `Dynamics.zdInvariantProbOn`, weak-$*$ closedness and compactness (Prokhorov / Portmanteau), and $\mathbb{R}_{\ge 0}$ / weak-$*$ convexity.
3. **Ergodic measures & Krein–Milman on faces**: `Dynamics.IsZdShiftErgodic` (bridged to `MeasureTheory.IsFamilyErgodic`), extreme-point characterization under `ProbabilityMeasure.toWeakDualBCF`, existence of ergodic points in every nonempty compact face, and closed-convex containment from ergodic points via Krein–Milman.
4. **Box-average Krylov–Bogoliubov measures**: `Dynamics.zdBoxAvgMeasure`, integral identity, support preservation on subshifts, weak-$*$ cluster-point shift-invariance, and nonemptiness of `zdInvariantProbOn X₀`.
5. **Misiurewicz existence of measures of maximal entropy**: every nonempty $\mathbb{Z}^d$-subshift $X_0$ carries a shift-invariant probability measure $\mu$ supported on $X_0$ with $\mathrm{zdMeasureEntropy}(\mu) = \mathrm{zdTopEntropy}(X_0)$.

**Main declarations**

- `Dynamics.continuous_zdShift`, `Dynamics.measurable_zdShift`, `Dynamics.isClopen_boxCylinder`, `Dynamics.continuous_measureReal_boxCylinder`, `Dynamics.continuous_setFamilyEntropy_boxPartition`, `Dynamics.upperSemicontinuous_zdMeasureEntropy`, `Dynamics.exists_isMaxOn_of_upperSemicontinuousOn`.
- `Dynamics.zdInvariantProb`, `Dynamics.zdInvariantProbOn`, `Dynamics.isClosed_zdInvariantProb`, `Dynamics.isCompact_zdInvariantProb`, `Dynamics.isClosed_zdInvariantProbOn`, `Dynamics.isCompact_zdInvariantProbOn`, `Dynamics.convex_toMeasure_image_zdInvariantProb`, `Dynamics.convex_toWeakDualBCF_image_zdInvariantProb`, `Dynamics.zdUniformProbMeasure`, `Dynamics.zdInvariantProb_nonempty`.
- `Dynamics.IsZdShiftErgodic`, `Dynamics.isZdShiftErgodic_iff_extreme_toWeakDualBCF`, `Dynamics.exists_isZdShiftErgodic_of_isCompact_face`, `Dynamics.subset_of_ergodic_subset_closed_convex`.
- `Dynamics.zdBoxAvgMeasure`, `Dynamics.integral_zdBoxAvgMeasure`, `Dynamics.mem_zdInvariantProb_of_mapClusterPt_zdBoxAvgMeasure`, `Dynamics.zdInvariantProbOn_nonempty`.
- `Dynamics.exists_zdMME_of_nonempty`, `Dynamics.zdTopEntropy_eq_sSup_zdMeasureEntropy`.

**Literature-linked results**

- *theorem, close match* — Clopen box-cylinder continuity and weak-* upper semicontinuity of multidimensional Kolmogorov–Sinai entropy `zdMeasureEntropy` on `A^{ℤ^d}`, Krein–Milman identification of ergodic measures with extreme points, box-average existence of invariant measures, and Misiurewicz attainment of MMEs. (40 declarations; Georgii 2011; Ruelle 2004; Elsanousi 1977)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Cornfeld, Fomin & Sinai 1982](https://doi.org/10.1007/978-1-4615-6927-5), *Ergodic Theory*; [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Elsanousi 1977](https://doi.org/10.2307/2374009), *A Variational Principle for the Pressure of a Continuous Z2-Action on a Compact Metric Space*


### Thermodynamic Pressure, Equilibrium States, and Zero-Temperature Limits on $\mathbb{Z}^d$-Shifts

`PaperLib.Dynamics.ThermodynamicFormalism.ZdPressure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/ZdPressure.lean) · 45 public theorems · 9 definitions · 775 lines

This module develops the variational thermodynamic formalism and ergodic optimization for continuous potentials $\varphi : A^{\mathbb{Z}^d} \to \mathbb{R}$ on a finite-alphabet full shift $X = A^{\mathbb{Z}^d}$:

1. **Measures of maximal entropy**: `Dynamics.zdMME`, nonemptiness, weak-$*$ compactness, $\mathbb{R}_{\ge 0}$-convexity and face property (for $d \ge 1$), and uniqueness on the full shift (`zdMME_fullShift`).
2. **Topological pressure & equilibrium states**: `Dynamics.zdPressure`, `Dynamics.zdPressureFn`, `Dynamics.zdEquilibriumStates`, attainment via upper semi-continuity on compact `zdInvariantProb A d`, weak-$*$ compactness, face property, zero-potential specialization, constant-shift invariance, and monotonicity.
3. **Convex analysis of the pressure function**: convexity (`zdPressureFn_convexOn`), Lipschitz continuity (`zdPressureFn_lipschitzWith`, `zdPressureFn_continuous`), antitonicity for nonpositive potentials, and the subgradient inequality (`zdPressureFn_subgradient`).
4. **Ergodic optimization & zero-temperature limits**: `Dynamics.zdMaxIntegral`, `Dynamics.zdMaximizingMeasures`, `Dynamics.zdResidualEntropy`, and `Dynamics.zdZeroTempAccum`, with compactness, attainment, and nonemptiness.

**Main declarations**

- `Dynamics.zdMME`, `Dynamics.zdMME_nonempty`, `Dynamics.isClosed_zdMME`, `Dynamics.isCompact_zdMME`, `Dynamics.convex_toMeasure_image_zdMME`, `Dynamics.zdMME_isFace`, `Dynamics.zdMME_fullShift`.
- `Dynamics.zdPressure`, `Dynamics.zdPressureFn`, `Dynamics.zdEquilibriumStates`, `Dynamics.zdEquilibriumStates_nonempty`, `Dynamics.isClosed_zdEquilibriumStates`, `Dynamics.isCompact_zdEquilibriumStates`, `Dynamics.zdPressure_zero`, `Dynamics.zdEquilibriumStates_zero`.
- `Dynamics.zdPressureFn_convexOn`, `Dynamics.zdPressureFn_lipschitzWith`, `Dynamics.zdPressureFn_continuous`, `Dynamics.zdPressureFn_antitone_of_nonpos`, `Dynamics.zdPressureFn_subgradient`.
- `Dynamics.zdMaxIntegral`, `Dynamics.zdMaximizingMeasures`, `Dynamics.zdResidualEntropy`, `Dynamics.zdZeroTempAccum`, `Dynamics.zdMaximizingMeasures_nonempty`, `Dynamics.isCompact_zdMaximizingMeasures`, `Dynamics.zdResidualEntropy_attained`, `Dynamics.zdZeroTempAccum_nonempty`.

**Literature-linked results**

- *theorem, close match* — Compactness, convexity, face structure, and attainment of `ℤ^d` equilibrium states and MMEs (with uniqueness of the uniform Bernoulli MME on `A^{ℤ^d}`), convexity/1-Lipschitz/subgradient laws of `zdPressureFn`, and zero-temperature cluster-point maximization and residual-entropy attainment. (45 declarations; Georgii 2011; Ruelle 2004; Elsanousi 1977; Jenkinson 2006)

**Sources**: [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic optimization*; [Elsanousi 1977](https://doi.org/10.2307/2374009), *A Variational Principle for the Pressure of a Continuous Z2-Action on a Compact Metric Space*


### Maximal Ergodic Average and Calibrated Sub-Actions for One-Sided SFTs

`PaperLib.Dynamics.ThermodynamicFormalism.ZeroTempGap.CalibratedSubaction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/ZeroTempGap/CalibratedSubaction.lean) · 40 public theorems · 4 definitions · 1,211 lines

Transfer-operator prefix calculus, Fekete convergence of topological pressure, maximal ergodic averages, and the Mañé / Conze–Guivarc'h calibrated `ρ`-Hölder sub-action theorem for primitive one-sided shifts of finite type (`Dynamics.OneSidedMarkovSpace T`).

**Main declarations**

- Transfer-operator calculus & Fekete convergence: `Dynamics.IsOneSidedPrefix`, `Dynamics.oneSidedPrefixCons`, `Dynamics.abs_birkhoffSum_sub_le`, `Dynamics.sftTransferOp_iterate_nonneg`, `Dynamics.sftTransferOp_iterate_eq_sum_prefixes`, `Dynamics.exp_birkhoffSum_mul_le_sftTransferOp_iterate`, `Dynamics.sftTransferOp_iterate_one_le`, `Dynamics.bddAbove_sftTransferOp_iterate_one`, `Dynamics.sftPartitionSum_add_le_mul`, `Dynamics.tendsto_log_sftPartitionSum_div`, `Dynamics.sftTopologicalPressure_mono_of_abs_le`, `Dynamics.sftTopologicalPressure_add_const_of_abs_le`, `Dynamics.sftTopologicalPressure_add_coboundary`.
- Maximal ergodic average: `Dynamics.maxErgodicAverage`, `Dynamics.tendsto_sftTopologicalPressure_div_atTop`, `Dynamics.mul_maxErgodicAverage_le_sftTopologicalPressure`, `Dynamics.sftTopologicalPressure_le_mul_maxErgodicAverage_add_log_card`, `Dynamics.maxErgodicAverage_mono`, `Dynamics.maxErgodicAverage_add_const`, `Dynamics.maxErgodicAverage_add_coboundary`, `Dynamics.maxErgodicAverage_smul_of_nonneg`.
- Mañé / Conze–Guivarc'h calibrated sub-action: `Dynamics.calibratedPotential`, `Dynamics.exists_calibrated_subaction_of_isPrimitive`.

**Literature-linked results**

- *theorem, exact match* — Fekete convergence of `n⁻¹ log Z_n`, zero-temperature pressure slope `lim_{β → +∞} P(β φ) / β = maxErgodicAverage`, and Bousch–Mañé existence of a calibrated `ρ`-Hölder sub-action `u` satisfying `max_{T(a, x_0)} (φ(a x) + u(x) - u(a x)) = α(φ)` on primitive SFTs. (40 declarations; Bousch 2001; Jenkinson 2006; Brémont 2003)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Bousch 2001](https://doi.org/10.1016/s0012-9593(00)01062-4), *La condition de Walters*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic optimization*; [Jenkinson 2018](https://doi.org/10.1017/etds.2017.142), *Ergodic optimization in dynamical systems*; [Brémont 2003](https://doi.org/10.1088/0951-7715/16/2/303), *Gibbs measures at temperature zero*


### General SFT Zero-Temperature Dichotomy and Super-Exponential Obstruction

`PaperLib.Dynamics.ThermodynamicFormalism.ZeroTempGap.GeneralSFT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/ZeroTempGap/GeneralSFT.lean) · 5 public theorems · 4 definitions · 1,370 lines

Strong induction on alphabet cardinality via closed reachable cuts, establishing the zero-temperature pressure dichotomy and super-exponential asymptote obstruction for arbitrary (possibly reducible or periodic) finite-alphabet shifts of finite type, together with concrete witnesses on `FullRel (Fin 2)` and the reducible identity shift.

**Main declarations**

- `Dynamics.sftTopologicalPressure_dichotomy`: general finite-alphabet SFT zero-temperature pressure dichotomy.
- `Dynamics.not_superexp_asymptote_sftTopologicalPressure`: impossibility of super-exponential strict convergence to a linear asymptote for any SFT and one-sided `ρ`-Hölder potential.
- Concrete witnesses: `Dynamics.witness_fullRel_fin_two_const`, `Dynamics.witness_fullRel_fin_two_indicator`, `Dynamics.witness_reducible_identity_fin_two`.

**Literature-linked results**

- *theorem, close match* — Zero-temperature pressure dichotomy for arbitrary (possibly reducible or periodic) finite-alphabet SFTs (`P(β φ) = β α + h_0` identically for `β ≥ β_0`, or uniform exponential gap `≥ c e^{-γ β}` above the linear asymptote), ruling out super-exponential strict convergence. (5 declarations; Brémont 2003; Leplaideur 2005; Jenkinson 2006)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Brémont 2003](https://doi.org/10.1088/0951-7715/16/2/303), *Gibbs measures at temperature zero*; [Leplaideur 2005](https://doi.org/10.1088/0951-7715/18/6/023), *A dynamical proof for the convergence of Gibbs measures at temperature zero*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic optimization*


### Irreducible-to-Primitive Cyclic Block Reduction for Zero-Temperature Pressure

`PaperLib.Dynamics.ThermodynamicFormalism.ZeroTempGap.IrreducibleReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/ZeroTempGap/IrreducibleReduction.lean) · 4 public theorems · 9 definitions · 1,000 lines

Frobenius cyclic-class decomposition reducing any irreducible (possibly periodic) one-sided shift of finite type to a primitive block shift, proving the zero-temperature pressure dichotomy for all irreducible SFTs.

**Main declarations**

- `Dynamics.HasZeroTempDichotomy`: zero-temperature affine-or-exponential-gap dichotomy predicate.
- `Dynamics.HasZeroTempDichotomy.scale`, `Dynamics.HasZeroTempDichotomy.sup`: algebraic closure properties of `Dynamics.HasZeroTempDichotomy`.
- `Dynamics.sftTopologicalPressure_dichotomy_of_isIrreducible`: zero-temperature pressure dichotomy for arbitrary irreducible finite-alphabet SFTs via cyclic-class block reduction.

**Literature-linked results**

- *theorem, close match* — Closure of `HasZeroTempDichotomy` under scaling and finite suprema, and Frobenius cyclic-block reduction lifting the primitive zero-temperature pressure dichotomy to all irreducible finite-alphabet SFTs. (4 declarations; Brémont 2003; Leplaideur 2005; Jenkinson 2006)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Brémont 2003](https://doi.org/10.1088/0951-7715/16/2/303), *Gibbs measures at temperature zero*; [Leplaideur 2005](https://doi.org/10.1088/0951-7715/18/6/023), *A dynamical proof for the convergence of Gibbs measures at temperature zero*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic optimization*


### Ground-State Subshift, Entropy, and Exponential Pressure Gap (Primitive SFT)

`PaperLib.Dynamics.ThermodynamicFormalism.ZeroTempGap.PrimitiveGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ThermodynamicFormalism/ZeroTempGap/PrimitiveGap.lean) · 21 public theorems · 8 definitions · 1,362 lines

Flags: 1 formalization caveat

Ground-state subshifts, ground-state topological entropy, zero-temperature pressure limits, exponential pressure gaps, and the cohomology / pressure-gap dichotomy for primitive one-sided shifts of finite type.

**Main declarations**

- Ground-state subshift & entropy: `Dynamics.groundStateSet`, `Dynamics.IsGroundStateWord`, `Dynamics.groundStateWordCount`, `Dynamics.groundStateEntropy`, `Dynamics.groundStateEntropy_le_sftTopologicalPressure_smul`, `Dynamics.tendsto_sftTopologicalPressure_calibrated_atTop`.
- Exponential pressure gap & cohomology dichotomy (primitive SFT): `Dynamics.exists_exp_gap_calibrated_of_ne_univ`, `Dynamics.exists_exp_gap_sftTopologicalPressure_of_isPrimitive`, `Dynamics.groundStateSet_eq_univ_iff_cohomologous`, `Dynamics.sftTopologicalPressure_dichotomy_of_isPrimitive`.

**Literature-linked results**

- *theorem, close match* — Zero-temperature asymptote `lim_{β → +∞} (P(β φ) - β α(φ)) = h_top(groundStateSet)`, characterization `groundStateSet = univ ↔ φ ∼ α(φ)` cohomologous, and exponential pressure-gap dichotomy on primitive one-sided SFTs. (21 declarations; Brémont 2003; Leplaideur 2005; Bousch 2001; Morris 2007)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Brémont 2003](https://doi.org/10.1088/0951-7715/16/2/303), *Gibbs measures at temperature zero*; [Leplaideur 2005](https://doi.org/10.1088/0951-7715/18/6/023), *A dynamical proof for the convergence of Gibbs measures at temperature zero*; [Morris 2007](https://doi.org/10.1007/s10955-006-9215-7), *Entropy for Zero-Temperature Limits of Gibbs-Equilibrium States for Countable-Alphabet Subshifts of Finite Type*; [Bousch 2001](https://doi.org/10.1016/s0012-9593(00)01062-4), *La condition de Walters*


