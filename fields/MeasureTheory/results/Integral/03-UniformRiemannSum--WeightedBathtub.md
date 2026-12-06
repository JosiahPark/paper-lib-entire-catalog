# Integral — UniformRiemannSum – WeightedBathtub

Area `PaperLib.MeasureTheory.Integral` of DeepMind's PaperLib: 182 modules, 6,286 public theorems, 979 definitions. This file is part 3 of 3 (13 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UniformRiemannSum` | 4 | Convergence of Uniform-Mesh Riemann Sums for Continuous Functions |
| `VectorWeakL1` | 42 | Vector-Valued Weak-$L^1$ Compactness, Mazur Convergence, Selection, and $AC$ Compactness |
| `VitaliFilter` | 42 | Filter-Generalized Vitali Convergence and Uniform Integrability on Atomless Spaces |
| `VitaliLp` | 19 | Vitali Convergence, Weak `Lᵖ` Limits, and the Kadec–Klee Bridge |
| `WeakDualConvergence` | 14 | Narrow-to-Weak-$*$ Continuity and Pushforward Functoriality of Gelfand Integration |
| `WeakL1` | 40 | Weak $L^1$ Convergence, Sequential Dunford--Pettis Compactness, and Weighted Lower Semicontinuity |
| `WeakL1Bilinear` | 7 | Uniform Integrability and Bilinear Continuity of Weak $L^1$ Convergence |
| `WeakSemicontinuity` | 60 | Weak Semicontinuity of Expected Payoffs, Dirac Embeddings, and Support Subtypes |
| `WeakStarConservation` | 22 | Weak-$*$ Conservation-Law ODEs and Distributional/Weak Equivalence |
| `WeakStarLp` | 70 | Weak-$*$ Almost-Everywhere Equivalence and Gelfand $L^q_{w*}$ Spaces |
| `WeakStarSobolev` | 44 | Gelfand–Sobolev Spaces $W^{1,q}_{w*}$, Weak-$*$ FTC, and Integration by Parts |
| `WeakYoungIntegral` | 31 | Weak-$L^p$ Quasi-Norms and the Weak-Young Integral Operator Inequality |
| `WeightedBathtub` | 49 | Radially Weighted Measures and the Weighted Bathtub Principle |

### Convergence of Uniform-Mesh Riemann Sums for Continuous Functions

`PaperLib.MeasureTheory.Integral.UniformRiemannSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/UniformRiemannSum.lean) · 4 public theorems · 1 definitions · 268 lines

This module proves, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), that uniform-mesh Riemann sums of any continuous Banach-space-valued function `f : ℝ → E` on an unordered compact interval `Set.uIcc a b` converge to the Bochner interval integral `∫ x in a..b, f x`, together with left-endpoint, right-endpoint, and midpoint specializations.

**Main results**

- `PaperLib.MeasureTheory.tendsto_uniformRiemannSum_of_continuousOn`: convergence of arbitrary tagged uniform-mesh Riemann sums `∑ j ∈ Finset.range N, ((b - a) / N) • f (ξ N j)` to `∫ x in a..b, f x` for `f` continuous on `Set.uIcc a b`.
- `PaperLib.MeasureTheory.tendsto_leftRiemannSum_of_continuousOn`: left-endpoint Riemann sum convergence.
- `PaperLib.MeasureTheory.tendsto_rightRiemannSum_of_continuousOn`: right-endpoint Riemann sum convergence.
- `PaperLib.MeasureTheory.tendsto_midpointRiemannSum_of_continuousOn`: midpoint Riemann sum convergence.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Vector-Valued Weak-$L^1$ Compactness, Mazur Convergence, Selection, and $AC$ Compactness

`PaperLib.MeasureTheory.Integral.VectorWeakL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/VectorWeakL1.lean) · 42 public theorems · 2 definitions · 1,470 lines

This module develops weak-$L^1$ compactness, convexification, Carathéodory measurable selection, and $AC([a, b]; H)$ compactness for Banach- and Hilbert-valued integrable functions:

1. **Hilbert-valued $L^1(\mu; H)$ weak compactness and testing**: uniform integrability of dominated families, Dunford--Pettis relative weak compactness in `Lp E 1 μ` for uniformly convex Banach and Hilbert spaces, weakly convergent subsequences, finite-dimensional converse uniform integrability, and dual testing against bounded vector fields and set integrals.
2. **Mazur weak-to-pointwise convex convergence and Carathéodory usc convergence**: tail convex combinations converging strongly in $L^1$ and a.e. along a subsequence, pointwise tail convex-hull membership, weak-dominated convergence, and Carathéodory usc convergence.
3. **Measurable selection along measurable curves**: for an Effros-measurable Carathéodory multifunction $G : T \to H \to \mathcal{P}(H)$ with a.e. nonempty closed convex values, norm-to-weak usc in the state variable, and an $L^1$ norm bound $\psi$, every a.e. strongly measurable $u$ admits an integrable selection $v(t) \in G(t, u(t))$ with $\|v\| \le \psi$ a.e.
4. **Compactness in $AC([a, b]; H)$**: curves $x_n(t) = x_n(a) + \int_a^t f_n(s)\,ds$ with $\|f_n\| \le \psi$ and $x_n(a) \to x_0$ admit a subsequence converging weakly at every $t$ and weakly in $L^1([a, b]; H)$ to $x(t) = x_0 + \int_a^t f(s)\,ds$ with $\|f\| \le \psi$ a.e.

**Main declarations**

- `MeasureTheory.uniformIntegrable_of_dominated`, `MeasureTheory.isCompact_closure_toWeakSpace_of_uniformIntegrable_uniformConvex`, `MeasureTheory.isCompact_closure_toWeakSpace_of_uniformIntegrable_hilbert`, `MeasureTheory.exists_subseq_tendsto_toWeakSpace_of_uniformIntegrable_hilbert`, `MeasureTheory.exists_subseq_tendsto_toWeakSpace_of_dominated_hilbert`, `MeasureTheory.uniformIntegrable_of_forall_dual_uniformIntegrable`, `MeasureTheory.uniformIntegrable_of_isCompact_closure_toWeakSpace_finiteDimensional`, `MeasureTheory.uniformIntegrable_of_tendsto_toWeakSpace_finiteDimensional`, `MeasureTheory.Lp.integralInnerCLM`, `MeasureTheory.tendsto_integral_inner_of_tendsto_toWeakSpace`, `MeasureTheory.tendsto_integral_inner_Icc_of_tendsto_toWeakSpace_of_measurable`, `MeasureTheory.tendsto_toWeakSpace_setIntegral_of_tendsto_toWeakSpace`, `MeasureTheory.tendsto_toWeakSpace_setIntegral_Icc_of_tendsto_toWeakSpace`, `MeasureTheory.tendstoWeaklyL1On_inner_of_tendsto_toWeakSpace`, `MeasureTheory.exists_tendsto_sum_smul_Ici_of_tendsto_toWeakSpace`, `MeasureTheory.exists_ae_tendsto_sum_smul_Ici_of_tendsto_toWeakSpace`, `MeasureTheory.ae_mem_iInter_closure_convexHull_of_tendsto_toWeakSpace`, `MeasureTheory.ae_mem_iInter_closure_convexHull_of_integrable_tendsto_toWeakSpace`, `MeasureTheory.ae_eq_of_tendsto_toWeakSpace_of_ae_tendsto_weak`, `MeasureTheory.tendsto_toWeakSpace_of_dominated_of_ae_tendsto_weak`, `MeasureTheory.ae_mem_of_tendsto_toWeakSpace_of_usc`, `MeasureTheory.ae_mem_of_integrable_tendsto_toWeakSpace_of_usc`, `MeasureTheory.upperHemicontinuousAt_toWeakSpace_of_seqClosed_of_locallyBounded`, `MeasureTheory.ae_mem_of_tendsto_toWeakSpace_of_seqClosed_of_locallyBounded`, `MeasureTheory.SimpleFunc.measurable_comp_selection`, `MeasureTheory.LowerHemicontinuous.isEffrosMeasurable`, `MeasureTheory.Measurable.isEffrosMeasurable_closedBall`, `MeasureTheory.Continuous.isEffrosMeasurable_closedBall`, `MeasureTheory.Continuous.upperHemicontinuous_toWeakSpace_closedBall`, `MeasureTheory.exists_integrable_ae_mem_of_stronglyMeasurable`, `MeasureTheory.exists_integrable_ae_mem_of_aestronglyMeasurable`, `MeasureTheory.exists_measurable_integrable_ae_mem_of_aestronglyMeasurable`, `MeasureTheory.exists_integrableOn_Icc_ae_mem_of_aestronglyMeasurable`, `MeasureTheory.integrableOn_Icc_of_eq_add_intervalIntegral`, `MeasureTheory.exists_subseq_tendsto_toWeakSpace_of_intervalIntegral_dominated`, `MeasureTheory.Ell2Seq`, `MeasureTheory.not_finiteDimensional_ell2_witness`, `MeasureTheory.tendsto_toWeakSpace_ell2_single_zero`, `MeasureTheory.exists_subseq_ell2_weak_not_norm_witness`, `MeasureTheory.exists_not_tendsto_toWeakSpace_unbounded_ell2`, `MeasureTheory.not_ae_mem_sphere_of_tendsto_toWeakSpace_ell2`, `MeasureTheory.exists_integrableOn_Icc_ae_mem_ell2_witness`, `MeasureTheory.exists_subseq_ac_ell2_nonzero_limit_witness`.

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*; [Wagner 1977](https://doi.org/10.1137/0315056), *Survey of Measurable Selection Theorems*


### Filter-Generalized Vitali Convergence and Uniform Integrability on Atomless Spaces

`PaperLib.MeasureTheory.Integral.VitaliFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/VitaliFilter.lean) · 42 public theorems · 1 definitions · 877 lines

This module extends Mathlib's sequential Vitali convergence theory to arbitrary countably generated filters (without requiring `NeBot`), bridges measure-theoretic uniform integrability (`MeasureTheory.UnifIntegrable`) to Bochner set integrals and probability-theoretic uniform integrability (`MeasureTheory.UniformIntegrable`) on atomless finite measure spaces, and provides non-dominated continuous-filter witnesses together with Dirac and sliding-spike sharpness counterexamples. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MeasureTheory.EventuallyUnifIntegrable`: eventual measure-theoretic uniform integrability of a family `f : ι → α → β` in `Lᵖ(μ)` along a filter `l : Filter ι`.

**Main results**

- `MeasureTheory.eventuallyUnifIntegrable_iff_measurable`, `MeasureTheory.UnifIntegrable.eventuallyUnifIntegrable`, `MeasureTheory.EventuallyUnifIntegrable.eventually_memLp`: measurable-set characterization, closure properties, and automatic `Lᵖ(μ)` membership for `EventuallyUnifIntegrable`.
- `MeasureTheory.unifIntegrable_one_iff_setLIntegral`, `MeasureTheory.unifIntegrable_one_iff_setLIntegral_real`, `MeasureTheory.unifIntegrable_one_iff_setIntegral`, `MeasureTheory.memLp_of_unifIntegrable`, `MeasureTheory.integrable_of_unifIntegrable`: extended Lebesgue and Bochner set-integral characterizations of `UnifIntegrable f 1 μ`.
- `MeasureTheory.tendstoInMeasure_of_tendsto_ae_of_isCountablyGenerated`, `MeasureTheory.EventuallyUnifIntegrable.tendsto_Lp_finite_of_tendstoInMeasure`, `MeasureTheory.EventuallyUnifIntegrable.tendsto_Lp_finite_of_tendsto_ae`, `MeasureTheory.tendsto_Lp_finite_of_tendsto_ae_filter`, `MeasureTheory.tendsto_Lp_finite_of_tendstoInMeasure_filter`, `MeasureTheory.tendstoInMeasure_and_eventuallyUnifIntegrable_iff_tendsto_Lp_finite`: filter-generalized Vitali `Lᵖ` convergence theorems and full equivalence along countably generated filters (without `[NeBot l]`).
- `MeasureTheory.tendsto_integral_norm_sub_zero_of_unifIntegrable`, `MeasureTheory.tendsto_integral_norm_sub_zero_of_tendstoInMeasure`, `MeasureTheory.tendsto_integral_eq_of_unifIntegrable`, `MeasureTheory.tendsto_integral_eq_of_tendstoInMeasure`: Bochner `L¹` Vitali convergence corollaries along countably generated filters.
- `MeasureTheory.exists_eLpNorm_le_of_forall_restrict_le_of_isAtomless`, `MeasureTheory.exists_eLpNorm_le_of_unifIntegrable_of_isAtomless`, `MeasureTheory.uniformIntegrable_of_unifIntegrable_of_isAtomless`, `MeasureTheory.uniformIntegrable_one_of_unifIntegrable_of_isAtomless`, `MeasureTheory.integrable_and_integral_norm_le_of_unifIntegrable_of_isAtomless`, `MeasureTheory.integrable_and_integral_norm_le_of_setLIntegral_of_isAtomless`: uniform `Lᵖ` boundedness on atomless finite measure spaces (Bogachev, Proposition 4.5.3).
- `MeasureTheory.vitaliFilter_nonDominated_witness`, `MeasureTheory.unifIntegrable_not_uniformIntegrable_dirac`, `MeasureTheory.not_tendsto_integral_norm_zero_sliding_spikes`: non-dominated continuous-filter witness and sharpness counterexamples for atomlessness and uniform integrability.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*


### Vitali Convergence, Weak `Lᵖ` Limits, and the Kadec–Klee Bridge

`PaperLib.MeasureTheory.Integral.VitaliLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/VitaliLp.lean) · 19 public theorems · 0 definitions · 757 lines

This module combines Vitali's convergence theorem, Hölder duality, σ-finite exhaustion by `spanningSets`, uniform convexity of `Lᵖ` (`1 < p < ∞`), and the Kadec–Klee property into a reusable `Lᵖ` weak-to-strong convergence toolkit:

1. **Finite-measure weak-pairing convergence**: uniformly `Lᵖ`-bounded sequences (`1 < p`) that converge almost everywhere yield `Lᵖ` limits and convergent integral pairings against every `L^q` test function (`p⁻¹ + q⁻¹ = 1`).
2. **Subcritical strong `L^b` convergence**: on finite-measure spaces, uniform `L^a`-boundedness with almost-everywhere convergence implies strong `L^b` convergence for all `1 ≤ b < a`.
3. **σ-Finite weak convergence**: combining the finite-measure pairing theorem with exhaustion by `spanningSets` and `L^q` dominated convergence yields weak `Lᵖ` pairing convergence and convergence in `WeakSpace 𝕜 (Lp 𝕜 p μ)` for `1 < p < ∞`.
4. **Kadec–Klee / Radon–Riesz `Lᵖ` bridge**: weak convergence in `Lᵖ(μ)` (`1 < p < ∞`) together with `limsup ‖u k‖_p ≤ ‖v‖_p` implies strong `Lᵖ` convergence, in both `WeakSpace` and test-pairing formulations, as well as the Vitali–Scheffé `a.e.`-plus-`limsup` corollary.
5. **Sharpness witnesses** on `([0, 1], volume.restrict (Icc 0 1))`: a concentrating `L²`-bounded sequence converging weakly in `L²` and strongly in `L^b` (`1 ≤ b < 2`) while failing strong `L²` convergence, and an `L¹`-bounded sequence converging almost everywhere to `0` while failing weak pairing against `1 ∈ L^∞`.

**Main declarations**

- `MeasureTheory.memLp_of_eLpNorm_le_of_ae_tendsto`: uniform `Lᵖ` boundedness and `a.e.` convergence yield `MemLp` for the limit on any measure space.
- `MeasureTheory.unifIntegrable_mul_of_bdd_lp`: uniform `Lᵖ` boundedness (`1 < p`) paired with an `L^q` test function produces an `L¹`-uniformly integrable family.
- `MeasureTheory.tendsto_integral_mul_of_bdd_lp_of_ae_tendsto`: finite-measure Vitali weak-pairing convergence.
- `MeasureTheory.unifIntegrable_of_eLpNorm_le`: uniform `Lᵖ` boundedness implies `L^q` uniform integrability for `1 ≤ q < p`.
- `MeasureTheory.tendsto_eLpNorm_sub_zero_of_bdd_lp_of_ae_tendsto`, `MeasureTheory.tendsto_eLpNorm_zero_of_bdd_lp_of_ae_tendsto`, `MeasureTheory.tendsto_integral_rpow_zero_of_bdd_lp_of_ae_tendsto`, `MeasureTheory.tendsto_integral_rpow_sub_zero_of_bdd_lp_of_ae_tendsto`, `MeasureTheory.tendsto_integral_abs_rpow_zero_of_bdd_lp_of_ae_tendsto`: subcritical strong `L^b` and `L^b`-power integral convergence (`1 ≤ b < a`) on finite-measure spaces.
- `MeasureTheory.tendsto_integral_mul_of_bdd_lp_of_ae_tendsto_sigmaFinite`, `MeasureTheory.tendsto_toWeakSpace_of_bdd_lp_of_ae_tendsto`, `MeasureTheory.Lp.tendsto_toWeakSpace_of_bdd_of_ae_tendsto`: weak `Lᵖ` convergence on σ-finite measure spaces.
- `MeasureTheory.Lp.tendsto_of_tendsto_weak_of_limsup_le`, `MeasureTheory.tendsto_eLpNorm_sub_zero_of_tendsto_weak_of_limsup_le`, `MeasureTheory.tendsto_eLpNorm_sub_zero_of_forall_integral_mul_tendsto`, `MeasureTheory.tendsto_eLpNorm_sub_zero_of_ae_tendsto_of_limsup_le`: Kadec–Klee / Radon–Riesz `Lᵖ` strong convergence bridge (`1 < p < ∞`).
- `MeasureTheory.exists_vitali_l2_weak_subcritical_not_strong`, `MeasureTheory.exists_vitali_l1_weak_convergence_failure`: sharpness witnesses on `[0, 1]`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*


### Narrow-to-Weak-$*$ Continuity and Pushforward Functoriality of Gelfand Integration

`PaperLib.MeasureTheory.Integral.WeakDualConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeakDualConvergence.lean) · 14 public theorems · 1 definitions · 284 lines

Given a real Banach space $E$ and its continuous dual $E^*$ equipped with the weak-$*$ topology (`WeakDual ℝ E`), every continuous map $\theta : Z \to E^*_{\mathrm{w}^*}$ with bounded scalar evaluations (in particular, every continuous map on a compact space $Z$) integrates against narrow families of probability measures (`MeasureTheory.ProbabilityMeasure Z`) continuously into `WeakDual ℝ E`.

**Main declarations**

- `WeakDual.mapPrecomp`: continuous linear weak-$*$ pushforward `(E₂ →L[ℝ] E₁) → (WeakDual ℝ E₁ →L[ℝ] WeakDual ℝ E₂)`.
- `MeasureTheory.gelfandIntegral_mapPrecomp`: `mapPrecomp` commutes with `gelfandIntegral`.
- `MeasureTheory.isWeakStarScalarlyIntegrable_of_continuous_compact`: weak-$*$ continuous maps on compact spaces are scalarly integrable against every finite Borel measure.
- `MeasureTheory.gelfandIntegral_dirac`, `MeasureTheory.gelfandIntegral_map`: Dirac and measure pushforward formulas for `gelfandIntegral`.
- `MeasureTheory.continuous_gelfandIntegral_probabilityMeasure`, `MeasureTheory.tendsto_gelfandIntegral_of_tendsto_probabilityMeasure`: narrow-to-weak-$*$ continuity of `ν ↦ gelfandIntegral (ν : Measure Z) θ`.

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of probability measures*


### Weak $L^1$ Convergence, Sequential Dunford--Pettis Compactness, and Weighted Lower Semicontinuity

`PaperLib.MeasureTheory.Integral.WeakL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeakL1.lean) · 40 public theorems · 4 definitions · 975 lines

This module develops sequential weak $L^1$ convergence on compact real intervals and locally on subsets of $\mathbb{R}$, bridges it to `TauCeti`'s weak Banach topology and Dunford--Pettis compactness on $L^1$, establishes the uniform-integrability continuity modulus, and proves two weighted weak-$L^1$ lower semicontinuity theorems: the weighted Fatou lower bound and the weighted quadratic weak-$L^1$ lower semicontinuity inequality.

**Main declarations**

- `MeasureTheory.TendstoWeaklyL1On`, `MeasureTheory.tendstoWeaklyL1On_iff`, `MeasureTheory.tendstoWeaklyL1On_iff_tendsto_toWeakSpace`: weak $L^1$ convergence on `[a, b]` and its equivalence with weak convergence in `Lp ℝ 1 (volume.restrict (Icc a b))`.
- `MeasureTheory.TendstoWeaklyL1LocOn`, `MeasureTheory.tendstoWeaklyL1LocOn_iff`: local weak $L^1$ convergence on a subset `s ⊆ ℝ`.
- `MeasureTheory.exists_subseq_tendstoWeaklyL1On_of_uniformIntegrable`, `MeasureTheory.exists_subseq_tendstoWeaklyL1LocOn_Ici_zero`: sequential Dunford--Pettis compactness on compact intervals and via diagonal extraction on `[0, ∞)`.
- `MeasureTheory.unifIntegrableModulus`, `MeasureTheory.exists_pos_forall_unifIntegrableModulus_le`, `MeasureTheory.tendsto_unifIntegrableModulus_zero`: uniform-integrability continuity modulus and uniform vanishing on compact intervals.
- `MeasureTheory.lintegral_mul_liminf_le_liminf_lintegral_mul`: weighted weak-$L^1$ Fatou lower bound.
- `MeasureTheory.lintegral_mul_sq_le_liminf_lintegral_mul_sq`: weighted quadratic weak-$L^1$ lower semicontinuity via Fenchel--Young duality.
- Non-vacuity and non-tautology witnesses: `MeasureTheory.tendstoWeaklyL1On_const`, `MeasureTheory.not_tendstoWeaklyL1On_natCast`, `MeasureTheory.exists_tendstoWeaklyL1On_nontrivial`, `MeasureTheory.exists_not_tendstoWeaklyL1On_nontrivial`, `MeasureTheory.exists_tendstoWeaklyL1LocOn_nontrivial`, `MeasureTheory.exists_not_tendstoWeaklyL1LocOn_nontrivial`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*


### Uniform Integrability and Bilinear Continuity of Weak $L^1$ Convergence

`PaperLib.MeasureTheory.Integral.WeakL1Bilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeakL1Bilinear.lean) · 7 public theorems · 0 definitions · 515 lines

This module extends `PaperLib.MeasureTheory.Integral.WeakL1` with two classical real-variable consequences of Dunford--Pettis compactness and Egorov's theorem on compact real intervals:

1. **Uniform integrability of weakly convergent $L^1$ sequences**: every sequence `u : ℕ → ℝ → ℝ` converging weakly in `L¹([a, b])` is `UniformIntegrable` at exponent `1` on `Icc a b` and hence norm-bounded in `L¹([a, b])`.
2. **Egorov-assisted mixed convergence and Stewart's bilinear weak-$L^1$ continuity**: if `u k ⇀ f` weakly in `L¹([a, b])` and `h k → hStar` almost everywhere on `[a, b]` with uniform essential boundedness `|h k x| ≤ M`, then `∫ x in Icc a b, u k x * h k x → ∫ x in Icc a b, f x * hStar x`. Applying this slicewise yields Stewart's bilinear weak-$L^1$ continuity theorem: for any `Ω ∈ L^∞([a₁, b₁] × [a₂, b₂])`, `u k ⇀ f` in `L¹([a₁, b₁])`, and `v k ⇀ g` in `L¹([a₂, b₂])`, one has `∫ x in Icc a₁ b₁, ∫ y in Icc a₂ b₂, Ω x y * u k x * v k y → ∫ x in Icc a₁ b₁, ∫ y in Icc a₂ b₂, Ω x y * f x * g y`, together with the corresponding `Ioo 0 a` / `Ioo 0 b` specialization.

**Main declarations**

- `MeasureTheory.TendstoWeaklyL1On.uniformIntegrable`: weak $L^1$ convergence on `[a, b]` implies `UniformIntegrable u 1 (volume.restrict (Icc a b))`.
- `MeasureTheory.TendstoWeaklyL1On.exists_integral_abs_le`: uniform $L^1$ norm bound for weakly convergent sequences on `[a, b]`.
- `MeasureTheory.tendsto_integral_mul_of_tendstoWeaklyL1On_of_ae_tendsto`: Egorov-assisted limit of `∫ u k * h k` under `u k ⇀ f` and uniformly bounded a.e. convergence `h k → hStar`.
- `MeasureTheory.tendsto_bilinear_integral_of_tendstoWeaklyL1On`, `MeasureTheory.tendsto_bilinear_integral_Ioo_of_tendstoWeaklyL1On`: Stewart's bilinear weak-$L^1$ continuity theorem on `[a₁, b₁] × [a₂, b₂]` and `(0, a) × (0, b)`.
- Positive and negative sharpness witnesses: `MeasureTheory.tendsto_bilinear_integral_const_witness`, `MeasureTheory.exists_unbounded_kernel_not_tendsto_bilinear_integral`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Weak Semicontinuity of Expected Payoffs, Dirac Embeddings, and Support Subtypes

`PaperLib.MeasureTheory.Integral.WeakSemicontinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeakSemicontinuity.lean) · 60 public theorems · 7 definitions · 1,071 lines

This module develops weak-topology semicontinuity for Bochner integrals of semicontinuous functions against Borel probability measures (`MeasureTheory.ProbabilityMeasure`), together with Dirac measure APIs, compactness equivalence, finite-type convex representations, and measurable equivalences for probability measures supported on measurable subsets.

**Main declarations**

- **Weak semicontinuity of expected integrals**: `UpperSemicontinuous.integrable_probabilityMeasure`, `UpperSemicontinuous.integrable_probabilityMeasure_of_nonneg`, `LowerSemicontinuous.integrable_probabilityMeasure`, `Continuous.integrable_probabilityMeasure`, `UpperSemicontinuous.upperSemicontinuous_integral_probabilityMeasure`, `UpperSemicontinuous.upperSemicontinuous_integral_probabilityMeasure_of_nonneg`, `LowerSemicontinuous.lowerSemicontinuous_integral_probabilityMeasure`, `Continuous.continuous_integral_probabilityMeasure`, `UpperSemicontinuous.limsup_integral_le_of_tendsto`, `UpperSemicontinuous.limsup_integral_le_of_tendsto_of_nonneg`, `LowerSemicontinuous.le_liminf_integral_of_tendsto`.
- **Dirac measures, finite discrete representation, and compactness**: `MeasureTheory.ProbabilityMeasure.toMeasure_diracProba`, `MeasureTheory.ProbabilityMeasure.diracProba_apply_of_notMem`, `MeasureTheory.ProbabilityMeasure.diracProba_real_apply`, `MeasureTheory.ProbabilityMeasure.integral_diracProba'`, `MeasureTheory.ProbabilityMeasure.integral_diracProba`, `MeasureTheory.ProbabilityMeasure.diracProba_eq_diracProba_iff`, `MeasureTheory.ProbabilityMeasure.toMeasure_eq_sum_dirac_of_fintype`, `MeasureTheory.ProbabilityMeasure.sum_measureReal_singleton_of_fintype`, `MeasureTheory.ProbabilityMeasure.eq_sum_dirac_of_fintype`, `MeasureTheory.ProbabilityMeasure.unique_sum_dirac_of_fintype`, `MeasureTheory.ProbabilityMeasure.eq_measureReal_singleton_of_eq_sum_dirac_of_fintype`, `MeasureTheory.ProbabilityMeasure.integral_eq_sum_of_fintype`, `MeasureTheory.ProbabilityMeasure.integral_eq_sum_measureReal_of_fintype`, `MeasureTheory.ProbabilityMeasure.measureReal_finset_eq_sum_of_fintype`, `MeasureTheory.ProbabilityMeasure.measureReal_set_eq_sum_of_fintype`, `MeasureTheory.ProbabilityMeasure.isSeqClosed_range_diracProba`, `MeasureTheory.ProbabilityMeasure.isClosed_range_diracProba`, `MeasureTheory.ProbabilityMeasure.isClosedEmbedding_diracProba`, `MeasureTheory.compactSpace_iff_compactSpace_probabilityMeasure`.
- **Probability measures supported on a measurable subset**: `MeasureTheory.ProbabilityMeasure.SupportedOn`, `MeasureTheory.ProbabilityMeasure.supportedOn_def`, `MeasureTheory.ProbabilityMeasure.mem_supportedOn_iff`, `MeasureTheory.ProbabilityMeasure.mem_supportedOn_iff_measure_eq_one`, `MeasureTheory.ProbabilityMeasure.mem_supportedOn_iff_coe_eq_one`, `MeasureTheory.ProbabilityMeasure.diracProba_mem_supportedOn_iff`, `MeasureTheory.ProbabilityMeasure.diracProba_mem_supportedOn_iff'`, `MeasureTheory.ProbabilityMeasure.supportedOn_univ`, `MeasureTheory.ProbabilityMeasure.supportedOn_empty`, `MeasureTheory.ProbabilityMeasure.supportedOn_mono`, `MeasureTheory.ProbabilityMeasure.supportedOn_iInter`, `MeasureTheory.ProbabilityMeasure.isClosed_supportedOn`, `MeasureTheory.ProbabilityMeasure.supportedOnEquiv`, `MeasureTheory.ProbabilityMeasure.supportedOnEquiv_apply_toMeasure`, `MeasureTheory.ProbabilityMeasure.supportedOnEquiv_symm_apply_toMeasure`, `MeasureTheory.ProbabilityMeasure.supportedOnEquiv_diracProba`, `MeasureTheory.ProbabilityMeasure.integral_subtype_eq`, `MeasureTheory.ProbabilityMeasure.integral_supportedOnEquiv_symm_eq`, `MeasureTheory.ProbabilityMeasure.integral_subtype_eq_of_mem_supportedOn`.
- **Concrete non-vacuity and sharpness witnesses**: `MeasureTheory.unitIccZero`, `MeasureTheory.unitIccZeroIndicator`, `MeasureTheory.unitIccDiracSeq`, `MeasureTheory.unitIccDiracZero`, `MeasureTheory.upperSemicontinuous_integral_unitIccZeroIndicator`, `MeasureTheory.tendsto_unitIccDiracSeq`, `MeasureTheory.integral_unitIccZeroIndicator_unitIccDiracSeq`, `MeasureTheory.integral_unitIccZeroIndicator_unitIccDiracZero`, `MeasureTheory.not_continuous_integral_unitIccZeroIndicator`, `MeasureTheory.isClosed_range_diracProba_unitIcc`, `MeasureTheory.exists_mem_supportedOn_unitIcc_and_notMem`, `MeasureTheory.boolHalfProbabilityMeasure`, `MeasureTheory.eq_sum_dirac_boolHalfProbabilityMeasure`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of probability measures*; [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; [Villani 2009](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*


### Weak-$*$ Conservation-Law ODEs and Distributional/Weak Equivalence

`PaperLib.MeasureTheory.Integral.WeakStarConservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeakStarConservation.lean) · 22 public theorems · 5 definitions · 578 lines

Develops Banach-space weak-$*$ ODE solutions `MeasureTheory.IsWeakStarODESolOn` to `U' + G = 0`, their scalar and vector-valued $L^1(\Omega)$ Hölder regularity via `measureIota` and `NormedSpace.euclideanDualLinearIsometryEquiv`, admissible spacetime test curves `MeasureTheory.IsSpacetimeTestOn`, and the equivalence between weak-$*$ conservation-law solutions `MeasureTheory.IsWeakStarConservationLawSolOn`, spacetime distributional solutions `MeasureTheory.IsDistributionalConservationSolOn`, and weak solutions `MeasureTheory.IsWeakConservationSolOn`.

**Main declarations**

- `MeasureTheory.IsWeakStarODESolOn`, `MeasureTheory.IsWeakStarODESolOn.barU_init`, `MeasureTheory.IsWeakStarODESolOn.holderOnWith`, `MeasureTheory.IsWeakStarODESolOn.continuousOn`, `MeasureTheory.IsWeakStarODESolOn.holderOnWith_measureIota`, `MeasureTheory.IsWeakStarODESolOn.holderOnWith_measureIota_piLp`.
- `MeasureTheory.IsSpacetimeTestOn`, `MeasureTheory.isSpacetimeTestOn_mul`, `MeasureTheory.IsWeakStarConservationLawSolOn`, `MeasureTheory.IsDistributionalConservationSolOn`, `MeasureTheory.IsWeakConservationSolOn`.
- `MeasureTheory.IsWeakStarConservationLawSolOn.isDistributionalConservationSolOn`, `MeasureTheory.IsDistributionalConservationSolOn.isWeakStarConservationLawSolOn`, `MeasureTheory.IsWeakStarConservationLawSolOn.isWeakConservationSolOn`.
- `[Nontrivial]` witness: `MeasureTheory.exists_isWeakStarODESolOn_and_not`.

**Sources**: [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Weak-$*$ Almost-Everywhere Equivalence and Gelfand $L^q_{w*}$ Spaces

`PaperLib.MeasureTheory.Integral.WeakStarLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeakStarLp.lean) · 70 public theorems · 6 definitions · 695 lines

Flags: 1 formalization caveat

Develops weak-$*$ almost-everywhere equivalence `MeasureTheory.WeakStarAEEq`, the `StrongDual`-valued set Gelfand integral `MeasureTheory.gelfandIntegralOn`, scalar $L^q$ majorants `MeasureTheory.IsWeakStarLqMajorant`, the Gelfand $L^q_{w*}(a, b; X^*)$ seminorms `MeasureTheory.gelfandLqENorm` / `MeasureTheory.gelfandLqNorm`, membership `MeasureTheory.MemWeakStarLpOn`, and the isometric embedding of Bochner $L^q(a, b; X^*)$ into Gelfand $L^q_{w*}(a, b; X^*)$.

**Main declarations**

- `MeasureTheory.WeakStarAEEq`, `MeasureTheory.weakStarAEEq_equivalence`, `MeasureTheory.WeakStarAEEq.ae_eq_of_separableSpace`, `MeasureTheory.WeakStarAEEq.eval_ae_eq`, `MeasureTheory.aestronglyMeasurable_eval_of_weakStar`, `MeasureTheory.ae_abs_eval_le_of_dom`.
- `MeasureTheory.gelfandIntegralOn`, `MeasureTheory.gelfandIntegralOn_apply`, `MeasureTheory.gelfandIntegralOn_congr_weakStarAEEq`, `MeasureTheory.norm_gelfandIntegralOn_le_integral_majorant`, `MeasureTheory.gelfandIntegralOn_eq_bochnerIntegral`, `MeasureTheory.gelfandIntegralOn_Ioo_add_Ioo`.
- `MeasureTheory.IsWeakStarLqMajorant`, `MeasureTheory.gelfandLqENorm`, `MeasureTheory.gelfandLqNorm`, `MeasureTheory.MemWeakStarLpOn`, `MeasureTheory.memWeakStarLpOn_of_memLp`, `MeasureTheory.gelfandLqENorm_eq_eLpNorm_of_memLp`.
- `[Nontrivial]` witnesses: `MeasureTheory.exists_memWeakStarLpOn_nontrivial`, `MeasureTheory.exists_memWeakStarLpOn_one_not_top`.

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*


### Gelfand–Sobolev Spaces $W^{1,q}_{w*}$, Weak-$*$ FTC, and Integration by Parts

`PaperLib.MeasureTheory.Integral.WeakStarSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeakStarSobolev.lean) · 44 public theorems · 5 definitions · 1,046 lines

Develops the Gelfand weak (G-weak) derivative `MeasureTheory.HasWeakStarDerivOn`, the Gelfand–Sobolev spaces `MeasureTheory.MemWeakStarSobolevOn` ($W^{1,q}_{w*}(a, b; X^*)$) and `MeasureTheory.MemWeakStarSobolevTargetOn` ($W^{1,q}_{w*}(a, b; Y, X^*)$) for $1 \le q \le \infty$, the Gelfand primitive `MeasureTheory.gelfandPrimitive`, its quantitative Hölder and absolute continuity regularity, the weak-$*$ fundamental theorem of calculus, and weak-$*$ integration by parts against Bochner $W^{1,1}$ test curves.

**Main declarations**

- `MeasureTheory.HasWeakStarDerivOn`, `MeasureTheory.hasWeakStarDerivOn_iff_gelfandIntegralOn`, `MeasureTheory.HasWeakStarDerivOn.unique`, `MeasureTheory.MemWeakStarSobolevOn`, `MeasureTheory.MemWeakStarSobolevTargetOn`.
- `MeasureTheory.gelfandPrimitive`, `MeasureTheory.weakStarHolderExp`, `MeasureTheory.coe_weakStarHolderExp`, `MeasureTheory.norm_gelfandPrimitive_sub_le_eLpNorm`, `MeasureTheory.holderOnWith_gelfandPrimitive`, `MeasureTheory.absContinuous_gelfandPrimitive`, `MeasureTheory.continuousOn_gelfandPrimitive`.
- `MeasureTheory.existsUnique_initial_of_hasWeakStarDerivOn`, `MeasureTheory.exists_continuous_rep_of_memWeakStarSobolevOn`, `MeasureTheory.weakStar_integral_by_parts`, `MeasureTheory.weakStar_integral_by_parts_of_hasDerivAt`.
- `[Nontrivial]` witnesses: `MeasureTheory.exists_memWeakStarSobolevOn_nontrivial`, `MeasureTheory.exists_not_memWeakStarSobolevOn_heaviside`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*


### Weak-$L^p$ Quasi-Norms and the Weak-Young Integral Operator Inequality

`PaperLib.MeasureTheory.Integral.WeakYoungIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeakYoungIntegral.lean) · 31 public theorems · 2 definitions · 981 lines

This module develops the weak-$L^{p,\infty}$ quasi-norm and establishes the generalized Weak-Young integral operator bound on $\sigma$-finite (and more generally $s$-finite) measure spaces:

1. **Weak-$L^{p,\infty}$ quasi-norm** (`MeasureTheory.weakLpQuasiNorm`): identified with `MeasureTheory.eLorentzNorm f (ENNReal.ofReal p) ∞ μ` for $p > 0$, with infimum and tail characterizations, homogeneity, a.e. congruence, monotonicity, Chebyshev embedding, and quasi-triangle inequalities.
2. **Weak-Young integral operator inequality**: for $1 < r < \infty$ and $1 < p < q < \infty$ with $1/p + 1/r = 1/q + 1$, kernel splitting combined with Schur's test yields weak-type $(1, r)$ and $(p_0, q_0)$ endpoint bounds, and off-diagonal Marcinkiewicz interpolation yields the strong-type $(p, q)$ bound with explicit constant `MeasureTheory.weakYoungConst`.
3. **Non-vacuity and sharpness witnesses**: evaluation on `MeasureTheory.weakLpPowerProfile` and on the one-dimensional Riesz kernel $(x, y) \mapsto |x - y|^{-1/r}$ on $(\mathbb{R}, \mathrm{volume})$.

**Main declarations**

- `MeasureTheory.weakLpQuasiNorm`, `MeasureTheory.weakLpQuasiNorm_eq_eLorentzNorm`, `MeasureTheory.weakLpQuasiNorm_le_iff_meas_lt`, `MeasureTheory.weakLpQuasiNorm_eq_sInf`, `MeasureTheory.weakLpQuasiNorm_le_eLpNorm`, `MeasureTheory.weakLpQuasiNorm_add_le`.
- `MeasureTheory.weakLpQuasiNorm_lintegral_mul_le_one`, `MeasureTheory.weakLpQuasiNorm_lintegral_mul_le`, `MeasureTheory.weakYoungConst`, `MeasureTheory.weakYoungConst_pos`, `MeasureTheory.eLpNorm_lintegral_mul_le_weakYoung`, `MeasureTheory.ae_integrable_mul_of_weakLpQuasiNorm_le`, `MeasureTheory.eLpNorm_integral_mul_le_weakYoung`, `MeasureTheory.memLp_integral_mul_of_weakLpQuasiNorm_le`, `MeasureTheory.exists_weakYoung_integral_bound`.
- `MeasureTheory.weakLpQuasiNorm_weakLpPowerProfile`, `MeasureTheory.weakLpQuasiNorm_rieszKernel1D`, `MeasureTheory.eLpNorm_rieszKernel1D_eq_top`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Folland 1984](https://openalex.org/W1582706191), *Real Analysis: Modern Techniques and Their Applications*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*


### Radially Weighted Measures and the Weighted Bathtub Principle

`PaperLib.MeasureTheory.Integral.WeightedBathtub` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/WeightedBathtub.lean) · 49 public theorems · 2 definitions · 1,100 lines

Flags: 1 formalization caveat

Extends the Lieb–Loss bathtub rearrangement principle (`PaperLib.MeasureTheory.Integral.BathtubPrinciple`) to radially weighted measures `γ_w = volume.withDensity (fun x ↦ ENNReal.ofReal (w ‖x‖))` on finite-dimensional real inner product spaces `E` with `0 < Module.finrank ℝ E`, for continuous positive radial weights `w : ℝ → ℝ`. All results in this module are proved unconditionally under standard Lean axioms.

**Main definitions**

- `MeasureTheory.radialWeightedMeasure`: the radially weighted measure on `E` with radial density `x ↦ ENNReal.ofReal (w ‖x‖)`.
- `MeasureTheory.weightedEqualVolumeRadius`: the unique positive radius `R > 0` whose centered ball `Metric.ball 0 R` has the same `radialWeightedMeasure` as `Ω` (totalized to `0` when no such radius exists).

**Main results**

- `MeasureTheory.isLocallyFiniteMeasure_radialWeightedMeasure`, `MeasureTheory.isOpenPosMeasure_radialWeightedMeasure`, `MeasureTheory.radialWeightedMeasure_eq_zero_iff`, `MeasureTheory.ae_eq_set_radialWeightedMeasure_iff`, `MeasureTheory.setIntegral_radialWeightedMeasure`: basic measure-theoretic properties and change-of-density identities for `radialWeightedMeasure`.
- `MeasureTheory.radialWeightedMeasure_ball_eq_integral`, `MeasureTheory.radialWeightedMeasure_ball_eq_intervalIntegral`, `MeasureTheory.strictMonoOn_radialWeightedMeasure_ball`, `MeasureTheory.continuousOn_radialWeightedMeasure_ball`, `MeasureTheory.tendsto_radialWeightedMeasure_ball_atTop`, `MeasureTheory.existsUnique_ball_radialWeightedMeasure_eq`, `MeasureTheory.weightedEqualVolumeRadius_pos`, `MeasureTheory.weightedEqualVolumeRadius_spec`, `MeasureTheory.weightedEqualVolumeRadius_unique`: polar ball-volume formula, monotonicity, continuity, growth, and existence/uniqueness of the equal-weighted-volume centered ball radius.
- `MeasureTheory.setIntegral_radialWeighted_ball_le_of_monotoneOn`, `MeasureTheory.setIntegral_radialWeighted_le_ball_of_antitoneOn`: weighted radial bathtub rearrangement inequalities for monotone and antitone radial profiles.
- `MeasureTheory.setIntegral_radialWeighted_ball_lt_of_monotoneOn_inside`, `MeasureTheory.setIntegral_radialWeighted_ball_lt_of_monotoneOn_outside`, `MeasureTheory.setIntegral_radialWeighted_lt_ball_of_antitoneOn_inside`, `MeasureTheory.setIntegral_radialWeighted_lt_ball_of_antitoneOn_outside`, `MeasureTheory.setIntegral_radialWeighted_eq_ball_iff_ae_of_strictMonoOn`, `MeasureTheory.setIntegral_radialWeighted_eq_ball_iff_ae_of_strictAntiOn`, `MeasureTheory.setIntegral_radialWeighted_eq_ball_iff_of_strictMonoOn`, `MeasureTheory.setIntegral_radialWeighted_eq_ball_iff_of_strictAntiOn`: one-sided strict rearrangement inequalities and a.e. / regular-open equality characterizations.

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


