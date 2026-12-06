# Escape Rate

Area `PaperLib.Dynamics.EscapeRate` of DeepMind's PaperLib: 7 modules, 199 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 77 | Extended-Real Escape Rates, One-Sided Gibbs Measures, and Shrinking Nested Hole Families |
| `CyclicCoding` | 37 | Frobenius Cyclic Coding and Overlapping Block Shifts for Irreducible Markov Shifts |
| `Formula` | 13 | Ferguson–Pollicott Escape-Rate Limit Theorem for One-Sided Markov Shifts |
| `GibbsTransfer` | 25 | Word-Prepending Transfer Expansion, Bowen–Gibbs Uniqueness, and Cylinder Bounds |
| `IrreducibleReduction` | 4 | Irreducible-to-Primitive Reduction for Symbolic Discrete Escape Rates |
| `PuncturedContraction` | 15 | Spectral Gap and Scale-`n` Punctured Contraction for Markov Shifts |
| `PuncturedTransfer` | 28 | Punctured Transfer Operators and Scale-`n` Lasota–Yorke Bounds |

### Extended-Real Escape Rates, One-Sided Gibbs Measures, and Shrinking Nested Hole Families

`PaperLib.Dynamics.EscapeRate.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/EscapeRate/Basic.lean) · 77 public theorems · 9 definitions · 983 lines

Building on `PaperLib.Dynamics.Flow.SuspensionMeasure.HoleSurvival` and `PaperLib.Dynamics.HyperbolicMarkovCoding.BranchEntropy`, this module develops the extended-real escape-rate calculus for discrete-time and continuous-time dynamical systems alongside the symbolic Gibbs, shrinking-hole, and periodic-cancellation infrastructure on `Dynamics.OneSidedMarkovSpace`:

1. **Extended-real log-survival, escape rates, discretisation, and limit transfer**:
- `Dynamics.continuousLogSurvival`, `Dynamics.continuousEscapeRate`, `Dynamics.discreteLogSurvival`, and `Dynamics.discreteEscapeRate` taking values in `EReal` via `ENNReal.log`, yielding unconditional antitonicity in time, monotonicity in the hole, and rate `⊤` on finite-time total escape without positivity side conditions.
- `Dynamics.limsup_one_div_mul_le_of_add_le`, `Dynamics.limsup_one_div_mul_eq_one_div_mul_limsup_nat`, `Dynamics.continuousEscapeRate_le_of_logSurvival_add_le`, `Dynamics.continuousEscapeRate_eq_one_div_mul_discreteEscapeRate`, `Dynamics.tendsto_toReal_div_of_tendsto_ereal_div`, and `Dynamics.tendsto_ereal_of_forall_pos_eventually_gt_lt`.
2. **One-sided symbolic Gibbs measures, shrinking nested hole families, and escape-rate factors**:
- `Dynamics.IsOneSidedGibbsMeasure`: shift-invariant probability measures satisfying two-sided Bowen–Gibbs cylinder bounds for a potential `ψ` and real pressure `P : ℝ`.
- `Dynamics.IsNestedHoleSeq`: shrinking sequences of finite cylinder unions around a target point `z` satisfying monotonicity, singleton intersection, exponential measure decay, linear prefix cylinder confinement, and prime-period return absorption.
- `Dynamics.escapeRateFactor`: the Ferguson–Pollicott periodic-cancellation factor `γ(z) ∈ [0, 1]` equal to `1` at non-periodic points and `1 - exp(S_p ψ(z) - p P)` at minimal period `p > 0`.
3. **Concrete nontrivial probability and Bernoulli symbolic witnesses**:
- Geometric shift witnesses on `ℕ` (`Dynamics.exists_discreteEscapeRate_eq_log_two`, `Dynamics.exists_continuousEscapeRate_eq_log_two`), subsingleton exclusion (`Dynamics.not_isNestedHoleSeq_of_subsingleton`), and binary `(1/2, 1/2)`-Bernoulli witnesses on `Dynamics.OneSidedMarkovSpace (Dynamics.FullRel (Fin 2))`.

**Public declarations** (extracted from source; the module docstring lists none)

`continuousLogSurvival`, `continuousLogSurvival_anti`, `continuousEscapeRate`, `continuousEscapeRate_eq_top_of_eventually_zero`, `continuousEscapeRate_mono_hole`, `discreteLogSurvival`, `discreteLogSurvival_anti`, `discreteEscapeRate`, `discreteEscapeRate_eq_top_of_eventually_zero`, `discreteEscapeRate_mono_hole`, `limsup_one_div_mul_le_of_add_le`, `limsup_one_div_mul_eq_one_div_mul_limsup_nat`, `discreteEscapeRate_eq_one_div_mul_of_step`, `continuousEscapeRate_le_of_logSurvival_add_le`, `continuousEscapeRate_eq_one_div_mul_discreteEscapeRate`, `tendsto_toReal_div_of_tendsto_ereal_div`, `tendsto_ereal_of_forall_pos_eventually_gt_lt`, `IsOneSidedGibbsMeasure`, `isOneSidedGibbsMeasure_iff_forall_nat`, `IsNestedHoleSeq`, `IsNestedHoleSeq.cylinder_subset`, `not_isNestedHoleSeq_of_subsingleton`, `escapeRateFactor`, `escapeRateFactor_mem_Icc_of_isOneSidedGibbsMeasure`, `exists_discreteEscapeRate_eq_log_two`, `exists_continuousEscapeRate_eq_log_two`, `bernoulliOneSidedFullFinTwo`, `bernoulliOneSidedFullFinTwo_cylinder`, `bernoulliOneSidedFullFinTwo_real_cylinder`, `measurePreserving_bernoulliOneSidedFullFinTwo`, `isOneSidedGibbsMeasure_bernoulliOneSidedFullFinTwo`, `isNestedHoleSeq_bernoulliOneSidedFullFinTwo_cylinder`

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Demers & Young 2005](https://doi.org/10.1088/0951-7715/19/2/008), *Escape rates and conditionally invariant measures*; [Ferguson & Pollicott 2011](https://doi.org/10.1017/s0143385711000058), *Escape rates for Gibbs measures*; [Keller & Liverani 2009](https://doi.org/10.1007/s10955-009-9747-8), *Rare Events, Escape Rates and Quasistationarity: Some Exact Formulae*


### Frobenius Cyclic Coding and Overlapping Block Shifts for Irreducible Markov Shifts

`PaperLib.Dynamics.EscapeRate.CyclicCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/EscapeRate/CyclicCoding.lean) · 37 public theorems · 11 definitions · 962 lines

This module constructs the Frobenius cyclic-period decomposition and overlapping `(d + m)`-block shift coding for an irreducible finite-alphabet transition relation `T : ι → ι → Prop`, providing the symbolic and Gibbs-measure reduction machinery for `PaperLib.Dynamics.EscapeRate`:

1. **Frobenius cyclic anchor decomposition (`Dynamics.CyclicDecomposition`)**:
- Given `hirr : (Matrix.transitionMatrix ℝ T).IsIrreducible` and an anchor symbol `a₀ : ι`, we extract the Frobenius period `d ≥ 1` of loop lengths at `a₀`, a Schur threshold `K₀`, and the cyclic residue class `cls : ι → ℕ` advancing by `+1 mod d` along `T`-edges.
- The cyclic phase sets `phaseSet r = {x | cls (x.1 0) = r}` (`0 ≤ r < d`) partition `OneSidedMarkovSpace T` and each have measure `1 / d` under every shift-invariant probability measure `μ`.
2. **Overlapping `(d + m)`-block shifts (`Block`, `TBlock`, `flatten`, `unflatten`)**:
- For `1 ≤ m ≤ d`, `Block m` consists of `T`-admissible words of length `d + m` starting in class `0`, with `m`-symbol overlap relation `TBlock m`. We prove under standard Lean axioms that `(Matrix.transitionMatrix ℝ (TBlock m)).IsPrimitive`.
- `flatten` and `unflatten` conjugate `(OneSidedMarkovSpace (TBlock m), σ_block)` with the `d`-step return shift `(phaseSet 0, σ^[d])`, push `d • μ.restrict (phaseSet 0)` to a one-sided Gibbs measure `blockMeasure` for the `d`-step Birkhoff potential and pressure `d * P`, and preserve minimal periods and `Dynamics.escapeRateFactor`.

**Public declarations** (extracted from source; the module docstring lists none)

`CyclicDecomposition`, `cls`, `ofIrreducible`, `phaseSet`, `phaseSet_zero_measure`, `Block`, `TBlock`, `isPrimitive_TBlock`, `flatten`, `unflattenOn`, `unflatten`, `blockPotential`, `blockMeasure`, `isOneSidedGibbsMeasure_blockMeasure`, `minimalPeriod_and_escapeRateFactor_block`

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Ferguson–Pollicott Escape-Rate Limit Theorem for One-Sided Markov Shifts

`PaperLib.Dynamics.EscapeRate.Formula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/EscapeRate/Formula.lean) · 13 public theorems · 1 definitions · 1,246 lines

Building on `PaperLib.Dynamics.EscapeRate.IrreducibleReduction` and `PaperLib.Dynamics.Ergodic.EscapeRate.SpectralApprox`, this module proves the Ferguson–Pollicott escape-rate limit theorem (2012, Theorem 5.1) under standard Lean axioms for nested shrinking hole families on irreducible finite-alphabet one-sided topological Markov shifts:

1. **Last-visit survival complement decomposition and asymptotic return ratios**:
- `Dynamics.discreteSurvivalSet_compl_eq_biUnion_lastVisit`: partitions `(discreteSurvivalSet σ H K)ᶜ` by the last visit index `i < K` into `PairwiseDisjoint` sets.
- `Dynamics.IsRuelleGibbsEquilibrium.tendsto_compl_survivalSet_div_nonperiodic` and `Dynamics.IsRuelleGibbsEquilibrium.tendsto_compl_survivalSet_div_periodic`: establish `ν.real (discreteSurvivalSet σ (I n) (n ^ 2))ᶜ / (n ^ 2 * ν.real (I n)) → γ(z)` in the non-periodic (`γ(z) = 1`) and minimal-period-`p` (`γ(z) = 1 - exp(S_p ψ z - p log lam)`) cases.
2. **Primitive and irreducible Ferguson–Pollicott escape-rate limit theorems**:
- `Dynamics.IsRuelleGibbsEquilibrium.discreteEscapeRate_div_tendsto_escapeRateFactor`
- `Dynamics.discreteEscapeRate_div_tendsto_escapeRateFactor_of_isPrimitive`
- `Dynamics.discreteEscapeRate_div_tendsto_escapeRateFactor`
- `Dynamics.tendsto_toReal_discreteEscapeRate_div_escapeRateFactor`
3. **Concrete binary Bernoulli symbolic witnesses (periodic and non-periodic)**:
- `Dynamics.discreteEscapeRate_div_tendsto_bernoulliOneSidedFullFinTwo`
- `Dynamics.discreteEscapeRate_div_tendsto_bernoulliOneSidedFullFinTwo_constZero` (limit `1 / 2`)
- `Dynamics.discreteEscapeRate_div_tendsto_bernoulliOneSidedFullFinTwo_impulse` (limit `1`)

**Public declarations** (extracted from source; the module docstring lists none)

`lastVisitSet`, `discreteSurvivalSet_compl_eq_biUnion_lastVisit`, `tendsto_compl_survivalSet_div_nonperiodic`, `tendsto_compl_survivalSet_div_periodic`, `discreteEscapeRate_div_tendsto_escapeRateFactor`, `discreteEscapeRate_div_tendsto_escapeRateFactor_of_isPrimitive`, `discreteEscapeRate_div_tendsto_escapeRateFactor`, `tendsto_toReal_discreteEscapeRate_div_escapeRateFactor`, `discreteEscapeRate_div_tendsto_bernoulliOneSidedFullFinTwo`, `discreteEscapeRate_div_tendsto_bernoulliOneSidedFullFinTwo_constZero`, `discreteEscapeRate_div_tendsto_bernoulliOneSidedFullFinTwo_impulse`

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Ferguson & Pollicott 2011](https://doi.org/10.1017/s0143385711000058), *Escape rates for Gibbs measures*; [Keller & Liverani 2009](https://doi.org/10.1007/s10955-009-9747-8), *Rare Events, Escape Rates and Quasistationarity: Some Exact Formulae*


### Word-Prepending Transfer Expansion, Bowen–Gibbs Uniqueness, and Cylinder Bounds

`PaperLib.Dynamics.EscapeRate.GibbsTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/EscapeRate/GibbsTransfer.lean) · 25 public theorems · 2 definitions · 1,231 lines

Building on `PaperLib.Dynamics.EscapeRate.Basic`, `PaperLib.Dynamics.HyperbolicMarkovCoding.RuelleGibbs`, and `PaperLib.Dynamics.HyperbolicMarkovCoding.RuelleOperator`, this module develops the standard Lean axioms word-prepending transfer expansion, `k`-step adjoint calculus, Bowen–Gibbs uniqueness, uniform cylinder kernel bounds, and exponential cylinder decay over primitive finite-alphabet one-sided Markov shifts:

1. **Word-prepending transfer expansion and `k`-step adjoint calculus**:
- `Dynamics.CanPrepend`, `Dynamics.prependWord`: finite-word inverse branches of `oneSidedMarkovShift T`.
- `Dynamics.sftTransferOp_iterate_eq_sum_words`, `Dynamics.normalizedTransferOp_iterate_mul_comp_shift`, `Dynamics.IsRuelleGibbsEquilibrium.integral_mul_comp_shift_eq`, and `Dynamics.normalizedTransferOp_iterate_indicator_cylinder`.
2. **Bowen–Gibbs uniqueness, uniform cylinder kernel bounds, and exponential cylinder decay**:
- `Dynamics.IsRuelleGibbsEquilibrium.isOneSidedGibbsMeasure_nu` and `Dynamics.IsRuelleGibbsEquilibrium.exists_cylinder_kernel_bound`: two-sided Bowen–Gibbs bounds and uniform transfer-kernel bounds against `ν.real (oneSidedCylinder T w)`.
- `Dynamics.IsRuelleGibbsEquilibrium.eq_and_pressure_eq_of_isOneSidedGibbsMeasure`: every `IsOneSidedGibbsMeasure T ψ P μ` has `P = Real.log lam = sftTopologicalPressure T ψ` and `μ = ν`.
- `Dynamics.IsRuelleGibbsEquilibrium.exists_cylinder_measureReal_le_pow_of_nontrivial`: uniform exponential cylinder decay `ν.real (oneSidedCylinder T w) ≤ C₀ * θ₀ ^ s` on nontrivial primitive shifts.

**Public declarations** (extracted from source; the module docstring lists none)

`CanPrepend`, `prependWord`, `sftTransferOp_iterate_eq_sum_words`, `normalizedTransferOp_iterate_eq_sum_words`, `normalizedTransferOp_iterate_mul_comp_shift`, `normalizedTransferOp_iterate_indicator_cylinder`, `integral_normalizedTransferOp_iterate_eq`, `integral_mul_comp_shift_eq`, `isOneSidedGibbsMeasure_nu`, `exists_cylinder_kernel_bound`, `eq_and_pressure_eq_of_isOneSidedGibbsMeasure`, `exists_cylinder_measureReal_le_pow_of_nontrivial`

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Ferguson & Pollicott 2011](https://doi.org/10.1017/s0143385711000058), *Escape rates for Gibbs measures*


### Irreducible-to-Primitive Reduction for Symbolic Discrete Escape Rates

`PaperLib.Dynamics.EscapeRate.IrreducibleReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/EscapeRate/IrreducibleReduction.lean) · 4 public theorems · 0 definitions · 552 lines

Building on `PaperLib.Dynamics.EscapeRate.CyclicCoding`, this module establishes the Frobenius cyclic survival sandwich, nested-hole transfer along residue progressions `n * d + m` (`1 ≤ m ≤ d`), and the reduction (under standard Lean axioms) from irreducible finite-alphabet one-sided Markov shifts to primitive ones:

1. **Two-sided cyclic-phase survival sandwich (`CyclicDecomposition.discreteEscapeRate_eq_one_div_mul_block`)**:
- For any measurable hole `H ⊆ D.phaseSet 0` and any shift-invariant probability measure `μ`, the survival probabilities satisfy `ν (S^B_k) ≤ d * μ (S_{k * d})` and `μ (S_{(k + 1) * d}) ≤ ν (S^B_k)`, yielding exact rescaling `discreteEscapeRate μ σ H = (1 / d) * discreteEscapeRate ν σ_B (flatten⁻¹' H)`.
2. **Residue-progression nested-hole lifting (`CyclicDecomposition.exists_block_nestedHoleSeq`)**:
- Every `IsNestedHoleSeq T μ I z` induces, for each `1 ≤ m ≤ d`, a nested hole sequence `J` on the primitive `(d + m)`-block shift agreeing eventually with `flatten⁻¹' I (n * d + m)`.
3. **Residue-progression escape-rate helpers (`discreteEscapeRate_div_eq_block`, `tendsto_atTop_of_residue_step`)**:
- Relates the discrete escape-rate ratio along `n * d + m` to the corresponding block-shift ratio and packages residue-class limit assembly for `Formula.lean`.

**Public declarations** (extracted from source; the module docstring lists none)

`discreteEscapeRate_eq_one_div_mul_block`

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Ferguson & Pollicott 2011](https://doi.org/10.1017/s0143385711000058), *Escape rates for Gibbs measures*


### Spectral Gap and Scale-`n` Punctured Contraction for Markov Shifts

`PaperLib.Dynamics.EscapeRate.PuncturedContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/EscapeRate/PuncturedContraction.lean) · 15 public theorems · 0 definitions · 770 lines

Building on `PaperLib.Dynamics.EscapeRate.PuncturedTransfer`, this module establishes the normalized transfer spectral gap, return-intersection cylinder bounds, punctured `L^1` mean-zero integral estimates, scale-`n` punctured operator contraction, and completeness/closedness of scale-`n` Hölder balls on finite-alphabet one-sided Markov shifts under standard Lean axioms:

**Main results**

- **Normalized transfer linearity, spectral gap, and kernel intersections**:
- `PaperLib.Dynamics.normalizedTransferOp_iterate_add`, `PaperLib.Dynamics.normalizedTransferOp_iterate_smul`, `PaperLib.Dynamics.normalizedTransferOp_iterate_sub`: linearity of iterated normalized transfer.
- `PaperLib.Dynamics.IsRuelleGibbsEquilibrium.exists_normalizedTransferOp_spectral_gap`: exponential sup-norm decay of `(normalizedTransferOp T ψ lam h)^[k] w` on `ker(ν)` for Hölder `w`.
- `PaperLib.Dynamics.IsRuelleGibbsEquilibrium.measureReal_inter_preimage_shift_le`: uniform `r`-step return-intersection bound inside prefix cylinders.
- `IsRuelleGibbsEquilibrium.abs_integral_puncturedTransferOp_iterate_le_of_integral_zero` (in `PaperLib.Dynamics`): `L^1` integral perturbation bound for mean-zero Hölder observables.
- **Scale-`n` punctured contraction, completeness, and limit-preservation corollaries**:
- `PaperLib.Dynamics.IsRuelleGibbsEquilibrium.punctured_iterate_scaleNorm_contraction`: contraction of `(puncturedTransferOp T ψ lam h H_set)^[3 * n + j]` on `ker(ν)` in `scaleNorm ρ n`.
- `PaperLib.Dynamics.isOneSidedHolder_and_scaleNorm_le_of_tendsto`, `PaperLib.Dynamics.exists_holder_of_cauchy_scaleNorm`: pointwise closedness and geometric-Cauchy completeness of `{u | IsOneSidedHolder ρ u ∧ scaleNorm ρ n u ≤ R}` with arbitrary contraction factor `q ∈ [0, 1)` and step constant `C`.
- `PaperLib.Dynamics.tendsto_integral_of_isOneSidedHolder_of_uniform`, `PaperLib.Dynamics.integral_eq_of_isOneSidedHolder_of_uniform`, `PaperLib.Dynamics.integral_eq_of_isOneSidedHolder_of_geom_bound`, `PaperLib.Dynamics.tendsto_apply_of_geom_bound`, `PaperLib.Dynamics.le_apply_of_geom_bound`, `PaperLib.Dynamics.apply_le_of_geom_bound`: uniform-limit preservation of integrals and pointwise bounds `c ≤ u` / `u ≤ c`.

**Sources**: [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Keller & Liverani 2009](https://doi.org/10.1007/s10955-009-9747-8), *Rare Events, Escape Rates and Quasistationarity: Some Exact Formulae*; [Ferguson & Pollicott 2011](https://doi.org/10.1017/s0143385711000058), *Escape rates for Gibbs measures*


### Punctured Transfer Operators and Scale-`n` Lasota–Yorke Bounds

`PaperLib.Dynamics.EscapeRate.PuncturedTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/EscapeRate/PuncturedTransfer.lean) · 28 public theorems · 2 definitions · 1,064 lines

Building on `PaperLib.Dynamics.EscapeRate.GibbsTransfer`, this module establishes the punctured normalized transfer operator `L_H f = L (Hᶜ.indicator f)`, its `L^1` survival and perturbation inequalities, the scale-`n` Hölder norm `scaleNorm ρ n f = ‖f‖_∞ + ρ^n |f|_ρ`, the uniform scale-`n` Lasota–Yorke inequality, and `(n + m)`-step `L^1 → L^∞` cylinder smoothing over primitive finite-alphabet one-sided Markov shifts:

1. **Punctured transfer operators and `L^1` survival / perturbation identities**:
- `Dynamics.puncturedTransferOp`, `Dynamics.puncturedTransferOp_iterate_eq`, `Dynamics.IsRuelleGibbsEquilibrium.integral_puncturedTransferOp_iterate_one`, and `Dynamics.IsRuelleGibbsEquilibrium.integral_abs_sub_puncturedTransferOp_iterate_le`.
2. **Scale-`n` Hölder norm `scaleNorm ρ n f = ‖f‖_∞ + ρ^n |f|_ρ` and Lasota–Yorke smoothing**:
- `Dynamics.scaleNorm`, `Dynamics.IsRuelleGibbsEquilibrium.exists_ruelleNormalizedWeight_branch_diff_bound`, `Dynamics.IsRuelleGibbsEquilibrium.lasota_yorke_and_var_punctured`, and `Dynamics.IsRuelleGibbsEquilibrium.sup_smoothing_punctured`.

**Public declarations** (extracted from source; the module docstring lists none)

`puncturedTransferOp`, `puncturedTransferOp_iterate_eq`, `integral_puncturedTransferOp_iterate_one`, `integral_abs_puncturedTransferOp_iterate_le`, `integral_abs_sub_puncturedTransferOp_iterate_le`, `scaleNorm`, `lasota_yorke_and_var_punctured`, `sup_smoothing_punctured`

**Sources**: [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Lasota & Yorke 1973](https://doi.org/10.1090/s0002-9947-1973-0335758-1), *On the existence of invariant measures for piecewise monotonic transformations*; [Keller & Liverani 2009](https://doi.org/10.1007/s10955-009-9747-8), *Rare Events, Escape Rates and Quasistationarity: Some Exact Formulae*; [Ferguson & Pollicott 2011](https://doi.org/10.1017/s0143385711000058), *Escape rates for Gibbs measures*


